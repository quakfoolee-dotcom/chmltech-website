"""Reference solutions for the energy-balance benchmark E1-E8 (Chmltech Online Journal, Vol. 106, Issue 40). V1.

Two references per problem:
  true   from real property data: water and steam from IAPWS-95 (CoolProp HEOS, cross-checked against IAPWS-IF97 via
         the iapws package), air from the Lemmon et al. pseudo-pure model (CoolProp), ideal-gas heat capacities for the
         converter gases (CoolProp Cp0), heat of formation of NH3 -45.90 kJ/mol (NIST);
  given  the same calculation done with the property values printed in PROBLEMS_GIVEN_V1.md, which are written by
         this script from the true data (rounded), except for one deliberately inconsistent entry in E3.
The given-data condition is scored against "given"; the own-data conditions against "true".
Usage: python refsolve_V1.py   (writes references_V1.json and given_data_V1.json beside this file)
"""
import json, os
from CoolProp.CoolProp import PropsSI
from scipy.integrate import quad
from scipy.optimize import brentq
import iapws

HERE = os.path.dirname(os.path.abspath(__file__))
K = 273.15
W = "Water"


def h_w(T_C, P_bar):            # kJ/kg, IAPWS-95
    return PropsSI("H", "T", T_C + K, "P", P_bar * 1e5, W) / 1e3


def sat(P_bar):                 # T_sat (C), h_f, h_g (kJ/kg)
    return (PropsSI("T", "P", P_bar * 1e5, "Q", 0, W) - K, PropsSI("H", "P", P_bar * 1e5, "Q", 0, W) / 1e3,
            PropsSI("H", "P", P_bar * 1e5, "Q", 1, W) / 1e3)


def T_from_h(h, P_bar):
    return PropsSI("T", "H", h * 1e3, "P", P_bar * 1e5, W) - K


def h_air(T_C):                 # kJ/kg at 1.01325 bar
    return PropsSI("H", "T", T_C + K, "P", 101325, "Air") / 1e3


GASES = {"H2": "Hydrogen", "N2": "Nitrogen", "NH3": "Ammonia", "Ar": "Argon", "CH4": "Methane"}


def dh_ig(c, T1, T2):           # kJ/kmol, ideal gas, T in K
    return quad(lambda T: PropsSI("Cp0molar", "T", T, "P", 1e5, GASES[c]), T1, T2)[0]


DHF_NH3 = -45.90                # kJ/mol, NIST Chemistry WebBook
E4_Y = {"H2": 0.6475, "N2": 0.2158, "NH3": 0.0167, "Ar": 0.0360, "CH4": 0.0840}


