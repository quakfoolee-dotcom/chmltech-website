"""Check the numbers of the PINN paper against the run files, independently of summarise.py where possible.

1. Every <<placeholder>> of the paper resolves (the paper module raises otherwise).
2. Derived statements in the text are recomputed from runs/*.json and cases/*/post.json and checked.
3. Numbers typed by hand in the template are listed with their source.
Usage: python3 verify_numbers.py   (exit status 1 on any failure)"""
import glob, importlib.util, json, math, os, re, statistics as st, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROC = os.path.normpath(os.path.join(HERE, "..", ".."))
J = lambda p: json.load(open(os.path.join(HERE, p)))
runs = lambda pat: [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "runs", pat)))]
fails = []
def check(name, ok, detail="", needs_text=False):
    if needs_text and not TEXT:
        print("SKIP " + name + "  [paper text not present: skipped]"); return
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    if not ok: fails.append(name)


# 1. the paper builds its text (all placeholders resolve)
TEXT = ""
paper = os.path.join(PROC, "paper_v106_i35.py")
if os.path.exists(paper):
    sp = importlib.util.spec_from_file_location("p", paper); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
    TEXT = P.BODY + " " + P.ABSTRACT
    check("all placeholders resolve", "<<" not in P.BODY and "<<" not in P.ABSTRACT)
else:
    P = None; TEXT = ""

# 2. derived statements
f50 = runs("f_pe50_s*.json"); f200 = runs("f_pe200_s*.json"); x2 = runs("x_pe200n2001_s*.json")
fd = J("runs/fd1d.json")
check("three seeds per forward configuration", all(len(runs(f"f_pe{p}_s*.json")) == 3 for p in (1, 10, 50, 200)))
check("Pe 200, 201 points: all three seeds fail (max error > 0.5)", all(r["max_abs"] > 0.5 for r in f200), str([round(r["max_abs"], 3) for r in f200]))
check("Pe 200 failure shows in the loss (final loss > 0.1, Pe 50 < 1e-5)", all(r["final_loss"] > 0.1 for r in f200) and all(r["final_loss"] < 1e-5 for r in f50))
ok2 = sorted(r["max_abs"] for r in x2)
check("Pe 200, 2,001 points: one seed finds the layer, one close, one fails", ok2[0] < 1e-4 and 1e-3 < ok2[1] < 0.1 and ok2[2] > 0.5, str([f"{v:.2e}" for v in ok2]))
check("Pe <= 50: PINN accurate in every seed (max error < 1e-4)", all(r["max_abs"] < 1e-4 for p in (1, 10, 50) for r in runs(f"f_pe{p}_s*.json")))
check("PINN about 20 s per run (Pe 1-200, 15-30 s)", all(15 <= r["cpu_s"] <= 30 for p in (1, 10, 50, 200) for r in runs(f"f_pe{p}_s*.json")))
check("every FD solve under 10 ms", max(r["cpu_s"] for r in fd) < 0.01, f"{max(r['cpu_s'] for r in fd):.2e}")
ratio_node = [r["max_abs"] / r["node_max_abs"] for r in fd if r["scheme"] == "central" and r["n"] >= 161 and r["Pe"] <= 50]
check("node errors smaller than interpolated by the stated factor range (central, 161+ nodes, Pe <= 50; text gives min to max)", min(ratio_node) > 1 and f"{min(ratio_node):.0f}" in TEXT and f"{max(ratio_node):.0f}" in TEXT, f"{min(ratio_node):.1f} to {max(ratio_node):.1f}", needs_text=True)
R = J("results.json")
for pe in ("1", "10"):
    check(f"Pe {pe}: FD faster by tens of thousands (1e4-1e5)", 1e4 <= R["match1d"][pe]["ratio"] < 1e5, f"{R['match1d'][pe]['ratio']:.0f}")
check("Pe 50 FD match ratio is 'about' the stated value (1e3-1e5)", 1e3 <= R["match1d"]["50"]["ratio"] < 1e5, f"{R['match1d']['50']['ratio']:.0f}")
h = R["hyper1d"]
ad = st.median(r["max_abs"] for r in h["adamonly"]["runs"]); bs = st.median(r["max_abs"] for r in h["baseline"]["runs"])
check("Adam only 'about a hundred times worse' than baseline (30-300x, medians)", 30 <= ad / bs <= 300, f"{ad / bs:.0f}")
n51 = sorted(r["max_abs"] for r in h["n51"]["runs"])
check("51 points: two seeds good, one bad", n51[1] < 1e-4 and n51[2] > 1e-3)
check("801 points no better on average than baseline", st.median(r["max_abs"] for r in h["n801"]["runs"]) >= bs)
w = [st.median(r["max_abs"] for r in h[k]["runs"]) / bs for k in ("w16", "w64", "lr1e-2", "lr1e-4")]
check("width and learning rate move the error by 'factors of a few' (medians within 0.3x-5x of baseline)", all(0.3 <= x <= 5 for x in w), str([round(x, 2) for x in w]))
iv = runs("i_s*_d*.json"); fit = J("runs/inv1d_fit.json")
check("1D inverse: 9 PINN runs, 3 draws", len(iv) == 9 and len(fit) == 3)
for d in range(3):
    ps = [r["Pe_est"] for r in iv if r["draw"] == d]
    check(f"1D inverse draw {d}: seeds agree to < 0.1% of Pe", (max(ps) - min(ps)) / 8 < 1e-3)
