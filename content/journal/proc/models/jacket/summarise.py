"""Collect every jacket case into results.json (Chmltech Online Journal, Vol. 106, Issue 26).

Usage: python3 summarise.py
Reads cases/<name>/post.json, monitor.json, status.json and the checkMesh logs; adds the published correlations, the
mesh studies (Celik et al. 2008 grid convergence index), the second-model check, and the overall coefficient and
cooling capacity of R-101 with each jacket, computed with the jacket post's own formulas.
"""
import gzip, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import jacket as J, post as P

CASES = os.path.join(HERE, "cases")
FAM = {"plain": "Plain jacket, spiral baffle", "dimple": "Dimple jacket", "halfpipe": "Half-pipe coil jacket"}
POSTROW = {"plain": 0, "dimple": 1, "halfpipe": 2}


def gci(f1, f2, f3, r21, r32):
    """Celik et al. (2008); 1 = fine. Returns order, extrapolated value and GCI_fine (fraction)."""
    e21, e32 = f2 - f1, f3 - f2
    out = dict(r21=r21, r32=r32, change_fine_medium=(f1 - f2) / f2, change_medium_coarse=(f2 - f3) / f3)
    if e21 == 0 or e32 / e21 <= 0:
        out.update(monotonic=False, converging=False, p=None, extrapolated=None, gci_fine=None); return out
    if abs(e32) <= abs(e21):
        out.update(monotonic=True, converging=False, p=None, extrapolated=None, gci_fine=None); return out
    s = math.copysign(1, e32 / e21); p = 2.0
    for _ in range(300):
        q = math.log((r21 ** p - s) / (r32 ** p - s)); p = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
    ext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    out.update(monotonic=True, converging=True, p=p, extrapolated=ext, gci_fine=1.25 * abs((f1 - f2) / f1) / (r21 ** p - 1))
    return out


def checkmesh(case):
    p = os.path.join(case, "log.checkMesh")
    if os.path.exists(p): s = open(p).read()
    elif os.path.exists(p + ".gz"): s = gzip.open(p + ".gz", "rt").read()     # as shipped in the model zip
    else: return {}
    g = lambda pat: (float(re.search(pat, s).group(1)) if re.search(pat, s) else None)
    return dict(cells=int(g(r"cells:\s+(\d+)") or 0), max_nonortho=g(r"non-orthogonality Max:\s+([\d.eE+-]+)"),
                max_skew=g(r"Max skewness = ([\d.eE+-]+)"), max_aspect=g(r"Max aspect ratio[ =:]+([\d.eE+-]+)"),
                mesh_ok="Mesh OK" in s, failed_checks=re.findall(r"\*\*\*(.+?)[,.]", s))


def one(name):
    case = os.path.join(CASES, name)
    pj = os.path.join(case, "post.json")
    if not os.path.exists(pj): return None
    r = json.load(open(pj)); st = json.load(open(os.path.join(case, "status.json"))) if os.path.exists(os.path.join(case, "status.json")) else {}
    mon = json.load(open(os.path.join(case, "monitor.json")))
    meta = json.load(open(os.path.join(case, "case.json")))
    last5 = mon[-5:] if len(mon) >= 5 else mon
    drift = dict(Nu=abs(last5[-1]["Nu_dh"] / last5[0]["Nu_dh"] - 1), f=abs(last5[-1]["f"] / last5[0]["f"] - 1),
                 dp=abs(last5[-1]["dp_per_m_Pa"] / last5[0]["dp_per_m_Pa"] - 1))
    osc = None
    if st.get("converged") is False and len(mon) >= 20:      # limit cycle: mean and band of the last 20 segments
        tail = mon[-20:]
        mean = lambda k: sum(t[k] for t in tail) / len(tail)
        osc = dict(segments=20, Nu=mean("Nu_dh"), h=mean("h"), f=mean("f"), dp=mean("dp_per_m_Pa"),
                   Nu_min=min(t["Nu_dh"] for t in tail), Nu_max=max(t["Nu_dh"] for t in tail),
                   dp_min=min(t["dp_per_m_Pa"] for t in tail), dp_max=max(t["dp_per_m_Pa"] for t in tail))
        r = dict(r, Nu_dh=osc["Nu"], h=osc["h"], dp_per_m_Pa=osc["dp"], f_dp=2 * r["dh"] * osc["dp"] / J.RHO / r["ub"] ** 2)
    last5 = mon[-5:]
    AX = ("Uz", "k", "omega", "epsilon")
    resid = dict(axial_turb_max=max(v for k, v in mon[-1]["residuals"].items() if k in AX),
                 cross_max=max(v for k, v in mon[-1]["residuals"].items() if k not in AX),
                 cross_max_components=sorted(k for k, v in mon[-1]["residuals"].items() if k not in AX),
                 cross_range_all_segments=[min(max(m_["residuals"].get(c, 0) for c in ("Ux", "Uy")) for m_ in mon),
                                           max(max(m_["residuals"].get(c, 0) for c in ("Ux", "Uy")) for m_ in mon)])
    bands = dict(Nu=[min(m_["Nu_dh"] for m_ in last5), max(m_["Nu_dh"] for m_ in last5)],
                 dp=[min(m_["dp_per_m_Pa"] for m_ in last5), max(m_["dp_per_m_Pa"] for m_ in last5)],
                 dp_all_after_500=[min(m_["dp_per_m_Pa"] for m_ in mon if m_["time"] >= 500), max(m_["dp_per_m_Pa"] for m_ in mon if m_["time"] >= 500)])
    return dict(name=name, oscillating=osc, residual_detail=resid, bands_last5=bands, ub_check=r.get("ub_check"),
                section=dict(L=meta["L"], width=meta.get("width"), posts=len(meta.get("posts", []))), family=meta["family"], level=meta["level"], model=meta["model"], cells=r["ncells"],
                iterations=int(r["time"]), cpu_s=mon[-1]["cpu_s"], converged=st.get("converged"),
                zero_iteration_solves=st.get("zero_iteration_solves"), residuals=mon[-1]["residuals"], drift_last_1000=drift,
                Re=r["Re"], ub=r["ub"], dh=r["dh"], Nu=r["Nu_dh"], h=r["h"], f=r["f"], f_dp=r.get("f_dp"),
                dp_per_m=r["dp_per_m_Pa"], force_balance=r["force_balance"], walls=r["walls"],
                h_local_min=r["h_local_min"], h_local_max=r["h_local_max"], thermal_iterations=r["iterations"],
                thermal_residual=r["residual"], mesh=checkmesh(case), first_cell=meta["first"])


