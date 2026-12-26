"""Chmltech Online Journal, Vol. 106, Issue 65 (provisional): cyclone separator by hand and by CFD (published Dec 26 2026).
Numbers come from content/journal/proc/models/cyclone/results.json (summarise.py) and hand.py; <<name>> placeholders are filled by V."""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "cyclone")
R = json.load(open(os.path.join(MOD, "results.json"))); C = R["cases"]; KE, RS, LE = C[R["ke"]], C[R["rsm"]], C[R["les"]]; SC = C.get("ssg75"); H = R["hand"]; PUBLISHED = "2026-12-26"
SLUG = "cyclone-separator-pressure-drop-swirl-and-cut-size-by-hand-and-by-cfd"; DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=1): return f"{x:,.{d}f}".replace("-", "−")
def sg(x): return ("+" if x >= 0 else "−") + f"{abs(100 * x):.0f}%"
DP = R["dp_exp"]; q = H["q"]; av = lambda o, k: sum(v[k] for v in o["planes"].values()) / 3; ue = sum(R["ut_exp"].values()) / 3
d5 = lambda o: o["d50"]
def um(x): return "–" if x is None else f(1e6 * x, 1)
FL = C["ld90"]; Eu = dict(H["Eu"]); hd4 = {k: v * q for k, v in Eu.items()}; Eu["Muschelknautz"] = H["swirl"]["Eu"]; hd = {k: v * q for k, v in Eu.items()}
V = dict(dp=f(DP, 0), eu=f(DP / q, 1), q=f(q, 0), cells=f"{LE['cells']:,}", ue=f(ue, 2), umk=f(av(KE, "ut_max"), 2), umr=f(av(RS, "ut_max"), 2), uml=f(av(LE, "ut_max"), 2), dk=f(KE["dp"], 0), dr=f(RS["dp"], 0), dl=f(LE["dp"], 0), ek=sg(KE["dp"] / DP - 1), er=sg(RS["dp"] / DP - 1), el=sg(LE["dp"] / DP - 1), uk=sg(av(KE, "ut_max") / ue - 1), ur=sg(av(RS, "ut_max") / ue - 1), ul=sg(av(LE, "ut_max") / ue - 1),
    hlo=f(min(hd4.values()), 0), hhi=f(max(hd4.values()), 0), elo=sg(min(hd4.values()) / DP - 1), ehi=sg(max(hd4.values()) / DP - 1), mu=f(hd["Muschelknautz"], 0), mue=sg(hd["Muschelknautz"] / DP - 1), stq=f(hd["Stairmand"] - (1 - (4 * .1 / math.pi / .25) ** 2) * q, 0), dlo=f(LE["dp_out"], 0), dko=f(KE["dp_out"], 0), dro=f(RS["dp_out"], 0), cf=f"{FL['cells']:,}", dfl=f(FL["dp"], 0), efl=sg(FL["dp"] / DP - 1), uf=f(av(FL, "ut_max"), 2), euf=sg(av(FL, "ut_max") / ue - 1), rf=f(av(FL, "rms_t"), 2), ra_=f(av(FL, "rms_a"), 2), rl=f(av(LE, "rms_t"), 2), tf0=f(float(FL["times"][0]), 2), tf1=f(float(FL["times"][-1]), 1), ra=f(hd["Ramachandran et al."], 0), rae=sg(hd["Ramachandran et al."] / DP - 1), sta=f(hd["Stairmand"], 0), ste=sg(hd["Stairmand"] / DP - 1), sl=f(hd["Shepherd and Lapple"], 0), cm=f(hd["Casal and Martinez"], 0), vcs=f(H["swirl"]["vcs"], 2), vw=f(H["swirl"]["vw"], 2), bar=um(H["d50"]["Barth"]), lap=um(H["d50"]["Lapple"]), x0=um(R["d50_exp"][0]), x1=um(R["d50_exp"][1]),
    gl=um(d5(LE)), gr=um(d5(RS)), gk=um(d5(KE)), glda=um(R["d50_lda"]), vce=f(R["v_core_exp"], 2), vck=f(KE["v_core"], 2), vcl=f(LE["v_core"], 2), tl0=f(float(LE["times"][0]), 1), tl1=f(float(LE["times"][-1]), 1), tr0=f(float(RS["times"][0]), 1), tr1=f(float(RS["times"][-1]), 1), tk0=f(float(KE["times"][0]), 1), tk1=f(float(KE["times"][-1]), 1), sdp=f(SC["dp"], 0), sut=f(av(SC, "ut_max"), 2), scc=f"{SC['cells']:,}",
    pow=f(hd["Ramachandran et al."] * H["swirl"]["Q"], 0), Q=f(H["swirl"]["Q"] * 3600, 0), Q1=f(H["swirl"]["Q"], 3))
