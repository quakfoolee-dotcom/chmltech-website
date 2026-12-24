"""After run.py: (1) the untouched networks on the very scenes of the site-practice tests, for a paired comparison; (2) a gentler recipe with 800 site picks, 1 in 8 of each batch from the site instead of half.  python3 practice2.py seed.  Writes out/practice2_{seed}.json."""
import sys, json, numpy as np
from run import *
seed=int(sys.argv[1]); nets={}; 
def fit2(p,D,D2,r,steps=500,lr=3e-4,k=16,bs=128):
    z=jax.tree.map(jnp.zeros_like,p); m,v=z,z
    for t in range(1,steps+1):
        a,b=cut(D,r.integers(0,len(D["y"]),bs-k),r),cut(D2,r.integers(0,len(D2["y"]),k),r); p,m,v=step(p,m,v,t,lr*.5*(1+np.cos(np.pi*t/steps))+1e-5,jnp.concatenate([a[0],b[0]]),jnp.concatenate([a[1],b[1]]))
    return p
for arm in ("clean","mech"):
    c=Cell(); r=np.random.default_rng([7,seed,len(arm)]); base=get(arm,seed); im,g,y=[],[],[]          # the same site picks as run.py's tune()
    for n in range(800):
        s=site(r); a=c.picture(s,r); im.append(norm(a)); q=choose(base,a)[:3]
        if n%2: q=(q[0]+r.normal(0,.006),q[1]+r.normal(0,.006),q[2]+r.normal(0,.25))
        g.append(q); y.append(c.grasp(s,*q))
    pass
    nets[arm+"_none"]=base; nets[arm+"_gentle"]=fit2(base,load(arm),dict(im=np.array(im),k=np.arange(800),g=np.array(g,np.float32),y=np.array(y)),np.random.default_rng([seed,801]))
H,Q=trials(Cell(),np.random.default_rng([98,seed]),site,400,nets,True); json.dump(dict(H=H,Q=Q),open(f"out/practice2_{seed}.json","w")); print(seed,{k:round(float(np.mean(v)),3) for k,v in H.items()},flush=True)
