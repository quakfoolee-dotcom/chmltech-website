"""Chmltech Online Journal, Vol. 106, Issue 24: CFD of a Stirred Reactor: Three Impellers Against Textbook Power and
Pumping Numbers (Nov 30 2026).

Worked case: reactor R-101 of the equipment sizing series (10 m3, T = H = 2.34 m, four baffles), a Rushton turbine, a
45 deg pitched blade turbine and a generic hydrofoil, D = 0.88 m at 84 rpm, solved in OpenFOAM v1912 (steady MRF,
k-epsilon). Every number in the text comes from content/journal/proc/models/stirred/results.json (summarise.py);
placeholders <<name>> are filled by V below, so the text cannot drift from the model."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
RES = json.load(open(os.path.join(HERE, "models", "stirred", "results.json")))
RX, RUNS, CMP, DUTY, MS, SM = RES["reactor"], RES["runs"], RES["comparison"], RES["duty"], RES["mesh_study"], RES["second_model"]

PUBLISHED = "2026-11-30"
SLUG = "cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers"
DIVISION = "Division of Clean Energy Technology Innovation"


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=0): return f"{abs(x) * 100:.{d}f}%"
def sci(x):
    m, e = f"{x:.0e}".split("e"); return f"{m} × 10" + ("⁻" if int(e) < 0 else "") + str(abs(int(e))).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
def sgn(x, d=0): return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"


IMPS = ["rushton", "pbt", "hydrofoil"]
NAME = {"rushton": "Rushton turbine", "pbt": "pitched blade turbine", "hydrofoil": "hydrofoil"}
V = dict(T=f(RX["T"]), D=f(RX["D"]), C=f(RX["C"]), B=f(RX["B"] * 1000, 0), DT=f(RX["D_over_T"], 3), Re=f"{RX['Re'] / 1e6:.2f}",
         tip=f(RX["tip_speed"]), mrf_r=f(RX["mrf_r"]), shaft=f(2 * RX["R_shaft"] * 1000, 0),
         hf_tip=f(RX["hydrofoil"]["tip_angle"], 0), hf_pitch=f(RX["hydrofoil"]["pitch"]),
         post_p=f(RX["post_base"]["p_kW"]), post_blend=f(RX["post_base"]["blend"], 0))
for imp in IMPS:
    if imp not in RUNS: continue
    a, c, d = RUNS[imp], CMP[imp], DUTY[imp]
    p = imp[:3]
    V.update({f"{p}_cells": f"{a['cells']:,}", f"{p}_cells_tank": f"{a['cells_whole_tank']:,}",
              f"{p}_it": f"{a['solver']['iterations']:,}", f"{p}_cpu": f(a['solver']['cpu_s'] / 60, 0),
              f"{p}_np": f(c["Np_torque"]), f"{p}_npw": f(c["Np_walls"]), f"{p}_npe": f(c["Np_eps"]),
              f"{p}_eps": pc(c["eps_ratio"]), f"{p}_bal": pc(abs(a["torque_balance"]), 2),
              f"{p}_ppress": pc(a["torque"]["impeller_pressure_share"], 1),
              f"{p}_npref": f(c["Np_ref"]), f"{p}_nppost": f(c["Np_post"]),
              f"{p}_vsref": sgn(c["Np_vs_ref"]), f"{p}_vspost": sgn(c["Np_vs_post"]),
              f"{p}_nq": f(c["Nq_cfd"]), f"{p}_nqalt": f(c["Nq_cfd_alt"]), f"{p}_nqpost": f(c["Nq_post"]), f"{p}_nqvs": sgn(c["Nq_vs_post"]),
              f"{p}_yp": f(a["yplus_blades"]["median"], 0), f"{p}_yp10": f(a["yplus_blades"]["p10"], 0), f"{p}_yp90": f(a["yplus_blades"]["p90"], 0),
              f"{p}_skew": f"{a['mesh']['skew_faces']:,}", f"{p}_nonorth": f"{a['mesh'].get('severe_nonortho', 0):,}", f"{p}_nomax": f(a['mesh']['max_nonortho'], 0), f"{p}_skmax": f(a["mesh"]["max_skew"], 1), f"{p}_faces": f"{a['mesh']['faces']:,}",
              f"{p}_zone": pc(a["dissipation"]["impeller_zone_share"]), f"{p}_zonev": pc(a["dissipation"]["zone_volume_share"], 0),
              f"{p}_p84": f(d["P84_kW"]), f"{p}_p84post": f(d["P84_post_kW"]), f"{p}_rpm": f(d["rpm_equal_power"], 0), f"{p}_rpmpost": f(d["rpm_equal_power_post"], 0),
              f"{p}_q": f(d["Q_equal_power"]), f"{p}_qpost": f(d["Q_equal_power_post"]), f"{p}_bl": f(d["blend_equal_power_s"], 0),
              f"{p}_bl84": f(d["blend84_s"], 0), f"{p}_blpost": f(d["blend_post_s"], 0), f"{p}_turn": f(d["turnover_equal_power_s"], 1),
              f"{p}_res": sci(max(a['solver']['final_initial_residuals'].values()))})
EXTRA = RES.get("extra", {})
V.update({k: v for k, v in EXTRA.items()})


def fill(s):
    def rep(m):
        k = m.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    return re.sub(r"<<(\w+)>>", rep, s)


META = dict(
    volume=106, issue=24,
    title="CFD of a Stirred Reactor: Three Impellers Against Textbook Power and Pumping Numbers",
    short_title="CFD of a Stirred Reactor: Three Impellers",
    meta=fill("Steady MRF CFD of a 10 m³ baffled reactor with Rushton, pitched blade and hydrofoil impellers: power numbers <<rus_np>>, <<pbt_np>> and <<hyd_np>> against textbook values."),
    keywords=["computational fluid dynamics", "stirred tank", "power number", "pumping number", "Rushton turbine",
              "pitched blade turbine", "hydrofoil impeller", "multiple reference frame"],
)

REFS = {
    'agpost': ('Lee, Q. F. (2026). Sizing an agitator: Impeller types, flow patterns and power. <em>Chmltech Insights</em>.',
        'https://www.chmltech.com/post/sizing-an-agitator-impeller-types-flow-patterns-and-power.html'),
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for.html'),
    'cfdmesh': ('Lee, Q. F. (2026). The mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers.html'),
    'cfdturb': ('Lee, Q. F. (2026). Turbulence models in plain language. <em>Chmltech Insights</em> (CFD series, Part 4).',
        'https://www.chmltech.com/post/turbulence-models-in-plain-language.html'),
    'hemrajani': ('Hemrajani, R. R., &amp; Tatterson, G. B. (2004). Mechanically stirred vessels. In E. L. Paul, V. A. Atiemo-Obeng, &amp; S. M. Kresta (Eds.), <em>Handbook of industrial mixing: Science and practice</em> (pp. 345–390). Wiley.',
        'https://doi.org/10.1002/0471451452.ch6'),
    'grenville': ('Grenville, R. K., &amp; Nienow, A. W. (2004). Blending of miscible liquids. In E. L. Paul, V. A. Atiemo-Obeng, &amp; S. M. Kresta (Eds.), <em>Handbook of industrial mixing: Science and practice</em> (pp. 507–542). Wiley.',
        'https://doi.org/10.1002/0471451452.ch9'),
    'nienow': ('Nienow, A. W. (1997). On impeller circulation and mixing effectiveness in the turbulent flow regime. <em>Chemical Engineering Science, 52</em>(15), 2557–2565.',
        'https://doi.org/10.1016/S0009-2509(97)00072-9'),
    'bujalski': ('Bujalski, W., Nienow, A. W., Chatwin, S., &amp; Cooke, M. (1987). The dependency on scale of power numbers of Rushton disc turbines. <em>Chemical Engineering Science, 42</em>(2), 317–326.',
        'https://doi.org/10.1016/0009-2509(87)85061-3'),
    'rutherford': ('Rutherford, K., Mahmoudi, S. M. S., Lee, K. C., &amp; Yianneskis, M. (1996). The influence of Rushton impeller blade and disk thickness on the mixing characteristics of stirred vessels. <em>Chemical Engineering Research and Design, 74</em>(A3), 369–378.',
        ''),
    'chapple': ('Chapple, D., Kresta, S. M., Wall, A., &amp; Afacan, A. (2002). The effect of impeller and tank geometry on power number for a pitched blade turbine. <em>Chemical Engineering Research and Design, 80</em>(4), 364–372.',
        'https://doi.org/10.1205/026387602317446407'),
    'kresta': ('Kresta, S. M., &amp; Wood, P. E. (1993). The mean flow field produced by a 45° pitched blade turbine: Changes in the circulation pattern due to off bottom clearance. <em>The Canadian Journal of Chemical Engineering, 71</em>(1), 42–53.',
        'https://doi.org/10.1002/cjce.5450710107'),
    'fort': ('Fořt, I., &amp; Jirout, T. (2011). A study on blending characteristics of axial flow impellers. <em>Chemical and Process Engineering, 32</em>(4), 311–319.',
        'https://doi.org/10.2478/v10176-011-0025-3'),
    'luo': ('Luo, J. Y., Issa, R. I., &amp; Gosman, A. D. (1994). Prediction of impeller induced flows in mixing vessels using multiple frames of reference. <em>IChemE Symposium Series, 136</em>, 549–556.',
        ''),
    'brucato': ('Brucato, A., Ciofalo, M., Grisafi, F., &amp; Micale, G. (1998). Numerical prediction of flow fields in baffled stirred vessels: A comparison of alternative modelling approaches. <em>Chemical Engineering Science, 53</em>(21), 3653–3684.',
        'https://doi.org/10.1016/S0009-2509(98)00149-3'),
    'deglon': ('Deglon, D. A., &amp; Meyer, C. J. (2006). CFD modelling of stirred tanks: Numerical considerations. <em>Minerals Engineering, 19</em>(10), 1059–1068.',
        'https://doi.org/10.1016/j.mineng.2006.04.001'),
    'coroneo': ('Coroneo, M., Montante, G., Paglianti, A., &amp; Magelli, F. (2011). CFD prediction of fluid flow and mixing in stirred tanks: Numerical issues about the RANS simulations. <em>Computers &amp; Chemical Engineering, 35</em>(10), 1959–1968.',
        'https://doi.org/10.1016/j.compchemeng.2010.12.007'),
    'joshi': ('Joshi, J. B., Nere, N. K., Rane, C. V., Murthy, B. N., Mathpati, C. S., Patwardhan, A. W., &amp; Ranade, V. V. (2011). CFD simulation of stirred tanks: Comparison of turbulence models. Part I: Radial flow impellers. <em>The Canadian Journal of Chemical Engineering, 89</em>(1), 23–82.',
        'https://doi.org/10.1002/cjce.20446'),
    'murthy': ('Murthy, B. N., &amp; Joshi, J. B. (2008). Assessment of standard k–ε, RSM and LES turbulence models in a baffled stirred vessel agitated by various impeller designs. <em>Chemical Engineering Science, 63</em>(22), 5468–5495.',
        'https://doi.org/10.1016/j.ces.2008.06.019'),
    'wu': ('Wu, H., &amp; Patterson, G. K. (1989). Laser-Doppler measurements of turbulent-flow parameters in a stirred mixer. <em>Chemical Engineering Science, 44</em>(10), 2207–2221.',
        'https://doi.org/10.1016/0009-2509(89)85155-3'),
    'reid': ('Reid, A., Rossi, R., Cottini, C., &amp; Benassi, A. (2025). CFD simulation of a Rushton turbine stirred-tank using open-source software with critical evaluation of MRF-based rotation modeling. <em>arXiv</em>, 2508.03176.',
        'https://arxiv.org/abs/2508.03176'),
    'launder': ('Launder, B. E., &amp; Spalding, D. B. (1974). The numerical computation of turbulent flows. <em>Computer Methods in Applied Mechanics and Engineering, 3</em>(2), 269–289.',
        'https://doi.org/10.1016/0045-7825(74)90029-2'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
}

# ---- mesh study and second model --------------------------------------------------------------------------------------
if MS:
    R_ = MS["runs"]; G_ = MS["gci"]
    V.update(ms_c_cells=f"{R_[0]['cells']:,}", ms_m_cells=f"{R_[1]['cells']:,}", ms_f_cells=f"{R_[2]['cells']:,}",
             ms_c_np=f(R_[0]["Np"]), ms_m_np=f(R_[1]["Np"]), ms_f_np=f(R_[2]["Np"]),
             ms_c_nq=f(R_[0]["Nq"]), ms_m_nq=f(R_[1]["Nq"]), ms_f_nq=f(R_[2]["Nq"]),
             ms_c_eps=pc(R_[0]["eps_ratio"]), ms_m_eps=pc(R_[1]["eps_ratio"]), ms_f_eps=pc(R_[2]["eps_ratio"]),
             ms_np_fm=sgn(G_["Np"]["change_fine_medium"], 1), ms_np_mc=sgn(G_["Np"]["change_medium_coarse"], 1),
             ms_nq_fm=sgn(G_["Nq"]["change_fine_medium"], 1), ms_nq_mc=sgn(G_["Nq"]["change_medium_coarse"], 1),
             ms_r21=f(G_["Np"]["r21"]), ms_r32=f(G_["Np"]["r32"]),
             ms_np_mono="monotonic" if G_["Np"]["monotonic"] else "not monotonic",
             ms_nq_mono="monotonic" if G_["Nq"]["monotonic"] else "not monotonic")
    for q in ("Np", "Nq"):
        g = G_[q]
        V[f"ms_{q.lower()}_p"] = f(g["p"], 1) if g["p"] else "not defined"
        V[f"ms_{q.lower()}_ext"] = f(g["extrapolated"]) if g["extrapolated"] else "not defined"
        V[f"ms_{q.lower()}_gci"] = pc(g["gci_fine"], 1) if g["gci_fine"] is not None else "not defined"
for imp in SM:
    b = SM[imp]; a = RUNS[imp]; p = imp[:3]
    V.update({f"{p}_rk_np": f(b["Np"]["impeller"]), f"{p}_rk_npw": f(b["Np"]["stationary"]),
              f"{p}_rk_nq": f(list(b["pumping"].values())[0]["Nq"]), f"{p}_rk_eps": pc(b["dissipation"]["ratio_to_shaft_power"]),
              f"{p}_rk_dnp": sgn(b["Np"]["impeller"] / a["Np"]["impeller"] - 1, 1),
              f"{p}_rk_dnq": sgn(list(b["pumping"].values())[0]["Nq"] / list(a["pumping"].values())[0]["Nq"] - 1, 1),
              f"{p}_rk_it": f"{b['solver']['iterations']:,}"})

ABSTRACT_T = "Agitators in small plants are sized with handbook power and pumping numbers; computational fluid dynamics (CFD) is often offered as the better way. This paper tests what a modest CFD study adds. Reactor R-101 of the Chmltech equipment sizing series, a 10 m³ baffled tank 2.34 m across, was solved with three impellers of 0.88 m diameter at 84 rpm: a Rushton turbine, a 45° pitched blade turbine and a generic four-blade hydrofoil. The steady multiple-reference-frame k–ε model ran in OpenFOAM on periodic sectors of <<cells_lo>> to <<cells_hi>> cells, <<cpu_lo>> to <<cpu_hi>> minutes of one processor core each. Power numbers from the impeller torque were <<rus_np>>, <<pbt_np>> and <<hyd_np>>, matched by the reaction torque on the tank walls within <<bal_max>>; pumping numbers were <<rus_nq>>, <<pbt_nq>> and <<hyd_nq>>. The pitched blade value is <<pbt_vsref_abs>> below a published measurement for similar geometry. The Rushton value matches the textbook 5, but thin-disc turbines at this scale measure <<bj_lo>> to <<bj_hi>>, so the model reads low and the match is partly fortuitous. The dissipation integral recovered only <<eps_lo>> to <<eps_hi>> of the shaft power, so power should be taken from torque. A three-mesh study of the pitched blade turbine showed the power number still rising with refinement (<<ms_c_np>>, <<ms_m_np>>, <<ms_f_np>>), with a grid convergence index of <<ms_np_gci>> on the finest mesh, so a mesh uncertainty of that order remains. For R-101 the post's textbook values hold within about 10%, and the motor is unchanged. The solved flow fields are published."

BODY_T = r"""
## Introduction

