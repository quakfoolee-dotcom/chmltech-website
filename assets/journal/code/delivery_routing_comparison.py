"""Vehicle routing for a small delivery fleet (paper B3). A synthetic food distributor in Metro Vancouver.

Two things decide a plan's quality and are varied separately:
  how the plan is made   territories (a dispatcher), territories re-sequenced by a solver, a solver that is
                         free to use any truck (PyVRP), with a second solver (OR-Tools) as a cross-check;
  what the plan knows    one flat service time, a rule of thumb by customer type, averages learned from past stops,
                         or gradient boosting on the same records.
Every plan is then driven on the same simulated days, whose true service and travel times no planner sees.
Time unit: minutes in the simulator, seconds in the solver. Run: python3 routing_V3.py  (about 80 minutes on two cores)

V2 (Dec 22 2026), after a check of the model and text: every truck now leaves at the time that its plan assumes (V1 sent all trucks out as early
as the first customer allowed, which made the solver's trucks wait); the solver stops after a fixed number of iterations, so results repeat;
a dispatcher who parks a truck on light days; margins for the dispatcher too; a flat time that is right on average; plans are saved and
driven again with a meal break, with shared bad days, and with order sizes that matter more (checks()).

V3 (Dec 23 2026), after a further check of the model and text: every plan now uses the same driving times, learned from records (in V2 the flat times and the rule of
thumb came with 32 km/h, about 19% too slow, which hid a margin in them; that is now a test of its own, "32"); the dispatcher's planned cost starts at the
best departure, as the solver's does; a dispatcher with six areas who parks trucks, which is the cheapest dispatcher found; up to three single stops handed
over between trucks; a one-line formula with the size of the order; margins on stops only and on driving only; OR-Tools with the same shift and overtime.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, numba as nb, json, sys, time, warnings, functools, pickle
from scipy.optimize import linear_sum_assignment
from multiprocessing import Pool
from sklearn.ensemble import HistGradientBoostingRegressor
from pyvrp import Model, VehicleType, Client, Depot, Location, ProblemData, solve
from pyvrp.stop import MaxRuntime, NoImprovement, MultipleCriteria, MaxIterations

ITS = 3000                                                # solver iterations per plan, about three seconds on one core
K, CAP, DAY0 = 7, 240, 6 * 60 + 30                        # trucks available, cases per truck, earliest departure (06:30)
WAGE, OT, KM, TRUCK = 38.0, 1.5, 0.85, 95.0               # C$/h with benefits, overtime factor, C$/km, C$ per truck used per day
OTAFTER = 8 * 60
TYPES = ["Cafe", "Restaurant", "Grocer", "Institution"]
TMEAN, TSHARE = np.array([9., 14., 26., 34.]), np.array([.3, .4, .2, .1])   # mean minutes per stop, share of customers
RULE = np.array([10., 15., 25., 30.])                     # what a dispatcher would say
FLAT = 15.0
CENT = np.array([[49.283, -123.115, 9], [49.262, -123.07, 6], [49.234, -123.155, 4], [49.248, -122.98, 5], [49.206, -122.91, 3], [49.166, -123.136, 5],
                 [49.19, -122.845, 5], [49.105, -122.66, 3], [49.283, -122.79, 3], [49.32, -123.07, 3], [49.09, -123.06, 2], [49.22, -122.69, 2]])
DEPOT = (49.178, -122.965)                                # an industrial area on Annacis Island


def km(a, b):                                             # road km: straight line x 1.35
    la, lo = np.radians(a[:, 0]), np.radians(a[:, 1]); lb, lp = np.radians(b[:, 0]), np.radians(b[:, 1])
    h = np.sin((la[:, None] - lb[None]) / 2) ** 2 + np.cos(la)[:, None] * np.cos(lb)[None] * np.sin((lo[:, None] - lp[None]) / 2) ** 2
    return 1.35 * 2 * 6371 * np.arcsin(np.sqrt(h))


def free_speed(d): return 22 + 38 * (1 - np.exp(-d / 9))   # km/h: short hops slow, long ones partly on highways
def congestion(t):                                        # slow-down factor by clock time (minutes)
    return 1 + .45 * np.exp(-((t - 8 * 60) / 55) ** 2) + .55 * np.exp(-((t - 16.3 * 60) / 80) ** 2)


class City:
    def __init__(s, seed=1, n=150):
        r = np.random.default_rng(seed); c = r.choice(len(CENT), n, p=CENT[:, 2] / CENT[:, 2].sum())
        s.xy = np.vstack([DEPOT, CENT[c, :2] + r.normal(0, [.012, .02], (n, 2))]); s.n = n
        s.typ = r.choice(4, n, p=TSHARE); s.D = km(s.xy, s.xy)
        s.base = TMEAN[s.typ] * np.exp(r.normal(0, .45, n) - .45 ** 2 / 2)          # each customer has its own habit (parking, stairs, checks)
        s.q = np.array([6., 11., 24., 28.])[s.typ] * np.exp(r.normal(0, .3, n)); s.p = np.array([.38, .42, .5, .4])[s.typ]
        tw = np.empty((n, 2))                                                       # receiving hours
        for i, t in enumerate(s.typ):
            u = r.random()
            tw[i] = [(420, 660), (420, 900)][u > .5] if t == 0 else [(480, 660), (540, 900), (480, 960)][int(u * 3)] if t == 1 else [(420, 690), (420, 900)][u > .6] if t == 2 else (480, 870)
        s.tw = tw

    def orders(s, r):
        i = np.where(r.random(s.n) < s.p)[0]; return i, np.maximum(1, r.poisson(s.q[i]))

    def service(s, i, q, r, size=None):                   # true minutes: customer habit x order size x daily noise
        m = s.base[i] * (.6 + .4 * q / s.q[i]); return m * np.exp(r.normal(0, .3, size if size else np.shape(m)) - .045)


def history(C, days, r):                                  # telematics records of past stops and legs
    S, L = [], []
    for d in range(days):
        i, q = C.orders(r); sv = C.service(i, q, r)
        for a, b, c in zip(i, q, sv): S.append((a, C.typ[a], b, c))
        for _ in range(len(i)):
            a, b = r.integers(0, C.n + 1, 2)
            if a == b: continue
            t = r.uniform(400, 960); L.append((C.D[a, b], t, travel(C.D[a, b], t, r)))
    return np.array(S), np.array(L)


def travel(d, t, r): return d / free_speed(d) * 60 * congestion(t) * np.exp(r.normal(0, .18) - .0162)


def learn(C, S, L, how):                                  # returns service(i, q) and travel-minutes matrix used for planning
    bins = np.array([0, 3, 6, 10, 16, 25, 40, 200.]); mid = np.digitize(L[:, 0], bins) - 1; sp = np.array([L[mid == b, 0].sum() / max(L[mid == b, 2].sum(), 1e-9) for b in range(7)])
    T = C.D / np.maximum(sp[np.clip(np.digitize(C.D, bins) - 1, 0, 6)], 1e-3)      # average speed by distance band
    if how == "flat": sv = lambda i, q: np.full(len(i), FLAT)
    elif how == "flatright": m = S[:, 3].mean(); sv = lambda i, q: np.full(len(i), m)
    elif how == "rule": sv = lambda i, q: RULE[C.typ[i]]
    elif how == "true": sv = lambda i, q: C.base[i] * (.6 + .4 * q / C.q[i]); T = C.D / np.maximum(free_speed(C.D), 1) * 60 * congestion(np.arange(420, 900)).mean()
    else:
        ty = np.array([S[S[:, 1] == t, 3].mean() for t in range(4)]); cnt = np.bincount(S[:, 0].astype(int), minlength=C.n); tot = np.bincount(S[:, 0].astype(int), S[:, 3], minlength=C.n)
        avg = (tot + 3 * ty[C.typ]) / (cnt + 3)                                       # shrunk towards the type's average
        qa = (np.bincount(S[:, 0].astype(int), S[:, 2], minlength=C.n) + 1e-9) / np.maximum(cnt, 1)
        if how == "average": sv = lambda i, q: avg[i]
        elif how == "formula":                                                        # minutes = customer's average x (a + b x order size / usual size), fitted on the records
            ci = S[:, 0].astype(int); u = S[:, 2] / np.maximum(qa[ci], 1); ab = np.linalg.lstsq(np.column_stack([avg[ci], avg[ci] * u]), S[:, 3], rcond=None)[0]
            sv = lambda i, q: avg[i] * (ab[0] + ab[1] * q / np.maximum(qa[i], 1))
        else:
            X = np.column_stack([avg[S[:, 0].astype(int)], S[:, 1], S[:, 2], S[:, 2] / np.maximum(qa[S[:, 0].astype(int)], 1)])
            g = HistGradientBoostingRegressor(max_iter=150, learning_rate=.05, max_leaf_nodes=15, min_samples_leaf=30, random_state=0).fit(X, S[:, 3])
            sv = lambda i, q: g.predict(np.column_stack([avg[i], C.typ[i], q, q / np.maximum(qa[i], 1)]))
    np.fill_diagonal(T, 0); return sv, T


# ------------------------------------------------------------------ planners: each returns a list of routes (customer numbers)
def plan_solver(C, i, q, sv, T, secs, trucks=K, seed=0):
    n = len(i); ix = np.r_[0, i + 1]; D = np.rint(C.D[np.ix_(ix, ix)] * 1000).astype(int); U = np.rint(T[np.ix_(ix, ix)] * 60).astype(int); s = np.rint(sv * 60).astype(int)
    m = Model(); loc = [m.add_location(int(a * 1e4), int(b * 1e4)) for a, b in C.xy[ix]]; dep = m.add_depot(loc[0])
    # one cost unit = 1/3600 dollar: C$/km x 3.6 per metre, C$/h x 1 per second
    m.add_vehicle_type(trucks, capacity=CAP * 1, start_depot=dep, end_depot=dep, fixed_cost=int(TRUCK * 3600), tw_early=DAY0 * 60, tw_late=18 * 3600, shift_duration=OTAFTER * 60, max_overtime=150 * 60,
                       unit_distance_cost=max(1, round(KM * 3.6)), unit_duration_cost=round(WAGE), unit_overtime_cost=round(WAGE * (OT - 1)))
    for k in range(n): m.add_client(loc[k + 1], delivery=int(q[k]), service_duration=int(s[k]), tw_early=int(C.tw[i[k], 0] * 60), tw_late=int(C.tw[i[k], 1] * 60), required=True)
    for a in range(n + 1):
        for b in range(n + 1):
            if a != b: m.add_edge(loc[a], loc[b], distance=D[a, b], duration=U[a, b])
    res = m.solve(MaxIterations(secs), seed=seed, display=False, collect_stats=False)
    return [[x.idx + 1 for x in rt.schedule() if x.is_client()] for rt in res.best.routes()], res.is_feasible()     # stops numbered from 1


@nb.njit(cache=True)
def score(rt, T, sv, e, l, D, late_w):                    # planned cost of one route in minutes-equivalents, leaving at the best time; T, D include the depot as index 0
    if len(rt) == 0: return 0.
    t0 = max(390., e[rt[0]] - T[0, rt[0]]); t = t0; c = 0.; p = 0; late = False; tot = 0.
    for j in rt:
        t += T[p, j]; tot += T[p, j] + sv[j]; c += D[p, j]
        if t < e[j]: t = e[j]
        elif t > l[j]: c += late_w * (1 + (t - l[j]) / 30.); late = True
        t += sv[j]; p = j
    t += T[p, 0]; tot += T[p, 0]; c += D[p, 0]; dur = t - t0
    if not late:                                          # latest departure that still meets every window
        n = len(rt); b = l[rt[n - 1]]
        for k in range(n - 1, 0, -1): b = min(b - T[rt[k - 1], rt[k]] - sv[rt[k - 1]], l[rt[k - 1]])
        dur = max(t - max(b - T[0, rt[0]], t0), tot)
    return dur + c * 1.34 + max(0., dur - 480.) * .5      # C$0.85/km against C$38/h: 1 km = 1.34 minutes


@nb.njit(cache=True)
def improve(rt, T, sv, e, l, D, late_w):                  # nearest-neighbour start is improved by moving and reversing stops
    n = len(rt); best = score(rt, T, sv, e, l, D, late_w); go = True
    while go:
        go = False
        for a in range(n):
            for b in range(n):
                if a == b: continue
                x = np.delete(rt, a); y = np.empty(n, rt.dtype); y[:b] = x[:b]; y[b] = rt[a]; y[b + 1:] = x[b:]
                s = score(y, T, sv, e, l, D, late_w)
                if s < best - 1e-6: rt = y; best = s; go = True
                if b > a:
                    y = rt.copy(); y[a:b + 1] = rt[a:b + 1][::-1]; s = score(y, T, sv, e, l, D, late_w)
                    if s < best - 1e-6: rt = y; best = s; go = True
    return rt


@nb.njit(cache=True)
def nearest(st, T, e, l, sv):                             # next stop: the one that can be started soonest, urgent windows first
    left = st.copy(); out = np.empty(len(st), st.dtype); p = 0; t = 390.; k = 0
    while k < len(st):
        bj = -1; bv = 1e18
        for a in range(len(left)):
            j = left[a]
            if j < 0: continue
            ar = max(t + T[p, j], e[j]); v = ar - t + .15 * max(0., l[j] - ar)
            if v < bv: bv = v; bj = a
        j = left[bj]; left[bj] = -1; out[k] = j; k += 1; t = max(t + T[p, j], e[j]) + sv[j]; p = j
    return out


def territories(C, k, seed=0):                            # fixed areas with about equal average work, drawn once
    r = np.random.default_rng(seed); w = C.p * (RULE[C.typ] + 12); X = (C.xy[1:] - C.xy[0]) * [111, 73]; best = None
    for _ in range(20):
        ce = X[r.choice(C.n, k, False)]
        for _ in range(25):
            d = ((X[:, None] - ce[None]) ** 2).sum(2) ** .5; ld = np.zeros(k); lab = np.zeros(C.n, int)
            for i in np.argsort(-(np.sort(d, 1)[:, 1] - d.min(1))):
                g = np.argmin(d[i] + 1e3 * (ld + w[i] > 1.08 * w.sum() / k)); lab[i] = g; ld[g] += w[i]
            ce = np.array([X[lab == g].mean(0) if (lab == g).any() else ce[g] for g in range(k)])
        c = d[np.arange(C.n), lab].mean()
        if best is None or c < best[0]: best = (c, lab, ce)
    return best[1], best[2]


def local(C, i, sv, T):                                   # arrays over today's stops, depot = 0
    ix = np.r_[0, i + 1]; return T[np.ix_(ix, ix)], np.r_[0., sv], np.r_[0., C.tw[i, 0]], np.r_[1e9, C.tw[i, 1]], C.D[np.ix_(ix, ix)]


def plan_territory(C, i, q, sv, T, terr, resolve=False, polish=True):
    lab, ce = terr; X = (C.xy[1:] - C.xy[0]) * [111, 73]; g = lab[i].copy(); k = len(ce); Tt, s, e, l, D = local(C, i, sv, T); d = ((X[i][:, None] - ce[None]) ** 2).sum(2) ** .5
    seq = lambda a: (improve(nearest(a, Tt, e, l, s), Tt, s, e, l, D, 40.) if polish else nearest(a, Tt, e, l, s)) if len(a) else a
    dur = lambda a: score(a, Tt, s, e, l, D * 0, 0.) if len(a) else 0.
    R = [seq(np.where(g == a)[0] + 1) for a in range(k)]
    for _ in range(60):                                   # the dispatcher hands stops at the edge of an overloaded area to a neighbour with room
        ld = np.array([q[a - 1].sum() for a in R]); du = np.array([dur(a) for a in R]); ov = np.where((ld > CAP) | (du > 540))[0]
        if not len(ov): break
        a = ov[np.argmax(du[ov] / 540 + ld[ov] / CAP)]; c = R[a] - 1; moved = False
        for z in np.argsort(np.sort(d[c][:, [b for b in range(k) if b != a]], 1)[:, 0] - d[c, a]):
            j = c[z]
            for b in np.argsort(d[j]):
                if b != a and ld[b] + q[j] <= CAP and du[b] + s[j + 1] + 12 < 530:
                    g[j] = b; R[a] = seq(np.where(g == a)[0] + 1); R[b] = seq(np.where(g == b)[0] + 1); moved = True; break
            if moved: break
        if not moved:                                     # nobody has room: call in a spare truck for the stops farthest from the area's centre
            if len(R) >= K: break
            z = c[np.argsort(-d[c, a])][:max(2, len(c) // 3)]; k = len(R); g[z] = k; ce = np.vstack([ce, X[i][z].mean(0)]); d = np.column_stack([d, ((X[i] - ce[-1]) ** 2).sum(1) ** .5])
            R.append(seq(np.where(g == k)[0] + 1)); R[a] = seq(np.where(g == a)[0] + 1); k += 1
    if resolve:                                           # same stops per truck, order chosen by the solver
        out = []
        for a in R:
            if len(a) < 3: out.append(list(a)); continue
            z = a - 1; rr, _ = plan_solver(C, i[z], q[z], sv[z], T, 300, trucks=1); y = np.array([z[x - 1] + 1 for x in rr[0]]) if len(rr) else a
            out.append(list(y if score(y, Tt, s, e, l, D, 40.) < score(a, Tt, s, e, l, D, 40.) else a))
        R = out
    return [list(map(int, a)) for a in R if len(a)]


def handover(C, i, q, sv, T, R, most=3):                  # up to `most` single stops moved to another truck, each time the one that saves most
    Tt, s, e, l, D = local(C, i, sv, T); sc = lambda a: score(np.array(a, dtype=np.int64), Tt, s, e, l, D, 40.) if len(a) else -150.; R = [list(a) for a in R]
    for _ in range(most):
        c = [sc(a) for a in R]; ld = [q[np.array(a) - 1].sum() for a in R]; best = (-1e-6,)
        for x, a in enumerate(R):
            for j in a:
                a2 = [k for k in a if k != j]; g = sc(a2) - c[x]
                for y, b in enumerate(R):
                    if y == x or ld[y] + q[j - 1] > CAP: continue
                    for p in range(len(b) + 1):
                        b2 = b[:p] + [j] + b[p:]; v = g + sc(b2) - c[y]
                        if v < best[0]: best = (v, x, y, a2, b2)
        if len(best) == 1: break
        _, x, y, a2, b2 = best; im = lambda a: list(improve(np.array(a, dtype=np.int64), Tt, s, e, l, D, 40.)) if len(a) else []
        R[x] = im(a2); R[y] = im(b2); R = [a for a in R if a]
    return [list(map(int, a)) for a in R]


def plan_ortools(C, i, q, sv, T, secs):                   # second, independent solver as a cross-check
    from ortools.constraint_solver import pywrapcp, routing_enums_pb2 as E
    n = len(i); ix = np.r_[0, i + 1]; D = C.D[np.ix_(ix, ix)]; U = T[np.ix_(ix, ix)] + np.r_[0., sv][:, None]; m = pywrapcp.RoutingIndexManager(n + 1, K, 0); r = pywrapcp.RoutingModel(m)
    A = np.rint(D * KM * 100).astype(int); B = np.rint(U * 10).astype(int); f = lambda M: r.RegisterTransitCallback(lambda x, y: int(M[m.IndexToNode(x), m.IndexToNode(y)]))
    r.SetArcCostEvaluatorOfAllVehicles(f(A)); t = f(B); r.AddDimension(t, 3000, 18 * 600, False, "t"); d = r.GetDimensionOrDie("t"); r.SetFixedCostOfAllVehicles(int(TRUCK * 100))
    qc = r.RegisterUnaryTransitCallback(lambda x: int(np.r_[0, q][m.IndexToNode(x)])); r.AddDimensionWithVehicleCapacity(qc, 0, [CAP] * K, True, "c")
    for k in range(1, n + 1): d.CumulVar(m.NodeToIndex(k)).SetRange(int(C.tw[i[k - 1], 0] * 10), int(C.tw[i[k - 1], 1] * 10))
    for v in range(K):
        d.CumulVar(r.Start(v)).SetRange(DAY0 * 10, 18 * 600); d.SetSpanCostCoefficientForVehicle(round(WAGE * 100 / 600), v); d.SetSpanUpperBoundForVehicle((OTAFTER + 150) * 10, v); d.SetSoftSpanUpperBoundForVehicle(pywrapcp.BoundCost(OTAFTER * 10, round(WAGE * (OT - 1) * 100 / 600)), v)
        r.AddVariableMinimizedByFinalizer(d.CumulVar(r.End(v))); r.AddVariableMaximizedByFinalizer(d.CumulVar(r.Start(v)))
    p = pywrapcp.DefaultRoutingSearchParameters(); p.first_solution_strategy = E.FirstSolutionStrategy.PARALLEL_CHEAPEST_INSERTION; p.local_search_metaheuristic = E.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH; p.time_limit.FromMilliseconds(int(secs * 1000))
    z = r.SolveWithParameters(p)
    if not z: return None, False
    out = []
    for v in range(K):
        x = z.Value(r.NextVar(r.Start(v))); a = []
        while not r.IsEnd(x): a.append(m.IndexToNode(x)); x = z.Value(r.NextVar(x))
        if a: out.append(a)
    return out, True


def park(C, i, q, sv, T, R):                              # on a light day the dispatcher empties one area, each stop into the cheapest place on another route, if that is cheaper
    Tt, s, e, l, D = local(C, i, sv, T); sc = lambda a: score(np.array(a), Tt, s, e, l, D, 40.); du = lambda a: score(np.array(a), Tt, s, e, l, D * 0, 0.); R = [list(a) for a in R]
    while len(R) > 1:
        tot = sum(map(sc, R)) + 150 * len(R); best = None
        for x in range(len(R)):
            Q = [list(a) for k, a in enumerate(R) if k != x]; ok = True
            for j in sorted(R[x], key=lambda j: l[j]):
                b = None
                for k, a in enumerate(Q):
                    if q[np.array(a) - 1].sum() + q[j - 1] > CAP: continue
                    s0 = sc(a)
                    for p in range(len(a) + 1):
                        y = a[:p] + [j] + a[p:]; v = sc(y) - s0
                        if b is None or v < b[0]: b = (v, k, y)
                if b is None: ok = False; break
                Q[b[1]] = b[2]
            if not ok: continue
            Q = [list(improve(np.array(a), Tt, s, e, l, D, 40.)) for a in Q]; c = sum(map(sc, Q)) + 150 * len(Q)
            if c < tot - 1e-6 and (best is None or c < best[0]) and max(map(du, Q)) <= 630: best = (c, Q)
        if best is None: break
        R = best[1]
    return [list(map(int, a)) for a in R]


@nb.njit(cache=True)
def leave(rt, T, sv, e, l):                               # departure that makes the planned shift cheapest without planned lateness beyond that of the earliest departure
    t0 = max(390., e[rt[0]] - T[0, rt[0]]); best = 1e18; bd = t0; la0 = -1.
    for dep in np.arange(t0, t0 + 300., 1.):
        t = dep; p = 0; la = 0.
        for j in rt: t = max(t + T[p, j], e[j]); la += max(0., t - l[j]); t += sv[j]; p = j
        d = t + T[p, 0] - dep
        if la0 < 0: la0 = la
        if la > la0 + 1e-6: break
        c = d + .5 * max(0., d - 480.)
        if c < best - 1e-6: best = c; bd = dep
    return bd


@nb.njit(cache=True)
def leg(d, t):
    if d <= 0: return 0.
    return d / (22 + 38 * (1 - np.exp(-d / 9))) * 60 * (1 + .45 * np.exp(-((t - 480) / 55) ** 2) + .55 * np.exp(-((t - 978) / 80) ** 2))


@nb.njit(cache=True)
def drive(rt, D, sv, e, l, dep, nz, brk):                 # one truck, one real day; returns paid minutes, km, late stops, late minutes, waiting; brk: unpaid half-hour break after 4.5 hours
    p = 0; t = dep; k = 0.; nl = 0; ml = 0.; w = 0.; b = 0.
    for j in rt:
        t += leg(D[p, j], t) * nz[j]; k += D[p, j]
        if t < e[j]: w += e[j] - t; t = e[j]
        if t > l[j] + 1e-9: nl += 1; ml += t - l[j]
        t += sv[j]; p = j
        if brk and b == 0. and t - dep > 270.: b = 30.; t += 30.
    t += leg(D[p, 0], t) * nz[0]; k += D[p, 0]; return t - dep - b, k, nl, ml, w


def realise(C, i, q, R, T, z, reps, seed, lab=None, brk=False, dayf=0., noise=1., base=None):   # T, z: the times that the plan was made with, margin included
    r = np.random.default_rng(seed); n = len(i); ix = np.r_[0, i + 1]; D = C.D[np.ix_(ix, ix)]; e = np.r_[0., C.tw[i, 0]]; l = np.r_[1e9, C.tw[i, 1]]; Z = np.zeros((reps, 7)); Tt = T[np.ix_(ix, ix)]; zz = np.r_[0., z]
    RR = [np.array(a) for a in R]; dep = [leave(a, Tt, zz, e, l) for a in RR]; m0 = C.base[i] * (.6 + .4 * q / C.q[i]) if base is None else base
    for x in range(reps):
        f = np.exp(dayf * r.normal() - dayf ** 2 / 2) if dayf else 1.
        sv = np.r_[0., m0 * np.exp(noise * r.normal(0, .3, n) - noise ** 2 * .045) * f]; nz = np.exp(noise * r.normal(0, .18, n + 1) - noise ** 2 * .0162) * f
        for a, d in zip(RR, dep):
            m, k, nl, ml, w = drive(a, D, sv, e, l, d, nz, brk); Z[x] += [m, k, nl, ml, max(0, m - OTAFTER), (m * WAGE + max(0, m - OTAFTER) * WAGE * (OT - 1)) / 60 + k * KM + TRUCK, w]
    fam = np.nan
    if lab is not None:                                   # share of stops served by the customer's usual driver, trucks matched to drivers as well as possible
        M = np.zeros((len(R), max(lab.max() + 1, len(R))));
        for a, rt in enumerate(R):
            for j in rt: M[a, lab[i[j - 1]]] += 1
        x, y = linear_sum_assignment(-M); fam = M[x, y].sum() / n
    f = max(5, len(R)); ld = max(q[np.array(a) - 1].sum() for a in R); z = Z.mean(0)
    return dict(minutes=z[0], km=z[1], late=z[2], latemin=z[3], ot=z[4], cost=z[5], wait=z[6], trucks=len(R), stops=n, fam=fam, over=int(ld > CAP), cost5=z[5] + TRUCK * (f - len(R)), cost5day=f * (TRUCK + 8 * WAGE) + KM * z[1] + z[4] * WAGE * OT / 60)


INFO = ["flat", "flatright", "rule", "average", "formula", "boost", "true"]


@functools.lru_cache(8)
def setup(seed, KT, days=60):
    C = City(seed); r = np.random.default_rng([seed, 77]); S, L = history(C, days, r); return C, {k: territories(C, k, seed) for k in KT}, {h: learn(C, S, L, h) for h in INFO}


def one_day(a):                                           # everything for one day of one city
    warnings.filterwarnings("ignore"); seed, d, its, KT, reps = a; C, terr, LN = setup(seed, KT); out = {}; P = {}; slow = C.D / 32 * 60
    r = np.random.default_rng([seed, 1000 + d]); i, q = C.orders(r); true = C.base[i] * (.6 + .4 * q / C.q[i])
    def ev(nm, R, T, z, ok=1, k=6): P[nm] = (R, z, T); out[nm] = dict(realise(C, i, q, R, T, z, reps, [seed, d, 9], terr[k][0]), ok=int(ok))
    def disp(h, z, T, ks, b=""):
        for k in ks: Q = plan_territory(C, i, q, z, T, terr[k]); ev(f"terr{k}{b}|{h}", Q, T, z, k=k); ev(f"park{k}{b}|{h}", park(C, i, q, z, T, Q), T, z, k=k)
        if 6 in ks: ev(f"hand6{b}|{h}", handover(C, i, q, z, T, P[f"park6{b}|{h}"][0]), T, z)
    def sol(h, z, T, b=""): R, ok = plan_solver(C, i, q, z, T, its); ev(f"solver{b}|{h}", R, T, z, ok)
    for h in INFO:
        sv, T = LN[h]; z = sv(i, q); out[f"mae|{h}"] = dict(mae=float(abs(z - true).mean()), bias=float((z - true).mean()))
        disp(h, z, T, KT if h == "average" else (5, 6)); sol(h, z, T)
        if h in ("rule", "average"): disp(h, z, slow, (6,), "@32"); sol(h, z, slow, "@32")
        for bf in (1.15, 1.3):
            b = f"+{round(100 * (bf - 1))}%"
            if h in ("rule", "average", "formula", "boost"): sol(h, z * bf, T * bf, b); disp(h, z * bf, T * bf, (5, 6), b)
        if h == "average":
            ev("terrplain5|average", plan_territory(C, i, q, z, T, terr[5], polish=False), T, z, k=5); ev("terrsolver5|average", plan_territory(C, i, q, z, T, terr[5], True), T, z, k=5)
            sol(h, z * 1.15, T, "+stops"); sol(h, z, T * 1.15, "+driving"); R, ok = plan_ortools(C, i, q, z, T, 4)
            if ok: ev("ortools|average", R, T, z)
    return out, (seed, d, {k: (R, np.asarray(z), None) for k, (R, z, T) in P.items() if k.split("|")[1] in ("average", "rule", "flat", "true")})


def redrive(a):                                           # the same plans on harder days
    (seed, d, P), KT, reps = a; C, terr, LN = setup(seed, KT); r = np.random.default_rng([seed, 1000 + d]); i, q = C.orders(r); out = {}
    for nm, kw in dict(base={}, breaks=dict(brk=True), day10=dict(dayf=.10), day15=dict(dayf=.15), quiet=dict(noise=0.)).items():
        for k in ("terr5|average", "park6|average", "park6+15%|average", "hand6|average", "hand6+15%|average", "solver|average", "solver+15%|average", "solver|true"):
            T = LN[k.split("|")[1]][1] * (1.15 if "+15%" in k else 1.); out[f"{nm}|{k}"] = realise(C, i, q, P[k][0], T, P[k][1], reps if nm != "quiet" else 1, [seed, d, 11], **kw)
    return out


def summary(o):
    keys = sorted({k for x in o for k in x}); res = {}
    for k in keys:
        rows = [x[k] for x in o if k in x]; res[k] = {m: float(np.mean([y[m] for y in rows])) for m in rows[0]}; res[k]["days"] = len(rows)
        if "cost" in rows[0]:
            n = sum(y["stops"] for y in rows); res[k]["ontime"] = 1 - sum(y["late"] for y in rows) / n; res[k]["cost_stop"] = sum(y["cost"] for y in rows) / n; res[k]["km_stop"] = sum(y["km"] for y in rows) / n
    return res


if __name__ == "__main__":
    t = time.time(); test = sys.argv[1:] == ["test"]; seeds, days, its, reps = ((1,), 4, 500, 10) if test else ((1, 2, 3, 4), 18, ITS, 40); KT = (4, 5, 6, 7)
    jobs = [(s, d, its, KT, reps) for s in seeds for d in range(days)]
    from ckpt import Keep; kp = Keep("test.keep" if test else "routing.keep")
    with Pool(1 if test else 2) as p: o = kp.run(p, one_day, jobs); pl = [x[1] for x in o]; o = [x[0] for x in o]; h = p.map(redrive, [(x, KT, 100) for x in pl], chunksize=1)
    R = summary(o); R["_meta"] = dict(seeds=len(seeds), days=len(jobs), reps=reps, its=its, KT=KT); keep = ("cost", "late", "stops", "km", "trucks", "cost5", "cost5day", "wait")
    f = "test" if test else "results_V3"; json.dump(dict(summary=R, harder=summary(h), daily=[{k: {m: v[m] for m in keep if m in v} for k, v in x.items()} for x in o]), open(f + ".json", "w")); pickle.dump(pl, open("plans.pkl", "wb"))
    for k, v in list(R.items()) + list(summary(h).items()):
        if "cost" in v: print(f"{k:28s}", f"c/s={v['cost_stop']:.2f} late={100 * (1 - v['ontime']):.2f}%", " ".join(f"{m}={v[m]:.2f}" for m in ("km", "minutes", "wait", "ot", "trucks", "fam", "over")), v.get("ok"))
    print({k: v for k, v in R.items() if k.startswith("mae")}, time.time() - t)
