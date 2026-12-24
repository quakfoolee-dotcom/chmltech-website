"""Estimator studies on the virtual-plant batches -> study_<name>.json (resumable per batch in est/).
Usage: python3 studies.py main|alarms|zoning|layout|sensor|tenl|runtime"""
import json, os, sys, time
import numpy as np
import evaluate as EV, batches as BT

os.makedirs("est", exist_ok=True)
MAIN = ["N0", "H1", "H2", "H3", "F1", "F2", "HS", "C1", "M1", "S1"]
LOCAL_PROBE = (0.25, 0.85, 0); CHEN_DELTA = 2.0
SEEDS = 20


def cached(name, fn):
    p = os.path.join("est", name + ".json")
    if os.path.exists(p): return json.load(open(p))
    r = fn(); json.dump(r, open(p, "w")); return r


def thin(x, every=5): return np.asarray(x)[::every].round(3).tolist()


def alarms(tr, series):
    t = tr["t"]; return {k: EV.first_cross(t, v) for k, v in series.items()}


def main_batch(name):
    tr = EV.load_truth(name); tt = EV.truth_targets(tr)
    ek = EV.run_twin(tr); ek0 = EV.run_twin(tr, q_T=0.0)
    ekw = EV.run_twin(tr, tau=10.0); ekw0 = EV.run_twin(tr, tau=10.0, q_T=0.0)
    ol = EV.run_twin(tr, update=False); bulk = EV.run_twin(tr, zoning="z1", update=False)
    lek = EV.run_twin(tr, zoning="z1")
    loc, _ = EV.sensors(tr, LOCAL_PROBE, seed=1000)
    S = dict(ekf=EV.score(tr, tt, ek["hot"], ek["hot_zone"], ek["hot_sd"]),
             ekf_noQ=EV.score(tr, tt, ek0["hot"], ek0["hot_zone"], ek0["hot_sd"]),
             ekf_wrongtau=EV.score(tr, tt, ekw["hot"], ekw["hot_zone"], ekw["hot_sd"]),
             ekf_wrongtau_noQ=EV.score(tr, tt, ekw0["hot"], ekw0["hot_zone"], ekw0["hot_sd"]),
             probe=EV.score(tr, tt, ek["yp"]), bulk=EV.score(tr, tt, bulk["hot"]),
             open_loop=EV.score(tr, tt, ol["hot"], ol["hot_zone"]), lumped_ekf=EV.score(tr, tt, lek["hot"], None, lek["hot_sd"]))
    # against the hottest cell as well
    cellt = tr["T_max"]; sel = tr["t"] >= EV.T_SCORE
    S["vs_cell"] = {k: float(np.sqrt(((v[sel] - cellt[sel]) ** 2).mean())) for k, v in
                    dict(ekf=ek["hot"], probe=ek["yp"], bulk=bulk["hot"], open_loop=ol["hot"], lumped_ekf=lek["hot"]).items()}
    t_ev = EV.first_cross(tr["t"], tr["T_max"]); t_ev_zone = EV.first_cross(tr["at"], tt["hot"])
    A = alarms(tr, dict(ekf=ek["hot"], ekf_upper=ek["hot"] + 1.96 * ek["hot_sd"], probe=ek["yp"], bulk=bulk["hot"],
                        open_loop=ol["hot"], lumped_ekf=lek["hot"]))
    k = np.nonzero(loc - ek["yp"] > CHEN_DELTA)[0]; A["chen_local_minus_bulk"] = float(tr["t"][k[0]]) if len(k) else None
    gap_zone = tt["Zx"][np.arange(len(tt["hot_zone"])), tt["hot_zone"]] - tt["hot"]
    info = tt["M"]["info"]; selx = (tr["at"] >= EV.T_SCORE) & (tt["hot"] - tt["vmean"] > 1.0)
    spread = [float(np.ptp(tt["Zm"][k, [j for j, x in enumerate(info) if x[:2] == info[tt["hot_zone"][k]][:2]]])) for k in np.nonzero(selx)[0]]
    cell_at = EV.at_agg(tr, tr["T_max"])
    return dict(name=name, spec=tr["spec"], scores=S, t_event=t_ev, t_event_zone=t_ev_zone, alarms=A,
                truth=dict(T_max_peak=float(tr["T_max"].max()), T_mean_peak=float(tr["T_mean"].max()),
                           hot_zone_peak=float(tt["hot"].max()), Tj_peak=float(tr["Tj"].max()),
                           gap_zone_max=float(gap_zone[tr["at"] >= EV.T_SCORE].max()),
                           cell_minus_zone_max=float((cell_at - tt["hot"])[tr["at"] >= EV.T_SCORE].max()),
                           cell_minus_zone_mean=float((cell_at - tt["hot"])[tr["at"] >= EV.T_SCORE].mean()),
                           where_cell_end=[float(tr["r_max"][-1]), float(tr["th_max"][-1]), float(tr["z_max"][-1])],
                           hot_zone_mode=int(np.bincount(tt["hot_zone"][tr["at"] >= EV.T_SCORE]).argmax()),
                           sector_spread_mean=float(np.mean(spread)) if spread else None, sector_spread_max=float(np.max(spread)) if spread else None,
                           hot_rz_mode=list(info[int(np.bincount(tt["hot_zone"][tr["at"] >= EV.T_SCORE]).argmax())][:2])),
                final_params=dict(ekf=ek["par"][-1].tolist(), ekf_sd=ek["par_sd"][-1].tolist(),
                                  lumped=lek["par"][-1].tolist(), lumped_sd=lek["par_sd"][-1].tolist()),
                params_at=dict(t=thin(tr["t"], 30), m=thin(ek["par"][:, 0], 30), u=thin(ek["par"][:, 1], 30), c=thin(ek["par"][:, 2], 30),
                               m_sd=thin(ek["par_sd"][:, 0], 30), u_sd=thin(ek["par_sd"][:, 1], 30), c_sd=thin(ek["par_sd"][:, 2], 30)),
                series=dict(t=thin(tr["t"], 10), cell=thin(tr["T_max"], 10), mean=thin(tr["T_mean"], 10), Tj=thin(tr["Tj"], 10),
                            probe=thin(ek["yp"], 10), ekf=thin(ek["hot"], 10), ekf_sd=thin(ek["hot_sd"], 10), bulk=thin(bulk["hot"], 10),
                            open_loop=thin(ol["hot"], 10), lumped=thin(lek["hot"], 10), ekf_noQ=thin(ek0["hot"], 10),
                            ekf_wrongtau=thin(ekw["hot"], 10), ekf_wrongtau_noQ=thin(ekw0["hot"], 10),
                            at=thin(tr["at"], 2), zone_hot=thin(tt["hot"], 2), zone_true=tt["hot_zone"][::2].tolist(),
                            zone_est=EV.at_agg(tr, ek["hot_zone"])[::2].tolist()),
                zones=dict(true_end=tt["Zm"][-1].round(3).tolist(), est_end=ek["Z"][-1].round(3).tolist(),
                           true_mid=tt["Zm"][len(tt["Zm"]) // 2].round(3).tolist(), est_mid=ek["Z"][len(ek["Z"]) // 2].round(3).tolist(),
                           true_max_mid=tt["Zx"][len(tt["Zx"]) // 2].round(3).tolist()))


def false_alarms(name):
    tr = EV.load_truth(name); out = dict(ekf=0, ekf_upper=0, probe=0, lumped_ekf=0, chen=0)
    for s in range(SEEDS):
        ek = EV.run_twin(tr, seed=s); lek = EV.run_twin(tr, zoning="z1", seed=s)
        loc, _ = EV.sensors(tr, LOCAL_PROBE, seed=1000 + s)
        out["ekf"] += EV.first_cross(tr["t"], ek["hot"]) is not None
        out["ekf_upper"] += EV.first_cross(tr["t"], ek["hot"] + 1.96 * ek["hot_sd"]) is not None
        out["probe"] += EV.first_cross(tr["t"], ek["yp"]) is not None
        out["lumped_ekf"] += EV.first_cross(tr["t"], lek["hot"]) is not None
        out["chen"] += bool((loc - ek["yp"] > CHEN_DELTA).any())
    out["seeds"] = SEEDS; return out


def zoning_batch(name):
    tr = EV.load_truth(name); out = {}
    for z in ("z1", "z12", "z24", "z48", "z72"):
        tt = EV.truth_targets(tr, z); tt24 = EV.truth_targets(tr, "z24"); ek = EV.run_twin(tr, zoning=z)
        sel = tr["t"] >= EV.T_SCORE
        out[z] = dict(own=EV.score(tr, tt, ek["hot"], None if z == "z1" else ek["hot_zone"], ek["hot_sd"]),
                      vs_z24=EV.score(tr, tt24, ek["hot"]),
                      vs_cell=float(np.sqrt(((ek["hot"][sel] - tr["T_max"][sel]) ** 2).mean())),
                      cell_minus_zone_mean=float((EV.at_agg(tr, tr["T_max"]) - tt["hot"])[tr["at"] >= EV.T_SCORE].mean()),
                      n=ek["n"])
    return out


def layout_batch(name):
    import plant as PL
    tr = EV.load_truth(name); tt = EV.truth_targets(tr); one = {}; two = {}
    for p in PL.PROBES:
        ek = EV.run_twin(tr, probe=p); one[str(p)] = EV.score(tr, tt, ek["hot"], ek["hot_zone"], ek["hot_sd"])
    for p in (PL.PROBES if name in ("M1", "S1") else []):                  # second probe: the two mixing-fault batches (cost)
        if tuple(p) == EV.MAIN_PROBE: continue
        ek = EV.run_twin(tr, extra=(p,)); two[str(p)] = EV.score(tr, tt, ek["hot"], ek["hot_zone"], ek["hot_sd"])
        y2, _ = EV.sensors(tr, p, seed=1000)                                     # same draws as the filter's second probe
        two[str(p)]["max_of_two"] = EV.score(tr, tt, np.maximum(ek["yp"], y2))["rms"]
    return dict(one=one, two=two)


def sensor_batch(name):
    tr = EV.load_truth(name); tt = EV.truth_targets(tr); out = {}
    for lab, kw in (("ok", {}), ("drift", dict(drift=1.0 / 3600)), ("loss900", dict(loss_t=900.0)), ("noswitch", dict(switch_on_speed=False))):
        ek = EV.run_twin(tr, **kw); out[lab] = EV.score(tr, tt, ek["hot"], ek["hot_zone"], ek["hot_sd"])
        out[lab]["alarm"] = EV.first_cross(tr["t"], ek["hot"]); out[lab]["final_params"] = ek["par"][-1].tolist()
    out["t_event"] = EV.first_cross(tr["t"], tr["T_max"]); return out


def runtime():
    import twin as TW
    out = {}
    for z in ("z1", "z24", "ring2x1"):
        M = EV.models(z)[40]; tw = TW.Twin(M, probe=EV.MAIN_PROBE, T0=10.0, Tj0=5.0)
        t = time.perf_counter(); N = 300
        for _ in range(N): tw.predict(M.get('tau_lag', 1.0), 0.0123, 5.0); tw.update(np.array([10.0, 5.5]))
        out[z] = dict(n_states=tw.N, ms_per_update=(time.perf_counter() - t) / N * 1e3)
    import platform; out["machine"] = platform.processor() or platform.machine(); return out


if __name__ == "__main__":
    what = sys.argv[1]; names = sys.argv[2:] or MAIN
    if what == "main":
        R = [cached("main_" + n, lambda n=n: main_batch(n)) for n in names if os.path.exists(f"truth/{n}.npz")]
        json.dump(R, open("study_main.json", "w"))
    elif what == "alarms":
        R = {}
        for n in names:
            if not os.path.exists(f"truth/{n}.npz"): continue
            R[n] = cached("fa_" + n, lambda n=n: false_alarms(n))
        json.dump(R, open("study_alarms.json", "w"))
    elif what == "zoning":
        R = {n: cached("zon_" + n, lambda n=n: zoning_batch(n)) for n in names if os.path.exists(f"truth/{n}.npz")}
        json.dump(R, open("study_zoning.json", "w"))
    elif what == "layout":
        R = {n: cached("lay_" + n, lambda n=n: layout_batch(n)) for n in names if os.path.exists(f"truth/{n}.npz")}
        json.dump(R, open("study_layout.json", "w"))
    elif what == "sensor":
        R = {n: cached("sen_" + n, lambda n=n: sensor_batch(n)) for n in (sys.argv[2:] or ["H3", "F2", "C1", "M1", "S1"])
             if os.path.exists(f"truth/{n}.npz")}
        json.dump(R, open("study_sensor.json", "w"))
    elif what == "tenl":
        R = [cached("main_" + n, lambda n=n: main_batch(n)) for n in ("N0_10", "F2_10") if os.path.exists(f"truth/{n}.npz")]
        json.dump(R, open("study_tenl.json", "w"))
    elif what == "runtime":
        json.dump(runtime(), open("study_runtime.json", "w"), indent=1)
    print("ok", what)
