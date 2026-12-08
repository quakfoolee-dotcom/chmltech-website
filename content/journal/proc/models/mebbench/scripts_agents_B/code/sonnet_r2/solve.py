import numpy as np, json
from scipy.optimize import fsolve, brentq
def w(n,d):
    json.dump(d,open(f'out/{n}.json','w'),indent=1)
# M8
def m8(p):
    # I2=3/p ; I2=0.15 S2 ; A2 = 0.85 S2 ; recycle of A = (1-p)*A5 ; A2=97+(1-p)A5 ; A5=A2-2x
    I2=3/p; S2=I2/0.15; A2=0.85*S2
    # I in recycle: I5=I2 -> recycle I=(1-p)*I2 ; I2=3+(1-p)I2 ok identity
    return I2,S2,A2
def f8(p):
    I2,S2,A2=m8(p)
    # A5 from recycle: A2=97+(1-p)A5
    A5=(A2-97)/(1-p); x=(A2-A5)/2
    B=x; S3=S2-x
    return (B/S3)/((A5/S3)**2)-25
ps=np.linspace(0.01,0.99,2000); v=[f8(p) for p in ps]
roots=[brentq(f8,ps[i],ps[i+1]) for i in range(len(ps)-1) if v[i]*v[i+1]<0]
print('M8 roots',roots)
for p in roots:
    I2,S2,A2=m8(p); A5=(A2-97)/(1-p); x=(A2-A5)/2; print(p,S2,A2,A5,x,x/(S2-x))

p=roots[0]; I2,S2,A2=m8(p); A5=(A2-97)/(1-p); x=(A2-A5)/2; S3=S2-x
w('M8',dict(problem='M8',fully_specified=True,streams={
 'S1':{'A':97.0,'B':0.0,'I':3.0},
 'S2':{'A':A2,'B':0.0,'I':I2},
 'S3':{'A':A5,'B':x,'I':I2},
 'S4':{'A':0.0,'B':x,'I':0.0},
 'S5':{'A':A5,'B':0.0,'I':I2},
 'S6':{'A':p*A5,'B':0.0,'I':p*I2},
 'S7':{'A':(1-p)*A5,'B':0.0,'I':(1-p)*I2}},
 results=dict(purge_fraction=p,S2_total=S2,S3_y_B=x/S3,S4_total=x,overall_conversion_A=(97-p*A5)/97),
 open_questions=["Equilibrium + I=15% spec gives two mathematical roots for purge fraction (0.1584 and 0.1919); the second needs negative A in S3/S5 (A5=-10.4) and is rejected as non-physical. First root reported."]))
print('M8 done',p)

# M9
K=dict(A=2.5,B=0.2,I=15.)
def rr(z):
    g=lambda V: sum(z[c]*(K[c]-1)/(1+V*(K[c]-1)) for c in z)
    return brentq(g,1e-9,1-1e-9)
def m9(rec):  # rec = recycle flows dict
    A2=100+rec['A']; B2=rec['B']; I2=2+rec['I']
    F=dict(A=A2*0.5,B=B2+A2*0.5,I=I2); T=sum(F.values()); z={c:F[c]/T for c in F}
    V=rr(z); x={c:z[c]/(1+V*(K[c]-1)) for c in z}; y={c:K[c]*x[c] for c in z}
    return F,T,V,x,y
rec=dict(A=0,B=0,I=0)
for i in range(2000):
    F,T,V,x,y=m9(rec); Vt=V*T
    new={c:0.95*y[c]*Vt for c in y}
    if max(abs(new[c]-rec[c]) for c in y)<1e-13: break
    rec=new
F,T,V,x,y=m9(rec); Vt=V*T
S4={c:y[c]*Vt for c in y}; S5={c:0.05*S4[c] for c in S4}; S6={c:0.95*S4[c] for c in S4}
S7={c:x[c]*(1-V)*T for c in x}
S2={'A':100+S6['A'],'B':S6['B'],'I':2+S6['I']}
print('M9',V,sum(S2.values()),sum(S6.values()),S7,sum(S5.values()),i)
w('M9',dict(problem='M9',fully_specified=True,streams={'S1':{'A':100.0,'B':0.0,'I':2.0},'S2':S2,'S3':F,'S4':S4,'S5':S5,'S6':S6,'S7':S7},
 results=dict(flash_V_over_F=V,S2_total=sum(S2.values()),S6_total=sum(S6.values()),S7_B=S7['B'],S7_A=S7['A'],S5_total=sum(S5.values())),open_questions=[]))

# M10
import numpy as np
comps=['A','B','C','D']
def m10(v):
    S2=dict(zip(comps,v[:4]))
    A=S2['A']; r=0.5*A; Bf=S2['B']+0.8*r; Cf=S2['C']+0.2*r; Dd=0.05*Bf
    S3=dict(A=A-r,B=Bf-Dd,C=Cf,D=S2['D']+Dd)
    S4=dict(A=.98*S3['A'],B=.02*S3['B'],C=0,D=0)
    S5={c:S3[c]-S4[c] for c in comps}
    S6=dict(A=S5['A'],B=.96*S5['B'],C=.05*S5['C'],D=0)
    S7={c:S5[c]-S6[c] for c in comps}
    S8=dict(A=0,B=.9*S7['B'],C=.8*S7['C'],D=0)
    S9={c:S7[c]-S8[c] for c in comps}
    S10={c:.3*S9[c] for c in comps}; S11={c:.7*S9[c] for c in comps}
    return S2,S3,S4,S5,S6,S7,S8,S9,S10,S11
def res(v):
    S2=m10(v); S1=dict(A=100,B=0,C=0,D=0)
    return [S1[c]+S2[2][c]+S2[6][c]+S2[8][c]-v[i] for i,c in enumerate(comps)]
