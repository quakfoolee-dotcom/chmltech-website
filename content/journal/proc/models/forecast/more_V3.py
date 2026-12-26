"""Checks added in V3 (Dec 23 2026) after a further check of the model and text: ranges that allow for products sold in more than one store and for weeks that share shocks; the average of the
two newer models; the averages on the 26 origins before the scored year; what makes Croston's method and gradient boosting run low. Run after score_V2.py. Writes more_V3.json."""
import numpy as np, json
from score_V2 import load, ST, O, E0, E1, classes
import simple
L = {s: load(s) for s in ST}; IT = np.concatenate([np.load(s + ".npz", allow_pickle=True)["item"][np.load(f"pick_{s}.npy")] if "item" in np.load(s + ".npz").files else np.load(f"pick_{s}.npy") for s in ST])
for s in ST: L[s][3]["new2"] = (L[s][3]["lgb"] + L[s][3]["c2"]) / 2
def tot(n, a, b, h):                                      # origins x products: total of the next h weeks, forecast and actual
    f = np.concatenate([L[s][3][n][a:b, :, :h].sum(2) for s in ST], 1); y = np.concatenate([np.stack([L[s][0][:, o + 1:o + 1 + h].sum(1) for o in O[a:b]]) for s in ST], 1); return f, y
N = ["naive", "snaive", "ma4", "ma13", "ses", "ses10", "simple2", "sess", "sba", "tsb", "lgb", "c2", "two", "twol", "new2", "combo", "c2med"]; o = dict(products=int(len(np.unique(IT))), test={}, pre={}, ranges={})
for n in N:
    f4, y4 = tot(n, E0, E1, 4); f13, y13 = tot(n, E0, E1, 13); o["test"][n] = dict(e4=float(abs(f4 - y4).sum() / y4.sum()), e13=float(abs(f13 - y13).sum() / y13.sum()), b4=float((f4 - y4).sum() / y4.sum()), b13=float((f13 - y13).sum() / y13.sum()))
    k = 22; f, y = tot(n, 0, k, 4); o["pre"][n] = float(abs(f - y).sum() / y.sum())      # origins 186-207: their four weeks end before the scored year
fa, y = tot("new2", E0, E1, 4); fb, _ = tot("ses", E0, E1, 4); o["new2_beats"] = float((abs(fa - y).sum(0) < abs(fb - y).sum(0)).mean())
u, inv = np.unique(IT, return_inverse=True); r = np.random.default_rng(0)
def rng(a, b, h, reps=2000):                              # distinct products redrawn, and blocks of 13 weeks redrawn (circular)
    fa, y = tot(a, E0, E1, h); fb, _ = tot(b, E0, E1, h); ea, eb = abs(fa - y), abs(fb - y); g = lambda e: np.stack([np.bincount(inv, x, len(u)) for x in e]); A, B = g(ea), g(eb); v = []
    for _ in range(reps): w = np.bincount(r.integers(0, len(u), len(u)), minlength=len(u)); t = np.concatenate([np.arange(q, q + 13) % 52 for q in r.integers(0, 52, 4)]); v.append((A[t] @ w).sum() / (B[t] @ w).sum() - 1)
    return [float(A.sum() / B.sum() - 1)] + [float(x) for x in np.percentile(v, [2.5, 97.5])]
for n in N:
    if n != "ses": o["ranges"][n + "|ses|4"] = rng(n, "ses", 4)
for a, b in (("lgb", "ses"), ("lgb", "simple2"), ("combo", "ses"), ("new2", "ses"), ("c2", "ses"), ("simple2", "ses")): o["ranges"][f"{a}|{b}|13"] = rng(a, b, 13)
# Croston without its correction for bias, weights chosen in the same way
import inspect, numba as nb
src = inspect.getsource(simple.croston.py_func).replace("(1-a/2)*", "").replace("cache=True", ""); ns = dict(np=np, nb=nb); exec(src.replace("def croston", "def plain") if src.lstrip().startswith("@") else "@nb.njit\n" + src.replace("def croston", "def plain"), ns)
F, Y = [], []
for s in ST: y, _, f = L[s][:3]; C = np.stack([ns["plain"](y[i], f[i], 0) for i in range(len(y))]); F.append(np.stack([C[:, t] * 4 for t in O[E0:E1]])); Y.append(np.stack([y[:, t + 1:t + 5].sum(1) for t in O[E0:E1]]))
F, Y = np.concatenate(F, 1), np.concatenate(Y, 1); o["croston_plain"] = dict(e4=float(abs(F - Y).sum() / Y.sum()), b4=float((F - Y).sum() / Y.sum()))
# sales trend: next 13 weeks over last 13 weeks, all products, by year; and yearly totals
T = sum(L[s][0].sum(0) for s in ST).astype(float); q = lambda a, b: float(np.mean([T[t + 1:t + 14].sum() / T[t - 12:t + 1].sum() for t in range(a, b)]))
o["drift"] = dict(growth_before=float(T[160:212].sum() / T[108:160].sum() - 1), growth_test=float(T[212:264].sum() / T[160:212].sum() - 1), next13=[q(56, 108), q(108, 160), q(160, 199), q(212, 264)])
o["pattern_lgb_bias"] = {s: float((L[s][3]["lgb"][E0:E1, :, :4].sum(2) - np.stack([L[s][0][:, t + 1:t + 5].sum(1) for t in O[E0:E1]])).sum() / sum(L[s][0][:, t + 1:t + 5].sum() for t in O[E0:E1])) for s in ST}
o["store_growth"] = {s: float(L[s][0][:, 212:264].sum() / L[s][0][:, 160:212].sum() - 1) for s in ST}
h = np.concatenate([(L[s][0][:, 160:212] > 0).mean(1) for s in ST]); o["weeks_with_sales"] = dict(half=float((h > .5).mean()), three_quarters=float((h >= .75).mean()))
json.dump(o, open("more_V3.json", "w")); 
for k, v in o.items(): print(k, v if not isinstance(v, dict) else {a: (np.round(b, 4).tolist() if not isinstance(b, dict) else {c: round(d, 4) for c, d in b.items()}) for a, b in v.items()})