The agitator of reactor R-101 was sized in an earlier Insights post the way most agitators in small plants are sized: a power number and a pumping number for each impeller type were taken from published tables, and the power, the impeller flow and the blend time followed from them [@agpost]. The post showed the circulation of each impeller in an interactive 3D model, but the flow field in that model was schematic, drawn to look right rather than solved. The CFD series on the same site then argued that a simulation is worth paying for only when it can be trusted, and that trust comes from checks against hand calculations, published data and a finer mesh [@cfd1, @cfdmesh].

This paper applies those checks to R-101 itself. It asks three questions. Does a steady CFD model of the kind a small engineering team can run reproduce the published power and pumping numbers of three common impellers? Which of the several ways of extracting power from a CFD result can be relied on? And do the numbers used in the Insights post survive the comparison?

Stirred tanks are among the most studied applications of CFD. The multiple-reference-frame (MRF) method, which solves the flow around the impeller in a rotating frame and the rest of the tank in a stationary one, was introduced for mixing vessels by Luo and co-workers [@luo]; Brucato et al. compared empirical impeller boundary conditions with two methods that solve the impeller flow, the steady inner–outer method (a close relative of MRF) and the transient sliding mesh, and found that both of the latter gave satisfactory mean flows without empirical input [@brucato]. Later work showed how strongly the results depend on mesh, discretization and turbulence model [@deglon, @coroneo], and long reviews compared turbulence models for radial and axial impellers against laser measurements [@joshi, @murthy]. A recent open-source study of a Rushton turbine with OpenFOAM reached similar conclusions and noted that power estimated from the dissipation rate falls well short of power from torque [@reid]. Most of this work is on laboratory tanks of 0.2 to 0.5 m. This paper solves a production-scale reactor with the same open-source tools, on the modest computing power a small company would have, and reports the cost alongside the results.

