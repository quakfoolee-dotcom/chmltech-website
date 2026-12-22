"""Soft sensors when lab samples are few (Chmltech Online Journal, Vol. 106, Issue 44; paper A4). V1, Dec 15 2026.

Question: a plant measures a composition in the lab once a shift. How many lab results does a soft sensor (a model that
estimates the composition from the flows, temperatures and pressures already logged) need before it beats acting on the last
lab result, and how should it be kept right as the plant drifts?

Plant: the Tennessee Eastman process (Downs & Vogel, 1993) under the decentralized closed-loop control of the Braatz group,
compiled from Fortran (tesim_src/, see BUILD below), with feed-composition random variation (IDV 8) on throughout, a slow loss
of catalyst activity added by Chmltech, and, in the drift test, a slowly drifting instrument.
Target ("lab result"): XMEAS(35), the share of product G in the purge gas (mol%), i.e. product vented with the purge.
Inputs: the 22 continuous measurements and 11 valve positions, averaged over the last hour.

Methods
  LAB     act on the last lab result received (lab turnaround 2 h)
  PLS     partial least squares on the hourly-averaged inputs (components by 5-fold CV)
  GBM     gradient-boosted trees (scikit-learn HistGradientBoostingRegressor)
  MLP     small neural network (one hidden layer of 16 units)
  +bias   any model, corrected after each lab result by an exponentially weighted mean of its recent errors
Recalibration (drift test): none / bias update / weekly moving-window retrain / CUSUM-triggered retrain (on the last 90 lab results).

Upsets: one-day steps in the inert content of a feed (IDV 2), two in the history and three in the test.
Scoring: root-mean-square error against the analyzer value over the test period, and, for each upset, the hours from when the
true 1-hour average passes the training 95th percentile to when each method's estimate does ("detection delay").

BUILD (once):  cd tesim_src && python3 -m numpy.f2py -c temain_mod.f teprob.f -m tesim only: temain   (needs gfortran, meson)
Usage: python3 softsensor_V1.py [--quick]      writes results_V1.json
Changelog
  V1 (Dec 15 2026): first issue.
"""
import json, os, sys, time
import numpy as np
from sklearn.cross_decomposition import PLSRegression
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.compose import TransformedTargetRegressor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tesim_src"))
import tesim

PER_H = 20                      # simulator records every 3 minutes
PER_D = 24 * PER_H
TARGET = 34                     # XMEAS(35), purge G, zero-based column
INPUTS = list(range(22)) + list(range(41, 52))   # XMEAS 1-22 and XMV 1-11
NAMES = [f"XMEAS{i + 1}" for i in range(22)] + [f"XMV{i + 1}" for i in range(11)]
HIST_D, TEST_D = 120, 60        # history available for training, then the test period
LAB_EVERY_H, LAB_DELAY_H = 8, 2
DECAY = 0.03 / ((HIST_D + TEST_D) * 24)   # 3% loss of catalyst activity over the 180 days
SEED_POOL = [1431655765.0, 4243534565.0, 7854912354.0, 3456432354.0, 1731738903.0, 4346024432.0, 5784921734.0,
             6678322168.0, 7984782901.0, 8934302332.0]   # simulator seeds; histories that end in a shutdown are skipped
N_HIST = 5
NS = [5, 10, 20, 45, 90, 180, 360]          # lab results used for training (the most recent N before the test)
SEED = 20261215
QUICK = "--quick" in sys.argv
if QUICK: N_HIST, NS = 2, [10, 45, 90]
CACHE = os.path.join(HERE, "cache_V1"); os.makedirs(CACHE, exist_ok=True)


def upset_days(seed):
    """Days on which a one-day upset starts (IDV 2, a step in the inert B content of feed stream 4):
    two during the history and three during the test, at least eight days apart."""
    r = np.random.default_rng(int(seed) % 2 ** 32)
    h = sorted(r.choice(np.arange(10, HIST_D - 10, 9), 2, replace=False))
    t = sorted(HIST_D + r.choice(np.arange(5, TEST_D - 5, 9), 3, replace=False))
    return [int(d) for d in h + t]


