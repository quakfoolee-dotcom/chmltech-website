import json, numpy as np
from scipy.optimize import brentq
def w(name, fs, streams, results, oq):
    json.dump({"problem":name,"fully_specified":fs,"streams":streams,"results":results,"open_questions":oq},
              open(f"out/{name}.json","w"), indent=2)
def tot(s): return sum(s.values())

# M1
A2 = 100/(1-0.7*0.97)  # A2 = 100 + 0.97*0.7*A2
S1={"A":100.0,"B":0.0}; S2={"A":A2,"B":0.0}; S3={"A":0.7*A2,"B":0.3*A2}
S4={"A":0.03*S3["A"],"B":S3["B"]}; S5={"A":0.97*S3["A"],"B":0.0}
w("M1",True,dict(S1=S1,S2=S2,S3=S3,S4=S4,S5=S5),
  dict(S2_total=tot(S2),S5_total=tot(S5),S4_xB=S4["B"]/tot(S4),overall_conversion_A=(100-S4["A"])/100),[])

# M2 / generic loop with purge fraction p
def loop(FA,FI,X,p):
    A2=FA/(1-(1-p)*(1-X)); I2=FI/p
    S1={"A":FA,"B":0.0,"I":FI}; S2={"A":A2,"B":0.0,"I":I2}
    S3={"A":A2*(1-X),"B":A2*X,"I":I2}; S4={"A":0.0,"B":A2*X,"I":0.0}
    S5={"A":S3["A"],"B":0.0,"I":I2}
    S6={k:p*v for k,v in S5.items()}; S7={k:(1-p)*v for k,v in S5.items()}
    return dict(S1=S1,S2=S2,S3=S3,S4=S4,S5=S5,S6=S6,S7=S7)
f=lambda p: (lambda s: s["S2"]["I"]/tot(s["S2"])-0.10)(loop(98,2,0.25,p))
p=brentq(f,1e-6,1); s=loop(98,2,0.25,p)
w("M2",True,s,dict(purge_fraction=p,S2_total=tot(s["S2"]),S6_total=tot(s["S6"]),S4_total=tot(s["S4"]),
  overall_conversion_A=(98-s["S6"]["A"])/98),[])

# M3: iterate
r6=np.zeros(3); r9=np.zeros(3)
for _ in range(5000):
    S2v=np.array([100,0,0])+r6+r9
    a=S2v[0]*0.6; bf=S2v[1]+0.4*S2v[0]; b=0.9*bf; c=S2v[2]+0.1*bf
    S3v=np.array([a,b,c]); S6v=np.array([0.99*a,0.01*b,0]); S4v=S3v-S6v
    S5v=np.array([S4v[0],0.97*S4v[1],0]); S7v=S4v-S5v
    n9=0.4*S7v
    if np.max(abs(S6v-r6))+np.max(abs(n9-r9))<1e-13: break
    r6,r9=S6v,n9
S8v=0.6*S7v; S9v=0.4*S7v
d=lambda v: dict(zip("ABC",map(float,v)))
st=dict(S1=d([100,0,0]),S2=d(S2v),S3=d(S3v),S4=d(S4v),S5=d(S5v),S6=d(S6v),S7=d(S7v),S8=d(S8v),S9=d(S9v))
w("M3",True,st,dict(S2_total=S2v.sum(),S6_total=S6v.sum(),S9_total=S9v.sum(),S5_B=S5v[1],
  S5_xB=S5v[1]/S5v.sum(),yield_B=S5v[1]/100),[])

# M4 Rachford-Rice
z=np.array([.3,.45,.25]); K=np.array([3,1,.35]); c=["C3","nC4","nC5"]
rr=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
v=brentq(rr,1e-9,1-1e-9); x=z/(1+v*(K-1)); y=K*x
w("M4",True,dict(S1=dict(zip(c,map(float,100*z))),S2=dict(zip(c,map(float,100*v*y))),S3=dict(zip(c,map(float,100*(1-v)*x)))),
  dict(V_over_F=v,S2_total=100*v,S2_y_C3=y[0],S3_x_nC5=x[2]),[])