## The Reactor and the Impellers

R-101 is the 10 m³ batch reactor of the equipment sizing series: a flat-bottomed cylinder with the liquid depth equal to the diameter, four flat baffles a twelfth of the diameter wide, and a thin, water-like batch liquid [@agpost]. All of these values, the impeller diameter and the speed are imported into the model from the source of the Insights post, so that the paper and the post describe the same vessel. Three choices the post did not make are made here: the impeller sits one third of the tank diameter off the bottom, the usual position; the baffles are flush with the wall; and blades, disc and baffles are treated as surfaces of zero thickness. Table 1 lists the geometry and Figure 1 shows it.

FIG fig1-geometry || Geometry of R-101: (a) side view with the dimensions and the rotating zone of the model (the dashed lines below the shaft mark the frictionless core on the axis); (b)–(d) the three impellers seen from above, with the four baffles and the periodic sector solved for each (shaded). || Side view of the flat-bottomed tank, 2.34 m wide and as deep, with two baffles, the shaft, a Rushton turbine 0.88 m across at one third of the depth and the dashed rotating zone around it; three plan views show the Rushton turbine with its disc in a 180-degree sector, and the pitched blade turbine and the four-blade hydrofoil in 90-degree sectors, all with four baffles. ||

TABLE Geometry and operating conditions of R-101 as modelled.
| Item | Value | Source |
| Vessel | Flat-bottomed cylinder, T = <<T>> m, liquid depth H = T, 10 m³ | Insights post [@agpost] |
| Baffles | Four, width T/12 = <<B>> mm, flush with the wall, zero thickness | Post; flush mounting chosen here |
| Liquid | Density 1,000 kg/m³, viscosity 1 mPa·s | Post |
| Impeller | D = <<D>> m (D/T = <<DT>>), clearance C = T/3 = <<C>> m, 84 rpm, tip speed <<tip>> m/s | Post; clearance chosen here |
| Reynolds number | ρND²/μ = <<Re>> × 10⁶, fully turbulent | Computed |
| Shaft | <<shaft>> mm diameter, rotating, from the liquid surface to 0.15 m below the impeller; below it a frictionless core of the same diameter runs to the bottom (the axis of the mesh) | Chosen here |
| Rushton turbine | Six flat blades, length D/4, height D/5; disc 3D/4 | Standard proportions |
| Pitched blade turbine | Four flat blades at 45°, width D/5, from r = 0.09 m with no hub, pumping down | Standard proportions; no hub chosen here |
| Hydrofoil | Four twisted blades of constant pitch, tip angle <<hf_tip>>°, chord 0.16 m at the root to 0.10 m at the tip, from r = 0.09 m with no hub, pumping down | Generic design, chosen here |

