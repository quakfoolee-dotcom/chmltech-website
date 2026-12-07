"""Collect every number of the valve cavitation study into results.json (Chmltech Online Journal, Vol. 106, Issue 34).

Usage: python3 summarise.py        (reads cases/*/case.json, status.json, monitor.json, history.json and the solved fields)
Single-phase cases: flow coefficient Kv, ISO 5167-2 discharge coefficients (orifice), pressure recovery, the
single-phase estimate of F_L from the lowest section-averaged pressure (orifice), and the minimum-pressure cavitation
index sigma_i = (p1 - p_min) / (p1 - p2), mean-flow and with the 0.39 rho k allowance. Mesh studies: Celik et al. (2008).
Cavitating sweeps at p1 = 500 kPa(a): flow (into the restriction, through the inlet; while the vapour volume
changes the outlet flow differs from it by the rate of change of that volume) against x = (p1 - p2) / (p1 - F_F p_v); the non-choked line from the
vapour-free points; the choked flow (mean of the points within 1% of the largest flow); F_L = choked flow over the
non-choked line at p1 - p2 = p1 - F_F p_v (the IEC 60534-2-1 definition).
"""
import glob, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import valve as Vv, post

LV = {"c": "coarse", "m": "medium", "f": "fine"}
FROM_ZIP = "--from-zip" in sys.argv     # use the frozen post.json of each case (the download has no solved fields)


def getpost(case):
    p = os.path.join(case, "post.json")
    if FROM_ZIP: return json.load(open(p))
    r = post.main(case); json.dump(r, open(p, "w")); return json.load(open(p))
VAP_ON = 0.5          # mm3: vapour volume above which a run counts as cavitating (the whole 360 degree domain)


def gci(f1, f2, f3, r21, r32):
    """Celik et al. (2008) three-grid procedure; f1 finest. Returns order, extrapolated value and GCI on the finest."""
    e21, e32 = f2 - f1, f3 - f2
    out = dict(change_fine_medium=(f1 - f2) / f2, change_medium_coarse=(f2 - f3) / f3, r21=r21, r32=r32)
    if e21 == 0 or e32 == 0 or e32 / e21 <= 0:
        out.update(p=None, extrapolated=None, gci_fine=abs(e21 / f1) * 3.0 if f1 else None, monotonic=False, converging=False); return out
    if abs(e21) >= abs(e32) * r21 ** -0.5:
        # the change is not shrinking with refinement (order below 0.5, or growing): no order or extrapolation;
        # Roache's safety factor 3 on the fine-medium difference
        out.update(p=None, extrapolated=None, gci_fine=abs(e21 / f1) * 3.0, monotonic=True, converging=False); return out
    s = np.sign(e32 / e21); p = 0.5
    for _ in range(100):
        q = math.log((r21 ** p - s) / (r32 ** p - s))
        p = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
    ext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    out.update(p=p, extrapolated=ext, gci_fine=1.25 * abs((f1 - f2) / f1) / (r21 ** p - 1), monotonic=True, converging=True)
    return out


