"""Chmltech Online Journal, Vol. 106, Issue 57 (provisional): Packed Bed Pressure Drop and Inlet Maldistribution (published Dec 23 2026).
Every number comes from content/journal/proc/models/packedbed/results.json (summarise.py); <<name>> placeholders are filled by V."""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "packedbed")
R = json.load(open(os.path.join(MOD, "results.json"))); C, B = R["cases"], R["base"]
PUBLISHED = "2026-12-23"
SLUG = "packed-bed-pressure-drop-and-inlet-maldistribution-when-the-inlet-jet-matters"
LIVE = {"fig2-fields": "pkb57"}
DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=0): return f"{abs(x) * 100:.{d}f}%"
def sg(x, d=0): return ("+" if x >= 0 else "−") + pc(x, d)
b = C["base"]; er = "Erdim, Akgiray & Demir"; K = R["corr"]; F_ = R["fit"]; S = R["lbm"]
Gl = b["ergun"] / b["lam_theory"]
op = [o for n, o in C.items() if not o["baffle"] and n not in ("darcy", "prof7")]
small = [o for n, o in C.items() if o["cov0"] < .2 and o["lam_cfd"] and not o["baffle"] and n not in ("darcy", "prof7")]; big = [o for o in op if o["cov0"] >= .2 and o["lam_cfd"]]
baf = [C[n] for n in ("baf15", "baf20", "baf30")]
def nozzle(cov):                                   # nozzle diameter that meets a target unevenness for the base bed
    M = R["M_for"][str(cov)]; q = M * Gl; u = math.sqrt(2 * q / B["rho"]); return B["D"] * math.sqrt(B["U0"] / u), u, q
n10, n5 = nozzle(.1), nozzle(.05)
V = dict(D=f(B["D"], 1), L=f(B["L"], 1), dp=f(B["dp"] * 1e3, 0), eps=f(B["eps"], 2), U0=f(B["U0"], 2), rho=f(B["rho"], 1), mu=f(B["mu"] * 1e5, 2), Q=f"{B['Q']:,.0f}", dP=f(B["dP"] / 1e3, 1), G=f(b["ergun"] / 1e3, 2),
    Re=f(b["Re_p"], 0), Rn=f"{b['Re_noz'] / 1e6:.1f}", q=f(b["q_jet"] / 1e3, 2), rt=f(b["ratio_total"], 2), rinv=f(1 / b["ratio_total"], 1), lam=f(b["lam_theory"], 1), ell=f(1000 / b["lam_theory"], 0), ellD=f(1 / b["lam_theory"] / B["D"], 2), Gl=f(Gl, 0), M=f(b["M"], 1),
    cov=pc(b["cov0"]), umax=f(b["umax0"], 1), umin=f(b["umin0"], 2), z1=f(b["z1"] * 1e3, 0), lead=f(b["lead"] * 1e3, 0), dg=f"{max(.001, math.ceil(abs(b['dpdz_deep'] / b['ergun'] - 1) * 1e5) / 1e3):.3f}%",
    L1c=pc(C["L1"]["cov0"]), L05c=pc(C["L05"]["cov0"]), L05r=f(C["L05"]["ratio_total"], 1), covn2=pc(C["dn20"]["cov0"]), covn15=pc(C["dn15"]["cov0"]), covn3=pc(C["dn30"]["cov0"]), M3=f(C["dn30"]["M"], 2), M2=f(C["dn20"]["M"], 2), n2ratio=f(1 / C["dn20"]["ratio_total"], 0),
    A=f(F_["A"], 3), n=f(F_["n"], 2), fw=pc(F_["worst"]), ncase=str(F_["cases"]), Mmin=f(F_["Mmin"], 2), Mmax=f(F_["Mmax"], 0), M05=f(R["M_for"]["0.05"], 2), M10=f(R["M_for"]["0.1"], 2), M20=f(R["M_for"]["0.2"], 1),
    lsm=pc(max(abs(o["lam_cfd"] / o["lam_theory"] - 1) for o in small), 0), lbg=pc(max(o["lam_cfd"] / o["lam_theory"] - 1 for o in big), 0), lvis=f(C["darcy"]["lam_theory"], 2), lvisc=f(C["darcy"]["lam_cfd"], 2), lvisd=pc(C["darcy"]["lam_cfd"] / C["darcy"]["lam_theory"] - 1, 0), Rev=f(C["darcy"]["Re_p"], 0),
    hs15=pc(C["hs15"]["cov0"]), hs60=pc(C["hs60"]["cov0"]), h215=pc(C["dn20_hs15"]["cov0"], 1), h260=pc(C["dn20_hs60"]["cov0"], 1), bcov=f"{min(o['cov0'] for o in baf)*100:.0f}% to {max(o['cov0'] for o in baf)*100:.0f}%", bmax=f(max(o["umax0"] for o in baf), 1), blead=f(max(o["lead"] for o in baf) * 1e3, 0), bz=f(max(o["z1"] for o in baf) * 1e3, 0),
    dn10=f(n10[0] * 1e3, 0), un10=f(n10[1], 0), dn5=f(n5[0] * 1e3, 0), un5=f(n5[1], 0), top=f(B["D"] * .1 * 1e3, 0),
    ed=sg(K["0.3_0.003"][er]), ed1=sg(K["0.1_0.003"][er]), ed12=sg(K["0.3_0.012"][er]), Re1=f(K["0.1_0.003"]["Re"], 0), Re12=f"{K['0.3_0.012']['Re']:,.0f}", othl=pc(min(K["0.3_0.003"][m] for m in (er, "Carman", "KTA", "Brauer"))), othh=pc(max(K["0.3_0.003"][m] for m in (er, "Carman", "KTA", "Brauer"))),
    em1=sg(R["eps_sens"]["m01"]), ep1=sg(R["eps_sens"]["p01"]), em2=sg(R["eps_sens"]["m02"]), ep2=sg(R["eps_sens"]["p02"]), loose=pc(R["loose"]),
    mc=pc(R["mesh"]["c"], 1), mm=pc(R["mesh"]["m"], 1), mf=pc(R["mesh"]["f"], 1), cc=f"{C['base_c']['cells']:,}", cm=f"{b['cells']:,}", cf=f"{C['base_f']['cells']:,}", cpu=f(b["cpu"] / 60, 1),
    sc=sg(S["1"]["K"]["96"] / S["1"]["zh"] - 1, 1), bcc=sg(S["2"]["K"]["96"] / S["2"]["zh"] - 1, 1), fcc=sg(S["4"]["K"]["96"] / S["4"]["zh"] - 1, 1), esc=sg(S["1"]["ergun_vs_exact"]), ebcc=sg(S["2"]["ergun_vs_exact"]), efcc=sg(S["4"]["ergun_vs_exact"]))