nm = {"Shepherd and Lapple": "shepherd", "Casal and Martinez": "casal", "Ramachandran et al.": "rama", "Stairmand": "stair"}
V["hrow"] = "\n".join(f"| {k} | {f(v, 2)} | {f(v * q, 0)} | {sg(v * q / DP - 1)} |" for k, v in sorted(Eu.items(), key=lambda a: a[1]))
def half(o): h = o["dp_hist"]; n = len(h) // 2; return sum(h[:n]) / n, sum(h[n:]) / (len(h) - n)
V.update(scd=f(100 * (1 - SC['dp'] / RS['dp']), 0), scu=f(100 * (1 - av(SC, 'ut_max') / av(RS, 'ut_max')), 0), hl=f(abs(half(LE)[1] / half(LE)[0] - 1) * 100, 0), hr=f(abs(half(RS)[1] / half(RS)[0] - 1) * 100, 0), hk=f(abs(half(KE)[1] / half(KE)[0] - 1) * 100, 0), hf=f(abs(half(FL)[1] / half(FL)[0] - 1) * 100, 0))
V["crow"] = "\n".join(f"| {l} | {f(o['dp'], 0)} ({sg(o['dp'] / DP - 1)}) | {f(av(o, 'ut_max'), 2)} | {f(av(o, 'r_max'), 2)} | {f(av(o, 'rms_t'), 2)} | {f(av(o, 'rms_a'), 2)} | {um(d5(o))} |" for l, o in (("k–ε", KE), ("Reynolds-stress", RS), ("Large-eddy", LE), ("Large-eddy, finer mesh", FL)))
import importlib.util as _iu
_s = _iu.spec_from_file_location("cyc_hand", os.path.join(MOD, "hand.py")); _h = _iu.module_from_spec(_s); _s.loader.exec_module(_h)
_c = {n: 1e6 * _h.cut(16.1, D=.29 / math.sqrt(n))["Barth"] for n in (1, 4, 16)}
V.update(p4=f(_c[4], 1), p16=f(_c[16], 1), prow="\n".join(f"| {n} | {f(290 / math.sqrt(n), 0)} | {f(x, 1)} |" for n, x in _c.items()))
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=65, title="Cyclone Separator: Pressure Drop, Swirl and Cut Size by Hand and by CFD", short_title="Cyclone Separators by Hand and by CFD", meta="A Stairmand high-efficiency cyclone by four pressure-drop formulas, two cut-size formulas and three CFD turbulence models, against published measurements.",
    keywords=["cyclone separator", "pressure drop", "cut size", "Stairmand cyclone", "swirling flow", "turbulence model", "large-eddy simulation", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'bitar': ("Bitar, Z., Uystepruyst, D., Beaubert, F., Méresse, D., &amp; Morin, C. (2023). Evaluation of the PANS method for the prediction of the fluid flow in a cyclone separator. <em>Comptes Rendus. Mécanique, 351</em>, 201–218.", "https://doi.org/10.5802/crmeca.186"),
 'derksen': ("Derksen, J. J. (2003). Separation performance predictions of a Stairmand high-efficiency cyclone. <em>AIChE Journal, 49</em>(6), 1359–1371.", "https://doi.org/10.1002/aic.690490603"),
 'hoekstra': ("Hoekstra, A. J. (2000). <em>Gas flow field and collection efficiency of cyclone separators</em> [Doctoral thesis, Delft University of Technology].", "http://resolver.tudelft.nl/uuid:67b8f405-eef0-4c2d-9646-80200e5274c6"),
 'shepherd': ("Shepherd, C. B., &amp; Lapple, C. E. (1940). Flow pattern and pressure drop in cyclone dust collectors: Cyclone without intake vane. <em>Industrial &amp; Engineering Chemistry, 32</em>(9), 1246–1248.", "https://doi.org/10.1021/ie50369a042"),
 'stairmand': ("Stairmand, C. J. (1949). Pressure drop in cyclone separators. <em>Engineering, 168</em>, 409–412.", None),
 'lapple': ("Lapple, C. E. (1951). Processes use many collector types. <em>Chemical Engineering, 58</em>(5), 144–151.", None),
 'jang': ("Jang, K., Lee, G. G., &amp; Huh, K. Y. (2018). Evaluation of the turbulence models for gas flow and particle transport in URANS and LES of a cyclone separator. <em>Computers &amp; Fluids, 172</em>, 274–283.", "https://doi.org/10.1016/j.compfluid.2018.04.032"),
 'nfpa': ("National Fire Protection Association. (2025). <em>NFPA 660: Standard for combustible dusts and particulate solids</em>.", "https://webstore.ansi.org/standards/nfpa/nfpa6602025"),
 'rama': ("Ramachandran, G., Leith, D., Dirgo, J., &amp; Feldman, H. (1991). Cyclone optimization based on a new empirical model for pressure drop. <em>Aerosol Science and Technology, 15</em>(2), 135–148.", "https://doi.org/10.1080/02786829108959520"),
 'casal': ("Casal, J., &amp; Martinez-Benet, J. M. (1983). A better way to calculate cyclone pressure drop. <em>Chemical Engineering, 90</em>(2), 99–100.", None),
 'hoffmann': ("Hoffmann, A. C., &amp; Stein, L. E. (2008). <em>Gas cyclones and swirl tubes: Principles, design, and operation</em> (2nd ed.). Springer.", "https://doi.org/10.1007/978-3-540-74696-6"),
 'ssg': ("Speziale, C. G., Sarkar, S., &amp; Gatski, T. B. (1991). Modelling the pressure–strain correlation of turbulence: An invariant dynamical systems approach. <em>Journal of Fluid Mechanics, 227</em>, 245–272.", "https://doi.org/10.1017/S0022112091000101"),
 'wale': ("Nicoud, F., &amp; Ducros, F. (1999). Subgrid-scale stress modelling based on the square of the velocity gradient tensor. <em>Flow, Turbulence and Combustion, 62</em>(3), 183–200.", "https://doi.org/10.1023/A:1009995426001"),
 'loading': ("Derksen, J. J., Van den Akker, H. E. A., &amp; Sundaresan, S. (2008). Two-way coupled large-eddy simulations of the gas–solid flow in cyclone separators. <em>AIChE Journal, 54</em>(4), 872–885.", "https://doi.org/10.1002/aic.11418"),
 'elsayed': ("Elsayed, K., &amp; Lacor, C. (2010). Optimization of the cyclone separator geometry for minimum pressure drop using mathematical models and CFD simulations. <em>Chemical Engineering Science, 65</em>(22), 6048–6058.", "https://doi.org/10.1016/j.ces.2010.08.042"),
 'shih': ("Shih, T.-H., Liou, W. W., Shabbir, A., Yang, Z., &amp; Zhu, J. (1995). A new k–ε eddy viscosity model for high Reynolds number turbulent flows. <em>Computers &amp; Fluids, 24</em>(3), 227–238.", "https://doi.org/10.1016/0045-7930(94)00032-T"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
}
ABSTRACT = fill("A cyclone removes dust by spinning the gas, and two numbers decide whether it suits a job: the pressure it costs and the particle size it can catch. Formulas and computational fluid dynamics (CFD) give both. A Stairmand high-efficiency cyclone 0.29 m in diameter, whose flow and pressure drop have been measured, was worked both ways at an inlet velocity of 16.1 m/s. Four published formulas gave pressure drops from <<hlo>> to <<hhi>> Pa against <<dp>> Pa measured; the best was within 3%. In the CFD, the k–ε model, a common default, gave a peak swirl of <<umk>> times the inlet velocity, where <<ue>> was measured. A Reynolds-stress model gave <<umr>> and a coarse large-eddy simulation <<uml>>. The last gave a pressure drop of <<dl>> Pa, but a mesh with 1.7 times as many cells gave <<dfl>> Pa and a swirl of <<uf>>: the two runs bracket the measurement and the result is not converged. Where the pressure is read matters as much. Taken at the outlet plane instead of the measured wall point, the first run gives <<dlo>> Pa. For a standard cyclone the formulas are hard to beat. CFD is for shapes they do not cover.")
BODY = fill(r"""
## Introduction

A cyclone has no moving parts and nothing to clog. Dusty gas enters through a slot at the side of a round vessel, spins down along the wall, turns, and leaves up the middle. The dust is flung to the wall and slides into a bin. Cyclones are cheap and they last, so they sit upstream of baghouses, in dryers, mills, fluid bed reactors and powder plants.

The appeal is also in what a cyclone does not need. There is no filter cloth to blind or burn, no water to treat, and hot gas can often be handled in plain steel. What it cannot do is catch very fine dust, and the limit is a matter of design.

Two numbers decide whether a cyclone suits a job. The pressure drop sets the fan power. The cut size, the particle diameter that is caught half the time, sets what gets through. Formulas for both have been used for most of a century. Computational fluid dynamics (CFD) can replace them in principle, but the strongly spinning flow is known as a hard test for turbulence models.

This paper works one well-measured cyclone by hand and by CFD, with free software and one processor core per run. It asks how good the formulas are, which turbulence model is good enough, and how a CFD result can be checked when there is no measurement. The gas carries so little dust that the dust does not affect the flow.

## The Cyclone and the Measurements

The cyclone is the Stairmand high-efficiency design with a body diameter D of 0.29 m (Figure 1). The inlet slot is 0.5D high and 0.2D wide, and the outlet pipe, called the vortex finder, is 0.5D in diameter and reaches 0.5D into the body. The body is 4D tall, of which the lower 2.5D is a cone that narrows to 0.375D. A dust bin of diameter D and height D is attached below. Air at ambient conditions enters at 16.1 m/s, a flow of <<Q1>> m³/s or <<Q>> m³/h.

Hoekstra measured the gas velocity in this cyclone with a laser technique [@hoekstra]. Bitar and co-workers plot the measurements at three heights and give the measured pressure drop, <<dp>> Pa [@bitar]. The velocities used here were read from their charts, with an error of about 0.02 of the inlet velocity for the swirl and 0.005 for the vertical velocity. The pressure was measured between the inlet duct and a tapping on the wall of the outlet pipe, 0.5D above the roof [@hoekstra]. That detail turns out to matter.

No measured cut size was found for this cyclone. Hoekstra measured the overall catch of one test dust [@hoekstra]. Derksen computed the catch by particle size for the same design with large-eddy simulation on much finer meshes, and gives a cut size, as a Stokes number, between 1.1 and 1.5 × 10⁻³ [@derksen]. That is <<x0>> to <<x1>> µm here for chalk dust with a density of 2,740 kg/m³. It is used below as a published prediction to compare with, and not as a measurement.

FIG fig1-cyclone || (a) The cyclone as modelled, with the three planes at which the velocity was measured. (b) Pressure drop at an inlet velocity of 16.1 m/s: measured, by formula, by the CFD of this paper and by published CFD of the same cyclone (Reynolds-stress, coarsest mesh, Bitar et al., 2023; large-eddy, Jang et al., 2018). || Panel (a): a tall cylinder on a narrowing cone with a bin below, gas entering at the upper left, spiralling down and leaving through a central pipe at the top. Panel (b): horizontal bars. Four formulas run from about 640 to 1,000 pascals around the measured 773 and a fifth stands near 1,440. The CFD bars lie below the measurement, except that of the finer large-eddy run, which lies above it. ||

## The Hand Methods

### 3.1 Pressure drop

Pressure drop formulas for cyclones give a number of inlet velocity heads, as in Eq. (1):

TEX \Delta p = \mathrm{Eu}\,\frac{\rho U^{2}}{2}

where U is the inlet velocity and Eu depends only on the shape. At 16.1 m/s one velocity head is <<q>> Pa, so the measured value of Eu is <<eu>>. Table 1 lists five methods. The simplest, by Shepherd and Lapple [@shepherd], uses only the inlet and outlet sizes: Eu is 16 times the inlet area over the square of the outlet diameter. Casal and Martinez-Benet refined it with the square of the same ratio [@casal]. That of Ramachandran and co-workers was fitted to 98 cyclone designs and includes the body proportions [@rama].

TABLE Pressure drop of the 0.29 m cyclone at 16.1 m/s by formula. The measured value is <<dp>> Pa.
| Method | Eu, velocity heads | Pressure drop (Pa) | Difference from measurement |
<<hrow>>

The first four spread from <<elo>> to <<ehi>>. Ramachandran's formula differs from the measurement by <<rae>>. Stairmand's differs by <<ste>> [@stairmand], but it gives the loss of total pressure; converted to the static pressure difference that was measured, it is <<stq>> Pa, or about 10% low. Muschelknautz's method [@hoffmann] builds the loss up from wall friction and the flow in the outlet pipe. With the usual coefficients for clean gas it gives <<mu>> Pa, <<mue>>, and is of no use for pressure here. It is listed because its first half, the swirl, is used in the next section and does well. A designer with no measurement would do well to take Ramachandran's and Stairmand's figures and to treat the others as limits.

### 3.2 Swirl and cut size

A particle is caught if it is flung outward faster than the gas carries it inward. Barth's method balances the two on an imaginary cylinder below the vortex finder, with the same diameter as the outlet [@hoffmann]. Gas drifts inward through that cylinder at a low, even speed, while it spins at a velocity v. The particle that hovers there defines the cut size:

TEX x_{50} = \sqrt{\frac{9\,\mu\,Q}{\pi\,\rho_p\,H^{*}\,v^{2}}}

where Q is the gas flow, μ its viscosity, ρ_p the particle density and H* the height of the cylinder, here 3D. The swirl v is itself estimated by hand: the incoming gas is squeezed against the wall as it enters, which speeds it up, then loses some spin to wall friction and gains speed as it moves inward. With the usual coefficients of Muschelknautz's method [@hoffmann] the wall velocity is <<vw>> and the core velocity <<vcs>> times the inlet velocity.

Equation (2) then gives a cut size of <<bar>> µm: half of the particles of that size are caught. Lapple's older formula, which counts the turns the gas makes [@lapple], gives <<lap>> µm. The published prediction is <<x0>> to <<x1>> µm. Both hand values lie above it, Barth's by 10 to 30%.

One line of Eq. (2) deserves attention: the cut size is inversely proportional to the swirl. Whatever method supplies the swirl, an error in it passes straight through.

## The CFD Model

### 4.1 Three ways to treat turbulence

The gas flow was solved with OpenFOAM v1912 [@openfoam] on the same mesh with three treatments of turbulence.

- **The k–ε model**, in its realizable version [@shih], assumes that turbulence acts as an extra viscosity, equal in all directions. It is the usual starting point in industrial CFD.
- **A Reynolds-stress model** drops that assumption and solves six equations for the turbulent stresses. The version by Speziale, Sarkar and Gatski was used [@ssg]. It is widely recommended for cyclones.
- **Large-eddy simulation** computes the larger eddies directly, step by step in time, and models only those smaller than a cell, here with the WALE formula [@wale].

### 4.2 Mesh, inlet and running

The mesh has <<cells>> cells, arranged in rings that follow the walls, with a square core so that no cells meet at a point on the axis. Across the body, cells are 1 to 28 mm wide, and 16 to 58 mm tall. Some are badly skewed where the duct meets the round wall. This is small; Bitar and co-workers used 275,000 to 1.1 million cells [@bitar]. The large-eddy case was repeated on a finer mesh of <<cf>> cells. Wall functions cover the layer next to the wall. The gas enters with an even velocity at the end of the duct, 0.85D from the axis. The first two models are given 10% turbulence there; the large-eddy run gets no fluctuations at the inlet. The gas leaves at a fixed pressure from the end of the outlet pipe, 1.5D above the roof. The pressure drop is the difference in static pressure between the inlet section and the wall of the outlet pipe 0.5D above the roof, where the measurement was made.

All runs march in time, with steps of 0.4 ms for k–ε, 0.12 ms for the Reynolds-stress model and 0.1 ms for the large-eddy run. The time step is limited by the smallest cells, which are near the axis at the cone tip, where the gas also moves fastest. The other two started from the k–ε solution at 0.4 s, and the finer large-eddy run from the coarse one. The gas needs about half a second to pass through once. Averages run from <<tk0>> to <<tk1>> s for k–ε, from <<tr0>> to <<tr1>> s for the Reynolds-stress model and from <<tl0>> to <<tl1>> s for the large-eddy run. The finer run was averaged over its own times <<tf0>> to <<tf1>> s. The large-eddy run used less diffusive numerical schemes than the other two, and the Reynolds stresses were carried with a first-order scheme for stability. Figure 4 shows the pressure drop settling. Between the two halves of the averaging time it changed by <<hk>>% for k–ε, <<hr>>% for the Reynolds-stress model, <<hl>>% for the large-eddy run and <<hf>>% for the finer one. The finer run had not fully settled, although its pressure drop had nearly done so: its peak swirl was still creeping up, from about 1.7 at the start of the averaging to 1.9 at the end. Its values of <<uf>> and <<dfl>> Pa are therefore more likely low than high.

### 4.3 A shortcut that failed

The first mesh left out the inlet duct. The gas velocity was set on the opening in the cylinder wall, which gives exactly the right flow, and is a natural simplification because the duct is short. It also avoids the awkward corner where the duct meets the round wall at a grazing angle, and where the cells of any ring-shaped mesh become badly skewed. With the Reynolds-stress model it settled at a peak swirl of <<sut>> and a pressure drop of <<sdp>> Pa, against <<umr>> and <<dr>> Pa for the same model with the duct.

The swirl was lower everywhere outside the innermost quarter of the radius, even beside the wall. The likely reason is the squeeze described in Section 3.2. In a real cyclone the spinning gas pushes the incoming stream against the outer wall and speeds it up before it has entered. A fixed velocity on the opening forbids that. Adding a duct less than one body diameter long allowed it. The lesson carries over to other equipment: put the inlet boundary where the flow does not yet know about the vessel.

Two other attempts are recorded for completeness. A Reynolds-stress run with sharper numerical treatment of the stresses failed after 0.17 s, and an earlier one with a different Reynolds-stress model and a longer time step failed at once. A particle-tracking calculation gave catch rates that were clearly wrong for the finest dust, and was dropped in favour of Eq. (2).

## Results

### 5.1 The swirl

Figure 2 compares the velocity profiles and Table 2 sums them up. In the measurements the swirl rises from the wall inward, peaks near 40% of the radius at <<ue>> times the inlet velocity, and falls to zero on the axis. The k–ε model misses this shape. Its peak is <<umk>>, <<uk>> against the measurement, and the inner part turns almost like a solid body. The equal-in-all-directions viscosity carries spin outward and wears the vortex down.

FIG fig2-profiles || Velocity profiles at the three measurement planes, averaged around the axis: swirl (top) and upward velocity (bottom), measured by Hoekstra (2000) and solved with three turbulence models. || Six panels. In the top row the measured swirl rises to about 1.75 near 0.4 of the radius and falls to about 1.3 at the wall. The large-eddy line comes closest. The Reynolds-stress line has the right shape and a lower peak. The k–ε line is much flatter. In the bottom row gas moves down near the wall and up inside about half the radius. ||

The Reynolds-stress model has the right shape with a peak of <<umr>> (<<ur>>). The large-eddy run reaches <<uml>> (<<ul>>). The ranking agrees with the literature. The size of the Reynolds-stress shortfall does not: on four times as many cells Bitar and co-workers found that kind of model within a few per cent of the measured swirl [@bitar]. The coarse mesh and the first-order treatment of the stresses are the likely causes. The vertical velocity is harder for all three. The k–ε model puts the fastest upward flow on the axis, where the measurements show a dip.

Figure 3 shows what this means for the vessel as a whole. In the large-eddy run a tight band of fast swirl runs unbroken from the vortex finder to the floor of the dust bin, at about 1.2 times the inlet velocity. In the k–ε run the band is weak and wide, and the swirl in the bin is about 0.3 times the inlet velocity, or 5 m/s. The difference matters to a designer who worries about dust being picked up again from the bin: the two models differ by a factor of about four in the speed of the gas above the dust.

TABLE Results by turbulence model. The first three share one mesh. Swirl is the peak, as a multiple of the inlet velocity, averaged over the three planes; the measured value is <<ue>> at 0.4 of the radius. The errors are root-mean-square differences between the profiles and the measured points, and the cut size is from Eq. (2).
| Model | Pressure drop (Pa) | Peak swirl | Radius of peak | Swirl error | Vertical error | Cut size (µm) |
<<crow>>

FIG fig3-fields || Swirl and upward velocity on a section through the cyclone, averaged in time and around the axis, by the k–ε model and by large-eddy simulation. || Four tall sections of the cyclone. With the k–ε model the swirl is pale and spread out. In the large-eddy simulation there is a dark band of strong swirl around the axis from the vortex finder down through the cone into the bin. Both show gas moving down at the wall and up in the middle. ||

### 5.2 The pressure drop, and where it is read

The pressure drops are <<dk>> Pa for k–ε (<<ek>>), <<dr>> Pa for the Reynolds-stress model (<<er>>) and <<dl>> Pa for the large-eddy run (<<el>>). The order is the same as for the swirl, and for a good reason: most of the pressure in a cyclone is spent on swirl, so a model with a weak vortex also has a low pressure drop.

This was not the first answer. The gas still spins as it leaves, and spinning gas presses on the wall of the outlet pipe and pulls at its centre. The first version of this comparison took the pressure at the end of the pipe, where the model holds it at one value over the whole section. Read there, the figures are <<dko>>, <<dro>> and <<dlo>> Pa. The Reynolds-stress model then looks nearly perfect and the large-eddy run far too high. The flow is the same in both readings. Only the place where the pressure is read has moved, by one body diameter, and the ranking of the models turned over.

The same trap waits for anyone who compares a cyclone calculation with a data sheet. A static pressure in swirling gas means little without the position of the tapping. Published results have their own spread: Bitar and co-workers' Reynolds-stress figures fell from 718 to 682 Pa as the mesh was refined, away from the measurement [@bitar], an earlier large-eddy study gave 692 Pa [@jang], and another gave 6.1 velocity heads, or about 950 Pa here [@loading].

A pressure drop is a single number, and single numbers can be right by accident. The swirl profile is a much stronger check. If only one velocity can be measured, the swirl near the edge of the core is the one to have.

FIG fig4-cut || (a) Cut size from Eq. (2) against the swirl at the edge of the core, with the swirl supplied by each method; the band is a published large-eddy prediction (Derksen, 2003). (b) Pressure drop during the runs, each in its own time; the finer large-eddy run starts from the coarse one. The hand, large-eddy and measured points in (a) overlap near 1.67. || Panel (a): a falling curve. The k–ε point sits high on it at a weak swirl; the large-eddy, hand and measured-swirl points sit close together at about 2 micrometres, a little above the published band. Panel (b): the pressure drop climbs and levels off, lowest for k–ε, higher for the large-eddy run and highest for the finer large-eddy run, which ends above the measured line. ||

### 5.3 A finer mesh

The large-eddy run was repeated with <<cf>> cells instead of <<cells>>. The peak swirl rose from <<uml>> to <<uf>>, which is <<euf>> against the measurement where the first run was <<ul>>. The pressure drop rose from <<dl>> to <<dfl>> Pa, from <<el>> to <<efl>>. The two go together, since the pressure drop grows roughly with the square of the swirl.

The vortex keeps its shape and place, and both runs stay closer to the measured swirl than the other models do. The pressure drop is another matter. The two meshes stand on either side of the measurement, and the good agreement of the coarser one is partly luck. The finer run is also short, so it shows the direction and rough size of the change and not a final value.

Published large-eddy results fall on both sides too. One, on about 1.1 million cells, gave 692 Pa [@jang]. Another, on 25 million cells or more and read at the same point on the pipe wall, gave about 950 Pa [@loading]. A finer mesh alone does not guarantee the measured pressure drop, and no run here can promise it within 20%.

### 5.4 What the runs cost

The three models used the same mesh and the same computer. For each second of real time the k–ε run took about 13 minutes of one processor core, the large-eddy run about 40 minutes and the Reynolds-stress run about 55 minutes. A complete large-eddy run took about an hour and a half, so cost is no longer a reason to prefer the simplest model at this mesh size. On a mesh with four times as many cells the same run would take about six times as long, because the time step has to shrink with the cells. The large-eddy model has fewer equations to solve than the Reynolds-stress model, and it needed no special care to keep running. The usual objection to large-eddy simulation is that it needs a far finer mesh near the walls. That remains true for anything that depends on the wall itself. In a cyclone the vortex sits away from the walls, which may be why a coarse run does as well as it does on the swirl.

### 5.5 The cut size

The swirl from each model can be put into Eq. (2). At the edge of the core the measured swirl is <<vce>>, which gives <<glda>> µm. The large-eddy swirl of <<vcl>> gives <<gl>> µm, close to the <<bar>> µm from the hand estimate. The k–ε swirl of <<vck>> gives <<gk>> µm (Figure 4). A designer who trusted that model would expect the cyclone to let through dust that it probably catches.

Even with the measured swirl, Eq. (2) lies above the published prediction of <<x0>> to <<x1>> µm. The force balance is a rough one, and neither figure has been checked here against a measured catch curve. For a guarantee, ask for test data on the actual dust.

## What This Means in Practice

- **For a standard design, use the formulas.** Two of them came within about 10% of the measured pressure drop, in seconds, and Barth's method gives a cut size of the right order. Published designs have been measured many times over.
- **Use CFD for what the formulas do not cover:** a new shape to be optimized [@elsayed], an unusual inlet, a worn or dented cone, a vortex finder moved off centre, a bend straight after the outlet, or air leaking into the bin.
- **Do not use a k–ε model for a cyclone without a correction for swirl.** This is standard advice, and the numbers above show its price.
- **Check the swirl before the pressure.** Without measurements, compare the peak swirl with the hand value; here that was <<vcs>> against <<ue>> measured. A CFD peak well below it is a warning.
- **Read the pressure where the data sheet does.** In swirling gas the wall and the centre of a pipe differ by a large part of the total.
- **Model the inlet duct,** and give the run time to settle. The swirl took more than twice the residence time of the gas to build up.
- **Refine the mesh and watch both numbers.** With swirling flow, a finer mesh can move the answer away from the measurement. It did so here, and in published Reynolds-stress runs of the same cyclone [@bitar]. Report the change between meshes, and do not take one good match as proof [@i31].

CALLOUT In a cyclone, ask to see the swirl profile and the point where the pressure was read. A pressure drop that matches the data sheet can come from a flow that does not.

### A worked example

A dryer in Vancouver, BC, exhausts <<Q>> m³/h of air with fine chalk dust, the flow of this cyclone. Ramachandran's formula gives a pressure drop of <<ra>> Pa, so the gas needs about <<pow>> W of ideal fan power, before fan and duct losses. The cut size is about 2 µm. If dust of 1 µm has to be caught, a single cyclone of this size cannot do it at any sensible pressure: Eq. (2) needs twice the swirl, and the pressure drop goes up fourfold. 

Smaller cyclones are the usual answer. For a fixed shape and inlet velocity the pressure drop does not change with size, and Eq. (2) makes the cut size proportional to the square root of the diameter. Table 3 splits the same flow between cyclones in parallel. Four cyclones of half the size catch half of the particles of <<p4>> µm for the same pressure, and sixteen of a quarter of the size half of those of <<p16>> µm. Finer dust still gets through in part. Beyond that a filter is simpler. Small cyclones plug more easily, and a common bin lets gas pass from one to another if their flows differ, so the gain on paper is not always kept.

TABLE The same gas flow through cyclones of the same shape in parallel at 16.1 m/s, by Eq. (2) with the hand estimate of swirl. The pressure drop is about <<ra>> Pa in each case.
| Number of cyclones | Diameter (mm) | Cut size (µm) |
<<prow>>

**Dust that can burn changes the job.** Chalk does not burn. Flour, sugar, wood, coal, many plastics and metal powders do, and a cloud of them in a cyclone can explode. For such dust start with a dust hazard analysis. Explosion venting or suppression, isolation of the connected ducts, earthing of all metal parts and control of ignition sources follow from it. NFPA 660 is the consolidated US standard and is used as guidance elsewhere [@nfpa]. Local safety regulations and fire codes apply. Exhaust from a dryer is also hot and humid: use its real density and viscosity, and keep the walls above the dew point, or the dust will cake.

## Limits

- **One cyclone, one velocity.** The formulas and models were tested on a small, standard design with smooth walls.
- **Small meshes.** Only the large-eddy case was repeated on a finer mesh, with 1.7 times as many cells. The k–ε and Reynolds-stress figures are not shown to be independent of the mesh. The published values on finer meshes are quoted for that reason.
- **Short averages.** The finer large-eddy run was still settling. The core of the vortex wanders around the axis several times a second. The averages cover enough turns for the mean flow and not for the statistics of that motion.
- **Clean gas.** Particles weaken the swirl. The pressure drop falls as the dust loading rises, and the cut size mostly grows [@loading].
- **No particles were tracked,** and no measured cut size was available. The cut size comes from Eq. (2). It gives one size and not the whole catch curve, and says nothing about dust that is thrown back out of the bin.
- **Short outlet pipe.** The uniform pressure imposed at its end, one body diameter past the tapping, may affect the reading there.
- **Readings from charts.** The measured profiles were read from published figures and averaged over both sides of the axis.

## Conclusions

- Four formulas put the pressure drop of a Stairmand cyclone at <<hlo>> to <<hhi>> Pa, against <<dp>> Pa measured. Ramachandran's formula (<<rae>>) was closest.
- The k–ε model gave a peak swirl of <<umk>> where <<ue>> was measured. A Reynolds-stress model gave <<umr>> and large-eddy simulation <<uml>>, on the same mesh of <<cells>> cells.
- Large-eddy simulation was closest on the swirl on both of its meshes (<<ul>> and <<euf>>). Its pressure drop moved from <<el>> to <<efl>> when the mesh was refined, so it is not converged, and the finer run was still settling. The other two models fell short on both counts.
- Where the pressure is read can turn the comparison over. Taken at the outlet plane instead of the wall tapping, the large-eddy figure rises from <<dl>> to <<dlo>> Pa.
- The cut size varies as one over the swirl. The hand method gave <<bar>> µm and the large-eddy swirl <<gl>> µm, against a published prediction of <<x0>> to <<x1>> µm.
- Setting the inlet velocity at the cylinder wall, without the duct, lowered the peak swirl by <<scu>>% and the pressure drop by <<scd>>%.
- For a standard cyclone the formulas are quick and good. CFD is for the cases they do not cover, with a turbulence model that can carry swirl.

## Data and Code

The formulas, the mesh generator, the case set-up and post-processing scripts, the values read from the charts, the results and the figure script are in the model package. The solved fields are too large to include and can be regenerated with the scripts.
""")
DOWNLOADS = [dict(file="chmltech-cyclone-cfd-model.zip", label="Model package", note='Formulas and measured data (Python 3), mesh generator, case set-up for OpenFOAM v1912 and post-processing scripts, results and trimmed logs, with README')]
_SYM = {'ρ_p': '\\(\\rho_p\\)', 'H*': '\\(H^{*}\\)'}
if _SYM: BODY = "\n".join(l if l.startswith(("TEX ", "FIG ", "|", "TABLE")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
LIVE = {"fig3-fields": "cyc65"}
if __name__ == "__main__": print(len(re.sub(r"<[^>]+>", " ", BODY).split()), len(ABSTRACT.split()))
