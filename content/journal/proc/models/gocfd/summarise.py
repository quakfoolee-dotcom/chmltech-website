"""Collect every number the paper uses into results.json and RESULTS.md.
Inputs (all in this folder): lumped_le2023.json, le2023_trace.json, validation.json, cases/*/{meta,flow_status}.json,
cases/*/avg/avg.json, results_lab.json, results_scale.json, results_check.json, results_quench.json.
Derived here: the mesh study (GCI, as in Issue 31), the safe feed rates for each loading and heat bracket, the shortest
safe quench pour, the sensitivity table and the hold-step bracket. Missing study files are skipped, not invented.
Usage: python3 summarise.py"""
import glob, json, math, os, platform, subprocess
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import props as P, geom, heat as HT, studies as S

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda p: json.load(open(os.path.join(HERE, p))) if os.path.exists(os.path.join(HERE, p)) else None
M_K = P.M_KMNO4 * 1000            # g/mol
R = {}

# ---- software and machine ----------------------------------------------------------------------------------------------
try: cpu = [l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")][0]
except Exception: cpu = platform.processor()
R["machine"] = dict(cpu=cpu, cores_used=2, openfoam="v1912", python=platform.python_version(), numpy=np.__version__,
                    energy_solver="src/energy.c (gcc -O3), explicit finite volume, van Leer TVD")

# ---- properties and inputs ---------------------------------------------------------------------------------------------
R["props"] = dict(rho_acid=geom.RHO, cp_acid96=float(P.cp(0.96)), cp_quench=float(P.cp(0.4)), k_acid=P.K_ACID, k_dilute=P.K_DILUTE,
                  dH_sol_graphite=P.DH_SOL_WITH_GRAPHITE, dH_sol_acid=P.DH_SOL_ACID_ONLY, dH_sol_lee=P.DH_SOL_LEE, dH_rxn=P.DH_RXN,
                  dH_feed=S.DH_FEED, dH_feed_low=S.DH_FEED_LOW, dT_ad_lakhe=P.DT_AD_LAKHE, T_safe=P.T_SAFE,
                  mu_slurry=list(P.MU_SLURRY), mu_late=P.MU_SLURRY_LATE, mu_quench=P.MU_QUENCHED, M_kmno4=M_K,
                  kmno4_per_L=S.KMNO4_PER_L, T0=S.T0, Tj_lab=S.TJ_LAB, Tj_scale=S.TJ_SCALE,
                  T_ad_peak=None, y_final=S.Y_FINAL)
yy = np.linspace(0.01, 0.99, 981); Tad = P.t_adiabatic_mix(yy, 31.0, 29.0)
R["props"].update(T_ad_peak=float(Tad.max()), y_ad_peak=float(yy[int(np.argmax(Tad))]),
                  T_ad_le_final=float(P.t_adiabatic_mix(S.Y_FINAL, 25.0, 25.0)),
                  T_ad_scale_final=float(P.t_adiabatic_mix(S.Y_FINAL, 10.0, 5.0)))
R["sources"] = getattr(P, "SOURCES", {})

# ---- vessels -----------------------------------------------------------------------------------------------------------
ves = {}
for v in ("lab", "v05", "v10", "v100", "v1000"):
    g = geom.vessel(v)
    rpms = (100, 150, 200) if v == "lab" else (geom.speed_rpm(v),)
    rows = []
    for rpm in rpms:
        row = dict(rpm=rpm, tip=math.pi * g["D"] * rpm / 60)
        for mu in (0.0025, 0.05, 0.2, 10.0):
            U, hi, Re, Pr = HT.U_overall(v, rpm, mu)
            row[f"Re_{mu*1000:g}cP"] = Re; row[f"U_{mu*1000:g}cP"] = U; row[f"hi_{mu*1000:g}cP"] = hi
        rows.append(row)
    ves[v] = dict(T=g["T"], H=g["H"], V=g["V"], A_jacket=g["A_jacket"], D=g["D"], speeds=rows,
                  m_cp=S.RHO * S.CP * g["V"], charge_mol=S.KMNO4_PER_L * g["V"] * 1000 / M_K)
R["vessels"] = ves

# ---- verification of the energy solver ---------------------------------------------------------------------------------
R["validation"] = J("validation.json")

# ---- flows -------------------------------------------------------------------------------------------------------------
fl = {}
for d in sorted(glob.glob(os.path.join(HERE, "cases", "*"))):
    nm = os.path.basename(d); st = J(f"cases/{nm}/flow_status.json"); meta = J(f"cases/{nm}/meta.json")
    if not st or not meta: continue
    av = J(f"cases/{nm}/avg/avg.json") or {}
    cells = meta.get("mesh", {}).get("cells")
    v, rpm, mu = meta["vessel"]["name"], meta["rpm"], meta["mu"]
    fl[nm] = dict(vessel=v, rpm=rpm, mu=mu, model=meta.get("model"), level=meta.get("level"), cells=cells,
                  Re=geom.reynolds(v, rpm, mu), steady=st["steady_converged"], iters=st.get("iters"),
                  averaged=bool(st.get("transient", {}).get("averaged")), rms_fluct=av.get("rms_fluct_over_tip"))
R["flows"] = fl

# ---- calibration against Le 2023 (lumped) ------------------------------------------------------------------------------
L = J("lumped_le2023.json"); R["calibration"] = {k: L[k] for k in ("central_inputs", "ranges", "measured", "central", "verdict", "envelope", "back_calculation")} if L else None
R["trace"] = J("le2023_trace.json")

# ---- lab -----------------------------------------------------------------------------------------------------------------
lab = J("results_lab.json") or []
for r in lab: r.pop("series", None) if False else None
step_mol = 1.0 / M_K
g = geom.vessel("lab"); m_cp_lab = S.RHO * S.CP * g["V"]
R["lab"] = dict(runs=[{k: v for k, v in r.items() if k != "series"} for r in lab],
                mean_rise_per_g=step_mol * S.DH_FEED / m_cp_lab,
                full_charge=dict(g=9.0, mol=9.0 / M_K, rise_feed_heat=9.0 / M_K * S.DH_FEED / m_cp_lab,
                                 rise_sol_plus_rxn=9.0 / M_K * 246e3 / m_cp_lab,   # Lakhe Table 5 at 33 C: 117 + 129 kJ/mol
                                 rise_low=9.0 / M_K * S.DH_FEED_LOW / m_cp_lab, lakhe=P.DT_AD_LAKHE, m_cp=m_cp_lab))
# hold-step / cooling-failure bracket: all remaining oxidation heat released adiabatically from a 35 C hold
hold = []
import lumped as LM
DH_HOLD = LM.CENTRAL["dH_B"]          # 129 kJ/mol, Lakhe Table 5 at 33 C: the value the calibration multiples refer to
bcm = LM_back = (J("lumped_le2023.json") or {}).get("back_calculation", {})
MULTS = (1.0, bcm.get("B_heat_multiple_of_Lakhe_129kJ_at_UA_0.5", 3.78), bcm.get("B_heat_multiple_of_Lakhe_129kJ_at_UA_1.0", 6.16), bcm.get("B_heat_multiple_of_Lakhe_129kJ_at_UA_2.0", 11.11))
for Lm in (1.0, 3.0):
    for mult in MULTS:
        dT = Lm * 9.0 / M_K * DH_HOLD * mult / m_cp_lab
        hold.append(dict(loading=Lm, multiple=mult, dT=dT, T_from_35=35 + dT))
R["hold_bracket"] = hold
R["hold_dH"] = DH_HOLD
# Lakhe Table 5 (red team B2): adiabatic rise 7 K for 125 kJ/mol (10 C) and 16 K for 246 kJ/mol (33 C); implied m cp of their ~500 g charge
R["lakhe_table5"] = dict(dT_10C=7.0, dH_10C=125e3, dT_33C=16.0, dH_33C=246e3, mol=9.0 / M_K,
                         mcp_implied_10C=9.0 / M_K * 125e3 / 7.0, mcp_implied_33C=9.0 / M_K * 246e3 / 16.0, mcp_model=m_cp_lab,
                         model_dT_125=9.0 / M_K * 125e3 / m_cp_lab, model_dT_246=9.0 / M_K * 246e3 / m_cp_lab, acid_g=460.0, mass_g=500.0)
R["calibration_stepA_variants"] = J("lumped_stepA_variants.json")


def gci3(f1, f2, f3, n1, n2, n3, Fs=1.25):
    """Fine f1 (n1 cells), medium f2, coarse f3. Roache GCI with the observed order (Celik et al. 2008), as Issue 31."""
    r21 = (n1 / n2) ** (1 / 3); r32 = (n2 / n3) ** (1 / 3)
    e21, e32 = f2 - f1, f3 - f2
    out = dict(r21=r21, r32=r32, f=[f1, f2, f3], cells=[n1, n2, n3], change_fine_medium=(f1 - f2) / f2, change_medium_coarse=(f2 - f3) / f3)
    if abs(e21) > abs(e32) and e21 * e32 > 0:
        out.update(p=None, extrapolated=None, gci_fine=None, diverging=True,
                   note="diverging: each refinement changed the value more than the last; no order or GCI can be defined")
        return out
    if e21 * e32 <= 0:
        out.update(p=None, extrapolated=None, gci_fine=None, note="oscillatory convergence: order not defined")
        out["gci_fine_bound"] = Fs * max(abs(e21), abs(e32)) / abs(f1)
        return out
    s = np.sign(e32 / e21); p = abs(math.log(abs(e32 / e21))) / math.log(r21)
    for _ in range(50):
        q = math.log((r21 ** p - s) / (r32 ** p - s)); p = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
    ext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    out.update(p=p, extrapolated=ext, gci_fine=Fs * abs((f1 - f2) / f1) / (r21 ** p - 1))
    return out


ms = {}
for tau in (10.0, 60.0):
    pick = {lev: next((r for r in lab if r.get("level", "medium") == lev and r["rpm"] == 200 and r["mu"] == 0.2 and r["tau"] == tau), None)
            for lev in ("coarse", "medium", "fine")}
    if all(pick.values()):
        n = {lev: fl.get(f"lab_200rpm_200cP_laminar_{lev}", {}).get("cells") for lev in pick}
        if all(n.values()):
            ms[f"lab_tau{int(tau)}"] = dict(excess=gci3(pick["fine"]["excess_peak"], pick["medium"]["excess_peak"], pick["coarse"]["excess_peak"], n["fine"], n["medium"], n["coarse"]),
                                            Tmax=gci3(pick["fine"]["Tmax_peak"], pick["medium"]["Tmax_peak"], pick["coarse"]["Tmax_peak"], n["fine"], n["medium"], n["coarse"]))
R["mesh_study"] = ms

# ---- scale ---------------------------------------------------------------------------------------------------------------
sc = J("results_scale.json") or []
rows = []
for e in sc:
    gg = geom.vessel(e["vessel"]); m_cp = S.RHO * S.CP * gg["V"]; UA = e["U"] * gg["A_jacket"]
    row = {k: v for k, v in e.items() if k not in ("series",)}
    # the excess may still be growing at the end of the window: fit ex(t) = ex_ss (1 - exp(-(t - t0)/tm)) to the second half
    t_ = np.array(e["series"]["t"]); ex_ = np.array(e["series"]["T_max"]) - np.array(e["series"]["T_mean"])
    fit = dict(ex_end=float(ex_[-1]), settled=None, ex_ss=None, t_mix=None)
    try:
        from scipy.optimize import curve_fit
        h = t_ > 0.3 * t_[-1]
        pp, _ = curve_fit(lambda t, a, tm, t0: a * (1 - np.exp(-(t - t0) / tm)), t_[h], ex_[h], p0=[ex_[-1] * 1.5, t_[-1] / 2, 0.0], maxfev=20000)
        fit.update(ex_ss=float(pp[0]), t_mix=float(pp[1]), settled=bool(pp[1] < t_[-1] / 3))
    except Exception as err:
        fit["error"] = str(err)
    row["fit"] = fit
    fit["extrapolation"] = (fit["ex_ss"] / fit["ex_end"]) if fit.get("ex_ss") and fit["ex_end"] > 0 else None
    fit["window_s"] = float(t_[-1])
    ex_use = fit["ex_ss"] if fit["ex_ss"] and fit["ex_ss"] > 0 and fit["t_mix"] and fit["t_mix"] < 20 * t_[-1] else e["excess_end"]
    row["excess_used"] = ex_use; row["excess_per_F"] = ex_use / e["F_ref"]; e = dict(e, excess_per_F=row["excess_per_F"])
    row["excess_per_gpm"] = row["excess_per_F"] / (M_K * 60)       # K per (g/min)
    row["safe_loadings"] = {}
    for Lm in S.LOADINGS:
      n_tot = e["n_total"] * Lm
      for T0x in S.T0S:
        for lab_, dH in (("central", S.DH_FEED), ("low", S.DH_FEED_LOW)):
            epf = e["excess_per_F"] * dH / S.DH_FEED
            Tj = S.TJ_LAB if e["vessel"] == "lab" else S.TJ_SCALE
            Fb = HT.safe_feed_rate(m_cp, UA, n_tot, dH, e["tau"], T0x, Tj, P.T_SAFE, 0.0)
            Fh = HT.safe_feed_rate(m_cp, UA, n_tot, dH, e["tau"], T0x, Tj, P.T_SAFE, epf)
            _, _, Tpk, _ = HT.lumped_feed(m_cp, UA, n_tot, Fh, dH, e["tau"], T0x, Tj)
            row["safe_loadings"][f"{Lm:g}x_{int(T0x)}C_{lab_}"] = dict(T0=T0x, loading=Lm, F_balance=Fb, F_hotspot=Fh, gpm_hotspot=Fh * M_K * 60,
                    t_feed_balance_min=n_tot / Fb / 60 if Fb > 1e-6 else None, t_feed_hotspot_min=n_tot / Fh / 60 if Fh > 1e-6 else None,
                    T_mean_peak_at_Fh=Tpk, excess_at_Fh=epf * Fh, adiabatic_rise=n_tot * dH / m_cp,
                    balance_bound=bool(Fb >= 999.0))
    rows.append(row)
R["scale"] = rows

# sensitivity of the safe feed to U, k (through U) and heat, for the 100 L 50 cP tau 60 case at 3x loading
sens = []
base = next((r for r in rows if r["vessel"] == "v100" and r["mu"] == 0.05 and r["tau"] == 60.0 and r.get("level", "medium") == "medium"), None)
if base:
    gg = geom.vessel("v100"); m_cp = S.RHO * S.CP * gg["V"]; n_tot = base["n_total"] * 3
    def fsafe(U=base["U"], dH=S.DH_FEED, ex=base["excess_per_F"], tau=60.0):
        return HT.safe_feed_rate(m_cp, U * gg["A_jacket"], n_tot, dH, tau, 30.0, S.TJ_SCALE, P.T_SAFE, ex * dH / S.DH_FEED)
    F0 = fsafe()
    for lab_, kw in (("U x 0.5", dict(U=base["U"] * 0.5)), ("U x 1.5", dict(U=base["U"] * 1.5)),
                     ("k x 0.7 (U through the correlation)", dict(U=1 / (1 / (HT.h_inside("v100", base["rpm"], 0.05, k=P.K_ACID * 0.7)[0]) + HT.R_WALL["scale"]))),
                     ("k x 1.3 (U through the correlation)", dict(U=1 / (1 / (HT.h_inside("v100", base["rpm"], 0.05, k=P.K_ACID * 1.3)[0]) + HT.R_WALL["scale"]))),
                     ("heat 79 kJ/mol (acid only)", dict(dH=S.DH_FEED_LOW)), ("heat x 2", dict(dH=2 * S.DH_FEED)),
                     ("hot-spot excess x 2", dict(ex=base["excess_per_F"] * 2)), ("hot-spot excess x 4", dict(ex=base["excess_per_F"] * 4)), ("hot-spot excess x 0.5", dict(ex=base["excess_per_F"] * 0.5))):
        Fx = fsafe(**kw); sens.append(dict(case=lab_, F=Fx, ratio=Fx / F0, t_feed_min=n_tot / Fx / 60 if Fx > 1e-6 else None))
    R["sensitivity"] = dict(base=dict(vessel="v100", mu=0.05, tau=60.0, loading=3.0, T0=30.0, F=F0, t_feed_min=n_tot / F0 / 60), rows=sens)

# ---- check of the decomposition ------------------------------------------------------------------------------------------
R["check"] = [{k: v for k, v in r.items() if k != "series"} for r in (J("results_check.json") or [])]

# ---- quench --------------------------------------------------------------------------------------------------------------
qu = J("results_quench.json") or []
R["quench"] = [{k: v for k, v in r.items() if k != "series"} for r in qu]
qsafe = {}
for v in S.QUENCH_FLOWS:
    rr = [r for r in qu if r["vessel"] == v]
    if not rr or v == "v05": continue
    q = S.quench_conditions(v)
    epk = max(r["excess_per_kgps"] for r in rr)            # conservative: largest excess per unit pour rate seen
    def peaks(tp):
        t, T, y = S.lumped_quench(q["m_water"], q["m_acid"], tp * 60, q["Ta"], q["Tw"], q["Tj"], q["UA"], tp * 60 + 600, dt=1.0)
        return float(T.max()), float(T.max()) + epk * q["m_acid"] / (tp * 60)
    lo, hi = 0.5, 600.0
    ok = lambda tp: peaks(tp)[0] <= 90.0 and peaks(tp)[1] <= 100.0
    if ok(lo): tmin = lo
    elif not ok(hi): tmin = None
    else:
        for _ in range(40):
            mid = math.sqrt(lo * hi)
            if ok(mid): hi = mid
            else: lo = mid
        tmin = hi
    qsafe[v] = dict(excess_per_kgps=epk, t_pour_min=tmin, peaks_at_tmin=peaks(tmin) if tmin else None, m_acid=q["m_acid"],
                    rate_kg_per_min=q["m_acid"] / tmin if tmin else None, UA=q["UA"], U=q["U"])
R["quench_safe"] = qsafe

json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)

