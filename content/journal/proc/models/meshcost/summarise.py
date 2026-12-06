"""Collect every run of the accuracy-per-hour study into results.json (Chmltech Online Journal, Vol. 106, Issue 31).

Reads cases/<name>/run.json + post.json (cavity), cases/hp_*/post.json + monitor.json + status.json (half-pipe), the
Issue 24 reactor mesh study (../stirred/results.json, or stirred_mesh_study.json in the download) and any desktop results
in desktop_results/*.json. Every number in the paper comes from results.json.
Usage: python3 summarise.py"""
import glob, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gci as G

CASES = os.path.join(HERE, "cases")
J = lambda p: json.load(open(p, encoding="utf-8"))
REF = {"umin": -0.3885698, "vmax": 0.3769447, "vmin": -0.5270771}


def loglog_fit(xs, ys):
    lx, ly = [math.log(x) for x in xs], [math.log(y) for y in ys]
    n = len(lx); mx, my = sum(lx) / n, sum(ly) / n
    b = sum((a - mx) * (c - my) for a, c in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
    return dict(slope=b, coef=math.exp(my - b * mx))


def interp_loglog(xs, ys, y_target):
    """x at which the piecewise log-log line through (xs, ys), ys falling, reaches y_target; None if not bracketed."""
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if (y0 - y_target) * (y1 - y_target) <= 0 and y0 != y1:
            t = (math.log(y_target) - math.log(y0)) / (math.log(y1) - math.log(y0))
            return math.exp(math.log(x0) + t * (math.log(x1) - math.log(x0)))
    return None


# ------------------------------------------------------------------ cavity
def cavity():
    fams = {}
    for fam in ("lu", "gw", "up"):
        runs = []
        for d in sorted(glob.glob(os.path.join(CASES, fam + "*")), key=lambda p: int(os.path.basename(p)[2:])):
            if not os.path.exists(os.path.join(d, "post.json")): continue
            r = J(os.path.join(d, "post.json"))
            runs.append(dict(name=r["name"], n=r["n"], cells=r["cells"], iterations=r["iterations"], cpu_s=r["cpu_s"],
                             zero_iteration_solves=r["zero_iteration_solves"], umin=r["umin"], umin_at=r["umin_at"],
                             vmax=r["vmax"], vmin=r["vmin"], err=r["err_weak"], dx_min=r["dx_min"]))
        fams[fam] = runs
    out = dict(reference=REF, families=fams, orders={}, triplets=[], cpu_for={}, cost_fit={}, study_cost={})
    for fam, runs in fams.items():
        out["orders"][fam] = [dict(n_coarse=a["n"], n_fine=b["n"], p=G.order_from_errors(a["err"]["umin"], b["err"]["umin"], b["n"] / a["n"]))
                              for a, b in zip(runs, runs[1:]) if a["err"]["umin"] and b["err"]["umin"]]
        for c3, c2, c1 in zip(runs, runs[1:], runs[2:]):
            for q in ("umin", "vmax", "vmin"):
                g = G.gci3(c1[q], c2[q], c3[q], c1["n"] / c2["n"], c2["n"] / c3["n"])
                true_err = abs((c1[q] - REF[q]) / REF[q])
                ext_err = abs((g["ext"] - REF[q]) / REF[q]) if g["ext"] is not None else None
                out["triplets"].append(dict(family=fam, q=q, ns=[c1["n"], c2["n"], c3["n"]], p=g["p"], gci=g["gci_fine"],
                                            ext=g["ext"], true_err=true_err, ext_err=ext_err, monotone=g["monotone"],
                                            covered=(g["gci_fine"] is not None and true_err <= g["gci_fine"])))
        big = [r for r in runs if r["n"] >= 80]
        if len(big) >= 2:
            out["cost_fit"][fam] = loglog_fit([r["cells"] for r in big], [r["cpu_s"] for r in big])
        cells, cpu, err = [r["cells"] for r in runs], [r["cpu_s"] for r in runs], [abs(r["err"]["umin"]) for r in runs]
        out["cpu_for"][fam] = {f"{t:g}": interp_loglog(cpu, err, t / 100) for t in (10, 5, 1, 0.5, 0.2)}
        out["cells_for"] = out.get("cells_for", {}); out["cells_for"][fam] = {f"{t:g}": interp_loglog(cells, err, t / 100) for t in (10, 5, 1, 0.5, 0.2)}
        if len(runs) >= 3:
            out["study_cost"][fam] = dict(finest=runs[-1]["n"], cpu_all=sum(r["cpu_s"] for r in runs[-3:]), cpu_finest=runs[-1]["cpu_s"])
    pts = {}
    for fam, runs in fams.items():
        if len(runs) >= 4:
            c3, c2, c1, c0 = runs[-4:]
            g = G.gci3(c1["umin"], c2["umin"], c3["umin"], 2, 2)
            pred = c1["umin"] + (c1["umin"] - c2["umin"]) / 2 ** g["p"] if g["p"] else None
            pts[fam] = dict(target=c0["n"], pred=pred, actual=c0["umin"], err=(pred - c0["umin"]) / abs(c0["umin"]) if pred is not None else None)
    out["prediction_test"] = pts
    tri = [t for t in out["triplets"] if t["gci"] is not None]
    so = [t for t in tri if t["family"] in ("lu", "gw")]; fo = [t for t in tri if t["family"] == "up"]
    out["coverage_second_order"] = dict(n=len(so), covered=sum(t["covered"] for t in so), ratio_max=max(t["true_err"] / t["gci"] for t in so),
                                        near=sum(1 for t in so if t["covered"] and t["true_err"] / t["gci"] >= 0.9),
                                        near_gw=sum(1 for t in so if t["family"] == "gw" and t["true_err"] / t["gci"] >= 0.9),
                                        gw_ratio_lo=min(t["true_err"] / t["gci"] for t in so if t["family"] == "gw"),
                                        gw_ratio_hi=max(t["true_err"] / t["gci"] for t in so if t["family"] == "gw"))
    out["coverage_first_order"] = dict(n=len(fo), covered=sum(t["covered"] for t in fo), p_near_zero=sum(1 for t in fo if t["p"] < 0.1),
                                       gci_min_near_zero=min((t["gci"] for t in fo if t["p"] < 0.1), default=None))
    out["coverage"] = dict(n=len(tri), covered=sum(t["covered"] for t in tri),
                           undefined=len(out["triplets"]) - len(tri),
                           ratio_max=max(t["true_err"] / t["gci"] for t in tri) if tri else None)
    return out


# ------------------------------------------------------------------ half-pipe
def halfpipe():
    jr = J(os.path.join(HERE, "..", "jacket", "results.json")) if os.path.exists(os.path.join(HERE, "..", "jacket", "results.json")) else J(os.path.join(HERE, "jacket_context.json"))
    runs = {}
    for d in sorted(glob.glob(os.path.join(CASES, "hp_*"))):
        if not os.path.exists(os.path.join(d, "status.json")): continue
        st, p, mon, cj = (J(os.path.join(d, f)) for f in ("status.json", "post.json", "monitor.json", "case.json"))
        if not st.get("converged"): continue
        nm = os.path.basename(d)
        runs[nm] = dict(name=nm, cells=p.get("ncells") or None, first=cj["first"], n_plane=cj["n_plane"], iterations=st["iterations"],
                        zero_iteration_solves=st["zero_iteration_solves"], cpu_s=mon[-1]["cpu_s"], h=p["h"], Nu=p["Nu_dh"], f=p["f"],
                        dp=p["dp_per_m_Pa"], yplus_max=p["walls"]["vessel"]["yplus_max"], yplus_mean=p["walls"]["vessel"]["yplus_mean"],
                        force_balance=p["force_balance"], thermal_cpu_s=(J(os.path.join(d, "thermal_time.json"))["cpu_s"]
                                                                          if os.path.exists(os.path.join(d, "thermal_time.json")) else None))
        # when h had settled for good (within 0.01% of its final value at every later check), and the CPU used to get
        # there: the stopping rule then adds a confirmation window of at least 1,000 iterations
        fin = mon[-1]["h"]; k = len(mon) - 1
        while k > 0 and abs(mon[k - 1]["h"] / fin - 1) < 1e-4: k -= 1
        runs[nm].update(it_settle=mon[k]["time"], cpu_settle_s=mon[k]["cpu_s"], growth=cj.get("growth"))
        if not runs[nm]["cells"]:
            import re
            ck = open(os.path.join(d, "log.checkMesh")).read(); runs[nm]["cells"] = int(re.search(r"cells:\s+(\d+)", ck).group(1))
    order = lambda k: -1 if k == "m1" else int(k)
    L = sorted((r for k, r in runs.items() if k.startswith("hp_L")), key=lambda r: order(r["name"][4:]))
    W = [r for k, r in runs.items() if k.startswith("hp_W")]
    if W and "hp_L1" in runs:      # level L1 is also the first-cell ladder's a = 1 point (same in-plane mesh and first cell)
        W.append(dict(runs["hp_L1"], name="hp_L1", ladder_point="W1"))
    W = sorted(W, key=lambda r: -r["first"])
    Gl = [r for k, r in runs.items() if k.startswith("hp_G")]
    if Gl and "hp_L1" in runs:
        Gl.append(dict(runs["hp_L1"], name="hp_L1", ladder_point="G1"))
    Gl = sorted(Gl, key=lambda r: -r["first"])
    trip = []
    for c3, c2, c1 in zip(L, L[1:], L[2:]):
        for q in ("h", "dp"):
            g = G.gci3(c1[q], c2[q], c3[q], G.ratio(c1["cells"], c2["cells"], 2), G.ratio(c2["cells"], c3["cells"], 2))
            trip.append(dict(q=q, names=[c1["name"], c2["name"], c3["name"]], p=g["p"], ext=g["ext"], gci=g["gci_fine"], monotone=g["monotone"],
                             converging=g["converging"], ea21=g["ea21"]))
    # first-cell sweep: change of h per halving of the first-cell height
    wsl = loglog_fit([r["first"] for r in W], [r["h"] for r in W]) if len(W) >= 2 else None
    corr = jr.get("correlations", {})
    best = {}
    for q in ("h", "dp"):
        ok = [t for t in trip if t["q"] == q and t["gci"] is not None]
        if ok:
            t = ok[-1]; best.update({f"{q}_ext": t["ext"], f"{q}_gci": t["gci"], f"{q}_p": t["p"], f"{q}_names": t["names"]})
    # test of the next-level prediction: from the three meshes before the finest, predict the finest
    pt = None
    if len(L) >= 4:
        c3, c2, c1, c0 = L[-4], L[-3], L[-2], L[-1]
        g = G.gci3(c1["h"], c2["h"], c3["h"], G.ratio(c1["cells"], c2["cells"], 2), G.ratio(c2["cells"], c3["cells"], 2))
        r = G.ratio(c0["cells"], c1["cells"], 2)
        pred = c1["h"] + (c1["h"] - c2["h"]) / r ** g["p"]
        pt = dict(from_names=[c3["name"], c2["name"], c1["name"]], target=c0["name"], pred=pred, actual=c0["h"], err=(pred - c0["h"]) / c0["h"],
                  gci_before=g["gci_fine"], ext_before=g["ext"], inside_band=abs(c0["h"] - c1["h"]) / c1["h"] <= g["gci_fine"])
    def growth(length, n, first):        # as models/jacket/meshes.growth
        if first * n >= length: return 1.0
        lo, hi = 1.0 + 1e-9, 3.0
        for _ in range(200):
            r = (lo + hi) / 2
            if first * (r ** n - 1) / (r - 1) > length: hi = r
            else: lo = r
        return r
    R0 = 0.0414                          # half-pipe radius (82.8 mm bore), jacket.HP_R
    wall_growth = [growth(0.6 * R0, W[0]["n_plane"][1], W[0]["first"]), growth(0.6 * R0, W[-1]["n_plane"][1], W[-1]["first"])] if W else None
    if best: best.update(h_gci3=best["h_gci"] * 3 / 1.25, dp_gci3=best["dp_gci"] * 3 / 1.25)
    return dict(L=L, W=W, G=Gl, triplets=trip, best=best, prediction_test=pt, wall_growth=wall_growth,
                first_cell_fit_G=loglog_fit([r["first"] for r in Gl], [r["h"] for r in Gl]) if len(Gl) >= 2 else None, first_cell_fit=wsl, issue26=jr["mesh_study"]["halfpipe"], correlations=corr.get("halfpipe", corr),
                cost_fit=loglog_fit([r["cells"] for r in L[-3:]], [r["cpu_s"] for r in L[-3:]]) if len(L) >= 3 else None)


# ------------------------------------------------------------------ reactor (Issue 24 data)
def reactor():
    p = os.path.join(HERE, "..", "stirred", "results.json")
    ms = J(p)["mesh_study"] if os.path.exists(p) else J(os.path.join(HERE, "stirred_mesh_study.json"))
    runs = ms["runs"]
    c1, c2, c3 = runs[2], runs[1], runs[0]
    out = dict(runs=runs, gci={}, issue24_gci=ms["gci"])
    for q in ("Np", "Nq", "eps_ratio"):
        out["gci"][q] = G.gci3(c1[q], c2[q], c3[q], G.ratio(c1["cells"], c2["cells"], 3), G.ratio(c2["cells"], c3["cells"], 3))
    g = out["gci"]["Np"]
    out["gci3_Np"] = g["gci_fine"] * 3 / 1.25
    r_next = (G.ratio(c1["cells"], c2["cells"], 3) + G.ratio(c2["cells"], c3["cells"], 3)) / 2
    out["next"] = dict(r=r_next, cells_est=c1["cells"] * r_next ** 3,
                       Np_pred=c1["Np"] + (c1["Np"] - c2["Np"]) / (r_next ** g["p"]) if g["p"] else None,
                       cpu_est=c1["cpu_s"] * (c1["cpu_s"] / c2["cpu_s"]))
    out["cost_fit"] = loglog_fit([r["cells"] for r in runs], [r["cpu_s"] for r in runs])
    return out


def desktop():
    res = {}
    for f in sorted(glob.glob(os.path.join(HERE, "desktop_results", "*.json"))):
        res[os.path.basename(f)[:-5]] = J(f)
    return res or None


def project(cells, err, cpu, p, dim, alpha, target):
    """Cells and CPU time for a target error beyond the last mesh, if the observed order p and cost exponent alpha hold."""
    n = cells * (err / target) ** (dim / p)
    return n, cpu * (n / cells) ** alpha


def desktop_plan(R):
    """The next level of each case, for the desktop package: cells, CPU time (from the cost growth of the two finest
    meshes run here), memory (from the peaks measured by mem_probe.py: the flow solver scaled linearly with cells, the
    jacket's Python temperature solve by a power law in cells; the larger of the two, since they run one after the other)
    and the value Richardson extrapolation predicts. The reactor's snappyHexMesh step is not covered and needs more."""
    cav, hp, rx = R["cavity"], R["halfpipe"], R["reactor"]
    M_ = J(os.path.join(HERE, "mem.json")) if os.path.exists(os.path.join(HERE, "mem.json")) else {}
    cells = lambda nm: next(r["cells"] for r in cav["families"]["lu"] + hp["L"] if r["name"] == nm)
    def lin(k1, k2):   # memory = a + b * cells through two measured runs (GB)
        n1, n2, m1, m2 = cells(k1), cells(k2), M_[f"solver_{k1}"], M_[f"solver_{k2}"]
        b_ = (m2 - m1) / (n2 - n1); return lambda n: m1 + b_ * (n - n1)
    mem_cav = lin("lu160", "lu320") if M_ else (lambda n: 0.3 + 1.5e-6 * n)
    mem_hp = lin("hp_L2", "hp_L3") if M_ else (lambda n: 0.3 + 1.5e-6 * n)
    th = [(cells(k[8:]), v) for k, v in M_.items() if k.startswith("thermal_")]
    thf = loglog_fit([c for c, _ in th], [v for _, v in th]) if len(th) >= 2 else None
    mem_th = (lambda n: thf["coef"] * n ** thf["slope"]) if thf else (lambda n: 0)
    plan = []
    mem = mem_cav
    for fam, lab in (("gw", "Cavity, packed toward the walls, 640 × 640"), ("lu", "Cavity, uniform, 640 × 640")):
        r = cav["families"][fam]
        a, b = r[-2], r[-1]
        t = [x for x in cav["triplets"] if x["family"] == fam and x["q"] == "umin"][-1]
        # value one level finer if the order holds: phi_next = phi1 + (phi1 - phi2) / r^p
        pred = b["umin"] + (b["umin"] - a["umin"]) / 2 ** t["p"]
        err = (abs(cav["reference"]["umin"]) - abs(pred)) / abs(cav["reference"]["umin"])
        n = 4 * b["cells"]
        plan.append(dict(name=fam + str(2 * b["n"]), label=lab.replace("640 × 640", f"{2 * b['n']} × {2 * b['n']}"), cells=n, estimate_cells=False, cpu_est=b["cpu_s"] * b["cpu_s"] / a["cpu_s"], mem_gb=mem(n),
                         pred=pred, pred_err=err, pred_txt=f"u min {pred:.5f}, {abs(err) * 100:.3f}% from the benchmark".replace("-", "−")))
    dc = J(os.path.join(HERE, "desktop_cells.json")) if os.path.exists(os.path.join(HERE, "desktop_cells.json")) else {}
    L = hp["L"]; a, b = L[-2], L[-1]
    p = hp["best"]["h_p"]; r = G.ratio(b["cells"], a["cells"], 2)
    pred = b["h"] + (b["h"] - a["h"]) / r ** p
    nm = "hp_L" + str(int(b["name"][4:]) + 1)
    n = dc.get(nm, b["cells"] * r ** 2)
    pred = b["h"] + (b["h"] - a["h"]) / G.ratio(n, b["cells"], 2) ** p
    plan.append(dict(name=nm, label="Half-pipe jacket, level " + nm[4:], cells=n,
                     estimate_cells=nm not in dc, cpu_est=b["cpu_s"] * b["cpu_s"] / a["cpu_s"], mem_gb=max(mem_hp(n), mem_th(n)),
                     mem_solver_gb=mem_hp(n), mem_thermal_gb=mem_th(n), pred=pred,
                     pred_txt=f"h about {pred:,.0f} W/m²K"))
    nx = rx["next"]
    plan.append(dict(name="pbt_xfine", label="Stirred reactor, extra-fine", cells=nx["cells_est"], estimate_cells=True, background_cells=dc.get("pbt_xfine_background"),
                     cpu_est=nx["cpu_est"],
                     mem_gb=mem_hp(nx["cells_est"]), mem_solver_gb=mem_hp(nx["cells_est"]), pred=nx["Np_pred"], pred_txt=f"Np about {nx['Np_pred']:.3f}"))
    for p_ in plan: p_["mem_measured"] = bool(M_)
    R["memory"] = dict(measured=M_, thermal_fit=thf)
    return plan


def alpha2(a, b):
    """Growth of CPU time with cells between the two finest meshes: t ∝ N^alpha."""
    return math.log(b["cpu_s"] / a["cpu_s"]) / math.log(b["cells"] / a["cells"])


def summary(R):
    """CPU time to reach 10%, 5% and 1% error against the best estimate of the exact value (the benchmark for the cavity,
    the extrapolated value for the jacket and the reactor). Inside the meshes run: log-log interpolation between runs.
    Beyond the finest mesh: one projection method everywhere (and in the appendix script and Table 6): the observed order
    of the finest meshes and the cost growth between the two finest meshes. The spread shown with each projection takes
    the other defensible choices: the cost growth fitted over the three finest meshes, the order of the next-coarser
    meshes and, for first-order upwind, its formal order of 1."""
    cav, hp, rx = R["cavity"], R["halfpipe"], R["reactor"]
    rows = []
    def row(lab, pts, ps, dim, alphas, basis):
        cpu, proj, spread = {}, {}, {}
        for t in ("10", "5", "1"):
            tt = float(t) / 100
            v = interp_loglog([c for _, _, c in pts], [e for _, e, _ in pts], tt)
            if v is None and pts[0][1] <= tt: v = pts[0][2]
            if v is None:
                c1, e1, t1 = pts[-1]
                v = project(c1, e1, t1, ps[0], dim, alphas[0], tt)[1]; proj[t] = True
                alls = [project(c1, e1, t1, p, dim, a, tt)[1] for p in ps for a in alphas]
                spread[t] = [min(alls), max(alls)]
            cpu[t] = v
        return dict(label=lab, cpu=cpu, projected=proj, spread=spread, basis=basis, p=ps, alpha=alphas, dim=dim)
    for fam, lab in (("gw", "Cavity, packed toward the walls"), ("lu", "Cavity, uniform"), ("up", "Cavity, first-order upwind")):
        runs = cav["families"][fam]
        ps = [cav["orders"][fam][-1]["p"], cav["orders"][fam][-2]["p"]] + ([1.0] if fam == "up" else [])
        rows.append(row(lab, [(r["cells"], abs(r["err"]["umin"]), r["cpu_s"]) for r in runs], ps, 2,
                        [alpha2(runs[-2], runs[-1]), cav["cost_fit"][fam]["slope"]], "error against the benchmark"))
    L, ext = hp["L"], hp["best"]["h_ext"]
    hps = [t["p"] for t in hp["triplets"] if t["q"] == "h" and t["p"]]
    rows.append(row("Jacket h (periodic slice)", [(r["cells"], abs(r["h"] - ext) / ext, r["cpu_s"]) for r in L], [hps[-1], hps[-2]], 2,
                    [alpha2(L[-2], L[-1]), hp["cost_fit"]["slope"]], "change from the extrapolated value"))
    rr, ext = rx["runs"], rx["gci"]["Np"]["ext"]
    rows.append(row("Reactor Np (3D sector)", [(r["cells"], abs(r["Np"] - ext) / ext, r["cpu_s"]) for r in rr], [rx["gci"]["Np"]["p"]], 3,
                    [alpha2(rr[-2], rr[-1]), rx["cost_fit"]["slope"]], "change from the extrapolated value"))
    return dict(cost_rows=rows)


if __name__ == "__main__":
    R = dict(hardware=dict(cpu="Intel Xeon @ 2.30 GHz (cloud workspace), 2 cores shared, 7 GB memory; every run on one core",
                           openfoam="OpenFOAM v1912 (Debian/Ubuntu openfoam package)"),
             cavity=cavity(), halfpipe=halfpipe(), reactor=reactor(), desktop=desktop())
    R["summary"] = summary(R)
    R["desktop_plan"] = desktop_plan(R)
    json.dump(R, open(os.path.join(HERE, "results.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("results.json written")
