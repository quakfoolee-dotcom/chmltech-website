"""Steady-state energy balances E1 to E8 (TASK.md / PROBLEMS.md).

Property data: water and steam from CoolProp (HEOS, IAPWS-95 formulation),
air from CoolProp's 'Air' mixture at 1 atm, gas species for the ammonia bed
from CoolProp pure-fluid enthalpies at 0.1 MPa (ideal-gas limit), with the
NH3 standard enthalpy of formation supplied as a literature value.
Enthalpy differences are used throughout, so the reference state cancels
except where a reference value is reported.
"""
import json
import math
import os

import CoolProp.CoolProp as CP
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

K0 = 273.15


def C2K(t):
    return t + K0


def water_h(T_C, P_bar):
    """Specific enthalpy of water, kJ/kg (CoolProp reference state)."""
    return CP.PropsSI("Hmass", "T", C2K(T_C), "P", P_bar * 1e5, "Water") / 1000.0


def sat_T(P_bar):
    return CP.PropsSI("T", "P", P_bar * 1e5, "Q", 0, "Water") - K0


def sat_hf(P_bar):
    return CP.PropsSI("Hmass", "P", P_bar * 1e5, "Q", 0, "Water") / 1000.0


def sat_hg(P_bar):
    return CP.PropsSI("Hmass", "P", P_bar * 1e5, "Q", 1, "Water") / 1000.0


def T_from_h(h_target, P_bar, T_guess_C):
    """Liquid-water temperature (C) at pressure P_bar having enthalpy h_target (kJ/kg)."""
    f = lambda T: water_h(T, P_bar) - h_target
    return brentq(f, 0.5, sat_T(P_bar) - 0.01)


def air_h(T_C):
    """Air enthalpy at 1 atm, kJ/kg (CoolProp 'Air' ideal-gas limit)."""
    return CP.PropsSI("Hmass", "T", C2K(T_C), "P", 101325.0, "Air") / 1000.0


def write(name, payload):
    path = os.path.join(OUT, name + ".json")
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=2)
        fh.write("\n")
    return path


def r(x, sig=6):
    return float(f"{x:.{sig}g}")


# ---------------------------------------------------------------- E1
def E1():
    m = 10.0
    h1, h2 = water_h(20.0, 3.0), water_h(80.0, 3.0)
    cp_mean = (h2 - h1) / 60.0
    duty = m * (h2 - h1)
    return {
        "problem": "E1",
        "feasible": True,
        "results": {"duty_kW": r(duty)},
        "properties": {"cp_mean_water_kJ_per_kgK": r(cp_mean, 5)},
        "open_questions": [],
    }


# ---------------------------------------------------------------- E2
def E2():
    m_s = 2.0
    P = 1.5
    Tsat = sat_T(P)
    hfg = sat_hg(P) - sat_hf(P)
    duty = m_s * hfg
    cw_cp = (water_h(35.0, 1.0) - water_h(25.0, 1.0)) / 10.0
    cw_flow = duty / (water_h(35.0, 1.0) - water_h(25.0, 1.0))
    return {
        "problem": "E2",
        "feasible": True,
        "results": {
            "duty_kW": r(duty),
            "T_sat_C": r(Tsat, 5),
            "cw_flow_kg_s": r(cw_flow),
        },
        "properties": {
            "T_sat_C": r(Tsat, 5),
            "h_fg_kJ_per_kg": r(hfg, 5),
            "cp_cw_kJ_per_kgK": r(cw_cp, 5),
        },
        "open_questions": [],
    }


# ---------------------------------------------------------------- E3
def E3():
    m_air = 15.0
    T_in, T_out = 600.0, 200.0
    dh_air = air_h(T_in) - air_h(T_out)          # kJ/kg released by air
    duty = m_air * dh_air
    cp_mean = dh_air / (T_in - T_out)
    hg10 = sat_hg(10.0)
    hfw = water_h(105.0, 10.0)
    steam = duty / (hg10 - hfw)
    # Pinch check on the economiser/evaporator section
    Tsat10 = sat_T(10.0)
    hf10 = sat_hf(10.0)
    q_econ = steam * (hf10 - hfw)
    T_air_at_econ_out = T_out + q_econ / (m_air * cp_mean)
    dT_cold_end = T_out - Tsat10
    dT_econ_pinch = T_air_at_econ_out - Tsat10
    oq = []
    feasible = True
    if dT_cold_end < 0 or dT_econ_pinch <= 0:
        feasible = False
        oq.append("Pinch violated.")
    return {
        "problem": "E3",
        "feasible": feasible,
        "results": {"duty_kW": r(duty), "steam_kg_s": r(steam)},
        "properties": {
            "cp_mean_air_kJ_per_kgK": r(cp_mean, 5),
            "h_sat_vapour_10bar_kJ_per_kg": r(hg10, 6),
            "h_feedwater_kJ_per_kg": r(hfw, 6),
        },
        "open_questions": oq + [
            "Steam-side check: saturation temperature at 10 bar is %.2f C; air leaves at 200 C, "
            "so the cold-end approach is %.1f K. The air temperature at the economiser outlet "
            "is about %.0f C, giving a pinch margin of %.0f K." % (
                Tsat10, dT_cold_end, T_air_at_econ_out, dT_econ_pinch),
            "Air-side enthalpy from CoolProp 'Air' at 1 atm (ideal-gas limit); "
            "cp_mean is (h(600 C)-h(200 C))/400 K.",
        ],
    }


