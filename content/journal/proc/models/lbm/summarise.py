"""Collect the Issue 27 runs (out/*.json, written by cases.js) into results.json, with every derived number the paper
quotes: orders of convergence, wall offsets, errors against the references, zero-blockage extrapolations, the Mach-number
fit, the stability map and the throughput.  Usage: python3 summarise.py"""
import glob, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
R = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(OUT, "*.json"))}
P3 = json.load(open(os.path.join(HERE, "..", "..", "..", "..", "cfd", "part3", "results.json"))) if os.path.exists(
    os.path.join(HERE, "..", "..", "..", "..", "cfd", "part3", "results.json")) else json.load(open(os.path.join(HERE, "part3_results.json")))

REF = {
    # Ghia, Ghia & Shin (1982), Table I, Re = 100: u on the vertical centreline (verified against a transcription)
    "ghia100_u": [[1.0, 1.0], [0.9766, 0.84123], [0.9688, 0.78871], [0.9609, 0.73722], [0.9531, 0.68717], [0.8516, 0.23151],
                  [0.7344, 0.00332], [0.6172, -0.13641], [0.5, -0.20581], [0.4531, -0.21090], [0.2813, -0.15662],
                  [0.1719, -0.10150], [0.1016, -0.06434], [0.0703, -0.04775], [0.0625, -0.04192], [0.0547, -0.03717], [0.0, 0.0]],
    "ghia100_umin": -0.21090,   # a tabulated grid-node value (y = 0.4531), not the extremum of the profile
    # Botella & Peyret (1998), Re = 1000 (as used in CFD series Part 3)
    "botella1000": P3["reference"],
    "ghia1000": P3["ghia"],   # Ghia et al. (1982) extrema at Re = 1000, as used in Part 3
    # Dennis & Chang (1970), Re = 40, unconfined: drag and recirculation length behind the cylinder (diameters)
    "dc40": {"Cd": 1.522, "Lw_D": 2.345},
    # Gautier, Biau & Lamballais (2013), Table 2, Re = 40, unconfined, fine grid: the modern reference steady solution
    # (Lw from the rear stagnation point, in diameters; Computers & Fluids, doi:10.1016/j.compfluid.2012.12.017, arXiv:1310.6641)
    "gbl40": {"Cd": 1.4931, "Lw_D": 2.2360},
    # Williamson (1988) fit at Re = 100; Posdziech & Grundmann (2007), unconfined Cd at Re = 100
    "w88_St100": -3.3265 / 100 + 0.1816 + 1.6e-4 * 100, "pg07_Cd100": 1.33,
}


def order(e1, e2, r=2.0):
    return math.log(abs(e1) / abs(e2)) / math.log(r) if e1 and e2 else None


res = {"reference": REF}

# ---- 1. Poiseuille ---------------------------------------------------------------------------------------------------
pois = {}
for tag, lam in (("m14", 0.25), ("m316", 3 / 16), ("bgk", 0.09)):
    rows = [R[f"pois_H{H}_{tag}"] for H in (8, 16, 32) if f"pois_H{H}_{tag}" in R]
    pois[tag] = {"magic": rows[0]["magic"] if rows else lam,
                 "runs": [{k: r[k] for k in ("H", "l2", "linf", "wallOffset", "width", "rho_dev_max", "steps", "cpu", "u_in", "Ma")} for r in rows],
                 "order_l2": [order(a["l2"], b["l2"]) for a, b in zip(rows, rows[1:])],
                 "offset_times_H": [r["wallOffset"] * r["H"] for r in rows]}
pois["tau_sweep"] = {tag: [{"tau": R[f"pois_tau{t:g}_{tag}"]["tau"], "magic": R[f"pois_tau{t:g}_{tag}"]["magic"],
                            "offset_times_H": R[f"pois_tau{t:g}_{tag}"]["wallOffset"] * 16, "l2": R[f"pois_tau{t:g}_{tag}"]["l2"]}
                           for t in (0.55, 0.6, 0.8, 1.0, 1.5) if f"pois_tau{t:g}_{tag}" in R] for tag in ("m14", "bgk")}
