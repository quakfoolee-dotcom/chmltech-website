#!/usr/bin/env python3
"""Steady-state energy balances E1 to E8 (see PROBLEMS.md).

Water properties: IAPWS-IF97 (iapws package).
Ideal-gas heat capacities: CoolProp Cp0molar / Cp0mass.
Writes out/E1.json ... out/E8.json next to this script.
"""
import json
import math
import os

import CoolProp.CoolProp as CP
from iapws import IAPWS97
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

K0 = 273.15


def h_liq(P_bar, T_C):
    """Liquid-water enthalpy in kJ/kg (IAPWS-IF97). P in bar, T in degC."""
    return IAPWS97(P=P_bar / 10.0, T=T_C + K0).h


def sat(P_bar):
    """Saturation data at P_bar: (Tsat degC, hf kJ/kg, hg kJ/kg)."""
    liq = IAPWS97(P=P_bar / 10.0, x=0.0)
    vap = IAPWS97(P=P_bar / 10.0, x=1.0)
    return liq.T - K0, liq.h, vap.h


def write(name, feasible, results, props, questions):
    doc = {
        "problem": name,
        "feasible": feasible,
        "results": results,
        "properties": props,
        "open_questions": questions,
    }
    with open(os.path.join(OUT, f"{name}.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print(name, json.dumps(doc, indent=1))


# ---------------------------------------------------------------- E1
def E1():
    m, P, T1, T2 = 10.0, 3.0, 20.0, 80.0
    Tsat, _, _ = sat(P)
    assert T2 < Tsat, "water must stay liquid at 3 bar"
    h1, h2 = h_liq(P, T1), h_liq(P, T2)
    cp = (h2 - h1) / (T2 - T1)
    Q = m * (h2 - h1)  # kg/s * kJ/kg = kW
    write("E1", True,
          {"duty_kW": Q},
          {"cp_mean_water_kJ_per_kgK": cp},
          [])


# ---------------------------------------------------------------- E2
def E2():
    m, P, Tc1, Tc2 = 2.0, 1.5, 25.0, 35.0
    Tsat, hf, hg = sat(P)
    Q = m * (hg - hf)  # dry saturated vapour to saturated liquid
    hfg = hg - hf
    cp = (h_liq(1.0, Tc2) - h_liq(1.0, Tc1)) / (Tc2 - Tc1)
    mcw = Q / (cp * (Tc2 - Tc1))
    write("E2", True,
          {"duty_kW": Q, "T_sat_C": Tsat, "cw_flow_kg_s": mcw},
          {"T_sat_C": Tsat, "h_fg_kJ_per_kg": hfg, "cp_cw_kJ_per_kgK": cp},
          [])


# ---------------------------------------------------------------- E3
def cp_air_mass(T_K):
    """Ideal-gas air cp in kJ/(kg K) at 1 atm."""
    return CP.PropsSI("Cp0mass", "T", T_K, "P", 101325.0, "Air") / 1000.0


def E3():
    ma, Ta1, Ta2 = 15.0, 600.0, 200.0
    cp_mean = quad(cp_air_mass, Ta2 + K0, Ta1 + K0)[0] / (Ta1 - Ta2)
    Q = ma * cp_mean * (Ta1 - Ta2)  # kW
    Tsat, hf, hg = sat(10.0)
    hfw = h_liq(10.0, 105.0)
    assert 105.0 < Tsat, "feedwater must be subcooled at 10 bar"
    ms = Q / (hg - hfw)
    write("E3", True,
          {"duty_kW": Q, "steam_kg_s": ms},
          {"cp_mean_air_kJ_per_kgK": cp_mean,
           "h_sat_vapour_10bar_kJ_per_kg": hg,
           "h_feedwater_kJ_per_kg": hfw},
          [])


# ---------------------------------------------------------------- E4
SPECIES = {  # key: (CoolProp name, inlet mole fraction)
    "H2": ("Hydrogen", 0.6475),
    "N2": ("Nitrogen", 0.2158),
    "NH3": ("Ammonia", 0.0167),
    "Ar": ("Argon", 0.0360),
    "CH4": ("Methane", 0.0840),
}
DHF_NH3 = -45.94  # kJ/mol, NH3(g) at 298.15 K (standard tabulated value)


def sens_h(species, T_K):
    """Ideal-gas sensible enthalpy from 298.15 K, J/mol."""
    return quad(lambda T: CP.PropsSI("Cp0molar", "T", T, "P", 101325.0, species),
                298.15, T_K)[0]


def E4():
    F = 1000.0  # kmol/h
    Tin = 380.0 + K0
    n_in = {k: F * x for k, (_, x) in SPECIES.items()}
    xi = 0.18 * n_in["N2"]  # kmol/h of N2 reacted
    n_out = dict(n_in)
    n_out["N2"] -= xi
    n_out["H2"] -= 3.0 * xi
    n_out["NH3"] += 2.0 * xi

    dHr = 2.0 * DHF_NH3  # kJ/mol, N2 + 3 H2 -> 2 NH3 at 25 C
    Q = xi * (-dHr) / 3.6  # kW, positive = released (kmol/h * kJ/mol -> kW)

    def H_kW(n, T_K):
        return sum(n[k] * sens_h(SPECIES[k][0], T_K) for k in n) / 3600.0

    H_in = H_kW(n_in, Tin)

    def resid(T_K):
        return H_kW(n_out, T_K) - (H_in + Q)

    T_out = brentq(resid, 350.0, 1000.0)
    write("E4", True,
          {"T_out_C": T_out - K0,
           "NH3_out_kmol_h": n_out["NH3"],
           "Q_reaction_kW": Q},
          {"dHf_NH3_kJ_per_mol": DHF_NH3},
          ["No pressure is given for the converter. The balance uses ideal-gas "
           "enthalpies as instructed, so it does not check whether T_out and the "
           "conversion are at equilibrium.",
           "dHf_NH3 = -45.94 kJ/mol is the standard tabulated gas value entered "
           "from reference tables, not computed by CoolProp."])


# ---------------------------------------------------------------- E5
def E5():
    P, mh, Th1, Th2 = 10.0, 5.0, 150.0, 90.0
    mc, Tc1 = 8.0, 40.0
    hh1, hh2 = h_liq(P, Th1), h_liq(P, Th2)
    Q = mh * (hh1 - hh2)
    cp_h = (hh1 - hh2) / (Th1 - Th2)
    hc1 = h_liq(P, Tc1)
    Tc2 = brentq(lambda T: mc * (h_liq(P, T) - hc1) - Q, Tc1, 170.0)
    cp_c = (h_liq(P, Tc2) - hc1) / (Tc2 - Tc1)
    dT1 = Th1 - Tc2  # hot inlet vs cold outlet
    dT2 = Th2 - Tc1  # hot outlet vs cold inlet
    LMTD = dT1 if abs(dT1 - dT2) < 1e-9 else (dT1 - dT2) / math.log(dT1 / dT2)
    feasible = dT1 > 0 and dT2 > 0
    write("E5", feasible,
          {"duty_kW": Q, "T_cold_out_C": Tc2, "LMTD_K": LMTD},
          {"cp_hot_mean_kJ_per_kgK": cp_h, "cp_cold_mean_kJ_per_kgK": cp_c},
          [])


# ---------------------------------------------------------------- E6
def E6():
    m, P1, P2 = 5.0, 10.0, 2.0
    _, hf1, _ = sat(P1)  # saturated liquid feed
    Tsat2, hf2, hg2 = sat(P2)
    hfg2 = hg2 - hf2
    x = (hf1 - hf2) / hfg2  # valve is isenthalpic: h_drum = hf1
    flash = m * x
    write("E6", bool(0.0 < x < 1.0),
          {"vapour_fraction": x, "flash_steam_kg_s": flash, "T_drum_C": Tsat2},
          {"h_f_10bar_kJ_per_kg": hf1,
           "h_f_2bar_kJ_per_kg": hf2,
           "h_fg_2bar_kJ_per_kg": hfg2,
           "T_sat_2bar_C": Tsat2},
          [])


# ---------------------------------------------------------------- E7
def E7():
    ms, mw, P, Tw = 0.5, 6.0, 5.0, 20.0
    Tsat, hf, hg = sat(P)
    hw_in = h_liq(P, Tw)
    h_out = (ms * hg + mw * hw_in) / (ms + mw)
    T_out = brentq(lambda T: h_liq(P, T) - h_out, Tw, Tsat)
    cp = (h_out - hw_in) / (T_out - Tw)
    write("E7", T_out < Tsat,
          {"T_out_C": T_out},
          {"h_sat_vapour_5bar_kJ_per_kg": hg, "cp_water_kJ_per_kgK": cp},
          [])


# ---------------------------------------------------------------- E8
def E8():
    P, mh, Th1, Th2 = 10.0, 4.0, 120.0, 60.0
    mc, Tc1 = 2.0, 50.0
    hh1, hh2 = h_liq(P, Th1), h_liq(P, Th2)
    Q = mh * (hh1 - hh2)
    cp_h = (hh1 - hh2) / (Th1 - Th2)
    hc1 = h_liq(P, Tc1)
    Tc2 = brentq(lambda T: mc * (h_liq(P, T) - hc1) - Q, Tc1, 179.0)
    # Largest heat the streams can exchange: cold stream heated to hot inlet temp.
    Q_max = mc * (hh1 - hc1)
    feasible = Tc2 <= Th1 and Q <= Q_max
    questions = [
        f"Infeasible as stated. Cold outlet from the balance is {Tc2:.1f} C, "
        f"above the hot inlet of {Th1:.0f} C, which a countercurrent exchanger "
        f"cannot reach. Cold stream heat capacity rate is the minimum "
        f"(2 kg/s vs 4 kg/s), so the maximum heat is {Q_max:.1f} kW "
        f"(cold outlet at {Th1:.0f} C), not {Q:.1f} kW. With that maximum, the hot "
        f"stream would leave at about 85 C, not 60 C.",
        "properties.cp_water_kJ_per_kgK is the hot-side mean over 60-120 C, used "
        "for the duty.",
    ]
    write("E8", feasible,
          {"duty_kW": Q, "T_cold_out_C": Tc2},
          {"cp_water_kJ_per_kgK": cp_h},
          questions)


if __name__ == "__main__":
    for fn in (E1, E2, E3, E4, E5, E6, E7, E8):
        fn()
