"""CFD series, Part 5: Can you trust it? Checking CFD against hand calculations.

The worked example is the P-101 discharge line of the equipment sizing series (Part 5 of that series, 1.5 in. sch 40 at the
rated flow). Every number is read from content/cfd/part5/results.json, written by content/cfd/part5/post.py from the
OpenFOAM v1912 runs set up by content/cfd/part5/cases.py and bend.py. RESULTS.md traces each number.

Usage:  python3 content/cfd/part5/cases.py straight && python3 content/cfd/part5/cases.py bend   (solve, about 7 minutes)
        python3 -I content/cfd/part5/post.py                                                  (results.json, browser data)
        python3 content/articles/cfd_part5_article.py                                         (writes the article JSON)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sizing_articles import fig3d, eq, im, tn, mathjs, svg, fig, txt, CSS, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE, GREENF, f0, f1, f2, Z5
from feed_articles import nowrap
from sizing_line_article import R15, Q_R, L_DIS, FITS

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
R = json.load(open(os.path.join(ROOT, "content", "cfd", "part5", "results.json"), encoding="utf-8"))
DATE = "2026-11-29"
SLUG = "can-you-trust-cfd-checking-it-against-hand-calculations"
SER = {"name": "CFD series", "part": 5, "of": 6}
P = {1: "what-cfd-is-and-when-it-is-worth-paying-for", 2: "how-to-read-a-cfd-result-contours-vectors-and-streamlines",
     3: "the-cfd-mesh-why-the-same-problem-gives-different-answers", 4: "turbulence-models-in-plain-language",
     6: "buy-outsource-or-build-what-cfd-costs-a-small-company"}
PL = {n: f'<a href="{s}.html">Part&nbsp;{n}</a>' for n, s in P.items()}
S5 = f'<a href="{Z5}.html">Part&nbsp;5 of the equipment sizing series</a>'

H, I = R["hand"], R["inputs"]
T = {round(t["frac"] * 100): t for t in R["turb"]}
B100 = T[100]
LAM, SM, BD = R["lam"], R["smooth_ke"], R["bend"]
SST = {s["name"]: s for s in R["sst"]}
MESH = R["mesh"]
LAM_D = (LAM["G"] / LAM["exact_G"] - 1) * 100
MON = R["monitor"]
EN = R["energy"]


def sg(x, n=1):
    """Signed percentage with a real minus sign."""
    s = f"{abs(x):.{n}f}"
    return ("+" if x > 0 else "−" if x < 0 else "") + s + "%"


def arw(x1, y1, x2, y2, col=NAVY, w=1.6, dash=None):
    """A straight arrow whose shaft stops at the midpoint of the head's flat base (head 9 long, 7 wide)."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}" fill="{col}"/>')


# ───────────────────────── Figure 1: the five checks ─────────────────────────
def fig_checks():
    steps = [("1", "Hand calculation", ["Does it agree with a", "calculation you trust?"]),
             ("2", "Conservation", ["Does mass and energy", "come out even?"]),
             ("3", "Mesh and y+", ["Does the answer stay put", "on a finer mesh?"]),
             ("4", "Convergence", ["Have the monitored", "results stopped moving?"]),
             ("5", "Validation", ["Does it match measured", "data for a similar case?"])]
    bw, gap, x0, y0, bh = 158, 28, 10, 18, 118
    s = ""
    for i, (n, head, lines) in enumerate(steps):
        x = x0 + i * (bw + gap)
        s += f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="9" fill="{PALE}" stroke="#9AB0C8"/>'
        s += f'<circle cx="{x + bw / 2}" cy="{y0 + 24}" r="13" fill="{BLUE}"/>' + txt(x + bw / 2, y0 + 29, n, "middle", "#fff", 14, True)
        s += txt(x + bw / 2, y0 + 60, head, "middle", NAVY, 13.5, True)
        for j, ln in enumerate(lines):
            s += txt(x + bw / 2, y0 + 82 + j * 17, ln, "middle", MUTED, 12)
        if i < len(steps) - 1:
            s += arw(x + bw, y0 + bh / 2, x + bw + gap, y0 + bh / 2)
    s += txt(x0, y0 + bh + 30, "Checks 1 to 4 ask whether the equations were solved right (verification).", "start", MUTED, 12)
    s += txt(x0, y0 + bh + 48, "Check 5 asks whether they were the right equations for the job (validation).", "start", MUTED, 12)
    return svg("Five boxes in a row joined by arrows: 1 hand calculation, 2 conservation of mass and energy, 3 mesh and y plus, "
               "4 convergence of the monitored results, 5 validation against measured data. Checks 1 to 4 are verification, "
               "check 5 is validation.", 5 * bw + 4 * gap + 20, y0 + bh + 58, s, 620)


