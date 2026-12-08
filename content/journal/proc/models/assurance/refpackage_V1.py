"""Reference deliverable package for a simplified ammonia synthesis loop (Chmltech Online Journal, Vol. 106, Issue 37). V1.

Builds a small, machine-readable design package: PFD topology, heat and material balance (H&MB), unit duties,
the property basis used, equipment list, line list, instrument list and relief-device list. It is the clean
reference that the assurance gate (gate_V1.py) checks and that errors_V1.py corrupts on purpose.

Simplifications, stated so nobody mistakes this for a design:
  - ideal-gas enthalpy with constant mean heat capacities; liquid ammonia = gas enthalpy minus a constant latent heat;
  - the separator liquid is pure ammonia (dissolved H2, N2, Ar and CH4 neglected); vapour NH3 from Raoult's law;
  - fixed single-pass N2 conversion in the converter; adiabatic converter; one isentropic-efficiency compressor;
  - the purge fraction is solved so that inerts (Ar + CH4) are 12 mol% at the converter inlet.
Python 3 standard library only.  Usage: python refpackage_V1.py  (writes reference_package_V1.json beside this file)
"""
import copy, json, math, os

COMP = ["H2", "N2", "NH3", "Ar", "CH4"]
MW = {"H2": 2.016, "N2": 28.014, "NH3": 17.031, "Ar": 39.948, "CH4": 16.043}           # kg/kmol
ATOMS = {"H2": {"H": 2}, "N2": {"N": 2}, "NH3": {"N": 1, "H": 3}, "Ar": {"Ar": 1}, "CH4": {"C": 1, "H": 4}}

# Property basis (the values the package author used). Heats of formation: the Chase (JANAF) values listed in the NIST
# Chemistry WebBook. Mean ideal-gas heat capacities: the author's own rounded values, NOT NIST values; they act as means
# from the 25 C reference temperature (h = dHf + cp (T - 298.15 K)), not means over the converter bed, and put the
# converter outlet about 6 K above the value from temperature-dependent heat capacities (Issue 40 of the journal).
# Ammonia Antoine constants from the NIST WebBook (log10 P[bar] = A - B / (T[K] + C), 239.6-371.5 K); latent heat of
# ammonia near its normal boiling point, applied at the separator temperature. (Comment corrected Dec 8 2026; values unchanged.)
PROPS = {
    "Tref_K": 298.15,
    "dHf_kJ_per_mol": {"H2": 0.0, "N2": 0.0, "NH3": -45.90, "Ar": 0.0, "CH4": -74.87},
    "cp_kJ_per_kmolK": {"H2": 29.2, "N2": 30.4, "NH3": 43.0, "Ar": 20.8, "CH4": 48.0},
    "dHvap_NH3_kJ_per_mol": 23.35,
    "antoine_NH3": {"A": 4.86886, "B": 1113.928, "C": -10.409},
}

BASIS = dict(fresh_kmol_h=1000.0, fresh_y={"H2": 0.7425, "N2": 0.2475, "NH3": 0.0, "Ar": 0.003, "CH4": 0.007},
             T_fresh_C=35.0, P_loop_bar=145.0, P_disch_bar=155.0, eta_comp=0.75, T_preheat_C=380.0,
             X_N2=0.18, T_sep_C=-10.0, inert_target=0.12,
             dP_bar={"E-101": 2.0, "R-101": 3.0, "E-102": 3.0})


def psat_nh3(T_C, props=PROPS):
    a = props["antoine_NH3"]; return 10 ** (a["A"] - a["B"] / (T_C + 273.15 + a["C"]))


def h_gas(c, T_C, props=PROPS):
    """kJ/kmol, ideal gas, formation basis."""
    return props["dHf_kJ_per_mol"][c] * 1000 + props["cp_kJ_per_kmolK"][c] * (T_C + 273.15 - props["Tref_K"])


def stream_H(s, props=PROPS):
    """Enthalpy flow of a stream, kW."""
    H = sum(n * h_gas(c, s["T_C"], props) for c, n in s["vap"].items())
    H += sum(n * (h_gas(c, s["T_C"], props) - (props["dHvap_NH3_kJ_per_mol"] * 1000 if c == "NH3" else 0)) for c, n in s.get("liq", {}).items())
    return H / 3600.0


def mk(T, P, vap, liq=None):
    return {"T_C": T, "P_bar": P, "vap": {c: vap.get(c, 0.0) for c in COMP}, "liq": {c: (liq or {}).get(c, 0.0) for c in COMP}}