The hydrofoil needs a word of explanation. The best-known hydrofoil, the three-blade Lightnin A310, has a power number near 0.3 [@hemrajani], but three blades and four baffles share no common angle smaller than a full turn, so its model would need the whole tank. A four-blade hydrofoil shares a 90° period with the baffles and can be solved on a quarter of the tank, like the pitched blade turbine. The blades here are twisted flat plates of constant pitch, steep near the hub and shallow at the tip, without the camber of a commercial profile. Its results describe that generic shape and should be compared with commercial hydrofoils only as a class.

## Method

### 3.1 Mesh

Each case was meshed in three steps. A structured mesh of the periodic sector was built first, in cylindrical layers from the shaft to the wall and from the bottom to the liquid surface, with a radial line at each baffle position. The impeller was then cut in with snappyHexMesh as a set of internal faces snapped to the blade surfaces and turned into walls on both sides, with the cells near the blades refined twice and those in a cylinder around the impeller once. Finally the mesh faces on the baffle planes were split into walls. The rotating zone is a cylinder of radius <<mrf_r>> m, halfway between the blade tips and the baffle edges, extending 0.26 m above and below the impeller.

The sector is the smallest angle that holds a whole number of blades and of baffles: 180° for the six-blade Rushton turbine and 90° for the two four-blade impellers. Its two cut faces are joined by a cyclic condition, so the solution repeats around the tank. Table 2 gives the cell counts; for the whole tank they are equivalent to <<rus_cells_tank>> cells for the Rushton turbine and <<pbt_cells_tank>> for the others. The mesh check flagged <<rus_skew>> of <<rus_faces>> faces in the Rushton mesh, where the disc meets the fine cells near the shaft, <<hyd_skew>> in the hydrofoil mesh and <<pbt_skew>> in the pitched blade mesh as highly skewed (maximum skewness <<rus_skmax>>, <<hyd_skmax>> and <<pbt_skmax>>). The axial-impeller meshes also have <<pbt_nonorth>> (pitched blade) and <<hyd_nonorth>> (hydrofoil) faces above 70° non-orthogonality, up to <<ax_nomax>>°, all where the cells are snapped to the blade surfaces; the Rushton mesh has none above <<rus_nomax>>°. These are warnings rather than failures, and they were handled with one non-orthogonal corrector and limited gradient and Laplacian schemes, but they are one more reason the near-blade solution is approximate.

### 3.2 Model and solution

The steady Reynolds-averaged equations were solved with the simpleFoam solver of OpenFOAM v1912 [@openfoam], using the standard k–ε model [@launder] with standard wall functions on every wall. In the rotating zone the equations include the Coriolis and centrifugal terms of the MRF method, and the blades are held in one position relative to the baffles, a so-called frozen rotor [@luo]: the four blades of the axial impellers 22.5° from a baffle, and the six Rushton blades 15° or 45° from the nearest baffle. The liquid surface is flat and frictionless, which is reasonable in a baffled tank at this speed. Convection of momentum used a bounded second-order upwind scheme and convection of k and ε a first-order one; pressure and velocity were coupled by SIMPLE with under-relaxation of 0.3 and 0.6. Each case ran in segments of 250 iterations, and after each segment the power number from the impeller, the power number from the tank walls and the pumping number were recorded. A case was taken as converged when all three had changed by less than 0.5% over the last 750 iterations; every equation was forced to solve at least once in every iteration, so no field could stop updating unnoticed [@cfdturb]. The first-cell y⁺ on the blades, from the near-wall turbulence energy, had a median of <<pbt_yp>> on the pitched blade turbine (10th to 90th percentile <<pbt_yp10>> to <<pbt_yp90>>), <<hyd_yp>> on the hydrofoil and <<rus_yp>> on the Rushton turbine. That is above the range of about 30 to 300 usually recommended for wall functions, so the wall shear on the blades is only roughly represented. Because pressure carries more than 99% of the impeller torque (Section 5), this matters little for the power number, but it is one reason the mesh study below still shows change.

TABLE Runs on the medium mesh with the standard k–ε model.
| Impeller | Sector | Cells | Iterations | CPU time, one core (min) | Largest final residual | Wall torque against impeller torque |
| Rushton turbine | 180° | <<rus_cells>> | <<rus_it>> | <<rus_cpu>> | <<rus_res>> | within <<rus_bal>> |
| Pitched blade turbine | 90° | <<pbt_cells>> | <<pbt_it>> | <<pbt_cpu>> | <<pbt_res>> | within <<pbt_bal>> |
| Hydrofoil | 90° | <<hyd_cells>> | <<hyd_it>> | <<hyd_cpu>> | <<hyd_res>> | within <<hyd_bal>> |

### 3.3 Quantities extracted

The power drawn by the impeller is the torque the liquid exerts on its blades, from pressure and wall shear on both faces of every blade, times the angular speed; the power number follows from Eq. (1):

TEX N_p = \frac{P}{\rho N^3 D^5} = \frac{2\pi N\,\Gamma}{\rho N^3 D^5}

where Γ is the torque and N the speed in revolutions per second. In a steady state the same torque must be taken by the baffles, wall and bottom, so the torque on the stationary walls gives a second, independent power number. A third comes from the energy balance: in steady operation all the power is dissipated in the liquid, and the integral of the turbulent dissipation rate ε over the volume should equal it, Eq. (2):

TEX P_\varepsilon = \rho \int_V \varepsilon \, dV

The pumping number is the flow discharged by the impeller divided by ND³, Eq. (3). For the Rushton turbine the discharge is the outward radial flow through a cylinder just outside the blade tips, over the blade height; for the two axial impellers it is the downward flow through a disc of the impeller diameter just below the blades. The result depends on where the surface is drawn, so each value is given on a second surface as well: one and a half times the blade height for the Rushton turbine, and 5 cm lower for the axial impellers.

TEX N_q = \frac{Q}{N D^3}

