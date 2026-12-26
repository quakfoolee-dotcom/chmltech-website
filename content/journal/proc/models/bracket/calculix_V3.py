"""The bracket in other software: own mesh and loads, CalculiX (command ccx) with second-order triangles for stress, shells for buckling and solid wedges for the free form (paper B5, V3, Dec 26 2026).
Written for a further check of the model and text. Run after checks_V2.py: python3 calculix_V3.py  (a few minutes)"""
import gmsh,numpy as np,subprocess,re,json,sys,os
E,NU=200e3,.3;L=300.;P=12000.
def low(x,d): 
    A=np.array([[0,0,1],[150**2,150,1],[300**2,300,1]]);c=np.linalg.solve(A,-np.array(d[:3]));return np.polyval(c,x)
def geomesh(outer,circ,hs,hf,polyholes=()):
    if not gmsh.isInitialized(): gmsh.initialize(interruptible=False)
    gmsh.option.setNumber("General.Terminal",0);gmsh.clear();o=gmsh.model.occ
    pl=lambda q:o.addCurveLoop([o.addLine(a,b) for a,b in (lambda p:zip(p,p[1:]+p[:1]))([o.addPoint(x,y,0) for x,y in q])])
    f=o.addPlaneSurface([pl(outer)]+[pl(h) for h in polyholes]+[o.addCurveLoop([o.addCircle(a,b,0,r)]) for a,b,r in circ]);o.synchronize()
    F=gmsh.model.mesh.field;F.add("Distance",1);cv=[c for _,c in gmsh.model.getEntities(1) if polyholes or gmsh.model.getType(1,c)=="Circle"];F.setNumbers(1,"CurvesList",cv);F.setNumber(1,"Sampling",200)
    F.add("Threshold",2);[F.setNumber(2,k,v) for k,v in(("InField",1),("SizeMin",hf),("SizeMax",hs),("DistMin",2),("DistMax",30))];F.setAsBackgroundMesh(2)
    for k in("MeshSizeFromPoints","MeshSizeExtendFromBoundary","MeshSizeFromCurvature"):gmsh.option.setNumber("Mesh."+k,0)
    gmsh.model.mesh.generate(2);gmsh.model.mesh.setOrder(2)
    t,x,_=gmsh.model.mesh.getNodes();x=x.reshape(-1,3)[:,:2];T=gmsh.model.mesh.getElementsByType(9)[1].reshape(-1,6).astype(int);u,i=np.unique(T,return_inverse=True);pos={int(a):k for k,a in enumerate(t)}
    X=x[[pos[int(a)] for a in u]];T=i.reshape(T.shape);v=X[T];p_=v[:,1]-v[:,0];q_=v[:,2]-v[:,0];a=p_[:,0]*q_[:,1]-p_[:,1]*q_[:,0];T[a<0]=T[a<0][:,[0,2,1,5,4,3]];return X,T
def load(X,T,pin,power=1,half=np.pi/2):
    a,b,r=pin;on=abs(np.hypot(X[:,0]-a,X[:,1]-b)-r)<.02;f=np.zeros((len(X),2))
    for e in T:
        for i,j,m in((0,1,3),(1,2,4),(2,0,5)):
            n=[e[i],e[j],e[m]]
            if on[n].all():
                for s,w in((-.7745966692,5/9),(0,8/9),(.7745966692,5/9)):
                    N=np.array([s*(s-1)/2,s*(s+1)/2,1-s*s]);dN=np.array([s-.5,s+.5,-2*s]);x=N@X[n];J=np.hypot(*(dN@X[n]));nn=np.array([x[0]-a,x[1]-b])/r
                    th=np.arccos(np.clip(-nn[1],-1,1)); 
                    if th<half: f[n]+=np.outer(N,nn)*(np.cos(th*np.pi/2/half)**power if power else 1)*w*J
    f*=P/-f[:,1].sum();f[:,0]-=0;return f,on