_m = 3.10 * B["eps"] ** 3 / (1 - B["eps"]); V["Mi"] = f(_m * B["dp"] / B["D"] * (B["D"] / .1) ** 4, 1); V["rows2"] = "\n".join("| " + str(n) + " | " + " | ".join(f((_m / n / R["M_for"][c]) ** .25, 2) for c in ("0.05", "0.1", "0.2")) + " |" for n in (100, 200, 333, 500, 1000))
_q10 = B["dP"] / 10; _u = math.sqrt(2 * _q10 / B["rho"]); V.update(dnr=f(1e3 * B["D"] * math.sqrt(B["U0"] / _u), 0), r10=pc(F_["A"] * (_q10 / Gl) ** F_["n"]), ncomb=str(sum(o["lev"] == 1 and n != "prof7" for n, o in C.items())))
O = R["off"]; E_ = R["erdim_base"]; V.update(up7=f(C["prof7"]["umax0"], 1), cp7=pc(C["prof7"]["cov0"]), shead=pc(O["hs60"]), M01=f(b["q_jet"] / (b["ergun"] * .1 * B["D"]), 1), EM=f(E_["M"], 1), Ecov=pc(E_["cov"]), Rem=f"{R['Rem']['dp3']:,.0f}", Rem12=f"{R['Rem']['dp12']:,.0f}", d136=pc(C["dn136"]["cov0"]), u136=f(C["dn136"]["umax0"], 1),
    same=", ".join(pc(C[n]["cov0"]) for n in ("dp1", "dn136")) + " and " + pc(C["dn20_dp12"]["cov0"]), lpc2=pc(b["lead"] / 2), lpc05=pc(b["lead"] / .5), dgmax=f"{100 * max(abs(o['dpdz_deep'] / o['ergun'] - 1) for o in C.values()):.1f}%", vcov=pc(C["darcy"]["cov0"], 1), vfit=pc(C["darcy"]["cov0"] * (1 + O["darcy"]), 1), lead12=f(C["dp12"]["lead"] * 1e3, 0), under=pc(min(O.values())))
