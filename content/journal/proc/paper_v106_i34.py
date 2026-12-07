"""Chmltech Online Journal, Vol. 106, Issue 34: Cavitation in a Globe Valve: CFD Against the Recovery-Factor Method
(Dec 6 2026).

Worked case: water at 20 degC in a 2 in. Schedule 40 line, through two axisymmetric restrictions: a square-edged orifice
plate (beta = 0.5), used to check the method against ISO 5167-2, and the trim of a single-seated globe valve with a flat
disc plug, flow under the plug, at three lifts. Single-phase steady RANS (simpleFoam, k-omega SST) gives the flow
coefficient, the pressure recovery and the minimum-pressure cavitation index; cavitating runs (interPhaseChangeFoam,
Schnerr-Sauer) at p1 = 500 kPa(a) give the choked flow and F_L by the IEC 60534-2-1 definition. Every number in the text
comes from content/journal/proc/models/valve/results.json (summarise.py); placeholders <<name>> are filled by V below."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "valve")
RES = json.load(open(os.path.join(MOD, "results.json")))
W_, L_, G_, ISO = RES["water"], RES["line"], RES["geometry"], RES["iso"]
OR, TR = RES["orifice"], RES["trim"]
TF = TR["full"]
OC, TC = OR["cav"], TF["cav"]

PUBLISHED = "2026-12-07"
SLUG = "cavitation-in-a-globe-valve-cfd-against-the-recovery-factor-method"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig3-fields": "vlv34"}


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=0):
    if round(abs(x) * 100, d) == 0 and x != 0: d += 1
    return f"{abs(x) * 100:.{d}f}%"
def sgn(x, d=0):
    if round(abs(x) * 100, d) == 0 and x != 0: d += 1          # never print "−0%"
    return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"


MSH = {"c": "Coarse", "m": "Medium", "f": "Fine"}
om, tm = OR["meshes"]["m"], TF["meshes"]["m"]
V = dict(wt=f(W_["T"], 0), rho=f(W_["rho"], 1), mu=f(W_["mu"] * 1e3, 4), pv=f(W_["pv"] / 1e3, 2), FF=f(W_["FF"], 3),
         pc=f(W_["pc"] / 1e6, 3), D=f(L_["D"] * 1e3, 1), re=f"{L_['Re']:,.0f}", U=f(L_["U"], 2), Q=f(L_["Q_m3h"], 1),
         beta=f(G_["beta"], 1), d=f(G_["d"] * 1e3, 2), e=f(G_["e"] * 1e3, 0),
         Ds=f(G_["trim"]["Ds"] * 1e3, 0), Dp=f(G_["trim"]["Dp"] * 1e3, 0), Dstem=f(G_["trim"]["Dstem"] * 1e3, 0),
         Db=f(G_["trim"]["Db"] * 1e3, 0), ts=f(G_["trim"]["ts"] * 1e3, 0), tp=f(G_["trim"]["tp"] * 1e3, 0),
         Lc=f(G_["trim"]["Lc"] * 1e3, 0), Lt=f(G_["trim"]["Lt"] / 3 * 1e3, 0), R1d=f(G_["trim"]["Rstep"][0] * 2e3, 0), R2d=f(G_["trim"]["Rstep"][1] * 2e3, 0),
         h_full=f(G_["lifts"]["full"] * 1e3, 1), h_half=f(G_["lifts"]["half"] * 1e3, 2), h_quarter=f(G_["lifts"]["quarter"] * 1e3, 2),
         iso_c=f(ISO["C_corner"], 4), iso_d=f(ISO["C_DD2"], 4), iso_loss=f(ISO["loss_ratio"], 3))
# orifice, single-phase
V.update(or_c=f(om["C_corner"], 4), or_d=f(om["C_DD2"], 4), or_cvs=sgn(om["C_corner"] / ISO["C_corner"] - 1, 1),
         or_dvs=sgn(om["C_DD2"] / ISO["C_DD2"] - 1, 1), or_loss=f(om["loss_ratio"], 3), or_lossvs=sgn(om["loss_ratio"] / ISO["loss_ratio"] - 1, 1),
         or_kv=f(om["kv"], 1), or_K=f(om["K"], 1), or_flsp=f(om["FL_sp"], 3), or_xvc=f(om["x_vc"] / L_["D"], 2),
         or_sig=f(om["sigma_i"], 2), or_xfz=f(1 / om["sigma_i"], 2), or_sigt=f(om["sigma_i_turb"], 2))
# trim, single-phase
for lift in ("full", "half", "quarter"):
    m = TR[lift]["meshes"]["m"]
    V.update({f"{lift}_kv": f(m["kv"], 1), f"{lift}_K": f(m["K"], 1), f"{lift}_sig": f(m["sigma_i"], 2), f"{lift}_xfz": f(1 / m["sigma_i"], 2),
              f"{lift}_sigt": f(m["sigma_i_turb"], 2), f"{lift}_xmin": f(m["x_min"] * 1e3, 1), f"{lift}_rmin": f(m["r_min"] * 1e3, 1),
              f"{lift}_cells": f"{m['cells']:,}", f"{lift}_it": f"{m['iterations']:,}", f"{lift}_cpu": f(m["cpu_s"] / 60, 0)})


def fill(s):
    def rep(mm):
        k = mm.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    for _ in range(4):
        s = re.sub(r"<<(\w+)>>", rep, s)
        if "<<" not in s: break
    return s


META = dict(
    volume=106, issue=34,
    title="Cavitation in a Globe Valve: CFD Against the Recovery-Factor Method",
    short_title="Valve Cavitation: CFD Against the Recovery Factor",
    meta=None,
    keywords=["computational fluid dynamics", "control valve", "cavitation", "choked flow", "liquid pressure recovery factor",
              "IEC 60534-2-1", "orifice plate", "Schnerr-Sauer model"],
)

REFS = {
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for'),
    'cfdmesh': ('Lee, Q. F. (2026). The CFD mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers'),
    'cfdturb': ('Lee, Q. F. (2026). Turbulence models in plain language: Six models, one step and a measured answer. <em>Chmltech Insights</em> (CFD series, Part 4).',
        'https://www.chmltech.com/post/turbulence-models-in-plain-language'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations'),
    'cfdcost': ('Lee, Q. F. (2026). Buy, outsource or build: What CFD costs a small company. <em>Chmltech Insights</em> (CFD series, Part 6).',
        'https://www.chmltech.com/post/buy-outsource-or-build-what-cfd-costs-a-small-company'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
    'i26': ('Lee, Q. F. (2026). Heat transfer in plain, dimple and half-pipe jackets: CFD against the correlations. <em>Chmltech Online Journal, 106</em>(26).',
        'https://www.chmltech.com/post/heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations'),
    'i28': ('Lee, Q. F. (2026). Can an AI agent set up and run a CFD case? Fifteen attempts at five problems in OpenFOAM. <em>Chmltech Online Journal, 106</em>(28).',
        'https://www.chmltech.com/post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam'),
    'iec21': ('International Electrotechnical Commission. (2011). <em>IEC 60534-2-1:2011 Industrial-process control valves – Part 2-1: Flow capacity – Sizing equations for fluid flow under installed conditions</em> (2nd ed.). IEC. Typical F<sub>L</sub> values as in Table 2 of the first edition (1998), adopted as IS/IEC 60534-2-1:1998 (linked).',
        'https://law.resource.org/pub/in/bis/S05/is.iec.60534.2.1.1998.pdf'),
    'iec23': ('International Electrotechnical Commission. (2015). <em>IEC 60534-2-3:2015 Industrial-process control valves – Part 2-3: Flow capacity – Test procedures</em> (3rd ed.). IEC.',
        'https://webstore.iec.ch/en/publication/23942'),
    'iec84': ('International Electrotechnical Commission. (2015). <em>IEC 60534-8-4:2015 Industrial-process control valves – Part 8-4: Noise considerations – Prediction of noise generated by hydrodynamic flow</em> (3rd ed.). IEC.', ''),
    'samson': ('Kiesbauer, J. (2001). Control valves for critical applications. <em>Hydrocarbon Processing</em>, June 2001. Reprinted as SAMSON AG Technical paper W01040 EN (no longer at its SAMSON web address in December 2026).',
        ''),
    'iso5167': ('International Organization for Standardization. (2003). <em>ISO 5167-2:2003 Measurement of fluid flow by means of pressure differential devices inserted in circular cross-section conduits running full – Part 2: Orifice plates</em>. ISO. (A 2022 edition has since been issued; the 2003 edition’s Reader-Harris/Gallagher equation and uncertainty are used here.)', ''),
    'tullis73': ('Tullis, J. P., &amp; Govindarajan, R. (1973). Cavitation and size scale effects for orifices. <em>Journal of the Hydraulics Division, 99</em>(3), 417–430.',
        'https://doi.org/10.1061/JYCEAJ.0003589'),
    'schnerr': ('Schnerr, G. H., &amp; Sauer, J. (2001). Physical and numerical modeling of unsteady cavitation dynamics. In <em>Proceedings of the 4th International Conference on Multiphase Flow (ICMF 2001)</em>, New Orleans.', ''),
    'singhal': ('Singhal, A. K., Athavale, M. M., Li, H., &amp; Jiang, Y. (2002). Mathematical basis and validation of the full cavitation model. <em>Journal of Fluids Engineering, 124</em>(3), 617–624.',
        'https://doi.org/10.1115/1.1486223'),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'iapws': ('Wagner, W., &amp; Pruß, A. (2002). The IAPWS formulation 1995 for the thermodynamic properties of ordinary water substance for general and scientific use. <em>Journal of Physical and Chemical Reference Data, 31</em>(2), 387–535.',
        'https://doi.org/10.1063/1.1461829'),
    'huber09': ('Huber, M. L., Perkins, R. A., Laesecke, A., Friend, D. G., Sengers, J. V., Assael, M. J., Metaxa, I. N., Vogel, E., Mareš, R., &amp; Miyagawa, K. (2009). New international formulation for the viscosity of H<sub>2</sub>O. <em>Journal of Physical and Chemical Reference Data, 38</em>(2), 101–125.',
        'https://doi.org/10.1063/1.3088050'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
}

ABSTRACT_T = "<<abstract>>"

BODY_T = r"""
## Introduction

A liquid control valve takes its pressure drop in a jet. The water speeds up through the narrowest gap of the trim, its pressure falls below the downstream pressure, and most of that fall is recovered as the jet slows down again in the valve body. If the lowest pressure in the jet reaches the vapour pressure, the water boils locally: vapour cavities form in the jet and collapse further downstream, where the pressure has recovered. That is cavitation. It makes noise, erodes trim and body, and, when enough vapour forms, it chokes the valve: lowering the downstream pressure further no longer raises the flow.

