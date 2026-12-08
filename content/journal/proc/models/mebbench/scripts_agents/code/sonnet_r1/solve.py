import json, numpy as np
from scipy.optimize import brentq, fsolve
def W(name, fs, streams, results, oq):
    json.dump({"problem":name,"fully_specified":fs,"streams":streams,"results":results,"open_questions":oq},open(f"out/{name}.json","w"),indent=1)
def tot(d): return sum(d.values())

# M1
def m1():
    # A2 = 100 + 0.97*0.7*A2
    A2=100/(1-0.97*0.7)
    S2={"A":A2,"B":0.0}
    # B in S2 is zero (recycle pure A)
    S3={"A":0.7*A2,"B":0.3*A2}
    S4={"A":0.03*S3["A"],"B":S3["B"]}
    S5={"A":0.97*S3["A"],"B":0.0}
    S1={"A":100.0,"B":0.0}
    r={"S2_total":tot(S2),"S5_total":tot(S5),"S4_xB":S4["B"]/tot(S4),"overall_conversion_A":(100-S4["A"])/100}
    W("M1",True,{"S1":S1,"S2":S2,"S3":S3,"S4":S4,"S5":S5},r,[])
m1()

def loop_AB(name,FA,FI,X,target_I=None,purge=None,oq=None):
    def build(p):
        # unknown S2 A (a) ; I2 = i. S3: A=(1-X)a, I=i. S5 same. S7=(1-p)S5, S6=p S5
        # I: FI + (1-p) i = i -> i = FI/p ; A: FA + (1-p)(1-X)a = a
        i=FI/p; a=FA/(1-(1-p)*(1-X)); return a,i
    if purge is None:
        f=lambda p: (lambda a,i: i/(a+i)-target_I)(*build(p))
        purge=brentq(f,1e-6,1-1e-9)
    p=purge; a,i=build(p)
    S1={"A":FA,"B":0.0,"I":FI}
    S2={"A":a,"B":0.0,"I":i}
    S3={"A":(1-X)*a,"B":X*a,"I":i}
    S4={"A":0.0,"B":X*a,"I":0.0}
    S5={"A":(1-X)*a,"B":0.0,"I":i}
    S6={k:p*v for k,v in S5.items()}; S7={k:(1-p)*v for k,v in S5.items()}
    st={"S1":S1,"S2":S2,"S3":S3,"S4":S4,"S5":S5,"S6":S6,"S7":S7}
    r={"purge_fraction":p,"S2_total":tot(S2),"S4_total":tot(S4),"overall_conversion_A":(FA-S6["A"])/FA}
    if name=="M2": r["S6_total"]=tot(S6)
    return st,r
st,r=loop_AB("M2",98,2,0.25,target_I=0.10)
W("M2",True,st,{k:r[k] for k in ["purge_fraction","S2_total","S6_total","S4_total","overall_conversion_A"]},[])
# M7: purge not specified; assume I=10% of S2 as in M2
st,r=loop_AB("M7",95,5,0.20,target_I=0.10)
oq=["Purge fraction is not specified: 'set so that the loop runs at steady state' holds for any purge fraction between 0 and 1 (I leaves at 5 kmol/h in S6 whatever the purge fraction; only the A lost and the recycle size change). The problem is under-determined by one degree of freedom.",
    "Numbers given are for the stated ASSUMPTION that the purge is set so that I is 10.0 mol% of the reactor feed S2 (same as M2). They change with any other purge choice."]
W("M7",False,st,r,oq)
# sensitivity shown for info
for p in (0.05,0.1,0.2):
    print("M7 p",p,loop_AB("M7",95,5,0.2,purge=p)[1])
print("M2",json.load(open("out/M2.json"))["results"]); print("M7",r)

# M3
def m3():
    # unknowns: A2,B2,C2 ; build linear iteration via fsolve
    def flows(x):
        a,b,c=x
        Ar=0.6*a; Bf=b+0.4*a; Br=0.9*Bf; Cr=c+0.1*Bf
        S3=(Ar,Br,Cr)
        S6=(0.99*Ar,0.01*Br,0.0)
        S4=(0.01*Ar,0.99*Br,Cr)
        S5=(S4[0],0.97*S4[1],0.0)
        S7=(0.0,S4[1]-S5[1],Cr)
        S9=tuple(0.4*v for v in S7); S8=tuple(0.6*v for v in S7)
        return S3,S6,S4,S5,S7,S8,S9
    def res(x):
        S3,S6,S4,S5,S7,S8,S9=flows(x)[0:1]+flows(x)[1:]
        new=(100+S6[0]+S9[0],S6[1]+S9[1],S6[2]+S9[2])
        return [new[i]-x[i] for i in range(3)]
    x=fsolve(res,[200,10,10],xtol=1e-13)
    S3,S6,S4,S5,S7,S8,S9=flows(x)
    n=("A","B","C"); d=lambda t:dict(zip(n,t))
    st={"S1":{"A":100.0,"B":0.0,"C":0.0},"S2":d(x),"S3":d(S3),"S4":d(S4),"S5":d(S5),"S6":d(S6),"S7":d(S7),"S8":d(S8),"S9":d(S9)}
    r={"S2_total":sum(x),"S6_total":sum(S6),"S9_total":sum(S9),"S5_B":S5[1],"S5_xB":S5[1]/sum(S5),"yield_B":S5[1]/100}
    print("M3 residual",res(x)); W("M3",True,st,r,[])