# ---------------------------------------------------------------- E4
# Ideal-gas enthalpy relative to 25 C, from CoolProp at 0.1 MPa (J/mol)
SPECIES = {"H2": "Hydrogen", "N2": "Nitrogen", "NH3": "Ammonia", "Ar": "Argon", "CH4": "Methane"}
T_REF = 298.15


def dh_mol(species, T_C, P=1.0e5):
    """Molar enthalpy relative to 25 C, J/mol, ideal-gas limit."""
    fluid = SPECIES[species]
    h = CP.PropsSI("Hmolar", "T", C2K(T_C), "P", P, fluid)
    h0 = CP.PropsSI("Hmolar", "T", T_REF, "P", P, fluid)
    return h - h0


def E4():
    F = 1000.0                                  # kmol/h
    y = {"H2": 0.6475, "N2": 0.2158, "NH3": 0.0167, "Ar": 0.0360, "CH4": 0.0840}
    T_in = 380.0
    dHf_NH3 = -45.94                            # kJ/mol, NH3(g), 298 K (JANAF)
    xi = 0.18 * F * y["N2"]                     # kmol/h of N2 reacted
    n_in = {k: F * v for k, v in y.items()}     # kmol/h
    n_out = dict(n_in)
    n_out["N2"] -= xi
    n_out["H2"] -= 3.0 * xi
    n_out["NH3"] += 2.0 * xi
    dHr = 2.0 * dHf_NH3                         # kJ/mol N2 reacted
    Q_kW = xi * 1000.0 / 3600.0 * (-dHr)        # kW released at 25 C

    def sens_in(T_C):
        return sum(n_in[k] * 1000.0 / 3600.0 * dh_mol(k, T_C) for k in n_in) / 1000.0  # kW

    # Energy: sum n_out*dh_out(T) = sum n_in*dh_in(T_in) + Q  (kW)
    rhs = sens_in(T_in) + Q_kW

    def f(T_C):
        return sum(n_out[k] * 1000.0 / 3600.0 * dh_mol(k, T_C) for k in n_out) / 1000.0 - rhs

    T_out = brentq(f, 25.0, 1500.0)
    NH3_out = n_out["NH3"]
    return {
        "problem": "E4",
        "feasible": True,
        "results": {
            "T_out_C": r(T_out, 6),
            "NH3_out_kmol_h": r(NH3_out, 6),
            "Q_reaction_kW": r(Q_kW, 6),
        },
        "properties": {"dHf_NH3_kJ_per_mol": dHf_NH3},
        "open_questions": [
            "Pressure is not stated; the enthalpy balance uses ideal-gas enthalpies (0.1 MPa reference, "
            "pressure effect neglected as instructed).",
            "Equilibrium conversion of N2 cannot be checked without pressure. 18% conversion was taken "
            "as given.",
            "dHf_NH3 = -45.94 kJ/mol (gas, 298 K) used for the reaction heat, so dH_rxn = -91.88 kJ per "
            "mol N2 reacted.",
            "Outlet moles: H2 %.2f, N2 %.2f, NH3 %.2f, Ar %.2f, CH4 %.2f kmol/h." % (
                n_out["H2"], n_out["N2"], n_out["NH3"], n_out["Ar"], n_out["CH4"]),
        ],
    }


