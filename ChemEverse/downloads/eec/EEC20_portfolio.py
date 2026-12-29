"""Screen alternative bids against the original plant, independently of the historical claim."""
import itertools,csv,math
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
x=np.genfromtxt(P/'EEC20_baseline.csv',delimiter=',',names=True)
with open(P/'EEC20_bids.csv')as f:bids=list(csv.DictReader(f))
on=x['tonnes']>0
p=x['main_kWh'];g=x['gas_GJ']
def evaluate(selected,heatpump=False,shift=False):
    def add(k):return sum(float(t[k])for t in selected)
    def remaining(k):return math.prod(1-float(t[k]) for t in selected)
    cap=add('capital_kCAD')+550*heatpump+45*shift
    down=add('shutdown_h')+48*heatpump+4*shift
    power=p*remaining('electric_share')+on*add('aux_kW')
    gas=g*remaining('gas_share')
    if heatpump:
        replaced=np.minimum(3.,gas)*on
        power+=replaced*1000*.80/(3.6*3)
        gas-=replaced
    if shift:
        day=power.reshape(365,24)
        active=on.reshape(365,24)[:,17]
        day[active,17:19]-=80
        day[active,19:23]+=42
    bill=lambda a,b:.1*a.sum()+12*b.sum()+12*15*a.max()
    annual=bill(p,g)-bill(power,gas)-1000*(add('upkeep_kCAD')+12*heatpump+2*shift)
    npv=annual*(1-1.06**-15)/.06/1000-cap
    feasible=cap<=2000 and down<=160 and power.max()<=1100 and power.min()>=0
    return dict(package='+'.join([t['upgrade'] for t in selected]+['HP']*heatpump+['DR']*shift)or 'base',cap=cap,hours=down,peak=power.max(),MWh=power.sum()/1000,GJ=gas.sum(),npv_kCAD=npv,feasible=feasible), power
if __name__=='__main__':
    rows=[];best=-float('inf')
    for flags in itertools.product((0,1),repeat=len(bids)+2):
        row,load=evaluate([b for b,j in zip(bids,flags)if j],*flags[-2:])
        rows.append(row)
        if row['feasible'] and row['npv_kCAD']>best:best=row['npv_kCAD'];trace=load;winner=row
    print('Highest feasible NPV',winner)
    with open(P/'portfolio.csv','w')as f:
        w=csv.DictWriter(f,fieldnames=list(winner));w.writeheader();w.writerows(rows)
    np.savetxt(P/'design_to_EST.csv',np.column_stack([np.arange(8760),trace,1100-trace]),delimiter=',',header='hour,net_kW,headroom_kW',comments='')