m3()

# M4
def m4():
    z=np.array([.3,.45,.25]);K=np.array([3,1,.35]);F=100
    f=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
    v=brentq(f,1e-9,1-1e-9)
    x=z/(1+v*(K-1)); y=K*x
    names=["C3","nC4","nC5"]
    S2=dict(zip(names,v*F*y)); S3=dict(zip(names,(1-v)*F*x))
    r={"V_over_F":v,"S2_total":v*F,"S2_y_C3":y[0],"S3_x_nC5":x[2]}
    print("M4",r,x.sum(),y.sum())
    W("M4",True,{"S1":dict(zip(names,z*F)),"S2":S2,"S3":S3},r,[])
m4()

# M5
def m5():
    comps=["H2","N2","NH3","Ar","CH4"]
    F=1000; S1=np.array([.7425,.2475,0,.003,.007])*F
    def solve(p):
        # unknown S2 vector; S3 = S2 + xi*[-3,-1,2,0,0], xi=0.18*N2_2
        # S5 = inert-free of NH3 except y=0.02: gas non-NH3 = S3 non-NH3; S5_NH3 = 0.02/0.98*sum nonNH3
        def res(s2):
            xi=0.18*s2[1]; s3=s2+xi*np.array([-3,-1,2,0,0])
            nn=s3[[0,1,3,4]].sum(); nh3=0.02/0.98*nn
            s5=np.array([s3[0],s3[1],nh3,s3[3],s3[4]])
            return S1+(1-p)*s5-s2, s3, s5
        A=np.zeros((5,5))
        # linear: s2 = S1+(1-p)*M s2 -> build M by columns
        M=np.zeros((5,5))
        for j in range(5):
            e=np.zeros(5);e[j]=1
            xi=0.18*e[1]; s3=e+xi*np.array([-3,-1,2,0,0])
            nn=s3[[0,1,3,4]].sum(); s5=np.array([s3[0],s3[1],0.02/0.98*nn,s3[3],s3[4]])
            M[:,j]=s5
        s2=np.linalg.solve(np.eye(5)-(1-p)*M,S1)
        return s2
    g=lambda p: (lambda s: (s[3]+s[4])/s.sum()-0.12)(solve(p))
    ps=np.linspace(0.001,0.999,999); vals=[g(p) for p in ps]
    print("M5 sign changes",[ps[i] for i in range(len(ps)-1) if vals[i]*vals[i+1]<0])
    p=brentq(g,0.001,0.5) if g(0.001)*g(0.5)<0 else None
    s2=solve(p); xi=0.18*s2[1]; s3=s2+xi*np.array([-3,-1,2,0,0])
    nn=s3[[0,1,3,4]].sum(); s5=np.array([s3[0],s3[1],0.02/0.98*nn,s3[3],s3[4]])
    s4=np.array([0,0,s3[2]-s5[2],0,0]); s6=p*s5; s7=(1-p)*s5
    d=lambda a:dict(zip(comps,map(float,a)))
    r={"purge_fraction":p,"S2_total":s2.sum(),"S7_total":s7.sum(),"S4_NH3":s4[2],"S6_total":s6.sum(),"overall_conversion_N2":(S1[1]-s6[1])/S1[1]}
    print("M5",r,"check NH3 bal",2*(S1[1]-s6[1])-s4[2]-s6[2])
    W("M5",True,{"S1":d(S1),"S2":d(s2),"S3":d(s3),"S4":d(s4),"S5":d(s5),"S6":d(s6),"S7":d(s7)},r,[])
m5()

# M6
def m6():
    comps=["H2","CO","CO2","CH3OH","H2O","CH4"]
    S1=np.array([.70,.20,.07,0,0,.03])*1000; p=0.04
    def sep(s3):
        s5=s3.copy(); s5[3]=0; s5[4]=0; s4=np.zeros(6); s4[3]=s3[3]; s4[4]=s3[4]; return s4,s5
    def rxn(s2):
        x1=0.30*s2[1]; x2=0.15*s2[2]
        return s2+x1*np.array([-2,-1,0,1,0,0])+x2*np.array([-3,0,-1,1,1,0])
    M=np.zeros((6,6))
    for j in range(6):
        e=np.zeros(6);e[j]=1; M[:,j]=sep(rxn(e))[1]-sep(rxn(np.zeros(6)))[1]
    s2=np.linalg.solve(np.eye(6)-(1-p)*M,S1)
    s3=rxn(s2); s4,s5=sep(s3); s6=p*s5; s7=(1-p)*s5
    assert (s3>=-1e-9).all()
    d=lambda a:dict(zip(comps,map(float,a)))
    r={"S2_total":s2.sum(),"S7_total":s7.sum(),"S4_CH3OH":s4[3],"S4_H2O":s4[4],"S2_y_CH4":s2[5]/s2.sum(),"carbon_efficiency":s4[3]/(S1[1]+S1[2])}
    print("M6",r,"resid",S1+s7-s2)
    W("M6",True,{"S1":d(S1),"S2":d(s2),"S3":d(s3),"S4":d(s4),"S5":d(s5),"S6":d(s6),"S7":d(s7)},r,[])
m6()
