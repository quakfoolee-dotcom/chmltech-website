"""Chmltech Online Journal, Vol. 106, Issue 31: How Fine Does the Mesh Need to Be? Accuracy Against Computing Time in
Three Process CFD Cases.

Three cases with OpenFOAM v1912: the lid-driven cavity at Re 1,000 in three mesh families against a spectral benchmark;
the half-pipe jacket channel of Issue 26 on an extended refinement ladder and a first-cell ladder; and the stirred
reactor mesh study of Issue 24, reanalysed. Error or uncertainty against solver CPU time, the observed order and the
grid convergence index (Celik et al. 2008), whether the index covers the true error, and what each per cent of
accuracy costs. Every number in the text comes from content/journal/proc/models/meshcost/results.json (summarise.py);
placeholders <<name>> are filled by V below. Desktop results, when they come back, go in models/meshcost/cases/ and
the DESKTOP text below switches from the prediction to the result."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "meshcost")
RES = json.load(open(os.path.join(MOD, "results.json"), encoding="utf-8"))
CAV, HP, RX, SUM, PLAN = RES["cavity"], RES["halfpipe"], RES["reactor"], RES["summary"], RES["desktop_plan"]

PUBLISHED = "2026-12-05"
SLUG = "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig5-accuracy-per-hour": "msh31"}


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=1): return f"{abs(x) * 100:.{d}f}%"
def sg(x, d=1):
    if round(abs(x) * 100, d) == 0 and x != 0: d += 1
    return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"
def ct(s):
    """CPU time in words for the text."""
    if s < 1: return f"{s:.1f} s"
    if s < 120: return f"{s:.0f} s" if s >= 10 else f"{s:.1f} s"
    if s < 3600: return f"{s / 60:.1f} min" if s < 600 else f"{s / 60:.0f} min"
    if s < 86400 * 2: return f"{s / 3600:.1f} h"
    if s < 86400 * 365 * 2: return f"{s / 86400:,.0f} days"
    return f"{s / 86400 / 365:,.0f} years"
def k(n): return f"{int(round(n)):,}"
def pcs(x):
    """Per cent to two significant figures."""
    v = abs(x) * 100
    d = max(0, 1 - int(math.floor(math.log10(v)))) if v > 0 else 1
    return f"{v:.{d}f}%"
WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


V = {}
fam = CAV["families"]
by = {fm: {r["n"]: r for r in fam[fm]} for fm in fam}
NS = [r["n"] for r in fam["lu"]]
for fm in ("lu", "gw", "up"):
    for r in fam[fm]:
        n = r["n"]
        V.update({f"{fm}{n}_e": pc(r["err"]["umin"], 2 if abs(r["err"]["umin"]) < 0.1 else 1), f"{fm}{n}_t": ct(r["cpu_s"]),
                  f"{fm}{n}_it": k(r["iterations"]), f"{fm}{n}_c": k(r["cells"])})
ordr = {fm: [o["p"] for o in CAV["orders"][fm]] for fm in CAV["orders"]}
V.update(lu_plo=f(min(ordr["lu"]), 1), lu_phi=f(max(ordr["lu"]), 1), gw_plo=f(min(ordr["gw"]), 1), gw_phi=f(max(ordr["gw"]), 1),
         up_plo=f(min(ordr["up"]), 2), up_phi=f(max(ordr["up"]), 2),
         lu_alpha=f(CAV["cost_fit"]["lu"]["slope"], 1), gw_alpha=f(CAV["cost_fit"]["gw"]["slope"], 1), up_alpha=f(CAV["cost_fit"]["up"]["slope"], 1))
cf = {r["label"]: r for r in SUM["cost_rows"]}
GW, LU, UP, JH, RN = (cf[x] for x in ("Cavity, packed toward the walls", "Cavity, uniform", "Cavity, first-order upwind", "Jacket h (periodic slice)", "Reactor Np (3D sector)"))
V.update(gw_1=ct(GW["cpu"]["1"]), lu_1=ct(LU["cpu"]["1"]), gw_lu_1=f(LU["cpu"]["1"] / GW["cpu"]["1"], 0),
         up_10=ct(UP["cpu"]["10"]), up_1=ct(UP["cpu"]["1"]), up_5=ct(UP["cpu"]["5"]),
         jh_10=ct(JH["cpu"]["10"]), jh_5=ct(JH["cpu"]["5"]), jh_1=ct(JH["cpu"]["1"]),
         rn_10=ct(RN["cpu"]["10"]), rn_5=ct(RN["cpu"]["5"]), rn_1=ct(RN["cpu"]["1"]))
cov = CAV["coverage"]
V.update(cov_n=str(cov["n"]), cov_ok=str(cov["covered"]), cov_miss=str(cov["n"] - cov["covered"]), cov_max=f(cov["ratio_max"], 2))
miss = [t for t in CAV["triplets"] if t["gci"] is not None and not t["covered"]]
V["miss_list"] = "; ".join(f"{'uniform' if t['family'] == 'lu' else 'wall-packed' if t['family'] == 'gw' else 'first-order'} {t['ns'][2]}–{t['ns'][0]}, "
                           f"{ {'umin': 'u min', 'vmax': 'v max', 'vmin': 'v min'}[t['q']]}: error {pc(t['true_err'], 2)} against a GCI of {pc(t['gci'], 2)}" for t in miss)
fine_lu = [t for t in CAV["triplets"] if t["family"] == "lu" and t["q"] == "umin"][-1]
fine_gw = [t for t in CAV["triplets"] if t["family"] == "gw" and t["q"] == "umin"][-1]
fine_up = [t for t in CAV["triplets"] if t["family"] == "up" and t["q"] == "umin"][-1]
V.update(lu_fgci=pcs(fine_lu["gci"]), lu_ferr=pcs(fine_lu["true_err"]), lu_ext=f"{fine_lu['ext']:.5f}".replace("-", "−"),
         lu_exterr=pc(fine_lu["ext_err"], 3), lu_fp=f(fine_lu["p"], 2), lu_fns=f"{fine_lu['ns'][2]}, {fine_lu['ns'][1]} and {fine_lu['ns'][0]}",
         gw_fgci=pcs(fine_gw["gci"]), gw_ferr=pcs(fine_gw["true_err"]), gw_ext=f"{fine_gw['ext']:.5f}".replace("-", "−"), gw_exterr=pc(fine_gw["ext_err"], 3),
         up_fgci=pc(fine_up["gci"], 0), up_ferr=pc(fine_up["true_err"], 1), up_fp=f(fine_up["p"], 2),
         ref_umin=f"{CAV['reference']['umin']:.7f}".replace("-", "−"))
sc = CAV["study_cost"]
V.update(lu_study=f(sc["lu"]["cpu_all"] / sc["lu"]["cpu_finest"], 2), gw_study=f(sc["gw"]["cpu_all"] / sc["gw"]["cpu_finest"], 2))
V["nmax"] = str(NS[-1])
# half-pipe
L, W, B = HP["L"], HP["W"], HP["best"]
for r in L:
    t = r["name"][3:]
    V.update({f"hp{t}_c": k(r["cells"]), f"hp{t}_h": f"{r['h']:,.0f}", f"hp{t}_dp": f(r["dp"], 1), f"hp{t}_t": ct(r["cpu_s"]),
              f"hp{t}_tt": ct(r["thermal_cpu_s"]) if r.get("thermal_cpu_s") else "—", f"hp{t}_y": f(r["yplus_max"], 2),
              f"hp{t}_f": f(r["first"] * 1e6, 1)})
htr = [t for t in HP["triplets"] if t["q"] == "h"]
V["hp_plist"] = ", ".join(f(t["p"], 2) for t in htr if t["p"] is not None)
V.update(hp_ext=f"{B['h_ext']:,.0f}", hp_gci=pc(B["h_gci"], 1), hp_p=f(B["h_p"], 2), hp_dpext=f(B["dp_ext"], 1), hp_dpgci=pc(B["dp_gci"], 1),
         hp_dpp=f(B["dp_p"], 2), hp_bestnames=", ".join(("−1" if n[4:] == "m1" else n[4:]) for n in reversed(B["h_names"])),
         hp_gn=f"{HP['correlations']['h_gnielinski']:,.0f}", hp_ext_gn=sg(B["h_ext"] / HP["correlations"]["h_gnielinski"] - 1),
         hp_fine_gn=sg(L[-1]["h"] / HP["correlations"]["h_gnielinski"] - 1), hp_alpha=f(HP["cost_fit"]["slope"], 1),
         hp_ncase=str(len(L)), hp_finest=L[-1]["name"][3:], hp_finec=k(L[-1]["cells"]), hp_finet=ct(L[-1]["cpu_s"]),
         hp_fineh=f"{L[-1]['h']:,.0f}", hp_fined=sg(L[-1]["h"] / B["h_ext"] - 1))
i26 = {lv["level"]: lv for lv in HP["issue26"]["levels"]}
V["hp_i26_same"] = "the same" if all(abs(i26[n]["h"] - next(r for r in L if r["name"] == "hp_" + m)["h"]) < 0.5
                                     for n, m in (("coarse", "L0"), ("medium", "L1"), ("fine", "L2"))) else "close to the"
if W:
    V.update(w_cells=k(W[0]["cells"]), w_hi=f(W[0]["first"] * 1e6, 1), w_lo=f(W[-1]["first"] * 1e6, 1), w_h0=f"{W[0]['h']:,.0f}", w_h1=f"{W[-1]['h']:,.0f}",
             w_rise=pc(W[-1]["h"] / W[0]["h"] - 1, 1), w_per=pc(2 ** (-HP["first_cell_fit"]["slope"]) - 1, 1),
             w_y0=f(W[0]["yplus_max"], 2), w_y1=f(W[-1]["yplus_max"], 2), w_n=str(len(W)), w_halvings=WORDS.get(round(math.log2(W[0]["first"] / W[-1]["first"])), str(round(math.log2(W[0]["first"] / W[-1]["first"])))))
    byname = {r["name"]: r for r in L + W}
    w0, l0, l1, l3, w4 = byname["hp_W0"], byname["hp_L0"], byname["hp_L1"], byname["hp_L3"], byname["hp_W4"]
    steps = [b_["h"] / a_["h"] - 1 for a_, b_ in zip(W, W[1:])]
    V.update(w_plane=sg(w0["h"] / l0["h"] - 1, 1), w_first1=sg(l1["h"] / w0["h"] - 1, 1), w_step01=sg(l1["h"] / l0["h"] - 1, 1),
             w_steps=", ".join(sg(x, 1) for x in steps), w4_h=f"{w4['h']:,.0f}", w4_t=ct(w4["cpu_s"]), l3_h=f"{l3['h']:,.0f}", l3_t=ct(l3["cpu_s"]),
             l3_c=k(l3["cells"]), w4_l3_cost=f(l3["cpu_s"] / w4["cpu_s"], 0), w_n=WORDS.get(len(W) - 1, str(len(W) - 1)))
else:
    raise SystemExit("the first-cell ladder (hp_W*) is missing from results.json")
tt = [r["thermal_cpu_s"] for r in L if r.get("thermal_cpu_s")]
V.update(hp_tt_lo=ct(min(tt)), hp_tt_hi=ct(max(tt)),
         hp_mon_pct=f(L[-1]["thermal_cpu_s"] * L[-1]["iterations"] / 250 / L[-1]["cpu_s"] * 100, 0) + "%")
V.update(hp_dpL=pc(L[-1]["dp"] / L[0]["dp"] - 1, 1), hp_hL=pc(L[-1]["h"] / L[0]["h"] - 1, 1))
# reactor
rr = RX["runs"]; g = RX["gci"]
V.update(rx_c1=k(rr[0]["cells"]), rx_c2=k(rr[1]["cells"]), rx_c3=k(rr[2]["cells"]), rx_t1=ct(rr[0]["cpu_s"]), rx_t2=ct(rr[1]["cpu_s"]), rx_t3=ct(rr[2]["cpu_s"]),
         rx_np1=f(rr[0]["Np"], 3), rx_np2=f(rr[1]["Np"], 3), rx_np3=f(rr[2]["Np"], 3), rx_nq1=f(rr[0]["Nq"], 3), rx_nq2=f(rr[1]["Nq"], 3), rx_nq3=f(rr[2]["Nq"], 3),
         rx_p=f(g["Np"]["p"], 2), rx_ext=f(g["Np"]["ext"], 2), rx_gci=pc(g["Np"]["gci_fine"], 1), rx_alpha=f(RX["cost_fit"]["slope"], 1),
         rx_eps_p=f(g["eps_ratio"]["p"], 2), rx_e1=pc(rr[0]["eps_ratio"], 0), rx_e3=pc(rr[2]["eps_ratio"], 0),
         rx_next_c=f"{RX['next']['cells_est'] / 1e6:.1f} million", rx_next_t=ct(RX["next"]["cpu_est"]), rx_next_np=f(RX["next"]["Np_pred"], 3),
         rx_ratio=f(RX["next"]["r"], 2), rx_t_ratio=f(rr[2]["cpu_s"] / rr[1]["cpu_s"], 1), rx_c_ratio=f(rr[2]["cells"] / rr[1]["cells"], 1),
         rx_it2=k(rr[1]["iterations"]), rx_it3=k(rr[2]["iterations"]))
# desktop plan
for p in PLAN:
    V.update({f"dk_{p['name']}_c": (f"{p['cells'] / 1e6:.2f} million" if p["cells"] >= 1e6 else ("about " + k(round(p["cells"], -3)) if p["estimate_cells"] else k(p["cells"]))),
              f"dk_{p['name']}_t": ct(p["cpu_est"]), f"dk_{p['name']}_m": f(p["mem_gb"], 1), f"dk_{p['name']}_pred": p["pred_txt"]})
DESK = RES.get("desktop") or {}
V["rx_bg"] = k(next(p for p in PLAN if p["name"] == "pbt_xfine")["background_cells"])


def fill(s):
    def rep(m):
        kk = m.group(1)
        if kk not in V: raise KeyError(f"no value for <<{kk}>>")
        return V[kk]
    return re.sub(r"<<(\w+)>>", rep, s)


META = dict(
    volume=106, issue=31,
    title="How Fine Does the Mesh Need to Be? Accuracy Against Computing Time in Three Process CFD Cases",
    short_title="How Fine Does the Mesh Need to Be?",
    meta=None,
    keywords=["computational fluid dynamics", "mesh independence", "grid convergence index", "Richardson extrapolation",
              "verification", "OpenFOAM", "computing cost", "process engineering"],
)

REFS = {
    'cfdmesh': ('Lee, Q. F. (2026). The CFD mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations'),
    'cfdcost': ('Lee, Q. F. (2026). Buy, outsource or build: What CFD costs a small company. <em>Chmltech Insights</em> (CFD series, Part 6).',
        'https://www.chmltech.com/post/buy-outsource-or-build-what-cfd-costs-a-small-company'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
    'i25': ('Lee, Q. F. (2026). AI surrogate models for CFD: Answers in milliseconds instead of hours, and where they fail. <em>Chmltech Online Journal, 106</em>(25).',
        'https://www.chmltech.com/post/ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail'),
    'i26': ('Lee, Q. F. (2026). Heat transfer in plain, dimple and half-pipe jackets: CFD against the correlations. <em>Chmltech Online Journal, 106</em>(26).',
        'https://www.chmltech.com/post/heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations'),
    'i27': ('Lee, Q. F. (2026). A flow solver in the browser: The lattice Boltzmann method behind the live CFD figures. <em>Chmltech Online Journal, 106</em>(27).',
        'https://www.chmltech.com/post/a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures'),
    'i28': ('Lee, Q. F. (2026). Can an AI agent set up and run a CFD case? Fifteen attempts at five problems in OpenFOAM. <em>Chmltech Online Journal, 106</em>(28).',
        'https://www.chmltech.com/post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam'),
    'botella': ('Botella, O., &amp; Peyret, R. (1998). Benchmark spectral results on the lid-driven cavity flow. <em>Computers &amp; Fluids, 27</em>(4), 421–433.',
        'https://doi.org/10.1016/S0045-7930(98)00002-4'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'roache': ('Roache, P. J. (1994). Perspective: A method for uniform reporting of grid refinement studies. <em>Journal of Fluids Engineering, 116</em>(3), 405–413.',
        'https://doi.org/10.1115/1.2910291'),
    'roache97': ('Roache, P. J. (1997). Quantification of uncertainty in computational fluid dynamics. <em>Annual Review of Fluid Mechanics, 29</em>, 123–160.',
        'https://doi.org/10.1146/annurev.fluid.29.1.123'),
    'richardson': ('Richardson, L. F., &amp; Gaunt, J. A. (1927). The deferred approach to the limit. <em>Philosophical Transactions of the Royal Society of London, Series A, 226</em>, 299–361.',
        'https://doi.org/10.1098/rsta.1927.0008'),
    'gnielinski': ('Gnielinski, V. (1976). New equations for heat and mass transfer in turbulent pipe and channel flow. <em>International Chemical Engineering, 16</em>(2), 359–368.', ''),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
}

ABSTRACT_T = "A finer mesh makes a CFD answer more accurate and more expensive. This paper measures how accuracy grows with computing time in three process cases run with OpenFOAM v1912 on one processor core: a lid-driven cavity with a spectral benchmark, the coolant channel of a half-pipe reactor jacket and a stirred reactor. In the cavity, second-order convection converged at an observed order of <<lu_plo>> to <<lu_phi>>, and packing the same number of cells toward the walls raised it to <<gw_plo>> to <<gw_phi>>; that mesh reached 1% error in <<gw_1>> of CPU time against <<lu_1>> for a uniform mesh. First-order upwind convection was still <<up320_e>> off on <<nmax>> × <<nmax>> cells. The grid convergence index of Celik et al. covered the true error in <<cov2_ok>> of <<cov2_n>> second-order three-mesh studies and missed once, by a factor of <<cov_max>>. The jacket and the reactor converged far more slowly, at orders of only about 0.5 to 1. The jacket coefficient rose by <<hp_hL>> over five meshes, and much of the rise came from the resolution next to the heated wall, even with y⁺ well below 1. The reactor's finest mesh, <<rx_t3>> of CPU time, left an uncertainty of <<rx_gci>> in the power number, or <<rx_gci3>> with the larger safety factor advised at such low orders; on projection, 1% would take years. The paper shows how to choose the coarsest mesh that meets a stated uncertainty and gives a calculator and a desktop package for the next level."

BODY_T = r"""
## Introduction

