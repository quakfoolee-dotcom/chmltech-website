"""Lumped (well-mixed) model of the Le et al. 2023 three-step recipe and comparison with their measured trace.
Inputs are fixed in advance (CENTRAL) and varied over stated ranges (RANGES); no parameter is fitted to the trace for
the comparison. A separate, clearly labelled back-calculation reports what the trace implies.
Usage: python3 lumped.py  -> lumped_le2023.json"""
import json, itertools
import numpy as np
import props as P

TR = json.load(open("le2023_trace.json"))
meas = np.array(TR["points_min_C"])

M_ACID_A = 100e-6 * P.RHO_ACID96          # kg, 100 mL 96 % H2SO4 (step A)
M_ACID_G = 50e-6 * P.RHO_ACID96           # kg, 50 mL acid with the graphite
M_KMNO4, M_GR = 10e-3, 5e-3
N_KMNO4 = M_KMNO4 / P.M_KMNO4
M_WATER = 360e-3
CP_SOLID = 750.0                          # J/kg/K for graphite and KMnO4 (assumed)
CP_GLASS = 800.0                          # J/kg/K borosilicate (assumed)

CENTRAL = dict(dH_A=P.DH_SOL_ACID_ONLY, tfeed_A=30.0, UA_A=1.0, m_flask=0.12,
               T_bath=29.0, T_slurry=29.0, f_B=1.0, dH_B=129e3, tau_B=30.0, UA_B=1.0,
               T_water=29.0, t_pour=1.5, m_beaker=0.25, UA_C=0.5, T_air=29.0)
RANGES = dict(dH_A=(P.DH_SOL_LEE, P.DH_SOL_WITH_GRAPHITE), tfeed_A=(15.0, 30.0), UA_A=(0.5, 2.0),
              f_B=(0.5, 1.0), tau_B=(10.0, 60.0), UA_B=(0.5, 2.0),
              t_pour=(0.5, 3.0), UA_C=(0.3, 1.0), T_water=(25.0, 29.0))
NOTES = {
 "dH_A": "heat of solution of KMnO4 in acid alone, Lakhe 2020 (79.1 kJ/mol); range Lee 2013 49.1 to Lakhe with graphite 116.3",
 "tfeed_A": "Le 2023 say KMnO4 was added slowly and dissolved for 30 min; feed time not stated",
 "UA_A": "250 mL Erlenmeyer, ~100 mL, magnetic stirring, still water bath: U ~ 50-200 W/m2K on ~0.010 m2 (correlation-level estimate)",
 "dH_B": "Lakhe 2020 Table 5 heat of reaction at 33 C, 129 kJ/mol KMnO4",
 "f_B": "fraction of that heat released in step B (Le say most oxidation occurs on quenching)",
 "tau_B": "first-order release time constant, not reported anywhere; 10-60 min",
 "UA_C": "1 L glass beaker in still air with an open surface: natural convection, radiation and evaporation, ~10-20 W/m2K on ~0.04 m2",
 "t_pour": "Fig. 3A shows the rise complete within about 2 min",
 "T_water": "quench water temperature not reported; room ~29 C (Le's bath water was at room temperature)",
}


def simulate(p, dt=1.0):
    t_end = 450 * 60
    t = np.arange(0, t_end + dt, dt); T = np.empty_like(t)
    Tcur = 26.1                                                     # measured start
    C_A = M_ACID_A * P.cp(0.96) + p["m_flask"] * CP_GLASS
    for i, ti in enumerate(t):
        m = ti / 60.0
        if m < 60:
            C = C_A + (M_KMNO4 * CP_SOLID if m >= p["tfeed_A"] else M_KMNO4 * CP_SOLID * m / p["tfeed_A"])
            q = (N_KMNO4 * p["dH_A"] / (p["tfeed_A"] * 60)) if m < p["tfeed_A"] else 0.0
            Tcur += dt * (q - p["UA_A"] * (Tcur - p["T_bath"])) / C
        elif m < 300:
            if abs(m - 60) < dt / 120:                                  # add graphite slurry (adiabatic mixing of sensible heat)
                C_add = M_ACID_G * P.cp(0.96) + M_GR * CP_SOLID
                Tcur = (C_A_full * Tcur + C_add * p["T_slurry"]) / (C_A_full + C_add)
            C = C_B
            s = (m - 60) * 60
            q = p["f_B"] * N_KMNO4 * p["dH_B"] / (p["tau_B"] * 60) * np.exp(-s / (p["tau_B"] * 60))
            Tcur += dt * (q - p["UA_B"] * (Tcur - p["T_bath"])) / C
        else:
            s = (m - 300) * 60; tp = p["t_pour"] * 60
            y_final = M_ACID_TOT / (M_ACID_TOT + M_WATER)
            frac = min(s / tp, 1.0)
            if abs(m - 300) < dt / 120:
                state["H"] = (M_WATER * P.cp(0.0) + p["m_beaker"] * CP_GLASS) * p["T_water"]   # J relative to 0 C
                state["poured"] = 0.0; state["Tmix"] = Tcur; state["Tacid"] = Tcur
            # pour: add acid mixture mass (at its current temperature) and its dilution heat
            dm = min(M_ACID_TOT * dt / tp, M_ACID_TOT - state["poured"]) if frac < 1 else 0.0
            if dm > 0:
                y0 = state["poured"] / (state["poured"] + M_WATER)
                state["poured"] += dm
                y1 = state["poured"] / (state["poured"] + M_WATER)
                mt0 = state["poured"] - dm + M_WATER; mt1 = state["poured"] + M_WATER
                dq = mt1 * P.q_mix(y1) - mt0 * P.q_mix(y0)       # extra heat released by this addition
                state["H"] += dm * P.cp(0.96) * state["Tacid"] + M_SOLID * CP_SOLID * state["Tacid"] * dm / M_ACID_TOT + dq
            y = state["poured"] / (state["poured"] + M_WATER)
            Cmix = (state["poured"] + M_WATER) * P.cp(y * 0.96) + p["m_beaker"] * CP_GLASS + M_SOLID * CP_SOLID * state["poured"] / M_ACID_TOT
            Tcur = state["H"] / Cmix
            state["H"] -= dt * p["UA_C"] * (Tcur - p["T_air"])
        T[i] = Tcur
        if i == 0:
            pass
    return t / 60.0, T