# offset x H against the magic parameter: least-squares line through all runs at H = 16 (both families) and H = 8..32 (Λ = 1/4, 3/16)
pts = [(r["magic"], r["offset_times_H"]) for tag in ("m14", "bgk") for r in pois["tau_sweep"][tag]]
pts += [(pois[t]["magic"], v) for t in ("m14", "m316") for v in pois[t]["offset_times_H"]]
n = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts); sxx = sum(p[0] ** 2 for p in pts); sxy = sum(p[0] * p[1] for p in pts)
slope = (n * sxy - sx * sy) / (n * sxx - sx * sx); icpt = (sy - slope * sx) / n
pois["offset_fit"] = {"slope": slope, "intercept": icpt, "zero_at_magic": -icpt / slope, "points": len(pts),
                      "theory_slope": 16 / 12, "theory_zero": 3 / 16}
pois["profile_H16_m14"] = {"profile": R["pois_H16_m14"]["profile"], "exact": R["pois_H16_m14"]["exact"]} if "pois_H16_m14" in R else None
# the appendix program (body-force-driven periodic channel, incompressible by construction): RMS error by H and Λ
import subprocess
app = []
for lam in (0.25, 3 / 16):
    for H in (8, 16, 32):
        o = subprocess.run(["node", "lbm_appendix.js", str(H), repr(lam)], cwd=HERE, capture_output=True, text=True, check=True).stdout
        app.append({"H": H, "magic": lam, "rel_rms": float(o.split("profile ")[1].split()[0])})
pois["appendix"] = app
# stopping: the largest relative change of the profile per quarter diffusion time when a run stopped (criterion 1e-9,
# or the cap of 40 diffusion times)
pois["change_at_stop_max"] = max(r["change"] for k, r in R.items() if k.startswith("pois_"))
res["poiseuille"] = pois

# ---- 2. Cavity ---------------------------------------------------------------------------------------------------------
cav = {}
for Re, Ns in ((100, (32, 64, 128)), (1000, (64, 96, 128))):
    rows = [R[f"cav_Re{Re}_N{N}"] for N in Ns if f"cav_Re{Re}_N{N}" in R]
    if not rows: continue
    if Re == 100:
        ref = {"umin": REF["ghia100_umin"]}
    else:
        b = REF["botella1000"]; ref = {"umin": b["umin"]["value"], "vmax": b["vmax"]["value"], "vmin": b["vmin"]["value"]}
    runs = []
    for r in rows:
        e = {q: (r[q]["value"] - ref[q]) / abs(ref[q]) for q in ref}
        runs.append({"N": r["N"], "umin": r["umin"], "vmax": r["vmax"], "vmin": r["vmin"], "err": e, "steps": r["steps"], "lidTimes": r["lidTimes"],
                     "cpu": r["cpu"], "tau": r["tau"], "rho_dev_max": r["rho_dev_max"], "change_last": r["change_last"]})
    ords = []
    for a, b in zip(runs, runs[1:]):
        rr = b["N"] / a["N"]; ords.append({q: order(a["err"][q], b["err"][q], rr) for q in ref})
    # Richardson extrapolation of u_min from the last three meshes (Celik et al. 2008, fixed-point for unequal ratios)
    rich = None
    if len(runs) >= 3:
        f1, f2, f3 = (runs[-1]["umin"]["value"], runs[-2]["umin"]["value"], runs[-3]["umin"]["value"])
        h1, h2, h3 = (1 / runs[-1]["N"], 1 / runs[-2]["N"], 1 / runs[-3]["N"]); r21, r32 = h2 / h1, h3 / h2
        e21, e32 = f2 - f1, f3 - f2
        if e21 * e32 > 0:
            p = 2.0
            for _ in range(60):
                s = 1 if e32 / e21 > 0 else -1; q = math.log((r21 ** p - s) / (r32 ** p - s))
                p = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
            ext = (r21 ** p * f1 - f2) / (r21 ** p - 1); gci = 1.25 * abs((f1 - f2) / f1) / (r21 ** p - 1)
            rich = {"p": p, "extrapolated": ext, "gci_fine": gci, "err_ext": (ext - ref["umin"]) / abs(ref["umin"])}
        else:
            rich = {"p": None, "note": "not monotone"}
    cav[str(Re)] = {"reference": ref, "runs": runs, "orders": ords, "richardson_umin": rich,
                    "profile_fine": {"u": rows[-1]["u_centreline"], "v": rows[-1]["v_centreline"], "N": rows[-1]["N"]},
                    "field_fine": {"N": rows[-1]["N"], "stride": rows[-1]["field_stride"], "uv": rows[-1]["field"]}}