check("1D inverse: all estimates within 3% of truth", all(abs(r["err_pct"]) < 3 for r in iv) and all(abs(r["err_pct"]) < 3 for r in fit))
check("finite-difference model fit within 0.01% of exact-model fit", all(abs(f_["Pe_est_fd"] / f_["Pe_est"] - 1) < 1e-4 for f_ in fit))
of = {n: J(f"cases/re100_n{n}/post.json") for n in (32, 64, 128)}
check("OpenFOAM: no skipped solves", all(of[n]["zero_iteration_solves"] == 0 for n in of))
cb = runs("cav_base_s*.json"); c10 = runs("cav_bc10_s*.json"); ci = runs("cav_inv_s*.json")
if cb:
    check("cavity: three seeds each weight", len(cb) == 3 and len(c10) == 3)
    RG = {(c, r["seed"]): r for c in ("base", "bc10", "long") for r in R["cav_pinn"].get(c, {}).get("runs", [])}
    check("cavity: mean absolute error larger in the interior than within 0.1 of a wall (weight 1, every seed)", all(RG[("base", r["seed"])]["abs_interior"] > RG[("base", r["seed"])]["abs_wall"] for r in cb))
    check("cavity: largest local error next to a top corner (weight 1, every seed)", all(RG[("base", r["seed"])]["max_y"] >= 0.96 and min(RG[("base", r["seed"])]["max_x"], 1 - RG[("base", r["seed"])]["max_x"]) <= 0.04 for r in cb))
    check("cavity: vortex too weak (|u min| below OpenFOAM's) in every seed", all(abs(r["umin"]) < abs(of[128]["umin"]) for r in cb))
    check("cavity: loss still falling at the end of training (last L-BFGS chunk lowers it)", all(r["history"][-1][1] < r["history"][-2][1] for r in cb))
    check("wall loss stalls above PDE residual (weight 1, every seed)", all(r["final_bc"] > r["final_pde"] for r in cb))
    if c10:
        check("weight 10: lower wall error, higher PDE residual (medians)", st.median(r["final_bc"] for r in c10) < st.median(r["final_bc"] for r in cb)
              and st.median(r["final_pde"] for r in c10) > st.median(r["final_pde"] for r in cb))
    m = st.median(r["l2_vs_foam128"] for r in cb); e32, e64 = R["foam_vs128"]["32"], R["foam_vs128"]["64"]
    print(f"INFO cavity PINN median error {m:.3%}; OpenFOAM 32: {e32:.3%}, 64: {e64:.3%}")
    check("cavity: PINN slower than OpenFOAM 128 by > 10x", st.median(r["cpu_s"] for r in cb) / of[128]["cpu_s"] > 10)
if ci:
    fo = J("runs/inv_cav_foam.json")
    check("cavity inverse: PINN slower than OpenFOAM search", st.median(r["cpu_s"] for r in ci) > fo["cpu_s"])
# figure 4's statement that most configurations sit between 1e-5 and 1e-4
allh = [r["max_abs"] for k in h for r in h[k]["runs"] if k not in ("adamonly",)]
check("most non-Adam-only configurations within 1e-5 to 2e-4 (> 80%)", sum(1e-5 <= v <= 2e-4 for v in allh) / len(allh) > 0.8)


# red-team round checks
chk = R.get("inv_cav_checks", {})
if chk.get("nf64"): check("noise-free 64 x 64 search within 0.5% of the true Re (the mesh costs little)", abs(chk["nf64"]["err_pct"]) < 0.5, f"{chk['nf64']['Re_est']:.2f}")
if chk.get("n128"):
    fo = J("runs/inv_cav_foam.json")
    check("noisy 128 x 128 search within 0.2% of the noisy 64 x 64 search (the noise sets the error)", abs(chk["n128"]["Re_est"] / fo["Re_est"] - 1) < 0.002, f"{chk['n128']['Re_est']:.2f} vs {fo['Re_est']:.2f}")
if ci:
    check("cavity inverse (cap 2,000): Re still falling at the cap (last L-BFGS chunk lowers Re by > 1)", all(1 / r["nu_hist"][-2][1] - 1 / r["nu_hist"][-1][1] > 1 for r in ci))