The CFD series on this site showed that the same problem gives different answers on different meshes, and that the answer settles as the mesh is refined [@cfdmesh]. The CFD papers in this journal each reported a mesh study: three meshes of a stirred reactor [@i24] and of three reactor jackets [@i26], with an observed order of convergence, an extrapolated value and a grid convergence index (GCI) [@celik]. In the trials of AI agents running CFD, every agent ran a mesh study without being asked [@i28]. The surrogate models of Issue 25 were trained on solved cases and carry whatever mesh error those cases have [@i25]. A mesh study says how far the answer on the finest mesh may be from the value an infinitely fine mesh would give. It does not say what the next step of accuracy will cost, and for a small company that is often the deciding question [@cfdcost].

This paper asks how accuracy grows with computing time, and how an engineer should decide that a mesh is fine enough. Three cases were chosen to span the problems a process engineer meets. The first is a lid-driven cavity at a Reynolds number of 1,000, a laminar flow with a spectral benchmark accurate to seven digits [@botella]. Here the true error of every mesh is known, so the GCI can be checked. The second is the coolant channel of the half-pipe jacket solved in Issue 26 [@i26], a turbulent heat transfer case with no exact answer. The third is the stirred reactor of Issue 24 [@i24], a full three-dimensional case whose finest mesh already took hours. All runs used OpenFOAM v1912 [@openfoam] on one core, and every CPU time quoted is the solver's own.

