"""Write RESULTS.md, a readable summary of results.json (PINN paper)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results.json")))
L = ["# Results — PINN against a conventional solver", "", f"Machine: {R['machine']['cpu']}, one thread per run, no GPU. Software: " +
     ", ".join(f"{k} {v}" for k, v in R["software"].items()) + ".", "",
     "## 1. Boundary layer, c' = c''/Pe (maximum error at 2,001 points; CPU s)", "",
     "| Pe | PINN max error, 3 seeds (min / median / max) | PINN CPU s (median) | FD central nodes to match | FD CPU s | ratio |", "|---|---|---|---|---|---|"]
for pe, s in R["fwd1d"].items():
    m = R["match1d"][pe]
    L.append(f"| {pe} | {s['max_abs']['min']:.2e} / {s['max_abs']['median']:.2e} / {s['max_abs']['max']:.2e} | {s['cpu_s']['median']:.1f} | "
             f"{m['fd_n'] or '–'} | {m['fd_cpu'] if m['fd_cpu'] is None else f'{m['fd_cpu']:.2e}'} | {m['ratio'] if m['ratio'] is None else f'{m['ratio']:.0f}'} |")
L += ["", "Pe = 200 with 201 points: every seed failed; `200_n2001` is the same with 2,001 points. The FD match at Pe = 200 is against a failed PINN and means nothing.", "",
      "### Finite differences (max error, interpolated / at nodes; CPU s)", "", "| Pe | scheme | nodes | max error | node max error | CPU s |", "|---|---|---|---|---|---|"]
for r in R["fd1d"]:
    L.append(f"| {r['Pe']:g} | {r['scheme']} | {r['n']} | {r['max_abs']:.2e} | {r['node_max_abs']:.2e} | {r['cpu_s']:.2e} |")
L += ["", "## 2. Hyperparameters at Pe = 50 (max error per seed; CPU s median)", "", "| configuration | seed 0 | seed 1 | seed 2 | CPU s |", "|---|---|---|---|---|"]
for k, s in R["hyper1d"].items():
    L.append(f"| {k} | " + " | ".join(f"{r['max_abs']:.2e}" for r in s["runs"]) + f" | {s['cpu_s']['median']:.1f} |")
h = R["hyper1d_spread"]; L += ["", f"Spread over {h['nruns']} runs: {h['min']:.2e} to {h['max']:.2e} (factor {h['ratio']:.0f}).", ""]
I = R["inv1d"]
L += ["## 3. Inverse, 1D (true Pe = 8)", "", "| draw | least squares Pe (±SE) | PINN Pe, seeds 0/1/2 | PINN CPU s |", "|---|---|---|---|"]
for f in I["fit"]:
    ps = sorted([p for p in I["pinn"] if p["draw"] == f["draw"]], key=lambda p: p["seed"])
    L.append(f"| {f['draw']} | {f['Pe_est']:.3f} ± {f['se']:.3f} | " + " / ".join(f"{p['Pe_est']:.3f}" for p in ps) + f" | {sum(p['cpu_s'] for p in ps) / len(ps):.1f} |")
L += ["", "## 4. Lid-driven cavity, Re = 100", "", "| OpenFOAM mesh | iterations | CPU s | Ghia RMS | u min | error vs 128² |", "|---|---|---|---|---|---|"]
for n, r in R["foam"].items():
    L.append(f"| {n} × {n} | {r['iterations']} | {r['cpu_s']} | {r['ghia_rms']:.4f} | {r['umin']:.4f} | {R.get('foam_vs128', {}).get(n, 0):.3%} |")
for cfg, s in R["cav_pinn"].items():
    L += ["", f"PINN, wall weight {s['w_bc']:g}" + (", L-BFGS cap 10,000 evaluations (long run):" if cfg == "long" else ":"), "", "| seed | error vs OpenFOAM 128² | near walls | interior | Ghia RMS | u min | CPU s | final PDE | final wall |", "|---|---|---|---|---|---|---|---|---|"]
    for r in s["runs"]:
        L.append(f"| {r['seed']} | {r['l2_vs_foam128']:.2%} | {r['l2_wall_band']:.2%} | {r['l2_interior']:.2%} | {r['ghia_rms']:.4f} | {r['umin']:.4f} | {r['cpu_s']:.0f} | {r['final_pde']:.2e} | {r['final_bc']:.2e} |")
C = R["inv_cav"]
L += ["", "## 5. Inverse, cavity (true Re = 100)", ""]
if C["foam"]: L.append(f"OpenFOAM search on 64 × 64: Re = {C['foam']['Re_est']:.2f} ({C['foam']['err_pct']:+.2f}%), {C['foam']['nsolves']} solves, {C['foam']['cpu_s']:.1f} CPU s.")
for p in C["pinn"]: L.append(f"- PINN seed {p['seed']} (L-BFGS cap 2,000 evaluations): Re = {p['Re_est']:.2f} ({p['err_pct']:+.2f}%), {p['cpu_s']:.0f} CPU s, field error vs OpenFOAM 128² {p['l2_vs_foam128']:.2%}")
for p in R.get("inv_cav_long", {}).get("pinn", []): L.append(f"- PINN seed {p['seed']} (cap 10,000, stopped at {p['lbfgs_evals']}): Re = {p['Re_est']:.2f} ({p['err_pct']:+.2f}%), {p['cpu_s']:.0f} CPU s, field error {p['l2_vs_foam128']:.2%}, u min {p['umin']:.4f}")
for k, v in R.get("inv_cav_checks", {}).items():
    if v: L.append(f"- OpenFOAM search check {k}: Re = {v['Re_est']:.2f} ({v['err_pct']:+.2f}%), {v['nsolves']} solves, {v['cpu_s']:.1f} CPU s")
L += ["", "## 6. Extra checks", ""]
fe = R.get("foam_err")
if fe: L.append(f"OpenFOAM 128² own error (Richardson, field norm): {fe['full']['err128']:.2%} (order {fe['full']['order']:.2f}); away from the top corners: {fe['no_corners']['err128']:.2%} (order {fe['no_corners']['order']:.2f}).")
for lab, s_ in R.get("remedies200", {}).items(): L.append(f"- Pe 200 remedy {lab}: max error " + ", ".join(f"{q['max_abs']:.3f}" for q in s_["runs"]) + "; final loss " + ", ".join(f"{q['final_loss']:.1e}" for q in s_["runs"]))
for q in R.get("pe200_line", []): L.append(f"- Pe 200 failed seed {q['seed']}: c = {q['a']:.3f} + {q['b']:.3f} x; residual loss {q['resid']:.3f}, boundary loss {q['bc']:.3f}")
open(os.path.join(HERE, "RESULTS.md"), "w").write("\n".join(L) + "\n")
print("RESULTS.md written")
