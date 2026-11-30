"""CFD series, Part 2: how to read a CFD result (contours, vectors, streamlines and line plots).

The case is laminar flow over a backward-facing step at Re = 800 (Gartling 1990), solved here in OpenFOAM v1912:
content/cfd/part2/ (make_case.py, run.sh, post.py, export.py). Every number below comes from content/cfd/part2/results.json.

Usage:  bash content/cfd/part2/run.sh                 (solves both meshes, about 8 minutes; writes results.json and the figure data)
        python3 content/articles/cfd_part2_article.py
        python3 content/gen/add_article.py how-to-read-a-cfd-result-contours-vectors-and-streamlines
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sizing_articles import fig3d, svg, fig, txt, nowrap, eq, im, tn, mathjs, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE, GREENF, Z5, Z6, Z7

R = json.load(open(os.path.join(HERE, "..", "cfd", "part2", "results.json"), encoding="utf-8"))
F, M, GT = R["fine"], R["medium"], R["gartling"]
DATE = "2026-11-29"
SLUG = "how-to-read-a-cfd-result-contours-vectors-and-streamlines"
P = {1: "what-cfd-is-and-when-it-is-worth-paying-for", 2: SLUG, 3: "the-cfd-mesh-why-the-same-problem-gives-different-answers",
     4: "turbulence-models-in-plain-language", 5: "can-you-trust-cfd-checking-it-against-hand-calculations",
     6: "buy-outsource-or-build-what-cfd-costs-a-small-company"}
PL = lambda n: f'<a href="{P[n]}.html">Part&nbsp;{n}</a>'
SER = {"name": "CFD series", "part": 2, "of": 6}

def f2(x): return f"{x:,.2f}"
def f1(x): return f"{x:,.1f}"
def f0(x): return f"{x:,.0f}"
def pct(x): return f"{x:+.1f}".replace("-", "−") + "%"
def sci(x):
    m, e = f"{x:.0e}".split("e"); return f"{m}&nbsp;×&nbsp;10<sup>−{int(e[1:])}</sup>"

# a real-unit reading of Re = 800: water at 20 C in a 20 mm channel
NU_W, H_EX = 1.004e-6, 0.020
U_EX = 800 * NU_W / H_EX
LOW_SH = F["low"] / 0.5
MAXF = max(abs(v) for v in R["err_pct"].values())
MAXM = max(abs(v) for v in R["err_pct_medium"].values())
SHIFT = max(abs(F[k] - F["first_cell"][k]) for k in ("low", "up_s", "up_r"))

# ───────────────────────── Figure 1: the case, with the solved reverse-flow regions ─────────────────────────
def fig_case(nar=False):
    """nar: the phone version (narrower drawing, shorter labels, larger type), shown below 560 px."""
    if nar: sx, sy, x0, xr, fs, xmax_t = 27.0, 80.0, 52.0, 11.0, 13.5, 10
    else: sx, sy, x0, xr, fs, xmax_t = 46.0, 128.0, 112.0, 13.5, 12.5, 12
    y0 = 88.0 if nar else 70.0
    X = lambda x: x0 + x * sx; Y = lambda y: y0 + (0.5 - y) * sy
    s = ""
    for xc, iv in R["rev"]:
        if xc > xr: break
        for a, b in iv:
            s += f'<rect x="{X(xc - 0.05):.1f}" y="{Y(b):.1f}" width="{0.1 * sx + 0.4:.1f}" height="{(b - a) * sy:.1f}" fill="#9CC9E8"/>'
    wall = "#5A6475"; xl = -1.6
    s += f'<rect x="{X(xl):.1f}" y="{Y(0.5) - 10:.1f}" width="{X(xr) - X(xl):.1f}" height="10" fill="{LINE}"/>'
    s += f'<rect x="{X(xl):.1f}" y="{Y(-0.5):.1f}" width="{X(xr) - X(xl):.1f}" height="10" fill="{LINE}"/>'
    s += f'<rect x="{X(xl):.1f}" y="{Y(0):.1f}" width="{X(0) - X(xl):.1f}" height="{0.5 * sy:.1f}" fill="{LINE}"/>'
    s += (f'<path d="M{X(xl):.1f} {Y(0.5):.1f}H{X(xr):.1f}M{X(xl):.1f} {Y(0):.1f}H{X(0):.1f}V{Y(-0.5):.1f}H{X(xr):.1f}" '
          f'fill="none" stroke="{wall}" stroke-width="2"/>')
    for yy in (Y(0.5) - 5, Y(-0.5) + 5):
        s += f'<path d="M{X(xr) - 6:.1f} {yy + 8:.1f}l6 -16M{X(xr):.1f} {yy + 8:.1f}l6 -16" stroke="{MUTED}" stroke-width="1.4" fill="none"/>'
    xi = X(-1.25)
    for k in range(1, 8):
        y = 0.5 * k / 8; u = 24 * y * (0.5 - y); L = u * 0.75 * sx; ya = Y(y)
        if L > 9:   # the shaft ends at the middle of the head's flat base
            s += (f'<line x1="{xi:.1f}" y1="{ya:.1f}" x2="{xi + L - 7:.1f}" y2="{ya:.1f}" stroke="{BLUE}" stroke-width="1.6"/>'
                  f'<path d="M{xi + L - 7:.1f} {ya - 3.5:.1f}L{xi + L:.1f} {ya:.1f}L{xi + L - 7:.1f} {ya + 3.5:.1f}Z" fill="{BLUE}"/>')
    s += f'<line x1="{xi:.1f}" y1="{Y(0.5):.1f}" x2="{xi:.1f}" y2="{Y(0):.1f}" stroke="{BLUE}" stroke-width="1.2"/>'
    s += txt(X(xl), Y(0.5) - (44 if nar else 22), "Inlet: parabolic, mean speed U" if nar else "Inlet: parabolic profile, mean speed U", "start", BLUE, fs, True)
    def vdim(x, ya, yb, label, side="end"):
        o = f'<line x1="{x:.1f}" y1="{ya + 7:.1f}" x2="{x:.1f}" y2="{yb - 7:.1f}" stroke="{NAVY}" stroke-width="1.2"/>'
        o += f'<path d="M{x - 3.5:.1f} {ya + 7:.1f}L{x:.1f} {ya:.1f}L{x + 3.5:.1f} {ya + 7:.1f}Z" fill="{NAVY}"/>'
        o += f'<path d="M{x - 3.5:.1f} {yb - 7:.1f}L{x:.1f} {yb:.1f}L{x + 3.5:.1f} {yb - 7:.1f}Z" fill="{NAVY}"/>'
        return o + txt(x - 8 if side == "end" else x + 8, (ya + yb) / 2 + 4, label, side, NAVY, fs, True)
    s += vdim(X(-1.85), Y(0), Y(-0.5), "H/2", "start")
    s += vdim(X(xr) + 22, Y(0.5), Y(-0.5), "H", "start")
    lx = 0.6 if nar else 2.2
    s += txt(X(lx), Y(-0.5) + 32, (f"Main bubble reattaches at x = {f2(F['low'])} H" if nar else f"Main bubble: flows back, reattaches at x = {f2(F['low'])} H"), "start", NAVY, fs, True)
    s += f'<line x1="{X(lx + 0.2):.1f}" y1="{Y(-0.5) + 20:.1f}" x2="{X(lx + 0.2):.1f}" y2="{Y(-0.32):.1f}" stroke="{NAVY}" stroke-width="1"/><circle cx="{X(lx + 0.2):.1f}" cy="{Y(-0.32):.1f}" r="2.6" fill="{NAVY}"/>'
    ux = 3.6 if nar else 6.2
    s += txt(X(ux), Y(0.5) - 22, (f"Upper bubble: {f2(F['up_s'])} to {f2(F['up_r'])} H" if nar else f"Upper-wall bubble: x = {f2(F['up_s'])} to {f2(F['up_r'])} H"), "start", NAVY, fs, True)
    s += f'<line x1="{X(7.6):.1f}" y1="{Y(0.5) - 15:.1f}" x2="{X(7.6):.1f}" y2="{Y(0.44):.1f}" stroke="{NAVY}" stroke-width="1"/><circle cx="{X(7.6):.1f}" cy="{Y(0.44):.1f}" r="2.6" fill="{NAVY}"/>'
    s += f'<path d="M{X(F["low"]) - 5:.1f} {Y(-0.5) + 12:.1f}L{X(F["low"]):.1f} {Y(-0.5) + 2:.1f}L{X(F["low"]) + 5:.1f} {Y(-0.5) + 12:.1f}Z" fill="{ORANGE}"/>'
    if not nar: s += txt(X(xr), Y(-0.5) + 32, "Outlet at x = 30 H", "end", MUTED, fs)
    ya = Y(-0.5) + 50
    for x in range(0, xmax_t + 1, 2):
        s += f'<line x1="{X(x):.1f}" y1="{ya - 4:.1f}" x2="{X(x):.1f}" y2="{ya:.1f}" stroke="{MUTED}"/>' + txt(X(x), ya + 15, str(x), "middle", MUTED, fs - 0.5)
    s += txt(X(xl), ya + 15, "x / H", "start", MUTED, fs - 0.5)
    kx = X(4.0) if nar else X(9.0)
    s += (f'<rect x="{kx:.1f}" y="{ya + 25:.1f}" width="14" height="11" fill="#9CC9E8"/>' + txt(kx + 20, ya + 35, "Solved backflow (u &lt; 0)" if nar else "Solved: liquid flowing back (u &lt; 0)", "start", MUTED, fs - 0.5))
    return svg("The test case: a channel of height H with a step of height H over 2 on its lower wall. Liquid enters along the upper half "
               "with a parabolic velocity profile. Shaded regions, taken from the solved result, show where the liquid flows backwards: a "
               f"large bubble behind the step that reaches the lower wall again at {f2(F['low'])} channel heights, and a thin bubble on the "
               f"upper wall from {f2(F['up_s'])} to {f2(F['up_r'])} channel heights. Heights are drawn {sy / sx:.1f} times larger than lengths.",
               X(xr) + (44 if nar else 60), ya + 46, s, minw=0)

# ───────────────────────── Figure 3: wall shear stress along both walls ─────────────────────────
def fig_wall(nar=False):
    w = R["wall"]; lo, up = w["low"], w["up"]
    vmin, vmax = -0.008, 0.024
    if nar: X0, W, t, Hh, fs, xt, vt = 58, 330, 58, 210, 13, 4, (-0.008, 0, 0.008, 0.016, 0.024)
    else: X0, W, t, Hh, fs, xt, vt = 78, 590, 30, 200, 12, 2, (-0.008, -0.004, 0, 0.004, 0.008, 0.012, 0.016, 0.020, 0.024)
    X = lambda x: X0 + x / 16 * W; Y = lambda v: t + (vmax - v) / (vmax - vmin) * Hh
    s = ""
    for v in vt:
        s += f'<line x1="{X0}" y1="{Y(v):.1f}" x2="{X0 + W}" y2="{Y(v):.1f}" stroke="{NAVY if v == 0 else LINE}" stroke-width="{1.3 if v == 0 else 1}"/>'
        s += txt(X0 - 8, Y(v) + 4, f"{v:.3f}".replace("-", "−"), "end", MUTED, fs)
    for x in range(0, 17, xt):
        s += txt(X(x), t + Hh + 18, str(x), "middle", MUTED, fs)
    s += txt(X0 + W / 2, t + Hh + 38, "Distance from the step, x / H", "middle", NAVY, fs + 0.5, True)
    tw = 'τ<tspan baseline-shift="sub" font-size="10">w</tspan> / ρU²'
    if nar:
        s += txt(8, 18, f"Wall shear stress, {tw}", "start", NAVY, fs + 0.5, True) + txt(8, 36, "(positive: liquid at the wall moves downstream)", "start", NAVY, fs - 0.5)
    else:
        s += txt(12, 16, f"Wall shear stress, {tw} (positive: the liquid next to the wall moves downstream)", "start", NAVY, 12.5, True)
    path = lambda vals: "M" + "L".join(f"{X(a):.1f} {Y(max(vmin, min(vmax, b))):.1f}" for a, b in zip(w["x"], vals))
    s += f'<path d="{path(lo)}" fill="none" stroke="{BLUE}" stroke-width="2.4"/><path d="{path(up)}" fill="none" stroke="{ORANGE}" stroke-width="2.4"/>'
    for xx, c in ((F["low"], BLUE), (F["up_s"], ORANGE), (F["up_r"], ORANGE)):
        s += f'<circle cx="{X(xx):.1f}" cy="{Y(0):.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.2"/>'
    for xx in (GT["low"], GT["up_s"], GT["up_r"]):
        s += f'<path d="M{X(xx) - 5:.1f} {Y(0) - 16:.1f}L{X(xx) + 5:.1f} {Y(0) - 16:.1f}L{X(xx):.1f} {Y(0) - 7:.1f}Z" fill="none" stroke="{NAVY}" stroke-width="1.3"/>'
    s += (txt(X(F["low"]) + 6, Y(0) + 28, f"{f2(F['low'])}", "start", BLUE, fs, True) if nar else txt(X(F["low"]) - 9, Y(0) - 10, f"{f2(F['low'])}", "end", BLUE, fs, True))
    s += txt(X(F["up_s"]) - 8, Y(0) + 15, f"{f2(F['up_s'])}", "end", ORANGE, fs, True)
    s += txt(X(F["up_r"]) + 8, Y(0) + 20, f"{f2(F['up_r'])}", "start", ORANGE, fs, True)
    if nar:   # legend under the axis title
        ly = t + Hh + 58
        s += f'<line x1="{X0 - 50}" y1="{ly}" x2="{X0 - 30}" y2="{ly}" stroke="{BLUE}" stroke-width="2.4"/>' + txt(X0 - 25, ly + 4, "Lower wall", "start", NAVY, fs)
        s += f'<line x1="{X0 + 70}" y1="{ly}" x2="{X0 + 90}" y2="{ly}" stroke="{ORANGE}" stroke-width="2.4"/>' + txt(X0 + 95, ly + 4, "Upper wall", "start", NAVY, fs)
        s += f'<path d="M{X0 + 190} {ly - 4}L{X0 + 200} {ly - 4}L{X0 + 195} {ly + 5}Z" fill="none" stroke="{NAVY}" stroke-width="1.3"/>' + txt(X0 + 206, ly + 4, "Benchmark", "start", NAVY, fs)
        hgt = ly + 14
    else:
        ly = t + 18
        s += f'<line x1="{X(9.6):.1f}" y1="{ly:.1f}" x2="{X(10.6):.1f}" y2="{ly:.1f}" stroke="{BLUE}" stroke-width="2.4"/>' + txt(X(10.8), ly + 4, "Lower wall", "start", NAVY, 12)
        s += f'<line x1="{X(13.0):.1f}" y1="{ly:.1f}" x2="{X(14.0):.1f}" y2="{ly:.1f}" stroke="{ORANGE}" stroke-width="2.4"/>' + txt(X(14.2), ly + 4, "Upper wall", "start", NAVY, 12)
        s += f'<path d="M{X(9.6) + 1:.1f} {ly + 14:.1f}L{X(9.6) + 11:.1f} {ly + 14:.1f}L{X(9.6) + 6:.1f} {ly + 23:.1f}Z" fill="none" stroke="{NAVY}" stroke-width="1.3"/>' + txt(X(10.8), ly + 22, "Benchmark (Gartling 1990)", "start", NAVY, 12)
        hgt = t + Hh + 48
    return svg("Line chart of wall shear stress against distance from the step for both walls. On the lower wall the shear is negative, "
               f"meaning the liquid next to the wall flows back towards the step, until it crosses zero at {f2(F['low'])} channel heights, "
               f"against the benchmark's {f2(GT['low'])}. On the upper wall the shear dips below zero between {f2(F['up_s'])} and "
               f"{f2(F['up_r'])} channel heights, against {f2(GT['up_s'])} and {f2(GT['up_r'])} in the benchmark.",
               X0 + W + 16, hgt, s, minw=0)


def dual(n, cap, fn):
    """A static figure in two drawings: the full one, and a phone version with larger type (CSS swaps them at 560 px)."""
    return (f'<figure>\n<div class="cfd2-fw">{fn(False)}</div>\n<div class="cfd2-fn">{fn(True)}</div>\n'
            f'<figcaption>Figure {n}. {cap}</figcaption>\n</figure>')


def part2():
    E = R["err_pct"]; EM = R["err_pct_medium"]
    body = f"""<link rel="stylesheet" href="../assets/css/cfd2.css">
