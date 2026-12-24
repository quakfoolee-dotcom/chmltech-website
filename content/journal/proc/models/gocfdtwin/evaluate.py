"""Run the twin and the baselines on the virtual-plant batches and score them against the CFD truth.
Library used by studies.py. Sensor model: thermocouple = true temperature at the probe point through a first-order
lag (TAU_PROBE) plus Gaussian noise (sd 0.1 K); jacket outlet = jacket temperature plus noise (sd 0.1 K); coolant
inlet 5.0 C (known); feed rate and stirrer speed known."""
import json
import numpy as np
import plant as PL, twin as TW, batches as BT

T_EVENT = 55.0                     # C: event line for scoring (the GO paper's what-if line), not an alarm setting
T_SCORE = 120.0                    # s: scoring starts here
NOISE = 0.1                        # K, sd of both temperature signals
MAIN_PROBE = (0.25, 0.50, 180)
_MODELS = {}


TWIN = dict(kind="ring2x1", exchange="phys")      # the twin's model (chosen on the development runs; see PREREGISTRATION.md)
FLOWS_TWIN = {"v100": {40: "v100_40rpm_50cP", 20: "v100_20rpm_200cP"}, "v10": {86: "v10_86rpm_50cP"}}


def _build(key, zoning):
    if zoning == "ring": return TW.build_native(key, TWIN["exchange"])
    if zoning.startswith("ring"):                       # ringCRxCZ: coarsened rings
        cr, cz = map(int, zoning[4:].split("x")); return TW.build_native(key, TWIN["exchange"], cr=cr, cz=cz)
    if zoning == "z1": return TW.build(key, "z1", transport="flux")
    return TW.build(key, zoning, transport=TWIN.get("zone_transport", "tracer"))


def models(zoning="ring", vessel="v100"):
    key = (zoning, vessel)
    if key not in _MODELS: _MODELS[key] = {r: _build(k, zoning) for r, k in FLOWS_TWIN[vessel].items()}
    return _MODELS[key]


def target(zoning="z24", vessel="v100"):
    key = ("target", zoning, vessel)
    if key not in _MODELS: _MODELS[key] = TW.build(FLOWS_TWIN[vessel][max(FLOWS_TWIN[vessel])], zoning, transport="flux")
    return _MODELS[key]


def load_truth(name):
    d = np.load(f"truth/{name}.npz"); spec = json.loads(str(d["spec"]))
    ts = d["ts"]; out = {c: ts[:, i] for i, c in enumerate(PL.TS_COLS)}
    out.update(probes_true=ts[:, 12:], probes=d["probes"], at=d["at"], amean=d["amean"], amax=d["amax"], spec=spec, name=name)
    t = out["t"]; F = np.zeros(len(t)); rpm = np.zeros(len(t))
    for sg in spec["segments"]:
        sel = (t >= sg["t0"] - 1e-9) & (t < sg["t1"] - 1e-9)
        F[sel] = sg["feed_rate"]; rpm[sel] = PL.load_flow(sg["flow"])["rpm"]
    rpm[-1] = rpm[-2]; out["F"] = F; out["rpm"] = rpm
    return out


def probe_index(tr, probe):
    P = tr["probes"]; d = np.abs(P - np.array(probe, float)).sum(axis=1); i = int(np.argmin(d)); assert d[i] < 1e-9, probe
    return i


def sensors(tr, probe=MAIN_PROBE, seed=0, drift=0.0, loss_t=None):
    """measured probe (lag + noise [+ drift K/s] [lost after loss_t]) and jacket outlet (noise)."""
    rng = np.random.default_rng(seed); t = tr["t"]
    x = tr["probes_true"][:, probe_index(tr, probe)]
    lag = np.empty_like(x); lag[0] = x[0]; a = np.exp(-np.diff(t) / TW.TAU_PROBE)
    for k in range(1, len(x)): lag[k] = a[k - 1] * lag[k - 1] + (1 - a[k - 1]) * x[k]
    yp = lag + rng.normal(0, NOISE, len(t)) + drift * t
    if loss_t is not None: yp = np.where(t >= loss_t, np.nan, yp)
    yj = tr["Tj"] + rng.normal(0, NOISE, len(t))
    return yp, yj


