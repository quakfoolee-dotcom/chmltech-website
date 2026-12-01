"""All results of the surrogate paper (Chmltech Online Journal, Vol. 106, Issue 25) -> results.json.
Usage: python3 analyse.py"""
import json, math, os, sys, time
import numpy as np
from sklearn.model_selection import KFold
from sklearn.gaussian_process import GaussianProcessRegressor
import surrogates as S

HERE = os.path.dirname(os.path.abspath(__file__))
STIRRED = os.path.join(HERE, "stirred") if os.path.isdir(os.path.join(HERE, "stirred")) else os.path.normpath(os.path.join(HERE, "..", "stirred"))   # model zip: ./stirred
sys.path.insert(0, STIRRED)
import reactor as R   # noqa: E402

KINDS = ("GP", "RS", "NN", "BASE")
EXL = {"pbt_x01": "70° blades", "pbt_x02": "90° flat blades", "pbt_x03": "D/T = 0.55", "pbt_x04": "C/T = 0.15"}


def design():
    return json.load(open(os.path.join(HERE, "design.json")))


def dataset_summary(all_rows):
    ok = [r for r in all_rows if r["ok"]]; bad = [r for r in all_rows if not r["ok"]]
    cpu = np.array([r["cpu_s"] for r in all_rows]) / 60
    by = {}
    for r in all_rows: by.setdefault(r["set"], []).append(r["id"])
    return dict(n_run=len(all_rows), n_ok=len(ok),
                rejected=[dict(id=r["id"], set=r["set"], settled=r["settled"], zero=r["zero_iteration_solves"], iterations=r["iterations"], **monitor_stats(r)) for r in bad],
                settled_window=[dict(id=r["id"], set=r["set"], **monitor_stats(r)) for r in ok],
                by_set={k: len(v) for k, v in by.items()},
                cells=dict(min=int(min(r["cells"] for r in all_rows)), max=int(max(r["cells"] for r in all_rows))),
                cpu_min=dict(mean=float(cpu.mean()), min=float(cpu.min()), max=float(cpu.max()), total_h=float(cpu.sum() / 60)),
                iterations=dict(min=int(min(r["iterations"] for r in all_rows)), max=int(max(r["iterations"] for r in all_rows))),
                torque_balance_max_pct=float(100 * max(abs(r["Np_stat"] / r["Np"] - 1) for r in ok)),
                torque_balance_median_pct=float(100 * np.median([abs(r["Np_stat"] / r["Np"] - 1) for r in ok])),
                Np_range=[float(min(r["Np"] for r in ok if r["set"] in ("train", "test"))), float(max(r["Np"] for r in ok if r["set"] in ("train", "test")))],
                Nq_range=[float(min(r["Nq"] for r in ok if r["set"] in ("train", "test"))), float(max(r["Nq"] for r in ok if r["set"] in ("train", "test")))],
                yplus_median_range=[float(min(r["yplus_median"] for r in ok)), float(max(r["yplus_median"] for r in ok))])


def monitor_stats(r, window=1000, final=750):
    """Swing of the monitored quantities over the last `window` iterations (max - min over mean, %), and the largest
    deviation from the final value within the last `final` iterations (the stopping test's span), from monitor.json."""
    m = json.load(open(os.path.join(HERE, "cases", r["id"], "monitor.json")))
    last = m[-1]["it"]
    w = [e for e in m if e["it"] >= last - window]; f = [e for e in m if e["it"] >= last - final]
    sw = {k: float(100 * (max(e[k] for e in w) - min(e[k] for e in w)) / np.mean([e[k] for e in w])) for k in ("Np", "Np_stat", "Nq")}
    dev = {k: float(100 * max(abs(e[k] / m[-1][k] - 1) for e in f)) for k in ("Np", "Np_stat", "Nq")}
    # trend over the window: change from the first to the last sample, % (a drift shows as a trend close to the swing)
    tr = {k: float(100 * (w[-1][k] / w[0][k] - 1)) for k in ("Np", "Np_stat", "Nq")}
    return dict(swing=sw, trend=tr, final_dev=dev, last_it=int(last))


