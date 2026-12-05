"""Chmltech Online Journal, Vol. 106, Issue 27: A Flow Solver in the Browser: The Lattice Boltzmann Method Behind the
Live CFD Figures (Dec 5 2026).

The engine is assets/js/cfd-lbm.js (D2Q9, two-relaxation-time collision with magic parameter 1/4, halfway bounce-back,
Zou-He inlet, zero-gradient outlet with a sponge, optional pressure outlet, momentum-exchange force), the solver behind
the live figures of CFD series Part 1. It is explained, verified on channel flow and validated on the lid-driven cavity
and the cylinder wake with fresh Node runs. Every number in the text comes from
content/journal/proc/models/lbm/results.json (summarise.py, from the runs of cases.js); placeholders <<name>> are filled
by V below."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "lbm")
RES = json.load(open(os.path.join(MOD, "results.json")))
P, C, CY, M, S, REF = (RES[k] for k in ("poiseuille", "cavity", "cylinder", "mach", "stability", "reference"))
TN, TB = RES["throughput_node"], RES["throughput_browser"]

PUBLISHED = "2026-12-05"
SLUG = "a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig2-live": "lbm27"}


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=1): return f"{abs(x) * 100:.{d}f}%"
def sgn(x, d=1):
    if round(abs(x) * 100, d) == 0 and x != 0: d += 1
    return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def sci(x, d=1):
    m, e = f"{x:.{d}e}".split("e"); return f"{m} × 10" + str(int(e)).translate(SUP)
def g3(x): return f"{x:.3g}"


V = {}
# ---- Poiseuille -------------------------------------------------------------------------------------------------------
for tag in ("m14", "m316", "bgk"):
    for r in P[tag]["runs"]:
        V[f"p{tag}_e{r['H']}"] = sci(r["l2"])
    V[f"p{tag}_o"] = " and ".join(f(o, 2) for o in P[tag]["order_l2"])
    V[f"p{tag}_off"] = f(sum(P[tag]["offset_times_H"]) / len(P[tag]["offset_times_H"]), 4)
    V[f"p{tag}_rho"] = pc(max(r["rho_dev_max"] for r in P[tag]["runs"]), 2)
_o14 = sum(P["m14"]["offset_times_H"]) / len(P["m14"]["offset_times_H"])
V["p16_off"] = f(_o14 / 16, 4); V["p16_w"] = pc(2 * _o14 / 16 / 16, 2)
V["pois_ma"] = f(max(r["Ma"] for r in P["m14"]["runs"]), 3)
V["p_ratio816"] = f(P["m14"]["runs"][0]["l2"] / P["m316"]["runs"][0]["l2"], 0)
V["p_ratio3232"] = f(P["m14"]["runs"][-1]["l2"] / P["m316"]["runs"][-1]["l2"], 0)
TS = P["tau_sweep"]
o14 = [r["offset_times_H"] for r in TS["m14"]]; obg = [r["offset_times_H"] for r in TS["bgk"]]
V["ts14_lo"], V["ts14_hi"] = f(min(o14), 4), f(max(o14), 4)
V["tsbg_lo"], V["tsbg_hi"] = f(min(obg), 3), f(max(obg), 3)
V["ts_taus"] = ", ".join(f"{r['tau']:g}" for r in TS["m14"])
_bmax = max(TS["bgk"], key=lambda r: r["offset_times_H"])
V["tsbg_maxtau"] = f"{_bmax['tau']:g}"; V["tsbg_maxwidth"] = f(2 * _bmax["offset_times_H"] / 16, 3)
V["tsbg_maxpc"] = pc(2 * _bmax["offset_times_H"] / 16 / 16, 1)
FT = P["offset_fit"]
V.update(fit_slope=f(FT["slope"], 3), fit_zero=f(FT["zero_at_magic"], 4), fit_n=str(FT["points"]))
AP = {(a["H"], a["magic"]): a["rel_rms"] for a in P["appendix"]}
V.update(app14_8=sci(AP[(8, 0.25)], 2), app14_32=sci(AP[(32, 0.25)], 2), app316=sci(max(v for (h, m), v in AP.items() if m != 0.25), 0))
V["app_o"] = f(math.log(AP[(8, 0.25)] / AP[(32, 0.25)]) / math.log(4), 2)

# ---- Cavity -----------------------------------------------------------------------------------------------------------
C1, C2, OF = C["100"], C["1000"], C["openfoam_part3"]
V["ghia_umin"] = f(REF["ghia100_umin"], 4)
for r in C1["runs"]:
    V[f"c1_u{r['N']}"] = f(r["umin"]["value"], 4); V[f"c1_e{r['N']}"] = sgn(r["err"]["umin"], 2)
    V[f"c1_t{r['N']}"] = f(r["lidTimes"], 0); V[f"c1_cpu{r['N']}"] = f(r["cpu"], 0)
for r in C2["runs"]:
    N = r["N"]
    V.update({f"c2_u{N}": f(r["umin"]["value"], 4), f"c2_eu{N}": sgn(r["err"]["umin"], 2), f"c2_evx{N}": sgn(r["err"]["vmax"], 2),
              f"c2_evn{N}": sgn(r["err"]["vmin"], 2), f"c2_t{N}": f(r["lidTimes"], 0), f"c2_cpu{N}": f(r["cpu"] / 60, 1),
              f"c2_tau{N}": f(r["tau"], 4), f"c2_vx{N}": f(r["vmax"]["value"], 4), f"c2_vn{N}": f(r["vmin"]["value"], 4)})
c1N, c2N = C1["runs"][-1]["N"], C2["runs"][-1]["N"]
V["c1N"], V["c2N"], V["c2N0"] = str(c1N), str(c2N), str(C2["runs"][0]["N"])
V["c1_ord"] = " and ".join(f(o["umin"], 1) for o in C1["orders"] if o["umin"] is not None)
V["c2_ord"] = " and ".join(f(o["umin"], 1) for o in C2["orders"] if o["umin"] is not None)
B = REF["botella1000"]
V.update(bp_umin=f(B["umin"]["value"], 4), bp_vmax=f(B["vmax"]["value"], 4), bp_vmin=f(B["vmin"]["value"], 4))
for key, rich in (("c1", C1["richardson_umin"]), ("c2", C2["richardson_umin"])):
    if rich and rich.get("p"):
        V.update({f"{key}_rp": f(rich["p"], 1), f"{key}_rext": f(rich["extrapolated"], 4), f"{key}_rerr": sgn(rich["err_ext"], 2),
                  f"{key}_gci": pc(rich["gci_fine"], 2)})
    else:
        V.update({f"{key}_rp": "not defined", f"{key}_rext": "not defined", f"{key}_rerr": "not defined", f"{key}_gci": "not defined"})
_of = {o["n"]: o for o in OF}
V["of_list"] = ", ".join(f"{o['n']} × {o['n']}" for o in OF)
V["of_errs"] = ", ".join(pc(o["umin_err"], 2) for o in OF)
_ofm = min(OF, key=lambda o: abs(o["n"] - c2N))
V.update(of_n=str(_ofm["n"]), of_e=pc(_ofm["umin_err"], 2), of_cpu=f(_ofm["cpu_s"], 0) if _ofm.get("cpu_s") else "—")
_of2 = min(OF, key=lambda o: abs(o["n"] - C2["runs"][0]["N"]))
V.update(of_n0=str(_of2["n"]), of_e0=pc(_of2["umin_err"], 2))
V["c2_rho"] = pc(max(r["rho_dev_max"] for r in C2["runs"]), 1)
for r in C2["runs"]: V[f"c2_eua{r['N']}"] = pc(r["err"]["umin"], 1 if abs(r["err"]["umin"]) > 0.05 else 2)
V["ghia_cubic"] = f(C["ghia100_cubic_min"]["umin"], 4)
V["cav_chg"] = sci(C["change_per_1000_at_stop_max"], 0)
V["pois_chg"] = sci(P["change_at_stop_max"], 0)
EO = {e["N"]: e for e in C["engine_over_openfoam"]}
V.update(eo64=f(EO[64]["ratio"], 0), eo128=f(EO[128]["ratio"], 0), eo_of64=str(EO[64]["of_n"]), eo_of128=str(EO[128]["of_n"]))
V["of_ord"] = ", ".join(f(o, 1) for o in C["openfoam_orders"])

# ---- Mach -------------------------------------------------------------------------------------------------------------
MR = {r["U"]: r for r in M["runs"]}
V.update(m_k=f(M["fit"]["rel_per_Ma2"], 3), m_kpc=pc(M["fit"]["rel_per_Ma2"], 1), m_lim=f(M["fit"]["umin_incompressible"], 4),
         m_d01=pc(MR[0.1]["dev_from_limit"], 2), m_d02=pc(MR[0.2]["dev_from_limit"], 1), m_d0025=pc(MR[0.025]["dev_from_limit"], 2),
         m_ma01=f(MR[0.1]["Ma"], 3), m_ma02=f(MR[0.2]["Ma"], 3), m_rho02=pc(MR[0.2]["rho_dev_max"], 1), m_rho01=pc(MR[0.1]["rho_dev_max"], 1))

# ---- Cylinder ---------------------------------------------------------------------------------------------------------
R4, R10 = CY["40"], CY["100"]
for Re, Rr in (("40", R4), ("100", R10)):
    for k, r in Rr["runs"].items():
        t = k.replace(f"cyl_Re{Re}_", "").lower()   # d12_h8, d16_h8, d12_h16
        V[f"y{Re}_cd_{t}"] = f(r["Cd"], 3)
        if r.get("Lw_D") is not None: V[f"y{Re}_lw_{t}"] = f(r["Lw_D"], 2)
        if r.get("St") is not None: V[f"y{Re}_st_{t}"] = f(r["St"], 4); V[f"y{Re}_sts_{t}"] = f(r["StSineFit"], 4)
        V[f"y{Re}_tau_{t}"] = f(r["tau"], 3); V[f"y{Re}_cpu_{t}"] = f(r["cpu"] / 60, 1)
    z = Rr["zero_blockage"]
    NM = {"Cd": "cd", "St": "st", "Lw_D": "lw"}
    for q in z: V[f"y{Re}_z{NM[q]}"] = f(z[q], 4 if q == "St" else 3)
    for q, v in Rr["grid_change_D12_to_D16"].items(): V[f"y{Re}_g{NM[q]}"] = sgn(v, 1)
V.update(dc_cd=f(REF["dc40"]["Cd"], 3), dc_lw=f(REF["dc40"]["Lw_D"], 3), w_st=f(REF["w88_St100"], 4), pg_cd=f(REF["pg07_Cd100"], 2))
V["y40_zcd_vs"] = sgn(R4["zero_blockage"]["Cd"] / REF["dc40"]["Cd"] - 1)
if "Lw_D" in R4["zero_blockage"]: V["y40_zlw_vs"] = sgn(R4["zero_blockage"]["Lw_D"] / REF["dc40"]["Lw_D"] - 1)
V["y100_zcd_vs"] = sgn(R10["zero_blockage"]["Cd"] / REF["pg07_Cd100"] - 1)
V["y100_zst_vs"] = sgn(R10["zero_blockage"]["St"] / REF["w88_St100"] - 1)
G4 = REF["gbl40"]; V.update(gbl_cd=f(G4["Cd"], 3), gbl_lw=f(G4["Lw_D"], 3))
V["y40_zcd_vsg"] = sgn(R4["zero_blockage"]["Cd"] / G4["Cd"] - 1); V["y40_zlw_vsg"] = sgn(R4["zero_blockage"]["Lw_D"] / G4["Lw_D"] - 1)
Z4, Z10 = R4["zero_blockage_refined"], R10["zero_blockage_refined"]
V.update(y40_rcd=f(Z4["Cd"], 2), y40_rlw=f(Z4["Lw_D"], 2), y100_rcd=f(Z10["Cd"], 2),
         y40_rcd_vsg=sgn(Z4["Cd"] / G4["Cd"] - 1, 0), y40_rlw_vsg=sgn(Z4["Lw_D"] / G4["Lw_D"] - 1, 0), y100_rcd_vs=sgn(Z10["Cd"] / REF["pg07_Cd100"] - 1, 0))
V["y100_cdsd"] = f(R10["runs"]["cyl_Re100_D12_H8"]["Cd_sd"], 3)
V["y100_cl"] = f(R10["runs"]["cyl_Re100_D12_H8"]["ClAmp"], 2)

# ---- Stability and speed ----------------------------------------------------------------------------------------------
stab_ok = [r for r in S if r["stable"]]; stab_bad = [r for r in S if not r["stable"]]
V["st_n"], V["st_bad"] = str(len(S)), str(len(stab_bad))
V["st_taumin_ok"] = f(min(r["tau"] for r in stab_ok), 4)
V["st_taumax_bad"] = f(max(r["tau"] for r in stab_bad), 4) if stab_bad else "none"
V["st_Ds"] = ", ".join(str(d) for d in sorted({r["D"] for r in S}))
V["st_Res"] = ", ".join(str(d) for d in sorted({r["Re"] for r in S}))
_badlist = sorted(stab_bad, key=lambda r: (r["D"], r["Re"]))
# compact: for each D the lowest Reynolds number that diverged (every higher one diverged too: checked)
_bylo = {}
for D in sorted({r["D"] for r in S}):
    rs = sorted((r for r in S if r["D"] == D), key=lambda r: r["Re"]); bad = [r["Re"] for r in rs if not r["stable"]]
    if bad: assert all(not r["stable"] for r in rs if r["Re"] >= bad[0]), "map not monotone in Re"; _bylo.setdefault(bad[0], []).append(D)
V["st_badlist"] = "; ".join(f"D = {' and '.join(map(str, Ds))} from Re {Re}" for Re, Ds in sorted(_bylo.items())) if _bylo else "none"
# the live figure's cylinder (d = 10, u = 0.1) at the top of its slider (Re 150): tau
V["live_tau150"] = f(3 * 0.1 * 10 / 150 + 0.5, 4)
_l160 = [r for r in S if r["D"] == 10 and r["Re"] == 160]
assert _l160 and _l160[0]["stable"], "live figure case must be stable"
V["live160_tau_next"] = f([r for r in S if r["D"] == 10 and r["Re"] == 200][0]["tau"], 4)
_d10 = [r for r in S if r["D"] == 10]
V["st_d10_ok"] = ", ".join(str(r["Re"]) for r in _d10 if r["stable"]) or "none"
TNR = TN["runs"] if isinstance(TN, dict) and "runs" in TN else TN
for i, r in enumerate(TNR): V[f"tn{i}"] = f(r["mnups"], 1); V[f"tn{i}_grid"] = f"{r['nx']} × {r['ny']}"
for i, r in enumerate(TB["runs"]):
    V[f"tb{i}"] = f(r["mnups"], 1); V[f"tb{i}_ms"] = f(r["ms_per_step"], 2); V[f"tb{i}_spf"] = str(r["steps_per_frame_9ms"])
    V[f"tb{i}_grid"] = f"{r['nx']} × {r['ny']}"; V[f"tb{i}_sps"] = f"{60 * r['steps_per_frame_9ms']:,}"
    V[f"tb{i}_flow"] = f(60 * r["steps_per_frame_9ms"] * 0.1 / r["d"], 1)   # diameters of flow past the cylinder per second at 60 Hz
V["cpu_total"] = f(RES["cpu_total_s"] / 3600, 1); V["runs_total"] = str(RES["runs_total"])
# ---- red-team additions: corner diagnostic, half lid speed, wide-channel mode, live-figure checks, 400-pass map
OL = C["old_lid"]
for r in OL["runs"]: V[f"ol_e{r['N']}"] = sgn(r["err"], 2)
V["ol_ord"] = " and ".join(f(o, 1) for o in OL["orders"])
V["halfu"] = pc(C["halfU_N64"]["rel_change"], 2)
OI = {o["N"]: o for o in C["openfoam_interp"]}
V.update(ofi64=pc(OI[64]["of_err"], 1), ofi128=pc(OI[128]["of_err"], 2), eoi64=f(OI[64]["ratio"], 1), eoi128=f(OI[128]["ratio"], 2))
V["c2_rerra"] = pc(C2["richardson_umin"]["err_ext"], 2); V["c1_rerra"] = pc(C1["richardson_umin"]["err_ext"], 1)
V["m_maxdev"] = pc(M["max_rel_diff_vs_smallest_U"], 2)
W16, WL = R10["h16_windows"], R10["h16_long_windows"]
V.update(h16_a0=f(W16[0]["ClAmp"], 2), h16_a1=f(W16[-1]["ClAmp"], 2), h16_st_lo=f(min(w["St_peak"] for w in W16), 3),
         h16_st_hi=f(max(w["St_peak"] for w in W16), 3), h16l_aend=f(WL[-1]["ClAmp"], 1))
_m2 = [w for w in WL if w["St_peak"] > 0.25]
V.update(h16l_from=f(_m2[0]["from_pass"], 0), h16l_st2=f(sum(w["St_peak"] for w in _m2) / len(_m2), 2),
         h16_ac=f(math.sqrt(1 / 3) * 12 / (2 * 16 * 12 * 0.06), 2))
LV = RES["live"]; assert LV and all(r["stable"] and r["passesRun"] >= 400 for r in LV), "every live-figure setting must pass 400 passes"
_top = [r for r in LV if r["kind"] == "cyl" and r["size"] == 10 and r["Re"] == 150]
assert _top and _top[0]["passesRun"] >= 1000, "the live cylinder's top setting must pass 1,000 passes"
_long = [r for r in RES["live_long"] if r["Re"] == 160]
assert _long and not _long[0]["stable"], "text: Re 160 diverged in the 1,000-pass run"
V["l160_pass"] = f"{round(_long[0]['passesRun'], -1):.0f}"
V["live_n"] = str(len(LV))
_d6 = [r for r in S if r["D"] == 6 and r["Re"] == 100][0]; assert not _d6["stable"]
V["d6_pass"] = f(round(_d6["steps"] * 0.1 / 6, -1), 0)
_ok_lo = min(stab_ok, key=lambda r: r["tau"]); _bad_hi = max(stab_bad, key=lambda r: r["tau"])
assert _ok_lo["tau"] > _bad_hi["tau"] and (_ok_lo["D"], _ok_lo["Re"]) == (10, 160), "text: tau separates the groups; the live top setting is the least viscous stable run"


def fill(s):
    def rep(m):
        k = m.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    return re.sub(r"<<(\w+)>>", rep, s)


# ---- notes and cards for the live figure (journal live block lbm27) ---------------------------------------------------
V["live_notes"] = {
    "cyl": fill("The engine running live: a cylinder 10 nodes across in a channel 8 diameters wide, inlet speed 0.1 in lattice units. Above about Re 47 the wake sheds vortices. Verification runs on finer grids: drag <<y100_zcd>> and Strouhal number <<y100_zst>> at Re 100 after removing the channel's blockage, against <<pg_cd>> and <<w_st>> for a cylinder in open flow."),
    "cav": fill("A square box whose lid slides to the right. The main vortex fills the box and small corner vortices appear as the Reynolds number rises. At Re 1,000 the minimum centreline speed is <<c2_eua64>> too weak on this 64 × 64 grid and <<c2_eua128>> on a <<c2N>> × <<c2N>> grid, against the spectral benchmark of Botella and Peyret."),
    "chan": fill("Flow between two plates driven by a pressure difference. The profile settles close to the exact parabola at low Reynolds number; towards the top of the range the scheme's compressibility shows. With the magic parameter 3/16 used here the wall sits halfway between nodes."),
    "all": "The three test cases side by side on coarser grids at fixed settings (cylinder 8 nodes across at Re 100, cavity 48 × 48 at Re 400, channel 14 nodes across at Re 10), each solved live by the same engine. Pick a case to run it larger and change its Reynolds number.",
}
V["live_cards"] = {
    "cyl": [["Re 100 drag, open flow", f"{V['y100_zcd']} (published {V['pg_cd']})"], ["Re 100 Strouhal, open flow", f"{V['y100_zst']} (published {V['w_st']})"],
            ["Re 40 drag, open flow", f"{V['y40_zcd']} (published {V['dc_cd']})"]],
    "cav": [[f"u min at Re 100, {c1N} × {c1N}", f"{V['c1_e' + str(c1N)]} from Ghia's node value"], [f"u min at Re 1,000, {c2N} × {c2N}", f"{V['c2_eu' + str(c2N)]} from Botella"],
            ["Order of convergence, Re 1,000", V["c2_ord"]]],
    "chan": [["Profile error, Λ = 1/4, 32 nodes", V["pm14_e32"]], ["Order of convergence", V["pm14_o"]], ["Profile error, Λ = 3/16, 32 nodes", V["pm316_e32"]]],
    "all": [["Engine speed in Chromium", f"{V['tb1']} million node updates/s"], ["Time steps per frame, live grid", V["tb1_spf"]],
            ["Verification runs", f"{V['runs_total']} runs, {V['cpu_total']} CPU-hours"]],
}

META = dict(
    volume=106, issue=27,
    title="A Flow Solver in the Browser: The Lattice Boltzmann Method Behind the Live CFD Figures",
    short_title="A Flow Solver in the Browser",
    meta=None,
    keywords=["lattice Boltzmann method", "two-relaxation-time collision", "bounce-back boundary", "lid-driven cavity",
              "cylinder wake", "verification and validation", "JavaScript", "engineering education"],
)

REFS = {
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for.html'),
    'cfdmesh': ('Lee, Q. F. (2026). The mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers.html'),
    'kruger': ('Krüger, T., Kusumaatmaja, H., Kuzmin, A., Shardt, O., Silva, G., &amp; Viggen, E. M. (2017). <em>The lattice Boltzmann method: Principles and practice</em>. Springer.',
        'https://doi.org/10.1007/978-3-319-44649-3'),
    'bgk': ('Bhatnagar, P. L., Gross, E. P., &amp; Krook, M. (1954). A model for collision processes in gases. I. Small amplitude processes in charged and neutral one-component systems. <em>Physical Review, 94</em>(3), 511–525.',
        'https://doi.org/10.1103/PhysRev.94.511'),
    'qian': ('Qian, Y. H., d’Humières, D., &amp; Lallemand, P. (1992). Lattice BGK models for Navier–Stokes equation. <em>Europhysics Letters, 17</em>(6), 479–484.',
        'https://doi.org/10.1209/0295-5075/17/6/001'),
    'heluo': ('He, X., &amp; Luo, L.-S. (1997). Theory of the lattice Boltzmann method: From the Boltzmann equation to the lattice Boltzmann equation. <em>Physical Review E, 56</em>(6), 6811–6817.',
        'https://doi.org/10.1103/PhysRevE.56.6811'),
    'ginz08': ('Ginzburg, I., Verhaeghe, F., &amp; d’Humières, D. (2008). Two-relaxation-time lattice Boltzmann scheme: About parametrization, velocity, pressure and mixed boundary conditions. <em>Communications in Computational Physics, 3</em>(2), 427–478.',
        'https://global-sci.com/article/81208/two-relaxation-time-lattice-boltzmann-scheme-about-parametrization-velocity-pressure-and-mixed-boundary-conditions'),
    'ginz03': ('Ginzburg, I., &amp; d’Humières, D. (2003). Multireflection boundary conditions for lattice Boltzmann models. <em>Physical Review E, 68</em>(6), 066614.',
        'https://doi.org/10.1103/PhysRevE.68.066614'),
    'zouhe': ('Zou, Q., &amp; He, X. (1997). On pressure and velocity boundary conditions for the lattice Boltzmann BGK model. <em>Physics of Fluids, 9</em>(6), 1591–1598.',
        'https://doi.org/10.1063/1.869307'),
    'ladd': ('Ladd, A. J. C. (1994). Numerical simulations of particulate suspensions via a discretized Boltzmann equation. Part 1. Theoretical foundation. <em>Journal of Fluid Mechanics, 271</em>, 285–309.',
        'https://doi.org/10.1017/S0022112094001771'),
    'ghia': ('Ghia, U., Ghia, K. N., &amp; Shin, C. T. (1982). High-Re solutions for incompressible flow using the Navier–Stokes equations and a multigrid method. <em>Journal of Computational Physics, 48</em>(3), 387–411.',
        'https://doi.org/10.1016/0021-9991(82)90058-4'),
    'botella': ('Botella, O., &amp; Peyret, R. (1998). Benchmark spectral results on the lid-driven cavity flow. <em>Computers &amp; Fluids, 27</em>(4), 421–433.',
        'https://doi.org/10.1016/S0045-7930(98)00002-4'),
    'dennis': ('Dennis, S. C. R., &amp; Chang, G.-Z. (1970). Numerical solutions for steady flow past a circular cylinder at Reynolds numbers up to 100. <em>Journal of Fluid Mechanics, 42</em>(3), 471–489.',
        'https://doi.org/10.1017/S0022112070001428'),
    'gautier': ('Gautier, R., Biau, D., &amp; Lamballais, E. (2013). A reference solution of the flow over a circular cylinder at Re = 40. <em>Computers &amp; Fluids</em>, 75, 103–111. arXiv:1310.6641.',
        'https://doi.org/10.1016/j.compfluid.2012.12.017'),
    'will96': ('Williamson, C. H. K. (1996). Vortex dynamics in the cylinder wake. <em>Annual Review of Fluid Mechanics, 28</em>, 477–539.',
        'https://doi.org/10.1146/annurev.fl.28.010196.002401'),
    'will88': ('Williamson, C. H. K. (1988). Defining a universal and continuous Strouhal–Reynolds number relationship for the laminar vortex shedding of a circular cylinder. <em>Physics of Fluids, 31</em>(10), 2742–2744.',
        'https://doi.org/10.1063/1.866978'),
    'posdziech': ('Posdziech, O., &amp; Grundmann, R. (2007). A systematic approach to the numerical calculation of fundamental quantities of the two-dimensional flow over a circular cylinder. <em>Journal of Fluids and Structures, 23</em>(3), 479–499.',
        'https://doi.org/10.1016/j.jfluidstructs.2006.09.004'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'roache': ('Roache, P. J. (1998). <em>Verification and validation in computational science and engineering</em>. Hermosa Publishers.', ''),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 user guide</em>.', 'https://www.openfoam.com/documentation/user-guide'),
}

ABSTRACT_T = "The live flow figures on Chmltech run a lattice Boltzmann solver written in JavaScript, in the reader’s browser. This paper explains the method and tests the engine: the D2Q9 lattice, a two-relaxation-time collision with magic parameter 1/4, halfway bounce-back walls, a Zou–He inlet and a momentum-exchange force. In pressure-driven channel flow the profile error fell from <<pm14_e8>> to <<pm14_e32>> from 8 to 32 nodes, an observed order of <<pm14_o>>; the wall sat <<pm14_off>>/H beyond the halfway point, and the error was <<p_ratio3232>> times smaller with Λ = 3/16. In the lid-driven cavity at Re 1,000 the minimum centreline velocity on a <<c2N>> × <<c2N>> grid was <<c2_eua128>> too weak against the Botella–Peyret benchmark, converging at order <<c2_ord>> and level with OpenFOAM at that resolution. For a cylinder at zero blockage, drag was <<y40_zcd>> at Re 40 (classic <<dc_cd>>, modern <<gbl_cd>>), and drag <<y100_zcd>> and Strouhal number <<y100_zst>> at Re 100 (<<pg_cd>> and <<w_st>>); refinement moved drag away from the references. Lid speeds from 0.025 to 0.2 moved the Re 100 cavity result by at most <<m_maxdev>>; <<st_bad>> of <<st_n>> runs on a 400-pass stability map diverged, and every setting the live figure offers stayed stable for 400 passes, its least viscous one for 1,000. In headless Chromium it ran <<tb1>> million node updates per second. It is accurate enough for teaching and quick comparisons within stated limits: two dimensions, low Mach number, a uniform grid and staircase walls."

BODY_T = r"""
## Introduction