<p>A CFD report arrives as a set of colourful pictures. They look like a photograph of the flow, but they are not. Every picture is drawn by choices: which quantity to colour, where the colour scale starts and stops, where the arrows go and where the streamlines begin. The same result can look calm or alarming, smooth or full of eddies, depending on those choices.</p>
<p>This is Part&nbsp;2 of the CFD series. {PL(1)} covered what CFD is and when it is worth paying for. Here we take <strong>one solved result</strong> and draw it four ways: contours, vectors, streamlines and line plots. For each we look at what it shows, what it hides and how it can mislead, then end with what to ask a CFD supplier for and a checklist for reading a CFD report.</p>
<h2>The case: flow over a backward-facing step</h2>
<p>A channel suddenly doubles in height. Liquid leaves the narrow part as a jet, cannot turn the sharp corner, and leaves a bubble of slowly turning liquid behind the step. The same thing happens wherever a flow meets a sudden expansion: a pipe enlarger, a nozzle entering a vessel, a distributor or a settler inlet. Those bubbles are dead zones. Solids settle in them, heat transfer is poor and liquid stays much longer than the average residence time. Finding them is one of the most common reasons to run CFD in a process plant.</p>
<p>We use this case because it is a published benchmark with known answers, so we can check the solution before we read it. The conditions are those of Gartling (1990): a downstream channel of height H, a step of height H/2, a parabolic inlet profile over the upper half and a Reynolds number of 800:</p>
{eq(r"\mathrm{Re} = \frac{U\,H}{\nu} = 800")}
<p>where {im("U")} is the mean inlet velocity and {im(r"\nu")} the kinematic viscosity of the liquid. In everyday units that is, for example, water at 20&nbsp;°C in a Vancouver plant entering through a slot {f0(H_EX * 500)}&nbsp;mm high at a mean {f1(U_EX * 100)}&nbsp;cm/s, into a channel {f0(H_EX * 1000)}&nbsp;mm high. The flow is laminar and steady. Lengths below are given in channel heights H and speeds as multiples of U, so the results hold for any liquid and size at this Reynolds number.</p>
{dual(1, "The test case. Liquid enters along the upper half of the channel and the channel doubles in height at x = 0. The shaded regions come from the solved result and show where the liquid flows backwards. Heights are drawn about three times larger than lengths so the thin regions can be seen. The domain runs to x = 30 H.", fig_case)}
<p>We solved it in OpenFOAM v1912 with the steady incompressible solver simpleFoam, laminar, with second-order upwind convection, on a uniform mesh of {F['nx']:,} by {F['ny']} cells ({F['cells']:,} cells, each {F['dx']:.3f}&nbsp;H long and {F['dy']:.4f}&nbsp;H high). The solver stopped when the velocity residuals fell below {sci(1e-8)}; the pressure residual was then about {sci(1e-8)} as well. Table&nbsp;1 also gives a mesh with a quarter of the cells. The separation and reattachment points are read where the wall shear stress, from a second-order velocity gradient at the wall, changes sign (see Figure&nbsp;3). Both meshes agree with the benchmark: the coarser to within about {math.ceil(MAXM)}% and the finer to within {math.ceil(MAXF)}%. How the points are read matters on the thin upper bubble: taking the sign of the velocity in the cells next to the wall, a common shortcut, moves them by up to {f2(SHIFT)}&nbsp;H on the finer mesh. That check comes first: a beautiful picture of a wrong answer is still wrong. {PL(3)} covers the mesh and {PL(5)} checking CFD against hand calculations.</p>
<table>
<tr><th>Result</th><th>Mesh of {M['cells']:,} cells</th><th>Mesh of {F['cells']:,} cells</th><th>Benchmark (Gartling 1990)</th></tr>
<tr><td>Main bubble reattaches on the lower wall</td><td>{f2(M['low'])}&nbsp;H ({pct(EM['low'])})</td><td>{f2(F['low'])}&nbsp;H ({pct(E['low'])})</td><td>{f2(GT['low'])}&nbsp;H</td></tr>
<tr><td>Upper-wall bubble starts</td><td>{f2(M['up_s'])}&nbsp;H ({pct(EM['up_s'])})</td><td>{f2(F['up_s'])}&nbsp;H ({pct(E['up_s'])})</td><td>{f2(GT['up_s'])}&nbsp;H</td></tr>
<tr><td>Upper-wall bubble ends</td><td>{f2(M['up_r'])}&nbsp;H ({pct(EM['up_r'])})</td><td>{f2(F['up_r'])}&nbsp;H ({pct(E['up_r'])})</td><td>{f2(GT['up_r'])}&nbsp;H</td></tr>
<tr><td>Iterations to converge</td><td>{M['iters']:,}</td><td>{F['iters']:,} (started from the coarser result)</td><td>–</td></tr>
</table>
<p>The main bubble is long: it reaches the lower wall again {f2(F['low'])}&nbsp;H downstream, which is {f1(LOW_SH)} step heights. Behind it a second, thinner bubble forms on the upper wall, from {f2(F['up_s'])} to {f2(F['up_r'])}&nbsp;H, never more than {f2(R['up_thick'][1])}&nbsp;H thick. The fastest backflow is {f2(R['urev_max'])}&nbsp;U, near the lower wall at x&nbsp;=&nbsp;{f1(R['urev_x'])}&nbsp;H. Keep those three facts in mind and watch which views show them.</p>
<h2>One result, four views</h2>
<p>Figure&nbsp;2 holds the solved field. It tours the four views on its own. Pick a view to stay on it, then try the controls: change the colour scale, clip its range, thin out the arrows, move the streamline seeds and drag the probe line.</p>
{fig3d("cfd2")}
<h2>Contours: where it is fast, not which way</h2>
<p>A contour plot colours every point by one number: speed, pressure, temperature, concentration. It is the picture most reports lead with, because it shows at a glance where the values are high and low. In Figure&nbsp;2 the speed contour shows the jet leaving the step and spreading until it fills the channel.</p>
<p>What it hides is direction. On a speed contour the slow liquid in the bubble behind the step looks exactly like the slow liquid near any wall, although one is flowing backwards. Switch the quantity to the axial velocity u on a diverging scale, with white at zero, and both bubbles appear. A contour on a cut plane through a 3D result also says nothing about the flow either side of the plane.</p>
<h3>Colour-scale traps</h3>
<p>The colour scale decides what the eye sees. These are the traps to look for:</p>
<ul>
<li><strong>Rainbow scales.</strong> The rainbow, or "jet", scale is still the default in many CFD programs. Its bright yellow and cyan bands look like sharp changes where the value changes smoothly, and readers with colour blindness cannot put its colours in order (Borland and Taylor 2007; Crameri et al. 2020). A perceptually uniform sequential scale, dark to light like the viridis scale in Figure&nbsp;2, still reads correctly in grey and for colour-blind readers.</li>
<li><strong>A one-way scale for a signed quantity.</strong> Velocity components, temperature differences and pressure relative to a reference have a meaningful zero. A diverging scale, with a neutral colour at zero, shows where the sign changes. A sequential scale buries it in a mid colour.</li>
<li><strong>Clipped ranges.</strong> Set the top of the scale below the maximum and everything above turns one colour. That can be useful, to see detail in slow regions, but it also hides the peak. Look for a colour bar ending in "and above".</li>
<li><strong>Each picture on its own range.</strong> Most programs fit the scale to each picture. Two designs compared side by side then look alike even when one has twice the velocity. Pictures meant for comparison must share one colour bar.</li>
<li><strong>Log scales.</strong> A log scale spreads out small values so recirculation stands out, but one colour step then means a tenfold change at the bottom and a small change at the top.</li>
<li><strong>Bands.</strong> Banded colours are easy to read like a map, but they hide any change inside a band, and the band edges look like features.</li>
<li><strong>Stretched axes.</strong> Figure&nbsp;2 stretches the height three times so a channel twenty times longer than it is high can be read. That tilts every arrow and streamline. Switch to the true shape to compare, and always check the axes.</li>
</ul>
<h2>Vectors: direction, at the cost of clutter</h2>
<p>A vector plot draws an arrow at each point, pointing the way the liquid moves, with its length showing the speed. It is the quickest way to see recirculation, because the arrows in a bubble point backwards.</p>
<p>The trouble is spacing and scale. Drawn to scale, the arrows in the bubbles are tiny next to the jet, because the backflow is at most {f0(R['urev_frac_of_peak'] * 100)}% of the peak speed. Pack the arrows closer and the picture turns into a grey mat; space them out and they step right over the thin bubble on the upper wall. Making all arrows the same length shows direction everywhere but throws away the speed. On a plane through a 3D result, arrows show only the part of the flow lying in the plane, so a strong swirl through it can vanish.</p>
<h2>Streamlines: paths, if the seeds are right</h2>
<p>A streamline is a line drawn tangent to the velocity everywhere along it. In a steady flow it is the path the liquid follows, so a set of streamlines is the clearest picture of where the flow goes. In Figure&nbsp;2 the moving tracers travel at the solved local speed: fast in the jet, crawling around the bubbles.</p>
<p>Streamlines are drawn from seed points, and the seeds decide what you see. Start them all at the inlet and none enters the bubbles, because the bubbles are closed loops that exchange no liquid with the main flow in a steady laminar solution. The picture then suggests smooth flow everywhere. Seeds placed across the channel show both bubbles. In two dimensions the flow between two streamlines is set by the stream function {im(r"\psi")}:</p>
{eq(r"\psi(x,y) = \int_{-H/2}^{\,y} u\,\mathrm{d}y, \qquad q_{12} = \psi_2 - \psi_1")}
<p>where {im("q_{12}")} is the flow per unit depth between streamlines 1 and 2. Only when lines are drawn at equal steps of {im(r"\psi")} does their spacing show the speed: close together where it is fast. Lines seeded at equal spacing on a rake, as most programs do, have no such meaning.</p>
<p>Two more cautions. In an unsteady flow, such as vortex shedding behind a cylinder or a stirred tank, the streamlines of one instant are not the paths particles take; those are pathlines, and dye injected at a point traces a third set, streaklines. And in 3D, streamlines tangle into spaghetti unless the seeds are chosen with care.</p>
<h2>Line plots: the exact numbers, on one line only</h2>
<p>A line plot samples the result along a line and plots it as a graph. It is the only view that gives numbers you can read off and compare with a hand calculation, a measurement or another design. Drag the probe in Figure&nbsp;2 across the bubble and the profile of u dips below zero near the wall, crossing zero at the edge of the bubble.</p>
<p>A line along a wall is especially useful. The liquid separates from a wall and reattaches to it where the wall shear stress changes sign:</p>
{eq(r"\tau_w = \mu \left.\frac{\partial u}{\partial y}\right|_{\text{wall}} = 0")}
<p>where {im(r"\mu")} is the dynamic viscosity. Figure&nbsp;3 plots it along both walls of the solved case. That is how the separation and reattachment points in Table&nbsp;1 were found. On the finer mesh they match the benchmark to within a few hundredths of H at the main bubble and the end of the upper bubble, and to about {f2(abs(F['up_s'] - GT['up_s']))}&nbsp;H at the start of the upper bubble, the most sensitive point.</p>
{dual(3, "Wall shear stress along the lower and upper walls of the solved case (mesh of 96,000 cells), from a second-order velocity gradient at each wall. The sign is taken so that positive means the liquid next to the wall moves downstream on both walls; on the upper wall that is the opposite sign to the equation above, whose y points away from the lower wall. Each sign change marks a point where the flow separates or reattaches. The open triangles show the benchmark positions of Gartling (1990).", fig_wall)}
<p>What a line plot hides is everything off the line. Move the probe in Figure&nbsp;2 a little away from the upper wall and the upper bubble disappears from the plot. When a report gives a line plot, ask where the line was drawn and why there.</p>
<h2>What each view shows and hides</h2>
<table>
<tr><th>View</th><th>Shows</th><th>Hides or distorts</th><th>Check</th></tr>
<tr><td>Contours</td><td>Where a value is high or low, at a glance</td><td>Direction; anything off the cut plane; the true range if the scale is clipped</td><td>The colour bar: its limits, its type and whether compared pictures share it</td></tr>
<tr><td>Vectors</td><td>Direction, and speed when drawn to scale</td><td>Slow regions (tiny arrows), thin regions (sparse arrows), flow through the plane</td><td>The arrow scale and spacing</td></tr>
<tr><td>Streamlines</td><td>Paths of the flow and closed recirculation in steady flow</td><td>Whatever the seeds miss; real particle paths in unsteady flow</td><td>Where the seeds are and whether the flow is steady</td></tr>
<tr><td>Line plots</td><td>Exact numbers to compare with data or hand calculations</td><td>Everything off the line</td><td>Where the line is and why</td></tr>
</table>
<h2>What to ask a CFD supplier for</h2>
<p>A supplier who is confident in the work will provide all of this without fuss:</p>
<ul>
<li><strong>The question and the answer as numbers.</strong> Pressure drop, mixing time, peak wall temperature, the size of a dead zone. Pictures support the numbers; they are not the result.</li>
<li><strong>The model:</strong> geometry and what was simplified, the boundary conditions and where their values came from, fluid properties, and the turbulence model with the reason for it ({PL(4)}).</li>
<li><strong>Mesh evidence:</strong> the cell count and a mesh study showing the key numbers no longer change ({PL(3)}).</li>
<li><strong>Convergence:</strong> residual plots and, more important, the key numbers plotted against iterations until they stop changing.</li>
<li><strong>Validation:</strong> a comparison with a hand calculation, a benchmark or plant data ({PL(5)}).</li>
<li><strong>Picture settings:</strong> the colour bar on every picture, one range shared by any pictures compared, true aspect ratio or a clear note when it is stretched, and the seeding of streamlines.</li>
<li><strong>The data itself:</strong> line data as a spreadsheet and the result files in an open format (VTK, EnSight or CGNS), so you can open them in a free viewer such as ParaView and draw your own views.</li>
</ul>
<h2>A checklist for reading a CFD report</h2>
<table>
<tr><th>Question</th><th>Why it matters</th></tr>
<tr><td>What decision is the study meant to support?</td><td>Pictures without a question tend to prove whatever the reader hopes</td></tr>
<tr><td>Is the headline result a number with an uncertainty?</td><td>A colour field cannot be put in a data sheet or a design review</td></tr>
<tr><td>Does every picture have a colour bar with units?</td><td>Without it, colours are decoration</td></tr>
<tr><td>Do compared pictures share one colour range?</td><td>Separate auto ranges make different designs look alike</td></tr>
<tr><td>Is the colour scale sequential, or diverging for signed values?</td><td>Rainbow scales invent features and fail for colour-blind readers</td></tr>
<tr><td>Is the aspect ratio true, or is a stretch stated?</td><td>Stretching tilts arrows and streamlines</td></tr>
<tr><td>Where were streamlines seeded and line plots drawn?</td><td>Seeds and lines decide what you see</td></tr>
<tr><td>Is the flow steady, and if not, is the picture an average or an instant?</td><td>An instant of an unsteady flow can look very different from its average</td></tr>
<tr><td>Was there a mesh study and a convergence check?</td><td>A converged solution on a coarse mesh is still a coarse answer</td></tr>
<tr><td>Was the model checked against a benchmark, a hand calculation or plant data?</td><td>Without a check, nobody knows how far off it is</td></tr>
</table>
<h2>Common mistakes</h2>
<ul>
<li><strong>Reading a speed contour as a flow pattern.</strong> It shows how fast, not which way. Look at u, vectors or streamlines before calling a region "stagnant" or "well mixed".</li>
<li><strong>Comparing pictures with different colour ranges.</strong> Put both designs on one scale before judging which is better.</li>
<li><strong>Trusting streamlines started only at the inlet.</strong> They cannot show closed recirculation.</li>
<li><strong>Taking the stretched picture as the shape.</strong> Check the axes before judging angles and thicknesses.</li>
<li><strong>Accepting pictures instead of numbers.</strong> Ask for the key result as a number, with the mesh and validation evidence behind it.</li>
</ul>
<h2>Key points</h2>
<ul>
<li>CFD pictures are drawn by choices. The same result can be made to look calm or alarming.</li>
<li>Contours show where values are high or low, not direction. Use a sequential scale, or a diverging one for signed values, and one shared range for comparisons.</li>
<li>Vectors show direction but clutter easily and hide slow or thin regions.</li>
<li>Streamlines show the paths of a steady flow, but only where the seeds are placed.</li>
<li>Line plots give exact numbers for checking, but only along the line.</li>
<li>Ask for numbers, mesh and convergence evidence, validation and the data itself, not just pictures.</li>
</ul>
<p>Next in this series: {PL(3)} looks at the mesh, and why the same problem can give different answers on different meshes.</p>
<p class="oee-note"><em>The case is the published laminar benchmark of Gartling (1990), solved by the author in OpenFOAM v1912 on the meshes stated. The solver inputs, logs and scripts are kept with this article's sources. Real equipment is three-dimensional and usually turbulent; the reading skills carry over, the numbers do not.</em></p>
<h2>References</h2>
<ul class="refs">
<li>Gartling, D.&nbsp;K. (1990). A test problem for outflow boundary conditions: flow over a backward-facing step. <em>International Journal for Numerical Methods in Fluids</em>, 11(7), 953–967. doi:10.1002/fld.1650110704</li>
<li>OpenCFD Ltd. (2019). <em>OpenFOAM v1912 User Guide</em>. openfoam.com.</li>
<li>Crameri, F., Shephard, G.&nbsp;E. and Heron, P.&nbsp;J. (2020). The misuse of colour in science communication. <em>Nature Communications</em>, 11, 5444. doi:10.1038/s41467-020-19160-7</li>
<li>Borland, D. and Taylor II, R.&nbsp;M. (2007). Rainbow color map (still) considered harmful. <em>IEEE Computer Graphics and Applications</em>, 27(2), 14–17. doi:10.1109/MCG.2007.323435</li>
</ul>
<script src="../assets/js/cfd2.js" defer></script>{mathjs()}"""
    body = nowrap(body, [(1, 1, 16), (1, 2, 16), (1, 3, 10), (2, 0, 12)])
    return dict(slug=SLUG, title="How to Read a CFD Result: Contours, Vectors and Streamlines",
                desc="One solved CFD result drawn four ways: what contours, vectors, streamlines and line plots show, what they hide, and how to read a CFD report.",
                cats=["process-engineering"], tags=["CFD", "computational fluid dynamics", "flow visualization", "OpenFOAM", "backward-facing step", "process design"],
                body=body, date=DATE, author="Quak Foo Lee", read="11 min read", series=SER, cover_label="CFD for process engineers",
                related=[P[1], P[3], Z5])


if __name__ == "__main__":
    a = part2()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", a["slug"], "desc", len(a["desc"]), "body", len(a["body"]))
    print(f"U_ex={U_EX * 100:.2f} cm/s low={F['low']:.3f} up={F['up_s']:.3f}-{F['up_r']:.3f} err={R['err_pct']}")