def history(seed):
    """180-day plant history for one simulator seed, cached; None if the simulated plant shut down."""
    f = os.path.join(CACHE, f"te_{int(seed)}_u.npz")
    if os.path.exists(f):
        z = np.load(f); return z["x"] if z["ok"] else None
    idv = ((8, 0, None),) + tuple((2, d, d + 1) for d in upset_days(seed))
    try: x = simulate(seed, HIST_D + TEST_D, idv=idv); ok = True
    except RuntimeError: x = np.zeros((1, 52)); ok = False
    np.savez_compressed(f, x=x.astype(np.float32), ok=ok)
    return x if ok else None


def histories():
    out, skipped = [], 0
    for sd in SEED_POOL:
        x = history(sd)
        if x is None: skipped += 1; continue
        out.append((x.astype(np.float64), upset_days(sd)))
        if len(out) == N_HIST: break
    return out, skipped


def simulate(seed, days, decay=DECAY, idv=((8, 0, None),)):
    nx = days * PER_D; idata = np.zeros((nx, 20), dtype=np.int32)
    for i, a, b in idv: idata[int(a * PER_D):(None if b is None else int(b * PER_D)), i - 1] = 1
    x = tesim.temain(nx * 180, nx, idata, 0, seed, decay)
    if np.any(np.all(np.abs(np.diff(x[:, :22], axis=0)) < 1e-12, axis=1)) or x[:, 6].max() >= 2999:
        raise RuntimeError("simulated plant shut down")
    return x


def features(x):
    X = x[:, INPUTS]; c = np.cumsum(np.r_[np.zeros((1, X.shape[1])), X], 0)
    F = (c[PER_H:] - c[:-PER_H]) / PER_H
    return np.r_[np.repeat(F[:1], PER_H - 1, 0), F]


def analyzer_lag(F, y, idx):
    """Analyzer dead time in records: the shift of y that the inputs explain best (checked on training data)."""
    best = (None, -1)
    for lag in range(0, 7):
        i = idx[idx + lag < len(y)]
        m = PLSRegression(8).fit(F[i], y[i + lag]); r = np.corrcoef(np.ravel(m.predict(F[i])), y[i + lag])[0, 1]
        if r > best[1]: best = (lag, r)
    return best[0]


def make_model(name, Xtr, ytr, rng):
    if name == "PLS":
        ks = [k for k in (1, 2, 3, 4, 6, 8, 10, 12) if k < min(len(ytr) - 1, Xtr.shape[1])]
        if len(ytr) >= 15:
            cv = KFold(5, shuffle=True, random_state=int(rng.integers(1e9)))
            err = [np.mean([np.mean((np.ravel(make_pipeline(StandardScaler(), PLSRegression(k)).fit(Xtr[a], ytr[a]).predict(Xtr[b])) - ytr[b]) ** 2)
                            for a, b in cv.split(Xtr)]) for k in ks]
            k = ks[int(np.argmin(err))]
        else:
            k = min(2, ks[-1])
        return make_pipeline(StandardScaler(), PLSRegression(k)).fit(Xtr, ytr)
    if name == "GBM":
        return HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, min_samples_leaf=max(3, min(20, len(ytr) // 10)),
                                             random_state=int(rng.integers(1e9))).fit(Xtr, ytr)
    if name == "MLP":
        return TransformedTargetRegressor(make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(16,), alpha=1.0, solver="lbfgs",
                                          max_iter=5000, random_state=int(rng.integers(1e9)))), transformer=StandardScaler()).fit(Xtr, ytr)
    raise ValueError(name)


def predict(m, X): return np.ravel(m.predict(X))


def lab_times(t0, t1, every_h=LAB_EVERY_H):
    return np.arange(t0, t1, every_h * PER_H)


def lab_hold(y, lag, t_lab, T, delay_h=LAB_DELAY_H):
    """Estimate at each record of T from the last lab result already received."""
    arr = t_lab + delay_h * PER_H; est = np.full(len(T), np.nan)
    j = np.searchsorted(arr, T, side="right") - 1; ok = j >= 0
    est[ok] = y[t_lab[j[ok]] + lag]
    return est