# M5
comp=["H2","N2","NH3","Ar","CH4"]
F1=1000*np.array([.7425,.2475,0,.003,.007])
def m5(p):
    S7=np.zeros(5)
    for _ in range(20000):
        S2=F1+S7; xi=0.18*S2[1]
        S3=S2+xi*np.array([-3,-1,2,0,0])
        gas=S3[[0,1,3,4]].sum(); nh3v=0.02/0.98*gas
        S5=np.array([S3[0],S3[1],nh3v,S3[3],S3[4]]); S4=np.array([0,0,S3[2]-nh3v,0,0])
        n7=(1-p)*S5
        if np.max(abs(n7-S7))<1e-11: break
        S7=n7
    return dict(S1=F1,S2=S2,S3=S3,S4=S4,S5=S5,S6=p*S5,S7=(1-p)*S5)
g=lambda p:(lambda s:(s["S2"][3]+s["S2"][4])/s["S2"].sum()-0.12)(m5(p))
p=brentq(g,0.005,0.9,xtol=1e-14); s=m5(p)
w("M5",True,{k:dict(zip(comp,map(float,v))) for k,v in s.items()},
  dict(purge_fraction=p,S2_total=s["S2"].sum(),S7_total=s["S7"].sum(),S4_NH3=s["S4"][2],S6_total=s["S6"].sum(),
  overall_conversion_N2=(F1[1]-s["S6"][1])/F1[1]),[])

# M6
comp=["H2","CO","CO2","CH3OH","H2O","CH4"]
F1=1000*np.array([.7,.2,.07,0,0,.03]); p=0.04
S7=np.zeros(6)
for _ in range(100000):
    S2=F1+S7; x1=0.3*S2[1]; x2=0.15*S2[2]
    S3=S2+x1*np.array([-2,-1,0,1,0,0])+x2*np.array([-3,0,-1,1,1,0])
    S4=np.array([0,0,0,S3[3],S3[4],0]); S5=S3-S4
    n7=(1-p)*S5
    if np.max(abs(n7-S7))<1e-11: break
    S7=n7
oq=[]
if S3[0]<0: oq.append("H2 negative")
s=dict(S1=F1,S2=S2,S3=S3,S4=S4,S5=S5,S6=p*S5,S7=(1-p)*S5)
w("M6",True,{k:dict(zip(comp,map(float,v))) for k,v in s.items()},
  dict(S2_total=S2.sum(),S7_total=s["S7"].sum(),S4_CH3OH=S4[3],S4_H2O=S4[4],S2_y_CH4=S2[5]/S2.sum(),
  carbon_efficiency=S4[3]/(F1[1]+F1[2])),oq)
print("M6 S3",S3)

# M7: underspecified
nul={"A":None,"B":None,"I":None}
st={"S1":{"A":95.0,"B":0.0,"I":5.0}}
for k in ["S2","S3","S4","S5","S6","S7"]: st[k]=dict(nul)
w("M7",False,st,dict(purge_fraction=None,S2_total=None,S4_total=None,overall_conversion_A=None),
 ["The purge specification 'set so that the loop runs at steady state' does not fix the purge fraction: any purge fraction 0 < p <= 1 gives a steady state (I in S2 = 5/p, A in S2 = 95/(1-0.8(1-p))). One more specification is needed, e.g. a target I mole fraction in S2, a purge flow, a purge fraction, or a required overall conversion. Flows other than S1 are left null.",
  "For reference, as a function of p: S2_total = 95/(0.2+0.8p) + 5/p, S4_total = 19/(0.2+0.8p), overall_conversion_A = 0.2/(0.2+0.8p). Only the limit p -> 0 (no purge) is excluded, since the inert would accumulate."])
