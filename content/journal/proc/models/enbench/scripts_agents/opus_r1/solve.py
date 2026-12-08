import json, math
import CoolProp.CoolProp as CP
from scipy.optimize import brentq
W='Water'; K=273.15
def h(T,P): return CP.PropsSI('H','T',T+K,'P',P*1e5,W)/1e3
def out(name,feas,res,props,oq):
    json.dump({"problem":name,"feasible":feas,"results":res,"properties":props,"open_questions":oq},
              open(f'/tmp/enrun/code/opus_r1/out/{name}.json','w'),indent=2)
    print(name,feas,res,props)

# E1
dh=h(80,3)-h(20,3); cp=dh/60
out('E1',True,{"duty_kW":10*dh},{"cp_mean_water_kJ_per_kgK":cp},[])

# E2
P=1.5e5
Ts=CP.PropsSI('T','P',P,'Q',0,W)-K
hfg=(CP.PropsSI('H','P',P,'Q',1,W)-CP.PropsSI('H','P',P,'Q',0,W))/1e3
Q=2*hfg; cpcw=(h(35,1.01325)-h(25,1.01325))/10
out('E2',True,{"duty_kW":Q,"T_sat_C":Ts,"cw_flow_kg_s":Q/(cpcw*10)},
    {"T_sat_C":Ts,"h_fg_kJ_per_kg":hfg,"cp_cw_kJ_per_kgK":cpcw},[])

# E3
ha=lambda T: CP.PropsSI('H','T',T+K,'P',101325,'Air')/1e3
dha=ha(600)-ha(200); cpa=dha/400; Q=15*dha
hg=CP.PropsSI('H','P',10e5,'Q',1,W)/1e3; hfw=h(105,10)
Tsat10=CP.PropsSI('T','P',10e5,'Q',1,W)-K
out('E3',True,{"duty_kW":Q,"steam_kg_s":Q/(hg-hfw)},
    {"cp_mean_air_kJ_per_kgK":cpa,"h_sat_vapour_10bar_kJ_per_kg":hg,"h_feedwater_kJ_per_kg":hfw},
    [f"Air outlet 200 C is above steam saturation temperature {Tsat10:.2f} C at 10 bar, so the heat transfer is thermally feasible (pinch at cold end ~{200-Tsat10:.1f} K)."])

# E4: ideal-gas sensible enthalpies from CoolProp at very low pressure
Plow=100.0  # Pa, essentially ideal gas
fl={'H2':'Hydrogen','N2':'Nitrogen','NH3':'Ammonia','Ar':'Argon','CH4':'Methane'}
def Hs(sp,T):  # kJ/mol, relative to 25 C
    f=fl[sp]; M=CP.PropsSI('M',f)
    return (CP.PropsSI('H','T',T+K,'P',Plow,f)-CP.PropsSI('H','T',298.15,'P',Plow,f))*M/1e3
y={'H2':0.6475,'N2':0.2158,'NH3':0.0167,'Ar':0.0360,'CH4':0.0840}
nin={k:1000*v for k,v in y.items()}
xi=0.18*nin['N2']
nout=dict(nin); nout['N2']-=xi; nout['H2']-=3*xi; nout['NH3']+=2*xi
dHf=-45.90
dHr=2*dHf  # kJ/mol per mol N2 reacted
Qr=-xi*dHr*1000/3600  # kW
Hin=sum(nin[k]*Hs(k,380) for k in nin)
f=lambda T: sum(nout[k]*Hs(k,T) for k in nout) - (Hin - xi*dHr)
Tout=brentq(f,380,900)
out('E4',True,{"T_out_C":Tout,"NH3_out_kmol_h":nout['NH3'],"Q_reaction_kW":Qr},
    {"dHf_NH3_kJ_per_mol":dHf},
    ["Mole fractions sum to 1.0000. Ideal-gas sensible enthalpies taken from CoolProp reference EOS at 100 Pa (ideal-gas limit); heat of reaction from dHf(NH3,g)=-45.90 kJ/mol at 25 C (Kirchhoff path via 25 C).",
     f"Check: outlet NH3 mole fraction {nout['NH3']/sum(nout.values()):.4f}; equilibrium at the outlet temperature and converter pressure (not given) was not checked."])