The blend time, the time for an addition to reach 95% uniformity, follows from the turbulent correlation of Eq. (4), which holds for a single impeller in a baffled tank with H = T within about ±10% [@grenville]:

TEX N\,t_{95} = \frac{5.2}{N_p^{1/3}} \left(\frac{T}{D}\right)^2

OpenFOAM's built-in function objects for forces and fluxes did not run in the build used, so torques, fluxes, volumes and the dissipation integral were computed from the written fields by a Python script, which is part of the downloadable model. The volume it computes is 10.0 m³ less the shaft, a check on the geometry code.

## Results: Flow Patterns

Figure 2 shows the solved mean flow in a vertical plane midway between two baffles. The Rushton turbine throws a radial jet to the wall, where it divides into two loops, one above and one below the impeller: the classic two-loop pattern of a radial-flow impeller. The two axial impellers drive a single loop, down from the impeller, out across the bottom, up the wall and back down near the shaft. With the impeller at one third of the depth and D/T near 0.38, the discharge of both axial impellers leaves at an angle and reaches the bottom about halfway to the wall rather than straight below, a known feature of pitched blade turbines at this clearance [@kresta]. The hydrofoil's stream is more nearly vertical and slower near the impeller than that of the pitched blade turbine at the same speed.

FIG fig2-flow-patterns || Solved mean flow in a vertical plane midway between baffles at 84 rpm: in-plane speed as a fraction of the tip speed (<<tip>> m/s), with streamlines. The coloured bar marks the impeller. || Three panels of the right half of the tank: the Rushton turbine sends a radial jet to the wall that splits into loops above and below the impeller; the pitched blade turbine and the hydrofoil drive one loop, down from the impeller, along the bottom, up the wall and down near the shaft, with the hydrofoil's flow weaker near the impeller. ||

These are the patterns the Insights post drew by hand, which is some reassurance about the post's 3D model. The upper loop of the Rushton turbine and the single loop of the axial impellers fill the whole depth. The slowest liquid is in the eyes of the circulation loops, about <<eye_r>> m out and <<eye_z>> m up, and in the layer under the liquid surface, both by the shaft (<<shaft_top>> of the tip speed) and in the corner by the wall (<<corner>>), against plane averages of <<plane_avg>>; for the two axial impellers the bottom under the impeller is also slow (<<bot_ax>>).

## Results: Power

Table 3 and Figure 3 give the power numbers. The torque on the impeller and the reaction torque on the tank walls agree within <<pbt_bal>> for the pitched blade turbine, <<rus_bal>> for the Rushton turbine and <<hyd_bal>> for the hydrofoil, which shows that each solution is close to a steady state and that the torque calculation closes. Pressure on the blade faces provides <<pbt_ppress>> of the impeller torque of the pitched blade turbine and <<rus_ppress>> of that of the Rushton turbine; wall shear is a small correction, as expected at this Reynolds number.

TABLE Power numbers from three CFD routes, against published values and the values used in the Insights post.
| Impeller | Impeller torque | Wall torque | Dissipation integral | Published | Insights post |
| Rushton turbine | <<rus_np>> | <<rus_npw>> | <<rus_npe>> (<<rus_eps>> of the power) | about <<rus_npref_g>> [@hemrajani] | <<rus_nppost>> |
| Pitched blade turbine | <<pbt_np>> | <<pbt_npw>> | <<pbt_npe>> (<<pbt_eps>>) | <<pbt_npref>> at D/T = 1/3 [@fort] | <<pbt_nppost>> |
| Hydrofoil (generic, four blades) | <<hyd_np>> | <<hyd_npw>> | <<hyd_npe>> (<<hyd_eps>>) | about <<hyd_npref_g>> for a three-blade A310 [@hemrajani] | <<hyd_nppost>> |

FIG fig3-power-numbers || Power numbers of the three impellers from the impeller torque, the torque on the tank walls and the dissipation integral, against the published values (for the hydrofoil, a three-blade A310) and those used in the Insights post (log scale). || Grouped bar chart on a log scale: for each impeller the two torque routes agree closely; the dissipation integral is well below them; published and post values are close to the torque results. ||

The Rushton turbine's <<rus_np>> is <<rus_vsref>> from the value of about 5 usually quoted for standard proportions [@hemrajani, @nienow]. That value is not a constant: the power number of a Rushton turbine falls as its disc and blades get thicker, and differs from one size of turbine to another for that reason [@bujalski, @rutherford]. Blades of zero thickness, as modelled here, are the thin end of that range. Measured power numbers for thin-disc turbines at the scale of R-101 are nearer <<bj_lo>> to <<bj_hi>> (Bujalski's fit for disc thickness ratios of 0.01 to 0.02 [@bujalski]), so a zero-thickness model would be expected to read above 5, and the <<rus_np>> found here is, if anything, low against like-for-like data. Part of the agreement with 5.0 is fortuitous. An independent OpenFOAM study of a 0.27 m laboratory Rushton turbine with MRF and the k–ω SST model found 5.4 to 5.5 on three meshes [@reid]; why the model here reads lower is not established, though the coarse near-blade cells and the k–ε model are candidates.

The pitched blade turbine's <<pbt_np>> is <<pbt_vsref>> from the 1.29 that Fořt and Jirout measured for a four-blade 45° turbine at D/T = 1/3 [@fort]. The power number of pitched blade turbines depends on the ratio of impeller to tank diameter and on the off-bottom clearance, but not on blade thickness [@chapple], so the zero-thickness blades matter less here than for the Rushton turbine; R-101 has a larger impeller and a different clearance from the tests, so a difference of this size is within the spread of the published data. The mesh study in Section 7 shows that this impeller's power number also rises with mesh refinement.

The generic hydrofoil's <<hyd_np>> is <<hyd_vsref>> from the value of about 0.3 quoted for the three-blade A310 [@hemrajani]. A hydrofoil's power number depends on its blade number, angle and camber, all of which differ from the A310's, so the closeness is partly coincidence. The result confirms the order of magnitude of the post's value but cannot test the value of any particular commercial impeller.

The dissipation integral recovers only <<rus_eps>> of the Rushton turbine's shaft power, <<pbt_eps>> of the pitched blade turbine's and <<hyd_eps>> of the hydrofoil's. This shortfall is a known property of RANS models in stirred tanks [@joshi, @murthy, @reid]: the k–ε model under-predicts dissipation in the impeller stream, and the first-order scheme for ε and the coarse resolution of the trailing vortices add to it. About <<rus_zone>> of the Rushton turbine's computed dissipation is in the rotating zone, which holds <<rus_zonev>> of the volume; Wu and Patterson's laser measurements put 60% of the power into the impeller region [@wu]. The practical point is simple.