## Mesh Studies in Brief

A mesh study solves the same case on meshes of different fineness and watches a quantity \(\varphi\) that the design needs. Each mesh has a representative cell size \(h\), found from its number of cells \(N\) and the number of dimensions \(D\) the mesh is refined in, Eq. (1); a one-cell-thick slice counts as two-dimensional:

TEX h = \left( \frac{1}{N} \right)^{1/D}, \qquad r_{21} = \frac{h_2}{h_1}, \qquad r_{32} = \frac{h_3}{h_2}

where mesh 1 is the finest and mesh 3 the coarsest. If the error falls as \(h^p\), the observed order \(p\) follows from the two changes \(\varepsilon_{21} = \varphi_2 - \varphi_1\) and \(\varepsilon_{32} = \varphi_3 - \varphi_2\), Eq. (2), with \(s\) the sign of \(\varepsilon_{32}/\varepsilon_{21}\); for equal ratios \(q\) is zero, otherwise Eq. (2) is solved by iteration [@celik]:

TEX p = \frac{1}{\ln r_{21}} \left| \ln \left| \frac{\varepsilon_{32}}{\varepsilon_{21}} \right| + q(p) \right|, \qquad q(p) = \ln \frac{r_{21}^{\,p} - s}{r_{32}^{\,p} - s}

Richardson's extrapolation then estimates the value on an infinitely fine mesh [@richardson], Eq. (3):

TEX \varphi_{\mathrm{ext}} = \frac{r_{21}^{\,p}\, \varphi_1 - \varphi_2}{r_{21}^{\,p} - 1}

and the GCI of the fine mesh [@celik], Eq. (4), is an uncertainty band around \(\varphi_1\) meant to contain the exact answer:

