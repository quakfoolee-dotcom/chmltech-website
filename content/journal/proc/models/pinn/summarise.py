"""Collect every run of the PINN paper into results.json (Chmltech Online Journal, Vol. 106, PINN paper).

Reads runs/*.json (PINN runs, FD and conventional inverse), cases/*/post.json (OpenFOAM cavity) and writes results.json.
--from-zip: run inside the unzipped download, where the same files sit under runs/ and cases/.
"""
import glob, json, math, os, statistics as st, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda p: json.load(open(os.path.join(HERE, p)))
XT = np.linspace(0, 1, 2001)


def exact(x, pe): return np.expm1(pe * x) / np.expm1(pe) if pe < 600 else np.exp(pe * (x - 1.0))


def stats(v):
    v = [float(x) for x in v]
    return dict(n=len(v), median=st.median(v), min=min(v), max=max(v), mean=st.mean(v))


def rms(r):
    if "rms_abs" in r: return r["rms_abs"]
    c = np.array(r["profile"]); e = exact(XT[::20], r["Pe"])
    return float(np.sqrt(np.mean((c - e) ** 2)))


def group(pattern):
    rs = [R(os.path.relpath(f, HERE)) for f in sorted(glob.glob(os.path.join(HERE, "runs", pattern)))]
    return rs


def pinn_summary(rs):
    return dict(seeds=[r["seed"] for r in rs], max_abs=stats(r["max_abs"] for r in rs), rms_abs=stats(rms(r) for r in rs),
                cpu_s=stats(r["cpu_s"] for r in rs), final_loss=stats(r["final_loss"] for r in rs),
                runs=[dict(seed=r["seed"], max_abs=r["max_abs"], rms_abs=rms(r), cpu_s=r["cpu_s"], final_loss=r["final_loss"]) for r in rs],
                config={k: rs[0][k] for k in ("n", "width", "depth", "lr", "adam", "lbfgs", "params")})


def cav_regions_setup():
    """absolute velocity error of a cavity PINN against OpenFOAM 128 x 128 on the 51 x 51 grid of its .npz, by region;
    the two top corner nodes, where the lid velocity is undefined, are left out"""
    if not os.path.exists(os.path.join(HERE, "cases", "re100_n128", "post.json")): return lambda tag: {}
    sys.path.insert(0, HERE); import cav_foam as cf
    g = np.linspace(0, 1, 51); GX, GY = np.meshgrid(g, g)
    u, v = cf.interp("re100_n128", GX.ravel(), GY.ravel()); u, v = u.reshape(51, 51), v.reshape(51, 51)
    d = np.minimum.reduce([GX, GY, 1 - GX, 1 - GY]); keep = np.ones_like(d, bool); keep[-1, 0] = keep[-1, -1] = False
    def reg(tag):
        z = np.load(os.path.join(HERE, "runs", tag + ".npz")); e = np.hypot(z["u"] - u, z["v"] - v)
        em = np.where(keep, e, -1); j, i = np.unravel_index(int(np.argmax(em)), em.shape)
        return dict(abs_wall=float(e[keep & (d < 0.1)].mean()), abs_interior=float(e[keep & (d >= 0.1)].mean()), abs_mean=float(e[keep].mean()),
                    max_abs_err=float(em[j, i]), max_x=float(g[i]), max_y=float(g[j]))
    return reg