def area_fraction(fam, g):
    """Share of the wetted vessel wall that passes heat to the coolant: the covered part plus the uncovered strips
    (between half-pipe turns, under baffles and weld posts) acting as fins in the 12 mm wall, fed from the batch side."""
    cov = g[fam]["covered"]
    u_batch = 1 / (1 / J.POST["H_I"] + J.POST["R_FOUL"] / 2)            # batch film and half the fouling feed the strip
    m = math.sqrt(u_batch / (J.WALL_K * J.WALL_T))
    half = {"plain": J.PJ_BAFFLE_T / 2, "halfpipe": (J.HP_PITCH - J.HP_ID) / 2, "dimple": J.DJ_POST_D / 2}[fam]
    eta = math.tanh(m * half) / (m * half)
    return dict(covered=cov, fin_half_width=half, fin_m=m, fin_efficiency=eta, effective=cov + eta * (1 - cov))


def path_length(fam):
    """Length of the coolant path over the wetted height, m: the helix of the half-pipe, the spiral channel of the
    baffled plain jacket (mean channel diameter, one turn per baffle pitch). None for the dimple jacket, whose
    serpentine zone layout is not fixed here."""
    if fam == "halfpipe":
        return J.geometry()["halfpipe"]["length"]
    if fam == "plain":
        turns = J.H_WET / (J.PJ_PITCH + J.PJ_BAFFLE_T)
        return turns * math.pi * (J.D_O + J.PJ_GAP)
    return None


