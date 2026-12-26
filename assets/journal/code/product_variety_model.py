"""How many options should a small manufacturer offer? (paper B6)

A family of 60 variants (4 sizes x 5 finishes x 3 tops) made in batches. Customers have an ideal size, finish and top; if it is
not offered, some take the nearest variant and others leave. Each variant costs setups, stock and upkeep. Two questions:
  1. how profit changes with the number of variants, and what moves the best number;
  2. which way of choosing the variants to drop comes closest to the best range, using only a firm's own quote history.
Every firm is drawn at random (IN gives base and range of each input). Run: python3 variety_V2.py  (about 25 minutes, two cores)

V2 (Dec 22 2026), after a check of the model and text: the V1 estimate of switching sent the same share of buyers to the nearest variant however far away it was,
which made the search collapse to one variant in many firms. It is kept as "one switching rate + search" and joined by two sounder uses of the same counts
(in the one-line rule, and falling with distance from what was asked). Also new: a choice model with a single customer segment, wrong upkeep
estimates, other cut-off shares, customers of three other kinds, and every input halved and doubled. The withdrawal trials of V1 are dropped.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, numba as nb, json, sys, time, gc
from multiprocessing import Pool
from scipy.optimize import minimize

NS, NF, NT = 4, 5, 3; V = NS * NF * NT
AT = np.array([(a, b, c) for a in range(NS) for b in range(NF) for c in range(NT)])
IN = dict(                                                # base, low, high (log-uniform between low and high)
    quotes=(3000, 1500, 6000),        # quotes a year
    margin=(450, 300, 675),           # C$ price less material and direct labour, per unit
    unit_cost=(700, 500, 1000),       # C$ value of a unit in stock
    hold=(.25, .18, .35),             # holding cost a year, share of unit cost
    setup_h=(1.5, .5, 4.5),           # hours per changeover
    rate=(160, 110, 230),             # C$ an hour of line time with crew
    upkeep=(1500, 500, 4500),         # C$ a year per variant: drawings, bills of material, prices, tooling, catalogue
    lead=(4, 2, 8),                   # weeks of replenishment lead time
    error=(60, 20, 180),              # C$ of order-error cost per unit sold at 60 variants (falls with the log of the number of variants)
    picky=(1.0, .5, 2.0),             # how much a customer dislikes the wrong size, finish or top (scales the mismatch penalties)
    skew=(1.0, .5, 2.0),              # how concentrated tastes are
    want=(0.0, -.35, .35))            # average value of the product against buying elsewhere (uniform); sets the share of quotes won
ZS = 1.645                                                # 95% cycle service


def firm(seed, base=False, **fix):
    r = np.random.default_rng([seed, 3]); P = {}
    for k, (b, lo, hi) in IN.items(): u = r.random(); P[k] = float(b if base else lo + u * (hi - lo) if lo < 0 else np.exp(np.log(lo) + u * np.log(hi / lo)))
    P.update(fix); g = np.random.default_rng([seed, 4])
    w = [np.sort(g.dirichlet(np.ones(n) * 1.2))[::-1] ** P["skew"] for n in (NS, NF, NT)]; w = [a / a.sum() for a in w]     # shares of ideal size, finish, top
    w = [g.permutation(a) for a in w]
    def cust(n, q):                                       # utilities of n customers for the 60 variants and for leaving
        idl = np.column_stack([q.choice(len(a), n, p=a) for a in w]); pen = np.exp(q.normal(0, .6, (n, 3))) * np.array([2.2, 1.2, 1.5]) * P["picky"]
        d = np.abs(AT[None, :, 0] - idl[:, None, 0]) * .6 + .4 * (AT[None, :, 0] != idl[:, None, 0])
        U = P["want"] - .5 + q.normal(0, 1.2, (n, 1)) - pen[:, None, 0] * d - pen[:, None, 1] * (AT[None, :, 1] != idl[:, None, 1]) - pen[:, None, 2] * (AT[None, :, 2] != idl[:, None, 2])
        return U + q.gumbel(0, .5, (n, V)), q.gumbel(0, .5, n)
    P["cust"] = cust; P["U"], P["U0"] = cust(4000, np.random.default_rng([seed, 5])); P["Ut"], P["Ut0"] = cust(12000, np.random.default_rng([seed, 8])); return P     # Ut: fresh customers for scoring


@nb.njit(cache=True)
def shares(U, U0, on):                                    # share of customers who buy each variant when only 'on' is offered
    s = np.zeros(U.shape[1])
    for i in range(U.shape[0]):
        b = U0[i]; k = -1
        for v in range(U.shape[1]):
            if on[v] and U[i, v] > b: b = U[i, v]; k = v
        if k >= 0: s[k] += 1
    return s / U.shape[0]


def cost(P, s, on):                                       # yearly result for shares s of the quotes
    d = P["quotes"] * s[on]; h = P["hold"] * P["unit_cost"]; K = P["setup_h"] * P["rate"]; n = int(on.sum())
    setup = np.sqrt(2 * K * h * d).sum() / 2; cyc = setup                                                   # at the economic batch, setups and cycle stock cost the same
    safe = (ZS * np.sqrt(d * P["lead"] / 52) * 1.2 * h).sum(); up = P["upkeep"] * n; err = P["error"] * d.sum() * np.log(max(n, 1)) / np.log(V)
    m = P["margin"] * d.sum(); return dict(profit=m - setup - cyc - safe - up - err, margin=m, setups=setup, stock=cyc + safe, upkeep=up, errors=err, units=d.sum(), n=n)


prof = lambda P, on, U=None, U0=None: cost(P, shares(P["U"] if U is None else U, P["U0"] if U0 is None else U0, on), on)["profit"]


def greedy(f):                                            # drop the variant whose removal helps most, until one is left; keep the whole path
    on = np.ones(V, bool); path = [(V, f(on), on.copy())]
    while on.sum() > 1:
        best = (-1e18, -1)
        for v in np.where(on)[0]:
            on[v] = False; z = f(on); on[v] = True
            if z > best[0]: best = (z, v)
        on[best[1]] = False; path.append((int(on.sum()), best[0], on.copy()))
    return path


def oracle(P):
    p = greedy(lambda on: prof(P, on)); b = max(p, key=lambda x: x[1]); on = b[2].copy(); z = b[1]; go = True          # then try adding and swapping back
    while go:
        go = False
        for v in range(V):
            on[v] ^= True; y = prof(P, on) if on.any() else -1e18
            if y > z + 1e-6: z = y; go = True
            else: on[v] ^= True
    return on, z, p


# ------------------------------------------------------------------ choice models fitted to quote history
@nb.njit(cache=True)
def nll_grad(u, y, av, w):                                # u: utilities (V), y: chosen variant or -1, av: availability; returns nll and d/du
    g = np.zeros(len(u)); L = 0.
    eu = np.exp(u)
    for i in range(len(y)):
        t = 1.
        for v in range(len(u)):
            if av[i, v]: t += eu[v]
        L += w[i] * (np.log(t) - (u[y[i]] if y[i] >= 0 else 0.))
        for v in range(len(u)):
            if av[i, v]: g[v] += w[i] * eu[v] / t
        if y[i] >= 0: g[y[i]] -= w[i]
    return L, g


XA = np.column_stack([np.ones(V)] + [AT[:, 0] == a for a in range(NS)] + [AT[:, 1] == a for a in range(NF)] + [AT[:, 2] == a for a in range(NT)]).astype(float)


def fit(X, y, av, w, ridge, x0=None):
    R = ridge * np.r_[0.01, np.ones(X.shape[1] - 1)]
    def f(b): L, g = nll_grad(X @ b, y, av, w); return L + .5 * (R * b * b).sum(), X.T @ g + R * b
    return minimize(f, np.zeros(X.shape[1]) if x0 is None else x0, jac=True, method="L-BFGS-B", options=dict(maxiter=60)).x


@nb.njit(cache=True)
def like(u, y, av):
    o = np.zeros(len(y)); eu = np.exp(u)
    for i in range(len(y)):
        t = 1.
        for v in range(len(u)):
            if av[i, v]: t += eu[v]
        o[i] = (eu[y[i]] if y[i] >= 0 else 1.) / t
    return o


def latent(y, av, r, C=5, it=25):                         # customer segments found from the data (EM), each with its own attribute preferences
    n = len(y); Q = r.dirichlet(np.ones(C) * .5, n); B = [None] * C; pi = np.ones(C) / C
    k = np.where(y >= 0)[0]; ce = r.choice(k, C); m = (AT[y[k]][:, None] == AT[y[ce]][None]).sum(2) + r.random((len(k), C)) * .5; Q[k] = .1 / C; Q[k, m.argmax(1)] += .9     # start from similar purchases
    for _ in range(it):
        for c in range(C): B[c] = fit(XA, y, av, Q[:, c], 1., B[c])
        L = np.column_stack([like(XA @ B[c], y, av) * pi[c] for c in range(C)]); Q = L / L.sum(1, keepdims=True); pi = (Q.sum(0) + 1) / (n + C)
    return pi, [XA @ b for b in B]


def logit_shares(pi, us, on):
    s = np.zeros(V)
    for p, u in zip(pi, us): e = np.exp(u) * on; s += p * e / (1 + e.sum())
    return s


def history(P, n, seed):                                  # n past quotes: what was asked for, what was available, what was bought (-1 = lost)
    r = np.random.default_rng([seed, 6]); U, U0 = P["cust"](n, r); av = r.random((n, V)) > .08                             # each variant is out of stock for 8% of quotes
    Z = np.where(av, U, -1e9); k = Z.argmax(1); return U.argmax(1), np.where(Z.max(1) > U0, k, -1), av, r


MIS = (AT[:, None] != AT[None]).astype(float)             # which attributes differ between two variants


def nearest_shares(f, c, sw, on):                         # requests for a missing variant go to the nearest one offered with one fixed probability, whatever the distance
    s = np.where(on, f * c, 0.); k = np.where(on)[0]; z = np.where(~on)[0]
    if len(k) and len(z): D = MIS[z][:, k] @ np.array([1.01, 1., 1.005]); np.add.at(s, k[D.argmin(1)], f[z] * c * sw)
    return s


def distance(ask, y, av):                                 # logit on how far each offered variant is from the one asked for: one weight each for size, finish and top
    M = MIS[ask]; n = np.arange(len(y)); got = y >= 0
    def f(b):
        u = b[0] - M @ b[1:4]; u[n, ask] += b[4]; e = np.exp(u) * av; t = 1 + e.sum(1); p = e / t[:, None]
        L = np.log(t).sum() - u[n[got], y[got]].sum(); d = p.copy(); d[n[got], y[got]] -= 1
        g = np.r_[d.sum(), [-(d * M[:, :, a]).sum() for a in range(3)], d[n, ask].sum()]; return L + .05 * (b ** 2).sum(), g + .1 * b
    b = minimize(f, np.r_[-1., 1, 1, 1, 1], jac=True, method="L-BFGS-B").x; u = b[0] - MIS @ b[1:4]; u[np.arange(V), np.arange(V)] += b[4]; return np.exp(u)


def distance_shares(f, E, on): e = E * on; return f @ (e / (1 + e.sum(1, keepdims=True)))


def choose(P, seed, n, more=False):                       # each rule returns the set of variants to keep; more=True adds the tests of Section 5.5
    ask, y, av, r = history(P, n, seed); c = np.bincount(y[y >= 0], minlength=V); s = c / n; out = {"Keep everything": np.ones(V, bool)}; od = np.argsort(-c); cum = np.cumsum(c[od]) / c.sum()
    a = np.zeros(V, bool); a[od[:np.searchsorted(cum, .8) + 1]] = True; out["Top 80% of sales"] = a
    full = cost(P, s, np.ones(V, bool)); ov = (full["setups"] + full["stock"] + full["upkeep"] + full["errors"]) / max(full["units"], 1e-9); a = (P["margin"] > ov) & (c > 0); out["Average cost per unit"] = a if a.any() else np.ones(V, bool)
    d = P["quotes"] * s; h = P["hold"] * P["unit_cost"]; own = lambda up: np.sqrt(2 * P["setup_h"] * P["rate"] * h * d) + ZS * np.sqrt(d * P["lead"] / 52) * 1.2 * h + up * P["upkeep"]
    line = lambda k, up=1.: (lambda a: a if a.any() else c == c.max())(P["margin"] * d * k > own(up)); m = ~av[np.arange(n), ask]; cv = max((y[~m] >= 0).mean(), .02); sw = min(1., (y[m] >= 0).mean() / cv) if m.sum() > 4 else .5
    out["Own costs, no switching"] = line(1.); out["Own costs, half switch"] = line(.5); out["Own costs, counted switching"] = line(max(1 - sw, .02))
    best = lambda f: max(greedy(lambda on: cost(P, f(on), on)["profit"]), key=lambda x: x[1])[2]; f = np.bincount(ask, minlength=V) / n
    out["One switching rate + search"] = best(lambda on: nearest_shares(f, cv, sw, on)); E = distance(ask, y, av); out["Distance model + search"] = best(lambda on: distance_shares(f, E, on))
    b = fit(XA, y, av, np.ones(n), 1.); out["Choice model, one segment"] = best(lambda on: logit_shares([1.], [XA @ b], on)); pi, us = latent(y, av, r); out["Choice model, five segments"] = best(lambda on: logit_shares(pi, us, on))
    if more:
        for k in (.3, .4, .6, .7): out[f"keep if {k:.1f} of margin covers"] = line(k)
        for u in (.5, 2.): out[f"half switch, upkeep guessed x{u:g}"] = line(.5, u)
        b = fit(XA, y, np.ones_like(av), np.ones(n), 1.); out["one segment, no stock records"] = best(lambda on: logit_shares([1.], [XA @ b], on))
    return out, float(sw)


def other(P, kind, seed):                                 # three other kinds of customers
    if kind.startswith("exact"):                          # a share of customers accepts only the variant they asked for
        q0 = float(kind[5:]) / 100; c0 = P["cust"]
        def cust(n, r): U, U0 = c0(n, r); m = r.random(n) < q0; t = U.argmax(1); X = np.full(U.shape, -1e9); X[np.arange(n), t] = U[np.arange(n), t]; return np.where(m[:, None], X, U), U0
    elif kind == "pair":                                  # finish and top are judged together as one look, and tastes are spread over the 60 variants without a pattern
        g = np.random.default_rng([seed, 44]); j = g.dirichlet(np.ones(V) * .35)
        def cust(n, q):
            I = AT[q.choice(V, n, p=j)]; pen = np.exp(q.normal(0, .6, (n, 2))) * np.array([2.2, 2.0]) * P["picky"]; d = np.abs(AT[None, :, 0] - I[:, None, 0]) * .6 + .4 * (AT[None, :, 0] != I[:, None, 0])
            bad = (AT[None, :, 1] != I[:, None, 1]) | (AT[None, :, 2] != I[:, None, 2]); U = P["want"] - .5 + q.normal(0, 1.2, (n, 1)) - pen[:, None, 0] * d - pen[:, None, 1] * bad; return U + q.gumbel(0, .5, (n, V)), q.gumbel(0, .5, n)
    P["cust"] = cust; P["U"], P["U0"] = cust(4000, np.random.default_rng([seed, 5])); P["Ut"], P["Ut0"] = cust(12000, np.random.default_rng([seed, 8])); return P


def study(a):                                             # question 2 for one firm; every choice is scored on fresh customers
    gc.collect(); seed, ns, kind, base = a; P = firm(seed, base)
    if kind: P = other(P, kind, seed)
    on, z, path = oracle(P); allv = np.ones(V, bool); sc = lambda s: cost(P, shares(P["Ut"], P["Ut0"], s), s); full = sc(allv); b = sc(on); u0 = shares(P["Ut"], P["Ut0"], allv); u1 = shares(P["Ut"], P["Ut0"], on)
    res = dict(n=int(on.sum()), best=b["profit"], all=full["profit"], units=full["units"], won=full["units"] / P["quotes"], par={k: P[k] for k in IN}, switch=float(1 - (u0.sum() - u1.sum()) / max(u0[~on].sum(), 1e-9)) if (~on).any() else None, rules={})
    for n in ns: ch, sw = choose(P, seed, n, n == 1000 and not kind); res["rules"][n] = {k: (sc(s)["profit"], int(s.sum()), float((s & on).sum() / on.sum())) for k, s in ch.items()}; res[f"counted{n}"] = sw
    return res


def curve(a):                                             # question 1: profit against number of variants for a base firm and changed cases
    gc.collect(); seed, name, fix = a; P = firm(seed, True, **fix); on, z, path = oracle(P); rows = []
    for n, y, o in path: c = cost(P, shares(P["U"], P["U0"], o), o); rows.append([n] + [c[k] for k in ("profit", "margin", "setups", "stock", "upkeep", "errors", "units")])
    return name, seed, int(on.sum()), z, rows


CASES = {"Base case": {}, "Both configurator effects": dict(upkeep=750, error=15), "Upkeep halved": dict(upkeep=750), "Errors cut by three quarters": dict(error=15), "Changeovers cut to a quarter": dict(setup_h=1.5 / 4)}
for k_ in ("quotes", "margin", "upkeep", "error", "skew", "setup_h", "lead", "picky"): CASES[k_ + " x0.5"] = {k_: IN[k_][0] / 2}; CASES[k_ + " x2"] = {k_: IN[k_][0] * 2}


if __name__ == "__main__":
    test = sys.argv[1:] == ["test"]; t = time.time(); NF_, NC, NO = (4, 2, 2) if test else (300, 40, 100); NH = (300, 1000, 3000)
    from ckpt import Keep; kp = Keep("test.keep" if test else "variety.keep")
    with Pool(2) as p:
        cv = kp.run(p, curve, [(s, k, f) for k, f in CASES.items() for s in range(NC)]); print("curves", time.time() - t, flush=True)
        st = kp.run(p, study, [(1000 + s, NH, None, False) for s in range(NF_)]); print("firms", time.time() - t, flush=True)
        ba = kp.run(p, study, [(s, (1000,), None, True) for s in range(NC)]); ot = {k: kp.run(p, study, [(1000 + s, (1000,), k, False) for s in range(NO)]) for k in ("exact30", "exact70", "pair")}
    out = dict(cases={k: dict(n=[c[2] for c in cv if c[0] == k], z=[c[3] for c in cv if c[0] == k], path=np.mean([sorted(c[4]) for c in cv if c[0] == k], 0).tolist()) for k in CASES}, firms=st, base=ba, other=ot, NH=NH)
    pa = [sorted(c[4]) for c in cv if c[0] == "Base case"]; out["span"] = [[int(min(r[0] for r in q if r[1] >= .97 * max(x[1] for x in q))), int(max(r[0] for r in q if r[1] >= .97 * max(x[1] for x in q)))] for q in pa]
    json.dump(out, open("test.json" if test else "results_V2.json", "w"))
    for k, v in out["cases"].items(): print(f"{k:32s} best n {np.mean(v['n']):.1f}  result {np.mean(v['z']):,.0f}  all60 {v['path'][-1][1]:,.0f}")
    def show(F, n):
        for k in F[0]["rules"][n]: l = np.array([(f["best"] - f["rules"][n][k][0]) / f["best"] for f in F]) * 100; d = np.array([f["best"] - f["rules"][n][k][0] for f in F]); print(f"  {n} {k:34s} mean {l.mean():6.1f} median {np.median(l):5.1f} p95 {np.percentile(l, 95):6.1f} pooled {100 * d.sum() / sum(f['best'] for f in F):5.1f} n {np.mean([f['rules'][n][k][1] for f in F]):.1f} one {np.mean([f['rules'][n][k][1] == 1 for f in F]):.2f}")
    for n in NH: show(st, n)
    print("base firms"); show(ba, 1000)
    for k, F in ot.items(): print(k); show(F, 1000)
    print("smallest best", sorted(f["best"] for f in st)[:3], "switch", np.nanpercentile([f["switch"] or np.nan for f in st], [5, 50, 95]), "counted", np.percentile([f["counted1000"] for f in st], [5, 50, 95]), "span", np.median(out["span"], 0), time.time() - t)
