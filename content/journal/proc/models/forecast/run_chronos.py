"""Zero-shot weekly forecasts from pretrained models: 90 origins (weeks 186-275), 13 weeks ahead, 156 weeks of context."""
import torch,time,numpy as np,sys
from chronos import BaseChronosPipeline
torch.set_num_threads(2); O=range(186,276); H=13; L=[.01,.05]+[round(.1*i,1) for i in range(1,10)]+[.95,.99]; L2=[round(.1*i,1) for i in range(1,10)]
def mean_from_q(q,l):
    l=np.r_[0,l,1]; q=np.concatenate([q[...,:1],q,q[...,-1:]],-1); return ((q[...,1:]+q[...,:-1])/2*np.diff(l)).sum(-1)
for m,tag,l in (('amazon/chronos-2','c2',L),):
    P=BaseChronosPipeline.from_pretrained(m,device_map='cpu')
    for st in ('CA_1','TX_2','WI_3'):
        y=np.load(st+'.npz')['y'][np.load(f'pick_{st}.npy')]; med=np.zeros((90,1000,H),'f4'); mu=med.copy(); t=time.time()
        with torch.inference_mode():
            for i,o in enumerate(O):
                for b in range(0,1000,250):
                    X=torch.tensor(y[b:b+250,max(0,o-155):o+1],dtype=torch.float32)
                    q,_=P.predict_quantiles([a for a in X] if tag=='c2' else X,prediction_length=H,quantile_levels=l)
                    q=np.stack([np.asarray(a).reshape(H,-1) for a in q]) if tag=='c2' else np.asarray(q)
                    q=np.maximum(q,0); med[i,b:b+250]=q[...,l.index(.5)]; mu[i,b:b+250]=mean_from_q(q,l)
        np.savez_compressed(f'fc_{tag}_{st}.npz',med=med,mu=mu); print(tag,st,round(time.time()-t),flush=True)