def deck(name,X,T,t,f,kind,fixw=None):
    s=["*NODE,NSET=ALLN"]+[f"{i+1},{x:.8f},{y:.8f},0" for i,(x,y) in enumerate(X)]+[f"*ELEMENT,TYPE={'CPS6' if kind=='s' else 'S6'},ELSET=EA"]+[f"{k+1},"+",".join(str(n+1) for n in e) for k,e in enumerate(T)]
    s+=["*MATERIAL,NAME=ST","*ELASTIC",f"{E},{NU}",f"*{'SOLID' if kind=='s' else 'SHELL'} SECTION,ELSET=EA,MATERIAL=ST",f"{t}","*NSET,NSET=WELD"]+[f"{i+1}," for i in np.where(X[:,0]<1e-6)[0]]+["*BOUNDARY","WELD,1,2" if kind=='s' else "WELD,1,6"]
    if fixw is not None: s+=[f"{i+1},3,3" for i in fixw]
    s+=["*STEP"]+(["*STATIC"] if kind=='s' else ["*BUCKLE","3"])+["*CLOAD"]+[f"{i+1},{k+1},{f[i,k]:.8e}" for i in range(len(X)) for k in(0,1) if abs(f[i,k])>1e-9]
    if kind=='s': s+=["*EL PRINT,ELSET=EA","S","*NODE PRINT,NSET=ALLN","U"]
    s+=["*END STEP"];open(name+".inp","w").write("\n".join(s)+"\n");r=subprocess.run(["ccx",name],capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS="1"));return open(name+".dat").read()
def stress(X,T,t,f,pin,name="s"):
    d=deck(name,X,T,t,f,'s');A,Bk=d.split("displacements");S=np.array([[float(v) for v in l.split()] for l in A.splitlines() if len(l.split())==8 and l.split()[0].isdigit()]);U=np.array([[float(v) for v in l.split()] for l in Bk.splitlines()[1:] if len(l.split())==4 and l.split()[0].isdigit()])
    S=S[(S[:,1]>3)&(S[:,1]<7)];sx,sy,sz,sxy=S[:,2],S[:,3],S[:,4],S[:,5];vm=np.sqrt(sx**2-sx*sy+sy**2+3*sxy**2);e=S[:,0].astype(int)-1
    G=np.array([[1/6,1/6],[2/3,1/6],[1/6,2/3]])[S[:,1].astype(int)-4];l1=1-G.sum(1);l=np.c_[l1,G];N=np.c_[l*(2*l-1),4*l[:,0]*l[:,1],4*l[:,1]*l[:,2],4*l[:,2]*l[:,0]];xy=np.einsum('ij,ijk->ik',N,X[T[e]])
    far=xy[:,0]>6;k=np.argmax(np.where(far,vm,0));w=np.argmax(np.where(far,0,vm));pm=np.hypot(xy[:,0]-pin[0],xy[:,1]-pin[1])>pin[2]+6
    k2=np.argmax(np.where(far&pm,vm,0));nb=np.argmin(np.hypot(X[:,0]-pin[0],X[:,1]-pin[1]+pin[2]));ip=np.zeros(1)
    v=X[T];return dict(peak=vm[k],at=xy[k].round(1).tolist(),weld6=vm[w],weldat=xy[w].round(1).tolist(),notpin=vm[k2],npat=xy[k2].round(1).tolist(),defl=-U[nb,2],n=len(T))
def buckle(X,T,t,f,fixw=None,name="b"):
    d=deck(name,X,T,t,f,'b',fixw);return [float(l.split()[1]) for l in d.splitlines() if len(l.split())==2 and l.split()[0].isdigit()]
def simple(d,hs=9,hf=2.2):
    pin=(270.,low(270.,d)/2,12.);x=np.linspace(0,300,61);X,T=geomesh([(0.,0.)]+[(a,low(a,d)) for a in x]+[(300.,0.)],[(75.,low(75.,d)/2,d[3]),(175.,low(175.,d)/2,d[4]),pin],hs,hf);return X,T,pin
