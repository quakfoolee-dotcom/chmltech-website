"""Check numbers of the CFD digital twin paper independently of summarise.py and studies.py.

Recomputes from the compact truth files (truth_compact/*.npz: the virtual plant's 1-s signals and 24-zone means) with
separate code, and compares with the values the paper prints (its placeholders V, rounded as printed):
  1. peak temperatures and event times of every batch, straight from the plant signals;
  2. the thermocouple's RMS error (the sensor model re-implemented here: lag, noise with the same seeds);
  3. the twin's RMS error in two batches, by running the appendix script (a separate implementation of the filter) on
     the same signals;
  4. the pass-rule counts from the printed table values.
Usage: python3 verify_numbers.py   (exit status 1 on any failure)"""
import importlib.util, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i67.py"))
fails = []


def check(name, printed, value, d, tol=0):
    want = f"{value:,.{d}f}".replace("-", "−")
    pv = float(printed.replace("−", "-").replace(",", "")) if printed not in ("–", "never") else None
    ok = printed == want or (tol and pv is not None and abs(pv - value) <= tol)
    print(f"{'ok  ' if ok else 'FAIL'} {name}: paper {printed}, recomputed {want}")
    if not ok: fails.append(name)


if os.path.exists(PAPER):
    sp = importlib.util.spec_from_file_location("paper", PAPER); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P); V = P.V
else:
    src = open(os.path.join(HERE, "paper_v106_i67.py"), encoding="utf-8").read().replace('MOD = os.path.join(HERE, "models", "gocfdtwin")', "MOD = HERE")
    ns = {"__file__": os.path.join(HERE, "paper_v106_i67.py"), "__name__": "paper"}; exec(compile(src, "paper_v106_i67.py", "exec"), ns); V = ns["V"]
MAIN = ["N0", "H1", "H2", "H3", "F1", "F2", "HS", "C1", "M1", "S1"]


def load(n):
    d = np.load(os.path.join(HERE, "truth_compact", n + ".npz"))
    return dict(ts=d["ts"].astype(float), t=d["t"], at=d["at"], Zm=d["Zm"].astype(float), spec=json.loads(str(d["spec"])), probes=d["probes"])


def probe_signal(tr, probe, seed):
    i = int(np.argmin(np.abs(tr["probes"] - np.array(probe)).sum(axis=1)))
    x = tr["ts"][:, 12 + i]; t = tr["t"]; y = np.empty_like(x); y[0] = x[0]
    for k in range(1, len(x)):
        a = math.exp(-(t[k] - t[k - 1]) / 10.0); y[k] = a * y[k - 1] + (1 - a) * x[k]
    return y + np.random.default_rng(seed).normal(0, 0.1, len(t))


def rms_hot(tr, est_t, est):
    sel = tr["at"] >= 120.0; hot = tr["Zm"].max(axis=1)
    idx = [int(np.argmin(np.abs(tr["t"] - a))) for a in tr["at"]]
    e = np.interp(tr["at"], est_t, est)[sel] - hot[sel] if est_t is not None else np.asarray(est)[idx][sel] - hot[sel]
    return float(np.sqrt((e ** 2).mean()))


for n in MAIN:
    if not os.path.exists(os.path.join(HERE, "truth_compact", n + ".npz")) or f"{n}_cell" not in V: continue
    tr = load(n)
    check(f"{n} hottest cell peak", V[f"{n}_cell"], tr["ts"][:, 2].max(), 1)
    check(f"{n} mean peak", V[f"{n}_mean"], tr["ts"][:, 1].max(), 1)
    check(f"{n} hottest zone peak", V[f"{n}_zone"], tr["Zm"].max(), 1, tol=0.051)       # zone means are stored as float32
    k = np.nonzero(tr["ts"][:, 2] > 55.0)[0]
    ev = "never" if not len(k) else f"{tr['t'][k[0]] / 60:.1f} min"
    print(f"{'ok  ' if V[f'{n}_ev'] == ev else 'FAIL'} {n} event: paper {V[f'{n}_ev']}, recomputed {ev}")
    if V[f"{n}_ev"] != ev: fails.append(n + " event")
    yp = probe_signal(tr, (0.25, 0.5, 180), 0)
    check(f"{n} thermocouple RMS", V[f"{n}_pr"], rms_hot(tr, None, yp), 1, tol=0.051)

# 3. the appendix script on the same signals
import csv, gocfdtwin_appendix as APP
for n in ("F1", "H3"):
    if not os.path.exists(os.path.join(HERE, "truth_compact", n + ".npz")) or f"{n}_ekf" not in V: continue
    tr = load(n); yp = probe_signal(tr, (0.25, 0.5, 180), 0)
    rng = np.random.default_rng(0); rng.normal(0, 0.1, len(tr["t"])); yj = tr["ts"][:, 6] + rng.normal(0, 0.1, len(tr["t"]))   # same draws as the study
    spec = tr["spec"]; F = np.zeros(len(tr["t"])); rpm = np.zeros(len(tr["t"]))
    for sg in spec["segments"]:
        sel = (tr["t"] >= sg["t0"] - 1e-9) & (tr["t"] < sg["t1"] - 1e-9); F[sel] = sg["feed_rate"]
        rpm[sel] = 20.0 if "20rpm" in sg["flow"] else 39.755
    rpm[-1] = rpm[-2]
    rows = [dict(t_s=tr["t"][k], probe_C=yp[k], jacket_in_C=5.0, jacket_out_C=yj[k], feed_mol_per_s=F[k], rpm=rpm[k]) for k in range(len(tr["t"]))]
    out = APP.run(rows); et = np.array([o[0] for o in out]); ev_ = np.array([o[1] for o in out])
    check(f"{n} twin RMS (appendix script)", V[f"{n}_ekf"], rms_hot(tr, et, ev_), 2, tol=0.015)

# 4. pass-rule counts from the table values
def num(s): return float(s.replace("−", "-").replace(",", ""))
n1 = sum(num(V[f"{n}_ekf"]) <= 0.5 * min(num(V[f"{n}_pr"]), num(V[f"{n}_bk"]), num(V[f"{n}_ol"])) + 1e-9 for n in MAIN if f"{n}_ekf" in V)
print(f"{'ok  ' if str(n1) == V.get('p1_n') else 'FAIL'} P1 count from printed values: paper {V.get('p1_n')}, recomputed {n1} (rounded values)")
if str(n1) != V.get("p1_n"): fails.append("P1 count")

print(f"\n{len(fails)} failure(s)" + (": " + ", ".join(fails) if fails else ""))
sys.exit(1 if fails else 0)