TEX \mathrm{GCI}_{\mathrm{fine}} = \frac{1.25\, \left| (\varphi_1 - \varphi_2)/\varphi_1 \right|}{r_{21}^{\,p} - 1}

The factor 1.25 is the safety factor that Celik et al. adopt for studies of three or more meshes [@celik], following Roache [@roache97]. Roache first proposed a factor of 3 [@roache], and that larger value is still advised when the observed order is far below the formal order of the scheme, where the asymptotic behaviour the formula assumes is in doubt. The procedure needs the changes to shrink steadily. If they grow, or change sign, no order can be found and the study needs another mesh. Figure 1 sets out the steps as a decision. The GCI measures only the error of the mesh. It says nothing about the turbulence model, the boundary conditions or the geometry, which the earlier papers in this journal checked separately [@i26, @cfdtrust].

FIG fig1-procedure || A mesh study as a decision: three meshes, the same quantity, the observed order, the extrapolated value and the GCI, then a comparison with what the design needs. Each step finer costs several times more than the last. || A row of four boxes joined by arrows: three meshes; the same quantity from converged runs; the observed order p; the extrapolated value and the GCI, with a safety factor of 1.25, or 3 at low orders. An arrow leads down to a green box: compare the GCI with what the design needs, then use the fine mesh or refine once more, changing the mesh where it matters first. An orange box on the left notes the cost of each step finer: about 10 to 15 times per halving of the cell size in the 2D cavity, and 5 times for 2.5 times the cells in the 3D reactor, with a dashed arrow from the green box to it. ||

## The Three Cases

Table 1 lists the cases. Each was refined by a constant ratio in every direction, so that the procedure above applies.

TABLE The three cases, the quantity watched in each and the meshes solved. All runs are steady, on one core.
| Case | Physics and solver | Quantity | Reference | Meshes | Ratio per level |
| Lid-driven cavity, Re 1,000 | Laminar, simpleFoam; three mesh families | Minimum horizontal velocity on the vertical centreline, \(u_{\min}\) | <<ref_umin>> at \(y = 0.1717\), spectral [@botella] | 20² to <<nmax>>², five per family | 2 |
| Half-pipe jacket channel | Turbulent, simpleFoam with wall-resolved k–ω SST [@menter]; periodic slice; temperature solved after the flow by a separate periodic eigen-solve in Python [@i26] | Heat transfer coefficient on the vessel wall, h; pressure drop per metre | None exact; Gnielinski <<hp_gn>> W/m²K for a straight duct [@gnielinski] | <<hp_c_list>> cells | √2 in-plane and first cell |
| Stirred reactor, pitched-blade turbine | Turbulent, steady MRF with k–ε; one 90° sector [@i24] | Power number Np | None exact; textbook 1.27 to 1.29 [@i24] | <<rx_c1>>, <<rx_c2>> and <<rx_c3>> cells | About 1.4 |

### 3.1 Lid-driven cavity

The cavity is the case of the Part 3 post [@cfdmesh]: a unit square with the top wall sliding at unit speed, at a Reynolds number of 1,000, solved to steady state with initial residuals below 10⁻⁸ for pressure and 10⁻⁹ for velocity. Three families of meshes were run, each from 20 × 20 to <<nmax>> × <<nmax>> cells, doubling each time. The first family is uniform, with bounded second-order linear-upwind convection, as in the Part 3 post. The second uses the same scheme and the same number of cells, but packs them toward the walls, each half of each side growing fourfold toward the middle. The third is uniform with first-order upwind convection, still a common default for robustness. The error of each mesh is measured against the spectral value of Botella and Peyret [@botella]. The 20² to 160² uniform runs reproduce the Part 3 values to all printed digits; the same benchmark tested the browser solver of Issue 27 [@i27].

### 3.2 Half-pipe jacket channel

The jacket case is the Issue 26 model unchanged: a 20 mm periodic slice of the 3 in. half-pipe coil, with water at 1.44 m/s and the flow held by a body force [@i26]. The temperature is solved afterwards as a periodic fully developed field by Issue 26's own eigen-solver, a Python and SciPy program, not OpenFOAM. Issue 26 used three meshes, each √2 finer than the last in every direction of the cross-section and in the height of the first cell at the wall. Here the ladder runs one level coarser and one level finer, five meshes in all. The coarse, medium and fine meshes of Issue 26 gave <<hp_i26_same>> coefficients as before. Two further ladders keep the cross-section of the medium level and thin only the cells at the walls, from a first cell of <<w_hi>> to <<w_lo>> µm. In the first, the cell counts stay fixed, so the cells also grow faster away from the wall as the first cell shrinks. In the second, the growth rate stays fixed at the medium mesh's, and cells are added near the walls instead (<<g_cells_lo>> to <<g_cells_hi>> cells). The run stopped when the Nusselt number and friction factor changed by less than 0.1% over 1,000 iterations and the wall shear balanced the driving force within 2%.

### 3.3 Stirred reactor

The reactor case is the pitched-blade turbine of Issue 24, solved as one 90° sector of the 10 m³ tank with a moving reference frame for the impeller [@i24]. Its three meshes were not run again: they took <<rx_t1>>, <<rx_t2>> and <<rx_t3>> of CPU time in Issue 24, and the same machine was used here. Their results are reanalysed with the same procedure as the other two cases.

### 3.4 How time was measured

Every flow-solver time quoted is the solver's own CPU time, the ExecutionTime that OpenFOAM writes to its log, on one core of a 2.3 GHz cloud processor; the jacket's temperature-solve times are Python process times of the same core. Wall-clock time is not used: the machine has two cores, and other work ran on the second core during these runs. Shared memory and cache still slow a run a little. The 80² and 160² uniform cavity runs took <<rep80>> and <<rep160>> here against 6.3 s and 87 s in the Part 3 post, so single times carry about <<rep_noise>> of noise. The ratios between meshes, which are what this paper uses, are steadier. CPU time also depends on the stopping rule. The jacket's rule asks for at least 1,000 further iterations after the result has settled, a fixed confirmation window that adds relatively more to the coarse meshes and so flattens the jacket's cost growth; on the finest mesh the coefficient had settled within 0.01% after <<l3_settle>> of the <<hp_finet>> reported (Table 3). The cavity's strict residual rule does the opposite: it costs relatively more on the fine meshes and steepens the cavity's cost growth.

## Results

### 4.1 Lid-driven cavity

Table 2 and Figure 2 give the cavity results. On the uniform second-order meshes the error fell from <<lu20_e>> on 20² to <<lu320_e>> on <<nmax>>², at an observed order of <<lu_plo>> to <<lu_phi>>, close to the scheme's nominal two. Packing the cells toward the walls, where the velocity changes fastest, cut the error at every size and raised the order to <<gw_plo>> to <<gw_phi>>: the 160² wall-packed mesh, <<gw160_e>> off in <<gw160_t>>, nearly matched the 320² uniform mesh (<<lu320_e>>, <<lu320_t>>) at <<gw160_frac>> of its CPU time. The first-order upwind meshes converged at an order of only <<up_plo>> to <<up_phi>>, still rising. Even on 320² they were <<up320_e>> off, worse than the 40² second-order mesh. Upwind convection smears the flow like extra viscosity, and here that error swamps the benefit of more cells.