def add(a, b): return {c: a.get(c, 0.0) + b.get(c, 0.0) for c in COMP}


def T_from_H(n, H_kW, P, T0, props=PROPS):
    """Temperature of a vapour stream with flows n and enthalpy flow H (kW); linear in T for constant cp."""
    s = mk(T0, P, n); H0 = stream_H(s, props)
    cpn = sum(n[c] * props["cp_kJ_per_kmolK"][c] for c in COMP) / 3600.0
    return T0 + (H_kW - H0) / cpn


def solve(basis=BASIS, props=PROPS, X_nh3_per_n2=2.0):
    """Solve the loop for the purge fraction that meets the inert target. Returns (streams, duties, beta).
    X_nh3_per_n2 is the NH3 formed per N2 reacted (2 by stoichiometry); errors_V1.py changes it to inject an error."""
    b = basis; fresh = {c: b["fresh_kmol_h"] * y for c, y in b["fresh_y"].items()}
    P1 = b["P_loop_bar"]; P3 = b["P_disch_bar"]; P4 = P3 - b["dP_bar"]["E-101"]; P5 = P4 - b["dP_bar"]["R-101"]; P6 = P5 - b["dP_bar"]["E-102"]
    y_nh3_sep = psat_nh3(b["T_sep_C"], props) / P6

    def loop(beta):
        rec = {c: 0.0 for c in COMP}
        for _ in range(500):                                   # direct substitution on the recycle (tear) stream
            n2 = add(fresh, rec)
            xi = b["X_N2"] * n2["N2"]                          # kmol/h N2 reacted
            n5 = dict(n2); n5["N2"] -= xi; n5["H2"] -= 3 * xi; n5["NH3"] += X_nh3_per_n2 * xi
            noncond = sum(v for c, v in n5.items() if c != "NH3")
            nh3_v = min(n5["NH3"], y_nh3_sep / (1 - y_nh3_sep) * noncond)
            vap = dict(n5); vap["NH3"] = nh3_v
            new = {c: (1 - beta) * v for c, v in vap.items()}
            if max(abs(new[c] - rec[c]) for c in COMP) < 1e-10: rec = new; break
            rec = new
        return rec, n2, n5, vap, xi

    lo, hi = 1e-4, 0.5                                           # bisection on purge fraction for the inert target
    for _ in range(200):
        beta = 0.5 * (lo + hi); rec, n2, n5, vap, xi = loop(beta)
        inert = (n2["Ar"] + n2["CH4"]) / sum(n2.values())
        if inert > b["inert_target"]: lo = beta
        else: hi = beta
    rec, n2, n5, vap, xi = loop(beta)

    S = {}
    S["S1"] = mk(b["T_fresh_C"], P1, fresh)
    S["S9"] = mk(b["T_sep_C"], P6, rec)
    S["S8"] = mk(b["T_sep_C"], P6, {c: beta / (1 - beta) * rec[c] for c in COMP})
    H2in = stream_H(S["S1"], props) + stream_H(S["S9"], props)
    S["S2"] = mk(T_from_H(n2, H2in, P1, 20.0, props), P1, n2)    # adiabatic mixer
    cpn = sum(n2[c] * props["cp_kJ_per_kmolK"][c] for c in COMP) / sum(n2.values())
    T2K = S["S2"]["T_C"] + 273.15
    T3s = T2K * (P3 / P1) ** (8.314462 / cpn)
    S["S3"] = mk(T2K + (T3s - T2K) / b["eta_comp"] - 273.15, P3, n2)
    S["S4"] = mk(b["T_preheat_C"], P4, n2)
    S["S5"] = mk(T_from_H(n5, stream_H(S["S4"], props), P5, 400.0, props), P5, n5)   # adiabatic converter
    liq = {"NH3": n5["NH3"] - vap["NH3"]}
    S["S6"] = mk(b["T_sep_C"], P6, vap, liq)
    S["S7"] = mk(b["T_sep_C"], P6, vap)
    S["S10"] = mk(b["T_sep_C"], P6, {}, liq)
    S = {k: S[k] for k in ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"]}
    duties = {"M-101": 0.0, "K-101": stream_H(S["S3"], props) - stream_H(S["S2"], props),
              "E-101": stream_H(S["S4"], props) - stream_H(S["S3"], props), "R-101": 0.0,
              "E-102": stream_H(S["S6"], props) - stream_H(S["S5"], props), "V-101": 0.0, "X-101": 0.0}
    return S, duties, beta


def package(basis=BASIS, props=PROPS, X_nh3_per_n2=2.0, brief_t_d=None):
    S, duties, beta = solve(basis, props, X_nh3_per_n2)
    prod_t_d = S["S10"]["liq"]["NH3"] * MW["NH3"] * 24 / 1000
    units = [("M-101", "mixer", "Make-up and recycle mixing"), ("K-101", "compressor", "Loop circulator"),
             ("E-101", "exchanger", "Converter feed heater"), ("R-101", "reactor", "Ammonia converter (adiabatic)"),
             ("E-102", "exchanger", "Loop cooler and chiller"), ("V-101", "vessel", "Ammonia separator"),
             ("X-101", "splitter", "Purge split")]
    streams = [("S1", "BL", "M-101"), ("S2", "M-101", "K-101"), ("S3", "K-101", "E-101"), ("S4", "E-101", "R-101"),
               ("S5", "R-101", "E-102"), ("S6", "E-102", "V-101"), ("S7", "V-101", "X-101"), ("S8", "X-101", "BL"),
               ("S9", "X-101", "M-101"), ("S10", "V-101", "BL")]
    conn = {}
    for sid, f, t in streams:
        for u in (f, t):
            if u != "BL": conn.setdefault(u, []).append(sid)
    equip = []
    for tag, typ, svc in units:
        maxP = max(S[s]["P_bar"] for s in conn[tag]); maxT = max(S[s]["T_C"] for s in conn[tag])
        equip.append({"tag": tag, "type": typ, "service": svc, "design_P_bar": round(1.1 * maxP + 0.5, 0),
                      "design_T_C": round(maxT + 30, 0)})
    dP = {e["tag"]: e["design_P_bar"] for e in equip}
    instruments = [
        {"tag": "FT-101", "loop": "101", "role": "sensor", "on": "S1"}, {"tag": "FIC-101", "loop": "101", "role": "controller", "on": "S1"},
        {"tag": "FV-101", "loop": "101", "role": "final", "on": "S1"},
        {"tag": "TT-102", "loop": "102", "role": "sensor", "on": "S4"}, {"tag": "TIC-102", "loop": "102", "role": "controller", "on": "S4"},
        {"tag": "TV-102", "loop": "102", "role": "final", "on": "E-101"},
        {"tag": "LT-103", "loop": "103", "role": "sensor", "on": "V-101"}, {"tag": "LIC-103", "loop": "103", "role": "controller", "on": "V-101"},
        {"tag": "LV-103", "loop": "103", "role": "final", "on": "S10"},
        {"tag": "PT-104", "loop": "104", "role": "sensor", "on": "V-101"}, {"tag": "PIC-104", "loop": "104", "role": "controller", "on": "V-101"},
        {"tag": "PV-104", "loop": "104", "role": "final", "on": "S8"},
    ]
    relief = [{"tag": f"PSV-{101 + i}", "protects": u, "set_P_bar": dP[u], "scenario": sc} for i, (u, sc) in enumerate(
        [("V-101", "fire exposure; gas blow-by excluded by level trip"), ("R-101", "fire exposure"),
         ("K-101", "blocked discharge"), ("E-101", "tube rupture and fire"), ("E-102", "tube rupture and fire")])]
    return {
        "title": "Simplified ammonia synthesis loop: reference design package V1",
        "basis": {"brief_product_t_d": round(prod_t_d, 0) if brief_t_d is None else brief_t_d,
                  "design_product_t_d": round(prod_t_d, 3), "purge_fraction": beta, "inert_at_converter_inlet": basis["inert_target"],
                  "separator_T_C": basis["T_sep_C"]},
        "pfd": {"units": [{"tag": t, "type": ty} for t, ty, _ in units], "streams": [{"id": s, "from": f, "to": t} for s, f, t in streams]},
        "hmb": {"streams": S, "duties_kW": duties},
        "property_basis": copy.deepcopy(props),
        "equipment_list": equip,
        "line_list": [{"line": f"L-{i + 1:03d}", "stream": s} for i, (s, _, _) in enumerate(streams)],
        "instruments": instruments,
        "relief_devices": relief,
    }


if __name__ == "__main__":
    pk = package()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference_package_V1.json")
    json.dump(pk, open(out, "w"), indent=1)
    S = pk["hmb"]["streams"]
    print(f"purge fraction {pk['basis']['purge_fraction']:.4f}; product {pk['basis']['design_product_t_d']:.1f} t/d; "
          f"converter outlet {S['S5']['T_C']:.1f} C; compressor outlet {S['S3']['T_C']:.1f} C")
    for k, v in pk["hmb"]["duties_kW"].items(): print(f"  {k}: {v:9.1f} kW")
