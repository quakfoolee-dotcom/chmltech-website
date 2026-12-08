import json, numpy as np
from scipy.optimize import fsolve, brentq
def w(name, spec, streams, results, oq):
    json.dump({"problem":name,"fully_specified":spec,"streams":streams,"results":results,"open_questions":oq},open(f"out/{name}.json","w"),indent=1)

# M8
def m8(v):
    I2,xi=v; A2=I2*0.85/0.15; phi=3/I2; A3=A2-2*xi; N=A2+I2-xi
    return [97-phi*A3-2*xi, xi*N-25*A3**2]
best=None
for g in [(20,10),(50,20),(100,40),(30,5),(200,40)]:
    s,info,ier,_=fsolve(m8,g,full_output=True,xtol=1e-13)
    if ier==1: print("M8 sol",s); best=best if best is not None else s
I2,xi=best; A2=I2*0.85/0.15; phi=3/I2; A3=A2-2*xi; N=A2+I2-xi
S2=dict(A=A2,B=0.0,I=I2); S3=dict(A=A3,B=xi,I=I2); S4=dict(A=0.0,B=xi,I=0.0); S5=dict(A=A3,B=0.0,I=I2)
S6={k:phi*v for k,v in S5.items()}; S7={k:(1-phi)*v for k,v in S5.items()}
print("check mix",S2['A']-(97+S7['A']), S2['I']-(3+S7['I']), "eq",xi*N/A3**2)
w("M8",True,{"S1":dict(A=97.0,B=0.0,I=3.0),"S2":S2,"S3":S3,"S4":S4,"S5":S5,"S6":S6,"S7":S7},
  dict(purge_fraction=phi,S2_total=A2+I2,S3_y_B=xi/N,S4_total=xi,overall_conversion_A=(97-S6['A'])/97),[])

# M9
K=dict(A=2.5,B=0.2,I=15.0)
def flash(F):
    z={k:F[k]/sum(F.values()) for k in F}
    f=lambda V: sum(z[k]*(K[k]-1)/(1+V*(K[k]-1)) for k in z)
    V=brentq(f,1e-9,1-1e-9); x={k:z[k]/(1+V*(K[k]-1)) for k in z}
    return V,x
def loop9(rec):
    S2={"A":100+rec["A"],"B":rec["B"],"I":2+rec["I"]}
    S3={"A":0.5*S2["A"],"B":S2["B"]+0.5*S2["A"],"I":S2["I"]}
    F=sum(S3.values()); V,x=flash(S3); L=F*(1-V)
    S4={k:K[k]*x[k]*V*F/ (1) if False else K[k]*x[k]*V*F for k in S3}
    S7={k:x[k]*L for k in S3}
    return S2,S3,S4,S7
rec={"A":0,"B":0,"I":0}
for i in range(2000):
    S2,S3,S4,S7=loop9(rec); new={k:0.95*S4[k] for k in S4}
    if max(abs(new[k]-rec[k]) for k in rec)<1e-14: rec=new;break
    rec=new
S2,S3,S4,S7=loop9(rec); F=sum(S3.values()); V=sum(S4.values())/F
S5={k:0.05*v for k,v in S4.items()}; S6={k:0.95*v for k,v in S4.items()}
print("M9 closure",{k:S3[k]-S4[k]-S7[k] for k in S3},{k:S2[k]-(dict(A=100,B=0,I=2)[k]+S6[k]) for k in S2})
w("M9",True,{"S1":dict(A=100.0,B=0.0,I=2.0),"S2":S2,"S3":S3,"S4":S4,"S5":S5,"S6":S6,"S7":S7},
  dict(flash_V_over_F=V,S2_total=sum(S2.values()),S6_total=sum(S6.values()),S7_B=S7['B'],S7_A=S7['A'],S5_total=sum(S5.values())),[])

# M10 linear: unknown S2 (A,B,C,D)
def m10(v):
    A,B,C,D=v
    r=0.5*A; Ab=A-r; Bp=B+0.8*r; Cp=C+0.2*r; rd=0.05*Bp; B3=Bp-rd; D3=D+rd
    S3=np.array([Ab,B3,Cp,D3])
    S4=np.array([.98*S3[0],.02*S3[1],0,0]); S5=S3-S4
    S6=np.array([S5[0],.96*S5[1],.05*S5[2],0]); S7=S5-S6
    S8=np.array([0,.9*S7[1],.8*S7[2],0]); S9=S7-S8
    S10=.3*S9; S11=.7*S9
    return S3,S4,S5,S6,S7,S8,S9,S10,S11
def res(v):
    S=m10(v); return np.array(v)-(np.array([100,0,0,0])+S[1]+S[5]+S[7])
