"""Chmltech Online Journal, Vol. 106, Issue 59 (provisional): Gas Holdup in a Bubble Column (published Dec 23 2026).
Numbers come from content/journal/proc/models/bubblecol/results.json (summarise.py) and hand.py; <<name>> placeholders are filled by V."""
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "bubblecol")
R = json.load(open(os.path.join(MOD, "results.json"))); C, X = R["cases"], {float(k): v for k, v in R["exp"].items()}; COR = R["corr"]; DR = R["driftless"]
PUBLISHED = "2026-12-23"
SLUG = "gas-holdup-in-a-bubble-column-how-far-to-trust-two-phase-cfd"
LIVE = {"fig3-fields": "bbl59"}
DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=1): return f"{x:,.{d}f}"
def p1(x, d=1): return f"{100 * x:.{d}f}%"
def sg(x, d=0): return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"
ok = {k: o for k, o in C.items() if not o.get("overflow")}
base = {o["U"]: o for k, o in ok.items() if o["n"] == 4 and o["lev"] == .75 and o["d"] == .0065 and not o["td"]}
e4 = [o["err"] for o in base.values()]; B = C["n4_U16"]
cerr = {n: [v / X[float(u)] - 1 for u, v in d.items()] for n, d in COR.items()}
allc = [x for v in cerr.values() for x in v]; low = [v[0] for v in cerr.values()]
def h(k): return p1(C[k]["holdup"]) if k in ok else "n/a"
def rel(k, b="n4_U16"): return sg(C[k]["holdup"] / C[b]["holdup"] - 1) if k in ok else "n/a"
vt = R["vt"]["0.0065"]; Umax = 2 / 3 * math.sqrt(1 / 3) * vt
V0 = lambda U, D=.4: 1.35 * U ** .16 * D ** .4
V = dict(clo=sg(min(allc)), chi=sg(max(allc)), llo=sg(min(low)), lhi=sg(max(low)), hlo=sg(min(e4)), hhi=sg(max(e4)), relo=sg(min(cerr["Reilly et al. (1986)"])), rehi=sg(max(cerr["Reilly et al. (1986)"])), m03=p1(X[.03]), m09=p1(X[.09]), m16=p1(X[.16]), m35=p1(X[.35]),
    n0a=h("n0_U03"), n0ae=sg(C["n0_U03"]["err"]), n0b=h("n0_U09"), n0be=sg(C["n0_U09"]["err"]), n0r=f(C["n0_U09"]["holdup"] / X[.09], 1), n2=h("n2_U16"), n2e=sg(C["n2_U16"]["err"]), n4=h("n4_U16"), n4e=sg(B["err"]), liq=p1(1 - C["n0_U16"]["liquid_end"], 0), liq35=p1(1 - C["n0_U35"]["liquid_end"], 0),
    vt=f(vt, 3), Umax=f(Umax, 2), s03=p1(DR["4"]["0.03"]), c03=h("n4_U03"), s16=p1(DR["4"]["0.16"]), s0_03=p1(DR["0"]["0.03"]), s35=p1(DR["4"]["0.35"]),
    d5=h("n4_U16_d5"), d5e=rel("n4_U16_d5"), d8=h("n4_U16_d8"), d8e=rel("n4_U16_d8"), l5=rel("n0_U03_d5", "n0_U03"), l8=rel("n0_U03_d8", "n0_U03"), fe=rel("n4_U16_f"), fh=h("n4_U16_f"), fc=f"{C.get('n4_U16_f', B)['cells']:,}", fdx=f(C.get("n4_U16_f", B)["dx"] * 1e3, 0), dx=f(B["dx"] * 1e3, 0), cells=f"{B['cells']:,}", cpu=f(B["cpu"] / 60, 0),
    u16=f(B["u_max"], 2), v16=f(V0(.16), 2), u16e=sg(B["u_max"] / V0(.16) - 1), drift=f(100 * max(max(o["blocks"]) - min(o["blocks"]) for o in base.values()), 1), n0dr=f(100 * (C["n0_U09"]["blocks"][-1] - C["n0_U09"]["blocks"][0]), 0), mb=p1(max(abs(o["liquid"] - 1) for o in ok.values()), 1))
