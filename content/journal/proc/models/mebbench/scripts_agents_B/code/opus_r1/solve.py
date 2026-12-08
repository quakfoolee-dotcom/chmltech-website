import json, numpy as np
from scipy.optimize import brentq, fsolve
def r(x): return float(x)
def dump(name, d):
    json.dump(d, open(f"out/{name}.json","w"), indent=2)

# ---------- M8 ----------
def m8(p):
    I2 = 3/p; A2 = 0.85/0.15*I2
    # reactor equilibrium for given A2,I2
    f = lambda xi: xi*(A2+I2-xi) - 25*(A2-2*xi)**2
    xi = brentq(f, 0, A2/2*(1-1e-12))
    A3 = A2-2*xi
    return A2, I2, xi, A3
def m8res(p):
    A2,I2,xi,A3 = m8(p)
    return A2 - (97 + (1-p)*A3)
p = brentq(m8res, 1e-4, 0.9999)
A2,I2,xi,A3 = m8(p)
N3 = A2+I2-xi
S = {"S1":(97,0,3),"S2":(A2,0,I2),"S3":(A3,xi,I2),"S4":(0,xi,0),"S5":(A3,0,I2),
     "S6":(p*A3,0,p*I2),"S7":((1-p)*A3,0,(1-p)*I2)}
assert abs(xi/N3/(A3/N3)**2-25)<1e-8
dump("M8",{"problem":"M8","fully_specified":True,
 "streams":{k:dict(zip("ABI",map(r,v))) for k,v in S.items()},
 "results":{"purge_fraction":r(p),"S2_total":r(A2+I2),"S3_y_B":r(xi/N3),"S4_total":r(xi),
            "overall_conversion_A":r((97-p*A3)/97)},"open_questions":[]})
print("M8",p,A2+I2,xi/N3,xi,(97-p*A3)/97)

# ---------- M9 ----------
K = np.array([2.5,0.2,15.0]); F1 = np.array([100,0,2.0]); X=0.5; pf=0.05
def flash(z):
    N=z.sum(); zz=z/N
    g=lambda b: np.sum(zz*(K-1)/(1+b*(K-1)))
    b=brentq(g,1e-12,1-1e-12)
    x=zz/(1+b*(K-1)); y=K*x
    return b, b*N*y, (1-b)*N*x
def m9_iter(R):
    S2=F1+R; S3=S2+np.array([-X*S2[0],X*S2[0],0]); b,V,L=flash(S3)
    return S2,S3,b,V,L
R=np.zeros(3)
fun=lambda R: (1-pf)*m9_iter(R)[3]-R
R=fsolve(fun,np.array([50,10,30.0]),xtol=1e-13)
S2,S3,b,V,L=m9_iter(R)
S={"S1":F1,"S2":S2,"S3":S3,"S4":V,"S5":pf*V,"S6":(1-pf)*V,"S7":L}
print("M9 check",fun(R), F1.sum(), (pf*V+L).sum())
dump("M9",{"problem":"M9","fully_specified":True,
 "streams":{k:dict(zip("ABI",map(r,v))) for k,v in S.items()},
 "results":{"flash_V_over_F":r(b),"S2_total":r(S2.sum()),"S6_total":r(S["S6"].sum()),
   "S7_B":r(L[1]),"S7_A":r(L[0]),"S5_total":r(S["S5"].sum())},"open_questions":[]})
print("M9",b,S2.sum(),S["S6"].sum(),L[1],L[0],S["S5"].sum())

# ---------- M10 ---------- components A,B,C,D
def m10(rec):
    S2=np.array([100,0,0,0.0])+rec
    a=0.5*S2[0]; B=S2[1]+0.8*a; C=S2[2]+0.2*a; D=S2[3]+0.05*B; B*=0.95
    S3=np.array([S2[0]-a,B,C,D])
    S4=S3*np.array([.98,.02,0,0]); S5=S3-S4
    S6=S5*np.array([1,.96,.05,0]); S7=S5-S6
    S8=S7*np.array([0,.9,.8,0]); S9=S7-S8
    S10=0.3*S9; S11=0.7*S9
    return dict(S1=np.array([100,0,0,0.0]),S2=S2,S3=S3,S4=S4,S5=S5,S6=S6,S7=S7,S8=S8,S9=S9,S10=S10,S11=S11)
rec=np.zeros(4)
for i in range(2000):
    s=m10(rec); new=s["S4"]+s["S8"]+s["S10"]
    if np.max(abs(new-rec))<1e-13: break
    rec=new
