"""Global gradient boosting (LightGBM), one model per store, refitted every 13 weeks; direct forecasts 1-13 weeks ahead.

V2 (Dec 22 2026), after a check of the model and text: the department is now the categorical feature (V1 marked the product's age by mistake); prices are the last
known ones, not those of the weeks to come; "years" now cuts the data themselves, not only the training starts. The calendar of events is known in advance.
V3 (Dec 23 2026): with shortened history, three 26-week features no longer reach back before the cut. Forecasts with the full history are unchanged."""
import numpy as np, lightgbm as lgb, sys, time
O=np.arange(186,276); H=13
def feats(D,o,h,idx):
    y,p,f,dp=D['y'],D['p'],D['f'],D['dp']; t=o+h; c=lambda n: D['cs'][idx,o+1]-D['cs'][idx,np.maximum(o+1-n,0)]; age=np.minimum(o-f[idx]+1,400)
    m=lambda n: c(n)/np.minimum(n,np.maximum(age,1)); m52=m(52); X=[y[idx,o],y[idx,o-1],y[idx,o-2],y[idx,o-3],m(4),m(8),m(13),m(26),m52,D['z'][idx,o],D['sd'][idx,o]]
    ly=np.where(o+h-52>=f[idx],y[idx,o+h-52],np.nan); l3=(y[idx,t-53]+y[idx,t-52]+y[idx,t-51])/3; l3=np.where(t-53>=f[idx],l3,np.nan)
    g=D['g'][dp[idx]]; dy=g[:,t-53:t-50].mean(1)/np.maximum(g[:,o-59:o-51].mean(1),1e-6) if o-59>=D['cut'] else np.full(len(idx),np.nan); pr=p[idx,o]; pm=p[idx,max(o-25,D["cut"]):o+1].mean(1)
    X+=[ly,l3,dy,pr,pr/pm,np.full(len(idx),h),np.full(len(idx),D['woy'][t]),np.full(len(idx),D['ev'][t]),np.full(len(idx),D['snap'][t]),np.full(len(idx),D['xmas'][t]),np.full(len(idx),D['thx'][t]),dp[idx],age]
    return np.column_stack(X).astype('f4')
def load(st,k,cut=0):                                      # cut: first week that the firm has records of
    z=np.load(st+'.npz'); y=z['y'][k].copy(); y[:,:cut]=0; D=dict(y=y,cut=cut,p=z['p'][k],f=np.maximum(z['first'][k],cut),dp=z['dept'][k],woy=z['woy'],ev=z['ev'],snap=z['snap'],xmas=z['xmas'],thx=z['thx'])
    q=lambda a: np.concatenate([a]+[a[...,-1:]]*12,-1)      # calendar and prices held at their last value past the end of the data (never scored)
    for a in ('p','woy','ev','snap','xmas','thx'): D[a]=q(D[a])
    D['cs']=np.c_[np.zeros(len(y)),y.cumsum(1)]; n=y.shape[1]; D['z']=np.zeros_like(y); D['sd']=np.zeros_like(y)
    for t in range(1,n): w=y[:,min(t,max(cut,t-25)):t+1]; D['z'][:,t]=(w==0).mean(1); D['sd'][:,t]=w.std(1)
    D['g']=np.stack([y[D['dp']==d].sum(0) for d in range(D['dp'].max()+1)]) if len(y) else None; return D
PAR=dict(objective='tweedie',tweedie_variance_power=1.2,learning_rate=.025,num_leaves=31,min_data_in_leaf=100,feature_fraction=.7,bagging_fraction=.8,bagging_freq=1,lambda_l2=1.,num_threads=1,verbosity=-1,seed=1)
def fit(D,o,years=9,rounds=500,scaled=False,par=PAR,maxrows=1_200_000):
    X=[];Y=[]; r=np.random.default_rng(o); lo=max(60,D['cut']+8); og=np.arange(lo,o); N=len(D['y'])
    for s in og:
        idx=np.where(D['f']<=s-8)[0]; hs=np.arange(1,min(H,o-s)+1)
        if len(hs)==0 or len(idx)==0: continue
        for h in r.choice(hs,min(5,len(hs)),False): X.append(feats(D,s,h,idx)); Y.append(D['y'][idx,s+h])
    X=np.concatenate(X); Y=np.concatenate(Y)
    if len(Y)>maxrows: i=r.choice(len(Y),maxrows,False); X,Y=X[i],Y[i]
    p=dict(par); p['min_data_in_leaf']=min(p['min_data_in_leaf'],max(20,len(Y)//2000))
    return lgb.train(p,lgb.Dataset(X,Y,categorical_feature=[22]),rounds)
def forecast(st,k,origins=O,years=9,step=13,**kw):
    D=load(st,k) if years>=9 else None; out=np.zeros((len(origins),len(k),H),'f4'); M=None; al=np.arange(len(k))
    for i,o in enumerate(origins):
        if i%step==0:
            if years<9: D=load(st,k,o+1-52*years)
            M=fit(D,o,years,**kw)
        nh=H; X=np.concatenate([feats(D,o,h,al) for h in range(1,H+1)]); out[i]=np.maximum(M.predict(X,num_threads=1),0).reshape(H,-1).T
    return out
def store(st): t=time.time(); np.savez_compressed(f'fc_lgb_{st}.npz',mu=forecast(st,np.load(f'pick_{st}.npy'))); return time.time()-t
if __name__=='__main__':
    from multiprocessing import Pool; from ckpt import Keep
    with Pool(2) as p: print(Keep('lgbm.keep').run(p,store,('CA_1','TX_2','WI_3')))
