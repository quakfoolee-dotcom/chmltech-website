"""Extra tests for paper B3 (V3): where lateness falls, how many days of records are enough, and stop times that depend more on the size of the order.
Run after routing_V3.py: python3 extra_V3.py. Writes extra_V3.json."""
import numpy as np, json, warnings; warnings.filterwarnings("ignore")
from routing_V3 import *


def along(seed):                                          # lateness by position in the route and by closing time, solver plans, 18 days of one city
    C, terr, LN = setup(seed, (4, 5, 6, 7)); o = {}; PL = {(s, d): P for s, d, P in pickle.load(open("plans.pkl", "rb"))}
    for nm, k, bf in (("flat", "solver|flat", 1.), ("average", "solver|average", 1.), ("padded", "solver+15%|average", 1.15)):
        A = np.zeros((25, 3)); W = np.zeros((2, 25, 2)); T0 = LN[k.split("|")[1]][1] * bf
        for d in range(18):
            r = np.random.default_rng([seed, 1000 + d]); i, q = C.orders(r); R, z, _ = PL[seed, d][k]; ix = np.r_[0, i + 1]; T = T0[np.ix_(ix, ix)]; D = C.D[np.ix_(ix, ix)]; e = np.r_[0., C.tw[i, 0]]; l = np.r_[1e9, C.tw[i, 1]]; zz = np.r_[0., z]; r = np.random.default_rng([seed, d, 9])
            for x in range(30):
                s = np.r_[0., C.service(i, q, r)]; nz = np.exp(r.normal(0, .18, len(i) + 1) - .0162)
                for a in R:
                    t = pt = leave(np.array(a), T, zz, e, l); p = 0
                    for n, j in enumerate(a): t += leg(D[p, j], t) * nz[j]; pt += T[p, j]; t = max(t, e[j]); pt = max(pt, e[j]); la = t > l[j] + 1e-9; A[n] += [1, la, t - pt]; W[int(l[j] <= 690), n] += [1, la]; t += s[j]; pt += zz[j]; p = j
        o[nm] = (A, W)
    return o


def records(a):                                           # averages from a shorter or longer history
    seed, days, hist = a; C = City(seed); S, L = history(C, days, np.random.default_rng([seed, 77, hist])); sv, T = learn(C, S, L, "average"); o = []
    for d in range(6 * hist, 6 * hist + 6):
        r = np.random.default_rng([seed, 1000 + d]); i, q = C.orders(r); z = sv(i, q); R, ok = plan_solver(C, i, q, z, T, ITS); e = realise(C, i, q, R, T, z, 40, [seed, d, 9]); o.append([days, abs(z - C.base[i] * (.6 + .4 * q / C.q[i])).mean(), e["late"], e["stops"], e["cost"]])
    return o


SH, SP = .7, .6                                           # share of the stop time that follows the order's size; spread of order sizes (log scale)
class Big(City):
    def orders(s, r): i = np.where(r.random(s.n) < s.p)[0]; return i, np.minimum(120, np.maximum(1, np.rint(s.q[i] * np.exp(r.normal(0, SP, len(i)) - SP ** 2 / 2))))
    def mean(s, i, q): return s.base[i] * (1 - SH + SH * q / s.q[i])
    def service(s, i, q, r, size=None): return s.mean(i, q) * np.exp(r.normal(0, .3, np.shape(q)) - .045)


def big(a):
    seed, d = a; C = Big(seed); S, L = history(C, 60, np.random.default_rng([seed, 78])); r = np.random.default_rng([seed, 1000 + d]); i, q = C.orders(r); m = C.mean(i, q); o = {}
    for h in ("average", "formula", "boost"):
        sv, T = learn(C, S, L, h); z = sv(i, q)
        for b in (1., 1.15): R, ok = plan_solver(C, i, q, z * b, T * b, ITS); e = realise(C, i, q, R, T * b, z * b, 60, [seed, d, 9], base=m); o[f"{h}|{b}"] = [abs(z - m).mean(), e["late"], e["stops"], e["cost"]]
    return o


if __name__ == "__main__":
    from ckpt import Keep; kp = Keep("extra.keep")
    with Pool(2) as p: L = p.map(along, (1, 2, 3, 4)); B = kp.run(p, big, [(s, d) for s in (1, 2, 3, 4) for d in range(9)]); K = kp.run(p, records, [(s, n, h) for n in (5, 10, 20, 60, 120) for s in (1, 2, 3, 4) for h in range(3)])
    o = dict(along={}, closing={}, big={}, records={})
    for k in L[0]:
        A = sum(x[k][0] for x in L); W = sum(x[k][1] for x in L); o["along"][k] = [[float(A[n, 1] / A[n, 0]), float(A[n, 2] / A[n, 0]), int(A[n, 0])] for n in range(25) if A[n, 0] > 400]
        o["closing"][k] = dict(share_of_late=float(W[1, :, 1].sum() / W[:, :, 1].sum()), share_of_stops=float(W[1, :, 0].sum() / W[:, :, 0].sum()), early=[float(W[1, a:b, 1].sum() / W[1, a:b, 0].sum()) for a, b in ((0, 5), (5, 10), (10, 25))], other=float(W[0, :, 1].sum() / W[0, :, 0].sum()))
    for k in B[0]: x = np.array([b[k] for b in B]); o["big"][k] = dict(mae=x[:, 0].mean(), late=x[:, 1].sum() / x[:, 2].sum(), cost=x[:, 3].sum() / x[:, 2].sum(), byday=(x[:, 1] / x[:, 2]).tolist())
    x = np.array([r for a in K for r in a])
    for n in (5, 10, 20, 60, 120): y = x[x[:, 0] == n]; o["records"][n] = dict(mae=y[:, 1].mean(), late=y[:, 2].sum() / y[:, 3].sum(), cost=y[:, 4].sum() / y[:, 3].sum(), se=float((y[:, 2] / y[:, 3]).std(ddof=1) / len(y) ** .5), days=len(y))
    json.dump(o, open("extra_V3.json", "w")); print(o["closing"], {k: (v["mae"], v["late"], v["cost"]) for k, v in o["big"].items()}, [(k, [(n + 1, round(100 * a[0], 1), round(a[1], 1)) for n, a in enumerate(v)]) for k, v in o["along"].items()])
