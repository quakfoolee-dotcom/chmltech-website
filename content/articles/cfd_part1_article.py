"""CFD series, Part 1: what CFD is, and when it is worth paying for (V5.88).

Figure 2 is the live lattice Boltzmann solver (assets/js/cfd-lbm.js + cfd1.js). The numbers quoted from it come from
the Node runs of the same engine in content/cfd/part1/ (strouhal.js -> run_*.json); see content/cfd/part1/RESULTS.md.

Usage:  python3 content/articles/cfd_part1_article.py
        (then the lead runs add_article.py and series_labels.py)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sizing_articles import (fig3d, svg, fig, txt, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE, GREENF,
                             eq, im, mathjs, Z5, Z6, Z7)
from feed_articles import nowrap

DATE = "2026-11-29"
SER = {"name": "CFD series", "part": 1, "of": 6}
SLUG = "what-cfd-is-and-when-it-is-worth-paying-for"
P = {1: SLUG, 2: "how-to-read-a-cfd-result-contours-vectors-and-streamlines",
     3: "the-cfd-mesh-why-the-same-problem-gives-different-answers", 4: "turbulence-models-in-plain-language",
     5: "can-you-trust-cfd-checking-it-against-hand-calculations", 6: "buy-outsource-or-build-what-cfd-costs-a-small-company"}
PL = lambda n: f'<a href="{P[n]}.html">Part&nbsp;{n}</a>'
RUNS = os.path.join(HERE, "..", "cfd", "part1")
CSSL = '<link rel="stylesheet" href="../assets/css/cfd1.css">'


def run(name):
    return json.load(open(os.path.join(RUNS, name + ".json")))


R20, R12, R12W, R40 = run("run_D20_H8"), run("run_D12_H8"), run("run_D12_H16"), run("run_D12_H8_Re40")


def st_will(re):
    """Williamson (1988), parallel shedding of a circular cylinder, 49 < Re < 178."""
    return -3.3265 / re + 0.1816 + 1.6e-4 * re


ST_REF = st_will(100)
def gapc(r): return r["St"] * (1 - r["blockage"])       # rough blockage correction: speed through the gaps, U / (1 - b)
ERR20 = (gapc(R20) / ST_REF - 1) * 100
# extrapolation to zero blockage, linear in the blockage ratio, from the two channel heights on the same 12-point grid
def extrap(k): return R12W[k] - (R12[k] - R12W[k]) / (R12['blockage'] - R12W['blockage']) * R12W['blockage']
ST0, CD0 = extrap('St'), extrap('Cd')
ERR0 = (ST0 / ST_REF - 1) * 100
CD_OPEN = 1.33          # Posdziech and Grundmann (2007), unconfined 2D cylinder at Re 100
CD_GRID = (R20['Cd'] / R12['Cd'] - 1) * 100
def f3(x): return f"{x:.3f}"
def pc(x): return f"{x:g}"
def sg(x): return f"{x:+.1f}".replace("-", "−")


# ───────────────────────── Figure 1: the CFD workflow ─────────────────────────
def head(x, y, d, col=NAVY):
    """Arrowhead with its tip at (x, y), pointing d = 'r' | 'u'. Lines stop at the midpoint of its flat base."""
    if d == "r": pts = f"{x},{y} {x - 9},{y - 5} {x - 9},{y + 5}"
    else: pts = f"{x},{y} {x - 5},{y + 9} {x + 5},{y + 9}"
    return f'<polygon points="{pts}" fill="{col}"/>'


def fig_workflow():
    names = [("Geometry", "the fluid space"), ("Mesh", "small cells"), ("Physics", "equations, models"),
             ("Boundaries", "inlets, walls"), ("Solve", "to convergence"), ("Check", "and report")]
    w, h, gap, x0, y0 = 124, 64, 22, 10, 30
    s = ""
    for i, (a, b) in enumerate(names):
        x = x0 + i * (w + gap); fill = GREENF if i == 5 else PALE
        s += f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#9AB0C8"/>'
        s += txt(x + w / 2, y0 + 27, f"{i + 1}. {a}", "middle", NAVY, 13.5, True) + txt(x + w / 2, y0 + 46, b, "middle", MUTED, 12)
        if i < 5:
            xa, xb, yc = x + w, x + w + gap, y0 + h / 2
            s += f'<line x1="{xa}" y1="{yc}" x2="{xb - 9}" y2="{yc}" stroke="{NAVY}" stroke-width="1.6"/>' + head(xb, yc, "r")
    # feedback: from the bottom of Check, down, left, up into the bottom of Mesh (right angles, head on the last leg)
    xc, xm, yb, yl = x0 + 5 * (w + gap) + w / 2, x0 + (w + gap) + w / 2, y0 + h, y0 + h + 40
    s += (f'<path d="M{xc},{yb} V{yl} H{xm} V{yb + 9}" fill="none" stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="5 4"/>'
          + head(xm, yb, "u", ORANGE))
    s += txt((xc + xm) / 2, yl + 18, "Not converged, or the answer fails a check: refine the mesh or the models and solve again", "middle", ORANGE, 12.5, True)
    W = x0 * 2 + 6 * w + 5 * gap
    return svg("Flow chart of a CFD study in six steps from left to right: 1 geometry, the space the fluid occupies; 2 mesh, "
               "dividing that space into small cells; 3 physics, the equations and models; 4 boundaries, the inlets, outlets and walls; "
               "5 solve, iterating until the answer stops changing; 6 check and report. A dashed orange arrow runs back from check "
               "to mesh: if the solution has not converged or the answer fails a check, refine the mesh or the models and solve again.",
               W, 168, s, minw=620)


# ───────────────────────── Figure 3: the solver against measurements ─────────────────────────
def fig_strouhal():
    x0, x1, yb, yt = 70, 690, 250, 30
    re_lo, re_hi, st_lo, st_hi = 30, 180, 0.10, 0.20
    X = lambda r: x0 + (r - re_lo) / (re_hi - re_lo) * (x1 - x0)
    Y = lambda v: yb - (v - st_lo) / (st_hi - st_lo) * (yb - yt)
    s = ""
    for v in (0.10, 0.12, 0.14, 0.16, 0.18, 0.20):
        s += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="{LINE}"/>' + txt(x0 - 8, Y(v) + 4, f"{v:.2f}", "end", MUTED, 12)
    for r in (40, 60, 80, 100, 120, 140, 160, 180):
        s += txt(X(r), yb + 18, str(r), "middle", MUTED, 12)
    s += f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{MUTED}"/>'
    # the band below the onset of shedding
    s += f'<rect x="{X(re_lo):.1f}" y="{yt}" width="{X(47) - X(re_lo):.1f}" height="{yb - yt}" fill="#EEF2F6"/>'
    s += txt(X(38.5), yt + 18, "No", "middle", MUTED, 12, True) + txt(X(38.5), yt + 33, "shedding", "middle", MUTED, 12, True)
    s += txt(X(38.5), yt + 48, "below 47", "middle", MUTED, 12)
    pts = " ".join(f"{X(r):.1f},{Y(st_will(r)):.1f}" for r in range(49, 179, 3))
    s += f'<polyline points="{pts}" fill="none" stroke="{NAVY}" stroke-width="2.2"/>'
    s += txt(X(152), Y(st_will(152)) + 24, "Experiments (Williamson 1988)", "middle", NAVY, 12.5, True)
    # measured points: raw (open circles) and gap-corrected (filled), for the three runs at Re 100, side by side
    for dx, r, lab in ((-9, R12, "12"), (0, R20, "20"), (9, R12W, "12w")):
        xr = X(100) + dx
        s += f'<circle cx="{xr:.1f}" cy="{Y(r["St"]):.1f}" r="5" fill="#fff" stroke="{ORANGE}" stroke-width="2"/>'
        s += f'<circle cx="{xr:.1f}" cy="{Y(gapc(r)):.1f}" r="5" fill="{GREEND}"/>'
    s += txt(X(100) + 16, Y(0.1955), "This solver, as measured", "start", ORANGE, 12.5, True) + txt(X(100) + 16, Y(0.1955) + 15, "in a blocked channel", "start", ORANGE, 12.5, True)
    s += txt(X(100) + 34, Y(gapc(R20)) + 36, "Gap-speed correction", "start", GREEND, 12.5, True)
    xd, yd = X(100) + 22, Y(ST0)
    s += f'<path d="M{xd},{yd - 7} L{xd + 7},{yd} L{xd},{yd + 7} L{xd - 7},{yd} Z" fill="{NAVY}"/>'
    s += txt(xd + 12, yd + 16, "Extrapolated to no blockage", "start", NAVY, 12.5, True)
    s += f'<circle cx="{X(40):.1f}" cy="{yb - 8}" r="5" fill="#fff" stroke="{MUTED}" stroke-width="2"/>'
    s += txt(X(40) + 10, yb - 4, "Re 40: steady", "start", MUTED, 12)
    s += txt(x0, 16, "Strouhal number St = f d / U", "start", NAVY, 12.5, True)
    s += txt((x0 + x1) / 2, yb + 38, "Reynolds number", "middle", NAVY, 12.5, True)
    return svg(f"Chart of Strouhal number against Reynolds number for a circular cylinder. The measured curve of Williamson (1988) rises "
               f"from about 0.12 at a Reynolds number of 50 to about 0.19 at 180, with no shedding below 47. At a Reynolds number of 100 the "
               f"lattice Boltzmann solver gives {f3(R20['St'])} in a channel blocked {pc(R20['blockage'] * 100)}%, above the curve's {f3(ST_REF)}; "
               f"corrected with the gap speed it gives {f3(gapc(R20))}, and extrapolated to no blockage from two channel heights {f3(ST0)}. At 40 the solver's wake stays steady, as it should.",
               720, 300, s, minw=560)


def part1():
    tab_runs = "".join(
        f'<tr><td>{r["D"]} points across, channel {r["HD"]:.0f}&nbsp;d high</td><td class="num">{pc(r["blockage"] * 100)}%</td>'
        f'<td class="num">{f3(r["St"])}</td><td class="num">{f3(gapc(r))}</td><td class="num">{sg((gapc(r) / ST_REF - 1) * 100)}%</td>'
        f'<td class="num">{r["Cd"]:.2f}</td></tr>' for r in (R12, R20, R12W))
    series = "".join(f'<tr><td class="nw">{PL(n)}</td><td>{t}</td><td>{q}</td></tr>' for n, t, q in (
        (1, "What CFD is, and when it is worth paying for", "Should we use CFD for this at all?"),
        (2, "How to read a CFD result: contours, vectors and streamlines", "What is this colourful picture actually telling me, and what does it hide?"),
        (3, "The mesh: why the same problem gives different answers", "Is the answer a property of the flow or of the mesh?"),
        (4, "Turbulence models in plain language", "Which model was used, and how far off can it be?"),
        (5, "Can you trust it? Checking CFD against hand calculations", "Does it agree with the equations I already trust?"),
        (6, "Buy, outsource or build: what CFD costs a small company", "Which way of getting CFD pays for itself?")))
    body = f"""{CSSL}