def anchor_check(rows):
    a = [r for r in rows if r["set"] == "anchor"]
    if not a: return None
    a = a[0]; i24 = json.load(open(os.path.join(STIRRED, "results.json")))
    c = [x for x in i24["mesh_study"]["runs"] if x["level"] == "Coarse"][0]
    return dict(Np=a["Np"], Nq=a["Nq"], Np_walls=a["Np_stat"], Np_issue24=c["Np"], Nq_issue24=c["Nq"], Np_walls_issue24=c["Np_walls"],
                cells=a["cells"], cells_issue24=c["cells"], iterations=a["iterations"], iterations_issue24=c["iterations"],
                cpu_min=a["cpu_s"] / 60)


def fit_predict(kind, target, Xtr, ytr, X):
    m = S.make(kind, target).fit(Xtr, ytr)
    return m.predict(X)


def cv(kind, target, X, y, k=8):
    p = np.zeros(len(y))
    for tr, te in KFold(k, shuffle=True, random_state=0).split(X):
        p[te] = fit_predict(kind, target, X[tr], y[tr], X[te])
    return S.metrics(y, p), p


def loo_gp(X, y):
    mu = np.zeros(len(y)); sd = np.zeros(len(y))
    for i in range(len(y)):
        m = np.ones(len(y), bool); m[i] = False
        g = S.GP(restarts=3).fit(X[m], y[m]); a, b = g.predict(X[i:i + 1], std=True); mu[i], sd[i] = a[0], b[0]
    z = (y - mu) / sd
    return dict(z=z.tolist(), cover1=float(np.mean(np.abs(z) <= 1)), cover2=float(np.mean(np.abs(z) <= 2)),
                rmse_pct=float(100 * np.sqrt(np.mean(((mu - y) / y) ** 2))), mu=mu.tolist(), sd=sd.tolist())