Process engineers rarely compute any of this. They size liquid valves with IEC 60534-2-1 [@iec21], which handles cavitation with a single number per valve, the liquid pressure recovery factor F_L. With F_L from the valve maker, the method gives the pressure drop at which the flow chokes, and IEC 60534-8-4 adds a second number, x_Fz, for where cavitation starts [@iec84]. Both are measured on a flow rig, valve by valve. When a valve is special, modified, or used outside its tested range, a computational fluid dynamics (CFD) model is the obvious alternative. The question this paper asks is what CFD a small company can run actually tells you about cavitation, and how it compares with the recovery-factor method.

The CFD series on this site has asked the same question of simpler cases: what CFD is and when it pays [@cfd1], what the mesh does to the answer [@cfdmesh], how much the turbulence model matters [@cfdturb], whether CFD agrees with the hand calculations of line sizing [@cfdtrust], and what it costs a small company to run [@cfdcost]. The journal papers so far have checked CFD against textbook numbers for a stirred reactor [@i24] and reactor jackets [@i26], and asked whether an AI agent can set up such cases [@i28]. A valve adds two difficulties: the flow separates at sharp edges, and the answer depends on a second phase.

The approach is the one used in the earlier papers: first check the method on a case with a standard answer, then apply it to the case of interest. The check case is a square-edged orifice plate, whose discharge coefficient and pressure loss are given by ISO 5167-2 [@iso5167]. The case of interest is the trim of a single-seated globe valve with a flat disc plug. Both are solved with free software (OpenFOAM v1912 [@openfoam]) on two processor cores, first as single-phase water and then with a cavitation model, and every number is compared with what the hand method would say.

## The Hand Method

IEC 60534-2-1 sizes a liquid valve with its flow coefficient. In SI units, with the flow coefficient K_v in m³/h at a pressure drop of 1 bar, the volumetric flow Q through a valve without attached fittings is, Eq. (1):

TEX Q = K_v \sqrt{\frac{\Delta p}{\Delta p_0}\,\frac{\rho_0}{\rho}}, \qquad \Delta p = p_1 - p_2 \le \Delta p_{\max}

where p_1 and p_2 are the static pressures at taps two pipe diameters upstream and six downstream of the valve [@iec23], Δp_0 = 1 bar and ρ_0 is the density of water at 15 °C. Equation (1) holds until the flow chokes. The standard places the choking point with F_L and the liquid critical pressure ratio factor F_F, Eq. (2), and defines F_L by Eq. (3):

TEX \Delta p_{\max} = F_L^2 \left( p_1 - F_F\, p_v \right), \qquad F_F = 0.96 - 0.28 \sqrt{p_v / p_c}

TEX F_L = \frac{Q_{\max}}{K_v \sqrt{\left( p_1 - F_F\, p_v \right) / \Delta p_0 \cdot \rho_0 / \rho}}

with p_v the vapour pressure and p_c the critical pressure of the liquid. Equation (3) is the definition: F_L is the ratio of the largest flow the valve passes under choked conditions to the flow Eq. (1) would give at a pressure drop of p_1 − F_F p_v. In the hand method the flow rises as the square root of the pressure drop and then stops rising, with a sharp corner at Δp/(p_1 − F_F p_v) = F_L². F_L can also be read as a pressure recovery: if p_vc is the lowest pressure in the jet (at the vena contracta), F_L² = (p_1 − p_2)/(p_1 − p_vc) before any vapour forms.

Cavitation starts well before choking. IEC 60534-8-4 describes its onset with the pressure drop ratio x_Fz, Eq. (4), and engineers often use the cavitation index σ (ISA practice), its inverse:

TEX x_{Fz} = \left. \frac{p_1 - p_2}{p_1 - p_v} \right|_{\text{incipient}}, \qquad \sigma = \frac{p_1 - p_v}{p_1 - p_2}

For single-port globe valves with a contoured plug, the standard's table of typical values gives F_L = 0.90 for flow tending to open the valve and 0.80 for flow tending to close it [@iec21]. Incipient cavitation comes much earlier: one valve maker quotes x_Fz between 0.2 and 0.35 for globe valves larger than 2 in. at three-quarters of their travel, and notes that x_Fz rises as the travel falls [@samson]. For a valve with water at p_1 = 500 kPa(a) that is the difference between cavitation starting at a pressure drop of <<xfz_lo>> to <<xfz_hi>> kPa and choking, with F_L = 0.90, at <<dp09_500>> kPa.

## The Two Restrictions

Both restrictions sit in a 2 in. Schedule 40 line, <<D>> mm inside diameter, carrying water at <<wt>> °C (Table 1, Figure 1). Density and vapour pressure are from the IAPWS-95 formulation [@iapws] and viscosity from the IAPWS formulation for viscosity [@huber09]: ρ = <<rho>> kg/m³, μ = <<mu>> mPa·s and p_v = <<pv>> kPa, so F_F = <<FF>> with p_c = <<pc>> MPa. The single-phase runs carry <<Q>> m³/h, a mean velocity in the pipe of <<U>> m/s and a pipe Reynolds number of <<re>>.

The orifice plate follows ISO 5167-2: a square-edged bore of <<d>> mm (β = <<beta>>) in a plate <<e>> mm thick. Its discharge coefficient, from the Reader-Harris/Gallagher equation of the standard, is <<iso_c>> for corner taps and <<iso_d>> for D and D/2 taps, and the standard gives its pressure loss as <<iso_loss>> of the corner-tap differential pressure [@iso5167].

The globe valve trim is a single seat with a flat disc plug, with the flow coming up through the seat and tending to open the plug ("flow to open"). The seat bore is <<Ds>> mm, square-edged, in a <<ts>> mm seat ring; the disc is <<Dp>> mm across and <<tp>> mm thick on a <<Dstem>> mm stem; behind it the water enters an <<Db>> mm body chamber <<Lc>> mm long that returns to the pipe in three <<Lt>> mm steps (<<R1d>> mm, <<R2d>> mm, then the pipe). Every wall is parallel or normal to the axis: in our set-up the cavitating solver (and its interFoam relative) failed at the first time step on meshes with sloping cells, such as a chamfered seat or a conical body outlet, while the single-phase solvers ran on them; a square-edged trim avoids the problem at the price of sharper edges. Three lifts are solved: full lift, <<h_full>> mm, at which the curtain area between seat and disc equals the seat bore area; half lift, <<h_half>> mm; and quarter lift, <<h_quarter>> mm. A real globe valve body turns the water through an S-shaped passage around the seat, which is not axisymmetric and is left out here: the inlet pipe leads straight to the seat ring and the chamber leads straight to the outlet pipe, with the stem carried through to the outlet so that the whole model stays axisymmetric. The trim is therefore representative of the throttling part of a globe valve, not a model of a particular valve, and its K_v and F_L belong to this geometry.

TABLE The two restrictions and the water, as modelled.
| Item | Orifice plate | Globe valve trim |
| Line | 2 in. Schedule 40, <<D>> mm inside diameter | Same |
| Restriction | Square-edged bore <<d>> mm, β = <<beta>>, plate <<e>> mm | Square-edged seat bore <<Ds>> mm; flat disc <<Dp>> mm on a <<Dstem>> mm stem; flow under the disc |
| Openings solved | One | Lift <<h_full>>, <<h_half>> and <<h_quarter>> mm (full, half, quarter) |
| Body | None (straight pipe) | <<Db>> mm chamber, <<Lc>> mm long, stepping back to the pipe in three <<Lt>> mm steps; body passages left out |
| Water | <<wt>> °C, ρ = <<rho>> kg/m³, μ = <<mu>> mPa·s, p_v = <<pv>> kPa | Same |
| Single-phase runs | <<Q>> m³/h, Re = <<re>> | Same |
| Cavitating runs | p_1 = 500 kPa(a), p_2 from 350 down to 10 kPa(a), coarse mesh | Same, full lift; four repeated with the single-phase discretisation |

FIG fig1-geometry || The two restrictions and the modelled line: (a) the orifice plate; (b) the globe valve trim at full lift, with the flow path through the seat bore, out between seat and disc, and round the disc into the body chamber; (c) the line with the pressure taps of IEC 60534-2-3, two pipe diameters upstream and six downstream of the restriction. Both restrictions are solved as axisymmetric, on a 5° wedge about the pipe axis. || Panel (a): a section through the pipe with a thin plate and a centred hole, flow arrows from the left. Panel (b): a section through the seat ring, the disc on its stem and the wider body chamber stepping back to the pipe. Panel (c): a long horizontal pipe with the restriction marked and two pressure taps. ||

## Method

### 4.1 Single-phase flow

The steady Reynolds-averaged equations were solved with the simpleFoam solver of OpenFOAM v1912 [@openfoam], with the k–ω SST turbulence model [@menter] and wall functions, on a 5° wedge about the pipe axis. The inlet is ten pipe diameters upstream of the restriction, with a uniform velocity and 5% turbulence intensity (the orifice was also solved with a fully developed inlet profile, Section 5); the outlet, twelve diameters downstream of the restriction, is at fixed pressure. As the pressure field scales with the square of the flow, one run gives K_v, the loss coefficient K = Δp/(½ρU²) on the pipe velocity and the minimum-pressure index for any fully turbulent flow. As in IEC 60534-2-3, K_v and K are tap-to-tap values: they include the friction of the eight pipe diameters between the taps, about 0.14 velocity heads, which is <<fric_or>> of the orifice's K and <<fric_tr>> of the trim's. The minimum-pressure index is Eq. (5):

TEX \sigma_i = \frac{p_1 - p_{\min}}{p_1 - p_2}

where p_min is the lowest pressure anywhere in the flow. If cavitation began exactly where the mean pressure first reached the vapour pressure, σ_i would be the incipient cavitation index and 1/σ_i the incipient pressure drop ratio x_Fz. Turbulent pressure fluctuations make real cavitation start earlier; the index was also computed with the lowest value of p − 0.39 ρk, the turbulent pressure fluctuation used by Singhal et al. in their cavitation model [@singhal].

### 4.2 Cavitating flow

The cavitating runs used the interPhaseChangeFoam solver, which treats water and vapour as one mixture with a vapour volume fraction, and the Schnerr–Sauer model for evaporation and condensation [@schnerr] with the coefficients usually used with it in OpenFOAM (1.6 × 10¹³ nuclei per cubic metre of liquid, of 2 µm diameter). Vapour at <<wt>> °C was given a density of 0.0173 kg/m³. The upstream pressure was fixed at 500 kPa(a) at the inlet and the outlet pressure was set between 350 and 10 kPa(a), the way IEC 60534-2-3 tests F_L, by holding p_1 and lowering p_2 [@iec23]. Each run started from the scaled single-phase solution and ran for 0.06 s; flows, pressures and vapour volumes reported are means over the last 0.02 s, read every 0.005 s. Exponential fits to the inlet flow of the vapour-free runs give settling time constants of <<tau_lo>> to <<tau_hi2>> ms (<<tau_hi>> ms in one run whose flow barely changed), so 0.06 s is only two to five time constants: those runs were still rising by up to <<cav_drift>> over the last 0.02 s, and the choked runs by up to <<choke_drift>> (Section 6.2). F_L follows from Eq. (3), with K_v from the runs that formed no vapour and Q_max the mean of the runs within 1% of the largest flow.