Most of the flow figures in the Chmltech CFD series are pictures of solved fields. A few are not: the opening part of the series [@cfd1] has figures in which the reader changes the Reynolds number of a flow past a cylinder or an airfoil and watches the wake respond, and the flow is being solved while they watch, in their own browser, by about two hundred lines of JavaScript. It explains the method the engine uses, the lattice Boltzmann method, in enough detail to read the code, and then measures how wrong it is.

The lattice Boltzmann method suits a browser: each time step is a fixed sequence of local operations on a regular grid, with no pressure equation and no matrix to invert. The price is that it is a weakly compressible scheme, accurate when the flow speed is small against the lattice sound speed, with staircase walls on a uniform grid.

The tests follow the usual split between verification, which asks whether the equations are solved correctly, and validation, which asks whether they are the right equations for the flow [@roache]. Verification uses pressure-driven channel flow, which has an exact solution and shows where a bounce-back wall really sits. Validation uses two classic benchmarks with published reference data: the lid-driven square cavity [@ghia, @botella] and the flow past a circular cylinder in its steady and shedding regimes [@dennis, @will96, @posdziech]. The cavity also allows a direct comparison with the OpenFOAM runs of CFD series Part 3 [@cfdmesh]. Compressibility error, stability limits and browser speed are measured last. Every number below comes from scripts that can be downloaded with the paper; <<runs_total>> runs took <<cpu_total>> CPU-hours in Node.

