"""Field surrogate (Chmltech Online Journal, Vol. 106, Issue 25): POD of the solved velocity on the vertical plane midway
between baffles (radial and axial components, as fractions of the tip speed, 32 x 32 grid fixed in tank coordinates),
with a Gaussian process for each retained mode coefficient. Trained on the 32 Sobol cases; tested on the held-out set
and the extrapolation cases. Baselines: the mean training field, and the field of the nearest training case (in scaled
inputs). Error measure: relative L2 error over the plane, ||u_pred - u_cfd|| / ||u_cfd||.
Writes pod.json (energies, errors, and the fields for the figure). Usage: python3 pod.py"""
import json, os
import numpy as np
import surrogates as S

HERE = os.path.dirname(os.path.abspath(__file__))
ENERGY = 0.99


def vec(r):
    p = r["plane"]; return np.concatenate([np.ravel(p["ur"]), np.ravel(p["uz"])])


def main():
    D = json.load(open(os.path.join(HERE, "design.json"))); seq = [c["id"] for c in D["cases"] if c["set"] == "train"]
    rows = {r["id"]: r for r in S.load()}
    tr = [rows[i] for i in seq if i in rows]
    others = [r for r in rows.values() if r["set"] in ("test", "anchor", "extrap")]
    Xtr = np.array([[r["angle"], r["d_t"], r["c_t"]] for r in tr]); Ytr = np.array([vec(r) for r in tr])
    mean = Ytr.mean(0); A = Ytr - mean
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    en = np.cumsum(s ** 2) / np.sum(s ** 2); r = int(np.searchsorted(en, ENERGY) + 1)
    coef = A @ Vt[:r].T
    gps = [S.GP().fit(Xtr, coef[:, k]) for k in range(r)]

    def predict(x):
        c = np.array([g.predict(x[None])[0] for g in gps]); return mean + c @ Vt[:r]

    def rel(a, b): return float(np.linalg.norm(a - b) / np.linalg.norm(b))
    Xs = S.scale(Xtr); res = []
    for o in others:
        x = np.array([o["angle"], o["d_t"], o["c_t"]]); y = vec(o)
        pred = predict(x); near = Ytr[int(np.argmin(np.linalg.norm(Xs - S.scale(x[None]), axis=1)))]
        proj = mean + ((y - mean) @ Vt[:r].T) @ Vt[:r]          # best the r modes can do (projection error)
        res.append(dict(id=o["id"], set=o["set"], pod_gp=rel(pred, y), mean_field=rel(mean, y), nearest=rel(near, y), projection=rel(proj, y)))
    # leave-one-out on the training set for the POD-GP (basis rebuilt each time)
    loo = []
    for i in range(len(tr)):
        m = np.ones(len(tr), bool); m[i] = False
        mu = Ytr[m].mean(0); _, s2, V2 = np.linalg.svd(Ytr[m] - mu, full_matrices=False)
        e2 = np.cumsum(s2 ** 2) / np.sum(s2 ** 2); r2 = int(np.searchsorted(e2, ENERGY) + 1)
        c2 = (Ytr[m] - mu) @ V2[:r2].T
        g2 = [S.GP(restarts=2).fit(Xtr[m], c2[:, k]) for k in range(r2)]
        p = mu + np.array([g.predict(Xtr[i:i + 1])[0] for g in g2]) @ V2[:r2]
        loo.append(rel(p, Ytr[i]))
    n = 32
    def grid(v): return np.round(v[:n * n].reshape(n, n), 4).tolist(), np.round(v[n * n:].reshape(n, n), 4).tolist()
    show = {}
    for key in ("test", "extrap"):
        cand = [o for o in res if o["set"] == key]
        if not cand: continue
        pick = sorted(cand, key=lambda d: d["pod_gp"])[len(cand) // 2] if key == "test" else max(cand, key=lambda d: d["pod_gp"])
        o = rows[pick["id"]]; x = np.array([o["angle"], o["d_t"], o["c_t"]]); y = vec(o); p = predict(x)
        show[key] = dict(id=o["id"], angle=o["angle"], d_t=o["d_t"], c_t=o["c_t"], cfd=grid(y), pred=grid(p), err=pick["pod_gp"])
    out = dict(n_train=len(tr), modes=r, energy=en[:12].tolist(), singular=s[:12].tolist(), loo=dict(median=float(np.median(loo)), max=float(np.max(loo)), values=loo),
               tests=res, show=show, grid=dict(r=tr[0]["plane"]["r"], z=tr[0]["plane"]["z"]),
               modes_fields=[grid(Vt[k] * s[k] / np.sqrt(len(tr))) for k in range(min(3, r))], mean_field=grid(mean))
    json.dump(out, open(os.path.join(HERE, "pod.json"), "w"))
    print("modes", r, "energy", [round(e, 4) for e in en[:8]], "LOO median", round(np.median(loo), 3))
    for t in res: print(t)


if __name__ == "__main__":
    main()