TABLE Lid-driven cavity at Re 1,000: error in the minimum centreline velocity against the spectral benchmark, and solver CPU time, for each mesh family.
| Cells per side | Cells | Uniform, second-order | Packed toward the walls | Uniform, first-order |
<<cav_rows>>

FIG fig2-cavity || Lid-driven cavity at Re 1,000: (a) error in the minimum centreline velocity against the number of cells, with lines of first and second order for reference; (b) the same error against solver CPU time on one core. The dashed line marks 1%. || Two log–log charts. In (a) the uniform second-order line falls at close to the second-order slope, the wall-packed line lies below it and falls faster, and the first-order line falls slowly from 60% to about 10%. In (b) the same three lines against time: the wall-packed mesh crosses 1% in about two seconds, the uniform mesh in about ten, and the first-order line stays above 5% up to about a quarter of an hour, its last point. ||

CPU time grew faster than the number of cells: as cells to the power <<lu_alpha>> for the uniform meshes and <<gw_alpha>> for the wall-packed ones, fitted over the 80², 160² and 320² meshes. Each halving of the cell size multiplies the cells by four, and the solver needs more iterations to converge a finer mesh. Halving the cell size therefore cost about <<lu_step>> times the CPU time on the uniform meshes. Predicting the 320² value from the three meshes before it, with Richardson's formula, gave it within <<pt_lu>> on the uniform meshes and <<pt_gw>> on the wall-packed ones. The wall-packed meshes reached 1% error in <<gw_1>> of CPU time and the uniform meshes in <<lu_1>>, <<gw_lu_1>> times longer. The first-order meshes needed about <<up_10>> to reach 10%. For 1%, the projection of Section 5 gives about <<up1_mid>>; it depends strongly on the order, which was still rising: at its formal order of 1 the same projection gives <<up1_p1>>, and the full spread of reasonable choices runs from <<up1_lo>> to <<up1_hi>>. Read it as months to years, not as a date.

### 4.2 Does the GCI tell the truth?

The cavity is the one case here where the GCI can be tested, because the true error is known. Each family gives three three-mesh studies of three quantities: the minimum horizontal velocity and the maximum and minimum vertical velocities on the centrelines. Figure 3 plots the true error of the finest mesh in each study against its GCI. For the second-order meshes, where the observed order was close to the formal order of 2, the band contained the exact value in <<cov2_ok>> of <<cov2_n>> studies. <<miss_text>> The band was not generous: in <<near_gw>> of the nine wall-packed studies the true error was 90 to 99% of the GCI, so at a safety factor of 1.25 it was only just wide enough. On the three finest uniform meshes (<<lu_fns>> cells per side) the GCI was <<lu_fgci>> against a true error of <<lu_ferr>>, and the extrapolated value, <<lu_ext>>, was within <<lu_exterr>> of the benchmark. For the wall-packed family the GCI was <<gw_fgci>> against <<gw_ferr>>. All <<cov1_n>> first-order studies were covered, but that says little: in <<cov1_p0>> of them the observed order was close to zero and the GCI above <<cov1_gmin>>. On the finest first-order meshes the GCI was <<up_fgci>> on a mesh that was <<up_ferr>> off, with an observed order of <<up_fp>>, so it correctly warned that the answer was not yet worth using. The test supports the GCI where the observed order is near the formal order. It does not test it at the low orders of the jacket and the reactor.

FIG fig3-gci-coverage || True error of the finest mesh in each three-mesh study of the cavity against its GCI, for three quantities and three mesh families. Points below the line are covered by the GCI. || A log–log scatter with a diagonal line. Nearly all points lie below the line in a shaded band; one point sits just above it. The first-order points lie far to the right, with GCIs of tens to thousands of per cent. ||

### 4.3 Half-pipe jacket channel

Table 3 and Figure 4 give the jacket results. Both the coefficient and the pressure drop rose with every refinement, and the steps shrank slowly. The coefficient rose by <<hp_hL>> from the coarsest to the finest mesh, and the observed order was <<hp_plist>> for successive triplets, well below the nominal two of the schemes. On the three finest meshes (levels <<hp_bestnames>>) the extrapolated coefficient was <<hp_ext>> W/m²K with a GCI of <<hp_gci>>, and the extrapolated pressure drop <<hp_dpext>> Pa/m with a GCI of <<hp_dpgci>>. For h, at an order this far below 2, Roache's larger safety factor of 3 is the safer choice; it gives a GCI of <<hp_gci3>> [@roache]. The pressure drop converged at an order of <<hp_dpp>>; with the same factor its GCI would be <<hp_dpgci3>>. The extrapolated coefficient sits <<hp_ext_gn>> from the Gnielinski correlation for a straight duct on the hydraulic diameter [@gnielinski], which is itself uncertain by about ±10% and does not see the cold corners of the half-pipe. The finest mesh, <<hp_finec>> cells and <<hp_finet>> of CPU time, was still <<hp_fined>> from the extrapolated value. The slow convergence was at least regular: from levels 0 to 2 alone, Richardson's formula predicted <<pt_hp_pred>> W/m²K for the next level, and the level-3 run gave <<pt_hp_act>> W/m²K. That tests the next step only; the extrapolated limit itself moved from <<ext_a>> to <<ext_b>> to <<ext_c>> W/m²K over successive triplets. The temperature solve, run once on a converged flow, took <<hp_tt_lo>> to <<hp_tt_hi>>; the stopping rule repeats it after every 250 iterations, which added about <<hp_mon_pct>> to the finest run.

TABLE Half-pipe jacket channel: the refinement ladder. Every level refines the in-plane cells and the first-cell height by √2. Flow CPU is simpleFoam's to the stopping rule, with the CPU at which h had settled within 0.01% in brackets; the temperature solve (Python), run once on the converged flow, is listed separately.
| Level | Cells | First cell (µm) | Max. y⁺ | h (W/m²K) | Δp (Pa/m) | Flow CPU (settled) | Temperature CPU |
<<hp_rows>>

FIG fig4-halfpipe || Half-pipe jacket channel: (a) heat transfer coefficient on the vessel wall against the number of cells, with the CPU time of each run, the extrapolated value with its GCI band and the Gnielinski value for a straight duct; (b) the coefficient on the medium cross-section as the cells at the walls are made thinner, with the cell counts fixed (the growth rate rises) or the growth rate fixed (cells added), with the largest y⁺ of each run. || Two charts. In (a) the coefficient rises steadily with every refinement, the steps getting smaller only slowly, toward an extrapolated value above all the meshes; the Gnielinski line lies near it. In (b) both ladders rise together as the first cell is halved again and again, although y⁺ is already well below one on every run. ||