def single(name):
    case = os.path.join(HERE, "cases", name)
    if not os.path.exists(os.path.join(case, "status.json")): return None
    st = json.load(open(os.path.join(case, "status.json"))); meta = json.load(open(os.path.join(case, "case.json")))
    mon = json.load(open(os.path.join(case, "monitor.json")))
    r = dict(getpost(case))
    settle, tail = ("converged" if st["converged"] else None), 0.0
    if not st["converged"] and len(mon) >= 4:
        # A run that hit the iteration cap is either still drifting towards its answer (each change smaller than the last,
        # same sign) or oscillating about it. Drifting: extrapolate each monitored value geometrically in iterations and
        # keep the step from the last value as its uncertainty. Oscillating: the mean of the last four monitor points.
        def drift(key):
            v = [m_[key] for m_ in mon[-3:]]; d1, d2 = v[1] - v[0], v[2] - v[1]
            if d1 * d2 > 0 and abs(d2) < abs(d1):
                q = min(abs(d2 / d1), 0.95); return v[2] + d2 * q / (1 - q)
            return None
        ext = {k: drift(k) for k in ("p_min", "p_min_turb")}
        if ext["p_min"] is not None:
            settle = "extrapolated"
            for k in ("dp", "p1", "p2", "q_out", "q_in"): r[k] = mon[-1][k]
            r["p_min"] = ext["p_min"]; r["p_min_turb"] = ext["p_min_turb"] if ext["p_min_turb"] is not None else mon[-1]["p_min_turb"]
            tail = abs(ext["p_min"] - mon[-1]["p_min"]) / abs(mon[-1]["dp"])
        elif "window" in st:
            settle = "window mean"
            for k in ("dp", "p1", "p2", "p_min", "p_min_turb", "q_out", "q_in"): r[k] = st[k + "_mean"]
    q, dp = r["q_out"], r["dp"]
    o = dict(cells=meta["cells"], converged=st["converged"], iterations=int(st["iterations"]), cpu_s=st["cpu_s"],
             zero_iteration_solves=st["zero_iteration_solves"], q_m3h=q * 3600, dp=dp, p1=r["p1"], p2=r["p2"],
             p1_wall=r["p1_wall"], p2_wall=r["p2_wall"], kv=Vv.kv(q, dp), K=dp / (0.5 * Vv.RHO * (q / (math.pi * Vv.R ** 2)) ** 2),
             sigma_i=(r["p1"] - r["p_min"]) / dp, sigma_i_turb=(r["p1"] - r["p_min_turb"]) / dp,
             x_min=r["x_min"], r_min=r["r_min"], x_min_turb=r["x_min_turb"], r_min_turb=r["r_min_turb"],
             residuals=mon[-1]["residuals"], mass_balance=r["q_out"] / r["q_in"] - 1, settle=settle, extrapolation_tail=tail,
             drift_last=dict(dp=(mon[-1]["dp"] - mon[-3]["dp"]) / dp, p_min=(mon[-1]["p_min"] - mon[-3]["p_min"]) / dp))
    if "window" in st:
        o["window"] = st["window"]
        o["range"] = dict(dp=st["dp_range"] / dp, p_min=st["p_min_range"] / dp, kv=st["dp_range"] / dp / 2,
                          sigma_i=(st["p_min_range"] + st["dp_range"]) / dp)
    o["x_Fz_mean"] = 1 / o["sigma_i"]; o["x_Fz_turb"] = 1 / o["sigma_i_turb"]
    if meta["kind"] == "orifice":
        A = math.pi / 4 * Vv.D_O ** 2; E = 1 / math.sqrt(1 - Vv.BETA ** 4)
        for tag, a, b in (("corner", r["p_corner_up"], r["p_corner_dn"]), ("DD2", r["p_D"], r["p_D2"])):
            o[f"C_{tag}"] = q / (E * A * math.sqrt(2 * (a - b) / Vv.RHO))
        o["loss_ratio"] = dp / (r["p_corner_up"] - r["p_corner_dn"])
        o["p_vc"] = r["p_vc_sec"]; o["x_vc"] = r["x_vc_sec"]
        o["FL_sp"] = math.sqrt(dp / (r["p1"] - r["p_vc_sec"]))
    else:
        # the trim has no single vena contracta; the analogue is the lowest section-averaged pressure downstream of the seat
        # entry (from the written profile of the final time), which gives a single-phase estimate of F_L the same way
        P = r["profile"]; xs, ps = np.array(P["x"]), np.array(P["p_sec"])
        dn = xs > meta["valve_in"]
        i = int(np.argmin(ps[dn])); pvc = float(ps[dn][i])
        o["p_vc"] = pvc; o["x_vc"] = float(xs[dn][i]); o["FL_sp"] = math.sqrt(dp / (r["p1"] - pvc))
    return o, r


def mesh_study(levels, key):
    f3, f2, f1 = (levels[k][key] for k in ("c", "m", "f"))
    n3, n2, n1 = (levels[k]["cells"] for k in ("c", "m", "f"))
    return gci(f1, f2, f3, math.sqrt(n1 / n2), math.sqrt(n2 / n3))


