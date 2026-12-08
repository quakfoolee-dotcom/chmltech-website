import json, numpy as np
from scipy.optimize import fsolve, brentq
OUT='/tmp/mebrunB/code/opus_r2/out/'
def w(name,d):
    json.dump(d,open(OUT+name+'.json','w'),indent=2)

# ---------- M8 ----------
def m8(x):
    A2,I2,xi,p=x
    A3=A2-2*xi; N3=A2+I2-xi
    return [I2-0.15*(A2+I2), xi*N3-25*A3**2, 3-p*I2, 97-2*xi-p*A3]
A2,I2,xi,p=fsolve(m8,[300,50,100,0.05],xtol=1e-14)
A3=A2-2*xi; N3=A2+I2-xi
print('M8',A2,I2,xi,p, m8([A2,I2,xi,p]))
S={ 'S1':{'A':97.,'B':0.,'I':3.}, 'S2':{'A':A2,'B':0.,'I':I2},
    'S3':{'A':A3,'B':xi,'I':I2}, 'S4':{'A':0.,'B':xi,'I':0.},
    'S5':{'A':A3,'B':0.,'I':I2}, 'S6':{'A':p*A3,'B':0.,'I':p*I2},
    'S7':{'A':(1-p)*A3,'B':0.,'I':(1-p)*I2}}
w('M8',{'problem':'M8','fully_specified':True,'streams':S,
 'results':{'purge_fraction':p,'S2_total':A2+I2,'S3_y_B':xi/N3,'S4_total':xi,
            'overall_conversion_A':(97-p*A3)/97},'open_questions':[]})

# ---------- M9 ----------
K=np.array([2.5,0.2,15.]); F1=np.array([100.,0.,2.])
def flash(z):
    F=z.sum(); zz=z/F
    f=lambda b: np.sum(zz*(K-1)/(1+b*(K-1)))
    b=brentq(f,1e-12,1-1e-12)
    x=zz/(1+b*(K-1)); y=K*x
    return b, b*F*y, (1-b)*F*x
S6=np.zeros(3)
for it in range(5000):
    S2=F1+S6
    S3=S2.copy(); S3[0]*=0.5; S3[1]+=0.5*S2[0]
    b,V,L=flash(S3)
    new=0.95*V
    if np.max(abs(new-S6))<1e-13: S6=new;break
    S6=new
S2=F1+S6; S3=S2.copy(); S3[0]*=0.5; S3[1]+=0.5*S2[0]
b,V,L=flash(S3)
print('M9',it,b,S2.sum(),S6.sum(),L,0.05*V)
c=['A','B','I']; d=lambda v:{c[i]:float(v[i]) for i in range(3)}
S={'S1':d(F1),'S2':d(S2),'S3':d(S3),'S4':d(V),'S5':d(0.05*V),'S6':d(0.95*V),'S7':d(L)}
w('M9',{'problem':'M9','fully_specified':True,'streams':S,
 'results':{'flash_V_over_F':b,'S2_total':S2.sum(),'S6_total':S6.sum(),'S7_B':L[1],'S7_A':L[0],
            'S5_total':0.05*V.sum()},'open_questions':[]})

# ---------- M10 ----------
c=['A','B','C','D']; F1=np.array([100.,0,0,0]); R=np.zeros(4)
for it in range(10000):
    S2=F1+R
    r=0.5*S2[0]; B=S2[1]+0.8*r; S3=np.array([S2[0]-r, 0.95*B, S2[2]+0.2*r, S2[3]+0.05*B])
    S4=np.array([0.98*S3[0],0.02*S3[1],0,0]); S5=S3-S4
    S6=np.array([S5[0],0.96*S5[1],0.05*S5[2],0]); S7=S5-S6
    S8=np.array([0,0.9*S7[1],0.8*S7[2],0]); S9=S7-S8
    S10=0.3*S9; S11=0.7*S9
    new=S4+S8+S10
    if np.max(abs(new-R))<1e-13: R=new;break
    R=new
