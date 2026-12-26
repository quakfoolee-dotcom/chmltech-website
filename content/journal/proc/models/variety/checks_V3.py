"""Further tests for paper B6 (V3, Dec 26 2026), after a further check of the model and text. Uses the model of variety_V2.py unchanged. Run: python3 checks_V3.py  (about 15 minutes, two cores)
  1. the market "pair" of V2 changed two things at once. Here they are separated: finish and top judged as one look ("look"), and tastes over the 60 variants that follow no pattern ("scatter");
  2. a plain choice model with a term for every variant, for tastes without a pattern;
  3. why one switching rate for every distance cuts too much: a fixed rate, switching to variants one step away only, order errors that do not vanish as the range shrinks;
  4. the spreadsheet rules with a year of sales instead of 1,000 quotes, and a counted rate pulled towards one half."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, json, time, gc
from multiprocessing import Pool
import variety_V2 as M
from ckpt import Keep
AT, V = M.AT, M.V; XV = np.column_stack([M.XA, np.eye(V)])


def market(P, kind, seed):
    if kind in (None, "exact30", "exact70", "pair"): return M.other(P, kind, seed) if kind else P
    if kind == "scatter": j = np.random.default_rng([seed, 44]).dirichlet(np.ones(V) * .35)                       # the popularity of "pair"
    else:                                                                                                          # "look": the popularity of the main test
        g = np.random.default_rng([seed, 4]); w = [np.sort(g.dirichlet(np.ones(n) * 1.2))[::-1] ** P["skew"] for n in (M.NS, M.NF, M.NT)]; w = [g.permutation(a / a.sum()) for a in w]; j = np.array([w[0][a] * w[1][b] * w[2][c] for a, b, c in AT])
    def cust(n, q):
        I = AT[q.choice(V, n, p=j / j.sum())]; d = np.abs(AT[None, :, 0] - I[:, None, 0]) * .6 + .4 * (AT[None, :, 0] != I[:, None, 0]); f, t = AT[None, :, 1] != I[:, None, 1], AT[None, :, 2] != I[:, None, 2]
        if kind == "look": p = np.exp(q.normal(0, .6, (n, 2))) * np.array([2.2, 2.0]) * P["picky"]; bad = p[:, None, 0] * d + p[:, None, 1] * (f | t)
        else: p = np.exp(q.normal(0, .6, (n, 3))) * np.array([2.2, 1.2, 1.5]) * P["picky"]; bad = p[:, None, 0] * d + p[:, None, 1] * f + p[:, None, 2] * t
        return P["want"] - .5 + q.normal(0, 1.2, (n, 1)) - bad + q.gumbel(0, .5, (n, V)), q.gumbel(0, .5, n)
    P["cust"] = cust; P["U"], P["U0"] = cust(4000, np.random.default_rng([seed, 5])); P["Ut"], P["Ut0"] = cust(12000, np.random.default_rng([seed, 8])); return P


def one(a):
    gc.collect(); seed, kind, all_ways = a; n = 1000; P = market(M.firm(seed), kind, seed); on, _, _ = M.oracle(P); sc = lambda s: M.prof(P, s, P["Ut"], P["Ut0"]); b = sc(on)
    ask, y, av, r = M.history(P, n, seed); c = np.bincount(y[y >= 0], minlength=V); f = np.bincount(ask, minlength=V) / n; h = P["hold"] * P["unit_cost"]
    best = lambda g, Q=P: max(M.greedy(lambda s: M.cost(Q, g(s), s)["profit"]), key=lambda x: x[1])[2]; u = XV @ M.fit(XV, y, av, np.ones(n), 1.); o = {"Choice model, a term per variant": best(lambda s: M.logit_shares([1.], [u], s))}
    if all_ways: o |= M.choose(P, seed, n)[0]
    if kind is None:
        m = ~av[np.arange(n), ask]; cv = max((y[~m] >= 0).mean(), .02); sw = min(1., (y[m] >= 0).mean() / cv); flat = dict(P, error=0., margin=P["margin"] - P["error"])
        def step(s):                                                              # buyers move only to a variant that differs in one attribute
            z = np.where(s, f * cv, 0.); k = np.where(s)[0]
            for v in np.where(~s)[0]:
                d = M.MIS[v][k] @ np.array([1.01, 1., 1.005])
                if len(k) and d.min() < 1.5: z[k[d.argmin()]] += f[v] * cv * sw
            return z
        for x in (.3, .5): o[f"one rate, fixed at {x}"] = best(lambda s: M.nearest_shares(f, cv, x, s))
        o["one rate, no charge for errors"] = best(lambda s: M.nearest_shares(f, cv, sw, s), dict(P, error=0.)); o["one rate, errors as at 60"] = best(lambda s: M.nearest_shares(f, cv, sw, s), flat); o["one rate, one step only"] = best(step)
        yr = np.random.default_rng([seed, 9]).poisson(P["quotes"] * M.shares(P["Ut"], P["Ut0"], np.ones(V, bool)))
        def line(k, d): a = P["margin"] * d * k > np.sqrt(2 * P["setup_h"] * P["rate"] * h * d) + M.ZS * np.sqrt(d * P["lead"] / 52) * 1.2 * h + P["upkeep"]; return a if a.any() else d == d.max()
        d0 = P["quotes"] * c / n; o["half rule, a year of sales"] = line(.5, yr); sw2 = ((y[m] >= 0).sum() + 10 * cv) / (m.sum() + 20) / cv; o["counted switching, pulled to a half"] = line(max(1 - sw2, .02), d0)
        for q in (.7, .8, .9):
            for nm, d in (("", c), (", a year of sales", yr)): k = np.argsort(-d); a = np.zeros(V, bool); a[k[:np.searchsorted(np.cumsum(d[k]) / d.sum(), q) + 1]] = True; o[f"top {100 * q:.0f}%{nm}"] = a
        o["sold at least once"] = c > 0
    return dict(best=b, n=int(on.sum()), loss={k: float((b - sc(s)) / b) for k, s in o.items()}, kept={k: int(s.sum()) for k, s in o.items()}, left=float(1 - M.shares(P["Ut"], P["Ut0"], np.ones(V, bool)).sum()))


if __name__ == "__main__":
    t = time.time(); kp = Keep("checks.keep"); out = {}
    with Pool(2) as p:
        for kind, N, al in (("scatter", 100, True), ("look", 100, True), ("pair", 100, False), ("exact30", 100, False), ("exact70", 100, False), (None, 300, False)):
            r = out[str(kind)] = kp.run(p, one, [(1000 + s, kind, al) for s in range(N)]); print(kind, f"{time.time() - t:.0f} s", flush=True)
            for k in r[0]["loss"]: l = 100 * np.array([x["loss"][k] for x in r]); print(f"  {k:36s} mean {l.mean():5.1f} +- {l.std() / N ** .5:.1f}  median {np.median(l):5.1f}  one variant {np.mean([x['kept'][k] == 1 for x in r]):.2f}", flush=True)
    json.dump(out, open("checks_V3.json", "w"))