def main():
    all_rows = S.load(ok_only=False)
    rows = [r for r in all_rows if r["ok"]]
    D = design(); seq = [c["id"] for c in D["cases"] if c["set"] == "train"]
    by = {r["id"]: r for r in rows}
    train = [by[i] for i in seq if i in by]
    test = [r for r in rows if r["set"] == "test"]
    anchor = [r for r in rows if r["set"] == "anchor"]
    extrap = [r for r in rows if r["set"] == "extrap"]
    active = [r for r in rows if r["set"] == "active"]
    out = dict(dataset=dataset_summary(all_rows), anchor=anchor_check(rows), inputs=D["inputs"],
               cases=[{k: r[k] for k in ("id", "set", "angle", "d_t", "c_t", "Np", "Np_stat", "Nq", "Nq_5cm", "eps_ratio", "cells", "iterations", "cpu_s", "yplus_median", "torque_balance", "ok")} for r in all_rows])
    held = test + anchor
    res = {}
    for t in S.TARGETS:
        X, y = S.XY(train, t); Xh, yh = S.XY(held, t)
        T = dict(n_train=len(y), n_held=len(yh), held_ids=[r["id"] for r in held], held_cfd=list(map(float, yh)))
        for kind in KINDS:
            m = S.make(kind, t).fit(X, y)
            ph = m.predict(Xh)
            T[kind] = dict(cv=cv(kind, t, X, y)[0], held=S.metrics(yh, ph), held_pred=list(map(float, ph)))
        g = S.GP().fit(X, y); T["GP_lengthscales"] = g.lengthscales()
        # hyperparameter spread: the same GP fitted from 20 different optimizer seeds; fits whose log marginal likelihood is
        # within 0.5 of the best are treated as equally likely, and their held-out errors are reported as a range
        fits = []
        for seed in range(20):
            gs_ = S.GP(seed=seed).fit(X, y)
            fits.append(dict(seed=seed, lml=float(gs_.m.log_marginal_likelihood_value_), held_rmse_pct=S.metrics(yh, gs_.predict(Xh))["rmse_pct"],
                             kernel=str(gs_.m.kernel_)))
        best = max(f_["lml"] for f_ in fits); near = [f_ for f_ in fits if f_["lml"] >= best - 0.5]
        T["GP_hyper_spread"] = dict(best_lml=best, n_near=len(near), held_min=min(f_["held_rmse_pct"] for f_ in near),
                                    held_max=max(f_["held_rmse_pct"] for f_ in near), fits=fits)
        mu, sd = g.predict(Xh, std=True); z = (yh - mu) / sd
        T["GP_held_z"] = z.tolist(); T["GP_held_sd"] = sd.tolist()
        T["GP_held_cover"] = dict(c1=float(np.mean(np.abs(z) <= 1)), c2=float(np.mean(np.abs(z) <= 2)))
        T["GP_loo"] = loo_gp(X, y)
        # interior sd scale: GP sd over a dense interior grid, for comparison with the extrapolation cases
        grid = S.LO + np.random.default_rng(0).random((4000, 3)) * (S.HI - S.LO)
        T["GP_sd_interior"] = dict(median=float(np.median(g.predict(grid, std=True)[1])), p95=float(np.percentile(g.predict(grid, std=True)[1], 95)))
        ex = []
        for r in extrap:
            x = np.array([[r["angle"], r["d_t"], r["c_t"]]]); e = dict(id=r["id"], angle=r["angle"], d_t=r["d_t"], c_t=r["c_t"], truth=r[t])
            for kind in KINDS:
                p = float(S.make(kind, t).fit(X, y).predict(x)[0]); e[kind] = p; e[kind + "_err_pct"] = 100 * (p / r[t] - 1)
            a, b = g.predict(x, std=True); e["GP_sd"] = float(b[0]); e["GP_z"] = float((r[t] - a[0]) / b[0])
            e["label"] = EXL.get(r["id"], r["id"])
            ex.append(e)
        T["extrap"] = ex
        # learning curve on the held-out set (first n Sobol points)
        lc = []
        for n in (8, 12, 16, 20, 24, 28, 32):
            if n > len(train): break
            Xn, yn = X[:n], y[:n]; row = dict(n=n)
            for kind in ("GP", "RS", "NN"):
                if kind == "RS" and n < 12: continue
                row[kind] = S.metrics(yh, S.make(kind, t).fit(Xn, yn).predict(Xh))["rmse_pct"]
            lc.append(row)
        T["learning_curve"] = lc
        res[t] = T
    out["scalar"] = res
    # active learning versus the next 8 Sobol points, evaluated on cases neither used
    # Same rule as active.py: the settled cases among the first 16 (or 24) Sobol design points; rejected cases left out.
    first16 = [by[i] for i in seq[:16] if i in by]; first24 = [by[i] for i in seq[:24] if i in by]
    after24 = [by[i] for i in seq[24:32] if i in by]
    if len(active) >= 1 and len(seq) >= 32:
        evalset = held + after24
        al = {}
        for t in S.TARGETS:
            Xa, ya = S.XY(first16 + active, t); Xs, ys = S.XY(first24, t); Xe, ye = S.XY(evalset, t)
            ga, gs = S.GP().fit(Xa, ya), S.GP().fit(Xs, ys)
            pool = S.LO + np.random.default_rng(1).random((4000, 3)) * (S.HI - S.LO)
            al[t] = dict(n_active=len(active), active=S.metrics(ye, ga.predict(Xe)), sobol=S.metrics(ye, gs.predict(Xe)),
                         maxsd_active=float(ga.predict(pool, std=True)[1].max()), maxsd_sobol=float(gs.predict(pool, std=True)[1].max()),
                         meansd_active=float(ga.predict(pool, std=True)[1].mean()), meansd_sobol=float(gs.predict(pool, std=True)[1].mean()),
                         n_eval=len(ye), n_base=len(first16), n_sobol=len(first24), n_active_rejected=sum(1 for c in D["cases"] if c["set"] == "active") - len(active))
        # controls (red team M1): (i) the same kernel for both designs, fixed (no refit): the kernel fitted on the Sobol design,
        # and the kernel fitted on all settled training cases; (ii) equal size: the first n settled Sobol cases, n = 14 + active
        all_train = train
        for t in S.TARGETS:
            Xa, ya = S.XY(first16 + active, t); Xs, ys = S.XY(first24, t); Xe, ye = S.XY(evalset, t); Xh_, yh_ = S.XY(held, t)
            pool = S.LO + np.random.default_rng(1).random((4000, 3)) * (S.HI - S.LO)
            ks = S.GP().fit(Xs, ys).m.kernel_; kall = S.GP().fit(*S.XY(all_train, t)).m.kernel_
            fixed = {}
            for kname, k in (("sobol_kernel", ks), ("all_kernel", kall)):
                res_ = {}
                for dname, (Xd, yd) in (("active", (Xa, ya)), ("sobol", (Xs, ys))):
                    g = GaussianProcessRegressor(k, normalize_y=True, optimizer=None).fit(S.scale(Xd), yd)
                    pe = g.predict(S.scale(Xe)); sdp = g.predict(S.scale(pool), return_std=True)[1]
                    res_[dname] = dict(rmse_pct=S.metrics(ye, pe)["rmse_pct"], held_rmse_pct=S.metrics(yh_, g.predict(S.scale(Xh_)))["rmse_pct"],
                                       maxsd=float(sdp.max()), meansd=float(sdp.mean()), n=len(yd))
                fixed[kname] = dict(kernel=str(k), **res_)
            n_eq = len(first16) + len(active)
            first_eq = [by[i] for i in seq if i in by][:n_eq]
            Xq, yq = S.XY(first_eq, t)
            gq = S.GP().fit(Xq, yq); ga2 = S.GP().fit(Xa, ya)
            eq = dict(n=n_eq, sobol=dict(rmse_pct=S.metrics(ye, gq.predict(Xe))["rmse_pct"], held_rmse_pct=S.metrics(yh_, gq.predict(Xh_))["rmse_pct"],
                                         meansd=float(gq.predict(pool, std=True)[1].mean()), kernel=str(gq.m.kernel_)),
                      active=dict(rmse_pct=S.metrics(ye, ga2.predict(Xe))["rmse_pct"], held_rmse_pct=S.metrics(yh_, ga2.predict(Xh_))["rmse_pct"],
                                  meansd=float(ga2.predict(pool, std=True)[1].mean()), kernel=str(ga2.m.kernel_)),
                      eval_overlap=sorted(set(r["id"] for r in first_eq) & set(r["id"] for r in evalset)))
            al[t].update(fixed_kernel=fixed, equal_size=eq, kernel_active=str(S.GP().fit(Xa, ya).m.kernel_), kernel_sobol=str(ks))
        out["active"] = al
        out["active_points"] = [dict(id=r["id"], angle=r["angle"], d_t=r["d_t"], c_t=r["c_t"]) for r in active]
    # timing
    X, y = S.XY(train, "Np")
    t0 = time.perf_counter(); g = S.GP().fit(X, y); t_fit = time.perf_counter() - t0
    xs = S.LO + np.random.default_rng(2).random((100000, 3)) * (S.HI - S.LO)
    t0 = time.perf_counter(); g.predict(xs); t_batch = time.perf_counter() - t0
    t0 = time.perf_counter()
    for i in range(200): g.predict(xs[i:i + 1])
    t_one = (time.perf_counter() - t0) / 200
    out["timing"] = dict(gp_fit_s=t_fit, predict_100k_s=t_batch, predict_one_ms=1000 * t_one,
                         cfd_mean_min=out["dataset"]["cpu_min"]["mean"], speedup=out["dataset"]["cpu_min"]["mean"] * 60 / t_one)
    out["mesh_bias"] = mesh_bias()
    out["optimum"] = optimum(train + held, train)
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return out


