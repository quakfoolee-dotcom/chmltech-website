"""Does the pretrained model lose by being given zeros from before a product's first sale? The same model with those zeros removed, 13 origins (V3, Dec 23 2026)."""
import torch,time,json,numpy as np,sys
from chronos import BaseChronosPipeline
torch.set_num_threads(2); O=range(186,276); H=13; L=[.01,.05]+[round(.1*i,1) for i in range(1,10)]+[.95,.99]; L2=[round(.1*i,1) for i in range(1,10)]
def mean_from_q(q,l):
    l=np.r_[0,l,1]; q=np.concatenate([q[...,:1],q,q[...,-1:]],-1); return ((q[...,1:]+q[...,:-1])/2*np.diff(l)).sum(-1)
from score_V2 import load, ST, O as OO, E0
P=BaseChronosPipeline.from_pretrained('amazon/chronos-2',device_map='cpu'); o={}; TA=TB=TY=0; S=[0,0,0,0]
for st in ST:
    y,_,first,F,_,_=load(st)
    for o1 in range(212,264,4):
        k=np.where(first>o1-155)[0]; w=y[:,o1+1:o1+5].sum(1); old=F['c2'][o1-186][:,:4].sum(1); new=old.copy()
        with torch.inference_mode(): q,_=P.predict_quantiles([torch.tensor(y[i,first[i]:o1+1],dtype=torch.float32) for i in k],prediction_length=H,quantile_levels=L)
        q=np.maximum(np.stack([np.asarray(a).reshape(H,-1) for a in q]),0); new[k]=mean_from_q(q,L)[:,:4].sum(1)
        S[0]+=abs(old-w).sum(); S[1]+=abs(new-w).sum(); S[2]+=w.sum(); S[3]+=len(k); TA+=abs(old-w)[k].sum(); TB+=abs(new-w)[k].sum(); TY+=w[k].sum()
o=dict(all_old=float(S[0]/S[2]),all_new=float(S[1]/S[2]),late_old=float(TA/TY),late_new=float(TB/TY),share=S[3]/(39*1000)); json.dump(o,open('trim_V3.json','w')); print(o)
