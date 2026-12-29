"""EST20 • BC food plant • one-hour dispatch, synthetic teaching data.
Run python EST20_dispatch.py design, then freeze settings and run with winter.
All flows are one-hour averages. Inventories at the end of each interval.
The option overrides the original limit column. missing_AC_kW measures the extra AC supply
needed for the assumed service. When positive, thermal and electrical duties cannot all be met.
"""
from pathlib import Path
import csv,sys
ROOT=Path(__file__).resolve().parent
# Name, grid kW, battery kWh nameplate, AC converter kW, hot store usable kWh_th,
# heat exchanger kW_th, illustrative project capital kCAD and replacement kCAD in year 8
OPTIONS=[('existing',1100,0,0,0,0,0,0),('battery',1100,1250,180,0,0,480,180),
         ('tank',1100,0,0,1600,360,310,35),('hybrid',1100,800,150,1200,360,650,140),
         ('reinforce',1550,0,0,0,0,1100,0),('small_upgrade',1127,1250,180,0,0,730,180)]
def read(week):
    with (ROOT/f'EST20_{week}.csv').open() as f:
        data=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    assert [r['hour'] for r in data]==list(range(168))
    return data
def dispatch(data,option,outage=None):
    name,grid,cap,pcs,tank,hx,capital,replacement=option
    low,high=.1*cap,.9*cap
    e,h=.5*cap,.5*tank
    rows=[]
    for r in data:
        t=int(r['hour'])
        island=outage is not None and outage<=t<outage+4
        limit=0 if island else grid
        # In island mode production stops and only 180 kW of critical AC service remains.
        fixed=180 if island else 750+r['cool']/3
        thermal=0 if island else r['load']-r['recover']
        cop=r['cop']
        hpmax=r['source']*cop/(cop-1)
        hp=min(thermal,hpmax)
        resist=thermal-hp
        load=fixed+hp/cop+resist/.98
        h0,e0=h,e
        standing=.001*h
        h-=standing
        # First displace inefficient resistance heat, then heat from the pump.
        q1=min(h,hx,resist,max(0,load-limit)*.98)
        q2=min(h-q1,hx-q1,hp,max(0,load-limit-q1/.98)*cop)
        load-=q1/.98+q2/cop
        # Spare AC capacity fills the battery first. The tank uses spare source capacity.
        discharge=min(pcs,max(0,load-limit),(e-low)*.95)
        charge=min(pcs,max(0,limit-load),(high-e)/.95)
        e+=.95*charge-discharge/.95
        store=0 if island else min(tank-h,hx,hpmax-hp,max(0,limit-load-charge)*cop)
        h+=store-q1-q2
        required=load+charge-discharge+store/cop
        buy=min(limit,required)
        gap=max(0,required-buy)
        assert low-1e-7<=e<=high+1e-7 and -1e-7<=h<=tank+1e-7
        assert abs(e-e0-.95*charge+discharge/.95)<1e-7
        assert abs(h-h0+standing-store+q1+q2)<1e-7
        assert abs(buy+gap+discharge-fixed-charge-(hp-q2+store)/cop-(resist-q1)/.98)<1e-7
        assert abs((hp-q2+store)+(resist-q1)+q1+q2-store-thermal)<1e-7
        assert (hp-q2+store)*(1-1/cop)<=r['source']+1e-7
        rows.append(dict(hour=t,island=int(island),grid_kW=buy,missing_AC_kW=gap,charge_kW=charge,
                         discharge_kW=discharge,battery_kWh=e,stored_heat_kWh=h,thermal_in_kW=store,
                         thermal_out_kW=q1+q2,thermal_loss_kW=standing,heat_pump_kWth=hp-q2+store,
                         resistance_kWth=resist-q1))
    return rows
