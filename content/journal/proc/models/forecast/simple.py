"""Simple forecasts a small firm can run in a spreadsheet or ERP. Same origins and horizon as run_chronos.py.
V2 (Dec 22 2026): the weights of Croston's method and TSB are chosen on each product's own past errors, as for smoothing (V1 fixed them at 0.1); slow smoothing added."""
import numpy as np, numba as nb
O=np.arange(186,276); H=13
@nb.njit(cache=True)
def ses_opt(y,first):                       # SES level after each week, with alpha chosen on the item's own past one-step errors
    A=np.array([.05,.1,.15,.2,.3,.4,.5]); n=len(y); out=np.zeros(n); lev=np.zeros(len(A)); sse=np.zeros(len(A)); a0=first
    m=0.; c=0
    for t in range(n):
        if t<first: continue
        if t<first+8:
            m+=y[t]; c+=1; lev[:]=m/c; out[t]=m/c; continue
        for k in range(len(A)):
            e=y[t]-lev[k]; sse[k]=sse[k]*.99+e*e; lev[k]+=A[k]*e
        out[t]=lev[np.argmin(sse)]
    return out
@nb.njit(cache=True)
def ses_fix(y,first,a):                     # SES with one fixed weight
    n=len(y); out=np.zeros(n); l=0.
    for t in range(n):
        if t<first: continue
        l=y[first:t+1].mean() if t<first+8 else l+a*(y[t]-l); out[t]=l
    return out
@nb.njit(cache=True)
def croston(y,first,kind):                  # kind 0 = SBA, 1 = TSB; one weight for size and frequency, chosen on the item's own past one-step errors
    A=np.array([.05,.1,.15,.2,.3,.4,.5]); n=len(y); K=len(A); out=np.zeros(n); f=np.zeros(K); sse=np.zeros(K); z=np.zeros(K); p=np.ones(K); q=1; started=False
    for t in range(n):
        if t<first: continue
        if not started:
            z[:]=y[t]; started=True; f[:]=y[t]
            if kind==1: p[:]=.5 if y[t]==0 else 1.
            out[t]=y[t]; continue
        for k in range(K):
            a=A[k]; e=y[t]-f[k]; sse[k]=sse[k]*.99+e*e
            if kind==0:
                if y[t]>0: z[k]+=a*(y[t]-z[k]); p[k]+=a*(q-p[k])
                f[k]=(1-a/2)*z[k]/p[k]
            else:
                if y[t]>0: z[k]+=a*(y[t]-z[k]); p[k]+=a*(1-p[k])
                else: p[k]-=a*p[k]
                f[k]=p[k]*z[k]
        q=1 if y[t]>0 else q+1
        out[t]=f[np.argmin(sse)]
    return out
def season(y,dept,woy,o):                   # department seasonal index from the full years before origin o (3-week smoothing, shrunk to 1)
    yrs=[(o-52*k+1,o-52*(k-1)+1) for k in (1,2,3) if o-52*k+1>=0]; I=np.ones((dept.max()+1,54)); 
    for d in range(dept.max()+1):
        s=y[dept==d].sum(0); r=np.zeros((len(yrs),52)); 
        for j,(a,b) in enumerate(yrs): r[j]=s[a:b]/s[a:b].mean()
        m=r.mean(0); m=(np.roll(m,1)+m+np.roll(m,-1))/3; I[d,:52]=m    # position 0 = 52 weeks before o+1
    return I[:,:52]
def run(st):
    z=np.load(st+'.npz'); k=np.load(f'pick_{st}.npy'); y=z['y'][k]; f=z['first'][k]; dp=z['dept'][k]; woy=z['woy']; N=len(y); F={}
    flat=lambda v: np.repeat(v[:,:,None],H,2)
    F['naive']=flat(np.stack([y[:,o] for o in O])); F['ma4']=flat(np.stack([y[:,o-3:o+1].mean(1) for o in O])); F['ma13']=flat(np.stack([y[:,o-12:o+1].mean(1) for o in O]))
    F['snaive']=np.stack([np.stack([y[:,o+h-52] for h in range(1,H+1)],1) for o in O])
    S=np.stack([ses_opt(y[i],f[i]) for i in range(N)]); F['ses']=flat(np.stack([S[:,o] for o in O]))
    for kd,nm in ((0,'sba'),(1,'tsb')): C=np.stack([croston(y[i],f[i],kd) for i in range(N)]); F[nm]=flat(np.stack([C[:,o] for o in O]))
    S2=np.stack([ses_fix(y[i],f[i],.1) for i in range(N)]); F['ses10']=flat(np.stack([S2[:,o] for o in O]))
    G=[]                                     # SES on department-deseasonalised level: level x index(target)/index(recent)
    for o in O:
        I=season(y,dp,woy,o); rec=I[:,-8:].mean(1); G.append(S[:,o][:,None]*(I[:,:H]/rec[:,None])[dp])
    F['sess']=np.stack(G)
    np.savez_compressed(f'fc_simple_{st}.npz',**{a:b.astype('f4') for a,b in F.items()})
if __name__=='__main__':
    for st in ('CA_1','TX_2','WI_3'): run(st); print(st)
