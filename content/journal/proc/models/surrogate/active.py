"""One round of active learning (Chmltech Online Journal, Vol. 106, Issue 25).

Fit the Gaussian process for Np and for Nq on the first 16 Sobol cases (those that settled); from a pool of 4,096 candidate geometries (a
separate scrambled Sobol sequence, seed 99) pick 8 new cases one at a time where the larger of the two normalized
predictive standard deviations (sd / training spread) is greatest, then add the pick as if its prediction were observed
(the "kriging believer" rule, kernel held fixed) so the next pick goes elsewhere. The picks are appended to design.json
as the 'active' set (ids pbt_l01 to pbt_l08). The comparison is against the next 8 Sobol points (cases 17 to 24).
Usage: python3 active.py            (writes design.json and active.json; refuses to run twice)"""
import json, os
import numpy as np
from scipy.stats import qmc
from sklearn.gaussian_process import GaussianProcessRegressor
import surrogates as S

HERE = os.path.dirname(os.path.abspath(__file__))


def main(n_start=16, n_pick=8):
    design = json.load(open(os.path.join(HERE, "design.json")))
    if any(c["set"] == "active" for c in design["cases"]): raise SystemExit("active set already chosen")
    order = [c["id"] for c in design["cases"] if c["set"] == "train"][:n_start]
    done = {r["id"]: r for r in S.load(["train"], ok_only=False)}
    missing = [i for i in order if i not in done]
    if missing: raise SystemExit(f"not finished yet: {missing}")
    base = [done[i] for i in order if done[i]["ok"]]          # cases that did not settle are left out, as everywhere
    print(len(base), "of", n_start, "settled:", [i for i in order if not done[i]["ok"]], "rejected")
    pool = S.LO + qmc.Sobol(d=3, scramble=True, seed=99).random(4096) * (S.HI - S.LO)
    models = {}
    for t in S.TARGETS:
        X, y = S.XY(base, t)
        models[t] = dict(gp=S.GP().fit(X, y), X=list(map(list, X)), y=list(y), spread=float(np.std(y)))
    picks, trace = [], []
    for k in range(n_pick):
        score = np.zeros(len(pool)); sds = {}
        for t, m in models.items():
            mu, sd = m["gp"].predict(pool, std=True); sds[t] = sd
            score = np.maximum(score, sd / m["spread"])
        i = int(np.argmax(score)); x = pool[i]
        trace.append(dict(pick=k + 1, x=x.tolist(), score=float(score[i]), max_sd={t: float(sds[t].max()) for t in sds},
                          mean_sd={t: float(sds[t].mean()) for t in sds}))
        picks.append(x)
        for t, m in models.items():           # kriging believer, kernel fixed
            mu = float(m["gp"].predict(x[None])[0])
            m["X"].append(list(x)); m["y"].append(mu)
            g = GaussianProcessRegressor(m["gp"].m.kernel_, normalize_y=True, optimizer=None)
            g.fit(S.scale(np.array(m["X"])), np.array(m["y"]))
            m["gp"].m = g
        pool = np.delete(pool, i, axis=0)
    for k, x in enumerate(picks):
        design["cases"].append(dict(id=f"pbt_l{k + 1:02d}", set="active", angle=round(float(x[0]), 3),
                                    d_t=round(float(x[1]), 4), c_t=round(float(x[2]), 4)))
    json.dump(design, open(os.path.join(HERE, "design.json"), "w"), indent=1)
    json.dump(dict(start=order, trace=trace), open(os.path.join(HERE, "active.json"), "w"), indent=1)
    for t in trace: print(t)


if __name__ == "__main__":
    main()
