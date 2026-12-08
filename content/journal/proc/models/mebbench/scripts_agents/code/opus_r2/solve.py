import json, numpy as np
from scipy.optimize import brentq, fsolve
OUT='/tmp/mebrun/code/opus_r2/out/'
def w(name, fs, streams, results, oq):
    def cl(v): return None if v is None else float(v)
    d={"problem":name,"fully_specified":fs,
       "streams":{s:{c:cl(v) for c,v in comp.items()} for s,comp in streams.items()},
       "results":{k:cl(v) for k,v in results.items()},"open_questions":oq}
    json.dump(d,open(OUT+name+'.json','w'),indent=2); print(name,json.dumps(d["results"]))

# M1
X=0.30; f=0.03
# A2 = 100 + (1-f)(1-X)A2
A2=100/(1-(1-f)*(1-X)); B3=X*A2; A3=(1-X)*A2
A4=f*A3; A5=A3-A4
S={"S1":{"A":100,"B":0},"S2":{"A":A2,"B":0},"S3":{"A":A3,"B":B3},"S4":{"A":A4,"B":B3},"S5":{"A":A5,"B":0}}
w("M1",True,S,{"S2_total":A2,"S5_total":A5,"S4_xB":B3/(A4+B3),"overall_conversion_A":(100-A4)/100},[])

# M2
def loop_AI(FA,FI,X,p):
    # A2 = FA + (1-p)(1-X)A2 ; I2 = FI + (1-p) I2
    A2=FA/(1-(1-p)*(1-X)); I2=FI/p; return A2,I2
X=0.25
p=brentq(lambda p:(lambda a,i:i/(a+i)-0.10)(*loop_AI(98,2,X,p)),1e-6,1)
A2,I2=loop_AI(98,2,X,p); A3=(1-X)*A2;B3=X*A2
S={"S1":{"A":98,"B":0,"I":2},"S2":{"A":A2,"B":0,"I":I2},"S3":{"A":A3,"B":B3,"I":I2},
   "S4":{"A":0,"B":B3,"I":0},"S5":{"A":A3,"B":0,"I":I2},"S6":{"A":p*A3,"B":0,"I":p*I2},"S7":{"A":(1-p)*A3,"B":0,"I":(1-p)*I2}}
w("M2",True,S,{"purge_fraction":p,"S2_total":A2+I2,"S6_total":p*(A3+I2),"S4_total":B3,"overall_conversion_A":(98-p*A3)/98},[])

# M3 (linear, solve by iteration)
A6=B6=B9=C9=0.0
for _ in range(10000):
    A2=100+A6; B2=B6+B9; C2=C9
    Bf=B2+0.4*A2; A3=0.6*A2; B3=0.9*Bf; C3=C2+0.1*Bf
    nA6=0.99*A3; nB6=0.01*B3
    A4=A3-nA6; B4=B3-nB6; C4=C3
    A5=A4; B5=0.97*B4; B7=B4-B5; C7=C4
    nB9=0.4*B7; nC9=0.4*C7
    if max(abs(nA6-A6),abs(nB6-B6),abs(nB9-B9),abs(nC9-C9))<1e-13: break
    A6,B6,B9,C9=nA6,nB6,nB9,nC9
A6,B6,B9,C9=nA6,nB6,nB9,nC9
S={"S1":{"A":100,"B":0,"C":0},"S2":{"A":A2,"B":B2,"C":C2},"S3":{"A":A3,"B":B3,"C":C3},
   "S4":{"A":A4,"B":B4,"C":C4},"S5":{"A":A5,"B":B5,"C":0},"S6":{"A":A6,"B":B6,"C":0},
   "S7":{"A":0,"B":B7,"C":C7},"S8":{"A":0,"B":0.6*B7,"C":0.6*C7},"S9":{"A":0,"B":B9,"C":C9}}
# check overall balance: A1 = A5 + B5 + B8 + C8
print("M3 bal",100-(A5+B5+0.6*B7+0.6*C7))
w("M3",True,S,{"S2_total":A2+B2+C2,"S6_total":A6+B6,"S9_total":B9+C9,"S5_B":B5,"S5_xB":B5/(A5+B5),"yield_B":B5/100},[])

# M4
z=np.array([.3,.45,.25]);K=np.array([3.0,1.0,.35])
rr=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
v=brentq(rr,1e-9,1-1e-9); x=z/(1+v*(K-1)); y=K*x
V=100*v;L=100-V; n=["C3","nC4","nC5"]
S={"S1":dict(zip(n,100*z)),"S2":dict(zip(n,V*y)),"S3":dict(zip(n,L*x))}
w("M4",True,S,{"V_over_F":v,"S2_total":V,"S2_y_C3":y[0],"S3_x_nC5":x[2]},[])

