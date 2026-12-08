import json, numpy as np
from scipy.optimize import brentq
from iapws import IAPWS97 as W
def w(T=None,P=None,x=None):
    return W(T=T+273.15,P=P/10) if x is None else W(P=P/10,x=x)  # P in bar -> MPa
def cpm(P,T1,T2):
    return (w(T2,P).h-w(T1,P).h)/(T2-T1)
def save(n,feas,res,prop,oq):
    json.dump({"problem":n,"feasible":feas,"results":res,"properties":prop,"open_questions":oq},open(f"out/{n}.json","w"),indent=1)
# E1
cp=cpm(3,20,80); save("E1",True,{"duty_kW":10*cp*60},{"cp_mean_water_kJ_per_kgK":cp},[])
# E2
Ts=W(P=0.15,x=1).T-273.15; hfg=W(P=0.15,x=1).h-W(P=0.15,x=0).h
cpcw=cpm(1,25,35); d=2*hfg
save("E2",True,{"duty_kW":d,"T_sat_C":Ts,"cw_flow_kg_s":d/(cpcw*10)},{"T_sat_C":Ts,"h_fg_kJ_per_kg":hfg,"cp_cw_kJ_per_kgK":cpcw},[])
# E3
cpa=1.0725  # mean air cp 200-600C, ~1.0725 kJ/kgK (ideal-gas air, 400C mean)
import CoolProp.CoolProp as CP
cpa=(CP.PropsSI('H','T',873.15,'P',101325,'Air')-CP.PropsSI('H','T',473.15,'P',101325,'Air'))/400/1000
hg=W(P=1.0,x=1).h; hfw=w(105,10).h; d=15*cpa*400
save("E3",True,{"duty_kW":d,"steam_kg_s":d/(hg-hfw)},{"cp_mean_air_kJ_per_kgK":cpa,"h_sat_vapour_10bar_kJ_per_kg":hg,"h_feedwater_kJ_per_kg":hfw},[])
# E4
sh={'H2':[(298,1000,[33.066178,-11.363417,11.432816,-2.772874,-0.158558,-9.980797,172.707974,0]),(1000,2500,[18.563083,12.257357,-2.859786,0.268238,1.977990,-1.147438,156.288133,0])],
'N2':[(100,500,[28.98641,1.853978,-9.647459,16.63537,0.000117,-8.671914,226.4168,0]),(500,2000,[19.50583,19.88705,-8.598535,1.369784,0.527601,-4.935202,212.39,0])],
'NH3':[(298,1400,[19.99563,49.77119,-15.37599,1.921168,0.189174,-53.30667,203.8591,-45.89806])],
'CH4':[(298,1300,[-0.703029,108.4773,-42.52157,5.862788,0.678565,-76.84376,158.7163,-74.8731])]}
def H(s,T):  # kJ/mol, H-H298
    if s=='Ar': return 20.786*(T-298.15)/1000
    for lo,hi,c in sh[s]:
        if T<=hi or (lo,hi,c)==sh[s][-1]:
            A,B,C,D,E,F,G,Hh=c;t=T/1000
            return A*t+B*t**2/2+C*t**3/3+D*t**4/4-E/t+F-Hh
nin={'H2':647.5,'N2':215.8,'NH3':16.7,'Ar':36.0,'CH4':84.0}
xi=0.18*215.8/1.0
nout=dict(nin); nout['N2']-=xi; nout['H2']-=3*xi; nout['NH3']+=2*xi
dHf=-45.9; dHr=2*dHf  # kJ/mol N2 reacted
Hin=sum(n*H(s,653.15) for s,n in nin.items())
f=lambda T: sum(n*H(s,T) for s,n in nout.items())-Hin+xi*dHr
T=brentq(f,500,1000)
save("E4",True,{"T_out_C":T-273.15,"NH3_out_kmol_h":nout['NH3'],"Q_reaction_kW":-xi*dHr*1000/3600},{"dHf_NH3_kJ_per_mol":dHf},
 ["Shomate (NIST) gas heat capacities used; dHf_NH3(298 K)=-45.9 kJ/mol; reaction heat -91.8 kJ per mol N2 reacted."])
# E5
cph=cpm(10,90,150); d=5*cph*60
# cold: solve with mean cp iteratively
Tc=40+d/(8*4.18)
for _ in range(50):
    cc=cpm(10,40,Tc); Tc=40+d/(8*cc)
a=150-Tc; b=90-40; lm=(a-b)/np.log(a/b)
save("E5",True,{"duty_kW":d,"T_cold_out_C":Tc,"LMTD_K":lm},{"cp_hot_mean_kJ_per_kgK":cph,"cp_cold_mean_kJ_per_kgK":cc},[])
# E6
h1=W(P=1.0,x=0).h; f2=W(P=0.2,x=0); g2=W(P=0.2,x=1); hf2=f2.h; hfg2=g2.h-hf2
x=(h1-hf2)/hfg2
save("E6",True,{"vapour_fraction":x,"flash_steam_kg_s":5*x,"T_drum_C":f2.T-273.15},{"h_f_10bar_kJ_per_kg":h1,"h_f_2bar_kJ_per_kg":hf2,"h_fg_2bar_kJ_per_kg":hfg2,"T_sat_2bar_C":f2.T-273.15},[])
# E7
hg5=W(P=0.5,x=1).h
def g(T): return 0.5*hg5+6*w(20,5).h-6.5*w(T,5).h
T=brentq(g,20,150); cpw=cpm(5,20,T)
save("E7",True,{"T_out_C":T},{"h_sat_vapour_5bar_kJ_per_kg":hg5,"cp_water_kJ_per_kgK":cpw},
 ["Enthalpy balance with IAPWS-97 liquid enthalpy at 5 bar; cp_water reported is the mean over 20 C to outlet."])
# E8
cp=cpm(10,50,120); cp=4.18
cph=cpm(10,60,120); d=4*cph*60
Tc=50+d/(2*cpm(10,50,170))
for _ in range(50): Tc=50+d/(2*cpm(10,50,Tc))
save("E8",False,{"duty_kW":d,"T_cold_out_C":Tc},{"cp_water_kJ_per_kgK":cph},
 [f"Infeasible: the balance gives a cold outlet of {Tc:.1f} C, above the hot inlet of 120 C (temperature cross); the hot stream cannot deliver {d:.0f} kW to 2 kg/s of water from 50 C. Maximum possible duty is about 2*cp*70 = 585 kW. Numbers shown are the formal balance with mean cp of hot water 60-120 C."])
