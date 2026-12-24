"""The written rule and the exact pose again, with the taught grip moved 12 mm towards the balance point (chosen on 300 other site scenes, where.py). Same scenes and pictures as run.py's tests.  Writes out/moved.json."""
import json, numpy as np
from run import *
NEW=(A[0]-.006,A[1]); D={}; c=Cell()
def shiftpt(p,a): return p[0]+np.cos(a)*(NEW[0]-TAUGHT[0]),p[1]+np.sin(a)*(NEW[0]-TAUGHT[0])
for ci,(k,i) in enumerate(CONDS):
    r=np.random.default_rng([99,ci]); mk=maker(k,i); n=600 if i is None else 200; H=dict(rule=[],perfect=[],rule_old=[])
    for t in range(n):
        s=mk(r); im=c.picture(s,r); x,y,a,_=rule(im); H["rule"].append(int(c.grasp(s,*shiftpt((x,y),a),a))); H["perfect"].append(int(c.grasp(s,*world(s,*NEW),s.yaw)))
        if t<60: H["rule_old"].append(int(c.grasp(s,x,y,a)))
    D[ci]=H; print(k,i,np.mean(H["rule"]).round(3),np.mean(H["perfect"]).round(3),flush=True)
json.dump(D,open("out/moved.json","w"))