def free(hs=7,hf=2.2):
    q=min(json.load(open('topo_V1.json')),key=lambda r:r['fine']['mass']);pin=(270.,-39.,12.);X,T=geomesh(q['outline'],[pin],hs,hf,[h for h in q['holes']]);return X,T,pin,q['fine']['t']

# true 3D: extrude the quadratic triangle mesh into C3D15 wedges, 2 layers
def solid(X,T,t,f,nl=2):
    n=len(X);Z=np.linspace(-t/2,t/2,2*nl+1);s=["*NODE"]+[f"{k*n+i+1},{x:.8f},{y:.8f},{z:.8f}" for k,z in enumerate(Z) for i,(x,y) in enumerate(X)]+["*ELEMENT,TYPE=C3D15,ELSET=EA"];c=0
    for l in range(nl):
        a,m,h=2*l*n,(2*l+1)*n,(2*l+2)*n
        for e in T:
            c+=1;q=[a+e[0],a+e[1],a+e[2],h+e[0],h+e[1],h+e[2],a+e[3],a+e[4],a+e[5],h+e[3],h+e[4],h+e[5],m+e[0],m+e[1],m+e[2]];s+=[f"{c},"+",".join(str(v+1) for v in q[:14])+",",f"{q[14]+1}"]
    s+=["*MATERIAL,NAME=ST","*ELASTIC",f"{E},{NU}","*SOLID SECTION,ELSET=EA,MATERIAL=ST","*BOUNDARY"]
    corner=set(np.unique(T[:,:3]));used=lambda k,i:(k%2==0) or i in corner
    s+=[f"{k*n+i+1},1,3" for k in range(len(Z)) for i in np.where(X[:,0]<1e-6)[0] if used(k,i)]
    w=np.zeros(len(Z));
    for l in range(nl): w[2*l]+=1/6/nl;w[2*l+1]+=4/6/nl;w[2*l+2]+=1/6/nl
    s+=["*STEP","*BUCKLE","2","*CLOAD"]
    for i in np.where(abs(f).sum(1)>1e-9)[0]:
        ww=w if i in corner else np.where(np.arange(len(Z))%2==0,1,0)/(nl+1)
        s+=[f"{k*n+i+1},{d+1},{f[i,d]*ww[k]:.8e}" for k in range(len(Z)) if ww[k]>0 for d in(0,1)]
    s+=["*END STEP"];open("v.inp","w").write("\n".join(s)+"\n");subprocess.run(["ccx","v"],capture_output=True,env=dict(os.environ,OMP_NUM_THREADS="1"));return [float(l.split()[1]) for l in open("v.dat") if len(l.split())==2 and l.split()[0].isdigit()]

if __name__ == "__main__":
    R = json.load(open("results_V1.json")); best = min(R["ref"], key=lambda a: a["y"][0])["d"]
    for nm, d in (("first sketch", R["start"]["d"]), ("best simple shape", best)):
        for hf in (2.2, 1.0): X, T, p = simple(d, 5, hf); f, on = load(X, T, p); r = stress(X, T, d[5], f, p); print(nm, "mesh", hf, "stress %.1f MPa, deflection %.4f mm" % (r["peak"], r["defl"]), flush=True)
        X, T, p = simple(d, 9, 2.2); f, on = load(X, T, p); rim = np.where(on)[0]; pt = [int(np.argmin(np.where(on, X[:, 1], 1e9)))]; print("   buckling factor: free %.2f, held flat %.2f, held at the lowest point %.2f" % tuple(buckle(X, T, d[5], f, w)[0] for w in (None, rim, pt)), flush=True)
    X, T, p, t = free(6, 3.5); f, on = load(X, T, p); print("free form, pin free: shells %.2f, solids %.2f" % (buckle(X, T, t, f)[0], solid(X, T, t, f, 2)[0]))