## The Lattice Boltzmann Method

### 2.1 Packets of fluid on a lattice

Where a finite-volume code such as OpenFOAM stores velocity and pressure in each cell, the lattice Boltzmann method stores, at each node of a square grid, nine numbers f₀ … f₈, each the amount of fluid moving in one of nine directions (Figure 1(a)). One packet is at rest, four move to the neighbouring nodes along the axes and four along the diagonals. This set of directions is called D2Q9, for two dimensions and nine velocities [@qian]. Density and momentum at a node are the sum of the packets and the sum of the packets times their directions, ρ = Σ fᵢ and ρu = Σ fᵢ eᵢ. Everything is in lattice units: the node spacing and the time step are both 1, so a packet on an axis moves one node per step.

FIG fig1-method || The lattice Boltzmann method in one step: (a) the nine packet directions of the D2Q9 lattice and their weights; (b) collision, in which the packets at a node relax toward the equilibrium of Eq. (1) (illustrative values); (c) streaming, in which each packet moves to the neighbouring node in its direction and a packet that meets a wall returns along its own path. || Three panels. Left: a node with arrows to its eight neighbours, four along the axes in blue and four diagonals in orange, labelled e1 to e8. Middle: a bar chart of nine packet values before and after collision with equilibrium marks; after collision each bar is closer to its mark. Right: a small grid with arrows from one node to its neighbours, and an arrow into a grey wall that returns as a dashed green arrow. ||