s=m10(rec)
print("M10 iters",i)
dump("M10",{"problem":"M10","fully_specified":True,
 "streams":{k:dict(zip("ABCD",map(r,v))) for k,v in s.items()},
 "results":{"S2_total":r(s["S2"].sum()),"S4_total":r(s["S4"].sum()),"S8_total":r(s["S8"].sum()),
   "S10_total":r(s["S10"].sum()),"S6_B":r(s["S6"][1]),"S6_xB":r(s["S6"][1]/s["S6"].sum()),
   "yield_B":r(s["S6"][1]/100)},"open_questions":[]})
print("M10",{k:r(v.sum()) for k,v in s.items()}, s["S6"])

# ---------- M11 ---------- H2,CO,CO2,CH3OH,H2O,CH4
comps=["H2","CO","CO2","CH3OH","H2O","CH4"]
F1=1000*np.array([.70,.20,.07,0,0,.03])
def m11(p):
    # gas recycle loop, linear for fixed p: solve S2 gas
    # S5 = T(S2); S2 = F1 + (1-p) S5
    def reac(S2):
        e1=0.3*S2[1]; e2=0.15*S2[2]
        return S2+np.array([-2*e1-3*e2,-e1,-e2,e1+e2,e2,0])
    rec=np.zeros(6)
    for _ in range(5000):
        S2=F1+rec; S3=reac(S2); S5=S3*np.array([1,1,1,0,0,1]); new=(1-p)*S5
        if np.max(abs(new-rec))<1e-12: break
        rec=new
    S2=F1+rec; S3=reac(S2); S4=S3*np.array([0,0,0,1,1,0]); S5=S3-S4
    return dict(S1=F1,S2=S2,S3=S3,S4=S4,S5=S5,S6=p*S5,S7=(1-p)*S5)
g=lambda p: m11(p)["S2"][5]/m11(p)["S2"].sum()-0.15
for pp in [0.01,0.05,0.1,0.2,0.5,0.9]: print("M11 scan",pp,g(pp)+0.15)
p=brentq(g,0.005,0.99,xtol=1e-14)
s=m11(p)
H2bal=s["S2"][0]-s["S3"][0]
print("M11 H2 check", F1[0]-s["S6"][0], 2*(s["S2"][1]-s["S3"][1])+3*(s["S2"][2]-s["S3"][2]))
dump("M11",{"problem":"M11","fully_specified":True,
 "streams":{k:dict(zip(comps,map(r,v))) for k,v in s.items()},
 "results":{"purge_fraction":r(p),"S2_total":r(s["S2"].sum()),"S6_total":r(s["S6"].sum()),
   "S6_H2":r(s["S6"][0]),"S4_CH3OH":r(s["S4"][3]),"carbon_efficiency":r(s["S4"][3]/(F1[1]+F1[2]))},
 "open_questions":[]})
print("M11",p,s["S2"].sum(),s["S6"].sum(),s["S6"][0],s["S4"][3],s["S4"][3]/270)

# ---------- M12 ----------
def m12(p):
    I2=2/p; A2=98/(1-0.75*(1-p)); B=0.25*A2; A3=0.75*A2
    return dict(S1=(98,0,2),S2=(A2,0,I2),S3=(A3,B,I2),S4=(0,B,0),S5=(A3,0,I2),
                S6=(p*A3,0,p*I2),S7=((1-p)*A3,0,(1-p)*I2))
s=m12(0.08); xI=s["S2"][2]/sum(s["S2"])
# alt: I = 10% of S2
pa=brentq(lambda p: (2/p)/(2/p+98/(1-0.75*(1-p)))-0.10,1e-3,0.999)
sa=m12(pa)
print("M12 xI at 8%",xI,"alt p",pa,sum(sa["S2"]),sa["S4"][1],(98-sa["S6"][0])/98)
dump("M12",{"problem":"M12","fully_specified":False,
 "streams":{k:dict(zip("ABI",map(r,v))) for k,v in s.items()},
 "results":{"purge_fraction":0.08,"S2_total":r(sum(s["S2"])),"S4_total":r(s["S4"][1]),
   "overall_conversion_A":r((98-s["S6"][0])/98)},
 "open_questions":[
  f"Over-specified and inconsistent: the purge split (8.0% of S5) and the condition 'I is 10.0 mol% of S2' cannot both hold. With a purge fraction of 0.08, the I balance gives I in S2 = 2/0.08 = 25 kmol/h and S2 = {sum(s['S2']):.4f} kmol/h, so I is {xI*100:.4f} mol% of S2, not 10.0 mol%.",
  "Assumption used for the reported numbers: the splitter spec (purge fraction 0.080) is kept and the 10.0 mol% I condition is dropped, since the splitter setting is the direct equipment specification.",
  f"Alternative if the 10.0 mol% I condition is kept instead: purge_fraction = {pa:.6f}, S2_total = {sum(sa['S2']):.4f}, S4_total = {sa['S4'][1]:.4f}, overall_conversion_A = {(98-sa['S6'][0])/98:.6f} (kmol/h). Please confirm which specification governs."]})