CALLOUT Take power from the torque on the impeller, and check it against the torque on the tank walls. Power estimated by integrating the turbulent dissipation of a k–ε model fell <<short_lo>> to <<short_hi>> short on the medium meshes here, and <<short_fine>> short on the finest.

## Results: Pumping

The pumping numbers are in Table 4 and Figure 4. On the surfaces described in Section 3.3, the Rushton turbine discharges at Nq = <<rus_nq>>, the pitched blade turbine at <<pbt_nq>> and the hydrofoil at <<hyd_nq>>. Against the values used in the Insights post these are <<rus_nqvs>>, <<pbt_nqvs>> and <<hyd_nqvs>>.

TABLE Pumping numbers on the discharge surface and on an alternative surface, against the values used in the Insights post.
| Impeller | Discharge surface | Nq | Alternative surface | Nq | Insights post |
| Rushton turbine | Cylinder just outside the tips, blade height | <<rus_nq>> | 1.5 × blade height | <<rus_nqalt>> | <<rus_nqpost>> |
| Pitched blade turbine | Disc of diameter D just below the blades | <<pbt_nq>> | 5 cm lower | <<pbt_nqalt>> | <<pbt_nqpost>> |
| Hydrofoil | Disc of diameter D just below the blades | <<hyd_nq>> | 5 cm lower | <<hyd_nqalt>> | <<hyd_nqpost>> |

FIG fig4-pumping-numbers || Pumping numbers from the CFD on two discharge surfaces, against the values used in the Insights post. || Grouped bar chart: Rushton turbine <<rus_nq>> on the discharge surface and <<rus_nqalt>> on the taller surface, against <<rus_nqpost>> in the post; pitched blade turbine <<pbt_nq>> and <<pbt_nqalt>> against <<pbt_nqpost>>; hydrofoil <<hyd_nq>> and <<hyd_nqalt>> against <<hyd_nqpost>>. ||

A pumping number is less precise than a power number, measured or computed. It depends on the surface, on whether only the outward flow is counted, and, in experiments, on how the velocity profile is integrated; published values for the Rushton turbine run from about 0.7 to 0.8 depending on such choices [@nienow, @hemrajani]. For the two axial impellers the value changes little between the two surfaces (<<pbt_nqsurf>> and <<hyd_nqsurf>>); for the Rushton turbine the taller cylinder catches <<rus_nqsurf_abs>> more flow, because it also takes in liquid entrained into the jet above and below the blades. On the main surfaces all three are within about 10% of the post's values, close enough that the post's flows and turnover times stand.

## Mesh and Model Sensitivity

The pitched blade turbine was solved on three meshes, with <<ms_ratio>> and then <<ms_ratio2>> times the cells of the last (Table 5 and Figure 5). From coarse to medium the power number changed by <<ms_np_mc>> and from medium to fine by <<ms_np_fm>>; the pumping number changed by <<ms_nq_mc>> and <<ms_nq_fm>>. The power number is still moving on the finest mesh, and the change is <<ms_np_mono>>. Following the procedure of Celik et al. [@celik], the observed order is <<ms_np_p>>, the extrapolated power number <<ms_np_ext>> and the grid convergence index on the fine mesh <<ms_np_gci>>; for the pumping number the change grew with refinement (<<ms_nq_mc>>, then <<ms_nq_fm>>), so no order or extrapolation can be defined and the fine-mesh value carries an uncertainty of at least the last change. An observed order near 1, well below the formal second order of the scheme, means the meshes are not yet in the range where Richardson extrapolation is reliable. The extrapolated value happens to fall close to the 1.29 measured by Fořt and Jirout [@fort], but it should be read as a sign that the fine mesh is still a few percent low, not as a prediction. The iterative error on the fine mesh is not small against the mesh change, as the procedure assumes, so the index should be read as approximate. The fine-mesh run had not fully stopped moving: when it met the 0.5% convergence test the impeller-torque power number was still falling by about <<ms_f_drift>> per 250 iterations, and the wall-torque value was <<ms_f_npw>>, about <<ms_f_bal>> lower; the coarse mesh's two torques differ by <<ms_c_bal>>. The share of power recovered by the dissipation integral rose from <<ms_c_eps>> to <<ms_f_eps>> with refinement, as the impeller stream was resolved better, but stayed well short of 100%.

TABLE Mesh study of the pitched blade turbine (standard k–ε).
| Mesh | Cells in the 90° sector | Np, impeller torque | Nq | Dissipation integral, share of power |
| Coarse | <<ms_c_cells>> | <<ms_c_np>> | <<ms_c_nq>> | <<ms_c_eps>> |
| Medium | <<ms_m_cells>> | <<ms_m_np>> | <<ms_m_nq>> | <<ms_m_eps>> |
| Fine | <<ms_f_cells>> | <<ms_f_np>> | <<ms_f_nq>> | <<ms_f_eps>> |

FIG fig5-mesh-study || Power number and pumping number of the pitched blade turbine on three meshes. || Two line charts against cells on a log scale: the power number rises from coarse to medium to fine; the pumping number changes less. ||

The medium mesh, used for all three impellers, therefore carries a mesh uncertainty in the power number of the order of the medium-to-fine change. The same refinement on the 180° Rushton sector would have needed over a million cells, beyond the budget set for this study; its uncertainty is taken to be of the same order. Mesh studies of laboratory Rushton turbines with OpenFOAM have found smaller changes, about 1% between the two finest of three meshes [@reid], on meshes that resolve the blades more finely relative to the tank than the ones here.

The pitched blade and Rushton cases were also solved with the realizable k–ε model, which limits the eddy viscosity in strongly strained flow. On the pitched blade turbine its wall torque was <<pbt_rk_bal>> above its impeller torque, so that run is less settled than the others. It changed the power number by <<pbt_rk_dnp>> and <<rus_rk_dnp>>, no more than the medium-to-fine mesh change, and the pumping number by <<pbt_rk_dnq>> and <<rus_rk_dnq>>; for the pitched blade turbine's pumping number the choice of turbulence model mattered more than the mesh. It recovered <<pbt_rk_eps>> and <<rus_rk_eps>> of the power in the dissipation integral. Figure 6 shows how the monitors settled; the wall torque, which depends on the whole tank's flow, takes longer to settle than the impeller torque, and both must be watched.

FIG fig6-convergence || Convergence on the medium mesh from iteration 500: power number from the impeller torque (solid) and the tank walls (dashed), each divided by the final impeller value, and the pumping number divided by its final value as monitored during the run. || Two line charts against iteration: for each impeller the impeller and wall power numbers settle to the same value, the wall value more slowly; the pumping numbers level off within about 1,500 to 2,000 iterations. ||

## What It Means for R-101

