"""Collect the study files into results.json and RESULTS.md, and apply the pass rule set beforehand (PREREGISTRATION.md).
Usage: python3 -I summarise.py"""
import json, os, platform
import numpy as np
import plant as PL, geom, heat as HT, batches as BT, twin as TW, evaluate as EV

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
J = lambda p: json.load(open(p)) if os.path.exists(p) else None
MAIN = ["N0", "H1", "H2", "H3", "F1", "F2", "HS", "C1", "M1", "S1"]
BASE = ("probe", "bulk", "open_loop")
R = {}

# ---------------------------------------------------------------- set-up
g = geom.vessel("v100"); Mj, mccp = PL.jacket("v100")
flows = {}
for k in ("v100_40rpm_50cP", "v100_40rpm_200cP", "v100_20rpm_200cP", "v10_86rpm_50cP"):
    F = PL.load_flow(k)
    flows[k] = dict(vessel=F["vessel"], rpm=F["rpm"], mu=F["mu"], model=F["model"], U=PL.U_of(F), Re=geom.reynolds(F["vessel"], F["rpm"], F["mu"]),
                    cells=int(F["V"].size), dt=PL.stable_dt(F), div_rel=F["div_rel"], omega=F["omega"])
R["setup"] = dict(T=g["T"], H=g["H"], V=g["V"], A_jacket=g["A_jacket"], Mj=Mj, mccp=mccp, tau_jacket=Mj / mccp, rho=PL.RHO, cp=PL.CP,
                  dH=PL.DH, n_total=PL.n_total("v100"), kmno4_kg=PL.n_total("v100") * 0.15803, kmno4_per_L=PL.KMNO4_PER_L,
                  m_cp=PL.RHO * PL.CP * g["V"], n_total_v10=PL.n_total("v10"), flows=flows, T0=10.0, Tin=5.0, tau=60.0,
                  tau_probe=TW.TAU_PROBE, noise=EV.NOISE, T_event=EV.T_EVENT, t_score=EV.T_SCORE, main_probe=EV.MAIN_PROBE,
                  probes=[list(p) for p in PL.PROBES], th_feed=PL.TH_FEED,
                  batches={b["name"]: dict(tf=b["tf"], tend=b["tend"], segments=b["segments"]) for b in BT.BATCHES})

# ---------------------------------------------------------------- model development
dev = J("study_dev.json")
if dev:
    labs = []
    for v in dev.values():
        if v["label"] not in labs: labs.append(v["label"])
    rows = []
    for lab in labs:
        rr = {v["batch"]: v for v in dev.values() if v["label"] == lab}
        rows.append(dict(label=lab, n_zones=next(iter(rr.values()))["n_zones"], per_batch={b: dict(rms_hot=x["rms_hot"], bias_hot=x["bias_hot"],
                     rms_zones=x["rms_zones"], rms_mean=x["rms_mean"], rms_own_vs_cell=x["rms_own_hot_vs_cell"],
                     strat_true=x["strat_true_feedend"], strat_model=x["strat_model_feedend"]) for b, x in rr.items()},
                     mean_rms_hot=float(np.mean([x["rms_hot"] for x in rr.values()])), n_batches=len(rr)))
    ok = [r for r in rows if r["n_zones"] <= 300 and r["n_batches"] == 3]
    R["dev"] = dict(rows=rows, chosen=min(ok, key=lambda r: r["mean_rms_hot"])["label"] if ok else None)

# ---------------------------------------------------------------- main
main = J("study_main.json") or []
M = {m["name"]: m for m in main}
R["main"] = M
res_p = {}
if all(n in M for n in MAIN):
    def best_base(m): return min(m["scores"][b]["rms"] for b in BASE)
    p1 = {n: M[n]["scores"]["ekf"]["rms"] <= 0.5 * best_base(M[n]) for n in MAIN}
    n_all = sum(M[n]["scores"]["ekf"]["n"] for n in MAIN)
    cov = sum(M[n]["scores"]["ekf"]["coverage"] * M[n]["scores"]["ekf"]["n"] for n in MAIN) / n_all
    ln = sum(M[n]["scores"]["ekf"]["loc_n"] for n in MAIN)
    loc = sum((M[n]["scores"]["ekf"]["loc_hit"] or 0) * M[n]["scores"]["ekf"]["loc_n"] for n in MAIN) / ln if ln else None
    ev = [n for n in MAIN if M[n]["t_event"] is not None]
    inf = lambda x: np.inf if x is None else x
    p4a = {n: (M[n]["alarms"]["ekf"] is not None and inf(M[n]["alarms"]["ekf"]) <= inf(M[n]["alarms"]["probe"]) and
               inf(M[n]["alarms"]["ekf"]) <= inf(M[n]["alarms"]["bulk"])) for n in ev}
    fa = J("study_alarms.json") or {}
    fa_tot = sum(v["ekf"] for k, v in fa.items() if k in MAIN and M[k]["t_event"] is None)
    fa_done = all(k in fa for k in MAIN if M[k]["t_event"] is None)
    p5 = {n: M[n]["scores"]["ekf_wrongtau"]["rms"] <= 0.5 * best_base(M[n]) for n in MAIN}
    res_p = dict(P1=dict(per_batch=p1, n_pass=sum(p1.values()), need=8, passed=sum(p1.values()) >= 8),
                 P2=dict(coverage=cov, need=0.80, passed=cov >= 0.80),
                 P3=dict(hit=loc, n=ln, need=0.70, passed=loc is not None and loc >= 0.70),
                 P4=dict(events=ev, per_event=p4a, false_alarms=fa_tot, seeds=EV and 20, false_alarm_done=fa_done,
                         passed=all(p4a.values()) and fa_done and fa_tot <= 1),
                 P5=dict(per_batch=p5, n_pass=sum(p5.values()), need=6, passed=sum(p5.values()) >= 6))
    res_p["headline_holds"] = all(res_p[k]["passed"] for k in ("P1", "P2", "P3", "P4"))
    # extra, not in the rule
    res_p["extra"] = dict(
        ekf_vs_lumped=sum(M[n]["scores"]["ekf"]["rms"] < M[n]["scores"]["lumped_ekf"]["rms"] for n in MAIN),
        ekf_vs_probe=sum(M[n]["scores"]["ekf"]["rms"] < M[n]["scores"]["probe"]["rms"] for n in MAIN),
        coverage_noQ=sum(M[n]["scores"]["ekf_noQ"]["coverage"] * M[n]["scores"]["ekf_noQ"]["n"] for n in MAIN) / n_all,
        p1_noQ=sum(M[n]["scores"]["ekf_noQ"]["rms"] <= 0.5 * best_base(M[n]) for n in MAIN),
        p1_wrongtau_noQ=sum(M[n]["scores"]["ekf_wrongtau_noQ"]["rms"] <= 0.5 * best_base(M[n]) for n in MAIN))
