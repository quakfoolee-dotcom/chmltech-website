"""Scores every forecast on the same 52 origins (weeks 212-263) of three stores, 1,000 products each. Needs the fc_*.npz files.
V2 (Dec 22 2026): slow smoothing and a plain average of two simple methods added."""
import numpy as np, json, sys
O = np.arange(186, 276); E0, E1 = 26, 78                 # origins 212..263 are scored; the 26 before them only set safety stocks in paper B2
ST = ("CA_1", "TX_2", "WI_3")
NAMES = dict(naive="Last week", snaive="Same week last year", ma4="4-week average", ma13="13-week average", ses="Exponential smoothing", sess="Smoothing + season", sba="Croston (SBA)", tsb="TSB", ses10="Slow smoothing", simple2="Smoothing + slow smoothing average",
             lgb="Gradient boosting", c2="Chronos-2", c2med="Chronos-2, median", two="Smoothing + Chronos-2 average", twol="Smoothing + boosting average", combo="Average of three")


def load(st):
    z = np.load(st + ".npz"); k = np.load(f"pick_{st}.npy"); y = z["y"][k]; F = dict(np.load(f"fc_simple_{st}.npz")); F["lgb"] = np.load(f"fc_lgb_{st}.npz")["mu"]
    for t in ("c2",): q = np.load(f"fc_{t}_{st}.npz"); F[t] = q["mu"]; F[t + "med"] = q["med"]
    F["simple2"] = (F["ses"] + F["ses10"]) / 2; F["combo"] = (F["ses"] + F["lgb"] + F["c2"]) / 3; F["two"] = (F["ses"] + F["c2"]) / 2; F["twol"] = (F["ses"] + F["lgb"]) / 2; return y, z["p"][k], z["first"][k], F, z["dept"][k], z["cat"][k]


def classes(y, first):                                    # Syntetos-Boylan classes and sales rank from the two years before the first scored origin
    h = y[:, 108:212]; a = np.full(len(y), 104.); a = np.minimum(104, 212 - first).astype(float); nz = (h > 0).sum(1); adi = a / np.maximum(nz, 1)
    cv = np.array([(x[x > 0].std() / x[x > 0].mean()) ** 2 if (x > 0).sum() > 1 else 9 for x in h]); c = np.where(adi < 1.32, np.where(cv < .49, 0, 1), np.where(cv < .49, 2, 3)); return c


CL = ["Smooth", "Erratic", "Intermittent", "Lumpy"]
if __name__ == "__main__":
    A = {}; res = {}
    for st in ST: A[st] = load(st)
    Y = np.concatenate([np.stack([A[s][0][:, o + 1:o + 14] for o in O[E0:E1]]) for s in ST], 1); H = {n: np.concatenate([A[s][3][n][E0:E1] for s in ST], 1) for n in NAMES}; cl = np.concatenate([classes(A[s][0], A[s][2]) for s in ST]); store = np.repeat(np.arange(3), 1000)
    val = np.concatenate([(A[s][0][:, 160:212] * A[s][1][:, 160:212]).sum(1) for s in ST]); od = np.zeros(3000, int)
    for s in range(3): i = np.where(store == s)[0]; v = val[i]; k = np.argsort(-v); c = np.cumsum(v[k]) / v.sum(); od[i[k]] = np.where(c <= .8, 0, np.where(c <= .95, 1, 2))
    sc = np.sqrt(np.concatenate([np.array([np.mean(np.diff(x[f:212]) ** 2) for x, f in zip(A[s][0], A[s][2])]) for s in ST]))
    def met(n, m, a=0, b=4, tot=False):
        y, f = Y[:, m, a:b], H[n][:, m, a:b]
        if tot: y, f = y.sum(2), f.sum(2)
        return float(np.abs(y - f).sum() / y.sum()), float((f - y).sum() / y.sum())
    al = np.ones(3000, bool); res["all"] = {n: dict(wape=met(n, al)[0], bias=met(n, al)[1], wape4=met(n, al, tot=True)[0], wape13=met(n, al, 0, 13, True)[0], bias13=met(n, al, 0, 13, True)[1], rmsse=float(np.mean(np.sqrt(((Y[:, :, :4] - H[n][:, :, :4]) ** 2).mean((0, 2))) / sc)), mdwin=None) for n in NAMES}
    e = {n: np.abs(Y[:, :, :4].sum(2) - H[n][:, :, :4].sum(2)) for n in NAMES}; w = Y[:, :, :4].sum(2)
    r = np.random.default_rng(0); B = [r.integers(0, 3000, 3000) for _ in range(1000)]; ei = {n: e[n].sum(0) for n in NAMES}; wi = w.sum(0)
    for n in NAMES: d = [(ei[n][b].sum() / ei["ses"][b].sum() - 1) for b in B]; res["all"][n]["vs_ses"] = [float(x) for x in np.percentile(d, [2.5, 50, 97.5])]; res["all"][n]["beats_ses"] = float((ei[n] < ei["ses"]).mean())
    res["class"] = {CL[c]: dict(n=int((cl == c).sum()), sales=float(wi[cl == c].sum() / wi.sum()), **{n: met(n, cl == c, tot=True)[0] for n in NAMES}, bias={n: met(n, cl == c, tot=True)[1] for n in NAMES}) for c in range(4)}
    res["abc"] = {k: dict(n=int((od == i).sum()), sales=float(wi[od == i].sum() / wi.sum()), **{n: met(n, od == i, tot=True)[0] for n in NAMES}) for i, k in enumerate("ABC")}
    res["store"] = {s: {n: met(n, store == i, tot=True)[0] for n in NAMES} for i, s in enumerate(ST)}
    res["origin"] = {n: (e[n].sum(1) / w.sum(1)).tolist() for n in NAMES}
    np.savez_compressed("score_items.npz", cl=cl, od=od, wi=wi, **{"e_" + n: ei[n] for n in NAMES}); json.dump(res, open("score_V2.json", "w"))
    for n in NAMES: a = res["all"][n]; print(f"{NAMES[n]:22s}", " ".join(f"{k}={a[k]:.3f}" for k in ("wape", "wape4", "wape13", "bias", "bias13", "rmsse", "beats_ses")), np.round(a["vs_ses"], 3), {c: round(res["class"][c][n], 3) for c in CL})
    print({c: (res["class"][c]["n"], round(res["class"][c]["sales"], 3)) for c in CL}, {c: (v["n"], round(v["sales"], 3)) for c, v in res["abc"].items()})
    # error left by chance alone if each product's true mean were known: mean absolute deviation of a Poisson count with the combined forecast as its mean
    from scipy.stats import poisson
    L = np.maximum(H["combo"][:, :, :4].sum(2), .05); res["floor"] = float((2 * L * poisson.pmf(np.floor(L), L)).sum() / L.sum()); json.dump(res, open("score_V2.json", "w")); print("floor", res["floor"])
