"""Issue 61: turn out/*.json into results.json, and draw the example pictures into scenes.npz. python3 summarize.py [--scenes]"""
import json, sys, glob, numpy as np
from math import sqrt
ARMS = ["clean", "looks", "mech", "informed"]
def wilson(k, n, z=1.96): p = k / n; c = (p + z * z / 2 / n) / (1 + z * z / n); h = z * sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n); return c - h, c + h
def boot(M, N=4000, seed=0):                                       # networks and test scenes both redrawn: 95% interval of the mean
    r = np.random.default_rng(seed); M = np.asarray(M, float); s, n = M.shape; return [float(v) for v in np.quantile([M[np.ix_(r.integers(0, s, s), r.integers(0, n, n))].mean() for _ in range(N)], [.025, .975])]
def summary(d):
    o = {}
    for a in ARMS:
        M = np.array([d["H"][f"{a}_{s}"] for s in range(3)]); Q = np.array([d["Q"][f"{a}_{s}"] for s in range(3)]); e = np.linspace(0, 1, 11); b = np.digitize(Q.ravel(), e[1:-1]); y = M.ravel()
        hi = Q >= .9; o[a] = dict(m=float(M.mean()), seeds=M.mean(1).tolist(), ci=boot(M), conf=float(Q.mean()), sure=float(hi.mean()), sure_ok=float(M[hi].mean()) if hi.any() else None, bins=[[int((b == i).sum()), float(Q.ravel()[b == i].mean()) if (b == i).any() else None, float(y[b == i].mean()) if (b == i).any() else None] for i in range(10)])
    for k in ("rule", "perfect"): h = d["H"][k]; o[k] = dict(m=float(np.mean(h)), ci=list(wilson(sum(h), len(h))))
    return o
