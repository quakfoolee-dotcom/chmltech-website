"""Chmltech Online Journal, Vol. 106, Issue 58 (provisional): Hydrogen Leak in a Ventilated Enclosure (published Dec 23 2026).
Numbers come from content/journal/proc/models/h2vent/results.json (summarise.py) and hand.py; <<name>> placeholders are filled by V."""
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "h2vent"); sys.path.insert(0, MOD)
import hand
from scipy.optimize import brentq
R = json.load(open(os.path.join(MOD, "results.json"))); C, PAR = R["cases"], R["parity"]
PUBLISHED = "2026-12-23"
SLUG = "hydrogen-leak-in-a-ventilated-enclosure-why-release-height-matters"
LIVE = {"fig2-fields": "hle58"}
DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=1): return f"{x:,.{d}f}"
def pc(x, d=0): return f"{abs(x) * 100:.{d}f}%"
def sg(x, d=0): return ("+" if x >= 0 else "−") + pc(x, d)
err = lambda o, k: o[k] / o["exp"] - 1
HM = 1.7                                       # the corrected formula is used for leaks up to 1.68 m only
hi = [p for p in PAR if p["Q"] >= 5 and p["h"] < HM]; lo = [p for p in PAR if 5 <= p["Q"] <= 20]
eh = [err(p, "height") for p in hi]; ef = [err(p, "floor") for p in hi]; up = [err(p, "floor") for p in hi if p["h"] > 1]
val = {n: o for n, o in C.items() if o["exp"] and o["lev"] == .7 and o["model"] == "buoyantKEpsilon" and o["h"] < HM}; ec = [err(o, "peak") for o in val.values()]
A = C["He_h27_q210"]; A7 = C["He_h27_q70"]; T = C["He_h138_q210"]; H7 = C["H2_h27_q70"]; HT = C["H2_h138_q70"]; W = C["He_h197_q210"]; HW = C["H2_h197_q70"]
def allow(X, h, ht=.19, k=1.0): return brentq(lambda Q: k * hand.layer(Q, "H2", h, ht)[0] - X, 1e-4, 5000)
SF = 1.5                                       # design factor on the height-corrected formula; the largest underprediction seen is 1.32
def pk(n): return f(C[n]["peak"])
code = .0051 * .96 * .96                       # m3/s, 0.0051 m3/s per m2 of floor
qv = lambda Q: Q / 60000 * 293.15 / 273.15
V = dict(nex=str(len([p for p in PAR if p["Q"] >= 5])), e27=f(A["exp"]), e138=f(T["exp"]), e197=f(W["exp"], 0), fl=f(A["floor"]), h138=f(T["height"]), h27=f(A["height"]), c27=f(A["peak"]), c138=f(T["peak"]), c107=pk("He_h107_q210"), e107=f(C["He_h107_q210"]["exp"]),
    fl138=sg(err(T, "floor")), hh138=sg(err(T, "height")), hlo=sg(min(eh)), hhi=sg(max(eh)), flo=pc(min(ef)), fhi=pc(max(ef)), uplo=pc(max(up)), uphi=pc(min(up)), clo=sg(min(ec)), chi=sg(max(ec)), ncfd={7: "seven"}.get(len(ec), str(len(ec))), nhi=str(len(hi)),
    c70=f(A7["peak"]), e70=f(A7["exp"]), c70e=sg(err(A7, "peak")), c27e=sg(err(A, "peak")), c138e=sg(err(T, "peak")), zc=f(A["h_int"], 2), zh=f(A["height_z"], 2), w=f(W["peak"], 0), wmax=f(W["max_away"], 0), cells=f"{A['cells']:,}", cpu=f(A["cpu"] / 60, 0), bal=pc(max(abs(o["out_ratio"] - 1) for o in val.values())), balh=pc(max(abs(o["out_ratio"] - 1) for o in C.values())),
    hx27=f(H7["peak"]), hx138=f(HT["peak"]), hx197=f(HW["max_away"], 0), hh27=f(H7["height"]), hht=f(HT["height"]), hfl=f(H7["floor"]), v27=f(1000 * H7["V4"], 0), v138=f(1000 * HT["V4"], 0), m27=f(H7["vol_mean"]), m138=f(HT["vol_mean"]), h10=pk("H2_h27_q10"), t10=pk("H2_h138_q10"), t35=pk("H2_h138_q35"), h210=pk("H2_h27_q210"), t210=pk("H2_h138_q210"),
    hehy=sg(HT["peak"] / C["He_h138_q70"]["peak"] - 1, 0), hyhand=pc(1 - (hand.G * (1 - hand.M["He"] / hand.RA) / (hand.G * (1 - hand.M["H2"] / hand.RA))) ** (1 / 3), 1),
    code=f(code * 1000, 1), codeq=f(code * .01 * 60000 * 273.15 / 293.15, 1), air27=f(H7["air_in"] * 1000, 0), air138=f(HT["air_in"] * 1000, 0), dil=f(100 * qv(70) / H7["air_in"], 1), SF=f(SF, 2))