### 2.2 Collision: relaxing toward equilibrium

Each time step has two parts. In the first, collision, the packets at each node are pushed toward an equilibrium set that has the same density and momentum but no other memory of how the fluid got there. The equilibrium is a truncated expansion of the Maxwell–Boltzmann distribution of molecular speeds, Eq. (1) [@qian, @kruger]:

TEX f_i^{\mathrm{eq}} = w_i\,\rho \left[ 1 + \frac{\mathbf{e}_i \cdot \mathbf{u}}{c_s^2} + \frac{(\mathbf{e}_i \cdot \mathbf{u})^2}{2 c_s^4} - \frac{\mathbf{u} \cdot \mathbf{u}}{2 c_s^2} \right], \qquad c_s^2 = \tfrac{1}{3}

where the weights wᵢ are 4/9 for the rest packet, 1/9 along the axes and 1/36 on the diagonals, and c_s = 1/√3 is the lattice speed of sound. The simplest collision, due to Bhatnagar, Gross and Krook (BGK) [@bgk], moves every packet a fraction 1/τ of the way to its equilibrium. The engine uses a refinement, the two-relaxation-time (TRT) collision [@ginz08]. Each packet fᵢ is paired with the packet f_ī moving the opposite way and split into a symmetric part f⁺ = (fᵢ + f_ī)/2, which carries density and momentum flux, and an antisymmetric part f⁻ = (fᵢ − f_ī)/2, which carries momentum. Each part relaxes at its own rate, Eq. (2):