<p>Sooner or later a CFD picture lands on a process engineer's desk: a tank full of rainbow colours, arrows swirling round an impeller, a pipe glowing red at the elbow. Sometimes it comes with a quote for a study. The questions are always the same. What is this, how much should I believe it, and was it worth paying for?</p>
<p>This six-part series answers those questions for engineers at small and mid-sized companies who buy, commission or read CFD rather than write solvers. This first part explains what CFD actually does, lets you run a real flow solver in the page, and sets out where CFD earns its cost in a process plant and where a hand calculation or a test is the better buy.</p>
<h2>What CFD is</h2>
<p><strong>Computational fluid dynamics</strong> (CFD) is the solution of the equations of fluid flow by computer, on a model of the space the fluid occupies. The equations are not new. They are the conservation laws every process engineer learned: mass, momentum and energy, written for every point in the fluid instead of for a whole vessel.</p>
<p>For a liquid of constant density, conservation of mass says that what flows into any small region must flow out:</p>
{eq(r"\nabla \cdot \mathbf{u} = 0")}
<p>Conservation of momentum, the Navier–Stokes equation, is Newton's second law for a small parcel of fluid. The parcel accelerates because of pressure differences, viscous friction and gravity:</p>
{eq(r"\rho \left( \frac{\partial \mathbf{u}}{\partial t} + \mathbf{u} \cdot \nabla \mathbf{u} \right) = -\nabla p + \mu \nabla^{2} \mathbf{u} + \rho \mathbf{g}")}
<p>And conservation of energy carries heat with the flow and conducts it through the fluid:</p>
{eq(r"\rho\, c_p \left( \frac{\partial T}{\partial t} + \mathbf{u} \cdot \nabla T \right) = k \nabla^{2} T + \dot{q}")}
<p>Here {im(r"\mathbf{u}")} is the velocity, {im("p")} the pressure, {im("T")} the temperature, {im(r"\rho")}, {im(r"\mu")}, {im("c_p")} and {im("k")} the density, viscosity, heat capacity and thermal conductivity, and {im(r"\dot{q}")} any heat released, by a reaction for example. Apart from a few textbook cases, nobody can solve these equations on paper for a real geometry. CFD solves them approximately, by brute force.</p>
<h2>The six steps of a CFD study</h2>
{fig(fig_workflow(), 1, "The six steps of a CFD study. The loop back from the check is normal, not a failure: most studies go round it more than once.")}
<ol>
<li><strong>Geometry.</strong> The space the fluid occupies, taken from drawings or a 3D model: the inside of the tank, not the steel. Small details that do not affect the flow, such as bolt heads, are left out; details that do, such as baffles and nozzles, must stay in.</li>
<li><strong>Mesh.</strong> That space is divided into small cells, from tens of thousands for a simple 2D case to tens of millions for a large 3D one. The equations are solved as a balance on every cell. Cells must be small where the flow changes quickly, near walls and in shear layers. {PL(3)} shows how much the answer can depend on this step.</li>
<li><strong>Physics.</strong> Which equations and models: steady or changing with time, heat transfer or not, and above all how turbulence is represented. Almost every flow in a plant is turbulent, and the eddies are far too small to resolve, so a turbulence model stands in for them. {PL(4)} explains the common ones.</li>
<li><strong>Boundary conditions.</strong> What happens at the edges: flow or pressure at each inlet and outlet, wall temperatures or heat fluxes, the speed of a rotating impeller. A CFD answer is only as good as these numbers, and they come from the process engineer, not the CFD analyst.</li>
<li><strong>Solve.</strong> The solver iterates until the balances close on every cell and the results stop changing. That is called <strong>convergence</strong>, and it is checked with the residuals (the imbalance left in the equations) and with the quantities of interest themselves.</li>
<li><strong>Check and report.</strong> Does the answer agree with a hand calculation, a correlation, plant data or a test? Does it change when the mesh is refined? {PL(5)} shows how to run these checks.</li>
</ol>
<p>What comes out is a <strong>field</strong>: the velocity, pressure, temperature and, if asked for, concentration at every cell. From the field come the numbers an engineer actually wants: a pressure drop, a heat transfer coefficient, a blend time, a force on a baffle, the temperature of the hottest spot. {PL(2)} shows how to read the pictures that are made from the field and what each kind hides.</p>
<h2>A flow solver you can watch</h2>
<p>The best way to see what a solver does is to watch one. Figure&nbsp;2 runs the <strong>lattice Boltzmann method</strong>, a CFD method that suits a web page because every grid point does the same simple update. Instead of solving the Navier–Stokes equation directly, it tracks packets of fluid streaming between neighbouring grid points and colliding at each one. Summed at each grid point, the packets give the density and velocity there, and at low speeds these obey the same mass and momentum balances as the Navier–Stokes equation. Most commercial and open-source CFD codes, such as Ansys Fluent, Simcenter STAR-CCM+ and OpenFOAM, use the finite volume method instead, but the steps of Figure&nbsp;1 are the same.</p>
<p>The flow past an object is governed by one number, the <strong>Reynolds number</strong>: the ratio of the fluid's inertia to its viscous friction, based on the object's size {im("d")} and the approach speed {im("U")}:</p>
{eq(r"Re = \frac{\rho\, U\, d}{\mu}")}
<p>At low Reynolds numbers the liquid creeps round the object and closes up behind it. As the Reynolds number rises, two vortices form in the wake and stay there. Above about 47 for a cylinder, the wake becomes unstable: it swings from side to side and sheds vortices of alternating spin, a pattern called the von Kármán vortex street. The shedding frequency {im("f")} is described by the <strong>Strouhal number</strong>:</p>
{eq(r"St = \frac{f\, d}{U}")}
{fig3d("cfd1")}
<h2>Does the little solver get it right?</h2>
<p>A picture that moves the right way is not proof. The test is a number that has been measured. For a circular cylinder at a Reynolds number of 100, careful wind tunnel and water channel experiments give a Strouhal number of {f3(ST_REF)} (Williamson, 1988). The same solver code as in Figure&nbsp;2 was run outside the browser, on the browser's grid, on a finer one and in a channel twice as high, for 200 times the time the flow takes to pass the cylinder, and the shedding frequency was read from the spectrum of the side-to-side force on it over the second half of each run:</p>
<table>
<tr><th>Grid</th><th class="num">Blockage</th><th class="num">St, as measured</th><th class="num">St, gap-speed corrected</th><th class="num">Against experiment</th><th class="num">Drag coefficient</th></tr>
{tab_runs}
</table>
{fig(fig_strouhal(), 3, f"The solver's Strouhal number at a Reynolds number of 100 against the experimental curve of Williamson (1988), with the three grids of the table side by side. The open circles are the values as measured in the channel; the filled circles are corrected for the blockage by using the speed through the gaps beside the cylinder; the diamond is the value extrapolated to no blockage from the two channel heights. At a Reynolds number of 40 the solver's wake stays steady, as the experiments say it should.")}
<p>As measured, the solver's frequency is too high: {f3(R20["St"])} against {f3(ST_REF)}. That is not a bug in the method but a difference in the problem. The simulated cylinder sits in a channel it blocks by {pc(R20["blockage"] * 100)}%, and the liquid squeezing through the gaps beside it speeds up and sheds faster than in open water. Using the speed through the gaps as the reference, a common and simple blockage correction, brings the value to {f3(gapc(R20))}, {abs(ERR20):.1f}% below the experiment: the simple correction slightly over-corrects. In a channel twice as high, blocked only {pc(R12W["blockage"] * 100)}%, the measured value is already lower, {f3(R12W["St"])}. A better comparison uses the two channel heights: extrapolating the measured values to zero blockage gives {f3(ST0)}, within {abs(ERR0):.1f}% of the experiment. The 12-point and 20-point grids give the same frequency, so the frequency no longer depends on the grid. At a Reynolds number of 40, below the onset of shedding, the solver's wake settles and stays steady, as it should: its side-force coefficient swings by only {R40["ClAmp"]:.3f}, against {R12["ClAmp"]:.2f} at 100 on the same grid. The drag coefficients in the table are higher than the {CD_OPEN:.2f} computed for a cylinder in open flow (Posdziech and Grundmann, 2007), mostly because of the blockage: extrapolated to zero blockage the solver gives about {CD0:.2f}. The drag also still changes by {CD_GRID:.0f}% between the two grids, while the frequency does not.</p>
<p>That is the whole of CFD practice in miniature. A believable result came from a known method, a fine enough grid, a run long enough to settle, and a comparison with measurements that made the difference between the simulated and the real problem plain. Remove any one of them and the result is only a picture.</p>
<p>Two limits are worth stating. The demonstration is two-dimensional and laminar. Real flows past a cylinder become three-dimensional above a Reynolds number of about 190, and the flows in a plant are far beyond that: water at 2&nbsp;m/s past a 25&nbsp;mm thermowell is at a Reynolds number of about 50,000, with a turbulent wake. Solving those flows needs a turbulence model and a 3D mesh, which is what the rest of this series is about. The Strouhal number itself still matters there: the thermowell standard ASME PTC 19.3 TW uses it to check that the shedding frequency stays clear of the thermowell's natural frequency.</p>
<h2>Where CFD pays in a process company</h2>
<p>CFD is worth paying for when three things are true together: the geometry or the flow is too unusual for a correlation, a decision with real money on it depends on the answer, and the inputs are known well enough for the answer to mean something. The jobs where that tends to happen in a small process plant:</p>
<table>
<tr><th>Job</th><th>What CFD answers</th><th>A hand calculation is usually enough when</th></tr>
<tr><td>Mixing and blending</td><td>Dead zones, blend time and solids suspension in a tank with odd internals, a non-standard impeller or a thick liquid; whether a feed point short-circuits to the outlet</td><td>The tank is standard (baffled, one standard impeller, thin liquid) and power and blend time correlations apply, as in the <a href="{Z7}.html">agitator article</a></td></tr>
<tr><td>Heat transfer</td><td>Hot spots, local wall temperatures and the coefficient in a jacket, coil or exchanger the correlations do not cover; cooling of a reactor if agitation stops</td><td>The duty and coefficients come from standard geometry, as in the <a href="{Z6}.html">reactor jacket article</a></td></tr>
<tr><td>Pressure drop and flow sharing</td><td>How flow splits between the branches of a manifold, distributor or sparger; the loss through a one-off fitting or an inlet device</td><td>The line is straight pipe and standard fittings, as in the <a href="{Z5}.html">line sizing article</a></td></tr>
<tr><td>Troubleshooting</td><td>Why one tube erodes, one nozzle vibrates or one product batch runs hot, when the plant shows the symptom but not the cause</td><td>Plant measurements already point to the cause</td></tr>
<tr><td>Scale-up</td><td>Whether local conditions (shear, mixing time, temperature spread) stay the same from pilot to commercial size</td><td>The process is not sensitive to local conditions, or the classical scale-up rules hold</td></tr>
<tr><td>Safety and ventilation</td><td>Gas dispersion in a building, fume extraction, the spread of a release</td><td>A specialist consequence model is the accepted method; these studies are usually bought from specialists</td></tr>
</table>
<h2>Where a hand calculation or a test is better</h2>
<p>CFD is the wrong tool more often than the brochures suggest.</p>
<ul>
<li><strong>When a good correlation exists.</strong> Straight pipe, standard fittings, shell-and-tube exchangers and baffled tanks with standard impellers have correlations fitted to thousands of measurements. A CFD study of them costs more and is usually no more accurate.</li>
<li><strong>When the inputs are unknown.</strong> If the viscosity of a slurry, the kinetics of a reaction or the actual feed rate is a guess, a detailed simulation turns that guess into a detailed wrong answer. Measure the property first.</li>
<li><strong>When the physics is beyond the models.</strong> Boiling, foaming, slurries near settling, crystallization, polymer melts and fast reactions can all be simulated, but the models carry large uncertainties and need validation data. A pilot test often gives the answer faster and with more confidence.</li>
<li><strong>When the answer is needed today.</strong> A screening estimate in an afternoon beats a perfect simulation in three weeks if the decision is being made on Friday.</li>
<li><strong>When the result cannot be checked.</strong> A CFD answer that nothing can confirm should carry little weight in a decision.</li>
</ul>
<h2>Five questions before paying for CFD</h2>
<table>
<tr><th>Question</th><th>If yes</th><th>If no</th></tr>
<tr><td>1. Is there a correlation or standard method for this geometry and flow?</td><td>Start with it; use CFD only if the result is marginal</td><td>CFD is a candidate</td></tr>
<tr><td>2. Will the answer change a decision worth several times the cost of the study?</td><td>CFD is a candidate</td><td>Stop: the study cannot pay for itself</td></tr>
<tr><td>3. Are the fluid properties and boundary conditions known?</td><td>CFD is a candidate</td><td>Measure them first, or the study rests on a guess</td></tr>
<tr><td>4. Is the physics within what models handle well (single-phase, turbulent, heat transfer)?</td><td>CFD is a candidate</td><td>Plan validation data, or test instead</td></tr>
<tr><td>5. Can the result be checked against a hand calculation, plant data or a test?</td><td>Go ahead, and write the check into the scope</td><td>Add a check, or treat the result as indicative only</td></tr>
</table>
<p>A study that passes all five is likely to be worth its cost. One that fails question 2 or 3 almost never is. {PL(6)} puts numbers on the cost side and compares buying software, using cloud CFD, outsourcing to a consultant and building the skill in-house.</p>
<h2>What to ask anyone who sells you a CFD study</h2>
<ul>
<li>What exactly is the question, and which number in the report answers it?</li>
<li>How large was the mesh, and does the answer change when the mesh is refined? ({PL(3)})</li>
<li>Which turbulence model was used, and why that one? ({PL(4)})</li>
<li>How was convergence judged?</li>
<li>Where did each boundary condition come from?</li>
<li>What was the result compared against, and how close was it? ({PL(5)})</li>
</ul>
<p>A good analyst answers all six without hesitation, and the answers belong in the report.</p>
<h2>The series</h2>
<table>
<tr><th>Part</th><th>Topic</th><th>The question it answers</th></tr>
{series}
</table>
<p>A note on two earlier articles. Both 3D models now show solved fields that use the methods of this series. The model in the <a href="{Z7}.html">agitator</a> article shows the flow solved in <a href="cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers.html">Chmltech Online Journal Vol.&nbsp;106, Issue&nbsp;24</a>. The model in the <a href="{Z6}.html">reactor jacket</a> article shows that batch flow and, for each jacket type, the cooling water speed, temperature and local coefficient solved in <a href="heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations.html">Issue&nbsp;26</a>, on short repeating sections with idealized geometry; the dimple result there is not validated.</p>
<h2>Key points</h2>
<ul>
<li>CFD solves the conservation equations for mass, momentum and energy on a mesh of small cells. It needs a geometry, a mesh, physics models, boundary conditions and a converged solution, and its answer must be checked.</li>
<li>The output is a field of velocity, pressure and temperature, from which come the numbers that matter: pressure drop, heat transfer, blend time, forces, hot spots.</li>
<li>Even a small solver can match experiment, here a Strouhal number within {abs(ERR0):.1f}% of experiment once the blockage is accounted for, but only when the simulated problem and the real one are compared with care.</li>
<li>CFD pays when the geometry is unusual, the decision is worth much more than the study, and the inputs are known. Otherwise a correlation, a measurement or a pilot test is the better buy.</li>
<li>Before paying for a study, ask for the mesh check, the turbulence model, the convergence test, the source of every boundary condition and the comparison with something trusted.</li>
</ul>
<h2>References</h2>
<ul class="refs">
<li>Williamson, C.H.K. (1988). Defining a universal and continuous Strouhal–Reynolds number relationship for the laminar vortex shedding of a circular cylinder. <em>Physics of Fluids</em>, 31(10), 2742–2744.</li>
<li>Williamson, C.H.K. (1996). Vortex dynamics in the cylinder wake. <em>Annual Review of Fluid Mechanics</em>, 28, 477–539.</li>
<li>Posdziech, O. and Grundmann, R. (2007). A systematic approach to the numerical calculation of fundamental quantities of the two-dimensional flow over a circular cylinder. <em>Journal of Fluids and Structures</em>, 23(3), 479–499.</li>
<li>Provansal, M., Mathis, C. and Boyer, L. (1987). Bénard–von Kármán instability: transient and forced regimes. <em>Journal of Fluid Mechanics</em>, 182, 1–22.</li>
<li>Krüger, T., Kusumaatmaja, H., Kuzmin, A., Shardt, O., Silva, G. and Viggen, E.M. (2017). <em>The Lattice Boltzmann Method: Principles and Practice</em>. Springer.</li>
<li>ASME PTC 19.3 TW-2016. <em>Thermowells</em>. American Society of Mechanical Engineers.</li>
</ul>
<script src="../assets/js/cfd-lbm.js" defer></script>
<script src="../assets/js/cfd1.js" defer></script>{mathjs()}"""
    body = nowrap(body, [(1, 0, 30), (2, 0, 24)])
    return dict(slug=SLUG, title="What CFD Is, and When It Is Worth Paying For",
                desc="What computational fluid dynamics solves, a live flow solver in the page, and where CFD pays in a process plant and where a hand calculation is better.",
                cats=["process-engineering"], tags=["CFD", "computational fluid dynamics", "lattice Boltzmann", "vortex shedding", "Reynolds number", "process design"],
                body=body, date=DATE, updated="2026-12-04", author="Quak Foo Lee", read="12 min read", series=SER, cover_label="CFD for process engineers",
                related=[P[2], Z7, Z5])


if __name__ == "__main__":
    a = part1()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", a["slug"], len(a["desc"]))
    print(f"St_ref={ST_REF:.4f}", {k: (r["St"], round(gapc(r), 4), r["Cd"]) for k, r in (("D12", R12), ("D20", R20), ("D12W", R12W))}, "Re40", R40)