v=fsolve(res,[200,10,10,10],xtol=1e-13); S3,S4,S5,S6,S7,S8,S9,S10,S11=m10(v)
print("M10 res",res(v))
c=lambda a:dict(zip("ABCD",map(float,a)))
st={"S1":c([100,0,0,0]),"S2":c(v),"S3":c(S3),"S4":c(S4),"S5":c(S5),"S6":c(S6),"S7":c(S7),"S8":c(S8),"S9":c(S9),"S10":c(S10),"S11":c(S11)}
w("M10",True,st,dict(S2_total=v.sum(),S4_total=S4.sum(),S8_total=S8.sum(),S10_total=S10.sum(),S6_B=S6[1],S6_xB=S6[1]/S6.sum(),yield_B=S6[1]/100),[])

# M11
comps=["H2","CO","CO2","CH3OH","H2O","CH4"]
S1=dict(H2=700.,CO=200.,CO2=70.,CH3OH=0.,H2O=0.,CH4=30.)
def m11(I2):  # CH4 in S2 = I2; S2 = I2/0.15 ; recycle comps unknown -> solve linear in recycle fraction phi
    pass
def calc(phi):
    # iterate recycle
    rec=dict.fromkeys(comps,0.)
    for _ in range(5000):
        S2={k:S1[k]+rec[k] for k in comps}
        r1=0.3*S2["CO"]; r2=0.15*S2["CO2"]
        S3=dict(S2); S3["CO"]-=r1; S3["CO2"]-=r2; S3["H2"]-=2*r1+3*r2; S3["CH3OH"]+=r1+r2; S3["H2O"]+=r2
        S5={k:(S3[k] if k in("H2","CO","CO2","CH4") else 0.) for k in comps}
        new={k:(1-phi)*S5[k] for k in comps}
        if max(abs(new[k]-rec[k]) for k in comps)<1e-13: rec=new;break
        rec=new
    S2={k:S1[k]+rec[k] for k in comps}; return S2,S3,S5
g=lambda phi: calc(phi)[0]["CH4"]/sum(calc(phi)[0].values())-0.15
phi=brentq(g,0.02,0.9,xtol=1e-14)
S2,S3,S5=calc(phi); S4={k:(S3[k] if k in("CH3OH","H2O") else 0.) for k in comps}
S6={k:phi*S5[k] for k in comps}; S7={k:(1-phi)*S5[k] for k in comps}
print("M11 phi",phi,[g(p) for p in (0.03,0.1,0.3,0.6)], min(S3.values()))
w("M11",True,{"S1":S1,"S2":S2,"S3":S3,"S4":S4,"S5":S5,"S6":S6,"S7":S7},
  dict(purge_fraction=phi,S2_total=sum(S2.values()),S6_total=sum(S6.values()),S6_H2=S6["H2"],S4_CH3OH=S4["CH3OH"],carbon_efficiency=S4["CH3OH"]/270.),[])

# M12 : overspecified. Option 1: purge 8% given (drop 10%); Option 2: I=10% (drop 8%)
def m12(phi):
    # I: 2 = phi*I5, I5=I2 ; A2=98+(1-phi)*0.75*A2
    A2=98/(1-(1-phi)*0.75); I2=2/phi
    return A2,I2
A2,I2=m12(0.08); print("opt1 I frac",I2/(A2+I2))
# option 2: I2=25 /... S2 total 10% I: I2=2/phi, A2=98/(1-.75(1-phi)), I2/(A2+I2)=.1
f=lambda p:(lambda a,i:i/(a+i)-0.1)(*m12(p)); p2=brentq(f,0.01,0.99); print("opt2 phi",p2)
def build(phi):
    A2,I2=m12(phi); S2=dict(A=A2,B=0.,I=I2); S3=dict(A=.75*A2,B=.25*A2,I=I2)
    S4=dict(A=0.,B=.25*A2,I=0.); S5=dict(A=.75*A2,B=0.,I=I2)
    S6={k:phi*v for k,v in S5.items()}; S7={k:(1-phi)*v for k,v in S5.items()}
    return dict(S1=dict(A=98.,B=0.,I=2.),S2=S2,S3=S3,S4=S4,S5=S5,S6=S6,S7=S7),dict(purge_fraction=phi,S2_total=A2+I2,S4_total=S4["B"],overall_conversion_A=(98-S6["A"])/98)
st,r=build(0.08); st2,r2=build(p2)
oq=[f"Problem is over-specified and inconsistent: the 8.0% purge fraction and I = 10.0 mol% of S2 cannot both hold. With the 8% purge, the inert balance (2 kmol/h I leaves in S6) gives I in S2 = {I2:.4f} kmol/h and S2 = {A2+I2:.4f} kmol/h, so I is {100*I2/(A2+I2):.3f} mol% of S2, not 10.0%.",
"Numbers reported assume the 8.0% purge fraction is correct and the 10.0 mol% inert target is dropped.",
f"Alternative assumption (keep I = 10 mol% of S2, drop the 8% purge): purge_fraction={p2:.6f}, S2_total={r2['S2_total']:.4f}, S4_total={r2['S4_total']:.4f}, overall_conversion_A={r2['overall_conversion_A']:.6f}.",
"Please confirm which specification is intended."]
w("M12",False,st,r,oq)
print(r,r2)