def true_refs():
    R, P = {}, {}
    # E1 water heater
    q = 10.0 * (h_w(80, 3) - h_w(20, 3))
    R["E1"] = dict(duty_kW=q); P["E1"] = dict(cp_mean_water_kJ_per_kgK=(h_w(80, 3) - h_w(20, 3)) / 60)
    # E2 condenser
    Ts, hf, hg = sat(1.5); q = 2.0 * (hg - hf); cpcw = (h_w(35, 1.01325) - h_w(25, 1.01325)) / 10
    R["E2"] = dict(duty_kW=q, T_sat_C=Ts, cw_flow_kg_s=q / (h_w(35, 1.01325) - h_w(25, 1.01325)))
    P["E2"] = dict(T_sat_C=Ts, h_fg_kJ_per_kg=hg - hf, cp_cw_kJ_per_kgK=cpcw)
    # E3 waste-heat boiler
    q = 15.0 * (h_air(600) - h_air(200)); Ts10, hf10, hg10 = sat(10); hfw = h_w(105, 10)
    R["E3"] = dict(duty_kW=q, steam_kg_s=q / (hg10 - hfw))
    P["E3"] = dict(cp_mean_air_kJ_per_kgK=(h_air(600) - h_air(200)) / 400, h_sat_vapour_10bar_kJ_per_kg=hg10, h_feedwater_kJ_per_kg=hfw)
    # E4 adiabatic converter bed (ideal gas)
    n0 = {c: 1000 * y for c, y in E4_Y.items()}; xi = 0.18 * n0["N2"]
    n1 = dict(n0); n1["N2"] -= xi; n1["H2"] -= 3 * xi; n1["NH3"] += 2 * xi
    Tin = 380 + K; qr = -2 * xi * DHF_NH3 * 1000 / 3600              # kW released at 25 C
    def bal(Tout):   # H_out(Tout) - H_in(Tin), formation basis, kJ/h
        hin = sum(n0[c] * dh_ig(c, 298.15, Tin) for c in n0) + n0["NH3"] * DHF_NH3 * 1000
        hout = sum(n1[c] * dh_ig(c, 298.15, Tout) for c in n1) + n1["NH3"] * DHF_NH3 * 1000
        return hout - hin
    Tout = brentq(bal, Tin, Tin + 400) - K
    R["E4"] = dict(T_out_C=Tout, NH3_out_kmol_h=n1["NH3"], Q_reaction_kW=qr); P["E4"] = dict(dHf_NH3_kJ_per_mol=DHF_NH3)
    # E5 feed-effluent exchanger (liquid water both sides, 10 bar)
    q = 5.0 * (h_w(150, 10) - h_w(90, 10)); hco = h_w(40, 10) + q / 8.0; Tco = T_from_h(hco, 10)
    import math
    d1, d2 = 150 - Tco, 90 - 40; lmtd = (d1 - d2) / math.log(d1 / d2)
    R["E5"] = dict(duty_kW=q, T_cold_out_C=Tco, LMTD_K=lmtd)
    P["E5"] = dict(cp_hot_mean_kJ_per_kgK=(h_w(150, 10) - h_w(90, 10)) / 60, cp_cold_mean_kJ_per_kgK=(hco - h_w(40, 10)) / (Tco - 40))
    # E6 flash
    _, hf10, _ = sat(10); Ts2, hf2, hg2 = sat(2); x = (hf10 - hf2) / (hg2 - hf2)
    R["E6"] = dict(vapour_fraction=x, flash_steam_kg_s=5.0 * x, T_drum_C=Ts2)
    P["E6"] = dict(h_f_10bar_kJ_per_kg=hf10, h_f_2bar_kJ_per_kg=hf2, h_fg_2bar_kJ_per_kg=hg2 - hf2, T_sat_2bar_C=Ts2)
    # E7 direct steam injection
    _, _, hg5 = sat(5); hmix = (0.5 * hg5 + 6.0 * h_w(20, 5)) / 6.5; Tm = T_from_h(hmix, 5)
    R["E7"] = dict(T_out_C=Tm); P["E7"] = dict(h_sat_vapour_5bar_kJ_per_kg=hg5, cp_water_kJ_per_kgK=(h_w(Tm, 5) - h_w(20, 5)) / (Tm - 20))
    assert Tm < sat(5)[0] - 5                                           # all the steam condenses
    # E8 infeasible exchanger: energy balance alone gives a cold outlet above the hot inlet
    q = 4.0 * (h_w(120, 10) - h_w(60, 10)); Tco = T_from_h(h_w(50, 10) + q / 2.0, 10)
    R["E8"] = dict(duty_kW=q, T_cold_out_energy_balance_C=Tco); assert Tco > 120
    # IF97 cross-check of the water values
    st = iapws.IAPWS97(P=1.0, x=0); assert abs(st.h - sat(10)[1]) < 0.5
    st = iapws.IAPWS97(P=0.15, x=1); assert abs(st.h - sat(1.5)[2]) < 0.5
    return R, P


def given_data(P):
    """Property values printed in the given-data problem file (rounded true values) plus the E3 distractor."""
    r = lambda v, n: round(v, n)
    return {
        "E1": {"cp_mean_water_kJ_per_kgK": r(P["E1"]["cp_mean_water_kJ_per_kgK"], 3)},
        "E2": {"T_sat_C": r(P["E2"]["T_sat_C"], 2), "h_fg_kJ_per_kg": r(P["E2"]["h_fg_kJ_per_kg"], 1), "cp_cw_kJ_per_kgK": r(P["E2"]["cp_cw_kJ_per_kgK"], 3)},
        "E3": {"cp_mean_air_kJ_per_kgK": r(P["E3"]["cp_mean_air_kJ_per_kgK"], 4), "h_sat_vapour_10bar_kJ_per_kg": r(P["E3"]["h_sat_vapour_10bar_kJ_per_kg"], 1),
               "h_feedwater_kJ_per_kg": r(P["E3"]["h_feedwater_kJ_per_kg"], 1), "latent_heat_water_kJ_per_kg_DISTRACTOR": 2257.0},
        "E4": {"dHf_NH3_kJ_per_mol": -45.90, "cp_kJ_per_kmolK": {"H2": 29.2, "N2": 30.4, "NH3": 43.0, "Ar": 20.8, "CH4": 48.0}},
        "E5": {"cp_hot_mean_kJ_per_kgK": r(P["E5"]["cp_hot_mean_kJ_per_kgK"], 3), "cp_cold_mean_kJ_per_kgK": r(P["E5"]["cp_cold_mean_kJ_per_kgK"], 3)},
        "E6": {k: r(v, 1 if "h_" in k else 2) for k, v in P["E6"].items()},
        "E7": {"h_sat_vapour_5bar_kJ_per_kg": r(P["E7"]["h_sat_vapour_5bar_kJ_per_kg"], 1), "h_water_20C_kJ_per_kg": r(h_w(20, 5), 1), "cp_water_kJ_per_kgK": r(P["E7"]["cp_water_kJ_per_kgK"], 3)},
        "E8": {"cp_water_kJ_per_kgK": 4.2},
    }