def score(rows,opt):
    name,grid,cap,pcs,tank,hx,capital,replacement=opt
    fail=[r for r in rows if r['missing_AC_kW']>1e-7]
    b=rows[-1]['battery_kWh']-.5*cap
    h=rows[-1]['stored_heat_kWh']-.5*tank
    # Non-depletion is necessary. To repeat exactly, curtail surplus charging and recheck.
    feasible=not fail and min(b,h)>=-1e-7
    return dict(option=name,first_failure=fail[0]['hour'] if fail else '-',failed_hours=len(fail),
                missing_kWh=sum(r['missing_AC_kW'] for r in fail),peak_gap_kW=max(r['missing_AC_kW'] for r in rows),
                battery_change_kWh=b,heat_change_kWh=h,grid_kWh=sum(r['grid_kW'] for r in rows),
                island_shortfall_kWh=sum(r['missing_AC_kW'] for r in rows if r['island']),
                passes_non_depletion=feasible)
def save(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def main(week):
    assert week in ('design','winter')
    data=read(week)
    results=[]
    for opt in OPTIONS:
        for start in [None,18]:
            rows=dispatch(data,opt,start)
            result=score(rows,opt)
            tag='normal' if start is None else 'outage'
            results.append(dict(test=tag,**result))
            print(opt[0],tag,'first failure',result['first_failure'],'unmet AC kWh',round(result['missing_kWh'],2),
                  'island deficit',round(result['island_shortfall_kWh'],2),'passes non-depletion',result['passes_non_depletion'])
            save(ROOT/f"trace_{week}_{opt[0]}_{tag}.csv",rows)
    save(ROOT/f'summary_{week}.csv',results)
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'design')

# Frozen teaching alternatives, deliberately separate from the six original bids.
# Both have an independent, precharged emergency supply with an 820 kWh AC budget.
BACKUPS=[('full_plus_standby',1550,0,0,0,0,1100+350,40),
         ('compact_plus_UPS',1450,0,0,0,0,880+475,205)]

def qualify(option,week,save_trace=False):
    trials=[]
    for start in (None,18):
        trace=dispatch(read(week),option,start)
        budget=820.
        for r in trace:
            demand=r['missing_AC_kW']
            backup=min(demand,220.,budget) if r['island'] else 0.
            budget-=backup
            residual=demand-backup
            r.update(backup_kW=backup,budget_kWh=budget,remaining_gap_kW=residual,
                     branch_kVA=r['grid_kW']/.95,critical_bus_kVA=backup/.90)
            assert abs(r['grid_kW']+backup+residual-(180 if r['island'] else r['grid_kW']+demand))<1e-7
        if save_trace:
            save(ROOT/('redesign_%s_%s_%s.csv'%(option[0],week,start)),trace)
        trials.append(dict(week=week,outage=start,peak=max(r['grid_kW'] for r in trace),
            imports=sum(r['grid_kW'] for r in trace),emergency_kWh=820-budget,
            passed=all(r['remaining_gap_kW']<1e-7 and r['branch_kVA']<=1700
                       and r['critical_bus_kVA']<=250 for r in trace)))
    return trials

def validate_redesign(rate=.06,price=85,save_trace=False):
    results=[]
    factor=sum((1+rate)**-y for y in range(1,16))
    for opt in BACKUPS:
        design,island=qualify(opt,'design',save_trace)
        winter,cold_island=qualify(opt,'winter',save_trace)
        if not all(t['passed'] for t in [design,island,winter,cold_island]):
            raise ValueError(opt[0]+' fails service. Do not compare costs.')
        energy=(39*design['imports']+13*winter['imports'])/1000
        cost=opt[6]*(1+.02*factor)+energy*price*factor/1000+opt[7]/(1+rate)**8
        results.append(dict(option=opt[0],MWh=energy,PV_kCAD=cost))
    # Capital change at the second alternative, including proportional fixed O&M.
    headroom=(results[0]['PV_kCAD']-results[1]['PV_kCAD'])/(1+.02*factor)
    return results,headroom