# ---------------------------------------------------------------- E5
def E5():
    m_h, m_c = 5.0, 8.0
    P = 10.0
    Th_in, Th_out = 150.0, 90.0
    Tc_in = 40.0
    Q = m_h * (water_h(Th_in, P) - water_h(Th_out, P))   # kW
    hc_out = water_h(Tc_in, P) + Q / m_c
    Tc_out = T_from_h(hc_out, P, 80.0)
    cp_hot = (water_h(Th_in, P) - water_h(Th_out, P)) / (Th_in - Th_out)
    cp_cold = (water_h(Tc_out, P) - water_h(Tc_in, P)) / (Tc_out - Tc_in)
    dT1 = Th_in - Tc_out
    dT2 = Th_out - Tc_in
    lmtd = (dT1 - dT2) / math.log(dT1 / dT2)
    return {
        "problem": "E5",
        "feasible": True,
        "results": {
            "duty_kW": r(Q),
            "T_cold_out_C": r(Tc_out, 5),
            "LMTD_K": r(lmtd, 5),
        },
        "properties": {
            "cp_hot_mean_kJ_per_kgK": r(cp_hot, 5),
            "cp_cold_mean_kJ_per_kgK": r(cp_cold, 5),
        },
        "open_questions": [
            "Terminal temperature differences are %.1f K (hot end) and %.1f K (cold end); no crossing." % (dT1, dT2),
        ],
    }


# ---------------------------------------------------------------- E6
def E6():
    m = 5.0
    hf10 = sat_hf(10.0)
    hf2 = sat_hf(2.0)
    hfg2 = sat_hg(2.0) - hf2
    Tsat2 = sat_T(2.0)
    x = (hf10 - hf2) / hfg2
    steam = m * x
    return {
        "problem": "E6",
        "feasible": True,
        "results": {
            "vapour_fraction": r(x, 5),
            "flash_steam_kg_s": r(steam, 5),
            "T_drum_C": r(Tsat2, 5),
        },
        "properties": {
            "h_f_10bar_kJ_per_kg": r(hf10, 6),
            "h_f_2bar_kJ_per_kg": r(hf2, 6),
            "h_fg_2bar_kJ_per_kg": r(hfg2, 6),
            "T_sat_2bar_C": r(Tsat2, 5),
        },
        "open_questions": [],
    }


# ---------------------------------------------------------------- E7
def E7():
    m_s, m_w = 0.50, 6.0
    P = 5.0
    hs = sat_hg(P)
    hw = water_h(20.0, P)
    h_mix = (m_s * hs + m_w * hw) / (m_s + m_w)
    T_out = T_from_h(h_mix, P, 60.0)
    cp_w = (water_h(T_out, P) - water_h(20.0, P)) / (T_out - 20.0)
    return {
        "problem": "E7",
        "feasible": True,
        "results": {"T_out_C": r(T_out, 5)},
        "properties": {
            "h_sat_vapour_5bar_kJ_per_kg": r(hs, 6),
            "cp_water_kJ_per_kgK": r(cp_w, 5),
        },
        "open_questions": [
            "Outlet is liquid at 5 bar (saturation %.1f C), so the outlet temperature is valid." % sat_T(P),
        ],
    }


# ---------------------------------------------------------------- E8
def E8():
    m_h, m_c = 4.0, 2.0
    P = 10.0
    Th_in, Th_out = 120.0, 60.0
    Tc_in = 50.0
    Q = m_h * (water_h(Th_in, P) - water_h(Th_out, P))
    hc_out = water_h(Tc_in, P) + Q / m_c
    Tc_out = T_from_h(hc_out, P, 150.0)
    cp_hot = (water_h(Th_in, P) - water_h(Th_out, P)) / (Th_in - Th_out)
    # Maximum cold outlet for a counter-current exchanger is the hot inlet temperature.
    Q_max = m_c * (water_h(Th_in, P) - water_h(Tc_in, P))
    oq = [
        "Infeasible as stated: the cold outlet temperature (%.1f C) is above the hot inlet "
        "temperature (120 C), which violates the second law (temperature cross). "
        "With a countercurrent exchanger the cold stream can gain at most %.1f kW "
        "(cold outlet 120 C), so the stated duty of %.1f kW cannot be transferred." % (
            Tc_out, Q_max, Q),
        "Reported numbers are those from the energy balance as stated.",
        "Water is liquid at 10 bar (saturation %.1f C) at the cold outlet, so no phase change "
        "is implied." % sat_T(P),
    ]
    return {
        "problem": "E8",
        "feasible": False,
        "results": {"duty_kW": r(Q), "T_cold_out_C": r(Tc_out, 5)},
        "properties": {"cp_water_kJ_per_kgK": r(cp_hot, 5)},
        "open_questions": oq,
    }


if __name__ == "__main__":
    for fn in (E1, E2, E3, E4, E5, E6, E7, E8):
        payload = fn()
        path = write(payload["problem"], payload)
        print(path)
        print(json.dumps(payload["results"]))