### 4.3 Meshes, runs and checks

The structured blockMesh meshes have 0.3 mm cells at the sharp edges on the medium mesh (at least twelve across the seat–disc gap), with all cells rectangular in the axial–radial plane; coarse and fine meshes scale every cell by √2 (Table 2). Every run sets at least one solver iteration per field, because this OpenFOAM build can otherwise skip a solve without warning, and the logs were searched for skipped solves. Flows, pressures and vapour volumes were computed from the written fields in Python, as the build's function objects do not run. A single-phase run was stopped when, over its last 1,000 iterations, the tap pressure drop and the minimum pressure each changed by less than 0.05% of the pressure drop and the outlet flow matched the inlet flow within 0.1%. Runs still drifting steadily after 4,000 iterations were continued: the medium full-lift trim to <<it_m>> iterations, where it met the criterion, and the fine one to <<it_f>>, where the remaining drift of its pressure minimum was extrapolated geometrically in iterations. Runs oscillating about a value (the coarse full-lift and the half-lift trims) are reported as the mean of the last four monitor points (2,000 iterations), with the range. At the end of every single-phase run the initial residuals of p, the axial and radial velocity, k and ω were below <<res_max>>; the wedge's out-of-plane velocity component U_z, which carries no flow, is excluded (up to <<uz_max>>).

TABLE Meshes and single-phase runs. Cells are in the 5° wedge; CPU time is simpleFoam's on one processor core shared with other work, for the whole run including any continuation.
| Case | Coarse mesh (cells) | Medium mesh (cells) | Fine mesh (cells) | Iterations, medium mesh | CPU time, medium mesh (min) |
<<run_rows>>

## The Check: An Orifice Plate

The orifice plate was solved twice: with the uniform inlet velocity used for all the other runs, and with a fully developed inlet profile taken from a periodic pipe run on the same radial cells, whose centreline velocity is <<od_uax>> times the bulk velocity. ISO 5167-2 assumes a developed approach flow, which ten diameters from a uniform inlet is not. With the developed inlet the discharge coefficient with corner taps is <<od_c_c>>, <<od_c_m>> and <<od_c_f>> on the coarse, medium and fine meshes, and the <<od_c_bw>> value, <<od_c_best>>, is <<od_cvs>> from the Reader-Harris/Gallagher value (Figure 2, Table 3). The standard's uncertainty for C is ±0.5% at this β, plus <<iso_small>> for a pipe smaller than 71 mm, about ±<<iso_unc>> in all, so the solved value lies <<od_inout>> it. With D and D/2 taps the fine mesh gives <<od_dvs>>. On the fine mesh the developed inlet gives <<od_c_f>> (<<od_cvs_f>>) and the uniform inlet <<or_c_f>> (<<or_cvs_f>>): the approach profile accounts for <<od_shift>> of C, and the rest is left to the turbulence model with wall functions, which this study did not vary. The pressure loss between the IEC taps is <<od_loss>> of the corner-tap differential pressure on the fine mesh, against <<iso_loss>> from ISO 5167-2 (<<od_lossvs>>).

The single-phase field also estimates the recovery factor: with p_vc the lowest section-averaged pressure, at the vena contracta just downstream of the plate, F_L² = (p_1 − p_2)/(p_1 − p_vc) gives F_L = <<od_flsp>> with the developed inlet (<<or_flsp>> with the uniform inlet). The cavitating runs measure F_L as the IEC test does. Up to x = <<oc_xfree>> no vapour formed and the flow followed Eq. (1) with K_v = <<oc_kv>> m³/h, within <<oc_kvvs>> of the single-phase value on the same mesh. Beyond that the flow levelled off at <<oc_qch>> m³/h, which by Eq. (3) is F_L = <<oc_FL>>, <<oc_FL_vs_dev>> from the developed-inlet estimate. The two agree, but that is a consistency check, not an independent validation: both come from the same mean-flow model, and both turn on the mean pressure at the vena contracta. Experiments on orifices found choking cavitation independent of pipe size, whereas the earlier stages, incipient and critical cavitation, showed a size effect [@tullis73].

FIG fig2-orifice || The orifice plate check: (a) pressure along the pipe wall, as a fraction of the pressure drop between the IEC taps, on the coarse and medium meshes, with the lowest section-mean pressure marked; (b) discharge coefficient with corner and with D and D/2 taps, and pressure loss, from CFD over the ISO 5167-2 values, on each mesh. || Panel (a): wall pressure is flat upstream, drops sharply at the plate to a minimum about a diameter downstream, and recovers to a flat level by about four diameters. Panel (b): three lines of CFD over ISO values, all within about one per cent of zero. ||

## The Globe Valve Trim

### 6.1 Flow and pressure field

Figure 3 shows the solved flow. At full lift the water passes the seat bore, turns outward between seat and disc and enters the body chamber as a wall jet that feeds a large eddy behind the disc. The flow coefficient is <<full_kv>> m³/h at full lift, <<half_kv>> at half lift and <<quarter_kv>> at quarter lift. At full lift the lowest mean pressure is <<full_where>> (<<full_xmin>> mm from the seat ring face, <<full_rmin>> mm from the axis), <<full_cpmin>> of the pressure drop below the downstream pressure, so σ_i = <<full_sig>> (x_Fz = <<full_xfz>> if cavitation began exactly when the mean pressure reached p_v). <<lift_text>>

FIG fig3-fields || The solved flow through the four restrictions, mirrored about the pipe axis, on one scale: pressure coefficient \((p - p_2)/(p_1 - p_2)\) of the single-phase runs on the medium mesh, with streamlines; the ring marks the lowest mean pressure. In the online version the figure is live: tracers move with the solved flow, a choking view shows the vapour forming in the trim as \(p_2\) falls (cavitating runs, coarse mesh), and a view compares all four. || Four panels, each a section through pipe and restriction: blue upstream of the restriction, a pale jet through it and red-orange low pressure in the eddies and at the sharp edges downstream; in the trim, flow turns outward between seat and disc and fills the body chamber with an eddy. ||

### 6.2 Choked flow

Figure 4 compares the cavitating runs with the IEC method. <<tc_text1>> <<tc_text2>>

FIG fig4-choking || Flow against the pressure drop ratio x at p_1 = 500 kPa(a) from the cavitating runs (open circles: no vapour; filled: vapour present), with the IEC 60534-2-1 curve using the F_L found from the runs and, for the trim, the typical F_L of 0.90: (a) the orifice plate; (b) the globe valve trim at full lift, with the runs repeated with the single-phase discretisation (squares). The dotted line is Eq. (1) without choking. The x of each point uses the tap pressure averaged over the last 0.02 s of its run, which the growing cavity raises in the choked runs. The IEC curves for the trim use the matched runs' F_L. || Two charts of flow against x: the CFD points follow the square-root curve and then level off; the IEC curve with the CFD F_L follows them with a sharp corner; for the trim the IEC curve with F_L = 0.90 levels off at a different flow, the runs repeated with matched schemes are shown as squares, and a dotted curve marks the first sweep. ||

The IEC curve with the solved F_L follows the runs closely. The largest difference is <<oc_iecmax>> for the orifice, at x = <<iec_o_x>>, where the run lies slightly <<iec_o_side>> the square-root line, and <<tc_iecmax>> for the trim, at x = <<iec_t_x>>, <<iec_t_where>>, in a run whose flow was still rising by <<iec_t_drift>> at the end. The runs show what the corner hides (Figure 5). <<tc_vap_text>>

FIG fig5-vapour || Vapour in the globe valve trim at full lift and the outlet pipe as the outlet pressure falls at p_1 = 500 kPa(a), at the end of each 0.06 s run: vapour volume fraction (orange, 0.02 to 1) over the speed of the flow (blue), upper half of the section; the outlet pressure set and the tap reading are given for each panel. Runs of the first cavitating sweep, coarse mesh. A seam of low vapour fraction one to three cells wide along the mesh block face in the plane of the disc's downstream face is bridged in the drawing by interpolation along the axis. || Four long panels of the trim and outlet pipe: a small orange ring in the eddy behind the disc at the first step, growing into a vapour region that fills the body chamber and streams down the outlet pipe as p_2 falls. ||

### 6.3 Where cavitation starts

<<inc_text>>

## Mesh and Model Sensitivity

<<mesh_text>>

TABLE Mesh study (single-phase), with the observed order, the extrapolated value and the grid convergence index (GCI) on the fine mesh after Celik et al. [@celik].
| Quantity | Coarse | Medium | Fine | Observed order | Extrapolated | GCI, fine |
<<gci_rows>>

FIG fig6-mesh || Discharge coefficient of the orifice with the developed inlet (uniform inlet dashed), flow coefficient of the trim at full lift, and the minimum-pressure cavitation index σ_i of both, on the three meshes, with the extrapolated value where an order of convergence could be found. || Three small charts against the number of cells: the orifice discharge coefficient falling slightly with refinement, the trim flow coefficient rising at each refinement, and σ_i on one chart: falling slightly for the orifice and rising for the trim; a dashed line marks the orifice's extrapolated discharge coefficient. ||

<<model_text>>

## What It Means for Sizing

<<sizing_text>>

CALLOUT <<callout>>

## Limits of the Study

<<limits_text>>

## Conclusions

<<conclusions>>

## Appendix: Checking a Liquid Valve for Cavitation

Table 4 lists the steps of the method with this paper's choices. The appendix script applies the IEC equations to a valve with the K_v, F_L and x_Fz you give it, and reports the flow, the choked pressure drop, the pressure drop at which cavitation starts and the regime; the example uses the trim of this paper.

TABLE Steps of the method, with this paper's choices and the script that does each.
| Step | This paper | Script |
| Geometry and water | Orifice plate (ISO 5167-2) and globe valve trim at three lifts; water at <<wt>> °C, IAPWS properties | valve.py |
| Meshes | Axisymmetric 5° wedge, structured blockMesh meshes at three levels | meshes.py |
| Single-phase flow | Steady RANS, k–ω SST with wall functions; to convergence (up to 8,000 iterations); matched-scheme check | case.py, run.py, runqueue.py |
| Cavitating flow | interPhaseChangeFoam, Schnerr–Sauer, p_1 = 500 kPa(a), p_2 stepped down; 0.06 s each; two sweeps (first-order and matched turbulence schemes) | case.py, run_cav.py, cavqueue.py |
| Results | K_v, C, pressure recovery, σ_i, choked flow, F_L, vapour volume | post.py, summarise.py |
| Use | Flow, choked and incipient pressure drops, and the cavitation regime of your valve | valve_appendix.py |

