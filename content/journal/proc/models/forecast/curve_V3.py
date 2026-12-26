"""How much data does gradient boosting need? The same model trained on fewer products or fewer years, each scored on its own products against
exponential smoothing and the 13-week average. 13 origins, four weeks apart; refitted every 16 weeks. Run: python3 curve_V2.py  (about 40 minutes, two cores)
V3 (Dec 23 2026): one- and two-year runs repeated after a correction in lgbm.py; lighter settings tried on the small ranges.
V2 (Dec 22 2026): with fewer years, the older weeks are removed from the data for both methods."""
import numpy as np, json, time
from lgbm import forecast, PAR
from simple import ses_opt
OR = np.arange(212, 264, 4); ST = ("CA_1", "TX_2", "WI_3")
def score(a):
    st, n, rep, years = a[:4]; kw = dict(rounds=300, par=dict(PAR, num_leaves=8)) if len(a) > 4 else {}; j = ST.index(st); z = np.load(st + ".npz"); N = len(z["y"]); k = np.load(f"pick_{st}.npy") if n == 1000 else np.arange(N) if n == 0 else np.sort(np.random.default_rng([50 + j, n, rep]).choice(N, n, False))
    y = z["y"][k]; f = z["first"][k]; F = forecast(st, k, OR, years, 4, **kw)[:, :, :4].sum(2); A = np.stack([y[:, o + 1:o + 5].sum(1) for o in OR]); S = []
    for i, o in enumerate(OR): c = 0 if years >= 9 else OR[i - i % 4] + 1 - 52 * years; S.append(np.array([ses_opt(np.where(np.arange(len(b)) < c, 0., b)[:o + 1], max(g, c))[o] for b, g in zip(y, f)]))
    w = lambda P: float(np.abs(A - P).sum() / A.sum()); return dict(store=st, n=len(k), rep=rep, years=years, lgb=w(F), ses=w(4 * np.stack(S)), bias=float((F - A).sum() / A.sum()))
if __name__ == "__main__":
    from multiprocessing import Pool; from ckpt import Keep; t = time.time()
    old = json.load(open("curve_V2.json")); keep = [r for r in old if r["years"] == 9]     # full-history runs are not affected by the V3 correction
    J = [(s, 1000, 0, y) for y in (1, 2) for s in ST] + [(s, n, r, 9, "light") for n, R in ((100, 6), (50, 8)) for s in ST for r in range(R)]
    with Pool(2) as p: out = Keep("curve3.keep").run(p, score, J)
    json.dump(dict(main=keep + out[:6], light=out[6:]), open("curve_V3.json", "w")); d = lambda r: round(r["lgb"] / r["ses"] - 1, 3)
    print("years 1", [d(r) for r in out[:3]], "years 2", [d(r) for r in out[3:6]])
    for n in (50, 100): v = [d(r) for r in out[6:] if r["n"] == n]; print("light", n, np.median(v), min(v), max(v), sum(x < 0 for x in v), len(v))
    print(time.time() - t)