lev = lambda e, h0=1.6: h0 / (1 - e)
_c16 = [COR[n]["0.16"] for n in COR]; _c35 = [COR[n]["0.35"] for n in COR]
V.update(Lm=f(lev(X[.16]), 2), Lr=f(lev(X[.16]) - 1.6, 2), Lc0=f(lev(min(_c16)), 2), Lc1=f(lev(max(_c16)), 2), Le=f(1e3 * (lev(X[.16]) - lev(min(_c16))), 0), Lm35=f(lev(X[.35]), 2), Lc35=f(lev(min(_c35)), 2), Le35=f(1e3 * (lev(X[.35]) - lev(min(_c35))), 0), P1=f(lev(X[.35], 4), 1), P2=f(lev(min(_c35), 4), 1))
SRC = {.03: .126, .06: .173, .09: .189, .16: .241, .25: .296, .35: .341}      # CFD of Gemello et al. (2018), Table 2, 40,000 cells
fine = {o["U"]: o for k, o in ok.items() if o["n"] == 4 and o["lev"] == 1 and o["d"] == .0065 and not o["td"]}; ef = [o["err"] for o in fine.values()]; mae = lambda e: f"{100 * sum(map(abs, e)) / len(e):.0f}%"
dm = [fine[u]["holdup"] / base[u]["holdup"] - 1 for u in fine]; both = [u for u in fine]
V.update(flo=sg(min(ef)), fhi=sg(max(ef)), fmae=mae(ef), cmaef=mae([base[u]["err"] for u in both]), maec=mae(e4), maer=mae(cerr["Reilly et al. (1986)"]), maeo=f"{min(100*sum(map(abs,v))/6 for n,v in cerr.items() if 'Reilly' not in n):.0f}% to {max(100*sum(map(abs,v))/6 for n,v in cerr.items() if 'Reilly' not in n):.0f}%", maes10=mae([v / X[u] - 1 for u, v in zip(X, (.121, .169, .220, .248, .268, .299))]), ax03f=f(C["n4_U03_f"]["u_r"][0], 2), ax16f=f(C["n4_U16_f"]["u_r"][0], 2), maes=mae([SRC[u] / X[u] - 1 for u in X]), nf={2: "two", 3: "three", 4: "four", 5: "five"}.get(len(fine), str(len(fine))), dmlo=sg(min(dm)), dmhi=sg(max(dm)),
    ax16=f(B["u_r"][0], 2), ax16e=sg(B["u_r"][0] / .79 - 1).strip("+−"), ax03=f(C["n4_U03"]["u_r"][0], 2), ax35=f(C["n4_U35"]["u_r"][0], 2), tdt="17", n0lo=p1(C["n0_U09"]["blocks"][0], 0), n0hi=p1(C["n0_U09"]["blocks"][-1], 0))
V["fa"] = V["fe"].strip("−+"); V["cl1"], V["cl2"] = V["clo"].strip("−"), V["chi"].strip("−")
V["crow"] = "\n".join("| " + f"{u:.2f}" + f" | {p1(X[u])} | " + " | ".join(p1(COR[n][str(u)]) for n in COR) + " |" for u in X)
def cell(n, u):
    k = f"n{n}_U{round(u * 100):02d}"
    return ("overflows" if C[k].get("overflow") else f"{p1(C[k]['holdup'])} ({sg(C[k]['err'])})") if k in C else "–"