def main():
    out = {}
    # machine and software of the runs, recorded once when they ran (runs/machine.json), so a re-run elsewhere gives the same file
    mp = os.path.join(HERE, "runs", "machine.json")
    if not os.path.exists(mp):
        import torch, scipy
        json.dump(dict(cpu=next((l.split(":")[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")), "unknown"),
                       gpu=False, threads_per_run=1, software=dict(torch=torch.__version__, numpy=np.__version__, scipy=scipy.__version__, openfoam="v1912")),
                  open(mp, "w"), indent=1)
    MJ = json.load(open(mp))
    out["machine"] = {k: MJ[k] for k in ("cpu", "gpu", "threads_per_run")}
    # ---- 1D forward ----
    fd = R("runs/fd1d.json")
    out["fd1d"] = fd
    fw = {}
    for pe in (1, 10, 50, 200):
        rs = group(f"f_pe{pe}_s*.json")
        if rs: fw[str(pe)] = pinn_summary(rs)
    rs = group("x_pe200n2001_s*.json")
    if rs: fw["200_n2001"] = pinn_summary(rs)
    out["fwd1d"] = fw
    # the failed Pe = 200 runs: a straight line c = a + b x; its residual and boundary losses
    fl = []
    for r in group("f_pe200_s*.json"):
        b, a = np.polyfit(XT[::20], np.array(r["profile"]), 1)
        fl.append(dict(seed=r["seed"], a=float(a), b=float(b), resid=float(b * b), bc=float((a ** 2 + (a + b - 1) ** 2) / 2), final_loss=r["final_loss"]))
    out["pe200_line"] = fl
    # remedies at Pe = 200 with 201 points: hard boundary conditions, clustered points, both
    rm = {}
    for mode, lab in ((1, "hard"), (2, "clustered"), (3, "hard_clustered")):
        rs = group(f"r_m{mode}_s*.json")
        if rs: rm[lab] = pinn_summary(rs)
    out["remedies200"] = rm
    # FD at the PINN's accuracy: the smallest central grid whose max error is at or below the PINN's median, per Pe
    match = {}
    for pe, s in fw.items():
        p = float(pe.split("_")[0]); target = s["max_abs"]["median"]
        cands = [r for r in fd if r["Pe"] == p and r["scheme"] == "central" and r["max_abs"] <= target]
        c = min(cands, key=lambda r: r["n"]) if cands else None
        match[pe] = dict(pinn_max=target, pinn_cpu=s["cpu_s"]["median"], fd_n=c["n"] if c else None, fd_max=c["max_abs"] if c else None,
                         fd_cpu=c["cpu_s"] if c else None, ratio=(s["cpu_s"]["median"] / c["cpu_s"]) if c else None)
    out["match1d"] = match
    # ---- hyperparameters at Pe = 50 (baseline = the f_pe50 runs) ----
    hy = {"baseline": fw.get("50")}
    for tag in ("n51", "n801", "w16", "w64", "lr1e-2", "lr1e-4", "adamonly"):
        rs = group(f"h_{tag}_s*.json")
        if rs: hy[tag] = pinn_summary(rs)
    out["hyper1d"] = hy
    allmax = [r["max_abs"] for k, s in hy.items() if s for r in s["runs"]]
    out["hyper1d_spread"] = dict(min=min(allmax), max=max(allmax), ratio=max(allmax) / min(allmax), nruns=len(allmax))
    # ---- 1D inverse ----
    iv = group("i_s*_d*.json"); fit = R("runs/inv1d_fit.json")
    out["inv1d"] = dict(Pe_true=iv[0]["Pe_true"] if iv else 8.0, noise=iv[0]["noise"] if iv else None, ndata=iv[0]["ndata"] if iv else None,
                        pinn=[dict(seed=r["seed"], draw=r["draw"], Pe_est=r["Pe_est"], err_pct=r["err_pct"], cpu_s=r["cpu_s"]) for r in iv],
                        pinn_err=stats(abs(r["err_pct"]) for r in iv), pinn_cpu=stats(r["cpu_s"] for r in iv), fit=fit,
                        fit_err=stats(abs(r["err_pct"]) for r in fit), fit_cpu=stats(r["cpu_s"] for r in fit),
                        seed_spread_pct=stats(100 * (max(r["Pe_est"] for r in iv if r["draw"] == d) - min(r["Pe_est"] for r in iv if r["draw"] == d)) / 8.0
                                              for d in sorted({r["draw"] for r in iv})),
                        pinn_vs_fit_pct=stats(abs(100 * (r["Pe_est"] / next(f["Pe_est"] for f in fit if f["draw"] == r["draw"]) - 1)) for r in iv))
    # ---- cavity ----
    cv = {}
    for n in (32, 64, 128):
        p = os.path.join(HERE, "cases", f"re100_n{n}", "post.json")
        if os.path.exists(p): cv[str(n)] = json.load(open(p))
    out["foam"] = cv
    # coarse OpenFOAM meshes against the 128 x 128 solution, on the same 100 x 100 points as the PINN comparison
    if all(os.path.exists(os.path.join(HERE, "cases", f"re100_n{n}", "post.json")) for n in (32, 64, 128)):
        sys.path.insert(0, HERE); import cav_foam as cf
        gi = (np.arange(100) + 0.5) / 100; IX, IY = np.meshgrid(gi, gi)
        ur, vr = cf.interp("re100_n128", IX.ravel(), IY.ravel())
        out["foam_vs128"] = {}
        far = np.hypot(IX.ravel() - 0, IY.ravel() - 1) > 0.1
        far &= np.hypot(IX.ravel() - 1, IY.ravel() - 1) > 0.1          # away from the two top corners
        d = {}
        for n in (32, 64):
            u, v = cf.interp(f"re100_n{n}", IX.ravel(), IY.ravel())
            out["foam_vs128"][str(n)] = float(np.linalg.norm(np.hypot(u - ur, v - vr)) / np.linalg.norm(np.hypot(ur, vr)))
            d[n] = float(np.linalg.norm(np.hypot(u - ur, v - vr)[far]) / np.linalg.norm(np.hypot(ur, vr)[far]))
        # the 128 x 128 solution's own error by Richardson extrapolation from the three meshes (refinement ratio 2):
        # |f32 - f128| / |f64 - f128| = 2^p + 1, and the 128 x 128 error is |f64 - f128| / (2^p - 1)
        def rich(d32, d64):
            q = d32 / d64 - 1; p = math.log2(q); return dict(order=p, err128=d64 / (q - 1))
        out["foam_err"] = dict(full=dict(d32=out["foam_vs128"]["32"], d64=out["foam_vs128"]["64"], **rich(out["foam_vs128"]["32"], out["foam_vs128"]["64"])),
                               no_corners=dict(d32=d[32], d64=d[64], **rich(d[32], d[64])))
    pc = {}
    REG = cav_regions_setup()
    for cfg in ("base", "bc10", "long"):
        rs = group(f"cav_{cfg}_s*.json")
        if not rs: continue
        keys = ("l2_vs_foam128", "l2_wall_band", "l2_interior", "l2_top_band", "ghia_rms", "ghia_max", "umin", "cpu_s", "final_loss", "final_pde", "final_bc")
        for r in rs: r.update(REG(r["tag"]))
        keys = keys + ("abs_wall", "abs_interior", "abs_mean", "max_x", "max_y", "max_abs_err")
        pc[cfg] = dict(w_bc=rs[0]["w_bc"], runs=[{k: r[k] for k in keys + ("seed", "umin_at", "lbfgs_iter")} for r in rs],
                       **{k: stats(r[k] for r in rs) for k in keys}, params=rs[0]["params"], nint=rs[0]["nint"], adam=rs[0]["adam"])
    out["cav_pinn"] = pc
    ivc = group("cav_inv_s*.json")
    fc = R("runs/inv_cav_foam.json") if os.path.exists(os.path.join(HERE, "runs", "inv_cav_foam.json")) else None
    dat = R("runs/inv_cav_data.json") if os.path.exists(os.path.join(HERE, "runs", "inv_cav_data.json")) else None
    il = group("cav_invlong_s*.json")

    def _drift(h):
        """change in Re over the last ~1,000 L-BFGS evaluations (Re per 1,000 evaluations)"""
        if not h or len(h) < 2: return None
        e1, n1 = h[-1]; j = len(h) - 1
        while j > 0 and e1 - h[j][0] < 1000: j -= 1
        e0, n0 = h[j]
        return (1.0 / n1 - 1.0 / n0) / max(e1 - e0, 1) * 1000.0
    ld = lambda p: R(p) if os.path.exists(os.path.join(HERE, p)) else None
    out["inv_cav_long"] = dict(pinn=[dict(seed=r["seed"], Re_est=r["Re_est"], err_pct=r["err_pct"], cpu_s=r["cpu_s"], l2_vs_foam128=r["l2_vs_foam128"],
                                          umin=r["umin"], lbfgs_evals=r["lbfgs_iter"], last_chunk=r["history"][-1][0] - r["history"][-2][0],
                                          stop=("cap" if r["lbfgs_iter"] >= 10000 else "stall"),
                                          drift_per_1000=_drift(r["nu_hist"])) for r in il],
                               Re=stats(r["Re_est"] for r in il) if il else None, err=stats(abs(r["err_pct"]) for r in il) if il else None,
                               cpu=stats(r["cpu_s"] for r in il) if il else None, l2=stats(r["l2_vs_foam128"] for r in il) if il else None)
    out["inv_cav_checks"] = dict(nf64=ld("runs/inv_cav_foam_n64_nf.json"), n128=ld("runs/inv_cav_foam_n128.json"))
    out["inv_cav"] = dict(data=dict(ndata=dat["ndata"], noise=dat["noise"], ref=dat["ref"]) if dat else None,
                          pinn=[dict(seed=r["seed"], Re_est=r["Re_est"], err_pct=r["err_pct"], cpu_s=r["cpu_s"], l2_vs_foam128=r["l2_vs_foam128"]) for r in ivc],
                          pinn_err=stats(abs(r["err_pct"]) for r in ivc) if ivc else None, pinn_cpu=stats(r["cpu_s"] for r in ivc) if ivc else None,
                          foam=fc)
    out["software"] = MJ["software"]
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return out


if __name__ == "__main__":
    o = main()
    print(json.dumps({k: o[k] for k in ("match1d", "hyper1d_spread")}, indent=1))
    print(json.dumps(o["inv1d"]["pinn_err"]), json.dumps(o["inv1d"]["fit_err"]))