def fig_checks_narrow():
    """Figure 1 for phones: the same five checks stacked vertically, arrows bottom face to top face."""
    steps = [("1", "Hand calculation", "Does it agree with a calculation you trust?"),
             ("2", "Conservation", "Does mass and energy come out even?"),
             ("3", "Mesh and y+", "Does the answer stay put on a finer mesh?"),
             ("4", "Convergence", "Have the monitored results stopped moving?"),
             ("5", "Validation", "Does it match data for a similar case?")]
    bw, bh, gap, x0, y0 = 340, 58, 22, 10, 8
    s = ""
    for i, (n, head, line) in enumerate(steps):
        y = y0 + i * (bh + gap)
        s += f'<rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="9" fill="{PALE}" stroke="#9AB0C8"/>'
        s += f'<circle cx="{x0 + 26}" cy="{y + bh / 2}" r="14" fill="{BLUE}"/>' + txt(x0 + 26, y + bh / 2 + 5, n, "middle", "#fff", 15, True)
        s += txt(x0 + 52, y + 24, head, "start", NAVY, 15, True) + txt(x0 + 52, y + 44, line, "start", MUTED, 13)
        if i < len(steps) - 1:
            s += arw(x0 + bw / 2, y + bh, x0 + bw / 2, y + bh + gap)
    h = y0 + 5 * bh + 4 * gap
    s += txt(x0, h + 24, "1 to 4: verification (solved right).", "start", MUTED, 13) + txt(x0, h + 44, "5: validation (the right equations).", "start", MUTED, 13)
    return svg("Five boxes stacked vertically and joined by arrows: 1 hand calculation, 2 conservation, 3 mesh and y plus, 4 convergence, "
               "5 validation. Checks 1 to 4 are verification, check 5 is validation.", bw + 20, h + 54, s, 0)


# ───────────────────────── Figure 3: friction factor against Reynolds number ─────────────────────────
def colebrook(re, eps):
    f = 0.02
    for _ in range(100):
        f = (-2 * math.log10(eps / (3.7 * I["D_mm"] / 1000) + 2.51 / (re * math.sqrt(f)))) ** -2
    return f


def fig_friction():
    sst_b = max(abs(x["diff_pct"]) for x in R["sst"] if x["yplus"] <= 0.3)
    x0, x1, y0, y1 = 70, 660, 30, 290
    rlo, rhi, flo, fhi = 40000, 135000, 0.0130, 0.0265
    X = lambda r: x0 + (r - rlo) / (rhi - rlo) * (x1 - x0)
    Y = lambda f: y1 - (f - flo) / (fhi - flo) * (y1 - y0)
    s = ""
    for f_ in (0.014, 0.016, 0.018, 0.020, 0.022, 0.024, 0.026):
        s += f'<line x1="{x0}" y1="{Y(f_):.1f}" x2="{x1}" y2="{Y(f_):.1f}" stroke="{LINE}"/>' + txt(x0 - 8, Y(f_) + 4, f"{f_:.3f}", "end", MUTED, 12)
    for r in (50000, 75000, 100000, 125000):
        s += txt(X(r), y1 + 18, f"{r:,}", "middle", MUTED, 12)
    s += txt(14, 16, "Darcy friction factor", fill=NAVY, fs=12.5, bold=True) + txt((x0 + x1) / 2, y1 + 38, "Reynolds number", "middle", NAVY, 12.5, True)

    def curve(eps, col, dash=""):
        pts = [(X(r), Y(colebrook(r, eps))) for r in range(rlo, rhi + 1, 2500)]
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"{(" stroke-dasharray=%s" % chr(34) + dash + chr(34)) if dash else ""}/>'
    ks = R["ks_match_mm"] / 1000
    s += curve(I["eps_mm"] / 1000, ORANGE) + curve(0.0, BLUE) + curve(ks, MUTED, "5 4")
    s += txt(X(rhi) - 4, Y(colebrook(rhi, I["eps_mm"] / 1000)) - 20, "Colebrook, 0.045 mm (hand calculation)", "end", ORANGE, 12, True)
    s += txt(X(rhi) - 4, Y(colebrook(rhi, 0.0)) + 18, "Colebrook, smooth wall", "end", BLUE, 12, True)
    s += txt(X(52000), Y(colebrook(52000, ks)) - 9, f"Colebrook, {R['ks_match_mm']:.3f} mm", "start", MUTED, 12)
    for t in R["turb"]:
        s += f'<circle cx="{X(t["re"]):.1f}" cy="{Y(t["f"]):.1f}" r="6" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>'
    s += f'<rect x="{X(SM["re"]) - 6:.1f}" y="{Y(SM["f"]) - 6:.1f}" width="12" height="12" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>'
    sf = SST["sst_fine"]
    s += f'<polygon points="{X(sf["re"]):.1f},{Y(sf["f"]) - 8:.1f} {X(sf["re"]) + 7:.1f},{Y(sf["f"]) + 5:.1f} {X(sf["re"]) - 7:.1f},{Y(sf["f"]) + 5:.1f}" fill="{GREEND}" stroke="#fff" stroke-width="1.2"/>'
    lx, ly = X(42500), Y(0.0180)
    s += f'<rect x="{lx - 8}" y="{ly - 4}" width="280" height="70" rx="6" fill="#fff" stroke="{LINE}"/>'
    s += f'<circle cx="{lx + 6}" cy="{ly + 10}" r="5" fill="{ORANGE}"/>' + txt(lx + 18, ly + 14, "CFD, rough wall (k-epsilon), four flows", "start", NAVY, 12)
    s += f'<rect x="{lx + 1}" y="{ly + 25}" width="10" height="10" fill="{BLUE}"/>' + txt(lx + 18, ly + 34, "CFD, smooth wall (k-epsilon)", "start", NAVY, 12)
    s += f'<polygon points="{lx + 6},{ly + 44} {lx + 12},{ly + 55} {lx},{ly + 55}" fill="{GREEND}"/>' + txt(lx + 18, ly + 54, "CFD, smooth wall (SST, wall-resolved)", "start", NAVY, 12)
    return svg(f"Chart of friction factor against Reynolds number from 40,000 to 135,000. The hand-calculation curve, Colebrook with 0.045 millimetre roughness, "
               f"sits above the four rough-wall CFD points, which are about {abs(B100["diff_pct"]):.0f} percent below Colebrook. The smooth-wall Colebrook curve sits close to the smooth-wall CFD points, "
               f"within {abs(SM['diff_pct']):.0f} percent for k-epsilon and within about {sst_b:.0f} percent for the wall-resolved SST model once its first cell is below a y plus of 0.3. "
               f"Colebrook only matches the rough-wall CFD if the roughness is cut to {R['ks_match_mm']:.3f} millimetres.", 680, 340, s, 600)


