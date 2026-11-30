"""Collect the step results: reattachment per model and per mesh, convergence, and the fields for the browser figure.
Writes assets/data/cfd/part4/summary.json, <model>.json, and content/cfd/part4/results.json (all numbers the article quotes).
Usage: python3 export.py"""
import gzip, glob, json, os, re, numpy as np
from scipy.interpolate import griddata
from foamread import mesh, field, latest, H
from post import analyse, NU

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "..", "assets", "data", "cfd", "part4")
os.makedirs(OUT, exist_ok=True)
MEAS = dict(xr=6.26, unc=0.10, source="Driver and Seegmiller (1985), AIAA Journal 23(2), 163-171")
MODELS = [  # id, OpenFOAM name, name in the figure, short label
    ("ke", "kEpsilon", "Standard k–ε", "k–ε"),
    ("rng", "RNGkEpsilon", "RNG k–ε", "RNG k–ε"),
    ("rke", "realizableKE", "Realizable k–ε", "Realizable"),
    ("kw", "kOmega", "Wilcox k–ω", "k–ω"),
    ("sst", "kOmegaSST", "k–ω SST", "SST"),
    ("sa", "SpalartAllmaras", "Spalart–Allmaras", "S–A"),
]
GRID = dict(x0=-2.0, x1=14.0, y0=0.0, y1=3.0, nx=193, ny=46)


TURB = ("k", "epsilon", "omega", "nuTilda")


def logs(case):
    """All simpleFoam log parts of a case, in run order (plain or gzipped)."""
    fs = sorted(glob.glob(os.path.join(case, "log.simpleFoam.part*"))) + glob.glob(os.path.join(case, "log.simpleFoam")) + glob.glob(os.path.join(case, "log.simpleFoam.gz"))
    out = []
    for f in fs:
        out.append(gzip.open(f, "rt").read() if f.endswith(".gz") else open(f).read())
    return out


def logcheck(case):
    """CPU time (sum of the last ExecutionTime of each log part), zero-iteration solves of turbulence fields in the last 100
    iterations (the frozen-equation check that caught finding B1), and the number of iterations with bounding."""
    cpu = 0.0; zero_last = 0; zero_all = 0; bound = 0
    for txt in logs(case):
        ex = re.findall(r"ExecutionTime = ([0-9.]+) s", txt)
        if ex: cpu += float(ex[-1])
        its = txt.split("\nTime = ")
        for i, it in enumerate(its[1:]):
            z = len(re.findall(r"Solving for (?:%s), Initial residual = [^,]+, Final residual = [^,]+, No Iterations 0\b" % "|".join(TURB), it))
            zero_all += z
            if i >= len(its) - 101: zero_last += z
            if "bounding" in it: bound += 1
    return dict(cpu_s=round(cpu), zero_iter_last100=zero_last, zero_iter_all=zero_all, bounded_iters=bound)


def residuals(case):
    """Initial residuals of the last iteration, and the iteration count."""
    txt = logs(case)[-1]
    last = txt[txt.rfind("\nTime = "):]
    it = int(re.search(r"Time = (\d+)", last).group(1))
    r = {m.group(1): float(m.group(2)) for m in re.finditer(r"Solving for (\w+), Initial residual = ([0-9.eE+-]+)", last)}
    conv = "SIMPLE solution converged" in txt
    return it, r, conv


def xr_history(case):
    ts = sorted([d for d in os.listdir(case) if re.fullmatch(r"\d+", d) and d != "0"], key=int)
    return [(int(t), analyse(case, t)["xr_H"]) for t in ts]


def nut_peak(case):
    """Eddy viscosity ratio nut/nu in the early separated shear layer: mean over 0 < x < 3 H, 0.5 H < y < 1.5 H, and the peak over 0 < x < 6 H, y < 1.5 H."""
    M = mesh(case); nut, _ = field(case, "nut"); cc = M["cc"][:, :2] / H
    sl = (cc[:, 0] > 0) & (cc[:, 0] < 3) & (cc[:, 1] > 0.5) & (cc[:, 1] < 1.5)
    pk = (cc[:, 0] > 0) & (cc[:, 0] < 6) & (cc[:, 1] < 1.5)
    return round(float(nut[sl].mean() / NU), 0), round(float(nut[pk].max() / NU), 0)


