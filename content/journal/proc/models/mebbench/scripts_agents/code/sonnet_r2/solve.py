import json, numpy as np
from scipy.optimize import brentq
def dump(name, fs, streams, results, oq):
    json.dump({"problem":name,"fully_specified":fs,"streams":streams,"results":results,"open_questions":oq},
              open(f"out/{name}.json","w"), indent=2)
def d(comps, v): return {c: float(x) for c,x in zip(comps,v)}
def loop(S1, react, sep, p):
    """linear loop: S2=S1+S7; S3=react(S2); (S4,S5)=sep(S3); S6=p S5; S7=(1-p)S5"""
    n=len(S1); T=np.zeros((n,n))
    for j in range(n):
        e=np.zeros(n); e[j]=1; T[:,j]=sep(react(e))[1]
    S2=np.linalg.solve(np.eye(n)-(1-p)*T, S1)
    S3=react(S2); S4,S5=sep(S3)
    return S2,S3,S4,S5,p*S5,(1-p)*S5

# M1
c=["A","B"]
S1=np.array([100.,0]); F=100/(0.3+0.03*0.7)
S2=np.array([F,0]); S3=np.array([0.7*F,0.3*F]); S4=np.array([0.03*0.7*F,0.3*F]); S5=np.array([0.97*0.7*F,0])
assert np.allclose(S2,S1+S5)
dump("M1",True,{f"S{i+1}":d(c,s) for i,s in enumerate([S1,S2,S3,S4,S5])},
 {"S2_total":S2.sum(),"S5_total":S5.sum(),"S4_xB":S4[1]/S4.sum(),"overall_conversion_A":(100-S4[0])/100},[])

# M2 / M7 generic
c=["A","B","I"]
def mk(X):
    def react(x): return np.array([x[0]*(1-X), x[1]+x[0]*X, x[2]])
    def sep(x): return np.array([0,x[1],0.]), np.array([x[0],0,x[2]])
    return react,sep
react,sep=mk(0.25); S1=np.array([98.,0,2])
f=lambda p: loop(S1,react,sep,p)[0][2]/loop(S1,react,sep,p)[0].sum()-0.10
p=brentq(f,1e-4,1-1e-9,xtol=1e-14)
S2,S3,S4,S5,S6,S7=loop(S1,react,sep,p)
assert np.allclose(S2,S1+S7)
dump("M2",True,{f"S{i+1}":d(c,s) for i,s in enumerate([S1,S2,S3,S4,S5,S6,S7])},
 {"purge_fraction":p,"S2_total":S2.sum(),"S6_total":S6.sum(),"S4_total":S4.sum(),"overall_conversion_A":(98-S6[0])/98},[])

# M3
c=["A","B","C"]
S1=np.array([100.,0,0])
def react(x):
    A=x[0]*0.6; B=x[1]+0.4*x[0]; r=0.1*B
    return np.array([A,B-r,x[2]+r])
def lin(S2):
    S3=react(S2)
    S6=np.array([0.99*S3[0],0.01*S3[1],0]); S4=S3-S6
    S5=np.array([S4[0],0.97*S4[1],0]); S7=S4-S5
    S9=0.4*S7; S8=0.6*S7
    return S3,S4,S5,S6,S7,S8,S9
n=3;T=np.zeros((3,3))
for j in range(3):
    e=np.zeros(3);e[j]=1; r=lin(e); T[:,j]=r[3]+r[6]
S2=np.linalg.solve(np.eye(3)-T,S1)
S3,S4,S5,S6,S7,S8,S9=lin(S2)
assert np.allclose(S2,S1+S6+S9)
dump("M3",True,{"S1":d(c,S1),"S2":d(c,S2),"S3":d(c,S3),"S4":d(c,S4),"S5":d(c,S5),"S6":d(c,S6),"S7":d(c,S7),"S8":d(c,S8),"S9":d(c,S9)},
 {"S2_total":S2.sum(),"S6_total":S6.sum(),"S9_total":S9.sum(),"S5_B":S5[1],"S5_xB":S5[1]/S5.sum(),"yield_B":S5[1]/100},[])