# ───────────────────────── Figure 4: convergence monitors ─────────────────────────
def fig_monitor():
    s = ""
    # left: the monitored pressure drop over the first 600 iterations
    x0, x1, y0, y1 = 64, 320, 34, 230
    it, dp = MON["it"], MON["dp100"]
    lo, hi = 0.0, max(dp) * 1.05
    X = lambda i: x0 + i / 600 * (x1 - x0); Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    for v in (0, 20, 40, 60, 80):
        if v <= hi: s += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="{LINE}"/>' + txt(x0 - 6, Y(v) + 4, str(v), "end", MUTED, 12)
    for i in (0, 200, 400, 600): s += txt(X(i), y1 + 17, str(i), "middle", MUTED, 12)
    d = "M" + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(it, dp))
    s += f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>'
    st = MON["settle_it"]["0.0001"]
    s += f'<line x1="{X(st):.1f}" y1="{y0}" x2="{X(st):.1f}" y2="{y1}" stroke="{GREEND}" stroke-dasharray="4 4"/>'
    s += txt(X(st) + 6, y0 + 92, f"steady to 0.01%", "start", GREEND, 12, True) + txt(X(st) + 6, y0 + 108, f"from iteration {st}", "start", GREEND, 12, True)
    s += txt(14, 18, "Straight pipe: monitored pressure drop, kPa per 100 m", fill=NAVY, fs=12.5, bold=True)
    s += txt((x0 + x1) / 2, y1 + 36, "Iteration", "middle", NAVY, 12.5, True)
    # right: residuals of the bend run (log scale)
    ox = 420; x0, x1 = ox + 44, ox + 300
    bm = R["bend_monitor"]; itb = bm["it"]; n = max(itb)
    Y2 = lambda r: y1 - (math.log10(r) + 10) / 10 * (y1 - y0)
    X2 = lambda i: x0 + i / n * (x1 - x0)
    for e in (0, -2, -4, -6, -8, -10):
        s += f'<line x1="{x0}" y1="{Y2(10 ** e):.1f}" x2="{x1}" y2="{Y2(10 ** e):.1f}" stroke="{LINE}"/>' + txt(x0 - 6, Y2(10 ** e) + 4, f"1e{e}" if e else "1", "end", MUTED, 12)
    for i in (0, 200, 400): s += txt(X2(i), y1 + 17, str(i), "middle", MUTED, 12)
    cols = {"p": RED, "Ux": BLUE, "k": GREEND, "epsilon": ORANGE}
    for k, col in cols.items():
        v = bm["res"].get(k)
        if not v: continue
        d = "M" + " L".join(f"{X2(a):.1f},{Y2(max(b, 1e-10)):.1f}" for a, b in zip(itb, v) if b)
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
    s += f'<line x1="{x0}" y1="{Y2(1e-6):.1f}" x2="{x1}" y2="{Y2(1e-6):.1f}" stroke="{RED}" stroke-dasharray="4 4"/>'
    lx = x0 + 140
    for j, (k, lab) in enumerate((("p", "pressure"), ("Ux", "velocity"), ("k", "k"), ("epsilon", "epsilon"))):
        s += f'<line x1="{lx}" y1="{y0 + 8 + j * 16}" x2="{lx + 18}" y2="{y0 + 8 + j * 16}" stroke="{cols[k]}" stroke-width="2.2"/>' + txt(lx + 24, y0 + 12 + j * 16, lab, "start", NAVY, 12)
    s += f'<line x1="{lx}" y1="{y0 + 72}" x2="{lx + 18}" y2="{y0 + 72}" stroke="{RED}" stroke-dasharray="4 4"/>' + txt(lx + 24, y0 + 76, "target, 1e-6", "start", NAVY, 12)
    s += txt(ox + 14, 18, "90° bend: residuals (log scale)", fill=NAVY, fs=12.5, bold=True)
    s += txt((x0 + x1) / 2, y1 + 36, "Iteration", "middle", NAVY, 12.5, True)
    return svg(f"Two charts. Left: the monitored pressure drop of the straight-pipe run climbs from zero and settles at {B100['dp100']:.1f} kilopascals per 100 metres, "
               f"steady to 0.01 percent from iteration {st}. Right: the residuals of the bend run fall from 1 to below one in a million, "
               f"meeting the convergence targets after {BD['converged']} iterations.", 740, 280, s, 600)