def sweep(prefix):
    pts = []
    for d in sorted(glob.glob(os.path.join(HERE, "cases", prefix + "_*"))):
        st_p = os.path.join(d, "status.json")
        if not os.path.exists(st_p): continue
        st = json.load(open(st_p))
        if not st.get("finished"): continue
        meta = json.load(open(os.path.join(d, "case.json")))
        hist = json.load(open(os.path.join(d, "history.json")))
        p1, p2 = st["p1"], st["p2"]; dp = p1 - p2
        rp = os.path.join(d, "reach.json"); reach = json.load(open(rp)) if os.path.exists(rp) else {}
        pts.append(dict(name=os.path.basename(d), vap_reach_D=reach.get("D_past_valve"), vap_past_tap=reach.get("past_tap"), p1_set=meta["p1_set"], p2_set=meta["p2_set"], p1=p1, p2=p2, dp=dp,
                        x=dp / (p1 - Vv.FF() * Vv.PV), sigma=(p1 - Vv.PV) / dp, q_m3h=st["q_in"] * 3600,
                        q_spread=st["q_in_spread"] / st["q_in"], q_out_m3h=st["q_out"] * 3600,
                        vap_mm3=st["vapour_volume_mm3"], vap_spread_mm3=st["vapour_volume_mm3_spread"], cpu_s=st["cpu_s"],
                        zero_iteration_solves=st["zero_iteration_solves"], t_end=meta["t_end"],
                        history=[dict(t=h["time"], q=h["q_in"] * 3600, q_out=h["q_out"] * 3600, vap=h["vapour_volume_mm3"]) for h in hist]))
    pts.sort(key=lambda p: p["x"])
    if len(pts) < 3: return dict(points=pts)
    free = [p for p in pts if p["vap_mm3"] < VAP_ON]
    base = free if free else pts[:1]
    kvs = [Vv.kv(p["q_m3h"] / 3600, p["dp"]) for p in base]
    kv = float(np.mean(kvs))
    qmax = max(p["q_m3h"] for p in pts)
    plateau = [p for p in pts if p["q_m3h"] >= 0.99 * qmax]
    q_ch = float(np.mean([p["q_m3h"] for p in plateau]))
    p1 = float(np.mean([p["p1"] for p in pts]))
    q_line = kv * math.sqrt((p1 - Vv.FF() * Vv.PV) / 1e5 / (Vv.RHO / 999.1))
    FL = q_ch / q_line
    x_inc = None
    for a, b in zip(pts, pts[1:]):
        if a["vap_mm3"] < VAP_ON <= b["vap_mm3"]: x_inc = (a["x"], b["x"]); break
    if pts[0]["vap_mm3"] >= VAP_ON: x_inc = (0.0, pts[0]["x"])
    for p in pts:
        p["q_line"] = kv * math.sqrt(p["dp"] / 1e5 / (Vv.RHO / 999.1))
        p["q_over_line"] = p["q_m3h"] / p["q_line"]
        p["q_iec"] = kv * math.sqrt(min(p["dp"], FL ** 2 * (p["p1"] - Vv.FF() * Vv.PV)) / 1e5 / (Vv.RHO / 999.1))
        p["iec_error"] = p["q_iec"] / p["q_m3h"] - 1
    return dict(points=pts, kv=kv, kv_points=[p["name"] for p in base], q_choked=q_ch, plateau=[p["name"] for p in plateau],
                p1=p1, q_line_at_choke=q_line, FL=FL, x_choke=FL ** 2, x_incipient_bracket=x_inc,
                iec_max_error=max(abs(p["iec_error"]) for p in pts))