The two wall ladders explain much of the slow convergence (Figure 4b). With the cell counts fixed, thinning the first cell from <<w_hi>> to <<w_lo>> µm, <<w_halvings>> halvings, raised the coefficient from <<w_h0>> to <<w_h1>> W/m²K, <<w_rise>>, in steps of <<w_steps>>, and the largest y⁺ fell from <<w_y0>> to <<w_y1>>. That ladder also raised the growth rate of the cells away from the wall, from <<w_gr0>> to <<w_gr1>>. The fixed-growth ladder separates the two: holding the growth rate at <<g_gr>> and adding cells instead, the same first cells gave <<g_h0>> to <<g_h1>> W/m²K, <<g_rise>>, almost the same rise. In both ladders the number of cells within 50 µm of the wall, where y⁺ is below about <<y50>> and much of the thermal resistance of water (Prandtl number about 5) sits, roughly doubled: from <<n50_w0>> to <<n50_w4>> with the counts fixed and from <<n50_g0>> to <<n50_g4>> with the growth fixed. So the drift follows the resolution next to the wall, the first cell and the cells just above it, not the growth rate; these runs cannot separate the first cell from its neighbours. With the first cell held at <<w_hi>> µm, refining the cross-section from level 0 to level 1 raised h by only <<w_plane>>; on that cross-section, thinning the first cell to the level-1 height raised it by <<w_first1>>. Most of the <<w_step01>> step between the two levels came from the cells at the wall. The thinnest first cell on the medium cross-section gave <<w4_h>> W/m²K in <<w4_t>> of CPU time, more than the level-3 mesh of <<l3_c>> cells gave (<<l3_h>> W/m²K) in <<l3_t>>, <<w4_l3_cost>> times longer. By the usual rule, a first cell at y⁺ below 1 is fine enough for a wall-resolved model, and every one of these runs met it. The heat transfer coefficient did not agree. These runs do not show which part of the model causes the drift; the agents in Issue 28 met the same drift and chose different ways round it [@i28]. For heat transfer with this model, refine the cells at the heated wall on their own and watch the coefficient, rather than stopping at y⁺ = 1.

### 4.4 Stirred reactor

Table 4 gives the reactor's three meshes from Issue 24. The power number rose from <<rx_np1>> to <<rx_np2>> to <<rx_np3>> at an observed order of <<rx_p>>, giving an extrapolated value of <<rx_ext>> and a GCI of <<rx_gci>> on the fine mesh, or <<rx_gci3>> with the safety factor of 3, which suits an order this far below the scheme's formal order. The fine mesh had <<rx_c_ratio>> times the cells of the medium one and took <<rx_t_ratio>> times the CPU time: it needed <<rx_it3>> iterations to settle against <<rx_it2>>. The pumping number changed by <<rx_nq21>> and then <<rx_nq32>> between meshes: the changes grew instead of shrinking, so no order could be found. The ratio of the dissipation integrated over the tank to the shaft power rose from <<rx_e1>> to <<rx_e3>> at an order of only <<rx_eps_p>>, far from settled, as Issue 24 reported [@i24]. One more level on the same ladder, about <<rx_ratio>> times finer in each direction, would have about <<rx_next_c>> cells. On the cost growth between the two finest meshes it would take about <<rx_next_t>> of CPU time, and if the order held it would give Np of about <<rx_next_np>>.

TABLE Stirred reactor, pitched-blade turbine (Issue 24): the three meshes, with the GCI analysis repeated here.
| Mesh | Cells (sector) | Iterations | CPU time | Np | Nq | Dissipation / shaft power |
<<rx_rows>>

### 4.5 All three cases on one time axis

Figure 5 puts the three cases on one chart of error against CPU time. For the cavity the error is the true error; for the jacket and the reactor it is the change from the extrapolated value, which is only an estimate. The online version is live: pick a case to step through its meshes, drawn with the flow, beside its point on the chart.

FIG fig5-accuracy-per-hour || Error against solver CPU time for all three cases: the cavity's three mesh families against the benchmark, and the jacket coefficient and the reactor power number against their extrapolated values. The dashed lines mark 10% and 1%. In the online version the figure is live: pick a case, or compare all, to step through the meshes from coarse to fine. || A log–log chart. The two second-order cavity lines fall steeply, crossing 1% within seconds. The first-order cavity line falls slowly and stays above 10%. The jacket line starts near 10% at under a minute and falls slowly to a few per cent at tens of minutes. The reactor line starts near 10% at minutes and reaches about 6% at two and a half hours. ||

## What Each Per Cent Costs

Table 5 and Figure 6 give the CPU time each case needed to reach an error of 10%, 5% and 1% against the best estimate of the exact value: the benchmark for the cavity, the extrapolated value for the jacket and the reactor. Inside the meshes run, the time is interpolated between runs. Beyond the finest mesh it is projected by one method throughout, also used in Table 6 and the appendix script: the observed order of the finest meshes and the growth of CPU time between the two finest meshes. Because such a projection reaches far beyond the meshes run, the table also gives the spread from the other reasonable choices: the cost growth fitted over the three finest meshes, the order of the next-coarser meshes and, for first-order upwind, its formal order of 1. Read the projections as orders of magnitude.

TABLE Solver CPU time on one core to reach a stated error against the benchmark (cavity) or the extrapolated value (jacket, reactor). Projected values assume the observed order and the cost growth of the two finest meshes hold; the range in brackets is the spread of other reasonable choices.
| Case | 10% | 5% | 1% |
<<cost_rows>>

FIG fig6-cost-to-tolerance || CPU time on one core of the mesh that reaches 10%, 5% and 1% in each case. Hatched bars are projected beyond the finest mesh run, with lines showing the spread of other reasonable choices. || A horizontal bar chart on a log time axis. The two second-order cavity families reach 1% in seconds. The first-order cavity needs minutes for 10% and hours for 5%, and its projected 1% lies between months and years. The jacket reaches 5% in minutes; its projected 1% takes days to weeks. The reactor reaches 10% in minutes, a projected 5% in several hours and a projected 1% in years. ||

Four lessons follow. First, a better mesh beats a bigger one. Putting cells where the flow changes fastest cut the cavity's cost to 1% by a factor of <<gw_lu_1>>, and a second-order scheme instead of first-order made 1% reachable at all. Second, the order of convergence decides the price of accuracy. Halving the error costs a factor of \(2^{D\alpha/p}\) in CPU time, where \(\alpha\) is the growth of cost with cells. In 2D with \(p = 2\) and the uniform cavity's growth, that is a factor of about <<cost2d>>; in 3D with \(p = 1\) and the reactor's growth it is about <<cost3d>>. Third, in turbulent and three-dimensional cases 1% is usually out of reach and not needed. The jacket and the reactor converged at orders near 1, so their uncertainty falls slowly, and the correlations a process design is checked against carry ±10 to ±20% [@i26, @cfdtrust]. A GCI of 5% is then a reasonable target, provided it is computed with the safety factor of 3 that such low orders call for, since the cavity test did not cover them. Fourth, the mesh study itself is cheap compared with its finest mesh. Because each level costs several times the last, the two coarser meshes add only about <<lu_study_pct>> to the finest mesh's time in the cavity, <<rx_study_pct>> in the reactor and <<hp_study_pct>> in the jacket, whose cost grew more slowly with cells.

CALLOUT Choose the uncertainty the design needs before choosing the mesh: about 5% for a coefficient that will be compared with a ±10 to ±20% correlation. Run three meshes about 1.4 to 2 times apart and compute the GCI, with a safety factor of 3 if the observed order is far below the scheme's. If it is too large, first move cells to where the flow changes fastest, use a second-order scheme, and check the cells at heated walls; refine everywhere only after that. Use the appendix script to see what one more level would cost before starting it.

## The Finest Mesh on Your Own PC