il = runs("cav_invlong_s*.json")
if il:
    W3 = {0: "no", 1: "one", 2: "two", 3: "three"}
    def _stalled(r):   # L-BFGS gave up inside its last chunk (fewer than 250 evaluations) with the loss unchanged to 0.1%
        h = r["history"]; return (h[-1][0] - h[-2][0]) < 250 and abs(h[-1][1] / h[-2][1] - 1) < 1e-3
    def _capped(r): return r["lbfgs_iter"] >= 10000
    ncap = sum(_capped(r) for r in il); nst = sum(_stalled(r) for r in il)
    check("cavity inverse (cap 10,000): each seed either hit the cap or stalled (from the training history), not both", all(_capped(r) != _stalled(r) for r in il),
          str([(r["lbfgs_iter"], r["history"][-1][0] - r["history"][-2][0]) for r in il]))
    phrase = ", ".join(x for x in [(f"{W3[ncap]} at the cap" if ncap else ""), (f"{W3[nst]} when L-BFGS's line search stalled in single precision" if nst else "")] if x)
    check("cavity inverse (cap 10,000): text states the stop reasons as counted from the history", f"evaluations ({phrase})" in TEXT, phrase, needs_text=True)
    dr = [abs(1 / r["nu_hist"][-1][1] - 1 / r["nu_hist"][max(0, len(r["nu_hist"]) - 5)][1]) for r in il]
    check("cavity inverse (cap 10,000): Re still drifting at the stop (not fully converged), as the text says", all(d > 0.05 for d in dr) and "not fully converged" in TEXT, str([round(d, 2) for d in dr]), needs_text=True)
    check("cavity inverse (cap 10,000): every seed within 15% of the true Re", all(abs(r["Re_est"] - 100) < 15 for r in il), str([round(r["Re_est"], 1) for r in il]))
    check("cavity inverse (cap 10,000): closer to 100 than at the 2,000 cap, every seed", all(abs(r["Re_est"] - 100) < abs(next(q for q in ci if q["seed"] == r["seed"])["Re_est"] - 100) for r in il))
rm = R.get("remedies200", {})
if rm:
    check("Pe 200 hard boundary conditions: errors 0.05-0.2", all(0.05 < q["max_abs"] < 0.2 for q in rm["hard"]["runs"]))
    check("Pe 200 clustered points: error ~1 with loss < 1e-4 (soft and hard)", all(q["max_abs"] > 0.9 and q["final_loss"] < 1e-4 for k in ("clustered", "hard_clustered") for q in rm[k]["runs"]))
pl = R["pe200_line"]
check("Pe 200 failure is the straight line c ~ 0.4 + 0.2 x in every seed", all(abs(q["a"] - 0.4) < 0.01 and abs(q["b"] - 0.2) < 0.01 for q in pl))
fe = R["foam_err"]
check("OpenFOAM 128 own error: about 3.6% full field, about 0.2% away from the corners", 0.03 < fe["full"]["err128"] < 0.04 and 0.001 < fe["no_corners"]["err128"] < 0.003)
check("Ghia RMS grows with refinement while u min converges", of[32]["ghia_rms"] < of[64]["ghia_rms"] < of[128]["ghia_rms"] and abs(of[128]["umin"] - of[64]["umin"]) < abs(of[64]["umin"] - of[32]["umin"]))
check("FD at the Pe 50 match takes more than a millisecond (text says 'a millisecond or two')", 1e-3 < R["match1d"]["50"]["fd_cpu"] < 2e-3)

# 3. numbers typed by hand in the template, with their source
HAND = {"2,001": "test points and the dense-point PINN (pinn1d.py XT, queue1d_b.txt)", "201": "baseline collocation points (pinn1d.py)",
        "5,000": "Adam steps, 1D (pinn1d.py)", "2,000": "L-BFGS iteration cap (pinn1d.py, pinn_cav.py)", "20,000": "Adam-only steps (queue1d.txt)",
        "51": "points (queue1d.txt) and the live-figure grid", "801": "points (queue1d.txt)", "32": "width (pinn1d.py); OpenFOAM mesh",
        "50": "cavity width; Pe; Re start (pinn_cav.py)", "101": "points per wall (pinn_cav.py)", "1,000": "resample interval (pinn_cav.py)",
        "129 × 129": "Ghia grid", "100 × 100": "comparison points (pinn_cav.py)", "0.05": "data window (pinn1d.py, cav_foam.py)",
        "0.95": "data window", "0.01": "noise (pinn1d.py NOISE, cav_foam.invdata)", "0.1": "wall band width (pinn_cav.py)",
        "−0.2140": "Issue 27 extrapolated u min (models/lbm)", "11": "smallest FD grid", "5,121": "largest FD grid", "641": "FD grid",
        "2,561": "FD grid", "161": "FD grid", "10^−3": "learning rate", "three": "seeds per configuration", "60 of 76": "McGreivy & Hakim (2024), via the OSTI record of the paper"}
for k_, v in HAND.items(): print(f"HAND {k_!r}: {v}")
print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILED: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