# location baselines (added in revision after the red team; reported, not part of the rule)
if all(n in M for n in MAIN):
    loc = {}
    for n in MAIN:
        tr = EV.load_truth(n); tt = EV.truth_targets(tr); info = tt["M"]["info"]
        sel = (tr["at"] >= EV.T_SCORE) & (tt["hot"] - tt["vmean"] > 1.0)
        hz = tt["hot_zone"][sel]
        const = float(np.mean([info[z][0] == 1 and info[z][1] == 2 for z in hz])) if len(hz) else None
        top = float(np.mean([info[z][1] == 2 for z in hz])) if len(hz) else None
        inner_twin = M[n]["series"]["zone_est"]
        loc[n] = dict(n=int(sel.sum()), const_outer_top=const, true_top_third=top,
                      twin_rz=M[n]["scores"]["ekf"].get("loc_rz"), twin_inner_share=float(np.mean([info[int(z)][0] == 0 for z in inner_twin])))
    nn = sum(v["n"] for v in loc.values())
    res_p["location"] = dict(per_batch=loc, const_pooled=sum((v["const_outer_top"] or 0) * v["n"] for v in loc.values()) / nn,
                             twin_rz_pooled=sum((v["twin_rz"] or 0) * v["n"] for v in loc.values()) / nn,
                             top_pooled=sum((v["true_top_third"] or 0) * v["n"] for v in loc.values()) / nn)
    nx = [n for n in MAIN if n not in ("M1", "S1")]
    res_p["coverage"] = dict(per_batch={n: M[n]["scores"]["ekf"]["coverage"] for n in MAIN},
                             wrongtau={n: M[n]["scores"]["ekf_wrongtau"]["coverage"] for n in MAIN},
                             pooled_without_M1_S1=sum(M[n]["scores"]["ekf"]["coverage"] * M[n]["scores"]["ekf"]["n"] for n in nx) / sum(M[n]["scores"]["ekf"]["n"] for n in nx))
R["pass_rule"] = res_p
R["alarms"] = J("study_alarms.json")
R["layout"] = J("study_layout.json")
R["sensor"] = J("study_sensor.json")
R["tenl"] = J("study_tenl.json")
R["runtime"] = J("study_runtime.json")
R["machine"] = platform.processor() or platform.machine()
json.dump(R, open("results.json", "w"), indent=1, default=float)

# ---------------------------------------------------------------- RESULTS.md
L = ["# Results (summarise.py)", ""]
if R.get("dev"):
    L += ["## Model development (open loop, true parameters; hottest z24 zone RMS, K)", "| construction | zones | " +
          " | ".join(["D1", "D2", "D3"]) + " | mean |", "|---|---|---|---|---|---|"]
    for r in R["dev"]["rows"]:
        L.append(f"| {r['label']} | {r['n_zones']} | " + " | ".join(f"{r['per_batch'][b]['rms_hot']:.2f}" if b in r["per_batch"] else "–" for b in ("D1", "D2", "D3"))
                 + f" | {r['mean_rms_hot']:.2f} |")
    L += ["", f"Chosen: {R['dev']['chosen']}", ""]
if M:
    L += ["## Hottest-zone RMS error (K), t >= 120 s", "| batch | event (s) | EKF | EKF no Q | EKF wrong tau | probe | bulk | open loop | lumped EKF | coverage | loc |",
          "|" + "---|" * 11]
    for n in MAIN:
        if n not in M: continue
        s = M[n]["scores"]
        L.append(f"| {n} | {M[n]['t_event'] and round(M[n]['t_event'])} | {s['ekf']['rms']:.2f} | {s['ekf_noQ']['rms']:.2f} | {s['ekf_wrongtau']['rms']:.2f} | "
                 f"{s['probe']['rms']:.2f} | {s['bulk']['rms']:.2f} | {s['open_loop']['rms']:.2f} | {s['lumped_ekf']['rms']:.2f} | "
                 f"{s['ekf']['coverage']:.2f} | {s['ekf']['loc_hit']} |")
if res_p:
    L += ["", "## Pass rule", "```", json.dumps({k: (v if k == "headline_holds" else {kk: vv for kk, vv in v.items() if kk != "per_batch"}) for k, v in res_p.items()}, indent=1, default=str), "```"]
open("RESULTS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