def run_twin(tr, *, zoning="ring2x1", probe=MAIN_PROBE, seed=0, update=True, q_T=0.05, tau=60.0, drift=0.0, loss_t=None,
             extra=(), switch_on_speed=True, fields_dt=None):
    """EKF (update=True) or the uncorrected compartment model (update=False, nominal parameters, no noise)."""
    Ms = models(zoning, tr["spec"]["vessel"])
    yp, yj = sensors(tr, probe, seed, drift, loss_t)
    ye = [sensors(tr, p, seed + 1000 * (e + 1))[0] for e, p in enumerate(extra)]
    t = tr["t"]; Tin = tr["Tin"]
    kw = {} if update else dict(q_T=0, q_m=0, q_u=0, q_c=0, m0=(1.0, 0), u0=(1.0, 0), c0=(1.0, 0))
    if update: kw["q_T"] = q_T
    T0 = yp[0] if update else tr["spec"]["T0"]
    tw = TW.Twin(Ms, probe=probe, tau=tau, T0=T0, Tj0=yj[0] if update else Tin[0], extra_probes=extra, **kw)
    if not switch_on_speed: tw.models = {max(Ms): Ms[max(Ms)]}
    fl = []; Zl = []; Zsl = []; Wc = {}; Mt = target("z24", tr["spec"]["vessel"]); Vagg = TW.agg_volumes(Mt["flow"]); own = []
    n = tw.n; te = []; rec = []; tcur = float(t[0])
    while True:
        k = min(int(np.searchsorted(t, tcur - 1e-9)), len(t) - 1)
        if update:
            y = np.r_[np.interp(tcur, t, yp), [np.interp(tcur, t, e) for e in ye], np.interp(tcur, t, yj)]
            if loss_t is not None and tcur >= loss_t: y[0] = np.nan
            tw.update(y)
        n = tw.n
        Wk = id(tw.M)
        if Wk not in Wc: Wc[Wk] = TW.overlap(Mt["zid"], Mt["n"], tw.M["zid"], n, Vagg)
        W = Wc[Wk]; Zt = W @ tw.x[:n]; i = int(np.argmax(Zt)); v = float(Zt[i])
        sd = float(np.sqrt(W[i] @ tw.P[:n, :n] @ W[i])); io, vo, so = tw.hottest()
        te.append(tcur); rec.append((v, sd, i, *tw.x[n + 2:], *np.sqrt(np.diag(tw.P)[n + 2:]),
                                     (tw.x[:n] * tw.M["V"]).sum() / tw.M["V"].sum()))
        Zl.append(Zt.copy()); Zsl.append(np.sqrt(np.einsum("ij,jk,ik->i", W, tw.P[:n, :n], W)))
        own.append((vo, so, io))
        if fields_dt and (not fl or tcur >= fl[-1][0] + fields_dt - 1e-6): fl.append((tcur, tw.x[:n].copy(), tw.M["key"]))
        tw.set_speed(tr["rpm"][k]); dt = tw.M["tau_lag"]
        if tcur + dt > t[-1] + 1e-9: break
        if update: tw.predict(dt, tr["F"][k], Tin[k])
        else: tw.propagate(dt, tr["F"][k], Tin[k])
        tcur += dt
    te = np.array(te); rec = np.array(rec)
    I = lambda col: np.interp(t, te, col)
    kk = np.clip(np.searchsorted(te, t, side="right") - 1, 0, len(te) - 1)
    hot = I(rec[:, 0]); hsd = I(rec[:, 1]); hz = rec[kk, 2].astype(int)
    par = np.stack([I(rec[:, 3 + j]) for j in range(3)], axis=1); psd = np.stack([I(rec[:, 6 + j]) for j in range(3)], axis=1)
    mean = I(rec[:, 9]); Zl = np.array(Zl); Zsl = np.array(Zsl); own = np.array(own)
    Za = np.array([np.interp(tr["at"], te, Zl[:, j]) for j in range(Mt["n"])]).T
    Zs = np.array([np.interp(tr["at"], te, Zsl[:, j]) for j in range(Mt["n"])]).T
    own_hot = I(own[:, 0]); own_sd = I(own[:, 1]); own_zone = own[kk, 2].astype(int)
    return dict(hot=hot, hot_sd=hsd, hot_zone=hz, par=par, par_sd=psd, Z=Za, Zsd=Zs, mean=mean, yp=yp, yj=yj, n=n,
                own_hot=own_hot, own_sd=own_sd, own_zone=own_zone, model=tw.M, fields=fl)


def truth_targets(tr, zoning="z24"):
    M = target(zoning, tr["spec"]["vessel"])
    Vagg = TW.agg_volumes(M["flow"])
    Zm, Zx = TW.truth_zones(M, tr["amean"], tr["amax"], Vagg)
    vmean = (Zm * M["V"]).sum(axis=1) / M["V"].sum()
    return dict(Zm=Zm, Zx=Zx, hot=Zm.max(axis=1), hot_zone=Zm.argmax(axis=1), vmean=vmean, M=M)


def at_agg(tr, series):
    """value at the 1-s sample nearest each aggregate time"""
    idx = np.clip(np.searchsorted(tr["t"], tr["at"]), 1, len(tr["t"]) - 1)
    idx = np.where(np.abs(tr["t"][idx - 1] - tr["at"]) < np.abs(tr["t"][idx] - tr["at"]), idx - 1, idx)
    return np.asarray(series)[idx]


def first_cross(t, x, line=T_EVENT):
    k = np.nonzero(x > line)[0]; return float(t[k[0]]) if len(k) else None


def score(tr, tt, est_hot, est_zone=None, est_sd=None):
    """est_hot at the 1-s times; scored at the aggregate times (t >= T_SCORE)."""
    at = tr["at"]; sel = at >= T_SCORE
    e = at_agg(tr, est_hot)[sel] - tt["hot"][sel]
    out = dict(rms=float(np.sqrt((e ** 2).mean())), bias=float(e.mean()), worst_under=float(-e.min()), max_abs=float(np.abs(e).max()),
               n=int(sel.sum()))
    if est_sd is not None:
        sd = at_agg(tr, est_sd)[sel]; out["coverage"] = float((np.abs(e) <= 1.96 * sd).mean()); out["band_mean"] = float(1.96 * sd.mean())
    if est_zone is not None:
        info = tt["M"]["info"]; ez = at_agg(tr, est_zone)[sel]; tz = tt["hot_zone"][sel]
        excess = (tt["hot"] - tt["vmean"])[sel]; m = excess > 1.0
        same = np.array([info[a][2] == info[b][2] and info[a][1] == info[b][1] for a, b in zip(ez, tz)])
        exact = ez == tz
        rz = np.array([info[a][0] == info[b][0] and info[a][1] == info[b][1] for a, b in zip(ez, tz)])
        zs = np.array([info[a][1] == info[b][1] for a, b in zip(ez, tz)])
        out.update(loc_n=int(m.sum()), loc_hit=float(same[m].mean()) if m.any() else None, loc_exact=float(exact[m].mean()) if m.any() else None,
                   loc_rz=float(rz[m].mean()) if m.any() else None, loc_z=float(zs[m].mean()) if m.any() else None)
    return out