def ar(h, lab, t=(0, 0)): return f"| {lab} | " + " | ".join(f(allow(X, h, ht, SF), 1 if allow(X, h, ht, SF) < 10 else 0) + ("" if t[ht < .1] else "*") for ht in (.19, .045) for X in (1, 4)) + " |"
V["allow"] = "\n".join([ar(.001, "At the floor"), ar(.27, "0.27 m", (1, 0)), ar(.7, "0.70 m"), ar(1.07, "1.07 m", (1, 0)), ar(1.38, "1.38 m", (1, 0)), ar(1.58, "1.58 m", (0, 1))])
_xy = sorted((o["Q"], o["peak"]) for n, o in C.items() if n.startswith("H2_h27_q")); _q4 = None
for (qa, xa), (qb, xb) in zip(_xy, _xy[1:]):
    if xa <= 4 <= xb: _q4 = math.exp(math.log(qa) + math.log(4 / xa) / math.log(xb / xa) * math.log(qb / qa))
V.update(cq4=f(_q4, 0), a427=f(allow(4, .27, k=SF), 0), a427n=f(allow(4, .27), 0), balq=pc(max(abs(o["out_ratio"] - 1) for o in C.values() if o["Q"] >= 35)), under=f(max(p["exp"] / p["height"] for p in hi), 2), e188="47", drift=pc(max(abs(o["hist"][-1][1] - o["hist"][0][1]) / o["peak"] for o in C.values() if o["Q"] >= 35 and o["lev"] == .7 and o["model"] == "buoyantKEpsilon")), drift10=pc(max(abs(o["hist"][-1][1] - o["hist"][0][1]) / o["peak"] for o in C.values() if o["Q"] == 10)),
    b1=f(min(h[2] for o in C.values() for h in o["hist"]), 2), b2=f(max(h[2] for o in C.values() for h in o["hist"]), 2), nav=str(A["times"][2]), t0=f"{int(float(A['times'][0])):,}", t1=f"{int(float(A['times'][1])):,}", hz138=f(T["height_z"], 2), lk=f(C["He_h27_q210_lam"]["peak"] / A["exp"], 1), c138x=("low" if T["peak"] < T["exp"] else "high"), t10e=f(sum(hand.EXP[(1.38, .19)][10]) / 2), hehe=sg(HT["peak"] / C["He_h138_q70"]["peak"] - 1, 0).strip("+−"))