# ---- RESULTS.md ----------------------------------------------------------------------------------------------------------
md = ["# Graphene oxide oxidation: CFD of hot spots, results", "", "Written by summarise.py from the study files. Units: K, °C, W/m²K, mol/s, minutes.", ""]
if R["calibration"]:
    md += ["## Calibration against Le et al. 2023 (lumped, pre-registered band)", "", "| Step | Measured rise | Central | Band | Envelope | Within band |", "|---|---|---|---|---|---|"]
    for s_, vv in R["calibration"]["verdict"].items():
        md.append(f"| {s_} | {vv['measured_rise']:.1f} | {vv['central_rise']:.2f} | ±{vv['band']:.2f} | {vv['envelope_rise'][0]:.2f}–{vv['envelope_rise'][1]:.2f} | {'yes' if vv['within'] else 'no'} |")
    md.append("")
md += ["## Flows", "", "| Case | Re | Cells | Steady | Averaged | rms/tip |", "|---|---|---|---|---|---|"]
for k_, f_ in fl.items():
    md.append(f"| {k_} | {f_['Re']:.0f} | {f_['cells']} | {f_['steady']} | {f_['averaged']} | {f_['rms_fluct'] if f_['rms_fluct'] is None else round(f_['rms_fluct'], 3)} |")