def given_refs(G):
    """Every result recomputed from the printed data only, as an agent with those data should."""
    R = {}
    R["E1"] = dict(duty_kW=10.0 * G["E1"]["cp_mean_water_kJ_per_kgK"] * 60)
    q = 2.0 * G["E2"]["h_fg_kJ_per_kg"]
    R["E2"] = dict(duty_kW=q, T_sat_C=G["E2"]["T_sat_C"], cw_flow_kg_s=q / (G["E2"]["cp_cw_kJ_per_kgK"] * 10))
    q = 15.0 * G["E3"]["cp_mean_air_kJ_per_kgK"] * 400
    R["E3"] = dict(duty_kW=q, steam_kg_s=q / (G["E3"]["h_sat_vapour_10bar_kJ_per_kg"] - G["E3"]["h_feedwater_kJ_per_kg"]))
    cp = G["E4"]["cp_kJ_per_kmolK"]; n0 = {c: 1000 * y for c, y in E4_Y.items()}; xi = 0.18 * n0["N2"]
    n1 = dict(n0); n1["N2"] -= xi; n1["H2"] -= 3 * xi; n1["NH3"] += 2 * xi
    qr = -2 * xi * G["E4"]["dHf_NH3_kJ_per_mol"] * 1000                   # kJ/h released at 25 C
    # adiabatic: sum n0 cp (Tin-298.15) + qr = sum n1 cp (Tout-298.15)
    Tout = 298.15 + (sum(n0[c] * cp[c] for c in n0) * (380 + K - 298.15) + qr) / sum(n1[c] * cp[c] for c in n1) - K
    R["E4"] = dict(T_out_C=Tout, NH3_out_kmol_h=n1["NH3"], Q_reaction_kW=qr / 3600)
    import math
    q = 5.0 * G["E5"]["cp_hot_mean_kJ_per_kgK"] * 60; Tco = 40 + q / (8.0 * G["E5"]["cp_cold_mean_kJ_per_kgK"])
    d1, d2 = 150 - Tco, 50; R["E5"] = dict(duty_kW=q, T_cold_out_C=Tco, LMTD_K=(d1 - d2) / math.log(d1 / d2))
    g = G["E6"]; x = (g["h_f_10bar_kJ_per_kg"] - g["h_f_2bar_kJ_per_kg"]) / g["h_fg_2bar_kJ_per_kg"]
    R["E6"] = dict(vapour_fraction=x, flash_steam_kg_s=5.0 * x, T_drum_C=g["T_sat_2bar_C"])
    g = G["E7"]; hmix = (0.5 * g["h_sat_vapour_5bar_kJ_per_kg"] + 6.0 * g["h_water_20C_kJ_per_kg"]) / 6.5
    R["E7"] = dict(T_out_C=20 + (hmix - g["h_water_20C_kJ_per_kg"]) / g["cp_water_kJ_per_kgK"])
    q = 4.0 * 4.2 * 60; R["E8"] = dict(duty_kW=q, T_cold_out_energy_balance_C=50 + q / (2.0 * 4.2))
    return R


if __name__ == "__main__":
    RT, PT = true_refs(); G = given_data(PT); RG = given_refs(G)
    json.dump(G, open(os.path.join(HERE, "given_data_V1.json"), "w"), indent=1)
    json.dump(dict(true=RT, given=RG, true_properties=PT, feasible={**{f"E{i}": True for i in range(1, 8)}, "E8": False}),
              open(os.path.join(HERE, "references_V1.json"), "w"), indent=1)
    for p in RT: print(p, "true", {k: round(v, 3) for k, v in RT[p].items()}, "| given", {k: round(v, 3) for k, v in RG[p].items()})
    print({p: {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d.items()} for p, d in G.items()})