M_ACID_TOT = M_ACID_A + M_ACID_G
M_SOLID = M_KMNO4 + M_GR
state = {}
C_A_full = M_ACID_A * P.cp(0.96) + CENTRAL["m_flask"] * CP_GLASS + M_KMNO4 * CP_SOLID
C_B = C_A_full + M_ACID_G * P.cp(0.96) + M_GR * CP_SOLID


def peaks(tm, T):
    def win(a, b): s = (tm >= a) & (tm < b); return float(T[s].max()), float(tm[s][np.argmax(T[s])])
    def at(x): return float(np.interp(x, tm, T))
    pa, ta = win(0, 60); pb, tb = win(60, 300); pc, tc = win(300, 330)
    return dict(A_peak=pa, A_tpeak=ta, A_rise=pa - at(0), B_peak=pb, B_tpeak=tb, B_rise=pb - at(60.5),
                C_peak=pc, C_tpeak=tc, C_rise=pc - at(299.9), C_at_360=at(360), C_at_420=at(420))


MEAS = dict(A_rise=31.0 - 26.1, B_rise=45.3 - 30.0, C_rise=92.8 - 31.1, A_peak=31.0, B_peak=45.3, C_peak=92.8,
            C_at_360=49.2, C_at_420=38.0, A_tpeak=15.1, B_tpeak=89.5, C_tpeak=302.0)


def band(meas):
    return max(0.25 * meas, 2.0)


if __name__ == "__main__":
    tm, T = simulate(CENTRAL)
    pc = peaks(tm, T)
    # one-at-a-time ranges
    spread = {}
    for k, (lo, hi) in RANGES.items():
        res = []
        for v in (lo, hi):
            p = dict(CENTRAL); p[k] = v
            res.append(peaks(*simulate(p, dt=2.0)))
        spread[k] = {x: [min(r[x] for r in res), max(r[x] for r in res)] for x in pc}
    # combined envelope over the ranges that act on each step (corner cases)
    env = {}
    for step, keys in (("A", ["dH_A", "tfeed_A", "UA_A"]), ("B", ["f_B", "tau_B", "UA_B"]), ("C", ["t_pour", "UA_C", "T_water"])):
        vals = []
        for combo in itertools.product(*[RANGES[k] for k in keys]):
            p = dict(CENTRAL); p.update(dict(zip(keys, combo)))
            vals.append(peaks(*simulate(p, dt=2.0)))
        env[step] = {x: [min(v[x] for v in vals), max(v[x] for v in vals)] for x in (f"{step}_rise", f"{step}_peak")}
    verdict = {}
    for s in "ABC":
        m = MEAS[f"{s}_rise"]; c = pc[f"{s}_rise"]
        verdict[s] = dict(measured_rise=m, central_rise=round(c, 2), band=round(band(m), 2), within=abs(c - m) <= band(m),
                          envelope_rise=[round(x, 2) for x in env[s][f"{s}_rise"]],
                          envelope_contains_measured=env[s][f"{s}_rise"][0] <= m <= env[s][f"{s}_rise"][1])
    # back-calculations (labelled as such): what heat or UA the measured step-B and quench rises imply
    back = {"note": "back-calculations, not predictions: what the measured trace implies if everything else is central"}
    for ua in (0.5, 1.0, 2.0):
        lo, hi = 0.1, 40.0
        for _ in range(18):
            mid = 0.5 * (lo + hi); p = dict(CENTRAL); p["f_B"] = mid; p["UA_B"] = ua
            if peaks(*simulate(p, dt=2.0))["B_rise"] < MEAS["B_rise"]: lo = mid
            else: hi = mid
        back[f"B_heat_multiple_of_Lakhe_129kJ_at_UA_{ua}"] = round(0.5 * (lo + hi), 2)
    lo, hi = 0.2, 1.2
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        orig = P.q_mix
        P.q_mix = (lambda f: (lambda y, w_acid=0.96: f * orig(y, w_acid)))(mid)
        r = peaks(*simulate(CENTRAL, dt=2.0)); P.q_mix = orig
        if r["C_rise"] > MEAS["C_rise"]: hi = mid
        else: lo = mid
    back["C_dilution_heat_fraction_matching_rise"] = round(0.5 * (lo + hi), 3)
    for wa in (0.93, 0.95):
        orig = P.q_mix
        P.q_mix = (lambda y, w_acid=0.96, _o=orig, _w=wa: _o(y, _w))
        p = dict(CENTRAL); p["T_water"] = 25.0
        back[f"C_rise_if_acid_{wa}_and_water_25C"] = round(peaks(*simulate(p, dt=2.0))["C_rise"], 2); P.q_mix = orig
    out = dict(central_inputs=CENTRAL, ranges=RANGES, notes=NOTES, measured=MEAS, central=pc, one_at_a_time=spread,
               envelope=env, verdict=verdict, back_calculation=back,
               trace=dict(t_min=tm[::30].round(2).tolist(), T_C=T[::30].round(2).tolist()))
    json.dump(out, open("lumped_le2023.json", "w"), indent=1)
    print(json.dumps(verdict, indent=1)); print(json.dumps(pc, indent=1)); print(back)
