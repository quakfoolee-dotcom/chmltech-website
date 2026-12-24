"""Where on the part does each robot take hold, and which place would hold best at the site if the pose were known exactly?  Writes out/where.json."""
import json, numpy as np
from run import *
r=np.random.default_rng([97,0]); c=Cell(); nets={f"{a}_{s}":get(a,s) for a in ARMS for s in SEEDS}; O2={k:[] for k in nets}
off=[-.018,-.012,-.006,0,.006,.012,.018,.024]; HB={o:[] for o in off}; HS=[]
for i in range(300):
    s=site(r); im=c.picture(s,r)
    for k,p in nets.items():
        x,y,a,q=choose(p,im); dx,dy=x-s.x,y-s.y; px,py=np.cos(s.yaw)*dx+np.sin(s.yaw)*dy,-np.sin(s.yaw)*dx+np.cos(s.yaw)*dy; da=(a-s.yaw+np.pi/2)%np.pi-np.pi/2; O2[k].append((float(px),float(py),float(da)))
    for o in off: HB[o].append(int(c.grasp(s,*world(s,A[0]+o,A[1]),s.yaw)))
print("part: long leg centre",np.round(1000*np.array(A),1),"short",np.round(1000*np.array(B),1),"taught",np.round(1000*np.array(TAUGHT),1))
print({f"{1000*(A[0]+o):.1f}":round(float(np.mean(v)),3) for o,v in HB.items()})
for a in ARMS:
    M=np.concatenate([np.array(O2[f"{a}_{s}"]) for s in SEEDS]); d=np.hypot(M[:,0],M[:,1]); on=(abs(M[:,1]-A[1])<.012)&(abs(M[:,0]-A[0])<.035)&(abs(M[:,2])<.4); sh=(abs(M[:,0]-B[0])<.012)&(abs(M[:,1]-B[1])<.02)&(abs(M[:,2])>1.17); print(a,"long leg",on.mean().round(2),"short leg",sh.mean().round(2),"elsewhere",(1-on.mean()-sh.mean()).round(2),"x on long leg mm quartiles",np.round(1000*np.quantile(M[on,0],[.25,.5,.75]),1))
json.dump(dict(off=[1000*(A[0]+o) for o in off],held=[float(np.mean(HB[o])) for o in off],picks=O2),open("out/where.json","w"))
