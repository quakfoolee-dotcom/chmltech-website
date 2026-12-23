"""What is a better forecast worth in stock and lost sales? (paper B2, V2). Each forecast of paper B1 sets weekly orders for 3,000 products of three stores
over the same 52 weeks of real sales. Run: B1=<folder of paper B1's files> python3 inventory_V2.py  (about 6 minutes)
Order at the end of week o up to S = forecast of the next L+1 weeks + k x sigma. Delivery after L weeks. Unmet demand is lost.

V2 (Dec 22 2026), after an independent review: every forecast is run under every safety stock rule; two more rules (weeks of cover by demand class, and
the spread of past sales instead of past forecast errors); slow smoothing for long lead times; order lines counted; savings by store and half year; safety
factors tuned on one half year and scored on the other; errors refreshed only once a quarter."""
import sys, os, json, numpy as np, numba as nb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ.get("B1", "../b1")); os.chdir(os.environ.get("B1", "../b1"))
import importlib, glob
_m = importlib.import_module(sorted(os.path.basename(f)[:-3] for f in glob.glob("score_V*.py"))[-1]); load, ST, O = _m.load, _m.ST, _m.O
COST, HOLD, LOST = .70, .25, .30                          # unit cost as a share of price, holding cost a year, margin lost on a missed sale as a share of price
KS = np.arange(-1., 4.6, .1); A0, A1 = 26, 90             # origins used: weeks 212 to 275; weeks 225 to 276 are measured


@nb.njit(cache=True)
def sim(y, S, L, pack):                                   # S[t, i]: order-up-to level at the end of week 212 + t; returns stock (mean of 52 weeks), lost units and order lines per product and half year
    n = y.shape[0]; T = S.shape[0]; stock = np.zeros((n, 2)); lost = np.zeros((n, 2)); lines = np.zeros((n, 2))
    for i in range(n):
        pipe = np.zeros(L + 1); h = np.ceil(S[0, i])
        for t in range(T):
            q = S[t, i] - h - pipe.sum(); q = np.ceil(q / pack[i] - 1e-9) * pack[i] if q > 1e-9 else 0.
            pipe[L] += q; h += pipe[0]; pipe[:-1] = pipe[1:].copy(); pipe[L] = 0.
            w = 213 + t; d = y[i, w]; s = min(d, h)
            if w >= 225: a = 0 if w < 251 else 1; stock[i, a] += h - s / 2; lost[i, a] += d - s; lines[i, a] += q > 0
            h -= s
    return stock / 52, lost, lines


def totals(y, f, L):
    F = f[:, :, :L + 1].sum(2); A = np.full_like(F, np.nan)
    for j, o in enumerate(O):
        if o + L + 1 < 277: A[j] = y[:, o + 1:o + L + 2].sum(1)
    return F, A


def errors(F, A, L, every=1):                             # root mean square of the forecast's own misses known at each origin; every=13: refreshed once a quarter
    e2 = (A - F) ** 2; S = np.zeros_like(F)
    for j in range(26, len(O)): S[j] = np.sqrt(np.nanmean(e2[:j - L], 0)) if (j - 26) % every == 0 else S[j - 1]
    return S


def spread_sales(y, F, L):                                # standard deviation of the last 52 weeks' sales x root(L + 1)
    S = np.zeros_like(F)
    for j, o in enumerate(O): S[j] = y[:, o - 51:o + 1].std(1) * np.sqrt(L + 1)
    return S