v=fsolve(res,[200,10,10,1],xtol=1e-13); print(res(v))
Ss=m10(v); names=['S2','S3','S4','S5','S6','S7','S8','S9','S10','S11']
st={'S1':dict(A=100.0,B=0.0,C=0.0,D=0.0)}
for n,s in zip(names,Ss): st[n]={c:float(s[c]) for c in comps}
tot=lambda n:sum(st[n].values())
print({n:tot(n) for n in st}, st['S6'], st['S11'])
w('M10',dict(problem='M10',fully_specified=True,streams=st,results=dict(S2_total=tot('S2'),S4_total=tot('S4'),S8_total=tot('S8'),S10_total=tot('S10'),S6_B=st['S6']['B'],S6_xB=st['S6']['B']/tot('S6'),yield_B=st['S6']['B']/100),
 open_questions=[]))

# M11
cs=['H2','CO','CO2','CH3OH','H2O','CH4']
S1=dict(H2=700.,CO=200.,CO2=70.,CH3OH=0.,H2O=0.,CH4=30.)
def m11(p):
    # CH4: purge CH4 =30 = p*CH4_5 ; CH4_2 = 30/p ; S2 =CH4_2/.15
    # iterate recycle
    rec={c:0. for c in cs}
    for i in range(5000):
        S2={c:S1[c]+rec[c] for c in cs}
        r1=.3*S2['CO']; r2=.15*S2['CO2']
        S3=dict(H2=S2['H2']-2*r1-3*r2,CO=S2['CO']-r1,CO2=S2['CO2']-r2,CH3OH=r1+r2,H2O=r2,CH4=S2['CH4'])
        S5={c:(S3[c] if c in('H2','CO','CO2','CH4') else 0.) for c in cs}
        new={c:(1-p)*S5[c] for c in cs}
        if max(abs(new[c]-rec[c]) for c in cs)<1e-13: break
        rec=new
    return S2,S3,S5,rec
def f11(p):
    S2,*_=m11(p); return S2['CH4']/sum(S2.values())-.15
ps=np.linspace(0.005,0.5,100); vv=[f11(p) for p in ps]
print([ (ps[i]) for i in range(99) if vv[i]*vv[i+1]<0])
p=brentq(f11,ps[[i for i in range(99) if vv[i]*vv[i+1]<0][0]],ps[[i for i in range(99) if vv[i]*vv[i+1]<0][0]+1],xtol=1e-14)
S2,S3,S5,rec=m11(p)
S4={c:(S3[c] if c in('CH3OH','H2O') else 0.) for c in cs}
S6={c:p*S5[c] for c in cs}
r1=.3*S2['CO']; r2=.15*S2['CO2']
print(p,sum(S2.values()),sum(S6.values()),S6['H2'],S4['CH3OH'],S4['CH3OH']/270)
w('M11',dict(problem='M11',fully_specified=True,streams={'S1':S1,'S2':S2,'S3':S3,'S4':S4,'S5':S5,'S6':S6,'S7':rec},
 results=dict(purge_fraction=p,S2_total=sum(S2.values()),S6_total=sum(S6.values()),S6_H2=S6['H2'],S4_CH3OH=S4['CH3OH'],carbon_efficiency=S4['CH3OH']/270.),open_questions=[]))

# M12
# I balance: purge I = 2 = 0.08*I5 -> I5=25 ; I2 = 25 + ... I2 = 2+0.92*25=25 ; S2=250 ; A2=225 ; A5=.75*225=168.75; recycle A=.92*168.75=155.25; A2 should be 98+155.25=253.25
I5=2/0.08; I2=2+0.92*I5; S2=I2/0.1; A2=S2-I2; A5=.75*A2
print('M12',I5,I2,S2,A2,98+.92*A5)
# M12 assumption: purge 8% fixed, drop 10% spec. Unknown S2 A,I: A2=98+.92*.75*A2 ; I2=2+.92*I2
A2=98/(1-.92*.75); I2=2/.08; S2=A2+I2
x=.25*A2; A5=.75*A2; I5=I2
st={'S1':dict(A=98.,B=0.,I=2.),'S2':dict(A=A2,B=0.,I=I2),'S3':dict(A=A5,B=x,I=I2),'S4':dict(A=0.,B=x,I=0.),'S5':dict(A=A5,B=0.,I=I5),
 'S6':dict(A=.08*A5,B=0.,I=.08*I5),'S7':dict(A=.92*A5,B=0.,I=.92*I5)}
print('M12 assump',A2,I2,S2,I2/S2,x,(98-.08*A5)/98)
w('M12',dict(problem='M12',fully_specified=False,streams=st,
 results=dict(purge_fraction=0.08,S2_total=S2,S4_total=x,overall_conversion_A=(98-.08*A5)/98),
 open_questions=["Over-specified and inconsistent: purge fraction 8.0% and I = 10.0 mol% of S2 cannot both hold. The inert balance (2 = 0.08*I5) forces I in S2 = 25 kmol/h; with 10% I, S2 = 250, A2 = 225, but the A balance then needs A2 = 98 + 0.92*0.75*225 = 253.25 (mismatch 28.25 kmol/h). Equivalently, 10% I with the A balance requires a purge fraction of about 0.05325 (not 8%).",
 "ASSUMPTION used for the numbers: purge fraction = 0.08 is kept and the 10% I spec is dropped. Then A2=98/(1-0.92*0.75)=316.13, I2=25, S2=341.13, I fraction in S2 = 7.33%. purge_fraction reported = 0.08 (given). Alternative (keep 10% I, solve for purge) would give a different answer; user must say which spec to keep."]))
