"""Structural check: the compartment model run open loop with the TRUE parameters and the truth's own flow fields
(heat multiplier, flow per segment, nominal UA and coolant as in the plant). Differences from the CFD truth are then
due to the zoning / revolution averaging alone."""
import json, sys
import numpy as np
import evaluate as EV, twin as TW, plant as PL

_C = {}
TRANSPORT = None; LAG = None; EXCH = None; CR = 1; CZ = 1
def model(key, zoning):
    if (key, zoning) not in _C:
        _C[(key, zoning)] = TW.build_native(key, EXCH or "net", cr=CR, cz=CZ) if TRANSPORT == "native" else TW.build_band(key, lag=LAG) if TRANSPORT == "band" else TW.build(key, zoning, transport=TRANSPORT, lag=LAG, exchange=EXCH)
    return _C[(key, zoning)]


def run(name, zoning="z24"):
    """zoning: target zoning for scoring (z24 etc.); the model uses its own zones (bands or the same zoning)."""
    tr = EV.load_truth(name); tt = EV.truth_targets(tr, zoning); spec = tr["spec"]; t = tr["t"]
    Mt = tt["M"]; Vagg = TW.agg_volumes(Mt["flow"])
    seg_of = lambda tt_: next((sg for sg in spec["segments"] if sg["t0"] - 1e-9 <= tt_ < sg["t1"] - 1e-9), spec["segments"][-1])
    sg = seg_of(0.0); M = model(sg["flow"], zoning)
    tw = TW.Twin(M, probe=EV.MAIN_PROBE, tau=spec["tau"], T0=spec["T0"], Tj0=spec["Tin"], m0=(sg["mult"], 0), u0=(1, 0), c0=(sg["coolant"], 0))
    def rec():
        W = TW.overlap(Mt["zid"], Mt["n"], tw.M["zid"], tw.n, Vagg); return W @ tw.x[:tw.n], float(tw.x[:tw.n].max())
    te = [0.0]; r0 = rec(); Z = [r0[0]]; Hm = [r0[1]]; tcur = 0.0
    while tcur < t[-1] - 1e-9:
        sg = seg_of(tcur); Mk = model(sg["flow"], zoning)
        if Mk is not tw.M: tw.set_model(Mk)
        n = tw.n; tw.x[n + 2] = sg["mult"]; tw.x[n + 4] = sg["coolant"]
        dt = Mk["tau_lag"]; k = min(int(np.searchsorted(t, tcur)), len(t) - 1)
        tw.propagate(dt, tr["F"][k], tr["Tin"][k]); tcur += dt; te.append(tcur); r = rec(); Z.append(r[0]); Hm.append(r[1])
    te = np.array(te); Z = np.array(Z); Hm = np.array(Hm)
    Za = np.array([np.interp(tr["at"], te, Z[:, j]) for j in range(Mt["n"])]).T
    Hma = np.interp(tr["at"], te, Hm)
    sel = tr["at"] >= EV.T_SCORE
    e_hot = Za.max(axis=1)[sel] - tt["hot"][sel]
    cell = EV.at_agg(tr, tr["T_max"])[sel]; e_cell = Hma[sel] - cell
    vmean_m = (Za * Mt["V"]).sum(axis=1) / Mt["V"].sum()
    e_zone = (Za - tt["Zm"])[sel]; kf = int(np.argmin(abs(tr["at"] - spec["tf"])))
    return dict(name=name, zoning=zoning, rms_hot=float(np.sqrt((e_hot ** 2).mean())), bias_hot=float(e_hot.mean()),
                rms_zones=float(np.sqrt((e_zone ** 2).mean())), worst_zone=float(np.abs(e_zone).max()),
                rms_mean=float(np.sqrt(((vmean_m - tt["vmean"])[sel] ** 2).mean())),
                rms_own_hot_vs_cell=float(np.sqrt((e_cell ** 2).mean())), bias_own_hot_vs_cell=float(e_cell.mean()),
                strat_true_feedend=float(tt["Zm"][kf].max() - tt["Zm"][kf].min()), strat_model_feedend=float(Za[kf].max() - Za[kf].min()),
                zones_true_feedend=tt["Zm"][kf].round(2).tolist(), zones_model_feedend=Za[kf].round(2).tolist())


if __name__ == "__main__":
    a = sys.argv[1].split(":"); TRANSPORT = a[1] if len(a) > 1 else None
    LAG = float(a[2]) if len(a) > 2 and TRANSPORT in ('tracer', 'band') else None; EXCH = a[2] if len(a) > 2 and TRANSPORT in ('flux', 'native') else None
    if len(a) > 4: CR, CZ = int(a[3]), int(a[4])
    out = [run(n, z) for n in sys.argv[2:] for z in a[0].split(",")]
    for o in out: print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in o.items() if not k.startswith("zones") and k not in ("name", "zoning")})
