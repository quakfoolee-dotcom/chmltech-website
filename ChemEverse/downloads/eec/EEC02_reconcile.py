"""EEC02 · Reconcile a redundant feeder ledger before calculating a bill."""
from pathlib import Path
import math,csv,random,sys
P=Path(__file__).parent
if '--generate' in sys.argv:
    random.seed(184)
    with open(P/'EEC02_intervals.csv','w') as f:
        w=csv.writer(f);w.writerow(['block','start_local_standard','main_kWh','previous_register_kWh','closing_register_kWh','shift_flag'])
        reg=230000
        for i in range(30*96):
            h=i%96
            duty=float(650+170*(24<=h<84)+60*math.sin(h/96*math.pi*2)+random.uniform(-30,30))
            if i==1230:duty=1300
            energy=round(duty/4,3)
            row=[i,'Day %02d %02d:%02d'%(1+i//96,h//4,15*(h%4)),'' if i in (200,1230) else energy,round(reg,3),round(reg+energy,3),int(24<=h<84)]
            w.writerow(row)
            if i==2099:w.writerow(row)
            reg+=energy
    sys.exit(0)
with open(P/'EEC02_intervals.csv')as f:
    rows=list(csv.DictReader(f))
unique={}; values=[]; restored=[];previous=None
for row in rows:
    i=int(row['block'])
    if i in unique:
        assert unique[i]==row,'Conflicting duplicates require investigation'
        continue
    unique[i]=row
assert sorted(unique)==list(range(30*96))
for i,r in sorted(unique.items()):
    a=float(r['previous_register_kWh']);b=float(r['closing_register_kWh'])
    assert previous is None or abs(previous-a)<1e-6
    previous=b
    if r['main_kWh']=='':restored.append(i)
    e=float(r['main_kWh']) if r['main_kWh'] else b-a
    assert e>=0 and abs(e-(b-a))<1e-6
    values.append(e)
energy=sum(values);demand=4*max(values);billed=max(1100,demand)
print('Duplicate records',len(rows)-len(unique),'Restored blocks',restored)
print('kWh',round(energy,3),'demand kW',round(demand,2),'peak block',values.index(max(values)))
print('CAD including demand floor and fixed fee',round(energy*.09+billed*18+500,2))