def main():
    from run import CONDS, NS
    from pickcell import LEVELS
    T = [json.load(open(f"out/test_{i}.json")) for i in range(len(CONDS))]; R = dict(cond=[], home=summary(T[0]), site=summary(T[-1]), n=dict(home=T[0]["n"], site=T[-1]["n"], shift=T[1]["n"])); full = []
    for i, d in enumerate(T):
        s = summary(d); k, l = CONDS[i]; lab = {"Same as training": "Tidy scene (no change)", "Site": "The site (all at once)"}.get(k) or (k + ": " + LEVELS[k][l]); R["cond"].append(dict(label=lab, group=k, first=i > 0 and (k != CONDS[i - 1][0]), n=d["n"], **{a: s[a]["m"] for a in ARMS + ["rule", "perfect"]}, seeds={a: s[a]["seeds"] for a in ARMS}))
    MV = json.load(open("out/moved.json")); W = json.load(open("out/where.json")); R["where"] = dict(off=W["off"], held=W["held"])
    for i, c in enumerate(R["cond"]): c["rule2"] = float(np.mean(MV[str(i)]["rule"])); c["perfect2"] = float(np.mean(MV[str(i)]["perfect"]))
    for w, i in (("home", 0), ("site", len(T) - 1)):
        for k, q in (("rule2", "rule"), ("perfect2", "perfect")): h = MV[str(i)][q]; R[w][k] = dict(m=float(np.mean(h)), ci=list(wilson(sum(h), len(h))))
    R["own"] = {}
    for a in ARMS: d = json.load(open(f"out/own_{a}.json")); R["own"][a] = dict(m=float(np.mean(list(d["H"].values()))), conf=float(np.mean(list(d["Q"].values()))))
    L = json.load(open("out/limited.json")); LM = {a: np.array([L["H"][f"{a}_{s}"] for s in range(3)], float) for a in ARMS}; R["limited"] = {a: float(M.mean()) for a, M in LM.items()}; R["slow"] = {k: {p: float(np.mean(v)) for p, v in L[k].items()} for k in L if k.startswith("slow")}
    r = np.random.default_rng(3); G = LM["mech"] - LM["looks"]; v = [G[np.ix_(r.integers(0, 3, 3), r.integers(0, 600, 600))].mean() for _ in range(4000)]; R["limited_gap"] = [float(G.mean()), *[float(q) for q in np.quantile(v, [.025, .975])]]
    A_, D_ = np.array([T[-1]["Q"][f"{a}_{s}"] for a in ("mech", "informed") for s in range(3)]), np.array([T[-1]["H"][f"{a}_{s}"] for a in ("mech", "informed") for s in range(3)]); hi, lo = A_[D_ == 1], np.sort(A_[D_ == 0]); R["auc"] = float((np.searchsorted(lo, hi) / len(lo)).mean())
    R["tidy_min"] = float(min(min(T[-1]["Q"][f"clean_{s}"]) for s in range(3)))
    print("own", R["own"]); print("limited", R["limited"], R["limited_gap"], "slow", R["slow"], "auc", R["auc"])
    P9 = np.array(MV[str([i for i, (k, l) in enumerate(CONDS) if k == "Camera knocked"][-1])]["rule"]); R["cam9_rule2"] = float(P9.mean())
    W2 = W["picks"]; from pickcell import A as PA, B as PB; R["place"] = {}
    for a in ARMS: X = np.concatenate([np.array(W2[f"{a}_{s}"]) for s in range(3)]); on = (abs(X[:, 1] - PA[1]) < .012) & (abs(X[:, 0] - PA[0]) < .035) & (abs(X[:, 2]) < .4); sh = (abs(X[:, 0] - PB[0]) < .012) & (abs(X[:, 1] - PB[1]) < .02) & (abs(X[:, 2]) > 1.17); R["place"][a] = [float(on.mean()), float(sh.mean())]
    print("place", R["place"])
    R["tune"] = {}; R["tune_ci"] = {}; R["tune_y"] = {}
    for a in ("clean", "scratch", "mech"):
        D = [json.load(open(f"out/tune_{a}_{s}.json")) for s in range(3)]; R["tune"][a] = {str(n): [float(np.mean(d["H"][str(n)])) for d in D] for n in NS}; R["tune_y"][a] = [float(np.mean(d["y"])) for d in D]
    P2 = [json.load(open(f"out/practice2_{s}.json"))["H"] for s in range(3)]; R["tune_ref"] = {k: [float(np.mean(d[k])) for d in P2] for k in ("clean_none", "mech_none", "clean_gentle", "mech_gentle", "rule", "perfect")}
    R["gain"] = {}; r = np.random.default_rng(2)                       # paired with the untouched network on the same 400 scenes; networks and scenes redrawn
    for a in ("clean", "mech"):
        for n in [str(n) for n in NS] + ["gentle"]:
            G = np.array([np.array(P2[s][a + "_gentle"] if n == "gentle" else json.load(open(f"out/tune_{a}_{s}.json"))["H"][n], float) - np.array(P2[s][a + "_none"], float) for s in range(3)]); v = [np.mean([G[j][r.integers(0, 400, 400)].mean() for j in r.integers(0, 3, 3)]) for _ in range(4000)]
            R["gain"][f"{a}_{n}"] = [float(G.mean()), *[float(q) for q in np.quantile(v, [.025, .975])]]
    print("ref", R["tune_ref"]); print("gain", {k: np.round(v, 3).tolist() for k, v in R["gain"].items()})
    H = T[-1]["H"]; r = np.random.default_rng(1); R["diff"] = {}
    for a, b in (("mech", "looks"), ("looks", "clean"), ("informed", "mech"), ("informed", "rule"), ("mech", "rule"), ("informed", "rule2"), ("mech", "rule2")):   # same scenes for both: paired
        A = np.array([H[f"{a}_{s}"] for s in range(3)], float); B = np.array([H[f"{b}_{s}"] for s in range(3)], float) if b[:4] != "rule" else np.array([H["rule"] if b == "rule" else MV[str(len(T) - 1)]["rule"]] * 3, float); n = A.shape[1]; v = []
        for _ in range(4000): j = r.integers(0, n, n); v.append(A[np.ix_(r.integers(0, 3, 3), j)].mean() - B[np.ix_(r.integers(0, 3, 3), j)].mean())
        R["diff"][f"{a}-{b}"] = [float(A.mean() - B.mean()), *[float(q) for q in np.quantile(v, [.025, .975])]]
    from pickcell import site, PX; r = np.random.default_rng([99, len(CONDS) - 1]); nn, mu = [], []        # draw the site scenes again (same seed) to split the result by difficulty
    for _ in range(T[-1]["n"]): c = site(r); r.normal(0, c.noise, (PX, PX)); nn.append(len(c.near)); mu.append(c.mu)
    nn, mu = np.array(nn), np.array(mu); P = {a: np.mean([H[f"{a}_{s}"] for s in range(3)], 0) for a in ARMS} | {k: np.array(H[k]) for k in ("rule", "perfect")} | {k + "2": np.array(MV[str(len(T) - 1)][k]) for k in ("rule", "perfect")}
    R["split"] = {nm: dict(n=int(m.sum()), **{k: float(v[m].mean()) for k, v in P.items()}) for nm, m in dict(alone=nn == 0, one=nn == 1, two=nn == 2, slippery=mu < .26, middling=(mu >= .26) & (mu < .33), grippy=mu >= .33, easy=(nn == 0) & (mu >= .26)).items()}
    for k, v in R["split"].items(): print(k, {a: round(b, 2) for a, b in v.items()})
    R["share_ok"] = {}
    for a in ARMS: R["share_ok"][a] = float(np.load(f"out/data_{a}.npz")["y"].mean())
    json.dump(R, open("results.json", "w"), indent=1)
    for c in R["cond"]: print(f"{c['label']:42s}", *[f"{c[k]*100:5.0f}" for k in ARMS + ["rule", "rule2", "perfect", "perfect2"]])
    for w in ("home", "site"):
        for a in ARMS: s = R[w][a]; print(w, a, round(s["m"], 3), "ci", np.round(s["ci"], 3), "seeds", np.round(s["seeds"], 2), "conf", round(s["conf"], 2), "sure", round(s["sure"], 2), "ok|sure", s["sure_ok"])
        print(w, {k: np.round([R[w][k]["m"], *R[w][k]["ci"]], 3).tolist() for k in ("rule", "rule2", "perfect", "perfect2")})
    print("tune", json.dumps(R["tune"])); print("tune_y", R["tune_y"]); print("diff", R["diff"]); print("share", R["share_ok"])