# M5
F=1000*np.array([.7425,.2475,0,.003,.007]) # H2 N2 NH3 Ar CH4
def m5(p):
    # unknown recycle vector r (5); solve linear-ish by iteration
    r=np.zeros(5)
    for _ in range(5000):
        s2=F+r; xi=0.18*s2[1]
        s3=s2+np.array([-3,-1,2,0,0])*xi
        g=s3[0]+s3[1]+s3[3]+s3[4]; nh3v=0.02/0.98*g
        s5=np.array([s3[0],s3[1],nh3v,s3[3],s3[4]])
        rn=(1-p)*s5
        if np.max(abs(rn-r))<1e-12: break
        r=rn
    s2=F+r; return s2,s3,s5
p=brentq(lambda p:(lambda s2:(s2[3]+s2[4])/s2.sum()-0.12)(m5(p)[0]),1e-4,0.9)
s2,s3,s5=m5(p); s4=s3[2]-s5[2]; s6=p*s5; s7=(1-p)*s5
c=["H2","N2","NH3","Ar","CH4"]; d=lambda a:dict(zip(c,a))
S={"S1":d(F),"S2":d(s2),"S3":d(s3),"S4":d([0,0,s4,0,0]),"S5":d(s5),"S6":d(s6),"S7":d(s7)}
print("M5 N bal", 2*F[1]-(2*s6[1]+s6[2]+s4), "H", 2*F[0]-(2*s6[0]+3*s6[2]+3*s4))
w("M5",True,S,{"purge_fraction":p,"S2_total":s2.sum(),"S7_total":s7.sum(),"S4_NH3":s4,"S6_total":s6.sum(),"overall_conversion_N2":(F[1]-s6[1])/F[1]},[])

# M6 H2 CO CO2 CH3OH H2O CH4
F=1000*np.array([.70,.20,.07,0,0,.03]); p=0.04
r=np.zeros(6)
for _ in range(100000):
    s2=F+r; x1=0.30*s2[1]; x2=0.15*s2[2]
    s3=s2+x1*np.array([-2,-1,0,1,0,0])+x2*np.array([-3,0,-1,1,1,0])
    s5=s3.copy(); s5[3]=s5[4]=0
    rn=(1-p)*s5
    if np.max(abs(rn-r))<1e-12: break
    r=rn
s2=F+r; s4=np.array([0,0,0,s3[3],s3[4],0]); s6=p*s5; s7=(1-p)*s5
print("M6 H2 in s5",s5[0], "C bal",F[1]+F[2]+F[5]-(s4[3]+s6[1]+s6[2]+s6[5]))
c=["H2","CO","CO2","CH3OH","H2O","CH4"]; d=lambda a:dict(zip(c,a))
S={"S1":d(F),"S2":d(s2),"S3":d(s3),"S4":d(s4),"S5":d(s5),"S6":d(s6),"S7":d(s7)}
w("M6",True,S,{"S2_total":s2.sum(),"S7_total":s7.sum(),"S4_CH3OH":s4[3],"S4_H2O":s4[4],"S2_y_CH4":s2[5]/s2.sum(),"carbon_efficiency":s4[3]/(F[1]+F[2])},[])

# M7: underspecified
N=None; nn={"A":None,"B":None,"I":None}
S={"S1":{"A":95,"B":0,"I":5}}
for k in ["S2","S3","S4","S5","S6","S7"]: S[k]=dict(nn)
S["S2"]["B"]=0.0; S["S4"]["A"]=0.0; S["S4"]["I"]=0.0
for k in ["S5","S6","S7"]: S[k]["B"]=0.0
# illustrate dependence
for pp in [0.05,0.1,0.2]:
    A2,I2=loop_AI(95,5,0.2,pp); print("M7 p",pp,"S2",A2+I2,"S4",0.2*A2)
w("M7",False,S,{"purge_fraction":None,"S2_total":None,"S4_total":None,"overall_conversion_A":None},
 ["The purge split is not specified. 'The purge is set so that the loop runs at steady state' does not fix it: any purge fraction 0 < S6/S5 <= 1 gives a steady state (I balance: I in S6 = 5 kmol/h for every purge fraction p, with I in S2 = 5/p). A design specification is missing, e.g. the purge fraction itself, the I mole fraction in S2 or S5, the overall conversion of A, or a product rate.",
  "With purge fraction p as the free variable: A in S2 = 95/(1-0.8(1-p)), I in S2 = 5/p, S4 = B = 0.2*A in S2, A in S6 = p*0.8*A in S2. Example p=0.10 gives S2_total=389.3 and S4_total=67.86 kmol/h; p=0.05 gives 495.8 and 79.17. Loop numbers are left null because no value is given; supply the missing specification to fix all flows."])