Table 6 repeats the duty calculation of the Insights post with the solved numbers in place of the published ones. At the post's speed of 84 rpm the pitched blade turbine draws <<pbt_p84>> kW against the post's <<pbt_p84post>> kW. For the post's comparison at equal power, <<post_p>> kW, the solved power numbers give speeds of <<rus_rpm>>, <<pbt_rpm>> and <<hyd_rpm>> rpm against the post's <<rus_rpmpost>>, <<pbt_rpmpost>> and <<hyd_rpmpost>> rpm, and impeller flows within about 10% of the post's. At a given power and diameter, Eq. (4) gives the same blend time for every impeller whatever its power number, so the post's <<post_blend>> s stands by construction; the CFD tests only the inputs to Eq. (4), not the correlation itself. At the post's speed of 84 rpm, where the power differs, the blend times are <<rus_bl84>>, <<pbt_bl84>> and <<hyd_bl84>> s.

TABLE R-101 at the post's equal power, with the solved and the post's power and pumping numbers; the last column is at 84 rpm.
| Impeller | Speed (rpm), CFD / post | Impeller flow (m³/s), CFD / post | Turnover (s), CFD | Blend time t₉₅ at 84 rpm (s), CFD |
| Rushton turbine | <<rus_rpm>> / <<rus_rpmpost>> | <<rus_q>> / <<rus_qpost>> | <<rus_turn>> | <<rus_bl84>> |
| Pitched blade turbine | <<pbt_rpm>> / <<pbt_rpmpost>> | <<pbt_q>> / <<pbt_qpost>> | <<pbt_turn>> | <<pbt_bl84>> |
| Hydrofoil | <<hyd_rpm>> / <<hyd_rpmpost>> | <<hyd_q>> / <<hyd_qpost>> | <<hyd_turn>> | <<hyd_bl84>> |

The conclusions of the post therefore stand. The impeller choice, the speed range and the motor do not change: with a 20% margin and 85% drive efficiency, as in the post, the solved power of the pitched blade turbine at 84 rpm still calls for the same motor size, <<motor>> kW. The differences that remain, a few percent in power and up to about 10% in flow, are of the same order as the spread of the published values and the mesh uncertainty of the simulation.

CALLOUT For a standard baffled tank and a standard impeller, a CFD study is unlikely to change an agitator selection made from published power and pumping numbers. Its value lies in the flow field: where the liquid is slow, where an addition should go, and how a non-standard vessel or impeller behaves.

## Limits of the Study

The study has limits a reader should weigh. The MRF model is steady and freezes the blades in one position relative to the baffles; it does not capture the interaction of blade and baffle over a revolution, which sliding-mesh or large eddy simulation would [@brucato, @murthy]. The k–ε model under-predicts both the turbulence energy and its dissipation in the impeller stream, and the volume integral of ε falls short of the power input [@joshi, @murthy]. Blades, disc and baffles have no thickness, which should raise the Rushton power number relative to a real turbine [@rutherford], yet the model reads below thin-disc measurements. The axial impellers have no hub, and a frictionless core replaces the shaft below the impeller. The hydrofoil is a generic shape. The tank is flat-bottomed with a flat liquid surface. The near-blade cells are coarse for the wall functions, and the mesh study shows that the power number of the pitched blade turbine is not yet mesh-independent at the medium mesh. No measurements were made on R-101; the comparison is with published measurements on similar, mostly smaller, tanks.

## Conclusions

- A steady MRF k–ε model of R-101 on <<cells_lo>> to <<cells_hi>> cells per periodic sector, run on one processor core in <<cpu_lo>> to <<cpu_hi>> minutes per case, gave power numbers of <<rus_np>> for the Rushton turbine, <<pbt_np>> for the pitched blade turbine and <<hyd_np>> for a generic four-blade hydrofoil, and pumping numbers of <<rus_nq>>, <<pbt_nq>> and <<hyd_nq>>.
- The pitched blade power number is <<pbt_vsref_abs>> below a published measurement, within the spread of clearance and impeller-size effects. The Rushton value matches the textbook 5 but is low against thin-disc measurements at this scale (<<bj_lo>> to <<bj_hi>>), so that agreement is partly fortuitous.
- Power should be taken from torque and checked against the torque on the tank walls, which agreed within <<bal_max>> in the three main runs and within <<bal_other_lo>> to <<bal_other_hi>> in the mesh-study and realizable k–ε runs. The integral of the k–ε dissipation recovered only <<eps_lo>> to <<eps_hi>> of the power.
- The pitched blade turbine's power number rose by <<ms_np_mc>> and <<ms_np_fm>> over two refinements: with a grid convergence index of <<ms_np_gci>>, a mesh study is needed before any CFD power number is quoted to better than about 10%.
- The textbook values used in the Insights post hold for R-101 within about 10% in power and flow, and the motor size is unchanged. The solved flow fields are published with the paper (<<fields_file>>) for reuse in the post's 3D model.

## Appendix: Using the Solved Numbers for Your Own Reactor

Table 7 lists the steps of the method with this paper's choices. The appendix script below takes a power number and a pumping number, from this paper, a measurement or a handbook, and gives the power at a speed, the speed for a target power, the impeller flow, the turnover time and the blend time of Eq. (4). The full model, with the case generator, mesh and run scripts, post-processing, solver logs and results, can be downloaded with the paper.

TABLE Steps of the method, with this paper's choices and the script that does each.
| Step | This paper | Script |
| Geometry | Tank, baffles and impeller from the Insights post; blades as zero-thickness surfaces | reactor.py, geometry.py |
| Sector and mesh | Smallest common period of blades and baffles; cylindrical layers, impeller cut in by snappyHexMesh, baffles from mesh faces | case.py, mesh.py |
| Model | Steady MRF, standard k–ε, wall functions; realizable k–ε as a check | case.py |
| Solve | Segments of 250 iterations, every equation solved each iteration; stop when Np (impeller and walls) and Nq change < 0.5% over 750 iterations | run.py, runqueue.py |
| Extract | Torque on impeller and walls, discharge flow, dissipation integral, y⁺ | post.py |
| Check | Wall torque against impeller torque; three meshes; second model; published values | summarise.py |
| Use | Power, speed, flow, turnover and blend time | stirred_appendix.py |