TEX f_i^{*} = f_i - \frac{1}{\tau^{+}} \left( f_i^{+} - f_i^{\mathrm{eq}+} \right) - \frac{1}{\tau^{-}} \left( f_i^{-} - f_i^{\mathrm{eq}-} \right)

The symmetric rate τ⁺ sets the viscosity. The antisymmetric rate τ⁻ is a free parameter, and the combination that matters is the magic parameter, Eq. (3):

TEX \Lambda = \left( \tau^{+} - \tfrac{1}{2} \right) \left( \tau^{-} - \tfrac{1}{2} \right)

Holding Λ fixed when the viscosity changes keeps the steady solution, including where a bounce-back wall effectively sits, independent of the viscosity; with BGK (τ⁺ = τ⁻ = τ, so Λ = (τ − ½)²) the wall moves when the viscosity does [@ginz08, @kruger]. The engine uses Λ = 1/4, the value usually recommended for stability; Λ = 3/16 places the wall exactly halfway between nodes for channel flow [@ginz03]. Both choices are tested in Section 4.

### 2.3 Streaming and boundaries

In the second part of the step, streaming, each post-collision packet moves one node in its own direction, Eq. (4):

TEX f_i(\mathbf{x} + \mathbf{e}_i,\; t + 1) = f_i^{*}(\mathbf{x}, t)

Walls are handled at the streaming step. A packet that would move from a fluid node into a solid node is sent back along its own path instead, arriving at the next step at the node it left, with the opposite direction. This halfway bounce-back puts the wall roughly halfway between the last fluid node and the first solid node, and it is exact for no-slip only to the degree measured in Section 4. For a wall moving at speed u_w, such as the lid of a cavity, the returning packet gains momentum from the wall, Eq. (5) [@ladd, @kruger]:

TEX f_{\bar{\imath}}(\mathbf{x}_b,\; t + 1) = f_i^{*}(\mathbf{x}_b, t) - 6\, w_i\, \rho\, (\mathbf{e}_i \cdot \mathbf{u}_w)

The force on a body follows directly from the same bookkeeping: every bounced packet reverses its momentum, so the force is the sum over all fluid–solid links of twice the momentum the packet carried, Eq. (6), the momentum-exchange method [@ladd]:

TEX \mathbf{F} = \sum_{\text{wall links}} 2\, f_i^{*}(\mathbf{x}_b)\, \mathbf{e}_i

The engine's inlet sets a uniform velocity with the boundary condition of Zou and He [@zouhe], which solves for the unknown packets entering the domain so that the node has the required velocity. Its default outlet copies the neighbouring column (zero gradient) after a sponge zone, the last 12% of the domain, where rising viscosity damps vortices; an optional Zou–He outlet fixes the pressure instead. The side walls of the cylinder channel are free-slip: packets are mirrored rather than reversed.

### 2.4 From packets to the Navier–Stokes equations

The link to the Navier–Stokes equations is a multiscale (Chapman–Enskog) expansion: when the packets are close to equilibrium and the flow varies slowly on the scale of the lattice, the moments of Eqs. (1), (2) and (4) satisfy the continuity and momentum equations with pressure p = c_s² ρ and kinematic viscosity, Eq. (7) [@qian, @heluo, @kruger]:

TEX \nu = c_s^2 \left( \tau^{+} - \tfrac{1}{2} \right) = \frac{\tau^{+} - 1/2}{3}

The equations recovered are those of a slightly compressible fluid, with extra terms of order Ma², where the Mach number Ma = u/c_s = √3 u; the incompressible equations are recovered only as Ma → 0. The scheme is second-order accurate in space for smooth flow in the bulk; the boundaries decide whether it stays second order overall.

### 2.5 Units, Mach number and stability

A simulation is set up from a length in nodes N, a speed u and the viscosity ν of Eq. (7), matched to Re = u N / ν. At fixed Re and grid, a larger u raises the Mach number and the compressibility error; a smaller u lowers ν, brings τ⁺ toward ½ and the stability limit, and needs more steps per pass. The live figures use u = 0.1 (Ma = 0.17); the verification runs use 0.06 for the cylinder and 0.1 for the cavity.

## The Browser Engine

The engine, cfd-lbm.js, is a single JavaScript file with no dependencies that runs unchanged in a browser and in Node. It stores the nine packet arrays as 32-bit typed arrays, fuses collision and streaming in one loop, and exposes a small interface: create a grid, set an obstacle mask, step, and read velocity, density and force. The obstacle can be a cylinder, a square, a flat plate or an airfoil, drawn on the grid as a mask of solid nodes, so curved walls become staircases of node-sized steps. Its options were extended for this paper with two additions that leave the default behaviour unchanged: a moving top wall for the cavity, and the magic parameter, so that the wall-location test could be run; a cylinder run with the default options gives the same lift history, bit for bit, as before. The live figure below runs the engine on the three test cases of this paper.

FIG fig2-live || The engine running live on the three test cases of this paper: (a) the cylinder wake at Re 100, coloured by vorticity; (b) the lid-driven cavity at Re 1,000; (c) channel flow against the exact parabolic profile. In the online version the solver runs in the browser and the reader picks the case, the field shown and the Reynolds number; the printed version shows solved fields from the verification runs. || Three panels. Left, a long channel with a grey cylinder and a wake of alternating red and blue vortices. Middle, a square cavity shaded by speed with white streamlines forming one large clockwise vortex and small corner vortices. Right, a line chart of the velocity across a channel: blue points from the solver lie on an orange parabola between two dark wall lines. ||

The live figure's cylinder (Figure 2) is 10 nodes across in a channel 8 diameters wide and 20 long (200 × 80 nodes), from Re 20 to 150 (τ⁺ = <<live_tau150>> at the top). The cavity is 64 × 64 nodes, from Re 100 to 1,000, and the channel 20 nodes across, from Re 5 to 20. Compare all runs fixed settings: a cylinder 8 nodes across at Re 100, a 48 × 48 cavity at Re 400 and a 14-node channel at Re 10. Each setting, at both ends of each slider and at its default, was run in Node for 400 flow passes and stayed stable (<<live_n>> runs), the cylinder's top setting for 1,000 (Section 7.2). An earlier Compare all with a 6-node cylinder diverged after about <<d6_pass>> passes. The figure also checks every solver after each frame and restarts it, with a note, if it goes unstable. The time steps per frame adapt to the reader's device; the converged solution does not.

## Verification: Channel Flow

### 4.1 Convergence with grid refinement

Pressure-driven flow between two parallel plates (plane Poiseuille flow) has an exact parabolic velocity profile and exercises bounce-back and the pressure inlet and outlet. The channel was H nodes across and 8H long, with the Zou–He velocity inlet carrying a uniform flow and the Zou–He pressure outlet, at τ⁺ = 0.8 and Re = 1 on the channel height. Each run continued for at least three viscous diffusion times H²/ν, and until the profile changed by less than 10⁻⁹ of its peak per quarter diffusion time or for at most 40 diffusion times, when the change was below <<pois_chg>>. The profile was read at 60% of the length, where it is fully developed, and compared with the exact parabola with the walls halfway between nodes, scaled to the same flow rate.

With the engine's Λ = 1/4 the root-mean-square (RMS) error of the profile was <<pm14_e8>>, <<pm14_e16>> and <<pm14_e32>> of the mean speed on grids of 8, 16 and 32 nodes, an observed order of <<pm14_o>> between successive grids (Figure 3(a)). With BGK at the same τ (Λ = 0.09) the errors were <<pbgk_e8>>, <<pbgk_e16>> and <<pbgk_e32>>. With Λ = 3/16 they were <<pm316_e8>>, <<pm316_e16>> and <<pm316_e32>>, <<p_ratio816>> times smaller than with 1/4 on the coarsest grid and <<p_ratio3232>> times smaller on the finest. What remains at 3/16 is compressibility: the driving pressure drop is a density difference of up to <<pm316_rho>> along the channel, and the parabola is exact only for an incompressible fluid. The appendix program removes this effect by driving the same channel with a uniform body force and periodic ends, so that the density is uniform: there the error is <<app14_8>> at 8 nodes and <<app14_32>> at 32 with Λ = 1/4 (an order of <<app_o>>), and below <<app316>> with 3/16, round-off for this flow.

