import json, math
from CoolProp.CoolProp import PropsSI
from scipy.optimize import brentq
OUT='/tmp/enrun/code/opus_r2/out/'
K=273.15
def w(name,d):
    json.dump(d,open(OUT+name+'.json','w'),indent=2)
def h(T,P): return PropsSI('H','T',T+K,'P',P*1e5,'Water')/1e3
def cpm(T1,T2,P): return (h(T2,P)-h(T1,P))/(T2-T1)

# E1
cp=cpm(20,80,3.0); Q=10*cp*60
w('E1',{"problem":"E1","feasible":True,"results":{"duty_kW":Q},"properties":{"cp_mean_water_kJ_per_kgK":cp},"open_questions":[]})

# E2
P=1.5e5
Ts=PropsSI('T','P',P,'Q',0,'Water')-K
hfg=(PropsSI('H','P',P,'Q',1,'Water')-PropsSI('H','P',P,'Q',0,'Water'))/1e3
Q=2*hfg; cpcw=cpm(25,35,1.01325); m=Q/(cpcw*10)
w('E2',{"problem":"E2","feasible":True,"results":{"duty_kW":Q,"T_sat_C":Ts,"cw_flow_kg_s":m},
 "properties":{"T_sat_C":Ts,"h_fg_kJ_per_kg":hfg,"cp_cw_kJ_per_kgK":cpcw},"open_questions":[]})

# E3
ha=lambda T: PropsSI('H','T',T+K,'P',101325,'Air')/1e3
cpa=(ha(600)-ha(200))/400; Q=15*cpa*400
hg=PropsSI('H','P',10e5,'Q',1,'Water')/1e3; hfw=h(105,10.0)
ms=Q/(hg-hfw)
w('E3',{"problem":"E3","feasible":True,"results":{"duty_kW":Q,"steam_kg_s":ms},
 "properties":{"cp_mean_air_kJ_per_kgK":cpa,"h_sat_vapour_10bar_kJ_per_kg":hg,"h_feedwater_kJ_per_kg":hfw},
 "open_questions":["Air T_out 200 C is above T_sat at 10 bar (179.9 C) so no pinch violation at the cold end."]})

# E4 ideal-gas sensible enthalpies from CoolProp at very low pressure
Plow=100.0
fl={'H2':'Hydrogen','N2':'Nitrogen','NH3':'Ammonia','Ar':'Argon','CH4':'Methane'}
def Hs(sp,T):  # kJ/kmol relative to 25 C
    f=fl[sp]; return (PropsSI('Hmolar','T',T+K,'P',Plow,f)-PropsSI('Hmolar','T',298.15,'P',Plow,f))
F=1000.0
y={'H2':0.6475,'N2':0.2158,'NH3':0.0167,'Ar':0.0360,'CH4':0.0840}
nin={k:F*v for k,v in y.items()}
xi=0.18*nin['N2']
nout=dict(nin); nout['N2']-=xi; nout['H2']-=3*xi; nout['NH3']+=2*xi
dHf=-45.90  # kJ/mol
Qr=2*xi*(-dHf)*1000/3600  # kW
Hin=sum(nin[k]*Hs(k,380) for k in nin)/3600  # kW
f=lambda T: sum(nout[k]*Hs(k,T) for k in nout)/3600 - (Hin+Qr)
Tout=brentq(f,380,900)
w('E4',{"problem":"E4","feasible":True,"results":{"T_out_C":Tout,"NH3_out_kmol_h":nout['NH3'],"Q_reaction_kW":Qr},
 "properties":{"dHf_NH3_kJ_per_mol":dHf},
 "open_questions":["Mole fractions sum to 1.0000. Ideal-gas sensible enthalpies of each species taken from CoolProp reference EOS evaluated at 100 Pa (ideal-gas limit); reaction heat at 25 C from dHf(NH3,g) = -45.90 kJ/mol."]})

# E5
cph=cpm(90,150,10.0); Q=5*cph*60
Tc=brentq(lambda T: 8*(h(T,10.0)-h(40,10.0))-Q,40.01,150)
cpc=cpm(40,Tc,10.0)
d1=150-Tc; d2=90-40; L=(d1-d2)/math.log(d1/d2)
w('E5',{"problem":"E5","feasible":True,"results":{"duty_kW":Q,"T_cold_out_C":Tc,"LMTD_K":L},
 "properties":{"cp_hot_mean_kJ_per_kgK":cph,"cp_cold_mean_kJ_per_kgK":cpc},"open_questions":[]})

# E6
hf10=PropsSI('H','P',10e5,'Q',0,'Water')/1e3
hf2=PropsSI('H','P',2e5,'Q',0,'Water')/1e3
hfg2=PropsSI('H','P',2e5,'Q',1,'Water')/1e3-hf2
Ts2=PropsSI('T','P',2e5,'Q',0,'Water')-K
x=(hf10-hf2)/hfg2
w('E6',{"problem":"E6","feasible":True,"results":{"vapour_fraction":x,"flash_steam_kg_s":5*x,"T_drum_C":Ts2},
 "properties":{"h_f_10bar_kJ_per_kg":hf10,"h_f_2bar_kJ_per_kg":hf2,"h_fg_2bar_kJ_per_kg":hfg2,"T_sat_2bar_C":Ts2},"open_questions":[]})

# E7
hg5=PropsSI('H','P',5e5,'Q',1,'Water')/1e3
hw=h(20,5.0); hmix=(0.5*hg5+6*hw)/6.5
Tout=PropsSI('T','H',hmix*1e3,'P',5e5,'Water')-K
cpw=cpm(20,Tout,5.0)
w('E7',{"problem":"E7","feasible":True,"results":{"T_out_C":Tout},
 "properties":{"h_sat_vapour_5bar_kJ_per_kg":hg5,"cp_water_kJ_per_kgK":cpw},
 "open_questions":["Outlet enthalpy from IAPWS-IF97/CoolProp enthalpies; cp_water is the mean cp over 20 C to T_out (liquid enthalpy referenced consistently). Outlet is subcooled liquid (T_sat at 5 bar = 151.8 C)."]})

# E8
Q=4*(h(120,10.0)-h(60,10.0)); cph8=Q/(4*60)
hc=h(50,10.0)+Q/2
Tc=PropsSI('T','H',hc*1e3,'P',10e5,'Water')-K
cpc8=cpm(50,Tc,10.0)
w('E8',{"problem":"E8","feasible":False,"results":{"duty_kW":Q,"T_cold_out_C":Tc},
 "properties":{"cp_water_kJ_per_kgK":cph8},
 "open_questions":[f"Infeasible: the energy balance requires the cold stream to leave at {Tc:.1f} C, above the hot inlet temperature of 120 C. A countercurrent exchanger cannot heat the cold stream above the hot inlet (second-law violation / temperature cross). Maximum possible duty is limited by the cold stream reaching 120 C: Q_max = 2*(h(120)-h(50)) = {2*(h(120,10)-h(50,10)):.1f} kW, so the hot stream could only be cooled to about {brentq(lambda T: 4*(h(120,10)-h(T,10))-2*(h(120,10)-h(50,10)),50,120):.1f} C.",
 f"cp_water reported is the hot-side mean cp (120-60 C, 10 bar); cold-side mean cp over 50-{Tc:.1f} C is {cpc8:.4f} kJ/(kg K). Cold outlet is still liquid (T_sat at 10 bar = 179.9 C)."]})
