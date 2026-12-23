"""How much data does gradient boosting need? The same model trained on fewer products or fewer years, each scored on its own products against
exponential smoothing and the 13-week average. 13 origins, four weeks apart; refitted every 16 weeks. Run: python3 curve_V2.py  (about 40 minutes, two cores)
V2 (Dec 22 2026): with fewer years, the older weeks are removed from the data for both methods."""
import numpy as np, json, time
from lgbm import forecast
from simple import ses_opt
OR = np.arange(212, 264, 4); ST = ("CA_1", "TX_2", "WI_3")
def score(a):
    st, n, rep, years = a; j = ST.index(st); z = np.load(st + ".npz"); N = len(z["y"]); k = np.load(f"pick_{st}.npy") if n == 1000 else np.arange(N) if n == 0 else np.sort(np.random.default_rng([50 + j, n, rep]).choice(N, n, False))
    y = z["y"][k]; f = z["first"][k]; F = forecast(st, k, OR, years, 4)[:, :, :4].sum(2); A = np.stack([y[:, o + 1:o + 5].sum(1) for o in OR]); S = []
    for i, o in enumerate(OR): c = 0 if years >= 9 else OR[i - i % 4] + 1 - 52 * years; S.append(np.array([ses_opt(np.where(np.arange(len(b)) < c, 0., b)[:o + 1], max(g, c))[o] for b, g in zip(y, f)]))
    w = lambda P: float(np.abs(A - P).sum() / A.sum()); return dict(store=st, n=len(k), rep=rep, years=years, lgb=w(F), ses=w(4 * np.stack(S)), bias=float((F - A).sum() / A.sum()))
if __name__ == "__main__":
    from multiprocessing import Pool; from ckpt import Keep; t = time.time()
    J = [(s, 1000, 0, y) for y in (1, 2, 9) for s in ST] + [(s, n, r, 9) for n, R in ((300, 4), (100, 6), (50, 8)) for s in ST for r in range(R)] + [(s, 0, 0, 9) for s in ST]
    with Pool(2) as p: out = Keep("curve.keep").run(p, score, J)
    json.dump(out, open("curve_V2.json", "w"))
    for n in (50, 100, 300, 1000, 0): q = [r for r, j in zip(out, J) if j[1] == n and j[3] == 9]; d = [r["lgb"] / r["ses"] - 1 for r in q]; print(n, len(d), "median", round(np.median(d), 3), "range", np.round([min(d), max(d)], 3), "better", sum(x < 0 for x in d), {s: round(float(np.median([x for x, r in zip(d, q) if r["store"] == s])), 3) for s in ST})
    for y in (1, 2): print("years", y, [round(r["lgb"] / r["ses"] - 1, 3) for r, j in zip(out, J) if j[3] == y])
    print(time.time() - t)