FIG fig3-poiseuille || Verification on pressure-driven channel flow: (a) RMS error of the velocity profile against the exact parabola as the grid is refined, for the engine's TRT collision with Λ = 1/4, BGK at τ = 0.8 and TRT with Λ = 3/16; (b) offset of the effective wall from the halfway point, times the channel height, against the magic parameter, for TRT and BGK at five relaxation times between 0.55 and 1.5 and for Λ = 3/16 on three grids, with a straight line fitted through all points. || Left, a log–log chart: the errors with Λ = 1/4 and with BGK fall parallel to a dotted slope of −2, and Λ = 3/16 is far below both. Right, the offset rises in a straight line with the magic parameter and crosses zero near Λ = 3/16, marked by a dashed vertical line; the Λ = 1/4 points at different τ sit on top of each other while the BGK points spread along the line. ||

### 4.2 Where the wall really is

The error at Λ = 1/4 has a simple cause, visible by fitting a parabola to the solved profile and asking where it reaches zero. The fitted channel is slightly wider than H: the effective walls sit <<pm14_off>>/H nodes outside the halfway points, on every grid (Figure 3(b)). The offset shrinks as 1/H, which is why the error still falls as H⁻². The same test at τ⁺ = <<ts_taus>> gave offsets of <<ts14_lo>> to <<ts14_hi>> (times H) with Λ = 1/4: the wall position does not depend on the viscosity, which is the purpose of fixing Λ. With BGK, where Λ changes with τ, the offset ran from <<tsbg_lo>> to <<tsbg_hi>>; at τ = <<tsbg_maxtau>> the 16-node channel was effectively <<tsbg_maxwidth>> nodes too wide, or <<tsbg_maxpc>> of its width. All <<fit_n>> runs lie on one straight line in Λ, with slope <<fit_slope>> and zero offset at Λ = <<fit_zero>>, against 3/16 = 0.1875 at which bounce-back is known to be exact for this flow [@ginz03, @ginz08]. The engine's walls in a 16-node channel sit <<p16_off>> of a node beyond the halfway points, which widens the channel by <<p16_w>>, whatever the Reynolds number.

## Validation: The Lid-Driven Cavity

The lid-driven cavity is a square box of fluid whose top wall slides at a constant speed U, driving one large vortex and, as the Reynolds number Re = U L/ν rises, smaller counter-rotating vortices in the corners. The references are the multigrid solutions of Ghia, Ghia and Shin [@ghia] and, at Re 1,000, the spectral solution of Botella and Peyret [@botella], accurate to about seven digits. The engine was run with the moving-wall bounce-back of Eq. (5) on the lid and still bounce-back on the other three walls, with U = 0.1, on grids of N × N fluid nodes. Each run continued for at least 20 passes of the lid (20 L/U), and until the extreme centreline velocities changed by less than 10⁻⁷ per thousand steps or for at most 400 passes (150 at Re 1,000), when they changed by less than <<cav_chg>>. The quantities compared are the minimum of the horizontal velocity u on the vertical centreline and the maximum and minimum of the vertical velocity v on the horizontal centreline, found by fitting a parabola through the extreme node and its neighbours.

At Re 100 the engine's minimum centreline velocity was <<c1_u32>>, <<c1_u64>> and <<c1_u128>> (in units of U) on grids of 32, 64 and 128, against <<ghia_umin>> from Ghia et al.: errors of <<c1_e32>>, <<c1_e64>> and <<c1_e128>> (Figure 4(a)). The engine's sequence converges at an observed order of <<c1_rp>> to <<c1_rext>> (grid convergence index <<c1_gci>>), <<c1_rerra>> beyond Ghia's value, which is a grid-node value from a 129 × 129 solution (a cubic through their points gives <<ghia_cubic>>); at this level Ghia's solution cannot tell which is closer, so the discriminating test is Re 1,000 against the spectral benchmark. That comparison is in Table 1 and Figure 4(b) and (c).

TABLE Lid-driven cavity at Re 1,000: extreme centreline velocities (in units of the lid speed) against the spectral benchmark of Botella and Peyret, and the cost of each run on one core. Error = (value − reference)/|reference|: a positive error in u min or v min, or a negative one in v max, means the vortex is too weak.
| Grid | τ⁺ | u min (error) | v max (error) | v min (error) | Lid passes | CPU time (min) |
| <<c2N0>> × <<c2N0>> | <<c2_tau64>> | <<c2_u64>> (<<c2_eu64>>) | <<c2_vx64>> (<<c2_evx64>>) | <<c2_vn64>> (<<c2_evn64>>) | <<c2_t64>> | <<c2_cpu64>> |
| 96 × 96 | <<c2_tau96>> | <<c2_u96>> (<<c2_eu96>>) | <<c2_vx96>> (<<c2_evx96>>) | <<c2_vn96>> (<<c2_evn96>>) | <<c2_t96>> | <<c2_cpu96>> |
| 128 × 128 | <<c2_tau128>> | <<c2_u128>> (<<c2_eu128>>) | <<c2_vx128>> (<<c2_evx128>>) | <<c2_vn128>> (<<c2_evn128>>) | <<c2_t128>> | <<c2_cpu128>> |
| Botella and Peyret (1998) | — | <<bp_umin>> | <<bp_vmax>> | <<bp_vmin>> | — | — |

The error in u min fell from <<c2_eu64>> to <<c2_eu128>> as the grid doubled, an observed order of <<c2_ord>> between successive grids. Richardson extrapolation of the three grids [@celik] gives an observed order of <<c2_rp>> and an extrapolated u min of <<c2_rext>>, <<c2_rerr>> from the benchmark, with a grid convergence index of <<c2_gci>> on the finest grid. The residual is well inside the grid convergence index, and the observed orders, close to the extrapolated one, show that these grids are in the asymptotic range.

FIG fig4-cavity || The lid-driven cavity: (a) horizontal velocity on the vertical centre line at Re 100 against Ghia et al. [@ghia]; (b) the same at Re 1,000 with the benchmark minimum of Botella and Peyret [@botella]; (c) error in the minimum centreline velocity at Re 1,000 against the number of grid points across the cavity, for this engine and for the OpenFOAM runs of CFD series Part 3. || Left and middle, line charts of u against height: the solver's curve passes through Ghia's circles at Re 100 and through Botella's diamond at Re 1,000, where the profile is S-shaped with a thin layer under the lid. Right, a log–log chart: both errors fall with the grid; the solver's start higher and fall more steeply, meeting OpenFOAM's line at the finest grid. ||

CFD series Part 3 solved the same cavity with OpenFOAM on meshes of <<of_list>> cells and found u-min errors of <<of_errs>> against the same benchmark, at observed orders of <<of_ord>> [@cfdmesh, @openfoam]. Interpolated to the engine's grids along its own convergence line, OpenFOAM's error would be <<ofi64>> at 64 × 64 and <<ofi128>> at 128 × 128, against the engine's <<c2_eu64>> and <<c2_eu128>>: the engine is <<eoi64>> times worse on the coarser grid and level on the finer, because it converges faster. Halving the lid speed on the 64 × 64 grid changed u min by <<halfu>>, so compressibility is a small part of the error. The lid's corners need care. Where the moving lid meets a still side wall the velocity is discontinuous, and the diagonal link of each top corner node that points into the corner crosses the boundary at that corner point; the engine bounces it back as from a still wall. A first version gave it the lid's momentum, as the straight links get, so the lid acted half a node beyond its ends: its errors were <<ol_e64>>, <<ol_e96>> and <<ol_e128>> on the same grids, at an observed order of only <<ol_ord>>. It was corrected before publication. The live figure's 64 × 64 cavity shows the right vortex structure, but at Re 1,000 its speeds are about <<c2_eua64>> too low.

## Validation: Flow Past a Cylinder

### 6.1 Set-up and blockage