def mesh_bias():
    i24 = json.load(open(os.path.join(STIRRED, "results.json")))
    ms = i24["mesh_study"]
    return ms


def optimum(rows_all, train):
    """Worked example: the post's base duty (the pitched blade turbine's flow at 84 rpm) at the least shaft power.
    Speed is chosen to deliver the flow: P = Np rho Q^3 / (Nq^3 D^4). (a) D fixed at 0.88 m: choose angle and C/T.
    (b) D/T free within the range. Searched on the GP means of Np and Nq trained on the settled Sobol cases (28 of 32)."""
    Q = R.POST_BASE["q"]
    gN, gQ = S.GP().fit(*S.XY(train, "Np")), S.GP().fit(*S.XY(train, "Nq"))
    n = 61
    a = np.linspace(S.LO[0], S.HI[0], n); dt = np.linspace(S.LO[1], S.HI[1], n); ct = np.linspace(S.LO[2], S.HI[2], n)
    out = {}
    t0 = time.perf_counter()
    for key, dts in (("fixed_D", np.array([0.88 / R.T])), ("free_D", dt)):
        A, B, C = np.meshgrid(a, dts, ct, indexing="ij"); X = np.stack([A.ravel(), B.ravel(), C.ravel()], 1)
        np_, nps = gN.predict(X, std=True); nq, nqs = gQ.predict(X, std=True)
        Dm = X[:, 1] * R.T
        P = np_ * R.RHO * Q ** 3 / (nq ** 3 * Dm ** 4); Nspd = Q / (nq * Dm ** 3)
        i = int(np.argmin(P))
        out[key] = dict(angle=float(X[i, 0]), d_t=float(X[i, 1]), c_t=float(X[i, 2]), D=float(Dm[i]), Np=float(np_[i]), Np_sd=float(nps[i]),
                        Nq=float(nq[i]), Nq_sd=float(nqs[i]), P_kW=float(P[i] / 1000), rpm=float(60 * Nspd[i]), n_eval=int(len(X)))
    out["search_s"] = time.perf_counter() - t0
    # reference: the Issue 24 geometry at the same duty, from the GP and from the anchor CFD
    xb = np.array([[45.0, 0.88 / R.T, 1 / 3]])
    npb, nqb = float(gN.predict(xb)[0]), float(gQ.predict(xb)[0])
    out["issue24_geometry"] = dict(Np=npb, Nq=nqb, P_kW=npb * R.RHO * Q ** 3 / (nqb ** 3 * 0.88 ** 4) / 1000, rpm=60 * Q / (nqb * 0.88 ** 3))
    out["Q_target"] = Q
    # CFD check of the optimum (set 'check', added by add_check.py), against the GP's prediction at the same point
    ck = [r for r in S.load(["check"], ok_only=False)]
    if ck:
        c = ck[0]; x = np.array([[c["angle"], c["d_t"], c["c_t"]]]); D = c["d_t"] * R.T
        mN, sN = gN.predict(x, std=True); mQ, sQ = gQ.predict(x, std=True)
        Pc = c["Np"] * R.RHO * Q ** 3 / (c["Nq"] ** 3 * D ** 4) / 1000; Pg = mN[0] * R.RHO * Q ** 3 / (mQ[0] ** 3 * D ** 4) / 1000
        out["check"] = dict(id=c["id"], ok=c["ok"], angle=c["angle"], d_t=c["d_t"], c_t=c["c_t"], Np_cfd=c["Np"], Nq_cfd=c["Nq"],
                            Np_gp=float(mN[0]), Nq_gp=float(mQ[0]), Np_sd=float(sN[0]), Nq_sd=float(sQ[0]),
                            Np_err_pct=100 * (mN[0] / c["Np"] - 1), Nq_err_pct=100 * (mQ[0] / c["Nq"] - 1),
                            P_kW_cfd=Pc, P_kW_gp=Pg, P_err_pct=100 * (Pg / Pc - 1), rpm_cfd=60 * Q / (c["Nq"] * D ** 3),
                            inside_band=bool(abs(c["Np"] - mN[0]) <= 2 * sN[0] and abs(c["Nq"] - mQ[0]) <= 2 * sQ[0]),
                            Np_walls_cfd=c["Np_stat"], torque_balance_pct=100 * (c["Np_stat"] / c["Np"] - 1),
                            P_kW_cfd_walls=c["Np_stat"] * R.RHO * Q ** 3 / (c["Nq"] ** 3 * D ** 4) / 1000)
        an = [r for r in rows_all if r["set"] == "anchor"]
        if an:
            a = an[0]; Da = a["d_t"] * R.T
            Pa = a["Np"] * R.RHO * Q ** 3 / (a["Nq"] ** 3 * Da ** 4) / 1000; Paw = a["Np_stat"] * R.RHO * Q ** 3 / (a["Nq"] ** 3 * Da ** 4) / 1000
            out["check"].update(P_kW_anchor=Pa, P_kW_anchor_walls=Paw, vs_anchor_pct=100 * (Pc / Pa - 1),
                                vs_anchor_walls_pct=100 * (out["check"]["P_kW_cfd_walls"] / Paw - 1))
    return out


if __name__ == "__main__":
    o = main()
    print(json.dumps({k: o[k] for k in ("dataset", "anchor", "timing", "optimum")}, indent=1, default=float))
    for t in S.TARGETS:
        print(t, {k: (o["scalar"][t][k]["cv"]["rmse_pct"], o["scalar"][t][k]["held"]["rmse_pct"]) for k in KINDS})