print('M10',it,S2.sum(),S4.sum(),S8.sum(),S10.sum(),S6)
d=lambda v:{c[i]:float(v[i]) for i in range(4)}
names=['S1','S2','S3','S4','S5','S6','S7','S8','S9','S10','S11']
vals=[F1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11]
# overall check
print('M10 bal', F1.sum(), S6.sum()+S11.sum())
w('M10',{'problem':'M10','fully_specified':True,'streams':{n:d(v) for n,v in zip(names,vals)},
 'results':{'S2_total':S2.sum(),'S4_total':S4.sum(),'S8_total':S8.sum(),'S10_total':S10.sum(),
            'S6_B':S6[1],'S6_xB':S6[1]/S6.sum(),'yield_B':S6[1]/100.},'open_questions':[]})

# ---------- M11 ----------
c=['H2','CO','CO2','CH3OH','H2O','CH4']
F1=1000*np.array([.70,.20,.07,0,0,.03])
def react(S2):
    e1=0.3*S2[1]; e2=0.15*S2[2]
    return S2+np.array([-2*e1-3*e2,-e1,-e2,e1+e2,e2,0])
def loop(p):
    R=np.zeros(6)
    for it in range(100000):
        S2=F1+R; S3=react(S2); S5=S3.copy(); S5[3]=S5[4]=0
        new=(1-p)*S5
        if np.max(abs(new-R))<1e-12: return F1+new
        R=new
    raise Exception
def g(p):
    S2=loop(p); return S2[5]/S2.sum()-0.15
p=brentq(g,0.005,0.9,xtol=1e-15)
S2=loop(p); S3=react(S2); S4=np.array([0,0,0,S3[3],S3[4],0]); S5=S3-S4
S6=p*S5; S7=(1-p)*S5
print('M11',p,S2.sum(),S6.sum(),S6[0],S4[3], S2[5]/S2.sum())
d=lambda v:{c[i]:float(v[i]) for i in range(6)}
w('M11',{'problem':'M11','fully_specified':True,
 'streams':{n:d(v) for n,v in zip(['S1','S2','S3','S4','S5','S6','S7'],[F1,S2,S3,S4,S5,S6,S7])},
 'results':{'purge_fraction':p,'S2_total':S2.sum(),'S6_total':S6.sum(),'S6_H2':S6[0],
            'S4_CH3OH':S4[3],'carbon_efficiency':S4[3]/(F1[1]+F1[2])},'open_questions':[]})

# ---------- M12 ----------
def m12(p):
    I5=2/p; A2=98/(0.25+0.75*p); return A2,I5
pA=0.08; A2,I2=m12(pA); xI=I2/(A2+I2)
# alternative: I = 10% of S2
A2b=(98-13.5)/0.25; I2b=A2b/9; pb=2/I2b
print('M12 8%:',A2,I2,xI,' 10%:',A2b,I2b,pb)
A3=0.75*A2; B=0.25*A2
S={'S1':{'A':98.,'B':0.,'I':2.},'S2':{'A':A2,'B':0.,'I':I2},'S3':{'A':A3,'B':B,'I':I2},
   'S4':{'A':0.,'B':B,'I':0.},'S5':{'A':A3,'B':0.,'I':I2},'S6':{'A':pA*A3,'B':0.,'I':pA*I2},
   'S7':{'A':(1-pA)*A3,'B':0.,'I':(1-pA)*I2}}
oq=[f"Over-specified and inconsistent: the purge split of 8.0% and the requirement that I be 10.0 mol% of S2 cannot both hold. "
    f"With an 8.0% purge the I balance (2 = 0.08*I_S5) gives I = 25.00 kmol/h in the loop and A in S2 = {A2:.4f} kmol/h, so I is {xI*100:.4f} mol% of S2, not 10.0%. "
    f"Assumption used for the numbers: the stated 8.0% purge split is taken as the operating set point; the 10.0 mol% I specification is not met.",
    f"Alternative (if instead I = 10.0 mol% of S2 is the controlling spec and the purge fraction is free): purge_fraction = {pb:.6f}, "
    f"S2 = {A2b:.4f} A + {I2b:.4f} I = {A2b+I2b:.4f} kmol/h total, S4_total = {0.25*A2b:.4f} kmol/h, "
    f"overall_conversion_A = {0.25*A2b/98:.6f}. Which specification governs must be confirmed."]
w('M12',{'problem':'M12','fully_specified':False,'streams':S,
 'results':{'purge_fraction':pA,'S2_total':A2+I2,'S4_total':B,'overall_conversion_A':(98-pA*A3)/98},
 'open_questions':oq})
