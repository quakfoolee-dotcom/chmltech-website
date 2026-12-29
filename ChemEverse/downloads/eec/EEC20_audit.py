"""Two-stage teaching audit. Python 3.10+ and NumPy. Run freeze before reveal."""
import json,sys,csv
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
def year(tag):
    z=np.genfromtxt(P/('EEC20_'+tag+'.csv'),delimiter=',',names=True)
    assert np.array_equal(z['hour'],np.arange(8760)) and np.all(z['day']==z['hour']//24)
    daily=lambda k:z[k].reshape(365,24).sum(1)
    x=np.column_stack([np.ones(365),daily('tonnes'),daily('intensive_t'),np.maximum(0,16-daily('outdoor_C')/24)])
    y=np.column_stack([daily('main_kWh')/1000,daily('gas_GJ')])
    return z,x,y
def run(mode):
    checkpoint=P/'frozen_model.json'
    if mode=='freeze':
        if checkpoint.exists(): raise SystemExit('Archive the original frozen model and use a new directory for a new trial.')
        _,x,y=year('baseline')
        train=np.arange(365)//7%5!=4
        coef=np.linalg.lstsq(x[train],y[train],rcond=None)[0]
        err=(y-x@coef)[~train]
        print('Holdout bias and RMSE in daily MWh and GJ',err.mean(0),np.sqrt((err**2).mean(0)))
        checkpoint.write_text(json.dumps(dict(coef=coef.tolist(),target=.20,rule='lower endpoint >= 20% of fixed reference',standard_MWh=200),indent=2))
        print('Frozen',coef)
    elif mode=='reveal':
        frozen=json.loads(checkpoint.read_text())
        z,x,y=year('reporting')
        pred=x@np.array(frozen['coef'])
        base=pred.sum(0); actual=y.sum(0);actual[0]+=z['second_kWh'].sum()/1000
        E=lambda a:a[0]+a[1]/3.6
        S=E(base)-E(actual); half=1.96*frozen['standard_MWh']
        print('Baseline and actual [MWh electric, GJ fuel]',base,actual)
        print('Site saving MWh, percent, interval, passes',S,100*S/E(base),[S-half,S+half],S-half>=frozen['target']*E(base))
        with open(P/'audit_daily.csv','w') as f:
            w=csv.writer(f);w.writerow(['day','pred_MWh','pred_GJ','actual_MWh','actual_GJ','site_saving_MWh'])
            y[:,0]+=z['second_kWh'].reshape(365,24).sum(1)/1000
            for i,(a,b)in enumerate(zip(pred,y)):w.writerow([i,*a,*b,E(a)-E(b)])
        with open(P/'residual_for_EST.csv','w')as f:
            w=csv.writer(f);w.writerow(['hour','site_kW','import_limit_kW','excess_kW'])
            for h,p in enumerate(z['main_kWh']+z['second_kWh']):w.writerow([h,p,1100,max(0,p-1100)])
    else:raise SystemExit('Use freeze or reveal')
if __name__=='__main__':run(sys.argv[1])
