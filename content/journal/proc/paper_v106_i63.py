"""Chmltech Online Journal, Vol. 106, Issue 63 (provisional): flow distribution in a dividing manifold (published Dec 26 2026).
Numbers come from content/journal/proc/models/manifold/results.json (summarise.py) and hand.py; <<name>> placeholders are filled by V."""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "manifold")
R = json.load(open(os.path.join(MOD, "results.json"))); C = R["cases"]; PUBLISHED = "2026-12-26"
SLUG = "how-evenly-does-a-manifold-share-its-flow-cfd-and-a-sizing-rule"
DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=1): return f"{x:,.{d}f}"
def p(x, d=0): return f"{100 * x:.{d}f}%"
B = C["b26"]; sp = lambda n: p(C[n]["spread"]); hs = lambda n: p(C[n]["hand"]["spread"]); AR = lambda n: f(C[n]["AR"], 2)
cs_ = lambda n: p(C[n]["hand"]["cspread"])
E3 = [C[n] for n in ("b13", "b26", "b39")]
_u = lambda o, i: min(range(len(o["x"])), key=lambda k: abs(o["x"][k] - (100 + 60 * i - o["d"] / 2 - 4)))
_pr = math.sqrt(B["zeta"][4] * B["share"][4] ** 2 / (B["zeta"][0] * B["share"][0] ** 2)); _zr = math.sqrt(B["zeta"][0] / B["zeta"][4])
def rise(o, a=80, b=355): import_ = o["x"], o["cp"]; g = lambda v: o["cp"][min(range(len(o["x"])), key=lambda i: abs(o["x"][i] - v))]; return g(b) - g(a)
V = dict(serr=f(100 * max(o["err"] for o in E3), 1), herr=f(100 * max(o["hand_err"] for o in E3), 1), srcerr=f(100 * max(o["src_err"] for o in E3), 1), csp=cs_("b26"), c7=cs_("d7"), c5=cs_("d5"), cerr=f(100 * max(o["cerr"] for o in E3), 1), derr=f(100 * max(o["disc_err"] for o in E3), 1), ccp=f(B["hand"]["cp1"], 1), pmis=f(100 * max(abs(o["hand"]["cp1"] / o["cp1"] - 1) for n, o in C.items() if o["hand"] and n not in ("long", "n10")), 0), z1=f(B["zeta"][0], 1), z5=f(B["zeta"][4], 1), z71=f(C["d7"]["zeta"][0], 1), z75=f(C["d7"]["zeta"][4], 1), z51=f(C["d5"]["zeta"][0], 1), z55=f(C["d5"]["zeta"][4], 1), zmx=f(C["n10"]["zeta"][0], 1), rmx=f(C["n10"]["ratio"][0], 0), pr=f(_pr, 2), zr=f(_zr, 2), both=f(B["share"][4] / B["share"][0], 2), fa=f(R["fit"]["z0"], 2), fb=f(R["fit"]["b"], 2), fm=f(R["fit"]["m"], 2), fal=f(R["fit"]["alpha"], 2), dsp=f(100 * max(abs(o["dspread"]) for o in C.values()), 1), cn10=cs_("n10"), cpn=f(C["n10"]["hand"]["cp1"], 2), pn=f(C["n10"]["cp1"], 2), hpn=f(C["n10"]["hand"]["p1"], 2), cs105=cs_("n10d5"), sp=sp("b26"), esp=p(B["exp_spread"]), hsp=hs("b26"), rsp=p(B["rule"]), cells=f"{B['cells']:,}",
    s7=sp("d7"), h7=hs("d7"),  a7=AR("d7"), s5=sp("d5"), h5=hs("d5"), a5=AR("d5"), s4=sp("d4"), h4=hs("d4"), a4=AR("d4"), s85=sp("d85"), h85=hs("d85"), a85=AR("d85"), st=sp("taper"), l5=p(C["d5"]["share"][4], 1), l1=p(C["d5"]["share"][0], 1), t5=p(C["taper"]["share"][4], 1),
    s10=sp("n10"), h10=hs("n10"), a10=AR("n10"), s105=sp("n10d5"), h105=hs("n10d5"), a105=AR("n10d5"), cc=f"{C['c26']['cells']:,}", cs=sp("c26"), lim5=f(R["limit"]["0.05"], 2), lim10=f(R["limit"]["0.1"], 2), lim20=f(R["limit"]["0.2"], 2),
    cp=f(B["cp1"], 1), hp=f(B["hand"]["p1"], 1), cp7=f(C["d7"]["cp1"], 1), hp7=f(C["d7"]["hand"]["p1"], 1), cp5=f(C["d5"]["cp1"], 0), hp5=f(C["d5"]["hand"]["p1"], 0), cp4=f(C["d4"]["cp1"], 0), hp4=f(C["d4"]["hand"]["p1"], 0), rec=f(rise(B), 1), pf=f(C["d7"]["cp1"] - B["cp1"], 1), set=f(100 * max(o["settle"] for o in C.values()), 1), bal=f(100 * max(abs(o["total"] - 1) for o in C.values()), 2), ct=f(C["taper"]["cp1"], 1),
    xp7=f(100 * (C["d7"]["cp1"] + 1) / (B["cp1"] + 1) - 100, 0))