CODE appendix || Flow, choked pressure drop and cavitation regime of a liquid control valve by IEC 60534-2-1 and IEC 60534-8-4 (Python 3, standard library only).
"""

# ---- derived values and generated text ---------------------------------------------------------------------------------
REFS['cvpost'] = ('Lee, Q. F. (2026). Sizing a control valve: Cv, pressure drop and cavitation, worked step by step. <em>Chmltech Insights</em> (Equipment sizing series, Part 4).',
                  'https://www.chmltech.com/post/sizing-a-control-valve-cv-pressure-drop-and-cavitation')
oc_, tcm = OR["meshes"]["c"], TF["meshes"]["c"]
FFpv = W_["FF"] * W_["pv"]


def free_max(c): return max([p["x"] for p in c["points"] if p["vap_mm3"] < 0.5], default=0.0)
def first_vap(c): return min([p["x"] for p in c["points"] if p["vap_mm3"] >= 0.5], default=None)


V.update(oc_flvs_abs=pc(abs(OC["FL"] / oc_["FL_sp"] - 1), 1), oc_xfree=f(free_max(OC), 2), oc_kv=f(OC["kv"], 1), oc_kvvs=pc(OC["kv"] / oc_["kv"] - 1, 1), oc_qch=f(OC["q_choked"], 1),
         oc_FL=f(OC["FL"], 3), oc_flvs=sgn(OC["FL"] / oc_["FL_sp"] - 1, 1), oc_flsp_c=f(oc_["FL_sp"], 3), oc_xch=f(OC["x_choke"], 2),
         oc_iecmax=pc(OC["iec_max_error"], 1), oc_vap1=f(first_vap(OC), 2))
V.update(tc_kv=f(TC["kv"], 1), tc_kvsp=f(tcm["kv"], 1), tc_kvvs=pc(TC["kv"] / tcm["kv"] - 1, 1), tc_qch=f(TC["q_choked"], 1),
         tc_FL=f(TC["FL"], 2), tc_FL3=f(TC["FL"], 3), tc_vs09=sgn(TC["FL"] / 0.9 - 1, 0), tc_xch=f(TC["x_choke"], 2),
         tc_iecmax=pc(TC["iec_max_error"], 1), tc_xfree=f(free_max(TC), 2), tc_vap1=f(first_vap(TC), 2),
         tc_p1=f(TC["p1"] / 1e3, 0), dpch_cfd=f(TC["FL"] ** 2 * (TC["p1"] - FFpv) / 1e3, 0), dpch_09=f(0.81 * (TC["p1"] - FFpv) / 1e3, 0),
         qch_09=f(TC["kv"] * 0.9 * math.sqrt((TC["p1"] - FFpv) / 1e5 / (W_["rho"] / 999.1)), 1))
V["full_cpmin"] = pc(TF["meshes"]["m"]["sigma_i"] - 1, 0)
V["xfz_lo"], V["xfz_hi"] = f(0.2 * (500e3 - W_["pv"]) / 1e3, 0), f(0.35 * (500e3 - W_["pv"]) / 1e3, 0)
V["dp09_500"] = f(0.81 * (500e3 - FFpv) / 1e3, 0)
SRC = {}   # filled for RESULTS.md below

# run table
_rows = []
_SETW = {"converged": "", "window mean": " (oscillating; mean)", "extrapolated": " (extrapolated)"}
for lab, blk in (("Orifice plate, uniform inlet", OR), ("Orifice plate, developed inlet", RES.get("orifice_dev", OR)), ("Trim, full lift", TF),
                 ("Trim, half lift", TR["half"]), ("Trim, quarter lift", TR["quarter"])):
    M_ = blk["meshes"]
    cell = lambda k: f"{M_[k]['cells']:,}" if k in M_ else "—"
    m = M_["m"]
    it = f"{m['iterations']:,}" + _SETW.get(m.get("settle") or ("converged" if m["converged"] else "window mean"), "")
    _rows.append(f"| {lab} | {cell('c')} | {cell('m')} | {cell('f')} | {it} | {m['cpu_s'] / 60:.0f} |")
V["run_rows"] = "\n".join(_rows)

# mesh study rows and text
_g = []
def _gr(label, blk, key, d=3, scale=1.0):
    M_ = blk["meshes"]; g = blk.get("gci", {}).get(key)
    vals = [f(M_[k][key] * scale, d) if k in M_ else "—" for k in ("c", "m", "f")]
    _v = [M_[k][key] for k in ("c", "m", "f") if k in M_]
    if g and max(_v) - min(_v) < 1e-3 * abs(_v[-1]):
        p_, ext, gci_ = "settled", "—", "< 0.1%"
    elif g:
        p_ = f(g["p"], 1) if g.get("p") else ("not converging" if g.get("monotonic") else "oscillating")
        ext = f(g["extrapolated"] * scale, d) if g.get("extrapolated") else "—"
        gci_ = pc(g["gci_fine"], 1) if g.get("gci_fine") is not None else "—"
    else: p_, ext, gci_ = "—", "—", "—"
    _g.append(f"| {label} | {vals[0]} | {vals[1]} | {vals[2]} | {p_} | {ext} | {gci_} |")
_ODB = RES.get("orifice_dev", OR)
_gr("Orifice, developed inlet: C, corner taps", _ODB, "C_corner", 4)
_gr("Orifice, uniform inlet: C, corner taps", OR, "C_corner", 4)
_gr("Orifice, developed inlet: pressure loss / corner-tap Δp", _ODB, "loss_ratio", 3)
_gr("Orifice, developed inlet: F_L from the vena contracta pressure", _ODB, "FL_sp", 3)
_gr("Orifice, developed inlet: K_v (m³/h)", _ODB, "kv", 2)
_gr("Orifice, developed inlet: σ_i", _ODB, "sigma_i", 3)
_gr("Trim, full lift: K_v (m³/h)", TF, "kv", 2)
_gr("Trim, full lift: σ_i", TF, "sigma_i", 3)
V["gci_rows"] = "\n".join(_g)

# ---- the Part 4 control valve (FV-104) in the light of the results ------------------------------------------------------
FV = dict(p1_r=473.0, dp_r=120.0, pv=2.9, dp_m=291.0, plow_m=212.0)      # Part 4 post [@cvpost], kPa(a) and kPa
FV["p1_m"] = FV["plow_m"] + FV["dp_m"] / 0.81                            # its p1 at minimum flow, from its own lowest-pressure line
FV["x_r"] = FV["dp_r"] / (FV["p1_r"] - FV["pv"]); FV["x_m"] = FV["dp_m"] / (FV["p1_m"] - FV["pv"])
_sf = TF["meshes"]["m"]["sigma_i"]
FV["pmin_m"] = FV["p1_m"] - _sf * FV["dp_m"]
V.update(fv_p1m=f(FV["p1_m"], 0), fv_xr=f(FV["x_r"], 2), fv_xm=f(FV["x_m"], 2), fv_pminm=f(FV["pmin_m"], 0))

V["limits_text"] = (
    "The trim is axisymmetric. A real globe valve body turns the water through an S-shaped passage around the seat, so the "
    "flow approaching the seat and leaving the disc is not symmetric, and the body adds its own losses and low-pressure "
    "corners; the K_v and F_L found here belong to the trim in a straight pipe, not to a catalogue valve, and only the "
    "flat disc plug with flow to open was solved. "
    "The turbulence model is steady Reynolds-averaged k–ω SST with wall functions. It resolves the mean flow and the mean "
    "pressure, not the eddies in the shear layers where real cavitation starts. At <<unsettled_words>> the single-phase solution "
    "never fully settled: those values are the mean of the last 2,000 iterations, with the pressure drop varying by up to ±<<max_rng>>. "
    "The cavitating runs use a homogeneous Schnerr–Sauer mixture with its usual coefficients, with no gas, thermal effects, "
    "damage or noise, on the coarse mesh only, at one inlet pressure (500 kPa(a)) and for 0.06 s each; in the runs without vapour the flow was still "
    "rising by up to <<cav_drift>> over the averaging window, as the velocity profile in the inlet pipe settled. "
    "There is no measurement for this trim: the orifice plate checks the single-phase method against ISO 5167-2 and the choked "
    "flow against the single-phase vena contracta pressure, and the trim's F_L is compared only with typical published values. "
    "The study is for cold water; hot water, hydrocarbons near their boiling point and flashing service (p_2 below p_v) were "
    "not modelled.")

V["sizing_text"] = (
    "Part 4 of the equipment sizing series sized a 1½-inch globe valve, FV-104, for a cold aqueous feed and checked it for "
    "cavitation in the usual way [@cvpost]: the lowest pressure in the valve was taken as p_1 − Δp/F_L² with F_L = 0.90, "
    "and compared with the vapour pressure. At rated flow (p_1 = 473 kPa(a), Δp = 120 kPa) that gives a pressure drop ratio "
    "x = <<fv_xr>>; at minimum flow (Δp = 291 kPa, p_1 = <<fv_p1m>> kPa(a) from the post's own lowest pressure of 212 kPa(a)) "
    "x = <<fv_xm>>. The post concluded that the valve is nowhere near choking, and this study agrees: choking started at "
    "x = <<tc_xch>> for the trim solved here, and even the lowest mean pressure in this trim, in the eddy behind the disc, "
    "would be about <<fv_pminm>> kPa(a) at minimum flow, far above the feed's vapour pressure of 2.9 kPa. "
    "The onset of cavitation is a different matter. At x = <<fv_xm>> the minimum-flow case is beyond the 0.2 to 0.35 that "
    "one maker gives for the onset in globe valves larger than 2 in. [@samson]; the figure for FV-104 itself, from its maker, "
    "decides. Light cavitation is therefore possible at minimum flow, "
    "well before any sign of choking, and neither the p_1 − Δp/F_L² check nor a steady CFD run would show it. The post "
    "pointed out that vendors quote a cavitation coefficient for this final check [@cvpost]; the results here say that check "
    "is the one that matters for a cold liquid at a moderate pressure drop, and that it needs the maker's x_Fz (or σ) data, "
    "not a number derived from F_L.")

# ---- generated paragraphs --------------------------------------------------------------------------------------------
def _vap_words(v):
    return f"{v:,.0f} mm³" if v < 1000 else f"{v / 1000:,.0f} cm³"


_or_ms = OR.get("gci", {})
if _or_ms:
    gC, gL = _or_ms["C_corner"], _or_ms["loss_ratio"]
    V["or_mesh_text"] = (f"Between the medium and fine meshes C changed by {sgn(gC['change_fine_medium'], 2)} and the loss ratio by "
                         f"{sgn(gL['change_fine_medium'], 2)}, so the mesh is not what limits the agreement.")
else:
    V["or_mesh_text"] = ""

_tf_pts = TC["points"]
_ch = [p for p in _tf_pts if p["q_m3h"] >= 0.99 * max(q["q_m3h"] for q in _tf_pts)]
_below = [p for p in _tf_pts if p["x"] < TC["x_choke"]]
_last_below = max(_below, key=lambda p: p["x"]) if _below else None
V["tc_text1"] = (f"Up to x = <<tc_xfree>> the trim formed no vapour and its flow followed Eq. (1) with K_v = <<tc_kv>> m³/h, "
                 f"<<tc_kvvs>> above the steady single-phase value on the same mesh (<<tc_kvsp>> m³/h; see Section 7). The first vapour appeared at "
                 f"x = <<tc_vap1>>, in the core of the eddy behind the disc, at the point where the single-phase pressure is lowest, and from x = {f(min(p['x'] for p in _ch), 2)} "
                 f"onward the flow stayed within 1% of <<tc_qch>> m³/h however far p_2 was lowered: the trim was choked.")
_dir = "above" if 0.9 > TC["FL"] else "below"
V["tc_text2"] = (f"With the typical value, the IEC method would put the onset of choking at a pressure drop of <<dpch_09>> kPa at "
                 f"p_1 = <<tc_p1>> kPa(a) and the choked flow at <<qch_09>> m³/h; with the solved F_L the pressure drop is <<dpch_cfd>> kPa "
                 f"and the choked flow <<tc_qch>> m³/h. The typical F_L is {_dir} the solved one for this trim, so it would "
                 + ("overstate the choked flow and put choking later than the trim reaches it." if _dir == "above" else
                    "understate the choked flow and put choking earlier than the trim reaches it."))
_vp = [p for p in _tf_pts if p["vap_mm3"] >= 0.5]
V["tc_vap_text"] = (
    f"Vapour first forms as a ring in the core of the eddy that fills the body chamber behind the disc, not at a wall, and at the first "
    f"step with vapour it had grown to {_vap_words(_vp[0]['vap_mm3'])} in the whole valve by the end of the run, with the flow still within "
    f"{pc(1 - _vp[0]['q_over_line'], 1)} of the square-root line. As p_2 falls further the vapour region <<vap_spread_words>>, and once the trim is choked it "
    f"lengthened for the whole run, to "
    f"{_vap_words(_vp[-1]['history'][-1]['vap'])} at the end of the last run. The flow into the trim had settled within "
    f"{pc(max(p['q_spread'] for p in _vp), 1)} by then, so the choked flow is well defined even though the vapour volume is not: "
    "a steady extent of the cavity would need longer runs and is not used here.") if _vp else ""

_turb_max = max(abs(TR[l]["meshes"]["m"]["sigma_i_turb"] / TR[l]["meshes"]["m"]["sigma_i"] - 1) for l in ("full", "half", "quarter"))
_turb_max = max(_turb_max, abs(om["sigma_i_turb"] / om["sigma_i"] - 1))
_xfz = {l: 1 / TR[l]["meshes"]["m"]["sigma_i"] for l in ("full", "half", "quarter")}
V.update(turb_max=pc(_turb_max, 1), xfz_min=f(min(_xfz.values()), 2), xfz_max=f(max(_xfz.values()), 2),
         oc_inc_lo=f(OC["x_incipient_bracket"][0], 2), oc_inc_hi=f(OC["x_incipient_bracket"][1], 2),
         tc_inc_lo=f(TC["x_incipient_bracket"][0], 2), tc_inc_hi=f(TC["x_incipient_bracket"][1], 2),
         or_xfz_c=f(1 / oc_["sigma_i"], 2), full_xfz_c=f(1 / tcm["sigma_i"], 2),
         ratio_lo=f(min(_xfz.values()) / 0.35, 1), ratio_hi=f(max(_xfz.values()) / 0.2, 1))
V["inc_text"] = (
    "In the orifice runs there was "
    "no vapour at x = <<oc_inc_lo>> and a little at x = <<oc_inc_hi>>, and the single-phase index on the same mesh puts the "
    "lowest mean pressure at the vapour pressure at x = 1/σ_i = <<or_xfz_c>>; in the trim the first vapour appeared between "
    "x = <<tc_inc_lo>> and <<tc_inc_hi>>, against 1/σ_i = <<full_xfz_c>>. "
    "That agreement is not evidence that CFD of this kind predicts the onset of cavitation. Both kinds of run resolve only "
    "the mean flow, and cavitation in valves and orifices starts in the cores of the eddies shed from the sharp edges, where "
    "the pressure falls well below its mean for a moment; that is why the onset depends on the size of the valve and on the "
    "nuclei in the water, while choking does not [@tullis73]. Allowing for turbulent pressure fluctuations with the 0.39 ρk "
    "term changed σ_i by at most <<turb_max>> here, nowhere near enough. Over the three lifts the single-phase runs put the "
    "onset at x = <<xfz_min>> to <<xfz_max>> on the medium mesh, close to where the trim chokes; for real globe valves the onset is typically at "
    "x_Fz = 0.2 to 0.35 [@samson], so steady CFD would allow <<ratio_lo>> to <<ratio_hi>> times the pressure drop before "
    "cavitation is reported. Read as an incipient cavitation figure, the steady CFD result is unconservative.")


def where(lift, x, r):
    """Plain-words location of a point (m) in the trim."""
    g = G_["trim"]; h = G_["lifts"][lift]
    ts, x2, x3 = g["ts"], g["ts"] + h, g["ts"] + h + g["tp"]
    near = lambda a, b, tol=1.5e-3: abs(a - b) < tol
    if near(x, ts) and near(r, g["Ds"] / 2): return "at the downstream edge of the seat bore, where the water turns outward into the gap"
    if near(x, 0) and near(r, g["Ds"] / 2): return "at the square entry edge of the seat bore"
    if near(x, x2) and near(r, g["Dp"] / 2): return "at the upstream edge of the disc, where the water turns round it into the body"
    if x > x2 and r > g["Dp"] / 2 and x < x3 + g["Lc"]: return "in the core of the large eddy that fills the body chamber behind the disc"
    return f"at x = {x * 1e3:.1f} mm, r = {r * 1e3:.1f} mm"


_loc = {l: where(l, TR[l]["meshes"]["m"]["x_min"], TR[l]["meshes"]["m"]["r_min"]) for l in ("full", "half", "quarter")}
V["full_where"] = _loc["full"]
V["lift_text"] = ("At half lift the lowest mean pressure is " + _loc["half"] + " (σ_i = <<half_sig>>), and at quarter lift " + _loc["quarter"]
                  + " (σ_i = <<quarter_sig>>). So the lowest mean pressure moves with the lift and is not always at a wall.")


# ---- remaining generated text (Issue 34 completion) ------------------------------------------------------------------
def _rng(lift):
    m = TR[lift]["meshes"]["m"]
    return m["range"]["dp"] / 2 if not m["converged"] and "range" in m else 0.0


V["half_rng"] = pc(_rng("half"), 1)
_small = 0.9 * (0.75 - G_["beta"]) * (2.8 - L_["D"] / 0.0254) / 100        # ISO 5167-2, 5.3.3.1: added for D < 71.12 mm
V.update(iso_small=pc(_small, 2), iso_unc=pc(0.005 + _small, 1), or_cfine=sgn(OR["meshes"]["f"]["C_corner"] / ISO["C_corner"] - 1, 1))
V["tr_c_rng"] = pc(TF["meshes"]["c"]["range"]["dp"] / 2 if "range" in TF["meshes"]["c"] else 0, 2)
_nofree = [p for p in TC["points"] + OC["points"] if p["vap_mm3"] < 0.5]
def _pdrift(p):
    h = [x for x in p["history"] if x["t"] >= 0.04 - 1e-9]
    return abs(h[-1]["q"] - h[0]["q"]) / h[-1]["q"] if len(h) > 1 else 0.0
_drift = max(_pdrift(p) for p in _nofree) if _nofree else 0
V["cav_drift"] = pc(_drift, 1)
_unsettled = [n for n, l in (("full", "full"), ("half", "half"), ("quarter", "quarter")) if not TR[l]["meshes"]["m"]["converged"]]
V["unsettled"] = ", ".join({"full": "full", "half": "half", "quarter": "quarter"}[u] for u in _unsettled) or "none"

gO, gT = OR.get("gci", {}), TF.get("gci", {})
def _gtxt(g, key, d=1):
    x = g.get(key) or {}
    return pc(x["gci_fine"], d) if x.get("gci_fine") is not None else "not defined"
V.update(gci_or_kv=_gtxt(gO, "kv", 2), gci_or_sig=_gtxt(gO, "sigma_i"), gci_tr_kv=_gtxt(gT, "kv", 1), gci_tr_sig=_gtxt(gT, "sigma_i"))
_tk = [TF["meshes"][k]["kv"] for k in ("c", "m", "f") if k in TF["meshes"]]
_ts = [TF["meshes"][k]["sigma_i"] for k in ("c", "m", "f") if k in TF["meshes"]]
V.update(tr_kv_span=pc((max(_tk) - min(_tk)) / _tk[-1], 1), tr_sig_span=pc((max(_ts) - min(_ts)) / _ts[-1], 1),
         tr_levels={1: "one mesh", 2: "two meshes", 3: "three meshes"}[len(_tk)])

_rngs = {l: _rng(l) for l in ("full", "half", "quarter")}
V["max_rng"] = pc(max(_rngs.values()), 1)
_uw = [{"full": "full lift", "half": "half lift", "quarter": "quarter lift"}[u] for u in _unsettled]
V["unsettled_words"] = (" and ".join(_uw) if len(_uw) <= 2 else ", ".join(_uw[:-1]) + " and " + _uw[-1]) if _uw else "no lift"

# mesh and model sensitivity
_gTk, _gTs = gT.get("kv") or {}, gT.get("sigma_i") or {}
_tf_f = TF["meshes"]["f"]
V.update(full_xfz_f=f(1 / _tf_f["sigma_i"], 2), tr_kv_cf=pc(1 - TF["meshes"]["c"]["kv"] / _tf_f["kv"], 1))
V["mesh_text"] = (
    "Table 3 and Figure 6 give the single-phase mesh study. For the orifice plate the flow coefficient changed by "
    f"{sgn(gO['kv']['change_medium_coarse'], 2)} from the coarse to the medium mesh and {sgn(gO['kv']['change_fine_medium'], 2)} "
    "from the medium to the fine, converging monotonically with a grid convergence index of <<gci_or_kv>> on the fine mesh. "
    "The minimum-pressure index is less settled: the lowest pressure sits in a few cells at the sharp edge of the bore, and "
    "it moved by " + sgn(gO['sigma_i']['change_fine_medium'], 1) + " between the medium and fine meshes "
    "(GCI <<gci_or_sig>>). "
    "The trim is harder. Its K_v rose by about the same amount, " + sgn(gT['kv']['change_medium_coarse'], 1) + " and "
    + sgn(gT['kv']['change_fine_medium'], 1) + ", at each refinement, so the three meshes show no sign of an asymptotic range and no "
    "order or extrapolated value can be given; with Roache's safety factor of 3 on the last change the uncertainty on the fine mesh "
    "is <<gci_tr_kv>>. Its σ_i changed more, and by more at the second refinement (" + sgn(gT['sigma_i']['change_medium_coarse'], 1)
    + ", then " + sgn(gT['sigma_i']['change_fine_medium'], 1) + "): each finer mesh resolves a deeper pressure minimum in the core of "
    "the eddy behind the disc, and on the fine mesh that minimum had still not settled after 4,000 iterations. The trim's σ_i is "
    "therefore uncertain by about <<gci_tr_sig>>. That does not change the comparison with published onset values: even the fine "
    "mesh puts the lowest mean pressure at the vapour pressure at x = <<full_xfz_f>>, against 0.2 to 0.35 for real globe valves. "
    "The cavitating runs were made on the coarse mesh, whose K_v is <<tr_kv_cf>> below the fine mesh's; the choked flow and F_L "
    "carry an uncertainty of that order from the mesh alone.")
V["model_text"] = (
    "The cavitating runs carry two kinds of uncertainty that a mesh study does not cover. The first is the run length: each "
    "ran for 0.06 s of flow time, and in the runs without vapour the inlet flow was still rising by up to <<cav_drift>> over "
    "the last 0.02 s as the water column in the pipe settled; the trim's K_v from these runs, <<tc_kv>> m³/h, is "
    "<<tc_kvvs>> above its steady single-phase value on the same mesh. That is more than the drift and the ±<<tr_c_rng>> "
    "variation of the steady run explain; for the orifice, whose steady run settled, the two kinds of run agree within "
    "<<oc_kvvs>>. The trim's steady run never settled because the eddy behind the disc is unsteady, and the transient "
    "cavitating runs follow that unsteadiness instead of averaging over iterations, so the two solvers give the trim slightly "
    "different flow coefficients. F_L by Eq. (3) uses the K_v of the cavitating runs themselves, so it is consistent within "
    "those runs, but the trim's K_v is uncertain by a few per cent. The second is the cavitation model. The Schnerr–Sauer coefficients were left at their "
    "usual values; they control how fast vapour forms and condenses, which sets how far the cavity reaches into the body, "
    "but they have little effect on the choked flow, which is fixed by the pressure at the throttle reaching the vapour "
    "pressure. The vapour volume reported is therefore a picture of the trend, not a number to design with.")

V["vap_spread_words"] = ("grows to fill the body chamber behind the disc and, at the lowest outlet pressures, streams several pipe "
                         "diameters down the outlet pipe around the stem")

# ---- revision after the red team (M1-M6, m1-m16) --------------------------------------------------------------------
import numpy as _np
OD = RES.get("orifice_dev", {}); ODm = OD.get("meshes", {}); gOD = OD.get("gci", {})
SC = TF.get("scheme_check"); LL = TF.get("cav_ll", {})
_fine = lambda blk: blk["meshes"][max(blk["meshes"], key=lambda k: blk["meshes"][k]["cells"])]


def _tau(p):
    """Settling time constant (s) from q(t) = a - b exp(-t / tau) fitted to the inlet flow after the first write."""
    from scipy.optimize import curve_fit
    h = [x for x in p["history"] if x["t"] >= 0.005 - 1e-9]
    t = _np.array([x["t"] for x in h]); q = _np.array([x["q"] for x in h])
    try:
        (a_, b_, c_), _ = curve_fit(lambda t, a, b, c: a - b * _np.exp(-t / c), t, q, p0=(q[-1] * 1.01, q[-1] - q[0], 0.02), maxfev=20000)
        return c_ if 0 < c_ < 1 else None
    except Exception:
        return None


_free_all = [p for p in OC["points"] + TC["points"] + LL.get("points", []) if p["vap_mm3"] < 0.5]
_taus = [t for t in (_tau(p) for p in _free_all) if t]
_choked = [p for blk in (OC, TC, LL) for p in blk.get("points", []) if p["name"] in blk.get("plateau", [])]
V.update(tau_lo=f(min(_taus) * 1e3, 0), tau_hi=f(max(_taus) * 1e3, 0), tau_hi2=f(sorted(_taus)[-2] * 1e3, 0),
         choke_drift=pc(max(_pdrift(p) for p in _choked), 1) if _choked else "—")

# M1: scheme sensitivity
FL_up, FL_ll = TC["FL"], LL.get("FL", TC["FL"])
V.update(sc_kv=f(SC["kv"], 1), sc_kvvs=sgn(SC["kv"] / TF["meshes"]["c"]["kv"] - 1, 1), sc_sig=f(SC["sigma_i"], 2),
         sc_sigvs=sgn(SC["sigma_i"] / TF["meshes"]["c"]["sigma_i"] - 1, 0), sc_flsp=f(SC["FL_sp"], 3),
         ll_kv=f(LL["kv"], 1), ll_kvvs=sgn(LL["kv"] / TF["meshes"]["c"]["kv"] - 1, 1), ll_FL=f(FL_ll, 3), ll_qch=f(LL["q_choked"], 1),
         up_FL=f(FL_up, 3), up_kv=f(TC["kv"], 1), FL_scheme=pc(abs(FL_up / FL_ll - 1), 1),
         n_ll=str(len(LL["points"])), ll_p2s=", ".join(f"{p['p2_set'] / 1e3:.0f}" for p in sorted(LL["points"], key=lambda p: -p["p2_set"])))
# M6: single-phase F_L estimate of the trim and the F_L band
_trc, _trf = TF["meshes"]["c"], _fine(TF)
FL_mesh = abs(_trf["FL_sp"] / _trc["FL_sp"] - 1)
def _rl_extrap(p):
    # the choked runs were still rising at 0.06 s; extrapolate the last steps geometrically in time
    # mean step ratio over the last four steps (0.005 s apart), then the geometric remainder of the last step
    q = [h["q"] for h in p["history"]]; d = [q[i] - q[i - 1] for i in range(len(q) - 4, len(q))]
    r_ = min(max((d[-1] / d[0]) ** (1 / 3) if d[0] > 0 and d[-1] > 0 else 0.0, 0.0), 0.95)
    return (q[-1] + d[-1] * r_ / (1 - r_)) / p["q_m3h"] - 1, r_
_rl_list = [_rl_extrap(p) for p in LL["points"] if p["name"] in LL["plateau"]]
_rl = max(v for v, _ in _rl_list); _rl_ratio = max(r_ for _, r_ in _rl_list)
FL_band = math.sqrt((abs(FL_up - FL_ll) / 2 / FL_ll) ** 2 + FL_mesh ** 2 + _rl ** 2)
V.update(tr_flsp_c=f(_trc["FL_sp"], 3), tr_flsp_m=f(TF["meshes"]["m"]["FL_sp"], 3), tr_flsp_f=f(_trf["FL_sp"], 3),
         tr_flsp_vs=sgn(TF["meshes"]["c"]["FL_sp"] / FL_ll - 1, 0), FL_mesh=pc(FL_mesh, 1), FL_rl=pc(_rl, 1), rl_ratio=f(_rl_ratio, 2),
         FL_band=pc(FL_band, 1), FL_lo=f(FL_ll * (1 - FL_band), 2), FL_hi=f(FL_ll * (1 + FL_band), 2), ll_FL2=f(FL_ll, 2),
         ll_xch=f(FL_ll ** 2, 2))
# M3: orifice with a developed inlet
_odf = ODm["f"]; _gc = gOD.get("C_corner", {})
_c_best = _gc["extrapolated"] if _gc.get("converging") and _gc.get("extrapolated") else _odf["C_corner"]
_c_best_w = "extrapolated" if _gc.get("converging") and _gc.get("extrapolated") else "fine-mesh"
_iso_u = 0.005 + 0.9 * (0.75 - G_["beta"]) * (2.8 - L_["D"] / 0.0254) / 100
_c_dev = _c_best / ISO["C_corner"] - 1
V.update(od_c_c=f(ODm["c"]["C_corner"], 4), od_c_m=f(ODm["m"]["C_corner"], 4), od_c_f=f(_odf["C_corner"], 4), od_c_best=f(_c_best, 4),
         od_c_bw=_c_best_w, od_cvs=sgn(_c_dev, 1), od_inout=("outside" if abs(_c_dev) > _iso_u else "inside"),
         od_dvs=sgn(_odf["C_DD2"] / ISO["C_DD2"] - 1, 1), od_loss=f(_odf["loss_ratio"], 3), od_lossvs=sgn(_odf["loss_ratio"] / ISO["loss_ratio"] - 1, 1),
         od_flsp=f(_odf["FL_sp"], 3), od_kv=f(_odf["kv"], 1), od_sig=f(_odf["sigma_i"], 2),
         or_c_f=f(OR["meshes"]["f"]["C_corner"], 4), or_cvs_f=sgn(OR["meshes"]["f"]["C_corner"] / ISO["C_corner"] - 1, 1),
         od_shift=pc(abs(_odf["C_corner"] / OR["meshes"]["f"]["C_corner"] - 1), 1),
         od_uax=f(float(re.search(r"U_axis/U_bulk ([\d.]+)", json.load(open(os.path.join(MOD, "cases", "orificedev_f", "case.json")))["inlet"]).group(1)), 2),
         oc_FL_vs_dev=sgn(OC["FL"] / _odf["FL_sp"] - 1, 1))
# M2: settling of the long runs, and residuals
_tm, _tf = TF["meshes"]["m"], TF["meshes"]["f"]
V.update(it_m=f"{_tm['iterations']:,}", it_f=f"{_tf['iterations']:,}", tail_f=pc(_tf.get("extrapolation_tail", 0), 1),
         settle_f=_tf.get("settle") or "converged")
_res = []
for blk in [OR, OD, TF, TR["half"], TR["quarter"]]:
    for m_ in blk.get("meshes", {}).values():
        _res.append(max(v for k_, v in m_["residuals"].items() if k_ in ("Ux", "Uy", "p", "k", "omega")))
_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def _sci(v):
    m_, e_ = f"{v:.0e}".split("e"); return f"{m_} × 10" + str(int(e_)).translate(_SUP)
V["res_max"] = _sci(max(_res))
_uz = [m_["residuals"].get("Uz", 0) for blk in [OR, OD, TF, TR["half"], TR["quarter"]] for m_ in blk.get("meshes", {}).values()]
V["uz_max"] = f(max(_uz), 2)
# m2: where the largest IEC differences fall
def _iecw(blk):
    p_ = max(blk["points"], key=lambda q: abs(q["iec_error"]))
    side = "above" if p_["q_over_line"] > 1 else "below"
    where = "on the square-root branch" if p_["x"] < blk["x_choke"] else "just past the corner, on the flat branch"
    return p_, side, where
_po, _so, _wo = _iecw(OC); _pt, _st, _wt = _iecw(TC)
V.update(iec_o_x=f(_po["x"], 2), iec_o_side=_so, iec_o_where=_wo, iec_t_x=f(_pt["x"], 2), iec_t_where=_wt, iec_t_drift=pc(_pdrift(_pt), 1))
# m1: tap readings
_tch = sorted([p for p in TC["points"] if p["name"] in TC["plateau"]], key=lambda p: -p["p2_set"])
V.update(tap_read=", ".join(f"{p['p2'] / 1e3:.0f}" for p in _tch), tap_set=", ".join(f"{p['p2_set'] / 1e3:.0f}" for p in _tch),
         tap_reach=f(max(p["vap_reach_D"] or 0 for p in TC["points"] + LL.get("points", [])), 1),
         tap_short=f(6 - max(p["vap_reach_D"] or 0 for p in TC["points"] + LL.get("points", [])), 1),
         or_past=" and ".join(f"{p['p2_set'] / 1e3:.0f}" for p in sorted(OC["points"], key=lambda p: -p["p2_set"]) if p.get("vap_past_tap")))
# M4: onset against the maker's 75%-travel range, full lift only
_xfull = 1 / _tf["sigma_i"]
V.update(xfz_full=f(_xfull, 2), on_lo=f(_xfull / 0.35, 1), on_hi=f(_xfull / 0.2, 1), xfz_half=f(1 / TR["half"]["meshes"]["m"]["sigma_i"], 2),
         xfz_quarter=f(1 / TR["quarter"]["meshes"]["m"]["sigma_i"], 2))
# m7: friction between the taps, 8 D of pipe at the line Reynolds number (Petukhov)
_fp = (0.790 * math.log(L_["Re"]) - 1.64) ** -2
V.update(fric_or=pc(8 * _fp / om["K"], 1), fric_tr=pc(8 * _fp / TF["meshes"]["m"]["K"], 1))
# M5: FV-104 near its seat, with the quarter-lift index
FV["pmin_q"] = FV["p1_m"] - TR["quarter"]["meshes"]["m"]["sigma_i"] * FV["dp_m"]
V["fv_pminq"] = f(FV["pmin_q"], 0)

V["tc_text1"] = ("Up to x = <<tc_xfree>> the trim formed no vapour and its flow followed Eq. (1) with K_v = <<tc_kv>> m³/h, "
                 "<<tc_kvvs>> above the steady single-phase value on the same mesh (<<tc_kvsp>> m³/h; Section 7 traces this to the "
                 "discretisation of the turbulence equations). The first vapour appeared at x = <<tc_vap1>>, in the core of the eddy behind "
                 "the disc, where the single-phase pressure is lowest; once the flow levelled off it stayed within 1% of <<tc_qch>> m³/h "
                 "however far p_2 was lowered, so the trim was choked, at F_L = <<up_FL>> by Eq. (3). Repeating <<n_ll>> runs with the "
                 "single-phase runs' discretisation (p_2 = <<ll_p2s>> kPa(a)) gave K_v = <<ll_kv>> m³/h, within <<ll_kvvs>> of the steady "
                 "value, a choked flow of <<ll_qch>> m³/h and F_L = <<ll_FL>>, <<FL_scheme>> from the first sweep. Taking the matched runs, "
                 "F_L = <<ll_FL2>> ± <<FL_band>> (Section 7).")
V["tc_text2"] = ("That is <<ll_vs09>> from the typical F_L of 0.90 that IEC 60534-2-1 gives for a single-port globe valve with a contoured "
                 "plug and flow to open; the trim here has a flat, square-edged disc, so 0.90 is only a reference point. "
                 "With 0.90 the IEC method would put the onset of choking at a pressure drop of <<dpch_09>> kPa at p_1 = <<tc_p1>> kPa(a), "
                 "against <<dpch_ll>> kPa with the matched runs' F_L.")
V.update(ll_vs09=sgn(FL_ll / 0.9 - 1, 0), dpch_ll=f(FL_ll ** 2 * (LL["p1"] - FFpv) / 1e3, 0))
V["tc_vap_text"] = (
    "Vapour first forms as a ring in the core of the eddy that fills the body chamber behind the disc, not at a wall (a ring "
    "because the model is axisymmetric; see the Limits); at the first step with vapour the whole valve held "
    + _vap_words(_vp[0]['vap_mm3']) + " on average over the last 0.02 s (" + _vap_words(_vp[0]['history'][-1]['vap']) + " at the end), "
    f"with the flow {pc(1 - _vp[0]['q_over_line'], 1)} below the square-root line. As p_2 falls further the vapour region <<vap_spread_words>>. In every choked run the cavity was "
    "still growing at a steady rate when the run ended, to " + _vap_words(_vp[-1]['history'][-1]['vap']) + " at the end of the last (" + _vap_words(_vp[-1]['vap_mm3']) + " on average over its last 0.02 s), and the outflow of "
    "mixture exceeded the inflow of water; the inflow was still rising by up to <<choke_drift>> over the last 0.02 s, so the "
    "choked flow is slightly low and the cavity size is not a steady result. The growing cavity raises the downstream tap "
    "reading: in the choked trim runs it read <<tap_read>> kPa(a) against <<tap_set>> kPa(a) set at the outlet, so their x "
    "is a reading in a transient. The trim's cavity reached at most <<tap_reach>> diameters past the trim, at least <<tap_short>> D short of its tap at 6 D; in the orifice runs "
    "with <<or_past>> kPa(a) set it had passed the tap, so those readings are near the vapour pressure. The choked flow, set at "
    "the throttle, is little affected.")
V["inc_text"] = (
    "In the orifice runs there was "
    "no vapour at x = <<oc_inc_lo>> and a little at x = <<oc_inc_hi>>, and the single-phase index on the same mesh puts the "
    "lowest mean pressure at the vapour pressure at x = 1/σ_i = <<or_xfz_c>>; in the trim the first vapour appeared between "
    "x = <<tc_inc_lo>> and <<tc_inc_hi>>, against 1/σ_i = <<full_xfz_c>>. "
    "That is a consistency check between two calculations with the same mean-flow model, not evidence that CFD of this kind "
    "predicts the onset of cavitation. Cavitation starts in the cores of eddies shed from the sharp "
    "edges, where the pressure dips below its mean, and measured onset depends on the size of the restriction "
    "[@tullis73]. The 0.39 ρk turbulent fluctuation term changed σ_i by at most <<turb_max>>. "
    "No measured onset data were used; the nearest published figure is a valve maker's x_Fz of 0.2 to 0.35 "
    "for globe valves larger than 2 in. at about 75% travel [@samson], and only the full-lift trim can be set against it: its "
    "mean-flow point, x = <<xfz_full>> on the finest mesh, is <<on_lo>> to <<on_hi>> times those values. The same source notes "
    "that x_Fz rises as travel falls, so the half- and quarter-lift values here (x = <<xfz_half>> and <<xfz_quarter>>) have no "
    "comparable figure, and a square-edged flat disc without a valve body is not the contoured plug in a real body that the range "
    "describes. With those reservations, the mean-flow point read as x_Fz would put the onset of cavitation later than valves of "
    "this kind show it.")
V["sizing_text"] = (
    "Part 4 of the equipment sizing series sized a 1½-inch globe valve, FV-104, for a cold liquid feed (850 kg/m³) and checked "
    "it for cavitation in the usual way [@cvpost]: the lowest pressure in the valve was taken as p_1 − Δp/F_L² with F_L = 0.90, "
    "and compared with the vapour pressure. At rated flow (p_1 = 473 kPa(a), Δp = 120 kPa) that gives a pressure drop ratio "
    "x = <<fv_xr>>; at minimum flow (Δp = 291 kPa, p_1 = <<fv_p1m>> kPa(a) from the post's own lowest pressure of 212 kPa(a)) "
    "x = <<fv_xm>>. The post concluded that the valve is nowhere near choking, and this study agrees: choking needs x near "
    "F_L², 0.81 with the typical value and <<ll_xch>> for the trim solved here. "
    "The onset of cavitation is less settled. The rated point, x = <<fv_xr>>, falls inside the 0.2 to 0.35 one maker quotes for "
    "globe valves larger than 2 in. at 75% travel [@samson], a range that does not strictly cover a 1½-inch valve. At minimum "
    "flow FV-104 runs at a C_v of 1.87 out of 25, close to its seat, where x_Fz values are higher, so whether it cavitates at "
    "x = <<fv_xm>> depends on its maker's x_Fz at that travel. A steady CFD run does not settle it: the quarter-lift result puts "
    "the lowest mean pressure at about <<fv_pminq>> kPa(a) at minimum flow, far above the feed's vapour pressure of 2.9 kPa, but "
    "a mean value says nothing about the eddy cores where cavitation starts. As the post noted [@cvpost], this final check needs "
    "the maker's x_Fz (or σ) at the operating travel, not a number derived from F_L.")
V["limits_text"] = (
    "The trim is axisymmetric, on a 5° wedge. A real globe valve body turns the water through an S-shaped passage around the "
    "seat, so the flow is not symmetric and the body adds losses and low-pressure corners of its own. The wedge also holds "
    "the eddy behind the disc as a steady ring that cannot break up or precess, so the full-lift eddy-core minimum, and the "
    "ring where the first vapour forms, may be artefacts of the model. The K_v and F_L found here belong to the trim in a straight pipe, not to a "
    "catalogue valve, and only the flat disc plug with flow to open was solved. "
    "Steady k–ω SST with wall functions resolves the mean flow, not the shear-layer eddies where real cavitation starts, and "
    "the trim's results move by a few per cent with the discretisation (Section 7). "
    "The cavitating runs use a homogeneous Schnerr–Sauer mixture with its usual coefficients, with no gas, thermal effects, "
    "damage or noise, on the coarse mesh only, at one inlet pressure (500 kPa(a)) and for 0.06 s each, two to five settling time constants, so the "
    "flows were still rising slightly and the cavities growing when the runs ended. "
    "There is no measurement for either restriction: the orifice plate checks the single-phase method against ISO 5167-2 and "
    "found a bias outside the standard's uncertainty, and the trim's F_L is compared only with typical published values for a "
    "different plug. The study is for cold water; hot water, hydrocarbons near their boiling point and flashing service (p_2 "
    "below p_v) were not modelled.")
V["mesh_text"] = (
    "Table 3 and Figure 6 give the single-phase mesh study. With the developed inlet, the orifice's discharge coefficient goes "
    "<<od_c_c>>, <<od_c_m>> and <<od_c_f>> from the coarse to the fine mesh"
    + (f", converging at order {f(_gc['p'], 1)} to <<od_c_best>>" if _gc.get('converging') and _gc.get('p') else ", without a clear order of convergence")
    + " (Section 5). The orifice's minimum-pressure index sits in a few cells at the sharp edge of the bore and does not converge "
    "monotonically (GCI <<gci_od_sig>>). "
    "For the trim at full lift (medium run converged; fine run's remaining drift extrapolated, a step of <<tail_f>> of the "
    "pressure drop; Section 4.3), K_v rose by " + sgn(gT['kv']['change_medium_coarse'], 1) + " and "
    + sgn(gT['kv']['change_fine_medium'], 1) + " at the two refinements"
    + (", converging (GCI <<gci_tr_kv>>)" if gT['kv'].get('converging') else ", with no sign of an asymptotic range, so no order can be given; with Roache's safety factor of 3 on the last change its uncertainty is <<gci_tr_kv>>")
    + ". Its σ_i changed by " + sgn(gT['sigma_i']['change_medium_coarse'], 1) + " and " + sgn(gT['sigma_i']['change_fine_medium'], 1)
    + (", converging (GCI <<gci_tr_sig>>)." if gT['sigma_i'].get('converging') else f", by about the same amount each time, so it too has no order and an uncertainty of about <<gci_tr_sig>> on the fine mesh.")
    + " The cavitating runs were made on the coarse mesh, whose K_v is <<tr_kv_cf>> below the fine mesh's.")
V["model_text"] = (
    "A larger effect than the mesh is the discretisation of the turbulence equations. The single-phase runs convect k and ω with "
    "a bounded second-order scheme (limitedLinear) and limit the velocity gradient; the first cavitating sweep used first-order "
    "upwind convection for k and ω and an unlimited gradient. Restarted with the cavitating runs' schemes, the steady coarse trim "
    "settles at K_v = <<sc_kv>> m³/h (<<sc_kvvs>>) and σ_i = <<sc_sig>> (<<sc_sigvs>>), and its single-phase F_L estimate becomes "
    "<<sc_flsp>>: the whole of the gap between the two kinds of run seen in Section 6.2, which is therefore numerical, not physical "
    "unsteadiness. Repeating <<n_ll>> cavitating runs with the single-phase schemes brought K_v back to <<ll_kv>> m³/h and gave "
    "F_L = <<ll_FL>>, against <<up_FL>> from the first sweep. "
    "The trim's F_L therefore carries three uncertainties: the scheme (<<FL_scheme>> between the two sweeps), the mesh (the "
    "single-phase F_L estimate changes by <<FL_mesh>> from the coarse to the fine mesh, and the cavitating runs were coarse only) "
    "and the run length (the choked flow was still rising at the end, its steps shrinking by a factor of only about "
    "<<rl_ratio>>; extrapolated, about <<FL_rl>> higher). Combined, F_L = <<ll_FL2>> ± <<FL_band>>, about <<FL_lo>> to "
    "<<FL_hi>>; the biases are one-sided and opposite: run length pushes F_L up, the coarse mesh pulls it down. The single-phase estimate from the lowest section-averaged pressure past "
    "the seat is <<tr_flsp_c>> on the coarse mesh and <<tr_flsp_f>> on "
    "the fine, <<tr_flsp_vs>> from the cavitating value, about three times the orifice's gap. The Schnerr–Sauer coefficients "
    "were not varied; they govern how far the cavity reaches more than the choked flow, which is set at the throttle.")
V.update(gci_od_sig=_gtxt(gOD, "sigma_i"), od_cvs_f=sgn(_odf["C_corner"] / ISO["C_corner"] - 1, 1))
V["callout"] = ("CFD can give a first estimate of a special trim's F_L and choked flow, to be confirmed by test: a single-phase run "
                "from the lowest section pressure, and cavitating runs at falling p_2 the way a flow rig measures it. Here the two "
                "differed by about <<tr_flsp_vs_abs>> for the trim, and the trim's F_L moved by <<FL_scheme>> with the numerical "
                "scheme alone. Do not use steady CFD to say where cavitation starts; use the maker's x_Fz or σ data at the "
                "operating travel.")
V["tr_flsp_vs_abs"] = pc(abs(TF["meshes"]["c"]["FL_sp"] / FL_ll - 1), 0)
V["conclusions"] = "\n".join("- " + c for c in [
    "On an ISO 5167-2 orifice plate with a fully developed inlet, steady single-phase CFD gave a discharge coefficient "
    "<<od_cvs>> from the standard (<<od_c_bw>> value), <<od_inout>> its uncertainty of about ±<<iso_unc>>; the pressure loss "
    "was within <<od_lossvs>>. With a uniform inlet the bias was larger.",
    "For the orifice, F_L from the cavitating runs (<<oc_FL>>) and from the single-phase vena contracta pressure (<<od_flsp>>) "
    "agreed within about 1%, a consistency check between two calculations with the same model; no measured F_L was available.",
    "For a square-edged globe valve trim at full lift, the cavitating runs gave F_L = <<ll_FL2>> ± <<FL_band>> against a typical "
    "0.90 for a contoured single-port plug; most of that uncertainty is the mesh, as the cavitating runs were coarse only. The "
    "discretisation of the turbulence equations moved F_L by <<FL_scheme>> but the trim's K_v by about <<sc_kvvs_abs>> and its σ_i "
    "by about <<sc_sigvs_abs>>, so it must be fixed and reported.",
    "Steady CFD does not predict the onset of cavitation. At full lift it put the lowest mean pressure at the vapour pressure at "
    "x = <<xfz_full>>, <<on_lo>> to <<on_hi>> times the 0.2 to 0.35 one maker gives for globe valves at 75% travel; no measured "
    "onset data for these geometries were used, and real valves have higher x_Fz at lower travel.",
    "For sizing, the check that matters for a cold liquid at a moderate pressure drop is the onset of cavitation, from the "
    "maker's x_Fz or σ at the operating travel. CFD of this kind is worth running for a first estimate of a special trim's F_L "
    "and choked flow, with the numerical scheme and mesh checked and the result confirmed by test."])
V.update(sc_kvvs_abs=pc(abs(SC["kv"] / TF["meshes"]["c"]["kv"] - 1), 1), sc_sigvs_abs=pc(abs(SC["sigma_i"] / TF["meshes"]["c"]["sigma_i"] - 1), 0))
ABSTRACT_T = (
    "Liquid control valves are checked for cavitation with the IEC 60534-2-1 recovery-factor method: one measured number per "
    "valve, F_L, sets the choked pressure drop, and a second, x_Fz, the onset of cavitation. This paper asks what computational "
    "fluid dynamics (CFD) a small company can run says about both limits. Water at 20 °C in a 2 in. Schedule 40 "
    "line was solved with OpenFOAM v1912 on a two-core computer through a square-edged orifice plate as a check case and "
    "through the axisymmetric trim of a single-seated globe valve with a flat disc plug at three lifts, as steady "
    "single-phase flow (k–ω SST) and with the Schnerr–Sauer cavitation model at p_1 = 500 kPa(a) and falling p_2. With a "
    "fully developed inlet the orifice's discharge coefficient came out <<od_cvs>> from ISO 5167-2, <<od_inout>> the standard's "
    "uncertainty, and its choked flow agreed with the single-phase vena contracta estimate. The trim had K_v = <<full_kv>> m³/h "
    "at full lift and choked at F_L = <<ll_FL2>> ± <<FL_band>>, against a typical 0.90 for a contoured plug; the discretisation "
    "of the turbulence equations alone moved its K_v by <<sc_kvvs_abs>>. At full lift the lowest mean pressure reached the "
    "vapour pressure at x = <<xfz_full>>, <<on_lo>> to <<on_hi>> times the onset one maker gives for globe valves at 75% travel; no "
    "measured onset data were used. CFD of this kind can give a first estimate of a special trim's F_L, to be confirmed by "
    "test; it should not be used for the onset of cavitation.")
META["meta"] = fill("OpenFOAM CFD of an orifice plate and a globe valve trim against the IEC 60534-2-1 recovery-factor method: a first estimate of F_L, but not of cavitation onset.")
ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "valve_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="valve_appendix.py", label="Appendix script", note="Flow, choked pressure drop and cavitation regime of a liquid valve by IEC 60534 (Python 3)"),
    dict(file="chmltech-valve-cavitation-cfd-model.zip", label="Model package",
         note="Geometry, meshes and case set-up for OpenFOAM v1912, run and post-processing scripts, every case's results and logs, and the summary script, with README"),
]

# ---- inline symbols as KaTeX (\( \)) in the body; the abstract and alt texts stay plain ---------------------------------
_SYM = [(r"F_L²", r"\(F_L^2\)"), (r"Δp_max", r"\(\Delta p_{\max}\)"), (r"Δp_0", r"\(\Delta p_0\)"), (r"ρ_0", r"\(\rho_0\)"),
        (r"Q_max", r"\(Q_{\max}\)"), (r"p_min", r"\(p_{\min}\)"), (r"p_vc", r"\(p_{vc}\)"), (r"x_Fz", r"\(x_{Fz}\)"),
        (r"F_L", r"\(F_L\)"), (r"F_F", r"\(F_F\)"), (r"K_v", r"\(K_v\)"), (r"p_1", r"\(p_1\)"), (r"p_2", r"\(p_2\)"),
        (r"p_v", r"\(p_v\)"), (r"p_c", r"\(p_c\)"), (r"σ_i", r"\(\sigma_i\)")]
_SYM_RE = re.compile("|".join(re.escape(a) for a, _ in _SYM) + r"(?![\w{])")
_SYM_D = dict(_SYM)


def _math(t):
    out, i = [], 0
    for mm in re.finditer(r"\\\(.*?\\\)", t):          # leave existing inline math alone
        out.append(_SYM_RE.sub(lambda m: _SYM_D[m.group(0)], t[i:mm.start()])); out.append(mm.group(0)); i = mm.end()
    out.append(_SYM_RE.sub(lambda m: _SYM_D[m.group(0)], t[i:]))
    return "".join(out)


def _math_body(body):
    L = []
    for line in body.split("\n"):
        if line.startswith(("TEX ", "CODE ")): L.append(line)
        elif line.startswith("FIG "):
            parts = line.split("||"); parts[1] = _math(parts[1]); L.append("||".join(parts))
        else: L.append(_math(line))
    return "\n".join(L)


BODY = _math_body(BODY)
ABSTRACT = (ABSTRACT.replace("F_L", "FL").replace("x_Fz", "xFz").replace("K_v", "Kv").replace("p_1", "p1").replace("p_2", "p2"))