# Ghia's Re 100 minimum is a node value: the minimum of a cubic through the four tabulated points around it
_g = sorted(REF["ghia100_u"])[7:11]   # y = 0.2813, 0.4531, 0.5, 0.6172
def _lag(y): return sum(u * math.prod((y - yj) / (yi - yj) for yj, _ in _g if yj != yi) for yi, u in _g)
_ys = [0.38 + i * 1e-4 for i in range(1300)]; _ymin = min(_ys, key=_lag)
cav["ghia100_cubic_min"] = {"y": _ymin, "umin": _lag(_ymin), "points": _g}
# stopping of the cavity runs: largest change of the three extremes per 1,000 steps when a run stopped
cav["change_per_1000_at_stop_max"] = max(r["change_last"] * 1000 / max(500, round(r["N"] / r["U"] / 2))
                                         for k, r in R.items() if k.startswith(("cav_Re", "mach_")))
cav["capped_runs"] = sorted(k for k, r in R.items() if k.startswith("cav_Re1000") and r["lidTimes"] >= 150)
# compressibility at Re 1000: the same 64 x 64 run with the lid speed halved
if "cav_Re1000_N64_U0.05" in R and "cav_Re1000_N64" in R:
    a, b = R["cav_Re1000_N64"]["umin"]["value"], R["cav_Re1000_N64_U0.05"]["umin"]["value"]
    cav["halfU_N64"] = {"umin_U01": a, "umin_U005": b, "rel_change": (b - a) / abs(a)}
# the first version of the lid (lid momentum also on the two links pointing into the top corners), for comparison
_ref = REF["botella1000"]["umin"]["value"]
cr = [{"N": R[k]["N"], "umin": R[k]["umin"]["value"], "err": (R[k]["umin"]["value"] - _ref) / abs(_ref), "lidTimes": R[k]["lidTimes"]}
      for k in (f"cavold_Re1000_N{N}" for N in (64, 96, 128)) if k in R]
if cr:
    cav["old_lid"] = {"runs": cr, "orders": [order(a["err"], b["err"], b["N"] / a["N"]) for a, b in zip(cr, cr[1:])]}
# OpenFOAM, CFD series Part 3 (Re = 1000): u_min error by mesh, for the same comparison
cav["openfoam_part3"] = [{"name": k, "label": m["label"], "n": m["n"], "cells": m["cells"], "umin": m["umin"], "umin_err": m["err_umin_pct"] / 100,
                          "cpu_s": m["cpu_s"]} for k, m in P3["meshes"].items() if k.startswith("u")]
_ofs = sorted(cav["openfoam_part3"], key=lambda o: o["n"])
cav["openfoam_orders"] = [order(a["umin_err"], b["umin_err"], b["n"] / a["n"]) for a, b in zip(_ofs, _ofs[1:])]
# engine error over OpenFOAM's on the nearest finer OpenFOAM mesh (64 against 80, 128 against 160)
if "1000" in cav:
    cav["engine_over_openfoam"] = [{"N": r["N"], "of_n": min((o for o in _ofs if o["n"] >= r["N"]), key=lambda o: o["n"])["n"],
                                    "ratio": abs(r["err"]["umin"]) / abs(min((o for o in _ofs if o["n"] >= r["N"]), key=lambda o: o["n"])["umin_err"])}
                                   for r in cav["1000"]["runs"] if r["N"] in (64, 128)]