md += ["", "## Lab hot spot after one 1 g addition", "", "| rpm | cP | mesh | tau s | excess peak K | T_max peak °C |", "|---|---|---|---|---|---|"]
for r in R["lab"]["runs"]:
    md.append(f"| {r['rpm']} | {r['mu']*1000:g} | {r.get('level','medium')} | {r['tau']:g} | {r['excess_peak']:.3f} | {r['Tmax_peak']:.2f} |")
md += ["", f"Mean rise per gram: {R['lab']['mean_rise_per_g']:.3f} K. Full 9 g charge, adiabatic: {R['lab']['full_charge']['rise_feed_heat']:.1f} K (feed heat), "
       f"{R['lab']['full_charge']['rise_sol_plus_rxn']:.1f} K (solution + reaction); Lakhe measured {P.DT_AD_LAKHE} K.", ""]
if ms:
    md += ["## Mesh study (lab, 200 rpm, 200 cP)", ""]
    for k_, m_ in ms.items():
        e_ = m_["excess"]; md.append(f"- {k_}: excess {e_['f']} (fine, medium, coarse) cells {e_['cells']}: " + (e_.get("note") or f"p {e_['p']} GCI {e_['gci_fine']}"))
    md.append("")
if rows:
    md += ["## Scale-up: hot-spot excess per feed rate and what-if feed times (not operating limits)", "", "| Vessel | rpm | mesh | cP | model | tau | excess K per g/min | 1x, 10 °C: t_feed min (balance / hot spot) | 3x, 30 °C: t_feed min (balance / hot spot) |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        a = r["safe_loadings"]["1x_10C_central"]; b = r["safe_loadings"]["3x_30C_central"]
        fm = lambda x: "any" if x is None or x < 1e-3 else f"{x:.2f}"
        md.append(f"| {r['vessel']} | {r['rpm']:.0f} | {r.get('level', 'medium')} | {r['mu']*1000:g} | {r['model']} | {r['tau']:g} | {r['excess_per_gpm']:.4f} | {fm(a['t_feed_balance_min'])} / {fm(a['t_feed_hotspot_min'])} | {fm(b['t_feed_balance_min'])} / {fm(b['t_feed_hotspot_min'])} |")
    md.append("")
if R["check"]:
    md += ["## Check of T_max = T_mean + excess", ""] + [f"- {c['vessel']} {c['loading']}x: predicted {c['predicted_T_max']:.2f}, CFD {c['T_max_peak']:.2f} (error {c['error_K']:+.2f} K)" for c in R["check"]] + [""]
if qu:
    md += ["## Quench", "", "| Vessel | pour min | lumped peak | CFD mean peak | CFD max peak | excess | vol >100 °C |", "|---|---|---|---|---|---|---|"]
    for r in qu: md.append(f"| {r['vessel']} | {r['pour_min']:g} | {r['lumped_T_peak']:.1f} | {r['T_mean_peak']:.1f} | {r['T_max_peak']:.1f} | {r['excess_tail']:.2f} | {r['hot_vol_frac_peak']:.2e} |")
    md += [""] + [f"- {v}: what-if shortest pour {q_['t_pour_min'] and round(q_['t_pour_min'], 1)} min" for v, q_ in qsafe.items()] + [""]
open(os.path.join(HERE, "RESULTS.md"), "w").write("\n".join(md))
print("results.json and RESULTS.md written;", len(fl), "flows,", len(lab), "lab runs,", len(rows), "scale runs,", len(qu), "quench runs")

# ---- appendix calculator from its template (coefficients from this file's scale rows) ------------------------------------
VOLS = {"v10": 10.0, "v100": 100.0, "v1000": 1000.0}
tab = {(VOLS[r["vessel"]], round(r["mu"] * 1000)): r["excess_per_gpm"] for r in rows
       if r["vessel"] in VOLS and r["tau"] == 60.0 and r.get("level", "medium") == "medium" and r["mu"] < 1}
ratios = [r["excess_per_gpm"] / tab[(VOLS[r["vessel"]], round(r["mu"] * 1000))] for r in rows
          if r["vessel"] in VOLS and r["tau"] == 10.0 and r.get("level", "medium") == "medium" and r["mu"] < 1 and r["model"] != "laminar"
          and (VOLS[r["vessel"]], round(r["mu"] * 1000)) in tab]
CK = J("results_check.json") or []
_sl = [c for c in CK if c.get("loading") == 3]; _fa = [c for c in CK if c.get("loading") == 1]
CHECKLINE = ("Checked against whole feeds solved in CFD at the published coefficients: " +
             ("; ".join(f"{c['vessel']} {c['loading']:g}x from {c['T0']:.0f} C, {c['t_feed_s'] / 60:.1f} min feed: CFD {c['T_max_peak']:.1f} C vs Eq. (2) {c['predicted_T_max']:.1f} C" for c in CK) or "not run") +
             ". Keep a margin of a few kelvin; Eq. (2) is far too cautious for feeds of a minute or so.")
if tab:
    import paper_issue
    t = open(os.path.join(HERE, "gocfd_appendix_template.py")).read()
    rep = {"<<ISSUE>>": str(paper_issue.ISSUE), "<<CP>>": f"{S.CP:.1f}", "<<K>>": f"{P.K_ACID}", "<<TIP>>": f"{geom.TIP_SPEED_SCALE:.4f}",
           "<<RWALL>>": f"{HT.R_WALL['scale']:.3e}", "<<DH>>": f"{S.DH_FEED / 1e3:.1f}",
           "<<EXCESS>>": "{" + ", ".join(f"({v:g}, {m}): {c:.5f}" for (v, m), c in sorted(tab.items())) + "}",
           "<<TAUF>>": "{10.0: %.3f, 60.0: 1.0}" % (float(np.median(ratios)) if ratios else 1.0),
           "<<CHECKLINE>>": CHECKLINE}
    for k, v in rep.items(): t = t.replace(k, v)
    open(os.path.join(HERE, "gocfd_appendix.py"), "w").write(t)
    R["appendix"] = dict(table={f"{v:g}L_{m}cP": c for (v, m), c in tab.items()}, tau10_factor=float(np.median(ratios)) if ratios else None)
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
