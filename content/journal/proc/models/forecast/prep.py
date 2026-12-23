"""Build weekly sales, prices and calendar for three M5 stores (one per state)."""
import numpy as np, pandas as pd
R='../m5/'; s=pd.read_csv(R+'sales_train_evaluation.csv'); c=pd.read_csv(R+'calendar.csv'); p=pd.read_csv(R+'sell_prices.csv')
W=277; day=c.iloc[:W*7+28]; wk=np.arange(len(day))//7
g=day.assign(w=wk).groupby('w'); cal=pd.DataFrame(dict(woy=g['date'].first().map(lambda x: pd.Timestamp(x).isocalendar()[1]),
   ev=g.apply(lambda x: x.event_name_1.notna().sum()+x.event_name_2.notna().sum()), wm=g.wm_yr_wk.first(), xmas=g.apply(lambda x:(x.event_name_1=='Christmas').sum()),
   thx=g.apply(lambda x:(x.event_name_1=='Thanksgiving').sum()), snap_CA=g.snap_CA.sum(), snap_TX=g.snap_TX.sum(), snap_WI=g.snap_WI.sum()))
wi={v:i for i,v in enumerate(cal.wm)}
for st in ('CA_1','TX_2','WI_3'):
    d=s[s.store_id==st].reset_index(drop=True); y=d[[f'd_{i}' for i in range(1,W*7+1)]].to_numpy(np.float64).reshape(len(d),W,7).sum(2)
    q=p[p.store_id==st]; q=q[q.wm_yr_wk.isin(wi)]; ix={v:i for i,v in enumerate(d.item_id)}
    P=np.full((len(d),len(cal)),np.nan); P[q.item_id.map(ix),q.wm_yr_wk.map(wi)]=q.sell_price
    f=(y>0).argmax(1); keep=(f<=143)&(y[:,:196].sum(1)>0)
    P=pd.DataFrame(P).ffill(axis=1).bfill(axis=1).to_numpy()
    np.savez_compressed(f'{st}.npz',y=y[keep],p=P[keep],first=f[keep],dept=pd.factorize(d.dept_id)[0][keep],cat=d.cat_id[keep].to_numpy(str),item=d.item_id[keep].to_numpy(str),
      woy=cal.woy,ev=cal.ev,snap=cal['snap_'+st[:2]],xmas=cal.xmas,thx=cal.thx); print(st,keep.sum(),y[keep][:,-52:].mean())