The cylinder is the flow of the live figures in CFD series Part 1 [@cfd1]. It was set up as there: a cylinder D nodes across, 5D behind a uniform Zou–He inlet in a channel 20D long with free-slip side walls, the zero-gradient outlet with its sponge, and inlet speed u = 0.06 (Ma = 0.10). Published reference values are for a cylinder in open flow, while the channel is confined: with the walls 8D apart, the cylinder blocks 1/8 of the width (blockage ratio B = 1/8), and confinement raises the drag and the shedding frequency. Following Part 1, each case was run in channels 8D and 16D wide (B = 1/8 and 1/16) and extrapolated to zero blockage assuming the effect is linear in B, v₀ = 2 v(1/16) − v(1/8). A third run with a finer cylinder, 16 nodes across instead of 12, measured the effect of the grid. Forces came from Eq. (6), averaged over the last 30 passes of the flow at Re 40 (after 90) and the last 80 at Re 100 (after 70); the drag coefficient is C_d = F_x / (½ ρ u² D). The Strouhal number St = f D/u was taken from the peak of the lift spectrum, checked by a sine fit.

### 6.2 Re 40: steady separated flow

At Re 40 the flow separates from the rear of the cylinder and forms two steady counter-rotating eddies, the recirculation zone (Figure 5(a)). Table 2 gives the drag and the length of the zone behind the cylinder, in diameters. Extrapolated to zero blockage, the drag was <<y40_zcd>>, <<y40_zcd_vs>> from the <<dc_cd>> of Dennis and Chang [@dennis], a classic steady solution, and <<y40_zcd_vsg>> from the modern reference of Gautier, Biau and Lamballais, <<gbl_cd>> [@gautier]. The recirculation length, measured from the rear of the drawn circle, was <<y40_zlw>> diameters against <<dc_lw>> and <<gbl_lw>> (<<y40_zlw_vs>> and <<y40_zlw_vsg>>). Refining the cylinder from 12 to 16 nodes increased the drag by <<y40_gcd>> and the length by <<y40_glw>>; applied to the extrapolated values, which already lie above both references, that gives <<y40_rcd>> and <<y40_rlw>> D, further from both, so the closeness after extrapolation is partly fortuitous. On the 12-node staircase the bounce-back wall on the centre rows sits half a node upstream of the drawn rear, an ambiguity of about 0.04 D in the length.

TABLE Cylinder at Re 40 and Re 100: drag coefficient, recirculation length and Strouhal number for a cylinder D nodes across in channels with blockage B = 1/8 and 1/16, extrapolated to zero blockage, and published values for open flow: classic, Dennis and Chang (Re 40), Posdziech and Grundmann (C_d, Re 100) and Williamson's fit (St); modern, Gautier et al. (Re 40).
| Case | B | C_d Re 40 | L_w/D Re 40 | C_d Re 100 | St Re 100 |
| D 12 | 1/8 | <<y40_cd_d12_h8>> | <<y40_lw_d12_h8>> | <<y100_cd_d12_h8>> | <<y100_st_d12_h8>> |
| D 16 | 1/8 | <<y40_cd_d16_h8>> | <<y40_lw_d16_h8>> | <<y100_cd_d16_h8>> | <<y100_st_d16_h8>> |
| D 12 | 1/16 | <<y40_cd_d12_h16>> | <<y40_lw_d12_h16>> | <<y100_cd_d12_h16>> | <<y100_st_d12_h16>> |
| D 12, extrapolated | 0 | <<y40_zcd>> | <<y40_zlw>> | <<y100_zcd>> | <<y100_zst>> |
| Same, with D 12→16 change | 0 | <<y40_rcd>> | <<y40_rlw>> | <<y100_rcd>> | — |
| Classic reference | 0 | <<dc_cd>> | <<dc_lw>> | <<pg_cd>> | <<w_st>> |
| Modern reference | 0 | <<gbl_cd>> | <<gbl_lw>> | — | — |

### 6.3 Re 100: vortex shedding

Above a Reynolds number of about 47 the steady wake becomes unstable and sheds vortices alternately from each side, the Kármán vortex street [@will96]. At Re 100 the lift coefficient oscillated with an amplitude of <<y100_cl>> and the drag by a standard deviation of <<y100_cdsd>> on the 12-node, B = 1/8 grid. Extrapolated to zero blockage, the Strouhal number was <<y100_zst>>, <<y100_zst_vs>> from <<w_st>> given by Williamson's fit to experiments [@will88], and the drag <<y100_zcd>>, <<y100_zcd_vs>> from the <<pg_cd>> of the careful two-dimensional computations of Posdziech and Grundmann [@posdziech]. The finer cylinder changed St by <<y100_gst>> and the drag by <<y100_gcd>>, again away from the reference (<<y100_rcd>> with the change applied, <<y100_rcd_vs>>). The 16D-wide run is not fully periodic: its lift amplitude grew from <<h16_a0>> to <<h16_a1>> across the averaging window, and continued to 300 passes it reached <<h16l_aend>>, with a second frequency, St ≈ <<h16l_st2>>, dominating from about <<h16l_from>> passes. That matches the lowest transverse acoustic mode between the free-slip walls, St = c_s D/(2Wu) ≈ <<h16_ac>> for a channel W wide. In the window the spectral St stayed between <<h16_st_lo>> and <<h16_st_hi>>, but the B = 1/16 values, and so the zero-blockage ones, come from a run that is not converged to a periodic state.

FIG fig5-cylinder || Flow past a cylinder: (a) speed and streamlines at Re 40 with the steady recirculation zone behind the cylinder, 12 nodes across, blockage 1/8; (b) drag coefficient and recirculation length at Re 40 and (c) drag coefficient and Strouhal number at Re 100, for the three grids, extrapolated to zero blockage, against published values for a cylinder in open flow. || Left, a blue speed map around a grey cylinder with white streamlines that close into two eddies behind it, their length marked by an orange bracket. Middle and right, grouped bars for the 12-node and 16-node cylinders at blockage 1/8, the 12-node cylinder at 1/16 and the extrapolated value, each group with an orange line at the classic published value and, at Re 40, a dashed green line at the modern reference; the finer cylinder's drag bars sit further from the lines than the coarser cylinder's. ||

The drag is the least accurate quantity: a 12-node cylinder is a staircase, and halfway bounce-back on it gives a body that is neither the circle drawn nor exactly any other shape. The live figure, with a 10-node cylinder at blockage 1/8, shows the onset of shedding, the vortex street and its frequency, but not a drag coefficient to quote.

## Compressibility, Stability and Speed

### 7.1 The compressibility error

The cavity at Re 100 on a 64 × 64 grid was run with lid speeds of 0.025, 0.05, 0.1 and 0.2, keeping the Reynolds number fixed by changing the viscosity, with the stopping rule of Section 5. The minimum centreline velocity moved by at most <<m_maxdev>> from the run at the smallest lid speed, with no trend in Ma² above that scatter (Figure 6(a)), although at U = 0.2 (Ma = <<m_ma02>>) the density varied by up to <<m_rho02>>, largest at the downstream top corner, where the pressure of the continuum flow is singular. At Re 1,000 halving the lid speed changed u min by <<halfu>>. In the cavity the compressibility error is therefore well below the discretization error of these grids at the live figures' U = 0.1; it matters more where a density difference drives the flow, as in the channel of Section 4.

FIG fig6-mach-stability || Limits of the scheme: (a) change in the minimum centreline velocity of the Re 100 cavity from the run at the smallest lid speed, against the square of the Mach number, for four lid speeds at fixed Re on a 64 × 64 grid; (b) stability of the cylinder at inlet speed 0.1 for five grid resolutions and seven Reynolds numbers (Re 160 only at 10 nodes across), with the relaxation time τ⁺ of each run. || Left, four points within a few hundredths of a percent of zero, with no trend in Ma². Right, a grid of green and red cells: runs with few nodes across the cylinder and high Reynolds number, where τ is closest to one half, diverged; the rest stayed stable. ||

### 7.2 Stability