hi = {t: S[t]["sweep"][-1] for t in S}
for t, k in (("1", "sch"), ("2", "bch"), ("4", "fch")): V[k] = sg(hi[t][1] / hi[t][2] - 1); V[k + "r"] = f(hi[t][0], 0)
def row(n, lab): o = C[n]; return f"| {lab} | {f(o['Un'], 1)} | {f(1 / o['ratio_total'], 1)} | {f(o['M'], 2)} | {pc(o['cov0'], 1)} | {f(o['umax0'], 1)} | {f(o['z1'] * 1e3, 0)} | {f(o['lead'] * 1e3, 0)} |"
V["rows"] = "\n".join([row("base", "Base case"), row("dn20", "200 mm nozzle"), row("dn30", "300 mm nozzle"), row("dp6", "6 mm spheres"), row("dp12", "12 mm spheres"), row("L1", "1 m bed"), row("L05", "0.5 m bed"), row("hs15", "150 mm head"), row("hs60", "600 mm head"), row("U60", "U = 0.6 m/s"), row("baf20", "200 mm baffle")])
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=57, title="Packed Bed Pressure Drop and Inlet Maldistribution: When the Inlet Jet Matters", short_title="Packed Beds: When the Inlet Jet Matters", meta="CFD of a packed bed against the Ergun equation, and a rule for when an inlet jet makes the flow uneven: compare its velocity head with the bed's top layer.",
    keywords=["packed bed", "Ergun equation", "flow maldistribution", "inlet distributor", "fixed-bed reactor", "adsorber", "porous media", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'ergun': ("Ergun, S. (1952). Fluid flow through packed columns. <em>Chemical Engineering Progress, 48</em>(2), 89–94.", ""),
 'erdim': ("Erdim, E., Akgiray, Ö., &amp; Demir, İ. (2015). A revisit of pressure drop-flow rate correlations for packed beds of spheres. <em>Powder Technology, 283</em>, 488–504.", "https://doi.org/10.1016/j.powtec.2015.06.017"),
 'eisfeld': ("Eisfeld, B., &amp; Schnitzlein, K. (2001). The influence of confining walls on the pressure drop in packed beds. <em>Chemical Engineering Science, 56</em>(14), 4321–4329.", "https://doi.org/10.1016/S0009-2509(00)00533-9"),
 'szekely': ("Szekely, J., &amp; Poveromo, J. J. (1975). Flow maldistribution in packed beds: A comparison of measurements with predictions. <em>AIChE Journal, 21</em>(4), 769–775.", "https://doi.org/10.1002/aic.690210419"),
 'carman': ("Carman, P. C. (1937). Fluid flow through granular beds. <em>Transactions of the Institution of Chemical Engineers, 15</em>, 150–166.", ""),
 'zick': ("Zick, A. A., &amp; Homsy, G. M. (1982). Stokes flow through periodic arrays of spheres. <em>Journal of Fluid Mechanics, 115</em>, 13–26.", "https://doi.org/10.1017/S0022112082000627"),
 'menter': ("Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.", "https://doi.org/10.2514/3.12149"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'fluids': ("Bell, C., &amp; contributors. (2016–2026). <em>fluids: Fluid dynamics component of Chemical Engineering Design Library</em> [Python package].", "https://github.com/CalebBell/fluids"),
 'cfdtrust': ("Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).", I + "can-you-trust-cfd-checking-it-against-hand-calculations"),
 'i24': ("Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).", I + "cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers"),
 'i27': ("Lee, Q. F. (2026). A flow solver in the browser: The lattice Boltzmann method behind the live CFD figures. <em>Chmltech Online Journal, 106</em>(27).", I + "a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
}
ABSTRACT = fill("Packed beds are sized with the Ergun equation, which assumes the flow enters evenly. A narrow inlet nozzle breaks that assumption; a rule of thumb accepts it if the bed's pressure drop is about ten times the inlet velocity head. A 1.0 m vessel, with 2.0 m of 3 mm spheres as the base case, was solved in OpenFOAM as a porous zone under a turbulent inlet jet in <<ncomb>> cases. The unevenness at the bed surface depended on the jet's velocity head divided by the bed resistance over one decay length, about a tenth of the vessel diameter, and not on the depth of the bed: beds 0.5, 1 and 2 m deep gave the same <<cov>>. One power law fitted <<ncase>> cases within <<fw>>. The unevenness died out as a one-line theory predicts, below 1% within 0.3 m in every case. For the base vessel a nozzle of about <<dn10>> mm gives 10% unevenness. The rule is for a central inlet. Other published correlations put the bed resistance 9% to 15% below Ergun here, and more for coarse particles, so the rule needs a margin of about 50%.")
BODY = fill(r"""
## Introduction

A packed bed is one of the few pieces of process equipment that a one-line equation describes well. The Ergun equation [@ergun] gives the pressure drop of a dryer, an adsorber, a guard bed or a catalyst bed from the particle size, the voidage and the superficial velocity. It has one quiet assumption: the velocity is the same everywhere across the bed.

Real beds are fed through a nozzle that is much narrower than the vessel. The gas arrives as a jet, and where the jet strikes the bed more gas enters. The part of the bed under the jet then sees a higher velocity, wears faster and breaks through first. Engineers handle this with a distributor, an impingement baffle, a layer of inert balls, or a rule of thumb. One form of the rule says that the bed spreads the flow by itself when its pressure drop is about ten times the inlet velocity head. We have met it often in practice but found no primary source for it.

Computational fluid dynamics (CFD) is an obvious way to look at this, because a bed can be modelled as a porous zone without drawing a single particle. That convenience hides a trap. The porous zone needs a resistance, and the resistance usually comes from the Ergun equation. Agreement between such a model and Ergun then proves only that the numbers were typed in correctly.

The subject is not new. Szekely and Poveromo compared measured flow maldistribution in packed beds with predictions from a vector form of the Ergun equation half a century ago [@szekely]. This paper looks for a quick way to tell whether a given nozzle matters.

This paper asks three questions. What does porous-zone CFD of a packed bed check, and what does it not check? When does an inlet jet matter? And how far into the bed does the unevenness reach? It follows the approach of the earlier papers in this series, which first test CFD against a known answer and then use it [@cfdtrust] [@i24].

## The Hand Method

### 2.1 Pressure drop

The Ergun equation gives the pressure gradient G of a bed of spheres of diameter d and voidage ε at superficial velocity U:

TEX G = a\,U + b\,U^2, \quad a = \frac{150\,\mu\,(1-\varepsilon)^2}{\varepsilon^3 d^2}, \quad b = \frac{1.75\,\rho\,(1-\varepsilon)}{\varepsilon^3 d}

where ρ and μ are the density and viscosity of the fluid. The first term is viscous and dominates at low particle Reynolds number, Re = ρUd/μ; the second is inertial and dominates at high Re.

### 2.2 How fast unevenness dies out

This is a standard linearization, set out here because the result is used later. Suppose the velocity in the bed is almost uniform, with small differences u′ along the bed and v′ across it. Putting these into Eq. (1) and keeping only first-order terms gives Eq. (2): the resistance to a change in axial velocity is a + 2bU, while the resistance to sideways flow is a + bU. With continuity, the pressure disturbance p′ obeys

TEX \frac{1}{a+2bU}\,\frac{\partial^2 p'}{\partial z^2} + \frac{1}{a+bU}\,\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\,\frac{\partial p'}{\partial r}\right) = 0

In a round vessel of radius R with a closed wall, the slowest-fading pattern is a Bessel function of the radius, and every disturbance fades with depth z as

TEX u' \propto e^{-\lambda z}, \qquad \lambda = \frac{3.832}{R}\,\sqrt{\frac{a+2bU}{a+bU}}

The number 3.832 is the first zero of the Bessel function J₁. The square root lies between 1, for viscous flow, and √2, for inertial flow. One decay length, 1/λ, is therefore between 0.09 and 0.13 vessel diameters. It does not depend on the depth of the bed, and it hardly depends on the particles.

This has a direct consequence. The bed can only push back against an uneven inlet through the layer where the flow is still uneven, and that layer is about one decay length deep. The resistance that counts is G/λ, not the pressure drop of the whole bed. That suggests a single number, Eq. (4), for the strength of an inlet jet of velocity U_n:

TEX M = \frac{\tfrac{1}{2}\,\rho\,U_n^2}{G/\lambda}

The rule of thumb uses GL, with L the bed depth, in place of G/λ. The two disagree whenever the bed is much deeper than one decay length, which is almost always.

## The Vessel and the Model

The worked example is a vessel in Vancouver, BC, <<D>> m in diameter with a bed <<L>> m deep of <<dp>> mm spheres at a voidage of <<eps>> (Figure 1, panel a). It treats <<Q>> actual m³/h of nitrogen at 20 °C and 10 bar(a), with ρ = <<rho>> kg/m³ and μ = <<mu>> × 10⁻⁵ Pa·s. The superficial velocity is <<U0>> m/s and Re is <<Re>>. Ergun gives <<G>> kPa/m, or <<dP>> kPa for the bed. The gas enters downward through a 100 mm nozzle at 30 m/s, 300 mm above the bed, and its velocity head is <<q>> kPa. The bed pressure drop is only <<rinv>> times that, so the rule of thumb already warns against this nozzle.

FIG fig1-vessel || (a) The vessel as modelled: a flat-headed vessel with a central inlet nozzle and no distributor. (b) Unevenness of the downward velocity against depth for two nozzle sizes, solved by CFD, with the slope given by Eq. (3). || Panel (a): a vertical vessel section with a narrow nozzle at the top centre, a head space, a deep bed of spheres and an outlet nozzle. Panel (b): two curves falling in straight lines on a logarithmic scale, with dashed theory lines of the same slope beside them. ||

The flow was solved as axisymmetric with the steady porousSimpleFoam solver of OpenFOAM v1912 [@openfoam] and the k–ω SST turbulence model [@menter], which is active in the bed as well as in the open spaces. Gas enters with a flat velocity profile and 5% turbulence, four nozzle diameters upstream of the vessel. The bed is a porous zone with the viscous and inertial coefficients of Eq. (1), acting equally in all directions. The base mesh has <<cm>> cells and takes about two minutes on one processor core; runs went to at least 2,000 iterations. The pressure residual ended below 4 × 10⁻⁴ in every case but one: with the 600 mm head space it stalled at 5 × 10⁻³, although the unevenness no longer changed. Velocities in the bed were taken from the solved face fluxes, not from cell-centre values: at the bed surface the resistance jumps from zero to its full value, and the mean cell-centre velocity there was wrong by about 12%.

Unevenness is reported as the coefficient of variation (CoV) of the downward velocity over the vessel cross-section: its area-weighted standard deviation divided by its mean. The parameters varied were the nozzle (100 to 300 mm), the spheres (1 to 12 mm), the bed depth (0.5 to 2 m), the head space (150 to 600 mm) and the velocity (0.1 to 0.6 m/s), plus a solid round baffle under the nozzle in three cases. One more case, with 0.3 mm spheres at 0.05 m/s, tests the viscous limit.

## What the Porous Model Can and Cannot Check

### 4.1 Two checks that pass

Deep in the 2 m beds the solved pressure gradient equals Ergun's within <<dg>>, and in the short beds, where the fit reaches close to the outlet, within <<dgmax>>. This is worth confirming, because a mistyped coefficient would show here. It says nothing about whether Ergun is right.

The decay rate is a better check, because Eq. (3) was never given to the solver. In the cases that started with less than 20% unevenness, the solved decay rate was within <<lsm>> of Eq. (3). In a viscous case, at Re = <<Rev>>, theory gives <<lvis>> per metre and the solver gave <<lvisc>>. Where the jet was strong the solved decay was up to <<lbg>> faster than Eq. (3), as expected, since the theory assumes small differences and keeps only the slowest pattern.

Refining the mesh changed the unevenness at the bed top from <<mc>> to <<mm>> to <<mf>> with <<cc>>, <<cm>> and <<cf>> cells. The remaining mesh error is two to three percentage points, on the high side, small against the effects described below [@i31].

### 4.2 How good is the Ergun equation itself?

The answer has to come from outside the porous model. Figure 2 (panel a) compares Ergun with four other published correlations at the same voidage, calculated with an open-source library [@fluids]; the oldest is Carman's [@carman]. At the base case they fall <<othh>> to <<othl>> below Ergun. The correlation of Erdim and co-workers, who tested 38 correlations against their own measurements [@erdim], gives <<ed>> at the base case, <<ed1>> at Re = <<Re1>> and <<ed12>> at Re = <<Re12>>. The same authors advise against the Ergun equation above a modified Reynolds number, Re/(1 − ε), of about 500; the base case is at about <<Rem>> and the 12 mm spheres at about <<Rem12>>. Ergun is therefore on the safe side for blower sizing here. It is not on the safe side for the inlet, because a bed with less resistance spreads the jet less. Nor is the direction general. Below a Reynolds number of about 100 the same correlations lie above Ergun, by up to about 12% for three of them and more for Carman's, so in slow or fine-particle beds Ergun is the lower estimate.

FIG fig4-ergun || How far the Ergun equation can be trusted: (a) other published correlations relative to Ergun for a bed at voidage 0.38; (b) resolved flow through three ordered arrays of touching spheres, relative to Ergun at the same voidage. || Panel (a): four curves start about 10 per cent or more above Ergun at low Reynolds number, cross it between 100 and 250, and fall to 25 to 30 per cent below it at high Reynolds number. Panel (b): the simple cubic curve starts near Ergun and falls far below it as the Reynolds number rises; the face-centred curve starts about 28 per cent above and moves towards Ergun; the body-centred curve starts about 5 per cent below Ergun and falls to about 34 per cent below. ||

A second check drops the correlations and resolves the flow between the particles. The lattice Boltzmann method of an earlier paper [@i27], written here in C and in three dimensions, was applied to touching spheres stacked in simple cubic, body-centred cubic and face-centred cubic order. In creeping flow its drag was <<sc>>, <<bcc>> and <<fcc>> from the values of Zick and Homsy [@zick] on the finest grid, so the method can be trusted at that level. Against those same reference values, Ergun's viscous term is <<esc>>, <<ebcc>> and <<efcc>> at the same voidages.

At higher Reynolds number each array behaves differently (Figure 2, panel b). Relative to Ergun, the pressure drop is <<sch>> for the simple cubic array at Re = <<schr>>, <<bch>> for the body-centred array at Re = <<bchr>> and <<fch>> for the face-centred array at Re = <<fchr>>. These runs used 80 cells per unit cube, not the finest grid, and the face-centred value is good only to about 5 to 8 percentage points. A simple cubic stack leaves straight channels along the flow, and a real bed does not. The lesson is that voidage alone does not fix the pressure drop; the arrangement matters too. Ergun's constants are averages over random beds.

Voidage is the other large unknown. Changing it from 0.38 to 0.37 changes the Ergun gradient by <<em1>>, and to 0.36 by <<em2>>. Few plants know the voidage of a loaded bed to two decimal places.

## When the Inlet Jet Matters

### 5.1 The base case

With the 100 mm nozzle the unevenness at the bed surface is <<cov>>. On the axis the gas enters at <<umax>> times the average velocity, and near the edge of the jet's influence at <<umin>> times (Figure 3, panel a). The velocity head of the jet arrives at the bed almost undiminished, because the bed is only three nozzle diameters away.

FIG fig2-fields || The solved flow above and in the top of the bed: (a) the base case; (b) a 300 mm nozzle; (c) the 100 mm nozzle with a 200 mm solid baffle beneath it. Streamlines show the direction of flow. In the bed, colour is the downward velocity divided by its average; above the bed, darker blue is faster gas. The colour scale in the bed stops at 2, although the peak in (a) is <<umax>>, and the blue scale is set separately for each panel. || Three vessel sections. With the narrow nozzle a jet strikes the centre of the bed and a red high-velocity core reaches about 0.06 metres into it. With the wide nozzle the bed is almost uniform in colour. With the baffle the jet turns outward, runs to the wall and enters the bed at its edge. ||

The unevenness is short-lived. It falls below 1% at a depth of <<z1>> mm. A front moving down the bed, such as the edge of the saturated zone in an adsorber, runs ahead in the fast core. Its speed is proportional to the local velocity u, so its lead over the average front is the depth integral of 1 − U/u, which is <<lead>> mm on the axis. That is the depth of bed lost at the centre: about <<lpc2>> of a 2 m bed, but <<lpc05>> of a bed 0.5 m deep.

### 5.2 Bed depth does not help

Table 1 lists the main cases. The three bed depths stand out. The bed 0.5 m deep has a pressure drop less than the inlet velocity head, and the 2 m bed has <<rinv>> times the velocity head, yet the unevenness at the surface is the same <<cov>>. A deeper bed raises the total pressure drop, and so appears to satisfy the rule of thumb better, without changing the flow at the top at all.

Plotted against the whole-bed ratio, the shallower beds fall away from the rest (Figure 4, panel a). Plotted against M the cases fall near one line (Figure 4, panel b). A power law fits the <<ncase>> cases with a 300 mm head space and a 2 m bed:

TEX \mathrm{CoV} = <<A>>\, M^{<<n>>}

The largest error of the fit is <<fw>>, over M from <<Mmin>> to <<Mmax>>. The exponent is a fit to these runs, not a derived result. Two groups sit outside it. The viscous case, at M = 0.006, was left out; it gave <<vcov>> where Eq. (5) would give <<vfit>>, so the fit should not be used below its range. The 600 mm head space with the narrow nozzle is over-predicted by <<shead>>.

A wide nozzle and a small M usually come together, so the fit could hide an effect of nozzle size. Three cases separate the two. At M close to 2, nozzles of 100, 136 and 200 mm gave <<same>>. M therefore does most of the work, and nozzle size at a fixed M changes the answer by a few points. The fit tends to be low, by 9% to 16%, where coarse spheres meet a wide nozzle, which is where a designer is likely to use it.

FIG fig3-collapse || Unevenness at the bed top for the cases without a baffle, except the viscous case: (a) against the inlet velocity head divided by the whole-bed pressure drop, with the rule of thumb marked; (b) against M, the velocity head divided by the bed resistance over one decay length, with the fit of Eq. (5). || Panel (a): most points rise together, but three points joined by a line show the same unevenness for beds of three depths. Panel (b): the same points lie close to one straight dashed line on logarithmic axes. ||

TABLE The inlet jet and the bed: main cases. M is Eq. (4). Depth to 1% is where the unevenness falls below 1%; lead is the bed depth lost at the fastest point, which is the axis except with the baffle, where it is the wall. ΔP ÷ head is the bed pressure drop over the inlet velocity head. The base case has a 100 mm nozzle, 3 mm spheres, a 2 m bed, a 300 mm head space and U = 0.3 m/s; each other case changes only the item named. All <<ncomb>> cases are in the model package.
| Case | Nozzle (m/s) | ΔP ÷ head | M | CoV at top | Peak ÷ mean | To 1% (mm) | Lead (mm) |
<<rows>>

### 5.3 What does help

A wider nozzle works best, because the velocity head falls with the fourth power of its diameter. Going from 100 to 200 mm cuts the unevenness from <<cov>> to <<covn2>>, and 300 mm cuts it to <<covn3>>.

Head space does little. Moving the nozzle from 150 to 600 mm above the bed changes the unevenness from <<hs15>> to <<hs60>> with the 100 mm nozzle, and from <<h215>> to <<h260>> with the 200 mm nozzle. A turbulent jet needs many diameters to slow down, and vessels are not built that tall.

A solid baffle under the nozzle removes the central peak but not all of the unevenness. With baffles of 150 to 300 mm the CoV was <<bcov>>, because the deflected gas runs out to the vessel wall, turns down and enters the bed there. The peak fell to <<bmax>> times the average and the lead to <<blead>> mm. The baffles cut the harm more than the CoV suggests.

Smaller particles in the top layer help and larger ones hurt. A layer of large inert balls, often added to hold the bed down, has little resistance, so it cannot spread the jet by itself. Its value is mechanical.

## A Practical Rule

For a central inlet the results reduce to a short check that needs no CFD.

- Calculate the Ergun gradient G at the design velocity.
- Take one decay length as a tenth of the vessel diameter. The resistance that counts is G × 0.1D.
- Divide the inlet velocity head by it. The result is M, about 6% below the full Eq. (4) for most gas beds.
- If M is below about <<M10>>, the unevenness at the bed top is about 10% or less. Below <<M05>> it is about 5% or less. Above <<M20>> it exceeds 20%, and a wider nozzle, a baffle or a distributor is worth its cost.
- The effect is confined to about the top 0.3 vessel diameters. If that depth is a small part of the bed, the loss may be acceptable.

For the base vessel this gives M = <<M01>>, and Eq. (4) gives <<M>>. A 10% unevenness needs a nozzle of about <<dn10>> mm, with an inlet velocity of <<un10>> m/s, and 5% needs <<dn5>> mm. The rule of ten velocity heads would accept a nozzle of about <<dnr>> mm. Solved directly, that nozzle gives an unevenness of <<d136>> and a peak of <<u136>> times the average.

The rule needs a margin. Eq. (5) was up to <<under>> below the solved value, and the bed resistance is itself uncertain. With the lower resistance of Erdim and co-workers, M for the base case rises from <<M>> to <<EM>> and the unevenness from Eq. (5) to <<Ecov>>. Because the unevenness varies as M to the power 0.62, a shortfall of <<under>> in Eq. (5) needs about 30% on M, and the lower bed resistance adds about 14% for 3 mm spheres and 32% for 12 mm spheres. Together they call for a margin of about 50% on M for the base bed and about 75% for the coarsest one, which means a nozzle about 11% or 15% wider. For 10% unevenness in the base vessel that is about 227 mm, not <<dn10>> mm.

CALLOUT With a central inlet, the bed resists uneven flow only through its top tenth of a diameter. Compare the inlet velocity head with the pressure drop of that layer, not of the whole bed.

### 6.1 A version with no fluid properties

When the inertial term dominates, which holds for most gas beds at industrial velocities, the density and the velocity cancel out of Eq. (4). Putting the inertial limits of Eqs. (1) and (3) into it gives Eq. (6), with D the vessel diameter and D_n the nozzle diameter:

TEX M \approx 3.10\,\frac{\varepsilon^3}{1-\varepsilon}\,\frac{d}{D}\left(\frac{D}{D_n}\right)^4

For the base vessel Eq. (6) gives <<Mi>> against <<M>> from the full calculation. It is slightly higher because it leaves out the viscous resistance. That small difference does not cover the error in Ergun or in Eq. (5), so the same margin applies. The nozzle needed for a given unevenness then depends only on the size of the particles relative to the vessel (Table 2). Changing the flow or the pressure does not change it: a higher flow raises the velocity head and the bed resistance together.

TABLE Smallest nozzle-to-vessel diameter ratio for a target unevenness at the bed top, from Eqs. (5) and (6) at a voidage of 0.38. No distributor, central inlet, no margin included. Ratios above 0.30 are beyond the widest nozzle solved.
| Vessel diameter ÷ particle diameter | 5% unevenness | 10% unevenness | 20% unevenness |
<<rows2>>

The fourth root in Eq. (6) makes the answer forgiving. Particles sixteen times larger need a nozzle only twice as wide. A nozzle of a fifth of the vessel diameter keeps the unevenness near 10% for a vessel about 400 particles across, and a quarter does so for one about 170 across. Multiply the ratios of Table 2 by about 1.1, or 1.15 for coarse particles, to include the margin.

### 6.2 What the rule does not cover

Two kinds of maldistribution need a different treatment. The first is uneven packing. A region at a voidage of 0.40 in a bed at 0.38 carries <<loose>> more flow for the full depth of the bed, because both regions share the same pressure drop, and nothing makes that difference fade. Careful loading matters more than the nozzle in a deep bed. The second is flow along the wall, where the voidage is higher; it changes the pressure drop of beds only a few particles across [@eisfeld], and here the vessel is over 300 across.

## Limits

- **The bed resistance is an input.** The porous model spreads the flow according to Ergun. If the true gradient is 15% lower, M is about 18% higher and the unevenness about 11% higher.
- **The coefficients are measured for uniform flow.** Using them where the velocity changes over a few particle diameters is an extrapolation. The jet core in the base case is about 30 particles across; with 12 mm spheres it is about eight, and that case should be read as a trend only.
- **The bed is rigid.** A strong jet can move particles and dig a crater. The model cannot show this, and a peak of six times the average velocity is a warning in itself. A bed fed from below would need a separate check that the local velocity stays under the fluidization velocity, which the peak could exceed long before the average does.
- **The geometry is simple.** The vessel has flat heads and a central nozzle. A dished head or an internal pipe will change the constant in Eq. (5). A side inlet needs a different rule. It excites a pattern that is not symmetric and fades about half as fast (1.841 in place of 3.832), so the decay length is about 0.2 vessel diameters, the affected depth roughly doubles and Eq. (5) does not apply.
- **The inlet profile matters to the peak.** With the rounded profile of a developed pipe flow in place of the flat one, the peak rose from <<umax>> to <<up7>> times the average and the unevenness from <<cov>> to <<cp7>>.
- **No measured velocity profile was used.** The decay rate was checked against theory, and Ergun against other correlations and resolved flow. The CoV values themselves are predictions.

## Conclusions

- Porous-zone CFD returned the Ergun gradient, as it must. That checks the set-up, not the bed: other correlations differ from Ergun by <<othh>> to <<othl>> at the base case.
- Unevenness from a central inlet jet fades exponentially, with a decay length of about a tenth of the vessel diameter. The solved decay agreed with a one-line theory within <<lsm>> for mild inlet jets.
- The strength of the inlet effect is set by M, the velocity head divided by the bed resistance over one decay length. Bed depth had no effect on the unevenness at the bed top.
- The rule of ten velocity heads can mislead for deep beds. For the 2 m bed studied here it would accept an unevenness of <<d136>>.
- For inertial beds the nozzle ratio needed depends only on the ratio of particle to vessel diameter, not on the gas, the flow or the pressure.
- Widening the nozzle was the most effective remedy, a baffle removed most of the central peak, and extra head space did little.

## Data and Code

All case files, the run and post-processing scripts, the lattice Boltzmann program and the results behind every figure and table are in the model package for this paper. Everything runs on free software.
""")

DOWNLOADS = [dict(file="chmltech-packed-bed-cfd-model.zip", label="Model package", note="Case set-up for OpenFOAM v1912, run and post-processing scripts, the lattice Boltzmann program, each case's results and trimmed logs, with README")]
_SYM = {"G/λ": r"\(G/\lambda\)", "1/λ": r"\(1/\lambda\)", "U_n": r"\(U_n\)", "u′": r"\(u'\)", "v′": r"\(v'\)", "p′": r"\(p'\)", "a + 2bU": r"\(a+2bU\)", "a + bU": r"\(a+bU\)", "D_n": r"\(D_n\)", "0.1D": r"\(0.1D\)"}
BODY = "\n".join(l if l.startswith(("TEX ", "FIG ")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