def part5():
    turb_rows = "".join(
        f'<tr><td>{k}%</td><td class="num">{f0(round(t["re"], -2))}</td>'
        f'<td class="num">{t["dp100"]:.1f}</td><td class="num">{t["hand_dp100"]:.1f}</td><td class="num">{sg(t["diff_pct"])}</td><td class="num">{f0(t["yplus"])}</td></tr>'
        for k, t in sorted(T.items()))
    mesh_rows = "".join(
        f'<tr><td>k-epsilon, wall function</td><td class="num">{m["nr"]}</td><td class="num">{f0(m["yplus"])}</td><td class="num">{m["dp100"]:.2f}</td><td class="num">{sg((m["G"] / B100["G"] - 1) * 100, 2)}</td></tr>'
        for m in MESH)
    sst_rows = "".join(
        f'<tr><td>SST, resolved to the wall</td><td class="num">{s["nr"]}</td><td class="num">{s["yplus"]:.2f}</td><td class="num">{s["dp100"]:.2f}</td><td class="num">{sg(s["diff_pct"])}</td></tr>'
        for s in R["sst"])
    ub = B100["U"]
    vh = 850 * ub ** 2 / 2 / 1000
    sf = SST["sst_fine"]; sc = SST["sst_y1"]
    low = [x for x in R["sst"] if x["yplus"] <= 0.3]; lo_d = min(x["diff_pct"] for x in low); hi_d = max(x["diff_pct"] for x in low)
    sst_band = max(abs(lo_d), abs(hi_d)); deep = min(R["sst"], key=lambda x: x["yplus"])
    rough_add = (B100["f"] / SM["f"] - 1) * 100; col_add = (H["f_colebrook"] / H["f_smooth"] - 1) * 100
    gap = abs(B100["diff_pct"]); model_pts = abs(SM["diff_pct"]); rough_pts = (1 - (1 + B100["diff_pct"] / 100) / (1 + SM["diff_pct"] / 100)) * 100
    sj = (H["f_swamee"] / H["f_colebrook"] - 1) * 100
    CS1 = R["cs1"]
    lr_rd = 1.5 * 38.1 / I["D_mm"]                       # ASME B16.9 long-radius elbow: radius 1.5 x NPS (1.5 in. = 38.1 mm)
    k_ratio = BD["K_total"] / BD["K_part5"]; corr_spread = (BD["K_crane"] / BD["K_ito"] - 1) * 100
    short_low = (1 - BD["K_short"] / BD["K_total"]) * 100
    body = f"""{CSS}
<link rel="stylesheet" href="../assets/css/cfd5.css">
<p>A CFD report looks convincing. The colours are smooth, the streamlines are elegant and the numbers come to four decimal places. None of that says the answer is right. A simulation can be wrong because the mesh is too coarse, because it stopped before it settled, because a boundary condition is wrong, or because the physical model does not fit the flow. A reader who cannot tell which of these has happened is trusting the colours.</p>
<p>This is Part&nbsp;5 of the CFD series. {PL[1]} covered when CFD is worth paying for, {PL[2]} how to read a result, {PL[3]} the mesh and {PL[4]} turbulence models. This part puts them to work. It takes a pipe that was already sized by hand in {S5}, solves it in CFD and runs five checks a process engineer can do on any CFD result, in an afternoon, with a calculator and a spreadsheet. {PL[6]} closes the series with what CFD costs.</p>
<h2>The five checks</h2>
<p>Figure&nbsp;1 is the checklist. The first four checks ask whether the equations were solved correctly. Engineers call this <strong>verification</strong>. The fifth asks whether they were the right equations for this flow, which is <strong>validation</strong>. A result can pass verification and still be wrong if the model does not fit the physics. It can never pass validation without verification first.</p>
<figure>
<div class="cfd5-f1w" style="overflow-x:auto">{fig_checks()}</div>
<div class="cfd5-f1n">{fig_checks_narrow()}</div>
<figcaption>Figure 1. The five checks to run on any CFD result, in order. A result that fails an early check is not worth validating.</figcaption>
</figure>
<h2>The test case</h2>
<p>The pipe is line 40-P-1002, the discharge of pump P-101 from the equipment sizing series: 1½-inch schedule&nbsp;40, with a bore of {I["D_mm"]:.2f}&nbsp;mm. It carries {f2(Q_R)}&nbsp;m³/h of a liquid with a density of {f0(I["rho"])}&nbsp;kg/m³ and a viscosity of {I["mu_mPas"]:.2f}&nbsp;mPa·s. The mean speed is {f2(ub)}&nbsp;m/s and the Reynolds number is {f0(round(H["re"], -2))}, so the flow is turbulent. The hand calculation in that article gave a friction factor of {H["f_part5"]:.4f} and a loss of <strong>{H["dp_part5"]:.1f}&nbsp;kPa per 100&nbsp;m</strong>, using a wall roughness of {I["eps_mm"]:.3f}&nbsp;mm for commercial steel.</p>
<p>Three CFD models were set up in OpenFOAM v1912, a free, open-source CFD package, and run on a single processor core:</p>
<table>
<tr><th>Case</th><th>What is solved</th><th>Model and mesh</th><th class="num">Run time</th></tr>
<tr><td>Straight pipe, turbulent</td><td>The design liquid at 50%, 75%, 100% and 125% of the rated flow</td><td>Fully developed flow in a thin {2 * I["wedge_deg"]:g}° wedge of the pipe (±{I["wedge_deg"]:g}°), the two ends joined so the flow repeats, driven at the set mean speed; k-epsilon with the rough-wall function at 0.045&nbsp;mm; 18 cells from the axis to the wall</td><td class="num">{B100["clock"]:.0f}&nbsp;s</td></tr>
<tr><td>Straight pipe, laminar</td><td>A {I["mu_lam_mPas"]:.0f}&nbsp;mPa·s oil at the rated flow (Re&nbsp;{f0(round(LAM["re"], -1))})</td><td>Same wedge, no turbulence model, 30 cells</td><td class="num">{LAM["clock"]:.0f}&nbsp;s</td></tr>
<tr><td>90° bend</td><td>The design liquid at the rated flow</td><td>Full 3D long-radius bend (bend radius 1.5 bores), {BD["lu_d"]} bores of straight pipe before it and {BD["ld_d"]} after; k-epsilon, rough wall; {f0(BD["cells"])} cells</td><td class="num">{BD["clock"] / 60:.0f}&nbsp;min</td></tr>
</table>
<p>A pipe is a deliberately simple test. The answer is known well enough that every disagreement can be traced to its cause. Figure&nbsp;2 shows the solved results and the checks side by side. The rest of this article works through them one at a time.</p>
{fig3d("cfd5").replace("{LU}", str(BD["lu_d"])).replace("{LD}", str(BD["ld_d"])).replace("{CELLS}", f0(BD["cells"]))}<h2>Check 1: compare with a hand calculation</h2>
<p>Before any CFD is run, write down the number you expect and how you got it. For pipe friction the hand calculation is the Darcy–Weisbach equation. For a fully developed pipe, the CFD's friction factor follows from the pressure gradient it solves, and that is the number to compare:</p>
{eq(r"f_{\text{CFD}} = \dfrac{2\,D}{\rho\,v^{2}}\,\dfrac{\Delta P}{L}")}
<h3>Start where the answer is exact</h3>
<p>Laminar pipe flow has an exact solution, the Hagen–Poiseuille equation. Nothing is modelled, so any difference is the solver's own error:</p>
{eq(r"\dfrac{\Delta P}{L} = \dfrac{32\,\mu\,v}{D^{2}}, \qquad f = \dfrac{64}{Re}")}
<p>For the {I["mu_lam_mPas"]:.0f}&nbsp;mPa·s oil at the rated flow, Hagen–Poiseuille gives {LAM["exact_G"] * 850 * 100 / 1000:.1f}&nbsp;kPa per 100&nbsp;m. The CFD gives {LAM["dp100"]:.1f}, a difference of <strong>{sg(LAM_D, 2)}</strong>. The fastest cell, next to the axis, moves at {LAM["umax_ratio"]:.3f} times the mean speed, against an exact 2 on the axis itself. This takes seconds to run, and it shows that the solver, the mesh and the boundary conditions behave. If a CFD supplier cannot reproduce a textbook case like this with their own setup, nothing else they produce can be trusted.</p>
<h3>Then the real case</h3>
<p>For the design liquid the hand calculation uses the Colebrook equation, which the Swamee–Jain formula of {S5} approximates within {sj:.1f}%:</p>
{eq(r"\dfrac{1}{\sqrt{f}} = -2\log_{10}\!\left(\dfrac{\varepsilon}{3.7\,D} + \dfrac{2.51}{Re\,\sqrt{f}}\right)")}
<table>
<tr><th>Flow, % of rated</th><th class="num">Re</th><th class="num">CFD, kPa/100&nbsp;m</th><th class="num">Colebrook, kPa/100&nbsp;m</th><th class="num">Diff.</th><th class="num">y+</th></tr>
{turb_rows}
</table>
<p>At the rated flow the CFD gives <strong>{B100["dp100"]:.1f}&nbsp;kPa per 100&nbsp;m</strong> against Colebrook's {H["dp_colebrook"]:.1f}, which is {sg(B100["diff_pct"])}. The gap is the same at every flow. That is a disagreement worth understanding, not hiding. There are two candidates: the turbulence model, or the way the two methods treat wall roughness.</p>
<p>The test is to take roughness out. With a smooth wall, Colebrook gives {H["dp_smooth"]:.1f}&nbsp;kPa per 100&nbsp;m. The same k-epsilon CFD with a smooth wall gives {SM["dp100"]:.1f} ({sg(SM["diff_pct"])}), and the SST model resolved right down to the wall stays within about {sst_band:.0f}% once its first cell is fine enough (Check&nbsp;3). So about {model_pts:.0f} points of the {gap:.0f}% gap come from the k-epsilon model and about {rough_pts:.0f} from roughness (Figure&nbsp;3).</p>
{fig(fig_friction(), 3, "Friction factor against Reynolds number. With a smooth wall, the CFD and Colebrook agree within a few percent. With 0.045 mm roughness, the CFD sits much closer to the smooth curve than to Colebrook.")}
<p>The reason is the transitional region. In wall units (the roughness height times the friction velocity, divided by the kinematic viscosity) the roughness here is about {B100["ksplus"]:.0f}, about as tall as the viscous sublayer. OpenFOAM's rough-wall function, Cebeci and Bradshaw's fit to Nikuradse's sand-grain experiments, adds about {rough_add:.0f}% to the friction at this height. Colebrook's equation, fitted to commercial pipe, lets roughness take effect earlier and more gradually and adds about {col_add:.0f}%. Measurements in a commercial steel pipe at Princeton found the change from smooth to rough "much more abrupt" than Colebrook suggests (Langelandsvik, Kunkel and Smits, 2008). Colebrook only agrees with this CFD if the roughness is cut from 0.045 to {R["ks_match_mm"]:.4f}&nbsp;mm. The rough-wall function also has a roughness constant, Cs, left here at its default of {B100["cs"]:g} for uniform sand grains. Raising it to {CS1["cs"]:.1f}, a common choice for irregular roughness, gives {CS1["dp100"]:.1f}&nbsp;kPa per 100&nbsp;m and closes the gap to {sg(CS1["diff_pct"])}. The CFD's rough-wall answer is a modelling choice, not a measurement.</p>
<p>So which number goes on the line list? For design, the {H["dp_part5"]:.0f}&nbsp;kPa per 100&nbsp;m stands. Colebrook with 0.045&nbsp;mm is the industry convention. For new, clean pipe it probably errs high, and real pipe gets rougher with age. The CFD does not overturn the hand calculation. It suggests a new line could lose less, somewhere between about {B100["dp100"]:.0f} and {H["dp_colebrook"]:.0f}&nbsp;kPa depending on the roughness model and the actual pipe, which matters if a pump is being trimmed for a tight efficiency guarantee. The lesson is general: <strong>when the CFD and the hand calculation disagree, find the input they treat differently before believing either.</strong> Most of the time it is an input, such as roughness, viscosity or the inlet condition, not the solver.</p>
<h2>Check 2: conservation</h2>
<p>Whatever goes in must come out. These checks need nothing but the CFD's own outputs:</p>
<ul>
<li><strong>Mass.</strong> In the bend run, the flow leaving the outlet equals the flow entering the inlet, {BD["q_in"] * 3600:.3f}&nbsp;m³/h, to better than 0.01%. A report should state the imbalance. Anything above about 0.1% on a steady incompressible case means the run is not converged or a boundary is leaking. Note that the flow is {abs(BD["q_in"] / BD["q_design"] - 1) * 100:.1f}% below the rated {f2(Q_R)}&nbsp;m³/h. The inlet was set at the design mean speed, and the mesh draws the round pipe as a {4 * 10}-sided polygon whose area is {abs(BD["q_in"] / BD["q_design"] - 1) * 100:.1f}% smaller than the circle. The speeds, and so the loss coefficient, are unaffected, but this is the kind of small geometry difference the check is there to catch.</li>
<li><strong>Energy.</strong> The pressure lost becomes heat. At the rated flow 100&nbsp;m of line turns {EN["power_W_per_100m"]:.0f}&nbsp;W of pumping into heat, enough to warm the liquid by {EN["dT_K_per_100m"]:.2f}&nbsp;K. That confirms the CFD was right to ignore temperature. In a long viscous-oil line or a high-speed recirculation loop, the same check might say the opposite.</li>
</ul>
<h2>Check 3: the mesh and y+</h2>
<p>{PL[3]} explains why the same problem gives different answers on different meshes. Two things need checking: whether the answer has stopped changing as the mesh is refined, and whether the cells next to the wall suit the turbulence model. The second is measured by <strong>y+</strong>, the distance of the first cell centre from the wall in wall units:</p>
{eq(r"y^{+} = \dfrac{u_\tau\, y}{\nu}, \qquad u_\tau = \sqrt{\tau_w / \rho}")}
<p>In fully developed pipe flow the wall shear follows from the force balance, {im(r"\tau_w = \tfrac{D}{4}\,\tfrac{\Delta P}{L}")}. That is a definition, not a check, but it gives {B100["tau_w"]:.2f}&nbsp;Pa and a friction velocity of {B100["utau"]:.3f}&nbsp;m/s for the y+ values below.</p>
<p>Models that use wall functions, like the k-epsilon runs here, bridge the thin layer near the wall with a formula. They need the first cell inside the log-law layer, roughly y+ of 30 to 300. Models resolved to the wall, like SST here, solve that layer directly and need y+ below about 1.</p>
<table>
<tr><th>Model</th><th class="num">Radial cells</th><th class="num">First-cell y+</th><th class="num">kPa per 100&nbsp;m</th><th class="num">Change</th></tr>
{mesh_rows}
</table>
<p>With wall functions, 12, 18 and 27 cells give the same answer within {R["mesh_spread_pct"]:.2f}%, with y+ between {f0(MESH[-1]["yplus"])} and {f0(MESH[0]["yplus"])}. Refining further would push the first cell out of the log-law layer and break the wall function's assumption. With a wall function, "finer" is not always better.</p>
<p>The wall-resolved SST model shows the opposite trap. The change column below is against smooth-wall Colebrook:</p>
<table>
<tr><th>Model</th><th class="num">Radial cells</th><th class="num">First-cell y+</th><th class="num">kPa per 100&nbsp;m</th><th class="num">vs Colebrook</th></tr>
{sst_rows}
</table>
<p>The answer swings from {sg(SST["sst_coarse"]["diff_pct"])} to {sg(sc["diff_pct"])} as the wall cell shrinks towards y+&nbsp;=&nbsp;1. Near y+&nbsp;=&nbsp;{sc["yplus"]:.1f}, with OpenFOAM's wall condition for omega, it is {abs(sc["diff_pct"]):.1f}% low, at a y+ that would pass most guidelines. Below y+ of about 0.3 it stays within about {sst_band:.0f}% of smooth Colebrook ({sg(lo_d)} to {sg(hi_d)}), though it still drifts slowly as the wall cell shrinks ({sg(deep["diff_pct"])} at y+&nbsp;{deep["yplus"]:.2f}). There is no single "right" mesh, only a range where the answer is stable enough for the decision. Only a mesh study exposes this. A report that gives one mesh and no y+ has not done the check.</p>
<h2>Check 4: convergence</h2>
<p>A steady CFD run is an iteration: the solver guesses, measures how badly the equations are out of balance (the <strong>residuals</strong>), corrects and repeats. Stopping too early gives an answer that is still moving. The usual advice is to watch the residuals fall, and also to <strong>monitor the quantity you care about</strong> and see it go flat.</p>
{fig(fig_monitor(), 4, "Two convergence checks. Left: the monitored result of the straight-pipe run. Right: the residuals of the bend run.")}
<p>Both matter, and neither is enough alone. In the bend run every residual fell below its target and the solver stopped itself after {BD["converged"]} iterations. Between iteration 250 and the end, the pressure 20 bores upstream of the bend changed by less than 0.001%. In the straight-pipe run, the monitored pressure drop was steady to 0.01% from iteration {MON["settle_it"]["0.0001"]}, but the pressure residual stayed near {B100["res_last"]["p"]:.2f} to the end. That is because in a fully developed pipe, the pressure left over after the driving gradient is removed is almost zero, so its scaled residual measures round-off. A report that shows only residuals cannot tell those two situations apart. Ask for the monitor plots.</p>
<h2>Check 5: validation against measurements</h2>
<p>The first four checks show the equations were solved well. Only measured data shows they were the right equations. Straight pipe friction is so well known that it hardly counts. A pipe bend is a better test. The liquid is thrown to the outside of the bend, a pair of counter-rotating swirls forms (the cross-sections in Figure&nbsp;2) and the flow takes many diameters to recover. Those are things a hand calculation cannot see.</p>
<p>Be clear about what this test is. The bend was run on one mesh ({f0(BD["cells"])} cells, first-cell y+ about {BD["yplus"]:.0f}) with the rough-wall function, while Ito measured smooth bends. Without a mesh study its K carries an unquantified mesh error, so this is a consistency check against published data rather than full validation.</p>
<p>The CFD's loss coefficient is the extra pressure drop of the bend in velocity heads ({im(r"\rho v^2/2")} = {vh:.2f}&nbsp;kPa here). It is found by fitting straight lines to the pressure before and after the bend, where the flow is fully developed, and taking the step between them:</p>
{eq(r"K = \dfrac{\Delta P_{\text{bend}}}{\rho\, v^{2}/2}")}
<table>
<tr><th>Source</th><th>Basis</th><th class="num">K, 90° bend, r/D = 1.5</th><th class="num">CFD difference</th></tr>
<tr><td>This CFD</td><td>k-epsilon, {f0(BD["cells"])} cells</td><td class="num">{BD["K_total"]:.2f} ({BD["K_lo"]:.3f} to {BD["K_hi"]:.3f} by fitting method)</td><td class="num"></td></tr>
<tr><td>Ito (1960), as given by Blevins (1984)</td><td>Measurements on smooth bends</td><td class="num">{BD["K_ito"]:.2f}</td><td class="num">{sg(BD["diff_ito_pct"])}</td></tr>
<tr><td>Rennels and Hudson (2012)</td><td>Correlation of published data</td><td class="num">{BD["K_rennels"]:.2f}</td><td class="num">{sg(BD["diff_rennels_pct"])}</td></tr>
<tr><td>Crane TP-410</td><td>14&nbsp;{im("f_T")}, with {im("f_T")} = 0.021 for 1½-inch pipe</td><td class="num">{BD["K_crane"]:.2f}</td><td class="num">{sg(BD["diff_crane_pct"])}</td></tr>
<tr><td>{S5}</td><td>Elbows as {FITS[0][2]} pipe diameters (a standard, short elbow)</td><td class="num">{BD["K_part5"]:.2f}</td><td class="num"></td></tr>
</table>
<p>The CFD lands at <strong>{BD["K_total"]:.2f}</strong>: {sg(BD["diff_ito_pct"], 0)} against Ito's smooth-bend measurements, {sg(BD["diff_rennels_pct"], 0)} against Rennels and Hudson and {sg(BD["diff_crane_pct"], 0)} against Crane. That is inside the spread of the published methods, which themselves differ by about {corr_spread:.0f}%, so the result is consistent with them. It is not proof that the k-epsilon model gets bends right.</p>
<p>Where the lines are fitted matters. The pressure gradient after the bend is steeper than in straight pipe and only returns to within 1% of the straight-pipe value about {BD["recovery_D"]:.0f} bores downstream. Fitting the downstream line 20 to 35 bores out, still inside that recovery zone, gives K&nbsp;=&nbsp;{BD["K_short"]:.3f}, {short_low:.0f}% low. A first run of this case had only 40 bores after the bend, so it could only be fitted there. The rerun has {BD["ld_d"]} bores and fits 55 to 78 bores out, where the flow has settled. Two practical points follow. First, two fittings closer than about {BD["recovery_D"]:.0f} bores interact, and adding their K values is then only an estimate. Second, if the line uses long-radius elbows (on this bore their radius is {lr_rd:.1f} bores, close to the 1.5 modelled), each loses about {k_ratio * 100:.0f}% of what the sizing article allowed for a standard elbow, so the line's {L_DIS:.0f}&nbsp;m equivalent length is conservative.</p>
<h2>What agreement within a few percent means</h2>
<table>
<tr><th>Compared with</th><th>Agreement to expect (rule of thumb)</th><th>What a bigger gap points to</th></tr>
<tr><td>An exact solution (laminar pipe, simple channel)</td><td>Better than 1%</td><td>The mesh, the boundary conditions or the setup</td></tr>
<tr><td>A good correlation for a simple flow (pipe friction, heat transfer in a straight tube)</td><td>About 2 to 5%</td><td>The turbulence model, y+, or an input such as roughness</td></tr>
<tr><td>A fitting or equipment correlation (bends, tees, valves, baffles)</td><td>About 10 to 20%</td><td>The correlations disagree with each other this much. Check against the closest measured data</td></tr>
<tr><td>Plant measurements</td><td>Depends on the instruments</td><td>Often the plant is not what the drawings say: fouling, a different impeller, a part-open valve</td></tr>
</table>
<p>Agreement within 2% between two methods with different assumptions is not proof that both are right. It is evidence. The engineer's job is to know which assumptions each method makes, and which of them could be wrong for this case.</p>
<h2>Red flags in a CFD report</h2>
<ul>
<li><strong>No hand calculation.</strong> Every CFD study can be bracketed by a rough calculation of the same quantity. If the report has none, ask for one.</li>
<li><strong>One mesh, no y+.</strong> Without a mesh study the error is unknown. Without y+ you cannot tell whether the wall treatment was used inside its range.</li>
<li><strong>Residual plots only.</strong> Ask for monitors of the quantities the decision rests on: pressure drop, heat duty, peak velocity, mixing time.</li>
<li><strong>Inputs not stated.</strong> Roughness, viscosity, density, inlet profile, turbulence intensity. Small changes in these often matter more than the model.</li>
<li><strong>An inlet too close to the feature.</strong> A uniform inlet one diameter before a bend gives a different answer from a developed flow. The runs here used {BD["lu_d"]} bores.</li>
<li><strong>Losses read too close to the fitting.</strong> Pressure measured or fitted inside the recovery zone understates the loss, as the first bend run here showed.</li>
<li><strong>"Validated" with no data.</strong> Validation means comparison with named measurements for a similar flow, with the difference stated.</li>
<li><strong>Colour scales chosen to impress.</strong> Auto-scaled or unlabelled colour bars can make a 1% variation look dramatic. See {PL[2]}.</li>
<li><strong>A steady solution of an unsteady flow.</strong> Vortex shedding, sloshing and some stirred tanks never settle. A steady run of them that "converged" has averaged away the physics.</li>
<li><strong>A mass imbalance not reported</strong>, or one above about 0.1% on a steady incompressible case.</li>
</ul>
<h2>Key points</h2>
<ul>
<li>Run the five checks on every CFD result: hand calculation, conservation, mesh and y+, convergence, validation.</li>
<li>Start with a case that has an exact answer. Here the laminar pipe agreed with Hagen–Poiseuille to {abs(LAM_D):.2f}%.</li>
<li>When CFD and a hand calculation disagree, look for the input they treat differently. Here most of the {gap:.0f}% gap (about {rough_pts:.0f} points) came from how the two methods model roughness, and about {model_pts:.0f} points from the k-epsilon model.</li>
<li>Check y+ against what the turbulence model needs, and refine the mesh until the answer stops moving. A wall-resolved model was {abs(sc["diff_pct"]):.1f}% out at a y+ of about 1, and within about {sst_band:.0f}% below 0.3.</li>
<li>Watch the result you care about become steady, not just the residuals.</li>
<li>Validate against measured data for a similar flow, and say what the comparison can and cannot show. The bend's K of {BD["K_total"]:.2f} sits inside the spread of the published methods ({BD["K_ito"]:.2f} to {BD["K_crane"]:.2f}).</li>
</ul>
<h2>Sources</h2>
<ol>
<li>Colebrook, C.&nbsp;F. (1939). Turbulent flow in pipes, with particular reference to the transition region between the smooth and rough pipe laws. <em>Journal of the Institution of Civil Engineers</em>, 11(4), 133–156.</li>
<li>Nikuradse, J. (1933). Strömungsgesetze in rauhen Rohren. <em>VDI-Forschungsheft</em> 361. English translation: Laws of flow in rough pipes, NACA Technical Memorandum 1292 (1950).</li>
<li>Cebeci, T. and Bradshaw, P. (1977). <em>Momentum Transfer in Boundary Layers</em>. Hemisphere Publishing Corporation, Washington, DC (McGraw-Hill).</li>
<li>Langelandsvik, L.&nbsp;I., Kunkel, G.&nbsp;J. and Smits, A.&nbsp;J. (2008). Flow in a commercial steel pipe. <em>Journal of Fluid Mechanics</em>, 595, 323–339.</li>
<li>Ito, H. (1960). Pressure losses in smooth pipe bends. <em>Journal of Basic Engineering</em>, 82(1), 131–140.</li>
<li>Blevins, R.&nbsp;D. (1984). <em>Applied Fluid Dynamics Handbook</em>. Van Nostrand Reinhold.</li>
<li>Rennels, D.&nbsp;C. and Hudson, H.&nbsp;M. (2012). <em>Pipe Flow: A Practical and Comprehensive Guide</em>. Wiley.</li>
<li>Crane Co. (2009). <em>Flow of Fluids Through Valves, Fittings, and Pipe</em>, Technical Paper No.&nbsp;410.</li>
<li>Launder, B.&nbsp;E. and Spalding, D.&nbsp;B. (1974). The numerical computation of turbulent flows. <em>Computer Methods in Applied Mechanics and Engineering</em>, 3(2), 269–289.</li>
<li>Menter, F.&nbsp;R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal</em>, 32(8), 1598–1605.</li>
<li>ASME V&amp;V&nbsp;20-2009 (R2021). <em>Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer</em>.</li>
</ol>
<p>Next in the series: {PL[6]} sets out what CFD costs a small company: buying, outsourcing or building it in-house.</p>
<p class="oee-note"><em>The pipe, liquid and flows are the illustrative example of the equipment sizing series. The CFD cases, scripts and results are in the site's repository under content/cfd/part5/. A real design check uses the project's own data and a qualified engineer.</em></p>
<script src="../assets/js/cfd5.js" defer></script>{mathjs()}"""
    body = nowrap(body, [(1, 0, 26), (2, 0, 16), (3, 0, 26), (4, 0, 26)])
    return dict(slug=SLUG, title="Can You Trust It? Checking CFD Against Hand Calculations",
                desc="Five checks for any CFD result, worked on a real pipe: hand calculation, conservation, mesh and y+, convergence and validation against measured data.",
                cats=["process-engineering"], tags=["CFD", "computational fluid dynamics", "verification and validation", "pressure drop", "OpenFOAM", "pipe flow"],
                body=body, date=DATE, author="Quak Foo Lee", read="13 min read", series=SER, cover_label="CFD for process engineers",
                related=[Z5, P[3], P[4]])


if __name__ == "__main__":
    a = part5()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", a["slug"], len(a["desc"]), "desc chars")