def main():
    R = dict(water=dict(T=Vv.T_C, rho=Vv.RHO, mu=Vv.MU, nu=Vv.NU, pv=Vv.PV, pc=Vv.PC, FF=Vv.FF()),
             line=dict(D=Vv.D, Re=Vv.RE_D, U=Vv.U_PIPE, Q_m3h=Vv.Q * 3600),
             geometry=dict(beta=Vv.BETA, d=Vv.D_O, e=Vv.E_PLATE, trim=Vv.TRIM, lifts={k: Vv.trim(k)["h"] for k in Vv.LIFTS}),
             iso=dict(C_corner=Vv.rhg_C(Vv.BETA, Vv.RE_D, "corner"), C_DD2=Vv.rhg_C(Vv.BETA, Vv.RE_D, "D-D/2")))
    R["iso"]["loss_ratio"] = Vv.iso_loss_ratio(Vv.BETA, R["iso"]["C_corner"])
    out = dict(orifice=dict(meshes={}), trim={})
    for lv in LV:
        s = single(f"orifice_{lv}")
        if s: out["orifice"]["meshes"][lv] = s[0]
    for lift in Vv.LIFTS:
        out["trim"][lift] = dict(meshes={})
        for lv in LV:
            s = single(f"trim_{lift}_{lv}")
            if s: out["trim"][lift]["meshes"][lv] = s[0]
    for blk in [out["orifice"], out["trim"]["full"]]:
        if all(k in blk["meshes"] for k in LV):
            keys = ["kv", "sigma_i", "sigma_i_turb"] + (["C_corner", "C_DD2", "loss_ratio", "FL_sp"] if "C_corner" in blk["meshes"]["m"] else [])
            blk["gci"] = {k: mesh_study(blk["meshes"], k) for k in keys}
    # revision runs: orifice with a fully developed inlet; steady coarse trim with the cavitating runs' schemes;
    # cavitating trim runs with the steady runs' schemes
    out["orifice_dev"] = dict(meshes={})
    for lv in LV:
        s_ = single(f"orificedev_{lv}")
        if s_: out["orifice_dev"]["meshes"][lv] = s_[0]
    if all(k in out["orifice_dev"]["meshes"] for k in LV):
        out["orifice_dev"]["gci"] = {k: mesh_study(out["orifice_dev"]["meshes"], k) for k in ("kv", "sigma_i", "sigma_i_turb", "C_corner", "C_DD2", "loss_ratio", "FL_sp")}
    s_ = single("trim_full_c_upw")
    if s_: out["trim"]["full"]["scheme_check"] = s_[0]
    out["trim"]["full"]["cav_ll"] = sweep("cavll_trim_full_c_500")
    out["orifice"]["cav"] = sweep("cav_orifice_c_500")
    out["trim"]["full"]["cav"] = sweep("cav_trim_full_c_500")
    for k in ("orifice", "trim_full"):
        pts = sweep(f"cav_{k}_m_500")["points"]
        if pts: (out["orifice"] if k == "orifice" else out["trim"]["full"])["cav_medium"] = pts
    R.update(out)
    # totals
    cpu = 0.0; n = 0
    for d in glob.glob(os.path.join(HERE, "cases", "*", "status.json")):
        st = json.load(open(d)); cpu += st.get("cpu_s", 0); n += 1
    R["totals"] = dict(runs=n, cpu_h=cpu / 3600)
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return R


if __name__ == "__main__":
    R = main()
    o = R["orifice"]
    for lv, m in o["meshes"].items():
        print("orifice", lv, m["cells"], f"C {m['C_corner']:.4f} loss {m['loss_ratio']:.4f} FLsp {m['FL_sp']:.4f} kv {m['kv']:.2f} sig {m['sigma_i']:.3f}")
    for lift, t in R["trim"].items():
        for lv, m in t["meshes"].items():
            print("trim", lift, lv, m["cells"], f"kv {m['kv']:.2f} sig {m['sigma_i']:.3f} sigt {m['sigma_i_turb']:.3f} at x {m['x_min']*1e3:.1f} r {m['r_min']*1e3:.1f}")
    for nm, blk in (("orifice", o), ("trim", R["trim"]["full"])):
        c = blk.get("cav", {})
        for p in c.get("points", []):
            print(nm, f"x {p['x']:.3f} q {p['q_m3h']:.2f} vap {p['vap_mm3']:.2f} q/line {p.get('q_over_line', 0):.3f}")
        if "FL" in c: print(nm, "FL", round(c["FL"], 4), "kv", round(c["kv"], 3), "inc", c["x_incipient_bracket"])