The workspace that produced these results has two shared cores and runs of a few hours at most. A desktop PC can go one level further on each case, and the download sets that up. Table 6 lists the runs, with the CPU time estimated by the projection method of Section 5, the memory from the peaks measured here, and the value that extrapolation predicts. The predictions use the same formula that, from the three meshes before each finest mesh here, predicted the finest within <<pt_hp>> in the jacket and <<pt_cav>> in the second-order cavity. A desktop core is often faster than this workspace's, so the times are likely to be upper estimates. Memory was measured on the meshes run here and scaled up: the flow solver needed <<mem_lu320>> GB for the 320² cavity and <<mem_hpL3>> GB for the level-3 jacket, but the jacket's Python temperature solve needed <<mem_thL3>> GB on level 3, growing slightly faster than the cells. That solve, not the flow solver, sets the jacket's memory. The reactor's figure covers the flow solver only; snappyHexMesh, which builds its mesh, usually needs more, so allow at least twice as much. <<desktop_text>>

TABLE The next level of each case, packaged to run on a desktop PC (Linux, or Windows with WSL, and OpenFOAM v1912). CPU time is estimated for one core of this workspace. Memory is the peak estimated from measurements here: the flow solver, or for the jacket the larger Python temperature solve; for the reactor, snappyHexMesh needs more.
| Run | Cells | Estimated CPU time | Estimated memory (GB) | Predicted value |
<<desk_rows>>

## Limits of the Study

Three cases cannot cover every flow a process engineer meets; flows with separation, free surfaces or reactions converge in their own ways. The CPU times come from one shared cloud core, with another job on the second core, and carry the noise noted above; parallel runs on several cores scale differently and were not tested. Desktop memory was scaled from runs here, not measured on the desktop meshes. Only the cavity has an exact answer, so the GCI was tested only where the observed order was near the formal order; the jacket and the reactor converge at much lower orders, where the safety factor is a choice, not a tested value. For the jacket and the reactor the error is measured against the extrapolated value, which carries its own uncertainty and moved between triplets, and the projections beyond the finest mesh assume that the observed order and cost growth hold, which they may not: they are orders of magnitude. The wall ladders show that the jacket coefficient follows the resolution next to the wall, but not which part of the model causes it. The reactor meshes were not rerun; their times come from Issue 24 on the same machine. The stopping rules of each case affect its cost. Finally, a mesh study measures only the error of the mesh, not that of the model or the geometry.

## Conclusions

- On a laminar case with a known answer, the grid convergence index covered the true error in <<cov2_ok>> of <<cov2_n>> second-order three-mesh studies and missed once, by a factor of <<cov_max>>, though often only just. It can be trusted as a guide where the changes shrink steadily at close to the scheme's formal order; at lower orders use a safety factor of 3.
- The order of convergence sets the cost of accuracy. Second-order convection on a mesh packed toward the walls reached 1% in the cavity in <<gw_1>> of CPU time, a uniform mesh in <<lu_1>>; first-order convection was still <<up320_e>> off after <<up320_t>>, and on projection would need months to years for 1%.
- In the half-pipe jacket the coefficient rose by <<hp_hL>> over <<hp_ncase_w>> meshes, and much of the rise came from the resolution next to the heated wall, even with y⁺ well below 1. For heat transfer, refine the wall cells on their own and watch the coefficient.
- In the three-dimensional reactor, <<rx_t3>> of CPU time left an uncertainty of <<rx_gci>> in the power number (<<rx_gci3>> with a safety factor of 3); one more level would take about <<rx_next_t>>, and 1% would take years on projection.
- Set the uncertainty the design needs first, about 5% where the answer will be compared with a correlation, and choose the coarsest mesh that meets it. Improve where the cells are and the scheme before adding cells everywhere.

## Appendix: A Mesh Study Calculator

The script below takes three or more meshes of one case, each with its cell count, the quantity of interest and the CPU time. It applies the procedure of Celik et al. [@celik] to the three finest and reports the observed order, the extrapolated value and the GCI. It then estimates the cells, CPU time and expected GCI of one more level, and the cost of bringing the error against the extrapolated value down to a target, by the projection method of Section 5. For the jacket's three finest meshes and a 1% target it reports an order of <<hp_p>>, a GCI of <<hp_gci>> and a projected <<jh1_mid>>, as in Table 5. The download also holds the cavity and jacket case writers, the reanalysis of the reactor study, every case's set-up, results and gzipped solver logs, the script that rebuilds every table in this paper and the desktop package.