The TRT scheme is stable for a wider range of relaxation times than BGK, but not for all. A cylinder at the live figure's inlet speed of 0.1, in a channel 8 diameters wide (B = 1/8), was run for 400 passes of the flow past it on grids of <<st_Ds>> nodes across, at Re <<st_Res>> (Figure 6(b)). A run counted as unstable if the speed at any node, checked every 50 steps, passed 0.6 or was not a number. <<st_bad>> of the <<st_n>> runs diverged, every one above a limit that rises with D: <<st_badlist>>. Forty passes, the length of an earlier version of this map, were not enough: the 6-node cylinder at Re 100 passed 40 and diverged after about <<d6_pass>>. Over 400 passes the relaxation time separated the two groups, but only just: every run with τ⁺ up to <<st_taumax_bad>> diverged and every run from <<st_taumin_ok>> up stayed stable, and the least viscous stable run was D = 10 at Re 160, which diverged after about <<l160_pass>> passes when run longer, so the live figure stops at Re 150, stable for 1,000. With D = 10, the live figure's grid, the runs at Re <<st_d10_ok>> stayed stable; Re 200 (τ⁺ = <<live160_tau_next>>) diverged. Stability is a property of the whole set-up, the map holds for this one, and the wide channel of Section 6.3 shows a slow acoustic growth that a longer run could turn into divergence.

### 7.3 Speed in Node and in the browser

Table 3 gives the throughput of the engine in million node updates per second (Mnups), the usual measure for lattice Boltzmann codes [@kruger], in Node on a shared two-core server and in headless Chromium on the same machine, with the number of time steps that fit the live figure's budget of 9 ms per animation frame.

TABLE Speed of the engine on one core of a shared server: million node updates per second, and time steps that fit a 9 ms budget per animation frame in the browser (one cylinder at Re 100 with the whole budget; Compare all gives each of its three cases a third). A laptop browser is usually faster; drawing the frame is not included.
| Grid | Use | Mnups, Chromium | ms per step | Steps per frame | Flow past the cylinder at 60 frames/s (D per s) |
| <<tb0_grid>> | Coarser grid (D 6) | <<tb0>> | <<tb0_ms>> | <<tb0_spf>> | <<tb0_flow>> |
| <<tb1_grid>> | Live figure | <<tb1>> | <<tb1_ms>> | <<tb1_spf>> | <<tb1_flow>> |
| <<tb2_grid>> | Twice as fine | <<tb2>> | <<tb2_ms>> | <<tb2_spf>> | <<tb2_flow>> |

In Node the engine ran at <<tn0>>, <<tn1>> and <<tn2>> Mnups on grids of <<tn0_grid>>, <<tn1_grid>> and <<tn2_grid>>. These rates are modest against compiled or GPU lattice Boltzmann codes, which reach hundreds or thousands of Mnups, but they animate a 200 × 80 grid at several diameters of flow per second. Doubling the resolution costs eight times as much per unit of flow time, which is why the live figures stay coarse.

## Why a Solver in the Browser

A browser solver is a teaching instrument, not a production CFD code. The hardest ideas to convey in print are about behaviour: that a wake becomes unsteady at a particular Reynolds number, that a coarse grid gives a plausible but wrong answer, that a result depends on how far the walls are. A figure that lets the reader cross the shedding threshold, solved live rather than replayed, carries that better than static pictures, and being small enough to run on a phone it shows what a few thousand cells can and cannot do [@cfdmesh]. The engine is also small enough to read, and once a solver is visible and testable its accuracy has to be stated, which is what this paper does.

## Limits

The engine solves two-dimensional flow, so it cannot show three-dimensional effects: the wake of a real cylinder becomes three-dimensional above a Reynolds number of about 190 [@will96], and turbulent flow, the regime of most process equipment, is three-dimensional at every scale. The engine has no turbulence model and no energy equation, so it shows neither turbulent mixing nor heat transfer. It is weakly compressible: the error was small in the cavity (Section 7.1) but limited the channel flow of Section 4, where a density difference drives the flow. Its grid is uniform, so it cannot concentrate nodes in boundary layers, and curved walls are staircases, whose effect on drag was a few percent at 12 to 16 nodes across a cylinder. The magic parameter of 1/4 puts the walls slightly beyond the halfway point, <<pm14_off>>/H of a node, and the moving lid's corners need the rule of Section 5. The blockage extrapolation assumes a linear effect from two channel widths. The timings were measured on a shared server and are lower bounds. For process equipment, an impeller, a jacket, a nozzle, the engine is an illustration, not a design tool.

## Conclusions

The lattice Boltzmann engine behind the site's live flow figures was explained and tested with fresh runs, every number traced to scripts.

1. In pressure-driven channel flow the error fell as the square of the grid spacing (observed orders <<pm14_o>>). With the engine's magic parameter of 1/4 the walls sit <<pm14_off>>/H nodes beyond the halfway point, independent of the viscosity; with 3/16 the error was <<p_ratio3232>> times smaller, limited by compressibility.
2. In the lid-driven cavity at Re 1,000 the minimum centreline velocity on a 128 × 128 grid was <<c2_eu128>> from the spectral benchmark, converging at an observed order of <<c2_ord>> to within <<c2_rerra>> of it, and level with OpenFOAM at the same resolution in CFD series Part 3. This needs the lid's corner links to bounce back as from a still wall; giving them the lid's momentum left an error of <<ol_e128>> at an order of <<ol_ord>>.
3. For a cylinder, extrapolated to zero blockage, the drag at Re 40 was <<y40_zcd>> (classic <<dc_cd>>, modern <<gbl_cd>>) and the recirculation length <<y40_zlw>> D (<<dc_lw>>, <<gbl_lw>>); at Re 100 the Strouhal number was <<y100_zst>> (<<w_st>>) and the drag <<y100_zcd>> (<<pg_cd>>). Refining the cylinder would move the extrapolated drag and wake length further from the references, so the drag is good to several percent at best and the Strouhal number is the reliable result.
4. The compressibility error was small in the cavity: lid speeds up to 0.2 moved the Re 100 result by at most <<m_maxdev>>, and halving the lid speed at Re 1,000 changed it by <<halfu>>. Over 400 passes <<st_bad>> of <<st_n>> stability runs diverged, all with τ⁺ ≤ <<st_taumax_bad>>; every setting the live figure offers stayed stable for 400 passes, its top cylinder setting for 1,000.
5. In headless Chromium the engine runs at <<tb1>> million node updates per second on the live figure's grid, enough to animate it in real time.

The engine is accurate enough for what it is used for, showing how flows behave and how a solver's answers depend on its grid and its boundaries, and its limits are stated where the figures appear.

## Appendix: The Collide-and-Stream Step and the Test Harness

The listing below is a self-contained version of the engine's core step, cut down to the essentials: a periodic channel driven by a uniform body force, with the TRT collision of Eq. (2) and halfway bounce-back walls. It reproduces the appendix numbers in Section 4.1 (run with node lbm_appendix.js 32 0.25). The full engine adds the inlet and outlet conditions, obstacles, the sponge and the force calculation. The test harness, which reproduces every number in this paper from a clean unzip, is listed in Table 4.

TABLE Files of the downloadable test harness.
| File | What it does |
| cfd-lbm.js | The engine, as used on the site (a copy) |
| lbm.js, spectrum.js | Loader for the engine; lift spectrum and Strouhal number |
| cases.js | Every case of the paper: node cases.js --list, node cases.js CASE |
| run.py | Runs the cases one after another, skipping those already done |
| browser_perf.py | Engine speed in headless Chromium (Playwright) |
| summarise.py | Reference data, errors, orders, extrapolations; writes results.json |
| lbm_appendix.js | The listing below |
| out/, results.json, RESULTS.md | Run outputs, results and the source of every number in the text |

CODE appendix || A collide-and-stream step: D2Q9, two-relaxation-time collision and halfway bounce-back in a force-driven channel, checked against the exact profile (JavaScript, Node 16 or later).
"""

META["meta"] = fill("Chmltech's browser lattice Boltzmann solver explained and tested: channel flow, a lid-driven cavity against spectral results, and cylinder drag and shedding.")
ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "lbm_appendix.js"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="lbm_appendix.js", label="Appendix program", note="The collide-and-stream step in a force-driven channel, checked against the exact profile (JavaScript, Node)"),
    dict(file="chmltech-lbm-browser-solver.zip", label="Engine and test harness",
         note="The browser engine, every verification case, the runner, the browser speed test, the summary script, run outputs, results.json, RESULTS.md and README"),
]