def scenes():
    from policy import Cell, clean, looks_mech, informed, site, choose, scores, norm, ANG, NA, mm; from run import get
    c = Cell(); out = {}
    for k, f in (("clean", clean), ("mech", looks_mech), ("informed", informed), ("site", site)): r = np.random.default_rng(5); out["im_" + k] = np.array([c.picture(f(r), r) for _ in range(5)])
    r = np.random.default_rng(12); s = clean(r); im = c.picture(s, r); p = get("clean", 0); x, y, a, q = choose(p, im); z = np.array(scores(p, norm(im))); u = (np.arange(21) - 10) * 2 * mm; M = np.zeros((41, 41))
    X = (np.arange(41) - 20) * .004                                # best score over angle at each place in the tray's own frame
    for k in range(NA):
        ca, sa = np.cos(ANG[k]), np.sin(ANG[k]); GX, GY = np.meshgrid(X, -X); uu, vv = GX * ca + GY * sa, GX * sa - GY * ca; j, i = np.round(uu / 2 / mm + 10).astype(int), np.round(vv / 2 / mm + 10).astype(int); ok = (abs(i - 10) <= 10) & (abs(j - 10) <= 10); v = np.zeros_like(M); v[ok] = 1 / (1 + np.exp(-z[k][i[ok], j[ok]])); M = np.maximum(M, v)
    np.savez_compressed("scenes.npz", ex_im=im, ex_score=M, ex_g=[x, y, a], **out); print("example", x, y, a, q, "held", c.grasp(s, x, y, a))
if __name__ == "__main__": scenes() if "--scenes" in sys.argv else main()