V["a1lo"], V["a1hi"] = f(allow(1, .001, k=SF), 0), f(allow(1, 1.38, k=SF), 1); V["a4lo"], V["a4hi"] = f(allow(4, .001, k=SF), 0), f(allow(4, 1.38, k=SF), 0); V["arat"] = f(allow(4, .001) / allow(4, 1.38), 0)
def vr(n): o = C[n]; return f"| {f(o['h'], 2)} | {f(o['ht'] * 1e3, 0)} | {o['Q']:.0f} | {f(o['exp'])} | {f(o['floor'])} | {f(o['height']) + ' (' + sg(err(o, 'height')) + ')' if o['h'] < HM else 'does not apply'} | {f(o['peak'])} ({sg(err(o, 'peak')).replace('+0%', '0%')}) |"
V["vrows"] = "\n".join(vr(n) for n in sorted((n for n in C if C[n]["exp"] and C[n]["lev"] == .7 and C[n]["model"] == "buoyantKEpsilon"), key=lambda n: (C[n]["ht"] < .1, C[n]["h"], C[n]["Q"])))
def sens(n, lab, base): return f"| {lab} | {C[base]['h']:.2f} | {C[base]['Q']:.0f} | {C[n]['cells']:,} | {f(C[n]['peak'])} | {'–' if n == base else sg(C[n]['peak'] / C[base]['peak'] - 1).replace('−0%', '0%')} | {f(C[base]['exp'])} |" if n in C else ""
V["srows"] = "\n".join(x for x in [sens("He_h27_q210", "Base", "He_h27_q210"), sens("He_h27_q210_c", "Coarser mesh", "He_h27_q210"), sens("He_h27_q210_f", "Finer mesh", "He_h27_q210"), sens("He_h27_q210_ke", "k–ε without the buoyancy term", "He_h27_q210"), sens("He_h27_q210_lam", "No turbulence model", "He_h27_q210"), sens("He_h27_q70", "Base", "He_h27_q70"), sens("He_h27_q70_f", "Finer mesh", "He_h27_q70"), sens("He_h27_q70_lam", "No turbulence model", "He_h27_q70"), sens("He_h138_q210", "Base", "He_h138_q210"), sens("He_h138_q210_c", "Coarser mesh", "He_h138_q210"), sens("He_h138_q210_f", "Finer mesh", "He_h138_q210"), sens("He_h138_q210_ke", "k–ε without the buoyancy term", "He_h138_q210")] if x)
_s = [C[n]["peak"] / C[b]["peak"] - 1 for n, b in (("He_h27_q210_c", "He_h27_q210"), ("He_h27_q210_f", "He_h27_q210"), ("He_h27_q210_ke", "He_h27_q210"), ("He_h27_q210_lam", "He_h27_q210"), ("He_h138_q210_c", "He_h138_q210"), ("He_h138_q210_f", "He_h138_q210"), ("He_h138_q210_ke", "He_h138_q210"), ("He_h27_q70_f", "He_h27_q70"), ("He_h27_q70_lam", "He_h27_q70")) if n in C] or [0]
_t = [C[n]["peak"] / C[b]["peak"] - 1 for n, b in (("He_h27_q210_c", "He_h27_q210"), ("He_h27_q210_f", "He_h27_q210"), ("He_h27_q210_ke", "He_h27_q210"), ("He_h138_q210_c", "He_h138_q210"), ("He_h138_q210_f", "He_h138_q210"), ("He_h138_q210_ke", "He_h138_q210"), ("He_h27_q70_f", "He_h27_q70")) if n in C]
V["slo"], V["shi"] = sg(min(_t)), sg(max(_t)); _lm = C["He_h27_q210_lam"]; V["lam"], V["lame"] = f(_lm["peak"]), sg(_lm["peak"] / _lm["exp"] - 1)
# worked example: 20 NL/min of hydrogen at 1.2 m, and the equal vents that hold the margined layer at 1 %
_x, _z, _q = hand.layer(20, "H2", 1.2); V.update(wx=f(_x), wz=f(_z, 2), wzeta=f(_z - 1.2, 2), wq=f(_q * 1000, 0), wm=f(_x * SF), wfl=f(hand.layer(20, "H2", 0)[0]))
_g = lambda ht: SF * hand.layer(20, "H2", 1.2, ht, ht)[0] - 1
V["wall"] = f(max(SF * hand.layer(20, "H2", 1.2, .6, .6)[0], 0)); V["wq5"] = f(brentq(lambda Q: SF * hand.layer(Q, "H2", 1.2)[0] - 1, .01, 100)); V["wlow"] = f(SF * hand.layer(20, "H2", .3)[0])
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=58, title="Hydrogen Leak in a Ventilated Enclosure: Why Release Height Matters", short_title="Hydrogen Leak in a Vented Enclosure", meta="CFD and the two-vent ventilation formula against measured helium releases: for the same leak and vents, a higher leak gives a much richer layer.",
    keywords=["hydrogen safety", "natural ventilation", "lower flammable limit", "leak dispersion", "helium", "enclosure", "vent sizing", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'houssin': ("Houssin-Agbomson, D., Bernard-Michel, G., Cariteau, B., &amp; Jallais, S. (2013). Influence of the location of a buoyant gas release in several configurations varying the height of the release and the geometry of the enclosure. In <em>Proceedings of the 5th International Conference on Hydrogen Safety (ICHS 2013)</em>, Brussels.", "https://h2tools.org/sites/default/files/2019-08/paper_167.pdf"),
 'linden90': ("Linden, P. F., Lane-Serff, G. F., &amp; Smeed, D. A. (1990). Emptying filling boxes: The fluid mechanics of natural ventilation. <em>Journal of Fluid Mechanics, 212</em>, 309–335.", "https://doi.org/10.1017/S0022112090001987"),
 'linden99': ("Linden, P. F. (1999). The fluid mechanics of natural ventilation. <em>Annual Review of Fluid Mechanics, 31</em>, 201–238.", "https://doi.org/10.1146/annurev.fluid.31.1.201"),
 'mtt': ("Morton, B. R., Taylor, G., &amp; Turner, J. S. (1956). Turbulent gravitational convection from maintained and instantaneous sources. <em>Proceedings of the Royal Society A, 234</em>(1196), 1–23.", "https://doi.org/10.1098/rspa.1956.0011"),
 'woods': ("Woods, A. W., Caulfield, C. P., &amp; Phillips, J. C. (2003). Blocked natural ventilation: The effect of a source mass flux. <em>Journal of Fluid Mechanics, 495</em>, 119–133.", "https://doi.org/10.1017/S0022112003005627"),
 'amino': ("Amino, H., Porcheron, L., Daubech, J., Ricrot, E., Brisse, A., Leprette, E., &amp; Hurisse, O. (2026). CFD modeling of hydrogen release and dispersion in a congested container. <em>arXiv:2601.04970</em> (preprint).", "https://arxiv.org/abs/2601.04970"),
 'wha': ("WHA International. (2025). <em>Navigating the complexities of hydrogen ventilation standards</em>.", "https://wha-international.com/hydrogen-ventilation-standards/"),
 'bnq': ("Bureau de normalisation du Québec. (2022). <em>CAN/BNQ 1784-000/2022 Canadian Hydrogen Installation Code</em>.", "https://www.csagroup.org/store/product/CAN-BNQ%201784-000-2022"),
 'jrc': ("Giannissi, S. G., Shentsov, V., Melideo, D., Cariteau, B., Baraldi, D., Venetsanos, A. G., &amp; Molkov, V. (2015). CFD benchmark on hydrogen release and dispersion in confined, naturally ventilated space with one vent. <em>International Journal of Hydrogen Energy, 40</em>(5), 2415–2429.", "https://publications.jrc.ec.europa.eu/repository/handle/JRC90767"),
 'ghat': ("Ghatauray, T. S., Ingram, J. M., &amp; Holborn, P. G. (2016). An experimental and CFD study into the dispersion of buoyant gas using passive venting in a small fuel cell enclosure. In <em>Hazards 26</em>, IChemE Symposium Series No. 161.", "https://www.icheme.org/media/11765/hazards-26-paper-28-an-experimental-and-cfd-study-into-the-dispersion-of-buoyant-gas-using-passive-venting-in-a-small-fuel-cell-enclosure.pdf"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'cfdtrust': ("Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).", I + "can-you-trust-cfd-checking-it-against-hand-calculations"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
 'i34': ("Lee, Q. F. (2026). Cavitation in a globe valve: CFD against the recovery-factor method. <em>Chmltech Online Journal, 106</em>(34).", I + "cavitation-in-a-globe-valve-cfd-against-the-recovery-factor-method"),
}
ABSTRACT = fill("Small hydrogen systems often sit in enclosures purged by two passive vents, one low and one high. Can a leak build up to 4% by volume, the lower flammable limit? This paper compares a published ventilation formula and computational fluid dynamics (CFD) with measured helium releases in a 2 m³ enclosure. The formula assumes the leak is at the floor. Applied that way it gave <<fl>>% for a release of 210 NL/min at every height, while the measurements rose from <<e27>>% with the leak at 0.27 m to <<e138>>% at 1.38 m and about <<e197>>% just under the ceiling. Measuring the plume from the leak brought the formula within <<hlo>> to <<hhi>> of <<nhi>> measured peaks, for leaks up to 1.68 m. The CFD, run in OpenFOAM, was within <<clo>> to <<chi>> of <<ncfd>> peaks and far too low for the release near the ceiling. The corrected formula was about as accurate and takes a minute. For hydrogen, the leak that brings the upper layer to 4% is about <<arat>> times smaller at 1.38 m than at the floor. Every credible leak needs its own check, with its own rate and height, and neither method should be used to clear a leak near the ceiling.")
BODY = fill(r"""
## Introduction

Hydrogen equipment is often housed. A purifier, a compressor, a fuel cell or a set of storage vessels sits in a cabinet or a container, and small leaks at fittings and seals are a normal part of the hazard review. Hydrogen is flammable in air from about 4% to 75% by volume [@amino]. Many enclosures rely on passive ventilation: an opening near the floor, an opening near the roof, and the buoyancy of the gas itself to drive the flow.

Whether two openings are enough is a calculation, and there are two common ways to do it. The first is a ventilation formula from the theory of natural ventilation [@linden90] [@linden99], which fits on half a page. The second is computational fluid dynamics (CFD). Safety is where people most want to trust CFD, because the picture it gives is so complete. It is also where a wrong answer costs the most.

This paper puts both to the test on published measurements and asks three questions. How well does each predict the highest concentration? How much does the position of the leak matter, next to its rate and the size of the vents? And what can a process engineer at a small company safely do with the answer? The approach follows the earlier papers in this series, which check a method against a known result before using it [@cfdtrust] [@i34].

This paper is not a safety assessment of any installation. The applicable code, which in Canada includes the Canadian Hydrogen Installation Code [@bnq], and a competent hazard review come first.

## The Hand Method

### 2.1 The two-vent formula

A steady leak of light gas rises as a plume and draws in air as it goes. When it reaches the roof it spreads into a layer. The layer is lighter than the air outside, so it flows out of the top vent and draws fresh air in at the bottom. In the steady state the enclosure has two layers: clean air below, and an even mixture above, with an interface at height h (Figure 1, panel a).

For a leak of volume flow Q₀, the volume fraction X of gas in the upper layer follows from how much air the plume has drawn in by the time it reaches the interface:

TEX X = \frac{1}{C}\left(\frac{Q_0^2}{g'_0}\right)^{1/3} \zeta^{-5/3}, \qquad C = \frac{6\alpha}{5}\left(\frac{9\alpha}{10}\right)^{1/3}\pi^{2/3}

Here ζ is the height the plume rises before it reaches the interface, g′₀ is the gravity reduced by the density difference between gas and air, and α is the entrainment constant of plume theory [@mtt]. The interface settles where the flow the plume delivers equals the flow the vents can pass:

TEX \frac{S^{*2}}{H-h} = C^3\,\zeta^5, \qquad S^* = \frac{\sqrt{C_d}\,S_t S_b}{\sqrt{\tfrac{1}{2}\left(S_t^2+S_b^2\right)}}

with H the enclosure height, S_t and S_b the top and bottom vent areas, and C_d the coefficient as the experimenters define it. It enters under a square root, so their value of 0.5 corresponds to 0.71 in the usual definition of a discharge coefficient, where flow is proportional to the coefficient itself. Do not put a handbook value of 0.6 into Eq. (2) without squaring it. The leak rate does not appear in Eq. (2). A larger leak makes the layer richer, by Eq. (1), but does not make it deeper.

### 2.2 The assumption about height

In its standard form the formula puts the leak at the floor, so that ζ = h. Real leaks are where the fittings are. If the leak is at height h_s, the plume rises only from there to the interface, and Eq. (3) is the natural correction:

TEX \zeta = h - h_s

This is a small change to the algebra and a large change to the answer, because the concentration depends on ζ to the power −5/3 and the interface moves up by less than the leak does. The authors of the experiments used here noted that the standard form is not conservative for a raised leak, and fitted a more detailed model [@houssin] based on the work of Woods and co-workers [@woods]. Equation (3) is not a new idea; it is a simpler form of the same correction. It has no fitted constant, and it is tested below exactly as written.

It also has a weakness. For a high leak the calculated interface lies above the lower edge of the top vent, which the theory does not allow for: at 1.38 m it is at <<hz138>> m, and the vent starts at 1.91 m. The interface height is then not a real one, and the agreement shown below is empirical. It holds for this enclosure and may not carry over to another.

The constants are those the experimenters used: α = 0.1 and C_d = 0.5 for both vents. With them, the standard form gives <<fl>>% at 210 NL/min, the same as the value plotted in their paper, which confirms that the formula is coded here as they applied it.

## The Measurements

Houssin-Agbomson and co-workers released helium, a safe stand-in for hydrogen, into an enclosure 0.96 m square and 2.10 m high [@houssin]. Two vents 900 mm wide sat on the same wall, one at the floor and one at the ceiling. The bottom vent was 190 mm high; the top vent was 190 mm or 45 mm. The gas came upward from a 27.2 mm tube on the centre line, with its outlet between 0.27 and 1.97 m above the floor, at 1 to 210 NL/min. Twenty-one sensors on poles recorded the concentration after it had settled, with a stated accuracy of about 0.1% helium.

The paper gives its results as charts, not tables. The values used here were read from those charts, with a reading error of about 0.1% helium for the lowest release height and about 0.5% for the others at high leak rates. Releases below 5 NL/min were left out because the reading error is too large a part of them. Each value is the mean of the two sensor poles. The highest concentration on the poles, away from the plume, is called the peak below.

FIG fig1-height || (a) The test enclosure, with the two layers assumed by the hand method. (b) Peak helium concentration for one leak rate, 210 NL/min, released at different heights: measured, by the standard formula, by the formula measured from the leak, and by CFD. || Panel (a): a tall box with a low and a high opening on its right side, a plume rising from a short tube and a shaded layer above a dashed interface. Panel (b): measured points rise steeply with leak height; a flat grey line for the standard formula stays far below them; a blue curve for the corrected formula follows them; open circles for CFD follow them except at the highest leak. ||

## The CFD Model

The flow was solved in three dimensions with the rhoReactingBuoyantFoam solver of OpenFOAM v1912 [@openfoam], as a mixture of light gas and air with reactions switched off. The k–ε turbulence model with a buoyancy term was the base choice. Half the enclosure was modelled, with a symmetry plane through the leak, together with a block of outside air in front of the vents so that the flow through them was not forced. The leak was a square opening of the same area as the tube.

The base mesh has <<cells>> cells: 8 mm by 12 mm at the leak, growing to about 45 mm near the walls, and 30 to 45 mm in height. The steady state was reached by local time stepping, in which each cell advances at its own rate. The peak at the sensors settles slowly, because the upper layer fills long after the plume has formed, so it was recorded every 500 iterations and each run was continued to iteration <<t1>>. Results are averages of the solutions from iteration <<t0>> onward. Over that window the peak still varied by up to 4% of its value for base-model runs of 35 NL/min or more, up to 7% for the runs with another mesh or k–ε setting, and about 20% without a turbulence model. At 10 NL/min it varied by up to 6% and was still rising slowly, so those values are likely to be a little low. A run took about <<cpu>> minutes on one processor core.

As a second check, the gas leaving through the vents was compared with the gas released. The plume wanders, so single solutions gave ratios from <<b1>> to <<b2>>; averaged over the window they were within <<balq>> of 1 for leaks of 35 NL/min or more and within <<balh>> at 10 NL/min.

## Results Against the Measurements

### 5.1 Release height

Figure 1 (panel b) shows the main result. The leak rate, the vents and the gas are the same for every point; only the height of the leak changes. The measured peak rises from <<e27>>% at 0.27 m to <<e138>>% at 1.38 m and about <<e197>>% at 1.97 m, close to the ceiling. The standard formula gives <<fl>>% for all of them.

At 1.38 m the standard formula is more than a factor of three below the measurement, which is the unsafe direction. Measured from the leak, by Eq. (3), the same formula gives <<h138>>%, an error of <<hh138>>.

The leak rate matters as well, and over a wider range: at 0.27 m the measured peak rises from 0.6% at 5 NL/min to <<e27>>% at 210 NL/min. A large low leak can be worse than a small high one. Height is the part that the standard formula leaves out.

Table 1 gives the cases that were also solved by CFD, and Figure 3 shows the measured cases from 5 NL/min upward. For the <<nhi>> peaks with the leak at 1.68 m or lower, the corrected formula was within <<hlo>> to <<hhi>>. At 1.88 m, just below the edge of the top vent, it fails: it gives 100% against a measured <<e188>>%. The standard formula was up to <<flo>> low over the same cases, and <<uplo>> to <<uphi>> low for leaks above 1 m.

TABLE Peak helium concentration, vol%: measured, by the formula and by CFD (base model). Differences from the measurement in brackets.
| Leak height (m) | Top vent (mm) | Leak (NL/min) | Measured | Formula, leak at floor | Formula, from the leak | CFD |
<<vrows>>

### 5.2 How the CFD did

With the leak at 1.58 m or lower, the CFD peaks were within <<clo>> to <<chi>> of the measurements. It found the two-layer structure without being told to, and it placed the interface at <<zc>> m for the 210 NL/min release at 0.27 m, where the measured concentration climbs between about 1.3 and 1.6 m (Figure 2). The corrected formula puts it at <<zh>> m.

The errors have a pattern. For the low release the CFD is too high, by <<c27e>> at 210 NL/min and <<c70e>> at 70 NL/min: the solved plume draws in too little air. For the release at 1.38 m it is too low, by <<c138e>> at 210 NL/min. The sign is not a rule to rely on: at 10 NL/min and 1.38 m the hydrogen peak solved was <<t10>>%, above the <<t10e>>% measured with helium.

FIG fig3-profiles || Helium concentration against height for a release at 0.27 m, solved and measured: (a) 210 NL/min; (b) 70 NL/min. Solved lines are the average of the two sensor-pole positions. || Two charts of concentration against height. In both, the solved lines are near zero in the lower part, jump at an interface between 1.2 and 1.4 metres and are nearly constant above it. The dashed line without a turbulence model instead climbs gradually to the roof. Measured squares show the same shape with the jump slightly higher. ||

For the release 130 mm below the ceiling the CFD failed. The sensors read about <<e197>>%, and the solved peak at the sensor positions was <<w>>%. In the experiment the rich gas was confined to a film a few centimetres thick under the ceiling: 50 mm lower, the sensors read about 5%. The mesh is 30 to 45 mm tall there, so it cannot hold such a film and mixes it away. The solved field did reach <<wmax>>% closer to the plume, so the hazard was visible, but the number was wrong by a wide margin. The corrected formula fails too, by going to 100%: once the plume has almost no height left, Eq. (1) no longer applies.

FIG fig4-parity || Calculated against measured peak helium concentration for the measured releases of 5 NL/min or more. The band is ±25%. The corrected formula is not shown for the releases at 1.88 and 1.97 m, where it does not apply. || A chart with equal axes. Grey triangles for the standard formula lie far below the diagonal at high concentrations; blue triangles for the corrected formula lie inside or near the band; orange circles for CFD lie inside or near the band, except one far below it. ||

### 5.3 How much the CFD depends on its settings

Table 2 changes one setting at a time. Changing the mesh, or dropping the buoyancy term from the turbulence model, moved the peak by <<slo>> to <<shi>>. That spread is smaller than the largest errors against the measurements, which reach <<chi>>. A study of mesh and settings would have given false comfort here.

Leaving out the turbulence model altogether was a different matter. The peak rose to <<lam>>%, <<lk>> times the measurement. A plume on a mesh this coarse needs a model for the mixing it cannot resolve; without one it reaches the roof far too rich. The picture still looked convincing.

Other groups report mixed results too. In a benchmark of three codes on a one-vent enclosure, agreement was generally good except in the lower part of the enclosure for the smallest vent [@jrc]. In a smaller cabinet, a commercial code gave concentrations below the measurements [@ghat].

TABLE CFD settings changed one at a time: peak helium concentration, vol%.
| Setting | Leak height (m) | Leak (NL/min) | Cells | CFD peak | Change from base | Measured |
<<srows>>

Mesh refinement deserves a warning of its own. In earlier papers a finer mesh moved the answer steadily toward a limit [@i31]. A plume that starts from a small hole and mixes at every scale behaves less tidily, and a mesh study does not remove the error that comes from the turbulence model.

## What It Means for Hydrogen

### 6.1 Helium and hydrogen

By Eq. (1), hydrogen gives a concentration <<hyhand>> lower than helium at the same volume flow, because it is slightly more buoyant. The CFD agrees: in the four pairs solved, the hydrogen peak was between 5% below and 1% above the helium peak. Helium results can be read as hydrogen results for this purpose. They say nothing about ignition or flame.

### 6.2 The same leak at three heights

Figure 4 shows a hydrogen leak of 70 NL/min, about 6 g/min, in the test enclosure, solved at three heights. Both vents are open, and air moves through the enclosure at <<air27>> litres per second with the low leak.

FIG fig2-fields || Hydrogen concentration on the plane through the leak, for 70 NL/min released at three heights (CFD, base model). The dashed line is 1% and the solid line 4%. || Three sections through the enclosure on a logarithmic colour scale. With the low leak a deep orange layer fills about the upper 40 per cent. With the leak at mid-height a thinner, darker layer lies under the roof and leaves through the top vent. With the leak near the ceiling a dark thin film spreads under the roof. ||

The low plume does not rise straight. Air entering through the bottom vent pushes it toward the back wall, which the formula ignores.

At the sensor positions the layer peaks at <<hx27>>% with the leak at 0.27 m, and at 1.38 m at <<hx138>>%. Near the ceiling the solved field away from the plume reaches <<hx197>>%, and Section 5.2 shows that this is likely to be too low. The average over the whole enclosure moves the other way: <<m27>>% for the low leak and <<m138>>% for the high one. A high leak makes a small, rich layer, and a low leak a large, weaker one. Weaker does not mean safe. At this leak rate the solved layer from the low leak is itself above 4%, and the volume above 4%, plume included, was <<v27>> litres against <<v138>> litres for the high one. Lowering a leak helps only if the layer then falls below the limit.

An enclosure average therefore hides the hazard. The same holds for a rule based on air flow. The US hydrogen code NFPA 2, as quoted by a safety consultancy, calls for a ventilation rate of at least 0.0051 m³/s per square metre of floor [@wha], or <<code>> litres per second here. The natural flow with the low leak in Figure 4 is about seven times that, and the layer still passes 4%.

### 6.3 The leak that fills the layer to a given level

Many codes and standards ask that ventilation dilute a leak to 25% of the lower flammable limit, which is 1% hydrogen [@wha]. Table 3 turns Eqs. (1) to (3) into leak rates for the test enclosure. The calculated concentration was first multiplied by a design factor of <<SF>>. The largest underprediction seen was a factor of <<under>>, and the reading error of the charts could raise that to about 1.4. Figure 5 shows the same rates against leak height.

These are hazard thresholds, not allowances. The gas leaves the fitting as pure hydrogen, so there is always a flammable zone around the leak and in the plume, however lean the layer is. Ignition sources and the classification of the area have to be dealt with separately.

TABLE Hydrogen leak, NL/min, that brings the upper layer to 1% and 4% in the 2 m³ enclosure, by the corrected formula with a factor of <<SF>> on concentration. Bottom vent 190 × 900 mm. An asterisk marks a combination of height and vent with no measurements over a range of leak rates. Values below 5 NL/min lie outside the range of the comparison in Section 5.
| Leak height | Top vent 190 mm: 1% | Top vent 190 mm: 4% | Top vent 45 mm: 1% | Top vent 45 mm: 4% |
<<allow>>

With the leak at the floor, the layer reaches 4% at about <<a4lo>> NL/min. With the leak at 1.38 m it takes about <<a4hi>>, some <<arat>> times less. For the 1% level the figures are <<a1lo>> and <<a1hi>> NL/min. Between the floor and 1.38 m, leak height changes the answer more than cutting the top vent to a quarter of its size does. The CFD, taken at face value, reaches 4% at about <<cq4>> NL/min with the leak at 0.27 m, close to the <<a427>> of Table 3, while the formula without the design factor gives <<a427n>>. That is one more reason to keep the factor.

FIG fig5-design || Hydrogen leak that brings the upper layer to 1% and to 4% against the height of the leak, by the corrected formula with a factor of <<SF>> on concentration, for leaks up to 1.68 m: (a) top vent 190 mm high, with CFD results, without the factor, interpolated between the solved leak rates; (b) top vent 45 mm high. Dotted lines are the same formula with the leak at the floor. || Two charts on a logarithmic scale. The leak that reaches each level falls steadily as the leak moves up, by a factor of about 22 with the larger vent and 10 with the smaller one between the floor and 1.68 metres. Dotted horizontal lines for the standard formula stay at the floor value. ||

### 6.4 A worked example

Take a hydrogen leak of 20 NL/min, about 1.8 g/min, at a fitting 1.2 m above the floor of the same enclosure, with both vents 190 mm high.

- Equation (2), with Eq. (3), gives <<wz>> m, so the plume rises <<wzeta>> m from the leak. This is above the edge of the vent, so read it as a step in the calculation and not as a real interface.
- Equation (1) gives <<wx>>% hydrogen in the layer, and the vents pass <<wq>> litres of mixture per second.
- With the factor of <<SF>>, the value to compare with the limit is <<wm>>%.
- The standard formula, with the leak at the floor, gives <<wfl>>%.

The two versions lead to different decisions. By the standard formula the enclosure is close to the 1% target. By the corrected one, with its margin, it is at the lower flammable limit itself.

Larger vents are a weak remedy for a high leak. By the formula, which has not been tested for vents this large, openings 600 mm high, top and bottom, would still leave the margined value at <<wall>>%, because the plume from 1.2 m has little height in which to mix however large the openings are. Moving the fitting down to 0.3 m brings it to <<wlow>>% with the vents unchanged, which is better but still almost twice the 1% target. Reducing the credible leak to <<wq5>> NL/min, with a better joint or a flow restrictor, meets the 1% target where it is. The order of effort follows from the numbers: first remove the leak, limit it, lower it, and only then enlarge the vents.

## Practical Guidance

- **Check every credible leak, with its own rate and height.** List the fittings, seals and valves that could leak. Relief and vent discharges should be piped outside, not into the enclosure. The design case is the one with the highest calculated concentration, which may be a small high leak or a large low one.
- **Use the corrected formula first, as a screen.** It needs a spreadsheet, not a cluster. Multiply the concentration by at least <<SF>>. A leak that fails needs action. A leak that passes is not cleared by this formula alone: the factor comes from one empty 2 m³ enclosure with slow, upward leaks. For another size or vent layout, equipment inside, or a high-pressure leak, get test data or a competent review.
- **Do not clear a leak near the ceiling by calculation.** Here that means any leak above 1.68 m, whichever top vent is fitted. Such leaks gave the highest concentrations measured, and neither method handled them. A vent at the ceiling is not enough: the test enclosure had one, and a leak at 1.97 m still gave about <<e197>>%. Move the fitting out of the roof space, or provide mechanical extraction designed and proven for that leak.
- **Put the top vent at the very top.** The layer forms above the interface, and any roof space above the vent holds gas.
- **Do not judge by the average.** Place detectors where the layer is, under the roof and away from the inlet. Detection should shut off the hydrogen supply, not only sound an alarm.
- **Use CFD where the formula does not apply.** That means crowded enclosures, vents on different faces, wind, several leaks, or a sideways jet. Validate the set-up on a case with measurements first, and report it with an error band of at least ±40%.

CALLOUT A leak between 1.07 and 1.68 m above the floor gave two to six times the concentration of the standard floor-level formula, and one just under the ceiling ten times. Measure the plume from the leak.

## Limits

- **One enclosure.** The measurements are from a single empty box with both vents on one wall. Equation (3) has been tested only there. Equipment inside an enclosure breaks up the plume and can trap gas.
- **Leaks up to 1.68 m.** The formula was tested up to that height, 230 mm below the 190 mm top vent, and fails above it. With the smaller top vent, peak concentrations were available only at 1.58 and 1.68 m.
- **Vertical, low-speed leaks.** The gas left a 27.2 mm tube at 6.5 m/s or less. A leak from a high-pressure system is a jet, often sideways, and mixes differently.
- **No wind and no heat.** Wind on the vents can help or reverse the flow. Warm equipment adds its own buoyancy.
- **Digitized data.** The measured values were read from charts, and the reading error adds to the measurement error, most of all for the smallest concentrations.
- **Steady state only.** The time to build up, and what happens after the leak stops, were not studied. A detector that must trip before the layer forms needs that time as well.
- **Simple turbulence modelling.** At the smallest leaks the plume starts out laminar, and the k–ε model does not describe that. The mixing of gas and air uses one turbulent mixing ratio for all species and the same molecular diffusion as momentum, which understates the diffusion of hydrogen in still layers.

## Conclusions

- Release height matters at least as much as the size of the top vent. By the formula, moving the leak from the floor to 1.38 m cuts the leak that reaches 4% about <<arat>> times; cutting the top vent from 190 to 45 mm cuts it about 2.4 times for a leak at the floor. For the same leak and vents, the measured peak rose from <<e27>>% to <<e138>>% as the leak moved from 0.27 to 1.38 m.
- The standard two-vent formula, which places the leak at the floor, was <<uplo>> to <<uphi>> low for leaks above 1 m. Measuring the plume from the leak brought it within <<hlo>> to <<hhi>> for leaks up to 1.68 m, with no fitted constant.
- CFD on a small computer was within <<clo>> to <<chi>> for leaks up to 1.58 m. It was no more accurate than the corrected formula, and it failed for a leak just under the ceiling.
- The practical order is: screen every credible leak with the corrected formula and a margin, move or extract any leak near the top vent, and use validated CFD only for what the formula cannot describe.
- A low layer concentration does not make a leak safe. There is always a flammable zone at the leak itself.

## Data and Code

The digitized measurements, the hand formula as a short Python script, all case files, the run and post-processing scripts and the results behind every figure and table are in the model package.
""")
DOWNLOADS = [dict(file="chmltech-hydrogen-leak-cfd-model.zip", label="Model package", note="Hand formula and digitized measurements (Python 3), case set-up for OpenFOAM v1912, run and post-processing scripts, each case's results and trimmed logs, with README")]
_SYM = {"g′₀": r"\(g'_0\)", "Q₀": r"\(Q_0\)", "S_t": r"\(S_t\)", "S_b": r"\(S_b\)", "C_d": r"\(C_d\)", "h_s": r"\(h_s\)", "ζ = h.": r"\(\zeta = h\)."}
BODY = "\n".join(l if l.startswith(("TEX ", "FIG ")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