CODE appendix || Mesh study calculator: observed order, extrapolated value, GCI, and the cost of going finer (Python 3, standard library only).
"""


def rows():
    out = []
    for n in NS:
        cells = by["lu"][n]["cells"]
        cell = lambda fm: (f"{pc(by[fm][n]['err']['umin'], 2 if abs(by[fm][n]['err']['umin']) < 0.1 else 1)}, {ct(by[fm][n]['cpu_s'])}" if n in by[fm] else "—")
        out.append(f"| {n} | {k(cells)} | {cell('lu')} | {cell('gw')} | {cell('up')} |")
    V["cav_rows"] = "\n".join(out)
    lab = {"m1": "−1", "0": "0 (Issue 26 coarse)", "1": "1 (Issue 26 medium)", "2": "2 (Issue 26 fine)", "3": "3", "4": "4"}
    V["hp_rows"] = "\n".join(f"| {lab[r['name'][4:]]} | {k(r['cells'])} | {f(r['first'] * 1e6, 1)} | {f(r['yplus_max'], 2)} | {r['h']:,.0f} | {f(r['dp'], 1)} | "
                             f"{ct(r['cpu_s'])} ({ct(r['cpu_settle_s'])}) | {ct(r['thermal_cpu_s']) if r.get('thermal_cpu_s') else '—'} |" for r in L)
    V["hp_c_list"] = ", ".join(k(r["cells"]) for r in L)
    V["rx_rows"] = "\n".join(f"| {r['level']} | {k(r['cells'])} | {k(r['iterations'])} | {ct(r['cpu_s'])} | {f(r['Np'], 3)} | {f(r['Nq'], 3)} | {pc(r['eps_ratio'], 0)} |" for r in rr) + \
        f"\n| Extrapolated (GCI) | | | | {f(g['Np']['ext'], 3)} ({pc(g['Np']['gci_fine'], 1)}) | not defined | not settled |"
    lines = []
    for r in SUM["cost_rows"]:
        cells = []
        for t in ("10", "5", "1"):
            v = r["cpu"][t]
            if v is None: cells.append("—")
            elif r["projected"].get(t): cells.append(f"About {ct(v)}, projected ({ct(r['spread'][t][0])} to {ct(r['spread'][t][1])})")
            else: cells.append(ct(v))
        lines.append(f"| {r['label']} | " + " | ".join(cells) + " |")
    V["cost_rows"] = "\n".join(lines)
    V["desk_rows"] = "\n".join(f"| {p['label']} | {V['dk_' + p['name'] + '_c']} | {V['dk_' + p['name'] + '_t']} | {V['dk_' + p['name'] + '_m']}{' (temperature solve)' if p.get('mem_thermal_gb') else (' (solver only)' if p['name'] == 'pbt_xfine' else '')} | {p['pred_txt']} |" for p in PLAN)


rows()
V["lu_step"] = f(4 ** CAV["cost_fit"]["lu"]["slope"], 0)
PT, PC_ = HP["prediction_test"], CAV["prediction_test"]
V.update(pt_hp_pred=f"{PT['pred']:,.0f}", pt_hp_act=f"{PT['actual']:,.0f}", pt_hp=pcs(PT["err"]), pt_lu=pcs(PC_["lu"]["err"]), pt_gw=pcs(PC_["gw"]["err"]),
         pt_cav=pcs(max(abs(PC_["lu"]["err"]), abs(PC_["gw"]["err"]))))
V["cost2d"] = f(2 ** CAV["cost_fit"]["lu"]["slope"], 1)
V["hp_ncase_w"] = WORDS.get(len(L), str(len(L)))
V["rx_nq21"] = pc(rr[1]["Nq"] / rr[0]["Nq"] - 1, 1); V["rx_nq32"] = pc(rr[2]["Nq"] / rr[1]["Nq"] - 1, 1)
V["rx_study_pct"] = f((rr[0]["cpu_s"] + rr[1]["cpu_s"]) / rr[2]["cpu_s"] * 100, 0) + "%"
V["hp_study_pct"] = f((L[-3]["cpu_s"] + L[-2]["cpu_s"]) / L[-1]["cpu_s"] * 100, 0) + "%"
V["cost3d"] = f(2 ** (3 * RX["cost_fit"]["slope"] / 1.0), 0)
V["lu_study_pct"] = f((sc["lu"]["cpu_all"] / sc["lu"]["cpu_finest"] - 1) * 100, 0) + "%"
V["rep80"] = ct(by["lu"][80]["cpu_s"]); V["rep160"] = ct(by["lu"][160]["cpu_s"])
V["rep_noise"] = f(max(abs(by["lu"][80]["cpu_s"] / 6.29 - 1), abs(by["lu"][160]["cpu_s"] / 86.67 - 1)) * 100, 0) + "%"
V["miss_text"] = (f"The {'one miss was' if len(miss) == 1 else str(len(miss)) + ' misses were'} small: {V['miss_list']}." if miss else "There were no misses.")
if DESK:
    V["desktop_text"] = "Results from a desktop run: " + "; ".join(f"{k_}: {v.get('summary', '')}" for k_, v in DESK.items()) + "."
else:
    V["desktop_text"] = fill("The jacket's level-4 mesh has <<dk_hp_L4_c>> cells; the reactor's cell count is an estimate, since its background mesh of <<rx_bg>> cells is refined further at the impeller when it is built. At the time of publication these runs had not been made. When they are, the results will be added to this paper as an update, and the predictions in Table 6 will be tested against them.")
c2, c1 = CAV["coverage_second_order"], CAV["coverage_first_order"]
V.update(cov2_ok=str(c2["covered"]), cov2_n=str(c2["n"]), cov1_n=str(c1["n"]), cov1_p0=WORDS.get(c1["p_near_zero"], str(c1["p_near_zero"])),
         cov1_gmin=f"{c1['gci_min_near_zero'] * 100:,.0f}%", near_gw=WORDS.get(c2["near_gw"], str(c2["near_gw"])))
V["gw160_frac"] = "an " + {17: "seventeenth", 18: "eighteenth", 16: "sixteenth", 15: "fifteenth"}.get(round(by["lu"][320]["cpu_s"] / by["gw"][160]["cpu_s"]), f"1/{round(by['lu'][320]['cpu_s'] / by['gw'][160]['cpu_s'])}")
def proj(label, t="1"):
    r = next(x for x in SUM["cost_rows"] if x["label"] == label); return r["cpu"][t], r["spread"].get(t)
v, sp = proj("Cavity, first-order upwind")
upr = next(x for x in SUM["cost_rows"] if x["label"] == "Cavity, first-order upwind"); r_up = fam["up"][-1]
import importlib
t_p1 = r_up["cpu_s"] * ((abs(r_up["err"]["umin"]) / 0.01) ** (2 / 1.0)) ** upr["alpha"][0]
V.update(up1_mid=ct(v), up1_lo=ct(sp[0]), up1_hi=ct(sp[1]), up1_p1=ct(t_p1))
V["jh1_mid"] = ct(proj("Jacket h (periodic slice)")[0])
V.update(rx_gci3=pc(RX["gci3_Np"], 0), hp_gci3=pc(B["h_gci3"], 0), hp_dpgci3=pc(B["dp_gci3"], 1))
exts = [t["ext"] for t in HP["triplets"] if t["q"] == "h" and t["ext"]]
V.update(ext_a=f"{exts[0]:,.0f}", ext_b=f"{exts[1]:,.0f}", ext_c=f"{exts[2]:,.0f}")
G = HP["G"]; Wf = [r for r in W if r.get("growth") or r["name"].startswith("hp_W")]
import math as _m
sys_path_ok = True
V.update(w_gr0=f"{HP['wall_growth'][0]:.3f}", w_gr1=f"{HP['wall_growth'][1]:.3f}", g_gr=f"{G[0]['growth'][0]:.3f}",
         g_h0=f"{G[0]['h']:,.0f}", g_h1=f"{G[-1]['h']:,.0f}", g_rise=pc(G[-1]["h"] / G[0]["h"] - 1, 1),
         g_cells_lo=k(min(r["cells"] for r in G)), g_cells_hi=k(max(r["cells"] for r in G)))
V["l3_settle"] = ct(L[-1]["cpu_settle_s"])
def _growth(length, n, first):
    lo, hi = 1 + 1e-9, 3.0
    for _ in range(200):
        r_ = (lo + hi) / 2
        if first * (r_ ** n - 1) / (r_ - 1) > length: hi = r_
        else: lo = r_
    return r_
def n50(r):
    g_ = _growth(0.6 * 0.0414, r["n_plane"][1], r["first"]); return int(math.log(1 + 50e-6 * (g_ - 1) / r["first"]) / math.log(g_))
V.update(n50_w0=str(n50(W[0])), n50_w4=str(n50(W[-1])), n50_g0=str(n50(G[0])), n50_g4=str(n50(G[-1])),
         y50=f"{W[0]['yplus_max'] / (W[0]['first'] / 2) * 50e-6:.0f}")
MM = RES["memory"]["measured"]
V.update(mem_lu320=f(MM["solver_lu320"], 2), mem_hpL3=f(MM["solver_hp_L3"], 2), mem_thL3=f(MM["thermal_hp_L3"], 1))
V["cost2d"] = f(2 ** next(x for x in SUM["cost_rows"] if x["label"] == "Cavity, uniform")["alpha"][0], 1)
V["cost3d"] = f(2 ** (3 * next(x for x in SUM["cost_rows"] if x["label"].startswith("Reactor"))["alpha"][0]), 0)
META["meta"] = fill("Three OpenFOAM cases show how CFD accuracy grows with computing time, when the grid convergence index can be trusted, and how to pick the coarsest mesh that will do.")
ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "meshcost_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="meshcost_appendix.py", label="Appendix script", note="Mesh study calculator: observed order, extrapolated value, GCI and the cost of going finer (Python 3)"),
    dict(file="chmltech-mesh-accuracy-per-hour.zip", label="Model and desktop package",
         note="Cavity and jacket case writers, the reactor reanalysis, every case's set-up and results, the summary script, and the finest meshes set up to run on your own PC, with README"),
]