V["hrow"] = "\n".join(f"| {u:.2f} | {p1(X[u])} | {cell(0, u)} | {cell(2, u)} | {cell(4, u)} | {p1(fine[u]['holdup']) + ' (' + sg(fine[u]['err']) + ')' if u in fine else '–'} | {p1(DR['4'][str(u)])} | {p1(SRC[u])} |" for u in X)
S = [("n4_U16", "Base: n = 4, 6.5 mm bubbles", "n4_U16"), ("n2_U16", "Crowding exponent n = 2", "n4_U16"), ("n4_U16_d5", "5 mm bubbles", "n4_U16"), ("n4_U16_d8", "8 mm bubbles", "n4_U16"), ("n4_U16_f", "Finer mesh", "n4_U16")]
V["srow"] = "\n".join(f"| {l} | {C[k]['cells']:,} | {h(k)} | {'–' if k == b else rel(k, b).replace('−0%', '0%')} | {sg(C[k]['err'])} |" for k, l, b in S if k in ok)
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=59, title="Gas Holdup in a Bubble Column: How Far to Trust Two-Phase CFD", short_title="Bubble Columns: How Far to Trust Two-Phase CFD", meta="Two-phase CFD of a 0.4 m bubble column against measured gas holdup and four correlations: one drag setting moves the answer more than everything else.",
    keywords=["bubble column", "gas holdup", "sparged reactor", "Euler-Euler model", "drag law", "swarm correction", "scale-up", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'gemello': ("Gemello, L., Cappello, V., Augier, F., Marchisio, D., &amp; Plais, C. (2018). CFD-based scale-up of hydrodynamics and mixing in bubble columns. <em>Chemical Engineering Research and Design, 136</em>, 846–858.", "https://doi.org/10.1016/j.cherd.2018.06.026"),
 'besagni': ("Besagni, G., Inzoli, F., &amp; Ziegenhein, T. (2018). Two-phase bubble columns: A comprehensive review. <em>ChemEngineering, 2</em>(2), 13.", "https://doi.org/10.3390/chemengineering2020013"),
 'hughmark': ("Hughmark, G. A. (1967). Holdup and mass transfer in bubble columns. <em>Industrial &amp; Engineering Chemistry Process Design and Development, 6</em>(2), 218–220.", "https://doi.org/10.1021/i260022a011"),
 'akita': ("Akita, K., &amp; Yoshida, F. (1973). Gas holdup and volumetric mass transfer coefficient in bubble columns: Effects of liquid properties. <em>Industrial &amp; Engineering Chemistry Process Design and Development, 12</em>(1), 76–80.", "https://doi.org/10.1021/i260045a015"),
 'hikita': ("Hikita, H., Asai, S., Tanigawa, K., Segawa, K., &amp; Kitao, M. (1980). Gas hold-up in bubble columns. <em>The Chemical Engineering Journal, 20</em>(1), 59–67.", "https://doi.org/10.1016/0300-9467(80)85006-4"),
 'reilly': ("Reilly, I. G., Scott, D. S., de Bruijn, T., Jain, A., &amp; Piskorz, J. (1986). A correlation for gas holdup in turbulent coalescing bubble columns. <em>The Canadian Journal of Chemical Engineering, 64</em>(5), 705–717.", "https://doi.org/10.1002/cjce.5450640501"),
 'tomiyama': ("Tomiyama, A., Kataoka, I., Zun, I., &amp; Sakaguchi, T. (1998). Drag coefficients of single bubbles under normal and micro gravity conditions. <em>JSME International Journal Series B, 41</em>(2), 472–479.", "https://doi.org/10.1299/jsmeb.41.472"),
 'simonnet': ("Simonnet, M., Gentric, C., Olmos, E., &amp; Midoux, N. (2008). CFD simulation of the flow field in a bubble column reactor: Importance of the drag force formulation to describe regime transitions. <em>Chemical Engineering and Processing: Process Intensification, 47</em>(9–10), 1726–1737.", "https://doi.org/10.1016/j.cep.2007.08.015"),
 'abbeele': ("Vanden Abbeele, B. (2023). <em>Scale-independent CFD modeling of gas holdup and liquid velocity in bubble columns</em> [Master’s thesis, Delft University of Technology].", "https://repository.tudelft.nl/file/File_def5a4ec-9901-40ee-8a6d-eaf2476b7e31?preview=1"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'i24': ("Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).", I + "cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
}
ABSTRACT = fill("Gas holdup, the share of a bubble column filled with gas, sets the liquid level and much of the mass transfer. How far can simple two-phase computational fluid dynamics (CFD) be trusted to predict it? A column 0.4 m in diameter holding 1.6 m of water was solved in OpenFOAM at gas velocities from 0.03 to 0.35 m/s and compared with published measurements. Four correlations were all too low, by <<cl2>> to <<cl1>>. The CFD answer depended mainly on the drag on crowded bubbles. With the drag of a single bubble the holdup was close at 0.03 m/s, at least twice the measured value at 0.09 m/s, and the column overflowed from 0.16 m/s, as others have found. A one-line force balance explains why: this drag allows no steady holdup above about <<Umax>> m/s. With a simple correction the mean error was <<maec>>, against <<maer>> for the best correlation and <<maes>> for a published CFD study with a better correction and a finer mesh. The mesh was coarse; refining it lowered the answer by up to <<fa>>. CFD holdup is only as good as a drag setting that must be calibrated.")
BODY = fill(r"""
## Introduction

Many reactors mix gas into liquid without an impeller. Hydrogenations, oxidations, fermentations and gas scrubbing all use columns in which gas enters through a sparger at the bottom and rises as bubbles. The design starts with one number, the gas holdup: the fraction of the bubbling mixture that is gas. It fixes how far the level rises when the gas is turned on, how much liquid the vessel really holds, and how much surface is available for mass transfer.

Holdup normally comes from a correlation. There are dozens, fitted to different columns, liquids and spargers [@besagni]. Computational fluid dynamics (CFD) promises something better: a calculation from physics, for the actual vessel. An earlier paper in this journal found CFD useful for a stirred reactor with liquid only [@i24]. Two phases are harder. The bubbles are far too many to draw, so the model treats gas and liquid as two fluids that share the same space, and everything that happens between a bubble and the liquid around it has to be supplied as a closure, a formula for a force.

The importance of the drag closure is known; the studies cited below have shown it. The aim here is practical: to measure, with free software and one deliberately simple closure, how much of the answer comes from the flow equations and how much from the closure. It compares the CFD with a published set of measurements, with four hand correlations, and with a one-line force balance that turns out to explain most of what the CFD does. Only a sparged column without an impeller is covered.

## The Column and the Measurements

The column is 0.4 m in diameter and holds 1.6 m of water at rest, with air blown through a perforated plate (Figure 1). Gemello and co-workers tabulated its measured holdup at six superficial gas velocities [@gemello]: from <<m03>> at 0.03 m/s to <<m35>> at 0.35 m/s. The plate has 92 holes of 2 mm. The measured mean bubble size was 5 to 8 mm, and those authors used 6.5 mm in their own simulations. The same value is used here. The data come from the earlier experimental programme of Raimundo, which they credit, and they put the experimental error at about 10%.

The superficial velocity U is the volume flow of gas divided by the cross-section of the empty column. The source does not state the pressure at which that volume is taken. Here it is the pressure at mid-height of the resting water, about 8% above atmospheric; taking it at the top or at the plate would move the holdup by about 4% of its value. The worked setting is a pilot column of this size in Vancouver, BC, open to the atmosphere at 20 °C.

FIG fig1-correlations || (a) The column, with the level measured at 0.16 m/s. (b) Gas holdup against superficial gas velocity by four correlations, with the measured values of Gemello et al. (2018). || Panel (a): a tall cylinder with arrows of air entering through its base, bubbles through the liquid, the resting level at 1.6 metres and a higher level with gas flowing. Panel (b): four rising curves that flatten with gas velocity, with measured squares on or above the highest of them. ||

## The Hand Methods

### 3.1 Correlations

Four well-known correlations were evaluated for air and water: Hughmark [@hughmark], Akita and Yoshida [@akita], Hikita and co-workers [@hikita], and Reilly and co-workers [@reilly]. The equations were taken from a recent review [@besagni]. Only the second includes the column diameter. Table 1 compares them with the measurements.

TABLE Gas holdup of the 0.4 m column: measured and by correlation.
| Gas velocity (m/s) | Measured | Hughmark | Akita and Yoshida | Hikita et al. | Reilly et al. |
<<crow>>

Every correlation is low at every point, by <<cl2>> to <<cl1>>. At 0.03 m/s the spread is widest, <<llo>> to <<lhi>>. There the bubbles rise separately, and holdup depends on the sparger and on surface-active traces in the water, which these correlations do not contain. Reilly's is the closest, at <<relo>> to <<rehi>>, with a mean error of <<maer>>, inside the experimental error at five of the six points. The means of the other three are <<maeo>>. A designer who does not have the measurements has no way of knowing that in advance.

### 3.2 A one-line force balance

A bubble in a crowd rises at the speed where buoyancy and drag balance. For the bubble sizes here the drag coefficient of a single bubble does not depend on its velocity [@tomiyama], and the rise velocity hardly changes with its size. A 6.5 mm bubble alone rises at v_t = <<vt>> m/s. In a crowd two things change. The mixture is lighter, so the buoyancy falls by a factor (1 − ε), where ε is the holdup. Bubbles also shelter each other, so the drag falls, here by a factor (1 − ε)ⁿ. If the liquid does not move on average, the bubbles pass through it at U/ε, and Eq. (1) gives the holdup:

TEX \frac{U}{\varepsilon} = v_t\,(1-\varepsilon)^{(1-n)/2}

With n = 0, the drag of a single bubble, the right-hand side falls as the holdup rises: the more gas there is, the slower it moves. The largest gas velocity for which Eq. (1) has a solution is then

TEX U_{\max} = \frac{2}{3\sqrt{3}}\,v_t \approx 0.385\,v_t

or about <<Umax>> m/s, from Eq. (2). Above it there is no steady holdup at all; gas arrives faster than it can leave and the column fills with foam. Real columns do not do this, so crowded bubbles behave as if they feel much less drag than single ones. Measurements and models of that effect exist [@simonnet], and Gemello's group found it essential [@gemello]. They also note that its physical meaning is not well understood; it may stand in for other forces.

### 3.3 What a holdup error does to the level

The simplest use of holdup is the liquid level. If no liquid leaves, a column with a resting level H₀ rises to the level given by Eq. (3):

TEX H = \frac{H_0}{1-\varepsilon}

At 0.16 m/s the measured holdup of <<m16>> puts the level of this column at <<Lm>> m, a rise of <<Lr>> m. The four correlations put it between <<Lc0>> and <<Lc1>> m. That is an error of <<Le>> mm at most, which a modest freeboard covers.

Equation (3) also shows why the error grows with the gas rate. At 0.35 m/s the measured level is <<Lm35>> m and the lowest correlation gives <<Lc35>> m, a difference of <<Le35>> mm. An error in holdup is multiplied as the holdup rises, because the level depends on the liquid fraction that is left. In a 6 m tall production vessel filled to 4 m, the same two holdups give levels of <<P1>> and <<P2>> m. The first is over the top.

## The CFD Model

### 4.1 Two fluids in one space

A column of this size holds hundreds of thousands of bubbles at a time. Following each one is out of reach of a small computer, so the two-fluid model averages over them. In every cell it stores a gas fraction, a gas velocity and a liquid velocity, and it solves a balance of mass and momentum for each phase. The averaging removes the bubbles themselves. What they do to the liquid has to be put back as forces, and each force is a formula with its own constants.

Drag is the largest of these forces by far, because it is what holds a rising bubble back. The formula used here was measured on single bubbles in still liquid [@tomiyama]. Inside a dense swarm the flow around each bubble is different: it rises partly in the wake of the one ahead, and it meets less resistance. A correction for this has to come from experiments on swarms.

### 4.2 Set-up

The two-fluid equations were solved in three dimensions and in time with the twoPhaseEulerFoam solver of OpenFOAM v1912 [@openfoam]. The gas is a single population of 6.5 mm bubbles. Drag follows the Tomiyama law [@tomiyama], multiplied by (1 − ε)ⁿ with the local holdup, for n = 0, 2 and 4. Exponents of 2 and 4 are common in the literature [@abbeele]. All three were tried, n = 4 came closest, and it was then run at every gas velocity. It was not refined further, but choosing it is a form of calibration. A constant exponent is cruder than the published correction, which leaves the drag nearly unchanged at low holdup and cuts it steeply above about 15% [@simonnet]. With n = 4 the drag has already fallen by a third at 10% holdup, which helps to explain low results at small gas velocities. Virtual mass was included, turbulence was modelled with a mixture k–ε model, and lift, wall and turbulent dispersion forces were left out. Gas entered evenly over the whole base.

The column was meshed as a stepped cylinder on a square grid with the correct cross-section, in cells of <<dx>> mm, <<cells>> cells in all, up to a height of 3.58 m. The stepped wall was a compromise: in our trials the solver diverged on smooth round meshes and ran without trouble once every cell was square to its neighbours. The energy equations were frozen because solving them made the start-up diverge; the column is isothermal, so little is lost.

Gemello and co-workers found that their results changed below about 40,000 cells, and this base mesh is coarser than that. The runs with n = 4 were therefore repeated with <<fc>> cells of <<fdx>> mm at the four lowest gas velocities. At 0.25 m/s the finer run failed after 14 s, also when restarted with a shorter time step, and 0.35 m/s was not attempted. That mesh is still coarser than 40,000 cells.

Each run covered 40 s of real time, and the results are averages over the last 20 s, read every 0.5 s. The time step was at most 0.01 s, or 0.003 s at 0.35 m/s, where the longer step crashed. Completed runs took from 10 minutes to about an hour on one processor core. In the runs that did not overflow the amount of liquid was within <<mb>> of its starting value on average and within 0.4% at the end. With n = 4 the holdup in four successive 5 s blocks differed by at most <<drift>> percentage points. The run with n = 0 at 0.09 m/s was still rising, by <<n0dr>> points over the averaging time, so its value is a lower limit. Holdup was found as in an experiment, from the gas below the froth level, taken where the mean gas fraction passes 60%. Moving that threshold between 50% and 90% moves the holdup by about one percentage point at 0.16 m/s.

## Results

### 5.1 One setting decides the answer

Table 2 and Figure 2 give the main result. With single-bubble drag, n = 0, the solved holdup is <<n0a>> at 0.03 m/s, 8% above the measurement. On that evidence the model would pass. At 0.09 m/s it is <<n0b>>, double the measured <<m09>>, and still rising. At 0.16 m/s the froth reached the top of the model and carried out <<liq>> of the liquid, and at 0.35 m/s <<liq35>>. This is consistent with the limit in Eq. (2). It also repeats what Gemello and co-workers reported for the same drag law on this column: acceptable only at 0.03 m/s, with liquid at the top of the domain by 0.16 m/s [@gemello].

TABLE Gas holdup in per cent: measured, solved by CFD (difference from the measurement in brackets), by Eq. (1) with n = 4, and by the published CFD of Gemello et al. (2018) with 40,000 cells. At n = 2 and 0.35 m/s the froth stood just below the top of the model.
| U (m/s) | Measured | n = 0 | n = 2 | n = 4 | n = 4, finer mesh | Eq. (1) | Published CFD |
<<hrow>>

With n = 4 the CFD is within <<hlo>> to <<hhi>> over the whole range, a mean error of <<maec>>. It is too low at small gas velocities and too high at large ones, so no single exponent fits every point. At 0.16 m/s, n = 2 gives <<n2>> and n = 4 gives <<n4>>, against a measured <<m16>>.

The last column shows a better closure on a finer mesh. Gemello and co-workers used the published correction with a floor on the drag at high holdup. Their mean error, worked out here from their table, was <<maes>> with 40,000 cells and <<maes10>> with 10,000 [@gemello]. The second figure is close to the <<maec>> found here with 9,520 cells, so part of the gap comes from the mesh and not from the drag law. Reilly's correlation, at <<maer>>, was still closer than the model used here.

FIG fig2-holdup || Gas holdup against superficial gas velocity: measured, and solved with three settings of the drag on crowded bubbles. || Measured squares rise and flatten. Diamonds for the n equals 4 setting follow them, crossing from below to above. Triangles for n equals 2 lie well above. The points for n equals 0 start near the measurements and shoot far above them by 0.09 metres per second. ||

### 5.2 What the flow equations add

The Eq. (1) column of Table 2 is the force balance, which contains no flow. At 0.03 m/s it gives <<s03>> and the CFD gives <<c03>>. With single-bubble drag the two are <<s0_03>> and <<n0a>>. The whole three-dimensional calculation has reproduced a line of algebra. At this gas rate the bubbles are spread almost evenly across the column, the liquid circulates gently, and there is little for the flow equations to add.

At higher gas velocities the two part. At 0.16 m/s the balance gives <<s16>> and the CFD <<n4>>. The difference is circulation. Gas gathers in the middle of the column, where it drags the liquid up; the liquid returns down the wall (Figure 3 and Figure 4). Gas carried by rising liquid leaves sooner, so the holdup is lower. This is the part of the answer that the flow equations supply, and a correlation or force balance cannot supply it for a new geometry.

FIG fig3-fields || The solved column at one instant, after 40 s, for four gas velocities (n = 4): gas fraction in blue and liquid velocity as arrows on a plane through the axis. The dashed line is the level at rest. || Four tall columns. At the lowest gas velocity the liquid is pale and the level just above the dashed line. As the gas velocity rises the column turns darker blue, the level climbs well above the dashed line, and the arrows show large eddies. ||

The circulation can be checked too. Gemello and co-workers plot the measured liquid velocity on the axis, 1.5 m above the base: about 0.79 m/s at a gas velocity of 0.16 m/s and about 0.20 m/s at 0.03 m/s, each with an error bar of 0.10 m/s (read from their figure). The solved values, 1.0 m above the base, are <<ax16>> and <<ax03>> m/s. The first is <<ax16e>> high, close to the error bar. The second is well outside it. On the finer mesh of Section 5.3 the values are <<ax16f>> and <<ax03f>> m/s, so the excess at 0.03 m/s came from the coarse mesh. The holdup at that gas velocity stayed 16% low on both meshes. Agreement on one quantity does not prove the other.

FIG fig4-profiles || Time-averaged profiles across the column 1.0 m above the base (n = 4): (a) gas fraction; (b) upward liquid velocity. || Panel (a): gas fraction is highest on the axis and falls toward the wall, for every gas velocity. Panel (b): liquid velocity is upward on the axis, crosses zero at about seven-tenths of the radius and is downward near the wall. ||

### 5.3 The other settings

Table 3 changes one setting at a time at 0.16 m/s. Bubbles of 5 mm in place of 6.5 mm changed the holdup by less than 1%, and bubbles of 8 mm lowered it by about 3%. The rise velocity of an air bubble in water barely changes over this range, so bubble size matters less than might be expected, as long as the size is roughly right. Adding a force that spreads bubbles by turbulence made the solver fail, after 11 s with the normal time step and after <<tdt>> s with the shorter one, so that sensitivity is not reported.

The mesh matters more. At 0.16 m/s the finer mesh gave <<fh>> in place of <<n4>>, closer to the measured <<m16>>. Over the <<nf>> gas velocities repeated, refinement lowered the holdup by up to <<fa>>, and hardly changed it at 0.03 m/s, although the liquid velocity on the axis there fell from <<ax03>> to <<ax03f>> m/s. The errors against measurement became <<flo>> to <<fhi>>, and their mean fell from <<cmaef>> to <<fmae>>. This is a change of similar size to the model's error, from a setting that has no physical meaning, so the results are not yet independent of the mesh. The difference between two meshes is an indication, not a bound.

TABLE CFD settings changed one at a time at 0.16 m/s, where the measured holdup is <<m16>>.
| Setting | Cells | Holdup | Change from base | Error against measurement |
<<srow>>

There was room to refine further, at a cost in time that was not spent. The failure at 0.25 m/s suggests that stability would also need work. In principle there is a limit: a two-fluid model assumes that each cell is larger than a bubble, so the usual test of refining until the answer stops moving [@i31] eventually runs into the assumption behind the model.

## What This Means in Practice

### 6.1 Where the accuracy comes from

The model with n = 4 is a fair model of this column. It would be a mistake to say that CFD predicted the holdup. The equations were the same in every run, and the answer moved from close to the measurement to an overflowing column by changing one exponent. The accuracy came from the closure, and the closure came from earlier measurements.

This is the common state of two-phase CFD. A model with single-bubble drag, checked at one low gas flow, looks validated and then fails at the design flow.

A check at two gas rates would have caught it. The low rate tests the rise velocity of a bubble, and the high rate tests the crowding correction. They are separate parts of the closure, and passing one test says nothing about the other. The same reasoning applies to any two-phase model: list the closures that matter at the design point, and make sure that at least one measurement is sensitive to each.

Tuning has a cost too. The exponent could have been adjusted here until the curve ran through the measurements at one gas velocity. The paper would then report a better number and a weaker result, because the fit would hide the mesh error and the missing bubble sizes inside one constant. Only round numbers were tried here, and the best of the three was kept.

### 6.2 A working order

- **Start with the correlations.** Take two or more and use the spread as a first estimate of uncertainty. The spread is not a bound: here the measurement lay above all four at every gas velocity, by a fifth on average. Leave freeboard accordingly.
- **Do the force balance.** Equation (1) takes a minute. If CFD at low gas flow does not agree with it, find out why before going further. Use the same drag law and crowding correction in both. Agreement shows that the set-up is consistent, not that the drag is right at the design flow.
- **Ask one question of any two-phase CFD report:** how was the drag reduced for crowded bubbles, and against what data was it checked at the design gas velocity?
- **Calibrate on a small column with the real liquid.** Air and water say little about a liquid that foams or stops bubbles from merging. Read the level with the gas on and off at a low rate and at the design rate; each reading takes minutes.
- **Fix the mesh with the calibration.** A drag setting tuned on one cell size may not be right on another. Refine until the holdup settles, or keep the cell size when moving from the pilot to the plant. Gemello and co-workers instead kept the number of cells fixed in larger columns, on a mesh already shown to be fine enough at pilot scale, with good results.
- **Then use CFD for differences.** Once the drag setting reproduces the pilot column, use it for what correlations cannot do: a larger diameter, internals, an off-centre sparger, or circulation and mixing.

CALLOUT In a two-fluid model the drag on crowded bubbles is an input. If it was not checked at the design gas velocity, the holdup has not been predicted.

### 6.3 Scale-up

Holdup by most correlations does not depend on column diameter once the column is wider than about 0.15 m, a widely used rule of thumb [@besagni]. Circulation does depend on it: an empirical relation from the experimental programme behind these measurements makes the axis velocity rise with the diameter to the power 0.4 [@abbeele]. A 2 m column at the same gas velocity would circulate about twice as fast as this one. Faster circulation carries more gas out with the liquid, mixes the column more strongly along its height, and flattens the concentration profile that a tall, narrow pilot column shows. That is where a calibrated CFD model earns its cost. No larger column was solved here, but the published study did: with one correction, chosen on the 0.4 m column and then left alone, its results for columns of 1 and 3 m agreed with measurements to about 10%, the size of the experimental error [@gemello].

## Limits

- **One column, one liquid.** The tests cover air and water in a 0.4 m column. Nothing here validates the model for other liquids, pressures or diameters.
- **One bubble size.** Real columns hold small and large bubbles together, above all at high gas velocity, and the large ones carry most of the gas. The model has none of this.
- **Even gas entry.** The plate's 92 holes were replaced by an even flow over the base.
- **Coarse, stepped mesh.** The cells are about five bubble diameters across, the wall is stepped, and one refinement lowered the holdup by up to <<fa>>.
- **Simple crowding law.** A constant exponent was used on purpose, to show the sensitivity. It is not a recommended closure.
- **Short averages.** Twenty seconds covers only a few turns of the largest eddies, and a longer run would be needed to report velocity fluctuations or mixing times with any confidence. The slow drift in the results is reported above.
- **No mass transfer.** Holdup is only part of the interfacial area; bubble size is the other part.

## Conclusions

- Four correlations gave holdups <<cl2>> to <<cl1>> below measurements on a 0.4 m air and water column. They disagreed most at the lowest gas velocity.
- Two-phase CFD with single-bubble drag was close at 0.03 m/s (8% high), gave at least twice the measured holdup at 0.09 m/s, and overflowed the column at 0.16 m/s and above.
- Reducing the drag by (1 − ε)⁴ brought the CFD within <<hlo>> to <<hhi>>. The mean error was <<maec>>, against <<maer>> for the best correlation, and it depends on a setting that has to be calibrated. On a finer mesh, run at the four lowest gas velocities only, the mean error fell from <<cmaef>> to <<fmae>>, and the result still depended on the mesh.
- A published study with a better correction and a finer mesh reached <<maes>> on the same column and held to about 10% in columns up to 3 m. Calibrate on a pilot column, then scale.
- A one-line force balance reproduces the low-flow CFD result and is consistent with the gas velocity at which the uncorrected model fails.
- The flow equations add the circulation, which lowers the holdup at higher gas velocity. That, and the comparison between designs once the drag setting and the mesh are fixed, is the reason to run CFD.

## Data and Code

The correlations and the force balance as a short Python script, the files of every completed case, the run and post-processing scripts, the figure script and the results behind the tables are in the model package. The two failed cases can be set up again with the run script. The flow fields of Figure 3 are too large to include and can be regenerated by running the four cases.
""")
DOWNLOADS = [dict(file="chmltech-bubble-column-cfd-model.zip", label="Model package", note="Correlations, force balance and measured data (Python 3), case set-up for OpenFOAM v1912, run and post-processing scripts, each case's results and trimmed logs, with README")]
_SYM = {"H₀": r"\(H_0\)", "v_t": r"\(v_t\)", "U/ε": r"\(U/\varepsilon\)", "(1 − ε)ⁿ": r"\((1-\varepsilon)^n\)", "(1 − ε)⁴": r"\((1-\varepsilon)^4\)", "(1 − ε)": r"\((1-\varepsilon)\)"}
BODY = "\n".join(l if l.startswith(("TEX ", "FIG ", "|", "TABLE")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