CODE appendix || Power, speed for a target power, impeller flow, turnover time and blend time from solved power and pumping numbers (Python 3, standard library only).
"""

# ---- derived values used in the text --------------------------------------------------------------------------------
_eps = [CMP[i]["eps_ratio"] for i in IMPS if i in CMP]
_cells = [RUNS[i]["cells"] for i in IMPS if i in RUNS]; _cpu = [RUNS[i]["solver"]["cpu_s"] / 60 for i in IMPS if i in RUNS]
V["cells_lo"], V["cells_hi"] = f"{min(_cells):,}", f"{max(_cells):,}"
V["cpu_lo"], V["cpu_hi"] = f(min(_cpu), 0), f(max(_cpu), 0)
V["rus_npref_g"] = f"{CMP['rushton']['Np_ref']:g}"; V["hyd_npref_g"] = f"{CMP['hydrofoil']['Np_ref']:g}"
V["ax_nomax"] = f(max(RUNS[i]["mesh"]["max_nonortho"] for i in ("pbt", "hydrofoil")), 0)
_bj = [2.512 * x ** -0.195 * RX["T"] ** 0.063 for x in (0.02, 0.01)]   # Bujalski et al. (1987) fit, disc thickness ratio x/D
V["bj_lo"], V["bj_hi"] = f(_bj[0], 1), f(_bj[1], 1)
V["rus_nqsurf_abs"] = pc(CMP["rushton"]["Nq_cfd_alt"] / CMP["rushton"]["Nq_cfd"] - 1)
V["fields_file"] = "chmltech-stirred-reactor-solved-fields.zip"
_bo = [abs(SM["pbt"]["torque_balance"])] + [abs(r["Np_walls"] / r["Np"] - 1) for r in (MS["runs"][0], MS["runs"][2])]
V["bal_other_lo"], V["bal_other_hi"] = pc(min(_bo), 1), pc(max(_bo), 1)
V["pbt_rk_bal"] = pc(abs(SM["pbt"]["Np"]["stationary"] / SM["pbt"]["Np"]["impeller"] - 1), 1)
V["ms_f_bal"] = pc(abs(MS["runs"][2]["Np_walls"] / MS["runs"][2]["Np"] - 1), 1); V["ms_c_bal"] = pc(abs(MS["runs"][0]["Np_walls"] / MS["runs"][0]["Np"] - 1), 1)
# where the liquid is slow: regions of the midway plane, |u| over the tip speed (all three velocity components)
import numpy as _np
_tip = RX["tip_speed"]; _reg = {}
for _imp in IMPS:
    _d = json.load(open(os.path.join(HERE, "..", "..", "..", "assets", "data", "cfd", "stirred", f"{_imp}.json")))
    _r = _np.array(_d["plane_grid"]["r"]); _z = _np.array(_d["plane_grid"]["z"]); _p = _d["planes"]["midway"]
    _sp = _np.sqrt(_np.array(_p["ur"]) ** 2 + _np.array(_p["ut"]) ** 2 + _np.array(_p["uz"]) ** 2) / _tip
    _R, _Z = _np.meshgrid(_r, _z, indexing="ij")
    if _sp.shape != _R.shape: _sp = _sp.T
    _ok = ~_np.isnan(_sp)
    _inp = _np.sqrt(_np.array(_p["ur"]) ** 2 + _np.array(_p["uz"]) ** 2) / _tip
    if _inp.shape != _R.shape: _inp = _inp.T
    _o = _np.argsort(_np.where(_ok & (_R > 0.15) & (_R < RX["T"] / 2 - 0.25) & (_Z > 0.15), _inp, _np.inf), axis=None)[:400]
    m = lambda sel: float(_np.nanmean(_sp[sel & _ok]))
    _reg[_imp] = dict(avg=m(_np.ones_like(_ok)), shaft_top=m((_R < 0.3) & (_Z > RX["H"] - 0.33)), corner=m((_R > RX["T"] / 2 - 0.22) & (_Z > RX["H"] - 0.33)),
                      bottom=m((_R < 0.3) & (_Z < 0.2)), eye_r=float(_R.ravel()[_o].mean()), eye_z=float(_Z.ravel()[_o].mean()))
_span = lambda xs: f"{min(xs):.1f}" if f"{min(xs):.1f}" == f"{max(xs):.1f}" else f"{min(xs):.1f}–{max(xs):.1f}"
def _rng(k, imps=IMPS):
    lo, hi = (f"{fn(_reg[i][k] for i in imps) * 100:.0f}" for fn in (min, max))
    return f"{lo}%" if lo == hi else f"{lo}–{hi}%"
V.update(plane_avg=_rng("avg"), corner=_rng("corner"), shaft_top=_rng("shaft_top"), bot_ax=_rng("bottom", ("pbt", "hydrofoil")),
         eye_r=_span([_reg[i]['eye_r'] for i in IMPS]), eye_z=_span([_reg[i]['eye_z'] for i in IMPS]))
SLOW = _reg
V["eps_lo"], V["eps_hi"] = pc(min(_eps)), pc(max(_eps))
V["bal_max"] = pc(max(abs(RUNS[i]["torque_balance"]) for i in IMPS if i in RUNS), 1)
for imp in IMPS:
    if imp in CMP: V[f"{imp[:3]}_vsref_abs"] = pc(abs(CMP[imp]["Np_vs_ref"]))
if "pbt" in DUTY:
    _p = DUTY["pbt"]["P84_kW"]
    V["motor"] = f"{next(m for m in (1.5, 2.2, 3.0, 4.0, 5.5) if m >= _p / 0.85 * 1.2):.1f}"
_fine = MS["runs"][2] if MS else None
_short = [1 - e for e in _eps]
V["short_lo"], V["short_hi"] = pc(min(_short)), pc(max(_short))
if MS:
    V["short_fine"] = pc(1 - _fine["eps_ratio"])
    V["ms_f_npw"] = f(_fine["Np_walls"])
    _mon = json.load(open(os.path.join(HERE, "models", "stirred", "cases", "pbt_fine", "monitor.json")))
    V["ms_f_drift"] = pc(abs(_mon[-1]["Np"] / _mon[-2]["Np"] - 1), 2)
for imp in IMPS:
    if imp in CMP: V[f"{imp[:3]}_nqsurf"] = sgn(CMP[imp]["Nq_cfd_alt"] / CMP[imp]["Nq_cfd"] - 1)
if MS:
    V["ms_ratio"] = f(MS["runs"][1]["cells"] / MS["runs"][0]["cells"], 1)
    V["ms_ratio2"] = f(MS["runs"][2]["cells"] / MS["runs"][1]["cells"], 1)

ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(HERE, "models", "stirred", "stirred_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="stirred_appendix.py", label="Appendix script", note="Power, speed for a target power, impeller flow, turnover and blend time from power and pumping numbers (Python 3)"),
    dict(file="chmltech-stirred-reactor-cfd-model.zip", label="Full model",
         note="OpenFOAM v1912 case generator, meshing, segmented run and Python post-processing scripts, case set-ups, convergence monitors, solver logs, results and README"),
    dict(file="chmltech-stirred-reactor-solved-fields.zip", label="Solved flow fields",
         note="Mean velocity and turbulence energy of each impeller at 84 rpm (JSON): two vertical planes, through a baffle and midway between baffles, and a coarse 3D field of the whole tank"),
]