for k, n in (("e5", "end5"), ("lg", "long"), ("d6", "d6"), ("f26", "f26")):
    V["s" + k] = sp(n) if n in C else "??"; V["h" + k] = (hs(n) if n in C and C[n]["hand"] else "??"); V["c" + k] = f"{C[n]['cells']:,}" if n in C else "??"
_ar = R["limit"]["0.1"]; _H = math.pi * 50 ** 2 / 4; _AR = 12 * (10 / 50) ** 2
V.update(c39=sp("b39"), c13=sp("b13"), exA=f"{_ar * _H:,.0f}", exH=f"{_H:,.0f}", exd=f(math.sqrt(_ar * _H / 12 * 4 / math.pi), 1), exAR=f(_AR, 2), exS=p(_AR ** 2 / 3), exv=f(10 / _AR, 0), ex5=p(R["twelve"]["500"][0]), ex25=p(R["twelve"]["2500"][0]), ex1=p(R["twelve"]["100"][0]), exP=f"{round(R['twelve_p']['500'], -1):,.0f}", exP25=f"{round(R['twelve_p']['2500'], -1):,.0f}")
V["mrow"] = "\n".join(f"| {o['Re']:,} | {s} | " + " | ".join(p(x, 1) for x in v) + f" | {p((max(v) - min(v)) / (sum(v) / 5))} |" for o in E3 for s, v in (("Measured", o["exp"]), ("CFD", o["share"]), ("Textbook", o["hand"]["share"]), ("Corrected", o["hand"]["cshare"])))
LAB = [("d4", "4 mm ports"), ("d5", "5 mm ports"), ("d6", "6 mm ports"), ("d7", "7 mm ports"), ("d85", "8.5 mm ports"), ("b26", "10 mm (base)"), ("n10d5", "Ten 5 mm"), ("n10", "Ten 10 mm"), ("long", "60 mm long"), ("end5", "Short end"), ("taper", "Tapered")]
V["crow"] = "\n".join(f"| {l} | {AR(n)} | {sp(n)} | " + (f"{hs(n)} | {cs_(n)} | " if C[n]["hand"] else "– | – | ") + " / ".join(f(x, 1) for x in ([C[n]["cp1"], C[n]["hand"]["p1"], C[n]["hand"]["cp1"]] if C[n]["hand"] else [C[n]["cp1"]])) + " |" for n, l in LAB if n in C)
fr = R["friction"]; V.update(f10a=p(fr["10"][3]), f10b=p(fr["10"][4]), f10c=p(fr["10"][5]), f20a=p(fr["20"][3]), f20b=p(fr["20"][4]), f20c=p(fr["20"][5]), f5a=p(fr["5"][3]), f5c=p(fr["5"][5]))
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=63, title="How Evenly Does a Manifold Share Its Flow? CFD, a Hand Model and a Sizing Rule", short_title="Manifold Flow Distribution: CFD and a Sizing Rule", meta="A five-port manifold solved by CFD and by hand, checked against published measurements, with a one-line rule for how small the ports must be.",
    keywords=["manifold", "flow distribution", "header design", "maldistribution", "area ratio", "sparger", "pressure recovery", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'tomor': ("Tomor, A., &amp; Kristóf, G. (2016). Validation of a discrete model for flow distribution in dividing-flow manifolds: Numerical and experimental studies. <em>Periodica Polytechnica Mechanical Engineering, 60</em>(1), 41–49.", "https://doi.org/10.3311/PPme.8518"),
 'bajura': ("Bajura, R. A., &amp; Jones, E. H., Jr. (1976). Flow distribution manifolds. <em>Journal of Fluids Engineering, 98</em>(4), 654–665.", "https://doi.org/10.1115/1.3448441"),
 'wang': ("Wang, J. (2011). Theory of flow distribution in manifolds. <em>Chemical Engineering Journal, 168</em>(3), 1331–1345.", "https://doi.org/10.1016/j.cej.2011.02.050"),
 'acrivos': ("Acrivos, A., Babcock, B. D., &amp; Pigford, R. L. (1959). Flow distributions in manifolds. <em>Chemical Engineering Science, 10</em>(1–2), 112–124.", "https://doi.org/10.1016/0009-2509(59)80030-0"),
 'dittrich': ("Dittrich, R. T. (1972). <em>Experimental study of flow distribution and pressure loss with circumferential inlet and outlet manifolds</em> (NASA TN D-6697). NASA Lewis Research Center.", "https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf"),
 'jiang': ("Jiang, Y., Alawee, W. H., Essa, F. A., Abdullah, A. S., Omara, Z. M., Ahmad, H., Ali, R., Wang, F., &amp; Menni, Y. (2022). Effect of area ratio and Reynolds number on the distribution of discharge in dividing manifold. <em>International Journal of Low-Carbon Technologies, 17</em>, 1271–1279.", "https://doi.org/10.1093/ijlct/ctac018"),
 'fialova': ("Babička Fialová, D., &amp; Jegla, Z. (2021). Experimentally verified flow distribution model for a composite modelling system. <em>Energies, 14</em>(6), 1778.", "https://doi.org/10.3390/en14061778"),
 'thermo': ("Azzopardi, B. J. (n.d.). Headers and manifolds, flow distribution in. <em>Thermopedia</em>.", "https://doi.org/10.1615/AtoZ.h.headers_and_manifolds_flow_distribution_in"),
 'menter': ("Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.", "https://doi.org/10.2514/3.12149"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'i57': ("Lee, Q. F. (2026). Packed bed pressure drop and inlet maldistribution: When the inlet jet matters. <em>Chmltech Online Journal, 106</em>(57).", I + "packed-bed-pressure-drop-and-inlet-maldistribution-when-the-inlet-jet-matters"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
}
ABSTRACT = fill("A manifold feeds several outlets from one pipe, and the outlets rarely get equal flow. How uneven is it, and what fixes it? A published test manifold, a 20 mm header with five 10 mm ports, was solved in OpenFOAM and by hand, and compared with measured port flows at three air rates. The CFD shares were within <<serr>> percentage points of the measurements. The last port takes the most, for two reasons of about equal weight: the header pressure rises toward the closed end as the flow slows, and a port loses less when less flow is rushing past it. A textbook hand model leaves out the second effect. It got the split nearly right, but its header pressure was less than half of the CFD value. With port loss and pressure recovery fitted to the CFD, it matched that pressure too; none was measured. The ratio of total port area to header area controls the split. In short headers the spread is about the square of that ratio divided by three; keep the ratio at 0.4 to 0.5 for roughly 10%. Tapering the header cut the spread from <<sp>> to <<st>>.")
BODY = fill(r"""
## Introduction

One pipe feeds many. It happens in heat exchanger headers, spray bars, burner rails, gas spargers, fuel cell stacks and the inlet pipework of parallel filters or reactors. The designer usually wants the same flow from every outlet. What comes out is uneven, and the pattern surprises people: when the header is short, the outlet farthest from the inlet gets the most.

The reason has been understood for a long time, and hand models of it go back at least to the 1950s [@acrivos] [@bajura]. Later work has refined the theory [@wang]. Computational fluid dynamics (CFD) can now solve the flow in full. This paper asks which of the two a designer needs. It takes a manifold whose port flows have been measured [@tomor], solves it by CFD and by a hand model, and compares all three. It then changes the port size, the number of ports, the port length and the shape of the header, to find a rule that can be used before any model is built.

The work covers single-phase, turbulent flow in a header that is closed at the far end and discharges through short ports into open space. The physics is the same for a gas at low speed and for a liquid.

## The Manifold and the Measurements

Tomor and Kristóf built the manifold in Figure 1 [@tomor]. The header is a pipe of 20 mm bore. Five round ports, each 10 mm in bore and 12.5 mm long, leave it at a spacing of 60 mm. Air at 24 °C and atmospheric pressure enters at one end; the other end is closed. They measured the flow of each port at three air rates, with header Reynolds numbers of 13,200, 26,000 and 39,200, which correspond to 10, 20 and 30 m/s in the header. The flow of each port was found by a traverse of 21 points with a Pitot tube, and its share has a published uncertainty of 0.5 to 0.8 percentage points. The sum of the port flows ran a few per cent above the flow measured by an orifice plate, so shares are used here and not absolute flows. The header was fed by a contraction only 4.5 diameters ahead of the first port. The flow entering the ports was therefore probably not fully developed, although both the source and this paper assume that it was.

Three quantities describe the design. The first is the area ratio, AR, the total area of the ports divided by the area of the header; here it is 5 × (10/20)² = 1.25. The second is the spread, the largest port flow minus the smallest, divided by the average. The third is the velocity head of the header, ρV²/2, where V is the velocity at the inlet; pressures below are given as multiples of it.

FIG fig1-manifold || (a) The test manifold, with the measured share of each port at a header Reynolds number of 26,000. (b) Port shares: measured by Tomor and Kristóf (2016), solved here by CFD, by the textbook and corrected hand models, and by the CFD of the source paper. The bars on the measured values are the published uncertainties. || Panel (a): a horizontal pipe with air entering at the left, closed at the right, and five short ports below with arrows that lengthen from 15.9% at the first port to 23.9% at the last. Panel (b): grouped columns for five ports. All five sets rise from about 15 to 16% at port 1 to about 24% at port 5 and nearly coincide. ||

## The Hand Model

### 3.1 Why the last port gets the most

Friction lowers the pressure along the header. Two other effects work the opposite way. Every port takes flow away, so the flow that remains is slower, and slower flow has a higher static pressure. In a short header this wins over friction, and the pressure rises toward the closed end. The second effect is in the ports themselves. Fluid that has to turn out of a fast stream enters the port at a slant, fills only part of it and loses more energy. Near the closed end the stream is slow and the turn is easier. The last port is driven hardest and resists least.

### 3.2 The equations

The model marches along the header. Across port i the static pressure rises by

TEX \Delta p_i = k_i\,\rho\,\left(V_{i}^{2}-V_{i+1}^{2}\right)

where V is the header velocity before and after the port. A value of k = 0.5 is the ideal, loss-free recovery of Bernoulli's equation. Tomor and Kristóf use 0.5 plus a tenth of the fractional drop in V² at the port [@tomor], and so does the textbook version here. Between ports the pressure falls by ordinary pipe friction with the Blasius friction factor. Each port then passes the flow that uses up the header pressure at its position, as Eq. (2) states:

TEX p_i = \frac{\rho v_i^{2}}{2}\left(\zeta + f\,\frac{L_2}{d}\right)

Here v is the velocity in the port, d its bore and L₂ its length. The header pressure is taken just upstream of the port. In the textbook version the loss coefficient ζ is 1.5, the sum of 0.5 for a sharp entrance and 1.0 for the exit loss, and it is the same for every port. The header pressure at the first port is adjusted until the port flows add up to the inlet flow. The script does this in well under a second. Tomor and Kristóf's own one-dimensional model is more complete: it works with total pressure and has a loss for the turn into the port [@tomor].

A corrected version was made after the CFD had been solved. It uses the port loss and the pressure recovery found in the CFD, as described in Section 5.3.

### 3.3 A quick rule

The textbook version can be reduced to one line. In a short header with little friction, the static pressure recovers about one velocity head of the header, ρV²/2, between the inlet and the closed end. The ports need ζ velocity heads of their own, and their velocity is V/AR. A change in driving pressure of a small fraction changes the flow by half that fraction. The spread S is then about

TEX S \approx \frac{1}{2}\cdot\frac{\rho V^{2}/2}{\zeta\,\rho (V/AR)^{2}/2} = \frac{AR^{2}}{2\zeta} \approx \frac{AR^{2}}{3}

With Eq. (3) a target spread gives the area ratio directly: <<lim5>> for 5%, <<lim10>> for 10% and <<lim20>> for 20%. Air speed, density and header size have all cancelled, provided that the flow is turbulent. What remains is geometry. The derivation leaves out the changing port loss and credits the header with more recovery than it achieves. These two errors nearly cancel, so Eq. (3) is an estimate and not a law. The CFD supports it within about 3 percentage points for area ratios of 0.45 to 0.9. Below that it reads low, by half at 0.2, so for a 5% target use about 0.3 and not <<lim5>>. Published work points the same way: in a study of 3D-printed headers the area ratio was the most influential parameter of the hand models tested [@fialova], and in another manifold the flow became much more even as the area ratio was cut from 0.48 to 0.13, whatever the Reynolds number [@jiang].

## The CFD Model

The steady flow was solved with simpleFoam in OpenFOAM v1912 [@openfoam] and the k–ω SST turbulence model [@menter] with wall functions. Half of the manifold was modelled, with a symmetry plane through the axes of the header and ports. The ports discharge into an open box 24 mm deep that stands for the room; its sides and floor are at atmospheric pressure. The header extends 100 mm upstream of the first port, where a one-seventh-power velocity profile represents developed pipe flow. The source does not say how far the header runs past the last port, and 35 mm from the centre of that port was assumed; Section 5.4 tests this.

The mesh is made of cubes trimmed to the walls: 1.6 mm in the open box, 0.8 mm in the header and 0.4 mm around the ports, or 0.2 mm for ports of 4 and 5 mm. No thin layers were added at the walls, so most wall cells lie in the range where wall functions are least exact (y+ of about 3 to 26, with a median near 12). The turbulence equations use a first-order scheme. The roof of the open box is a solid wall level with the port exits. The base case has <<cells>> cells and took about ten minutes for 300 iterations on one processor core. The cases ran for 450 to 900 iterations, except the coarse-mesh check, which had 250. The flow of a port was found by adding up the solver's own cell-to-cell flows across the middle of the port, which conserves mass exactly. The five ports together matched the inlet to within <<bal>>%. Between the last two saved results no spread changed by more than <<dsp>> percentage points.

A mesh with <<cc>> cells gave a spread of <<cs>> and one with <<cf26>> cells gave <<sf26>>, against <<sp>> on the base mesh. The shares do not depend much on the mesh in this case, which is unusual enough to be worth checking each time [@i31].

## Results

### 5.1 Against the measurements

Table 1 and Figure 1 compare the shares. The CFD is within <<serr>> percentage points of the measurement at every port and flow rate. All but one of its fifteen values lie inside the measurement uncertainty; the exception is the first port at the lowest flow. The source paper's own CFD, with 1.2 million cells, is within <<srcerr>> points, and its one-dimensional model within <<derr>>.

The textbook model is within <<herr>> points and the corrected one within <<cerr>>. The textbook model gives the first port too little, outside the measurement uncertainty, and the corrected one is near the edge of it. Both exaggerate the spread: <<hsp>> and <<csp>> against <<esp>> measured. For sizing, that is the right side to err on.

TABLE Share of the flow through each port, and the spread, at three header Reynolds numbers.
| Re | Source | Port 1 | Port 2 | Port 3 | Port 4 | Port 5 | Spread |
<<mrow>>

One difference deserves a mention. In the CFD the spread falls from <<c39>> at the highest flow to <<c13>> at the lowest, where friction is a little stronger. The hand models show the same trend, more weakly. The measured shares are the same at all three rates within their uncertainty.

### 5.2 The area ratio

Table 2 changes one thing at a time at the middle flow rate. The port size dominates. Reducing the bore from 10 to 7 mm halves the port area and cuts the spread from <<sp>> to <<s7>>. At 5 mm it is <<s5>>. Figure 3 places these results on the hand models and on Eq. (3). The flow pattern is in Figure 2: with large ports, the jets lean strongly downstream and use only part of the bore.

TABLE Changes to the base design at a header Reynolds number of 26,000: spread, and static pressure in the header just before the first port, in velocity heads of the header. The short-end case stops the header 10 mm past the last port; the taper narrows it to 30% of its height.
| Design | Area ratio | Spread, CFD | Spread, textbook | Spread, corrected | Pressure: CFD / textbook / corrected |
<<crow>>

FIG fig2-fields || Solved air speed and flow lines on the plane through the header and ports, with the share of each port. Colour scales differ. || Three stacked panels of a header with five ports. In the first, wide ports carry slanted jets that hug the downstream side, and shares rise from 16% to 24%. In the second, narrow ports carry faster, straighter jets with nearly equal shares. In the third, the header narrows toward its closed end and the first four shares are nearly equal. ||

Below a spread of about 15% the textbook model starts to read low. With 6 mm ports the CFD gives <<sd6>> and the textbook model <<hd6>>; with ten 5 mm ports, <<s105>> and <<h105>>. With 5 mm ports the first four ports are nearly equal in the CFD, but the last takes <<l5>> against <<l1>> for the first. The corrected model errs the other way and reads high in this range, which makes it the better one for design.

FIG fig3-rule || (a) Spread against area ratio: textbook and corrected hand models, Eq. (3) and CFD, with the measurement at 1.25. (b) Rise in static pressure along the header above its value just before the first port, by CFD; dotted lines mark the ports. || Panel (a): a curve rising with the square of the area ratio, with CFD points close to it from 0.2 to 0.9 and a little below it at 1.25. Panel (b): pressure steps up at each port to about 0.6 velocity heads for straight headers with 10 and 7 mm ports. For the tapered header it steps up at each port and falls between ports, ending near 0.3. ||

Figure 3 also shows the pressure along the header. It climbs in steps, one at each port, to about <<rec>> velocity heads by the closed end, well short of the one velocity head that Eq. (3) assumes. The steps are almost the same for 10 and 7 mm ports. Changing the ports leaves the pressure recovery alone; it changes how much that recovery matters beside the pressure that drives the ports.

### 5.3 The two causes, and a corrected model

The solved fields give the loss of each port directly: the header pressure just upstream of the port divided by the velocity head in the port. In the base design it falls from <<z1>> at the first port to <<z5>> at the last. With 7 mm ports it falls from <<z71>> to <<z75>>, and with 5 mm ports only from <<z51>> to <<z55>>. In the base design the last port passes <<both>> times the flow of the first. The rise in pressure alone would give a factor of <<pr>>, and the fall in loss alone <<zr>>. Each effect accounts for about half. That split uses the pressure just upstream of each port. Read at the centre of the port, it would be nearer 40% pressure and 60% loss.

This explains an odd result. The textbook model gets the split nearly right while leaving out one of the two causes. It does so because it also overstates the other: it recovers almost one velocity head where the CFD finds <<rec>>. The two errors offset each other. Tests by Tomor and Kristóf and by others also show that the loss depends on the stream passing the port [@tomor] [@dittrich].

FIG fig4-loss || Loss coefficient of each port in the CFD, on the velocity head of the port, against the ratio of header velocity to port velocity at that port. Each point is one port; the line is Eq. (4). || Points from eleven solved cases, 65 ports in all, fall on one rising curve, from about 1.75 where the header is slow compared with the port to about 7 where the header is five times faster. A dashed line marks the textbook value of 1.5. ||

Figure 4 plots the loss of every port in the straight-header cases with short ports. The points follow one curve:

TEX \zeta \approx <<fa>> + <<fb>>\left(\frac{V}{v}\right)^{<<fm>>}

where V is the header velocity just before the port and v the velocity in the port. The largest misfit over the 65 ports is 14%. This ζ already includes the friction in a short port, so the last term of Eq. (2) is dropped when Eq. (4) is used. The recovery factor k in Eq. (1) that reproduces the solved pressure rise is <<fal>>, almost the same for all five port sizes. The corrected hand model uses Eq. (4) and this value. It reproduces the header pressure of the straight short-port cases within <<pmis>>%, and that of the ten 10 mm ports, which were used for Eq. (4) but not for k, as <<cpn>> against <<pn>> in the CFD, 17% high. The textbook value there is <<hpn>>. The fit rests on this one shape of port, sharp-edged and 1.25 to 3 bores long, and on calculations. It has not been tested against measured pressures.

### 5.4 Other changes

**More ports.** Doubling the number of ports to ten without changing the header doubles the area ratio to <<a10>>, and the CFD spread becomes <<s10>>. Equation (3) was derived for small spreads and does not apply there. Ten 5 mm ports have an area ratio of <<a105>> and a spread of <<s105>>, against <<s7>> for five 7 mm ports with nearly the same total area. The total area matters most, and the number of holes it is divided into matters less.

**Longer ports.** Ports 60 mm long gave a spread of <<slg>>, against <<sp>> for the short ones. The slanted jet has room to spread and fill the bore. Neither hand model knows this, and both read much too high.

**The closed end.** Stopping the header 10 mm past the centre of the last port, in place of 35 mm, gave a spread of <<se5>>. The assumption made about the test rig is therefore not what produces the agreement.

**A tapered header.** Narrowing the header along its length keeps the velocity up as the flow leaves, so less pressure is recovered. The roof of the header was sloped down in a straight line to leave 30% of its height at the closed end. The spread fell from <<sp>> to <<st>>. The first four ports are then within a percentage point of each other, and most of what is left is the last port, at <<t5>>. The taper raised the header pressure from <<cp>> to <<ct>> velocity heads. The hand models were not extended to this shape.

### 5.5 Why the taper works, and where it stops

A taper attacks the cause. In a straight header the flow slows at every port because the same bore carries less and less gas, and each slowing raises the pressure. If the cross-section shrank in exact step with the flow, the velocity would stay the same and there would be nothing to recover. Friction would then be left on its own, and the pressure would fall a little toward the end.

The taper tried here is simple: a flat, sloping roof on a round pipe, starting one port diameter upstream of the first port. It was not optimized. Figure 3 shows the result. The pressure still jumps at each port, then falls back before the next one as the narrowing speeds the flow up again. The ports sit at nearly the same point of each saw-tooth, which is why four of the five agree so well. The last port sees almost the same pressure as the fourth, but its loss is lower (2.5 against 2.9), because little flow passes it.

There are practical objections. A tapered header is harder to make, to clean and to drain, and it is right for one set of ports only. If two ports are later blanked off, the taper works against the even split. A cheaper route to a similar end is a header made in two or three steps of standard pipe sizes. That was not tested here.

### 5.6 The price in pressure

An even split is bought with pressure. Halving the port area with 7 mm ports raised the static pressure needed in the header from <<cp>> to <<cp7>> velocity heads; 5 mm ports need <<cp5>>. At 20 m/s of air one velocity head is only 240 Pa. In water at 2 m/s it is 2 kPa, and 5 mm ports would then need about 36 kPa.

The textbook model is poor here. It gave <<hp>> velocity heads for the base design, less than half of the CFD value, <<hp7>> for 7 mm ports, and for ten 10 mm ports about a seventh. No single safety factor covers that range. The corrected model gave <<ccp>> for the base design. The source gives no header pressures to check any of these figures against.

## What This Means in Practice

### 6.1 Sizing order

- **Set the allowed spread first.** Ten per cent is often good enough for spray headers and purge rails. Reactor feeds and stacks may need less.
- **Size the ports with Eq. (3), and leave room.** For 10%, keep the total port area at 0.4 to 0.5 of the header area; the limit of <<lim10>> from Eq. (3) has no margin, and ten ports did a little worse than five. For 5% the CFD points to about 0.3, on the evidence of a single case. If that makes the ports too small, enlarge the header; the rule works on the ratio.
- **Then run a hand model with a port loss that changes along the header,** as in Eq. (4). It takes a second and covers many ports and long headers.
- **Do not take the pressure from a constant loss of 1.5.** Up to an area ratio of 0.6 a loss coefficient of about 2 is closer, and near 1.25 about 3 for the first port. The fan or pump also has to supply the velocity head of the header and everything upstream of it.
- **Use CFD for shapes.** A taper, an inlet from the side or the middle, a bend just upstream, or ports of different kinds have no simple coefficient.

CALLOUT For turbulent flow, a straight inlet and ports that discharge freely, keep the total port area at 0.4 to 0.5 of the header area. In a short header the spread between ports is then roughly 10%: 7 to 9% by CFD for five ports, and up to 15% by the more cautious hand model with many ports. Check headers longer than about 50 diameters with the hand model.

### 6.2 When the header is long

The rule ignores friction, which works the other way. The corrected hand model shows where this matters. With ten ports and an area ratio of 0.6, the spread is <<f10a>> at a port spacing of three header diameters, <<f10b>> at ten and <<f10c>> at thirty. Friction first cancels the pressure recovery and then overtakes it, and the first port becomes the favoured one. A header can be tuned to sit at the balance, but the balance holds at one friction factor only, so it moves with flow rate and with fouling. A small area ratio is the robust choice. These figures are from the hand model alone; no long header was solved by CFD.

### 6.3 A worked example

A purge rail in Vancouver, BC, has to feed twelve instrument cabinets evenly, to within 10%, from a 50 mm header at 10 m/s of air. The area ratio from Eq. (3) is <<lim10>>, so the twelve ports together may have <<exA>> mm² out of the header's <<exH>> mm², which is a bore of <<exd>> mm each. A 10 mm port is the next standard size down, giving an area ratio of <<exAR>> and an expected spread of <<exS>>. The air would leave each port at about <<exv>> m/s.

The corrected model gives more detail. With the ports 500 mm apart, the spread is <<ex5>>. With 100 mm between them it is <<ex1>>, because there is less friction to offset the recovery, and at 2.5 m it is <<ex25>> with the first port favoured. Only the 500 mm layout meets the 10% target. The model reads high for headers like those solved here (18% against 13% in the CFD for ten 5 mm ports), so the 100 mm layout is borderline; slightly smaller ports or a larger header would settle it. The 2.5 m layout needs a larger header.

At 500 mm spacing the header needs about <<exP>> Pa of static pressure at the first port, and at 2.5 m about <<exP25>> Pa. That excludes the 60 Pa of velocity head in the header and all losses upstream.

The example assumes free discharge from every port. If the ports feed tubing, the resistance of the tubing counts as part of the port, and a long run of small tube will even out the flow by itself. The opposite also holds: twelve lines of different length will not share evenly whatever the header does. A packed bed downstream has the same evening effect on the flow that enters it [@i57].

## Limits

- **One set of measurements.** The comparison rests on a single small manifold with an area ratio of 1.25. The results at other area ratios, for ten ports and for the taper are calculations only.
- **Free discharge.** Ports that lead into pipework or a pressurized vessel at uneven pressure behave differently.
- **Steady, single-phase flow.** Gas and liquid together divide unevenly at every branch, few data exist [@thermo], and none of this applies.
- **Turbulent flow at low speed.** At low Reynolds numbers friction dominates. With gas, port velocities above about a third of the speed of sound need a compressible calculation.
- **One turbulence model** with wall functions was used, on a mesh without wall layers. Real ports have burrs, weld beads and tolerances. A 2% error in bore is a 4% error in area, as large as the spread that a small area ratio is meant to achieve.
- **Straight inlet.** A bend or valve just upstream of the first port was not studied, and the short contraction of the test rig was not modelled.
- **Fitted model.** Equation (4) comes from calculations on one port shape. Rounded or longer ports need their own coefficients.

## Conclusions

- CFD gave the measured port flows of a five-port manifold within <<serr>> percentage points.
- The last port takes the most flow for two reasons of similar weight: static pressure is recovered as the header flow slows, and the port loss falls as less flow passes by.
- A textbook hand model with a constant port loss gave the shares within <<herr>> points through errors that offset each other. It underestimated the pressure by more than half for the largest ports. Do not size a fan or pump from it.
- With the port loss of Eq. (4) and a recovery factor of <<fal>>, both fitted to the CFD, the same simple model reproduces the CFD pressures. No measured pressures were available. Its spreads err on the high side for five ports.
- The spread follows the ratio of total port area to header area. AR²/3 is a good first estimate for short headers. Keep the ratio at 0.4 to 0.5 for a spread of about 10%.
- Tapering the header cut the spread from <<sp>> to <<st>> with the same ports, for about half a velocity head of extra pressure.

## Data and Code

The two hand models, the fit, the case set-up and meshing script, the run list, each case's results and the figure script are in the model package. The solved flow fields are too large to include and can be regenerated with the scripts.
""")
DOWNLOADS = [dict(file="chmltech-manifold-cfd-model.zip", label="Model package", note="Hand model and measured data (Python 3), case set-up for OpenFOAM v1912, run list and post-processing scripts, each case's results and trimmed logs, with README")]
_SYM = {'ρV²/2': '\\(\\rho V^2/2\\)', 'AR²/3': '\\(AR^2/3\\)', 'L₂': '\\(L_2\\)'}
if _SYM: BODY = "\n".join(l if l.startswith(("TEX ", "FIG ", "|", "TABLE")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
LIVE = {"fig2-fields": "mfd63"}
if __name__ == "__main__": print(len(re.sub(r"<[^>]+>", " ", BODY).split()), len(ABSTRACT.split()))