# M4
c=["C3","nC4","nC5"]; z=np.array([.3,.45,.25]); K=np.array([3,1,.35])
rr=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
v=brentq(rr,1e-9,1-1e-9,xtol=1e-14)
x=z/(1+v*(K-1)); y=K*x
S1=100*z; S2=100*v*y; S3=100*(1-v)*x
assert np.allclose(S1,S2+S3)
dump("M4",True,{"S1":d(c,S1),"S2":d(c,S2),"S3":d(c,S3)},
 {"V_over_F":v,"S2_total":S2.sum(),"S2_y_C3":y[0],"S3_x_nC5":x[2]},[])

# M5
c=["H2","N2","NH3","Ar","CH4"]
S1=1000*np.array([.7425,.2475,0,.003,.007])
def react(x):
    e=0.18*x[1]; return np.array([x[0]-3*e,x[1]-e,x[2]+2*e,x[3],x[4]])
def sep(x):
    inert=x[0]+x[1]+x[3]+x[4]; n5=0.02/0.98*inert
    return np.array([0,0,x[2]-n5,0,0]), np.array([x[0],x[1],n5,x[3],x[4]])
def f(p):
    S2=loop(S1,react,sep,p)[0]; return (S2[3]+S2[4])/S2.sum()-0.12
p=brentq(f,1e-4,0.9,xtol=1e-14)
S2,S3,S4,S5,S6,S7=loop(S1,react,sep,p)
assert np.allclose(S2,S1+S7) and S4[2]>0
dump("M5",True,{f"S{i+1}":d(c,s) for i,s in enumerate([S1,S2,S3,S4,S5,S6,S7])},
 {"purge_fraction":p,"S2_total":S2.sum(),"S7_total":S7.sum(),"S4_NH3":S4[2],"S6_total":S6.sum(),"overall_conversion_N2":(S1[1]-S6[1])/S1[1]},[])
print("M5",p,S2.sum(),S4[2])

# M6
c=["H2","CO","CO2","CH3OH","H2O","CH4"]
S1=1000*np.array([.7,.2,.07,0,0,.03])
def react(x):
    r1=0.3*x[1]; r2=0.15*x[2]
    return np.array([x[0]-2*r1-3*r2,x[1]-r1,x[2]-r2,x[3]+r1+r2,x[4]+r2,x[5]])
def sep(x): return np.array([0,0,0,x[3],x[4],0.]), np.array([x[0],x[1],x[2],0,0,x[5]])
S2,S3,S4,S5,S6,S7=loop(S1,react,sep,0.04)
assert np.allclose(S2,S1+S7) and S3.min()>=0
dump("M6",True,{f"S{i+1}":d(c,s) for i,s in enumerate([S1,S2,S3,S4,S5,S6,S7])},
 {"S2_total":S2.sum(),"S7_total":S7.sum(),"S4_CH3OH":S4[3],"S4_H2O":S4[4],"S2_y_CH4":S2[5]/S2.sum(),"carbon_efficiency":S4[3]/270},[])
print("M6",S2.sum(),S4[3],S4[4])

# M7: underspecified; no purge fraction or inert limit
c=["A","B","I"]
oq=["Not fully specified: one degree of freedom remains. The purge fraction (S6/S5) is not given, and no inert concentration limit (as in M2, where I = 10 mol% in S2) is given. 'Set so that the loop runs at steady state' is true for any purge fraction p > 0, because I leaves only through the purge: I in S6 = 5 kmol/h, so S5 I = 5/p, S2 total follows from p, and A in S2 = (95)/(0.2+0.8p). Any p in (0,1] closes the balance.",
    "Needed: purge fraction, or the maximum I mole fraction in S2/S5, or the purge flow S6. Numbers left as null. Invariant results independent of p: S4_total = B made = 0.2*A in S2 = 95*0.2/(0.2+0.8p) -> at full conversion of A overall (p->0) S4 -> 95; in general S4_total = 19/(0.2+0.8p)... (depends on p)."]
oq[1]="Needed: purge fraction, or the maximum I mole fraction in S2/S5, or the purge flow S6. All numbers left as null because they depend on p. Note that B in S4 equals A consumed = 95 - A in S6, so overall_conversion_A and S4_total both vary with p."
nul={k:None for k in c}
dump("M7",False,{f"S{i}":dict(nul) for i in range(1,8)},
 {"purge_fraction":None,"S2_total":None,"S4_total":None,"overall_conversion_A":None},oq)