def main():
    g = J.geometry(); corr = J.correlations()
    res = dict(water=J.WATER, post=dict(rows=J.post_rows(), H_I=J.POST["H_I"], R_WALL=J.POST["R_WALL"], R_FOUL=J.POST["R_FOUL"],
               A_J=J.A_J, W_FLOW=J.POST["W_FLOW"], T_B=J.POST["T_B"], T_IN=J.T_IN, Q_GEN=J.POST["Q_GEN"], Q_RXN=J.POST["Q_RXN"],
               MCP=J.POST["MCP"]),
               geometry=g, correlations=corr, cases={}, validation={}, mesh_study={}, second_model={}, duty={})
    for name in sorted(os.listdir(CASES)):
        a = one(name)
        if a: res["cases"][name] = a
    # validation: circular pipe against Gnielinski and Petukhov
    v = res["cases"].get("pipe_medium")
    if v:
        re_ = v["Re"]
        res["validation"] = dict(Re=re_, Nu_cfd=v["Nu"], Nu_gnielinski=J.nu_gnielinski(re_, J.PR), Nu_db=J.nu_dittus_boelter(re_, J.PR),
                                 f_cfd=v["f"], f_petukhov=J.f_petukhov(re_),
                                 dNu_gn=v["Nu"] / J.nu_gnielinski(re_, J.PR) - 1, df=v["f"] / J.f_petukhov(re_) - 1,
                                 h_local_spread=(v["h_local_max"] - v["h_local_min"]) / v["h"])
    # mesh studies
    for fam, dim in (("halfpipe", 2), ("plain", 2), ("dimple", 3)):
        runs = [res["cases"].get(f"{fam}_{l}") for l in ("coarse", "medium", "fine")]
        if not all(runs): continue
        if runs[0]["converged"] is False:      # coarse level never reached a steady state: two-level study only
            N = [r["cells"] for r in runs[1:]]
            res["mesh_study"][fam] = dict(two_level=True, failed=dict(level="coarse", cells=runs[0]["cells"], iterations=runs[0]["iterations"],
                                                                     oscillation=runs[0]["oscillating"]),
                                          levels=[dict(level=r["level"], cells=r["cells"], Nu=r["Nu"], h=r["h"], f=r["f"], dp=r["dp_per_m"],
                                                       first=r["first_cell"], iterations=r["iterations"], cpu_s=r["cpu_s"]) for r in runs[1:]],
                                          gci={q: dict(r21=(N[1] / N[0]) ** (1 / dim), change_fine_medium=runs[2][q] / runs[1][q] - 1,
                                                       change_medium_coarse=None, monotonic=None, converging=False, p=None,
                                                       extrapolated=None, gci_fine=None) for q in ("Nu", "f", "dp_per_m")})
            continue
        N = [r["cells"] for r in runs]
        r21, r32 = (N[2] / N[1]) ** (1 / dim), (N[1] / N[0]) ** (1 / dim)
        res["mesh_study"][fam] = dict(levels=[dict(level=r["level"], cells=r["cells"], Nu=r["Nu"], h=r["h"], f=r["f"], dp=r["dp_per_m"],
                                                   first=r["first_cell"], iterations=r["iterations"], cpu_s=r["cpu_s"]) for r in runs],
                                      gci={q: gci(runs[2][q], runs[1][q], runs[0][q], r21, r32) for q in ("Nu", "f", "dp_per_m")})
    sm = res["cases"].get("halfpipe_medium_LaunderSharmaKE"); base = res["cases"].get("halfpipe_medium")
    if sm and base:
        res["second_model"] = dict(Nu=sm["Nu"], h=sm["h"], f=sm["f"], dNu=sm["Nu"] / base["Nu"] - 1, df=sm["f"] / base["f"] - 1,
                                   iterations=sm["iterations"])
    # duty: CFD h (finest converged mesh) into the post's overall coefficient and capacity
    for fam in ("plain", "dimple", "halfpipe"):
        best = next((res["cases"].get(f"{fam}_{l}") for l in ("fine", "medium", "coarse") if res["cases"].get(f"{fam}_{l}")), None)
        if not best: continue
        row = J.post_rows()[POSTROW[fam]]
        af = area_fraction(fam, g)
        h = best["h"]
        u_full = J.u_of(h)
        u_eff = u_full * af["effective"]
        q = J.capacity(u_eff * J.A_J)
        corr_h = corr[fam].get("h_gnielinski")
        res["duty"][fam] = dict(name=FAM[fam], level=best["level"], h_cfd=h, h_post=row["hj"], h_gnielinski=corr_h,
                                h_db=corr[fam]["h_db"], h_vs_post=h / row["hj"] - 1, area=af, u_cfd=u_eff, u_cfd_full_area=u_full,
                                u_post=row["u"], q_cfd=q, q_post=row["q"], t_add_cfd=J.POST["Q_RXN"] * 1e6 / q / 3600,
                                t_add_post=row["t"], v=g[fam]["v"], v_post=row["vel"], Re=g[fam]["Re"],
                                dp_per_m=best["dp_per_m"], path_length=path_length(fam), Nu=best["Nu"], cells=best["cells"],
                                f_cfd=best["f_dp"], f_petukhov=J.f_petukhov(g[fam]["Re"]),
                                h_gnielinski_curved=corr[fam].get("h_gnielinski_curved"), h_db_curved=corr[fam].get("h_db_curved"),
                                dp_total=best["dp_per_m"] * path_length(fam) if path_length(fam) else None)
    lh = corr["plain_unbaffled"]["h"]
    af = area_fraction("plain", g)
    u_l = J.u_of(lh)                          # no baffle: the whole wall is covered
    res["unbaffled"] = dict(h=lh, Re=corr["plain_unbaffled"]["Re"], u=u_l, q=J.capacity(u_l * J.A_J),
                            t_add=J.POST["Q_RXN"] * 1e6 / J.capacity(u_l * J.A_J) / 3600)
    v = json.load(open(os.path.join(HERE, "validation.json"))) if os.path.exists(os.path.join(HERE, "validation.json")) else None
    if v: res["validation"]["laminar"] = v
    res["hardware"] = dict(baffle_t=J.PJ_BAFFLE_T, hp_wall=J.HP_WALL, hp_od=J.HP_OD, weld_gap=J.HP_WELD_GAP, inlet_d=0.0525,
                           post_hj=[r_["hj"] for r_ in J.post_rows()], post_vel=[r_["vel"] for r_ in J.post_rows()])
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    r = main()
    print(json.dumps({k: r[k] for k in ("validation", "mesh_study", "second_model", "duty")}, indent=1, default=str)[:6000])