# OpenFOAM's error interpolated to the engine's grids along its own convergence line (log-log between bracketing meshes)
def _of_at(N):
    lo = max((o for o in _ofs if o["n"] <= N), key=lambda o: o["n"]); hi = min((o for o in _ofs if o["n"] >= N), key=lambda o: o["n"])
    if lo["n"] == hi["n"]: return abs(lo["umin_err"])
    t = math.log(N / lo["n"]) / math.log(hi["n"] / lo["n"])
    return math.exp((1 - t) * math.log(abs(lo["umin_err"])) + t * math.log(abs(hi["umin_err"])))
if "1000" in cav:
    cav["openfoam_interp"] = [{"N": r["N"], "of_err": _of_at(r["N"]), "engine_err": abs(r["err"]["umin"]), "ratio": abs(r["err"]["umin"]) / _of_at(r["N"])}
                              for r in cav["1000"]["runs"]]
res["cavity"] = cav

# ---- 3. Mach number ------------------------------------------------------------------------------------------------------
mach = [R[f"mach_U{U}"] for U in (0.025, 0.05, 0.1, 0.2) if f"mach_U{U}" in R]
if mach:
    xs = [r["U"] ** 2 for r in mach]; ys = [r["umin"]["value"] for r in mach]
    n = len(xs); sx, sy = sum(xs), sum(ys); sxx = sum(x * x for x in xs); sxy = sum(x * y for x, y in zip(xs, ys))
    b = (n * sxy - sx * sy) / (n * sxx - sx * sx); a = (sy - b * sx) / n
    res["mach"] = {"N": 64, "Re": 100, "runs": [{"U": r["U"], "Ma": r["Ma"], "umin": r["umin"]["value"], "rho_dev_max": r["rho_dev_max"],
                                                 "dev_from_limit": (r["umin"]["value"] - a) / abs(a), "steps": r["steps"]} for r in mach],
                   "fit": {"umin_incompressible": a, "slope_per_U2": b, "rel_per_Ma2": b / 3 / abs(a)},
                   "max_rel_diff_vs_smallest_U": max(abs(r["umin"]["value"] / mach[0]["umin"]["value"] - 1) for r in mach),
                   "rel_diff_vs_smallest_U": [{"U": r["U"], "Ma": r["Ma"], "rel": r["umin"]["value"] / mach[0]["umin"]["value"] - 1} for r in mach]}

# ---- 4. Cylinder -------------------------------------------------------------------------------------------------------
cyl = {}
for Re in (40, 100):
    k = lambda D, H: f"cyl_Re{Re}_D{D}_H{H}"
    runs = {key: R[key] for key in (k(12, 8), k(16, 8), k(12, 16)) if key in R}
    if not runs: continue
    keep = ("D", "HD", "blockage", "Cd", "Cd_sd", "ClAmp", "St", "StSineFit", "Lw_D", "tau", "nx", "ny", "steps", "cpu")
    out = {key: {q: v.get(q) for q in keep} for key, v in runs.items()}
    a, b = runs.get(k(12, 8)), runs.get(k(12, 16))
    ext = {}
    if a and b:   # zero blockage, linear in the blockage ratio (B = 1/8 and 1/16): v0 = 2 v(1/16) - v(1/8)
        for q in ("Cd", "St", "Lw_D"):
            if a.get(q) is not None and b.get(q) is not None: ext[q] = 2 * b[q] - a[q]
    grid = {}
    c = runs.get(k(16, 8))
    if a and c:
        for q in ("Cd", "St", "Lw_D"):
            if a.get(q) is not None and c.get(q) is not None: grid[q] = c[q] / a[q] - 1
    # zero-blockage values with the D12 -> D16 grid change applied: where refinement moves them
    ext_ref = {q: ext[q] * (1 + grid[q]) for q in ext if q in grid}
    cyl[str(Re)] = {"runs": out, "zero_blockage": ext, "grid_change_D12_to_D16": grid, "zero_blockage_refined": ext_ref,
                    "field": runs[k(12, 8)]["field"] if k(12, 8) in runs else None}
    if Re == 100 and k(12, 8) in runs: cyl["100"]["lift_D12_H8"] = runs[k(12, 8)]["lift"][-1200:]