def main():
    A = {s: load(s) for s in ST}; y = np.concatenate([A[s][0] for s in ST]); pr = np.concatenate([A[s][1][:, 225:277].mean(1) for s in ST]); m = y[:, 160:212].mean(1); one = np.ones(len(y)); store = np.repeat(np.arange(3), [len(A[s][0]) for s in ST]); dem = y[:, 225:277]
    F = {n: np.concatenate([A[s][3][n] for s in ST], 1).astype(float) for n in ("ma4", "ma13", "ses", "ses10", "sba", "lgb", "c2", "c2med", "two", "combo")}
    F["avgslow"] = (F["ses10"] + F["c2"] + F["lgb"]) / 3
    cl = np.load("score_items.npz")["cl"]; rank = np.argsort(-(y[:, 160:212].sum(1) * pr)); cum = np.cumsum((y[:, 160:212].sum(1) * pr)[rank]); abc = np.zeros(len(y), int); abc[rank] = np.digitize(cum / cum[-1], (.8, .95)); res = dict(sales=float((dem.sum(1) * pr).sum()), units=float(dem.sum()), store={}, tuned={})
    val = lambda r: (r[0] * (pr * COST)[:, None] * HOLD, r[1] * (pr * LOST)[:, None])       # holding cost and lost margin per product and half year
    raw = {}
    def go(name, f, L=2, rule="err", pack=one, blend=0., keep=False):
        T, Ac = totals(y, f, L); T = np.where(np.isnan(Ac), T, T + blend * (np.nan_to_num(Ac) - T)); sg = dict(err=lambda: errors(T, Ac, L), quarter=lambda: errors(T, Ac, L, 13), cover=lambda: T, sales=lambda: spread_sales(y, T, L))[rule](); c = []; fills = []
        G = []
        for k in KS: r = sim(y, np.maximum(T[A0:A1], 0) + k * sg[A0:A1], L, pack); h, l = val(r); G.append((h, l, r[2], r[0] * (pr * COST)[:, None], r[1]))
        G = [np.array([g[z] for g in G]) for z in range(5)]; tot = (G[0] + G[1]).sum((1, 2)); b = int(tot.argmin()); fill = 1 - G[4].sum((1, 2)) / dem.sum(); sk = G[3].sum((1, 2)); q = slice(26, 78)
        res[name] = dict(wape=float(np.nanmean(np.abs(Ac[q] - T[q])) / np.nanmean(Ac[q])), bias=float(np.nanmean(T[q] - Ac[q]) / np.nanmean(Ac[q])), f95=float(np.interp(.95, fill, sk)), f98=float(np.interp(.98, fill, sk)),
                         best=dict(k=float(KS[b]), fill=float(fill[b]), stock=float(sk[b]), cost=float(tot[b]), hold=float(G[0][b].sum()), lost=float(G[1][b].sum()), lines=float(G[2][b].sum())), curve=np.column_stack([sk, fill, tot, G[0].sum((1, 2)), G[1].sum((1, 2)), G[2].sum((1, 2))]).tolist())
        raw[name] = (G[0] + G[1])                         # safety factor x product x half year
        return res[name]
    for L in (2, 10):
        for n in F: go(f"{n}|err|L{L}", F[n], L)
        for n in ("ma13", "ses", "ses10"):
            go(f"{n}|cover|L{L}", F[n], L, "cover"); go(f"{n}|sales|L{L}", F[n], L, "sales")
    for n in ("ma13", "ses"): go(f"{n}|quarter|L2", F[n], 2, "quarter")
    pk, pk4 = np.maximum(1, np.round(2 * m)), np.maximum(1, np.round(4 * m))
    for n in ("ma13", "ses", "lgb", "c2", "combo"): go(f"{n}|err|L1", F[n], 1); go(f"{n}|pack2", F[n], 2, pack=pk); go(f"{n}|pack4", F[n], 2, pack=pk4)
    g = raw["ma13|cover|L2"].sum(2); res["cover_by"] = {nm: float(sum(g[:, lab == c].sum(1).min() for c in np.unique(lab))) for nm, lab in (("class", cl), ("abc", abc), ("both", cl * 3 + abc))}
    res["blend"] = {f"{b:.1f}": go(f"_blend{b:.1f}", F["ses"], blend=b) for b in np.arange(0, 1.01, .1)}
    for nm in ("ma13|cover|L2", "ma13|err|L2", "ses|cover|L2", "ses|err|L2", "lgb|err|L2", "c2|err|L2", "combo|err|L2", "ses10|err|L2"):
        g = raw[nm]; k = g.sum((1, 2)).argmin(); res["store"][nm] = [[float(g[k][store == s, h].sum()) for h in (0, 1)] for s in range(3)]                     # one factor for the whole firm, cost by store and half year
        res["tuned"][nm] = float(g[g[:, :, 0].sum(1).argmin()][:, 1].sum() + g[g[:, :, 1].sum(1).argmin()][:, 0].sum())                                           # factor from one half year, cost in the other
    c = raw["ma13|cover|L2"]; e = raw["ma13|err|L2"]; d = c[c.sum((1, 2)).argmin()].sum(1) - e[e.sum((1, 2)).argmin()].sum(1); s = np.sort(d)[::-1]; res["who"] = dict(top5=float(s[:150].sum() / d.sum()), better=float((d > 0).mean()))
    # stock and service by demand pattern when both rules fill 98%, and the middle steady product
    det = {}
    for nm, rule in (("cover", "cover"), ("err", "err")):
        cv = np.array(res[f"ma13|{rule}|L2"]["curve"]); k = np.interp(.98, cv[:, 1], KS); T, Ac = totals(y, F["ma13"], 2); sg = T if rule == "cover" else errors(T, Ac, 2); st, lo, ln = sim(y, np.maximum(T[A0:A1], 0) + k * sg[A0:A1], 2, one); st, lo = st.sum(1), lo.sum(1); D = dem.sum(1); fr = 1 - lo / np.maximum(D, 1); det[nm] = dict(k=float(k), stock=float((st * pr * COST).sum()), below90=float((fr < .9).mean()), cls=[dict(n=int((cl == i).sum()), weeks=float(st[cl == i].sum() / (D[cl == i].sum() / 52)), fill=float(1 - lo[cl == i].sum() / D[cl == i].sum())) for i in range(4)]); det[nm]["w"] = st / np.maximum(D / 52, 1e-9)
    r = errors(*totals(y, F["ma13"], 2), 2)[26:78].mean(0) / np.maximum(totals(y, F["ma13"], 2)[0][26:78].mean(0), 1e-9); sm = np.where(cl == 0)[0]; qs = np.quantile(r[sm], (.25, .5, .75)); w = {k: det[k].pop("w") for k in det}; lo, hi = sm[r[sm] <= qs[0]], sm[r[sm] >= qs[2]]
    det["within"] = dict(steady={k: float(np.median(w[k][lo])) for k in w}, restless={k: float(np.median(w[k][hi])) for k in w}, r=[float(np.median(r[lo])), float(np.median(r[hi]))]); res["detail"] = det
    pk1 = np.maximum(1, np.round(m)); res["lines"] = {}                                                                 # cost with a charge for every order line, each rule at its own best safety factor and order multiple (none, 1, 2, 4 or 8 weeks' sales)
    for f in ("ma13", "ses", "combo"):
        for rule in ("cover", "err"):
            if f == "combo" and rule == "cover": continue
            C = []
            for z, p in ((0, one), (1, pk1), (2, pk), (4, pk4), (8, np.maximum(1, np.round(8 * m)))): c = np.array(go("_x", F[f], 2, rule, p)["curve"]); C.append(np.column_stack([c[:, 2], c[:, 5]]))
            res["lines"][f"{f}|{rule}"] = {}
            for c in (0, .5, 1, 2, 4): t = [(x[:, 0] + c * x[:, 1]) for x in C]; j = int(np.argmin([x.min() for x in t])); i = int(t[j].argmin()); res["lines"][f"{f}|{rule}"][str(c)] = dict(cost=float(t[j][i]), lines=float(C[j][i, 1]), pack=(0, 1, 2, 4, 8)[j])
    for k in [k for k in res if k.startswith("_")]: del res[k]
    return res


if __name__ == "__main__":
    import time; t = time.time(); R = main(); json.dump(R, open(os.path.join(HERE, "results_V2.json"), "w")); print("sales US$k", R["sales"] / 1e3)
    for k, v in R.items():
        if isinstance(v, dict) and "best" in v: print(f"{k:18s} wape {v['wape']:.3f} bias {v['bias']:+.3f} stock@98 {v['f98'] / 1e3:6.1f}k best: k {v['best']['k']:.1f} fill {v['best']['fill']:.3f} cost {v['best']['cost'] / 1e3:.2f}k lines {v['best']['lines']:.0f}")
    for k in ("cover_by", "store", "tuned", "who", "detail", "lines"): print(k, R[k])
    print({b: (round(v["wape"], 3), round(v["best"]["cost"] / 1e3, 1)) for b, v in R["blend"].items()}, time.time() - t)