def fields(case, Uref):
    M = mesh(case); U, _ = field(case, "U"); nut, _ = field(case, "nut")
    cc = M["cc"][:, :2] / H
    sel = (cc[:, 0] > GRID["x0"] - 1) & (cc[:, 0] < GRID["x1"] + 1) & (cc[:, 1] < GRID["y1"] + 0.6)
    xs = np.linspace(GRID["x0"], GRID["x1"], GRID["nx"]); ys = np.linspace(GRID["y0"], GRID["y1"], GRID["ny"])
    X, Y = np.meshgrid(xs, ys)
    pts = cc[sel]
    out = {}
    for key, val in (("u", U[sel, 0] / Uref), ("v", U[sel, 1] / Uref), ("n", np.log10(np.maximum(nut[sel] / NU, 1.0)))):
        g = griddata(pts, val, (X, Y), method="linear")
        gn = griddata(pts, val, (X, Y), method="nearest")
        g = np.where(np.isnan(g), gn, g)
        g[(X < 0) & (Y < 1)] = 0.0
        if key in ("u", "v"):   # no-slip walls: zero at the bottom wall, the step top and face
            g[Y <= 1e-9] = 0.0; g[(X <= 0) & (np.abs(Y - 1) < 1e-9)] = 0.0
            g[(np.abs(X) < 1e-9) & (Y <= 1)] = 0.0
        out[key] = np.round(g.ravel() * (1000 if key != "n" else 100)).astype(int).tolist()
    return out


def main():
    res = dict(measured=MEAS, models=[], mesh=[], grid=GRID)
    base = analyse(os.path.join(HERE, "runs", "kOmegaSST_medium"))
    for mid, of, name, short in MODELS:
        case = os.path.join(HERE, "runs", f"{of}_medium")
        a = analyse(case); it, r, conv = residuals(case)
        rc, secs = open(os.path.join(case, "done")).read().split()
        hist = xr_history(case)
        lc = logcheck(case)
        if lc["zero_iter_last100"]: raise SystemExit(f"{case}: a turbulence equation was not solved (0 iterations) in the last 100 iterations")
        a.update(lc)
        a["nut_sl"], a["nut_peak"] = nut_peak(case)
        a.update(id=mid, of=of, name=name, short=short, iters=it, residuals=r, converged=conv, runtime_s=lc["cpu_s"], clock_s=int(secs), rc=int(rc),
                 xr_history=hist, err_pct=round((a["xr_H"] / MEAS["xr"] - 1) * 100, 2))
        res["models"].append(a)
        f = fields(case, a["Uref"])
        json.dump(f, open(os.path.join(OUT, mid + ".json"), "w"), separators=(",", ":"))
    prev = {(m["model"], m["level"]): m for m in json.load(open(os.path.join(HERE, "results_before_redteam.json")))["mesh"]}
    for of in ("kOmegaSST", "kEpsilon", "SpalartAllmaras"):
        for lev in ("coarse", "medium", "fine", "resolved"):
            case = os.path.join(HERE, "runs", f"{of}_{lev}")
            if not os.path.exists(os.path.join(case, "done")) or open(os.path.join(case, "done")).read().split()[0] != "0": continue
            it, r, conv = residuals(case); lc = logcheck(case)
            if lc["zero_iter_last100"]: raise SystemExit(f"{case}: a turbulence equation was not solved (0 iterations) in the last 100 iterations")
            if any(re.fullmatch(r"\d+", d) and d != "0" for d in os.listdir(case)):
                a = analyse(case); hist = xr_history(case)
                e = dict(model=of, level=lev, cells=a["ncells"], xr_H=a["xr_H"], xr_history=hist,
                         xr_drift=round(max(h[1] for h in hist[1:]) - min(h[1] for h in hist[1:]), 4),
                         yplus_up_max=a["yplus_up_max"], yplus_dn_mean=a["yplus_dn_mean"], delta99_H_at_m4=a["delta99_H_at_m4"],
                         yplus_up_mean=a["yplus_up_mean"], yplus_dn_max=a["yplus_dn_max"], fields="solved now")
            else:   # fields deleted after the first export: field results kept from that export, log results recomputed
                e = {k: prev[(of, lev)][k] for k in ("cells", "xr_H", "xr_history", "xr_drift", "yplus_up_max", "yplus_dn_mean", "delta99_H_at_m4", "yplus_up_mean", "yplus_dn_max")}
                e.update(model=of, level=lev, fields="from results_before_redteam.json (time folders deleted)")
            e.update(iters=it, residuals=r, converged=conv, runtime_s=lc["cpu_s"], clock_s=int(open(os.path.join(case, "done")).read().split()[1]),
                     relax=re.search(r"U ([0-9.]+); \"\.\*\" ([0-9.]+)", open(os.path.join(case, "system", "fvSolution")).read()).groups(), **{k: v for k, v in lc.items() if k != "cpu_s"})
            res["mesh"].append(e)
    res["frozen_k"] = {n: logcheck(os.path.join(HERE, "runs", n)) for n in ("realizableKE_medium_frozenk_uniformstart", "realizableKE_medium_frozenk_restart")}
    res["prev_rke"] = json.load(open(os.path.join(HERE, "results_before_redteam.json")))["models"][2]["xr_H"]
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    r = main()
    for m in r["models"]: print(m["short"], m["xr_H"], m["err_pct"], m["iters"], m["runtime_s"], m["converged"], m["Uref"], m["delta99_H_at_m4"], m["yplus_up_mean"], m["xr_history"])
    for m in r["mesh"]: print(m)