# the 16D-wide Re 100 run: lift amplitude and dominant frequency in windows of 20 passes (lift sampled every 10 steps)
def _windows(lift, t0_pass, D=12, u=0.06, every=10, width=20):
    per = round(D / u / every); out = []
    mean_all = sum(lift) / len(lift)
    for i in range(0, len(lift) - width * per + 1, width * per):
        w = lift[i:i + width * per]; m = sum(w) / len(w); amp = max(abs(v - m) for v in w)
        best = max(((sum((v - m) * math.cos(2 * math.pi * fr * j / per) for j, v in enumerate(w)) ** 2 +
                     sum((v - m) * math.sin(2 * math.pi * fr * j / per) for j, v in enumerate(w)) ** 2, fr)
                    for fr in [0.10 + 0.001 * k for k in range(300)]))
        ups = [j for j in range(1, len(w)) if w[j - 1] < m <= w[j]]
        stz = (len(ups) - 1) / ((ups[-1] - ups[0]) / per) if len(ups) > 2 else None
        out.append({"from_pass": t0_pass + i / per, "to_pass": t0_pass + (i + len(w)) / per, "ClAmp": amp, "St_peak": best[1], "St_zero": stz})
    return out
if "cyl_Re100_D12_H16" in R:
    r = R["cyl_Re100_D12_H16"]; cyl["100"]["h16_windows"] = _windows(r["lift"], r["avgFrom"] / (12 / 0.06))
if "cyl_Re100_D12_H16_long" in R:
    r = R["cyl_Re100_D12_H16_long"]; w = _windows(r["lift"], 0)
    cyl["100"]["h16_long_windows"] = w
res["cylinder"] = cyl

# ---- 5. Stability map --------------------------------------------------------------------------------------------------
stab = [R[k] for k in sorted(R) if k.startswith("stab_")]
res["stability"] = [{q: r[q] for q in ("D", "Re", "tau", "stable", "steps")} for r in sorted(stab, key=lambda r: (r["D"], r["Re"]))]
# the live figure's own set-ups (400 flow passes each) and CFD series Part 1's live figure at Re 160
res["live"] = [{q: R[k][q] for q in ("kind", "size", "Re", "passes", "passesRun", "steps", "stable", "peak", "tau")} | {"case": k}
               for k in sorted(R) if k.startswith("live_")]
res["live_long"] = [{q: R[k][q] for q in ("kind", "size", "Re", "passes", "passesRun", "steps", "stable", "tau")} | {"case": k}
                    for k in sorted(R) if k.startswith("long_")]
res["part1_live"] = [{q: R[k][q] for q in ("kind", "nx", "ny", "d", "Re", "passesRun", "steps", "stable", "peak", "tau")} | {"case": k}
                     for k in sorted(R) if k.startswith("p1live_")]
res["throughput_node"] = R.get("throughput")
bp = os.path.join(OUT, "browser_perf.json")
res["throughput_browser"] = json.load(open(bp)) if os.path.exists(bp) else None
res["cpu_total_s"] = sum(r.get("cpu", 0) for k, r in R.items() if isinstance(r, dict))
res["runs_total"] = len([k for k in R if k not in ("throughput", "browser_perf")])

json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print("results.json written:", res["runs_total"], "runs,", round(res["cpu_total_s"] / 60, 1), "CPU-min")