def bias_update(pred_T, T, pred_lab, ylab, t_lab, delay_h=LAB_DELAY_H, lam=0.3, start_bias=0.0):
    """Add an exponentially weighted mean of recent lab errors, each known only once the lab result arrives."""
    arr = t_lab + delay_h * PER_H; b = np.empty(len(t_lab)); cur = start_bias
    for i, e in enumerate(ylab - pred_lab): cur = (1 - lam) * cur + lam * e; b[i] = cur
    j = np.searchsorted(arr, T, side="right") - 1
    return pred_T + np.where(j >= 0, b[np.maximum(j, 0)], start_bias)


def rmse(a, b): return float(np.sqrt(np.nanmean((a - b) ** 2)))


def excursions(y_true, thr, min_len=PER_H // 2):
    """(start, end) of sustained excursions above thr (at least 30 minutes)."""
    above = y_true > thr; starts = []
    i = 0
    while i < len(above):
        if above[i]:
            j = i
            while j < len(above) and above[j]: j += 1
            if j - i >= min_len: starts.append((i, j))
            i = j
        else: i += 1
    return starts


def roll(v, k=PER_H):
    c = np.cumsum(np.r_[0.0, np.nan_to_num(v)]); r = (c[k:] - c[:-k]) / k
    return np.r_[np.full(k - 1, np.nan), r]


def upset_scores(est, truth, episodes, thr):
    """For each upset: hours from when the true 1-h average first passes thr until the estimate's 1-h average does
    (nan = never within the episode), and the error of the estimate during the episode."""
    out = []; e1, t1 = roll(est), roll(truth)
    for a, b in episodes:
        on = np.where(t1[a:b] > thr)[0]
        if not len(on): continue
        s0 = a + on[0]; hit = np.where(e1[s0:b] > thr)[0]
        out.append((hit[0] / PER_H if len(hit) else np.nan, rmse(est[a:b], truth[a:b])))
    return out


def detection_delays(est, starts, thr):
    """Hours from the start of each excursion until the estimate crosses thr while the excursion lasts (nan = not seen)."""
    d = []
    for a, b in starts:
        hit = np.where(est[a:b] > thr)[0]
        d.append(hit[0] / PER_H if len(hit) else np.nan)
    return d


def main():
    t0 = time.time(); rng = np.random.default_rng(SEED)
    out = dict(version="V1", target="XMEAS(35) purge G mol%", hist_days=HIST_D, test_days=TEST_D, lab_every_h=LAB_EVERY_H,
               lab_delay_h=LAB_DELAY_H, catalyst_loss_pct=3.0, ns=NS, learning={}, freq={}, upsets={}, drift={})
    curves = {f"{m}{b}": {n: [] for n in NS} for m in ("PLS", "GBM", "MLP") for b in ("", "+bias")}
    curves["LAB"] = {n: [] for n in NS}
    freq = {h: {k: [] for k in ("LAB", "PLS+bias")} for h in (4, 8, 24)}
    ups = {k: [] for k in ("LAB", "PLS", "PLS+bias", "GBM+bias")}; sd_list = []; lags = []
    H, skipped = histories(); out["histories_skipped_shutdown"] = skipped; out["histories"] = len(H)
    for si, (x, ud) in enumerate(H):
        F = features(x); y = x[:, TARGET]
        H0 = HIST_D * PER_D; T = np.arange(H0, len(y) - 10)
        lag = analyzer_lag(F, y, np.arange(PER_D, H0 - 10, 7)); lags.append(lag)
        truth = y[T + lag]; sd_list.append(float(truth.std()))
        t_hist = lab_times(PER_D, H0); t_test = lab_times(H0, len(y) - 10)
        thr = float(np.quantile(y[PER_D:H0], 0.95))
        episodes = [((d - HIST_D) * PER_D, (d - HIST_D + 2) * PER_D) for d in ud if d >= HIST_D]   # the upset day and the day after
        for n in NS:
            tl = t_hist[-n:]; Xtr, ytr = F[tl], y[tl + lag]
            lab = lab_hold(y, lag, np.r_[t_hist, t_test], T); curves["LAB"][n].append(rmse(lab, truth))
            for mname in ("PLS", "GBM", "MLP"):
                m = make_model(mname, Xtr, ytr, rng); p = predict(m, F[T])
                curves[mname][n].append(rmse(p, truth))
                pb = bias_update(p, T, predict(m, F[t_test]), y[t_test + lag], t_test)
                curves[mname + "+bias"][n].append(rmse(pb, truth))
                if n == 90:
                    if mname == "PLS":
                        ups["PLS"] += upset_scores(p, truth, episodes, thr); ups["PLS+bias"] += upset_scores(pb, truth, episodes, thr)
                        ups["LAB"] += upset_scores(lab, truth, episodes, thr)
                    if mname == "GBM": ups["GBM+bias"] += upset_scores(pb, truth, episodes, thr)
        # lab frequency: 30 days of history at each frequency
        for h in (4, 8, 24):
            th = lab_times(H0 - 30 * PER_D, H0, h); tt = lab_times(H0, len(y) - 10, h)
            freq[h]["LAB"].append(rmse(lab_hold(y, lag, np.r_[th, tt], T), truth))
            m = make_model("PLS", F[th], y[th + lag], rng); p = predict(m, F[T])
            freq[h]["PLS+bias"].append(rmse(bias_update(p, T, predict(m, F[tt]), y[tt + lag], tt), truth))
        if si == 0:
            m = make_model("PLS", F[t_hist[-90:]], y[t_hist[-90:] + lag], rng); p = predict(m, F[T])
            pb = bias_update(p, T, predict(m, F[t_test]), y[t_test + lag], t_test)
            w = slice(0, 7 * PER_D)
            out["example"] = dict(hours=(np.arange(len(T))[w] / PER_H).round(2).tolist(), truth=truth[w].round(3).tolist(),
                                  lab=lab_hold(y, lag, np.r_[t_hist, t_test], T)[w].round(3).tolist(), pls_bias=pb[w].round(3).tolist(),
                                  lab_t=[float((t - H0) / PER_H) for t in t_test if t - H0 < 7 * PER_D],
                                  lab_y=[float(y[t + lag]) for t in t_test if t - H0 < 7 * PER_D], thr=thr)
        print(f"history {si + 1}/{len(H)} lag {lag} sd {sd_list[-1]:.3f} "
              f"upsets {len(episodes)} LAB {curves['LAB'][90][-1]:.3f} PLS {curves['PLS'][90][-1]:.3f} PLS+b {curves['PLS+bias'][90][-1]:.3f} ({time.time() - t0:.0f} s)", flush=True)
    out["target_sd"] = float(np.mean(sd_list)); out["lags_records"] = lags
    out["learning"] = {k: {str(n): dict(mean=float(np.mean(v)), lo=float(np.min(v)), hi=float(np.max(v))) for n, v in c.items()} for k, c in curves.items()}
    out["freq"] = {str(h): {k: float(np.mean(v)) for k, v in d.items()} for h, d in freq.items()}
    out["upsets"] = {}
    for k, v in ups.items():
        dl = np.array([a for a, _ in v], float); er = np.array([b for _, b in v])
        out["upsets"][k] = dict(n=len(v), seen_share=float(np.mean(~np.isnan(dl))), median_delay_h=float(np.nanmedian(dl)) if np.any(~np.isnan(dl)) else None,
                                p90_delay_h=float(np.nanquantile(dl, 0.9)) if np.any(~np.isnan(dl)) else None, rmse_during=float(np.mean(er)))
    out["drift"] = drift_test(rng, H)
    json.dump(out, open(os.path.join(HERE, "results_V1.json"), "w"), indent=1)
    print(f"wrote results_V1.json ({time.time() - t0:.0f} s)")


def drift_test(rng, H):
    """An instrument used by the model drifts; compare recalibration rules over the 60 test days."""
    res = {"rules": {}, "timeline": {}}
    acc = {k: [] for k in ("LAB", "none", "bias", "window", "cusum")}; tl = {k: [] for k in acc}; nretrain = []
    for si, (x, ud) in enumerate(H):
        F0 = features(x); y = x[:, TARGET]
        H0 = HIST_D * PER_D; T = np.arange(H0, len(y) - 10)
        lag = analyzer_lag(F0, y, np.arange(PER_D, H0 - 10, 7))
        t_hist = lab_times(PER_D, H0)[-90:]; t_test = lab_times(H0, len(y) - 10)
        m0 = make_model("PLS", F0[t_hist], y[t_hist + lag], rng)
        if si == 0:   # choose the instrument: the input whose drift moves the estimate most per standard deviation
            base = predict(m0, F0[t_hist]); eff = []
            for j in range(len(INPUTS)):
                Fp = F0[t_hist].copy(); Fp[:, j] += F0[t_hist, j].std(); eff.append(abs(np.mean(predict(m0, Fp) - base)))
            jd = int(np.argmax(eff)); res["meter"] = NAMES[jd]
        # drift: from day 10 of the test, the instrument reads high, rising linearly to 3 training standard deviations by day 40
        F = F0.copy(); s = F0[t_hist, jd].std(); ramp = np.clip((np.arange(len(y)) - H0 - 10 * PER_D) / (30 * PER_D), 0, 1)
        F[:, jd] += 3 * s * ramp
        truth = y[T + lag]
        lab = lab_hold(y, lag, np.r_[t_hist, t_test], T)
        p0 = predict(m0, F[T])
        pb = bias_update(p0, T, predict(m0, F[t_test]), y[t_test + lag], t_test)
        # weekly moving-window retrain on the last 90 lab results (known by then), plus bias
        pw = p0.copy(); allt = np.r_[t_hist, t_test]
        for wk in range(TEST_D // 7 + 1):
            a = H0 + wk * 7 * PER_D; b = min(a + 7 * PER_D, len(y) - 10)
            if a >= b: break
            known = allt[allt + LAB_DELAY_H * PER_H <= a][-90:]
            m = make_model("PLS", F[known], y[known + lag], rng); sl = (T >= a) & (T < b); pw[sl] = predict(m, F[T[sl]])
        pwb = bias_update(pw, T, np.interp(t_test, T, pw), y[t_test + lag], t_test)
        # CUSUM on lab residuals of the bias-free model; on alarm, retrain on the last 30 lab results and reset
        pc = p0.copy(); m = m0; k_, h_ = 0.5, 5.0; sres = np.std(y[t_hist + lag] - predict(m0, F[t_hist])); cp = cn = 0.0; nr = 0
        for i, t in enumerate(t_test):
            r = (y[t + lag] - predict(m, F[t:t + 1])[0]) / sres
            cp = max(0, cp + r - k_); cn = max(0, cn - r - k_)
            if cp > h_ or cn > h_:
                avail = t + LAB_DELAY_H * PER_H; known = allt[allt <= t][-90:]
                m = make_model("PLS", F[known], y[known + lag], rng); nr += 1; cp = cn = 0.0
                sl = T >= avail; pc[sl] = predict(m, F[T[sl]])
        nretrain.append(nr)
        pcb = bias_update(pc, T, np.interp(t_test, T, pc), y[t_test + lag], t_test)
        for k, p in (("LAB", lab), ("none", p0), ("bias", pb), ("window", pwb), ("cusum", pcb)):
            acc[k].append(rmse(p, truth))
            tl[k].append([rmse(p[d * PER_D:(d + 1) * PER_D], truth[d * PER_D:(d + 1) * PER_D]) for d in range(TEST_D)])
        print(f"drift seed {si + 1}: " + " ".join(f"{k} {acc[k][-1]:.3f}" for k in acc), flush=True)
    res["rules"] = {k: float(np.mean(v)) for k, v in acc.items()}
    res["timeline"] = {k: np.mean(v, 0).round(4).tolist() for k, v in tl.items()}
    res["cusum_retrains_mean"] = float(np.mean(nretrain))
    return res


if __name__ == "__main__":
    main()