# E5
dhh=h(150,10)-h(90,10); cph=dhh/60; Q=5*dhh
hco=h(40,10)+Q/8
Tco=CP.PropsSI('T','H',hco*1e3,'P',10e5,W)-K
cpc=(hco-h(40,10))/(Tco-40)
d1=150-Tco; d2=90-40
L=(d1-d2)/math.log(d1/d2)
out('E5',True,{"duty_kW":Q,"T_cold_out_C":Tco,"LMTD_K":L},
    {"cp_hot_mean_kJ_per_kgK":cph,"cp_cold_mean_kJ_per_kgK":cpc},[])

# E6
hf10=CP.PropsSI('H','P',10e5,'Q',0,W)/1e3
hf2=CP.PropsSI('H','P',2e5,'Q',0,W)/1e3
hg2=CP.PropsSI('H','P',2e5,'Q',1,W)/1e3
T2=CP.PropsSI('T','P',2e5,'Q',0,W)-K
x=(hf10-hf2)/(hg2-hf2)
out('E6',True,{"vapour_fraction":x,"flash_steam_kg_s":5*x,"T_drum_C":T2},
    {"h_f_10bar_kJ_per_kg":hf10,"h_f_2bar_kJ_per_kg":hf2,"h_fg_2bar_kJ_per_kg":hg2-hf2,"T_sat_2bar_C":T2},[])

# E7
hg5=CP.PropsSI('H','P',5e5,'Q',1,W)/1e3
hw=h(20,5)
hm=(0.5*hg5+6*hw)/6.5
Tm=CP.PropsSI('T','H',hm*1e3,'P',5e5,W)-K
Ts5=CP.PropsSI('T','P',5e5,'Q',0,W)-K
cpw=(hm-hw)/(Tm-20)
out('E7',True,{"T_out_C":Tm},{"h_sat_vapour_5bar_kJ_per_kg":hg5,"cp_water_kJ_per_kgK":cpw},
    [f"Outlet {Tm:.2f} C is below saturation {Ts5:.2f} C at 5 bar, so all steam condenses (single liquid outlet). cp is the mean liquid cp between 20 C and T_out; enthalpies from IAPWS-IF97/IAPWS-95 (CoolProp)."])

# E8
dhh=h(120,10)-h(60,10); cpw=dhh/60; Q=4*dhh
hco=h(50,10)+Q/2
Tco=CP.PropsSI('T','H',hco*1e3,'P',10e5,W)-K
Ts10=CP.PropsSI('T','P',10e5,'Q',0,W)-K
Qmax=2*(h(120,10)-h(50,10))
out('E8',False,{"duty_kW":Q,"T_cold_out_C":Tco},{"cp_water_kJ_per_kgK":cpw},
    [f"Infeasible as stated: the energy balance gives a cold outlet of {Tco:.2f} C, above the hot inlet of 120 C. In a countercurrent exchanger the cold stream cannot leave hotter than the hot stream enters (temperature cross / second-law violation). The hot stream heat-capacity rate (4 kg/s) is about twice the cold (2 kg/s), so the cold stream would need to rise ~2x the hot-side drop.",
     f"Maximum possible duty (cold outlet -> 120 C, zero approach) is about {Qmax:.1f} kW, which would cool the hot water only to about {CP.PropsSI('T','H',(h(120,10)-Qmax/4)*1e3,'P',10e5,W)-K:.2f} C, not 60 C. Either the cold flow must be increased (to above ~{Q/(h(120,10)-h(50,10)):.2f} kg/s) or the hot outlet target relaxed.",
     f"Reported duty and T_cold_out are the raw energy-balance numbers; cp is the mean liquid cp of water at 10 bar over 60-120 C. (Saturation at 10 bar is {Ts10:.2f} C, so the cold side would not boil.)"])
