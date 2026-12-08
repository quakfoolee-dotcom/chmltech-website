import json, numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from CoolProp.CoolProp import PropsSI as P
import os
os.makedirs('out',exist_ok=True)
K=273.15
def hw(T,p): return P('H','T',T+K,'P',p,'Water')/1e3
def hsatv(p): return P('H','P',p,'Q',1,'Water')/1e3
def hsatl(p): return P('H','P',p,'Q',0,'Water')/1e3
def Ts(p): return P('T','P',p,'Q',0,'Water')-K
def w(n,f,res,props,oq): json.dump({"problem":n,"feasible":f,"results":res,"properties":props,"open_questions":oq},open(f'out/{n}.json','w'),indent=1)
def cpm(T1,T2,p): return (hw(T2,p)-hw(T1,p))/(T2-T1)
# E1
c=cpm(20,80,3e5); w('E1',True,{"duty_kW":10*c*60},{"cp_mean_water_kJ_per_kgK":c},[])
# E2
p=1.5e5; Tsat=Ts(p); hfg=hsatv(p)-hsatl(p); cw=cpm(25,35,1e5); d=2*hfg
w('E2',True,{"duty_kW":d,"T_sat_C":Tsat,"cw_flow_kg_s":d/(cw*10)},{"T_sat_C":Tsat,"h_fg_kJ_per_kg":hfg,"cp_cw_kJ_per_kgK":cw},[])
# E3
cpa=lambda T:P('CPMASS','T',T+K,'P',101325,'Air')/1e3
ca=quad(cpa,200,600)[0]/400; d=15*ca*400
hv=hsatv(10e5); hf=hw(105,10e5)
w('E3',True,{"duty_kW":d,"steam_kg_s":d/(hv-hf)},{"cp_mean_air_kJ_per_kgK":ca,"h_sat_vapour_10bar_kJ_per_kg":hv,"h_feedwater_kJ_per_kg":hf},[])
# E4 ideal-gas enthalpy via CoolProp at very low pressure
fl={'H2':'Hydrogen','N2':'Nitrogen','NH3':'Ammonia','Ar':'Argon','CH4':'Methane'}
def hig(s,T): return P('H','T',T+K,'P',1.0,fl[s])/1e3*P('M',fl[s])*1000  # kJ/kmol, ideal gas at 1 Pa
dHf=-45.9 # kJ/mol NH3 gas 25C
def hmol(s,T): return hig(s,T)-hig(s,25.0)+(dHf*1e3 if s=='NH3' else 0)
n0={'H2':647.5,'N2':215.8,'NH3':16.7,'Ar':36.0,'CH4':84.0}
xi=0.18*215.8
n1=dict(n0); n1['N2']-=xi; n1['H2']-=3*xi; n1['NH3']+=2*xi
Hin=sum(n0[s]*hmol(s,380) for s in n0)
To=brentq(lambda T:sum(n1[s]*hmol(s,T) for s in n1)-Hin,380,900)
Q=xi*2*(-dHf*1e3)/1e0/2*1  # kJ/h: xi kmol/h *1000 mol *91.8 kJ/mol /1000... 
Q=xi*1000*(-2*dHf)/3600
w('E4',True,{"T_out_C":To,"NH3_out_kmol_h":n1['NH3'],"Q_reaction_kW":Q},{"dHf_NH3_kJ_per_mol":dHf},
  ["Inlet mole fractions sum to 1.0000. cp of gases from CoolProp ideal-gas enthalpies; dHf NH3(g,25C) = -45.9 kJ/mol assumed, reaction enthalpy -91.8 kJ per mol N2 reacted at 25 C."])
# E5
ch=cpm(90,150,10e5); d=5*ch*60
# iterate cold cp
Tc=40+d/(8*4.18)
for _ in range(50):
    cc=cpm(40,Tc,10e5); Tc=40+d/(8*cc)
dT1=150-Tc; dT2=90-40; lm=(dT1-dT2)/np.log(dT1/dT2)
w('E5',True,{"duty_kW":d,"T_cold_out_C":Tc,"LMTD_K":lm},{"cp_hot_mean_kJ_per_kgK":ch,"cp_cold_mean_kJ_per_kgK":cc},[])
# E6
p1,p2=10e5,2e5; h1=hsatl(p1); hf2=hsatl(p2); hfg2=hsatv(p2)-hf2; x=(h1-hf2)/hfg2
w('E6',True,{"vapour_fraction":x,"flash_steam_kg_s":5*x,"T_drum_C":Ts(p2)},{"h_f_10bar_kJ_per_kg":h1,"h_f_2bar_kJ_per_kg":hf2,"h_fg_2bar_kJ_per_kg":hfg2,"T_sat_2bar_C":Ts(p2)},[])
# E7
p=5e5; hs=hsatv(p); h20=hw(20,p)
hout=(0.5*hs+6*h20)/6.5
To7=brentq(lambda T:hw(T,p)-hout,20,150)
w('E7',True,{"T_out_C":To7},{"h_sat_vapour_5bar_kJ_per_kg":hs,"cp_water_kJ_per_kgK":cpm(20,To7,p)},["Outlet is subcooled liquid (Tsat at 5 bar = %.1f C); h-based balance used; cp reported is mean over 20 to T_out."%Ts(p)])
# E8
c=cpm(60,120,10e5); d=4*c*60; Tc=50+d/(2*c)
for _ in range(50):
    cc=cpm(50,Tc,10e5); Tc=50+d/(2*cc)
w('E8',False,{"duty_kW":d,"T_cold_out_C":Tc},{"cp_water_kJ_per_kgK":c},
  [f"Infeasible: energy balance gives cold outlet {Tc:.1f} C, above the hot inlet 120 C (temperature cross, violates second law; hot stream could at most heat cold to <120 C). Cold flow 2 kg/s is too low for 4 kg/s hot cooled 120->60 C (also near sat T 179.9 C at 10 bar). Numbers reported are the balance result only."])
