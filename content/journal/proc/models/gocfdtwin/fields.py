"""Fields for the figures and the live figure: lab-frame, azimuthally averaged temperature in the r-z section from the
virtual plant (truth) and from the twin, every 60 s, pooled to 7 radial x 20 axial cells; the meridional flow of each
flow field for the tracer animation. -> fields/<batch>.json, fields/flow_<key>.json, fields/dev_D2.json
Usage: python3 -I fields.py [batch ...]"""
import json, os, sys
import numpy as np
import plant as PL, twin as TW, evaluate as EV, structcheck as SC

os.makedirs("fields", exist_ok=True)
DT = 60.0


def pool(a, fr=2, fz=2):
    nz, nr = a.shape; return a[:nz // fz * fz, :nr // fr * fr].reshape(nz // fz, fz, nr // fr, fr).mean(axis=(1, 3))


def ring_truth(tr):
    F = PL.load_flow("v100_40rpm_50cP" if tr["spec"]["vessel"] == "v100" else "v10_86rpm_50cP")
    Vagg = TW.agg_volumes(F); vr = Vagg.sum(axis=2)
    out = []
    for k, t in enumerate(tr["at"]):
        if k and t < out[-1][0] + DT - 1e-6: continue
        ring = (tr["amean"][k] * Vagg).sum(axis=2) / vr                   # (NZ, NR) volume-weighted over sectors
        out.append((float(t), ring))
    return out, F, vr


def pooled_weighted(ring, vr):
    nz, nr = ring.shape
    w = vr[:nz // 2 * 2, :nr // 2 * 2].reshape(nz // 2, 2, nr // 2, 2); x = ring[:nz // 2 * 2, :nr // 2 * 2].reshape(nz // 2, 2, nr // 2, 2)
    return (x * w).sum(axis=(1, 3)) / w.sum(axis=(1, 3))


def batch(name):
    tr = EV.load_truth(name); tt, F, vr = ring_truth(tr)
    ek = EV.run_twin(tr, fields_dt=DT)
    tw = []
    for t, x, key in ek["fields"]:
        M = EV.models("ring2x1", tr["spec"]["vessel"]); Mk = next(m for m in M.values() if m["key"] == key)
        nzr = (40, 7); tw.append((t, x.reshape(nzr)))                       # rings2x1: 40 axial x 7 radial
    vr2 = vr[:, :14].reshape(40, 7, 2).sum(axis=2)
    def pz(a): return (a.reshape(20, 2, 7) * vr2.reshape(20, 2, 7)).sum(axis=1) / vr2.reshape(20, 2, 7).sum(axis=1)
    sel = np.arange(0, len(tr["t"]), 10)
    out = dict(name=name, spec=tr["spec"], t_truth=[t for t, _ in tt], truth=[np.round(pooled_weighted(r, vr), 2).tolist() for _, r in tt],
               t_twin=[t for t, _ in tw], twin=[np.round(pz(x), 2).tolist() for _, x in tw],
               series=dict(t=tr["t"][sel].round(1).tolist(), cell=tr["T_max"][sel].round(2).tolist(), mean=tr["T_mean"][sel].round(2).tolist(),
                           probe=ek["yp"][sel].round(2).tolist(), ekf=ek["hot"][sel].round(2).tolist(), ekf_sd=ek["hot_sd"][sel].round(3).tolist(),
                           own=ek["own_hot"][sel].round(2).tolist(), Tj=tr["Tj"][sel].round(2).tolist()),
               zone_hot=dict(t=tr["at"][::6].round(1).tolist(), v=EV.truth_targets(tr)["hot"][::6].round(2).tolist()),
               rpm=sorted(set(float(x) for x in tr["rpm"])), r_edges=(np.r_[0, 0.5 * (F["rc"][1:] + F["rc"][:-1]), F["g"]["R"]][::2] / F["g"]["T"]).round(4).tolist(),
               z_edges=(np.r_[0, 0.5 * (F["zc"][1:] + F["zc"][:-1]), F["g"]["H"]][::2] / F["g"]["H"]).round(4).tolist())
    json.dump(out, open(f"fields/{name}.json", "w"))


def flow(key):
    F = PL.load_flow(key); g = F["g"]
    ur = F["Fr"].mean(axis=1); uz = F["Fz"].mean(axis=1)                    # mean over theta of face fluxes
    NZ, NR = F["NZ"], F["NR"]
    dth = 2 * np.pi / F["NT"]
    zf = np.r_[0.0, 0.5 * (F["zc"][1:] + F["zc"][:-1]), g["H"]]; dz = np.diff(zf)
    rf = np.r_[0.0, 0.5 * (F["rc"][1:] + F["rc"][:-1]), g["R"]]
    Ur = np.zeros((NZ, NR)); Uz = np.zeros((NZ, NR))
    for k in range(NZ):
        for i in range(NR):
            ar0 = max(rf[i], 1e-9) * dth * dz[k]; ar1 = rf[i + 1] * dth * dz[k]
            Ur[k, i] = 0.5 * (ur[k, i] / ar0 if i else 0.0) + 0.5 * (ur[k, i + 1] / ar1)
            az = F["V"][k, 0, i] / dz[k]
            Uz[k, i] = 0.5 * (uz[k, i] + uz[k + 1, i]) / az
    tip = F["omega"] * 0.45 * g["T"]
    json.dump(dict(key=key, rc=(F["rc"] / g["T"]).round(4).tolist(), zc=(F["zc"] / g["H"]).round(4).tolist(),
                   ur=(Ur / tip).round(4).tolist(), uz=(Uz / tip).round(4).tolist(), tip=tip, rpm=F["rpm"]),
              open(f"fields/flow_{key}.json", "w"))


def dev(name="D2"):
    """truth and three model constructions at the end of the feed (Figure 3)."""
    tr = EV.load_truth(name); tt, F, vr = ring_truth(tr); spec = tr["spec"]
    k = int(np.argmin([abs(t - spec["tf"]) for t, _ in tt])); out = dict(name=name, t=tt[k][0], truth=np.round(tt[k][1], 2).tolist())
    for lab, tr_, opt, cr, lag in (("zones24", "tracer", None, 1, 1.5), ("rings280", "native", "phys", 2, None)):
        SC._C.clear(); SC.TRANSPORT = tr_; SC.LAG = lag; SC.EXCH = opt; SC.CR, SC.CZ = cr, 1
        r = SC.run(name, "z24"); out[lab + "_z24"] = r["zones_model_feedend"]; out["truth_z24"] = r["zones_true_feedend"]
    json.dump(out, open(f"fields/dev_{name}.json", "w"))


if __name__ == "__main__":
    a = sys.argv[1:]
    for k in ("v100_40rpm_50cP", "v100_20rpm_200cP", "v100_40rpm_200cP"): flow(k)
    if not a or "dev" in a: dev("D2")
    for n in [x for x in a if x != "dev"]: batch(n); print("fields", n, flush=True)
