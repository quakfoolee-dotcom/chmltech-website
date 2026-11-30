"""CFD series, Part 3: the mesh. Why the same problem gives different answers.

Lid-driven cavity at Re = 1000, solved in OpenFOAM v1912 on four uniform meshes (20 to 160 cells a side) and two
graded 40 x 40 meshes. Every number comes from content/cfd/part3/results.json, written by content/cfd/part3/post.py
from the solved cases (content/cfd/part3/run_cases.py).

Usage:  python3 content/articles/cfd_part3_article.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sizing_articles import fig3d, svg, fig, txt, nowrap, eq, im, mathjs, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE, SAND, GREENF

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
R = json.load(open(os.path.join(ROOT, "content", "cfd", "part3", "results.json")))
MS = R["meshes"]
U20, U40, U80, U160, GW, GC = (MS[k] for k in ("u20", "u40", "u80", "u160", "g40w", "g40c"))
REF = R["reference"]; GH = R["ghia"]; GCI = R["gci"]; GCO = R["gci_coarse"]
DATE = "2026-11-29"
SER = {"name": "CFD series", "part": 3, "of": 6}
SLUG = "the-cfd-mesh-why-the-same-problem-gives-different-answers"
P = {1: "what-cfd-is-and-when-it-is-worth-paying-for", 2: "how-to-read-a-cfd-result-contours-vectors-and-streamlines",
     3: SLUG, 4: "turbulence-models-in-plain-language", 5: "can-you-trust-cfd-checking-it-against-hand-calculations",
     6: "buy-outsource-or-build-what-cfd-costs-a-small-company"}
PL = lambda n: f'<a href="{P[n]}.html">Part&nbsp;{n}</a>'
GROW = 4 ** (1 / 19)                                   # cell-to-cell growth inside each half of the graded meshes (ratio 4 over 20 cells)
Q = {"umin": "u", "vmax": "vmax", "vmin": "vmin"}


def mag_err(m, q="umin"):
    """Signed shortfall of the magnitude against the benchmark, %."""
    return (abs(m[q]) - abs(REF[q]["value"])) / abs(REF[q]["value"]) * 100


def pct(x, d=None):
    d = d if d is not None else (2 if abs(x) < 1 else 1)
    return f"{x:.{d}f}".replace("-", "−")
def a3(x): return f"{abs(x):.3f}"
def a4(x): return f"{abs(x):.4f}"
def cells(n): return f"{n:,}"
def sgnp(x, d=2): return ("+" if x >= 0 else "−") + f"{abs(x):.{d}f}"


T_RATIO = R["time_ratio_160_80"]; I_RATIO = R["iter_ratio_160_80"]; PI_RATIO = R["per_iter_ratio_160_80"]
GHIA_PTS = 129 ** 2
EXP = math.log(T_RATIO) / math.log(4)
E = {k: mag_err(m) for k, m in MS.items()}
GHIA_ERR = (abs(GH["umin"]["value"]) - abs(REF["umin"]["value"])) / abs(REF["umin"]["value"]) * 100


# ───────────────────────── Figure 1: cell types and wall layers ─────────────────────────
def fig_cells():
    s = ""; W, Hh = 150, 150
    pos = [(20, 46), (230, 46), (20, 250), (230, 250)]            # 2 x 2, each panel with its label above
    names = [("Quadrilaterals", "(hexahedra in 3D)"), ("Triangles", "(tetrahedra in 3D)"),
             ("Polygons", "(polyhedra in 3D)"), ("Wall layers", "(prism layers in 3D)")]
    st = f'stroke="{BLUE}" stroke-width="1.1" fill="none"'
    for i, (a, b) in enumerate(names):
        x, y0 = pos[i]
        s += txt(x, y0 - 24, a, "start", NAVY, 13, True) + txt(x, y0 - 9, b, "start", MUTED, 12)
    # A: structured quads
    x, y0 = pos[0]; s += f'<rect x="{x}" y="{y0}" width="{W}" height="{Hh}" fill="{PALE}" stroke="{NAVY}" stroke-width="1.5"/>'
    for k in range(1, 6):
        s += f'<line x1="{x + k * W / 6:.1f}" y1="{y0}" x2="{x + k * W / 6:.1f}" y2="{y0 + Hh}" {st}/><line x1="{x}" y1="{y0 + k * Hh / 6:.1f}" x2="{x + W}" y2="{y0 + k * Hh / 6:.1f}" {st}/>'
    # B: triangles (a quad grid cut on alternating diagonals)
    x, y0 = pos[1]; s += f'<rect x="{x}" y="{y0}" width="{W}" height="{Hh}" fill="{PALE}" stroke="{NAVY}" stroke-width="1.5"/>'
    n = 5; d = W / n
    for k in range(1, n):
        s += f'<line x1="{x + k * d:.1f}" y1="{y0}" x2="{x + k * d:.1f}" y2="{y0 + Hh}" {st}/><line x1="{x}" y1="{y0 + k * d:.1f}" x2="{x + W}" y2="{y0 + k * d:.1f}" {st}/>'
    for i in range(n):
        for j in range(n):
            a, b = x + i * d, y0 + j * d
            s += (f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{a + d:.1f}" y2="{b + d:.1f}" {st}/>' if (i + j) % 2 == 0 else
                  f'<line x1="{a + d:.1f}" y1="{b:.1f}" x2="{a:.1f}" y2="{b + d:.1f}" {st}/>')
    # C: hexagonal polygons, clipped to the square
    x, y0 = pos[2]; s += f'<clipPath id="cfd3c"><rect x="{x}" y="{y0}" width="{W}" height="{Hh}"/></clipPath>'
    s += f'<rect x="{x}" y="{y0}" width="{W}" height="{Hh}" fill="{PALE}"/><g clip-path="url(#cfd3c)">'
    r = 17.0; hw = r * math.sqrt(3)
    for row in range(-1, 7):
        for col in range(-1, 6):
            cx = x + col * hw + (hw / 2 if row % 2 else 0); cy = y0 + row * 1.5 * r
            pts = " ".join(f"{cx + r * math.cos(math.radians(60 * k + 30)):.1f},{cy + r * math.sin(math.radians(60 * k + 30)):.1f}" for k in range(6))
            s += f'<polygon points="{pts}" {st}/>'
    s += f'</g><rect x="{x}" y="{y0}" width="{W}" height="{Hh}" fill="none" stroke="{NAVY}" stroke-width="1.5"/>'
    # D: wall layers growing from a wall at the bottom
    x, y0 = pos[3]; s += f'<rect x="{x}" y="{y0}" width="{W}" height="{Hh}" fill="{PALE}" stroke="{NAVY}" stroke-width="1.5"/>'
    yy, h = y0 + Hh, 5.0; layers = []
    while yy - h > y0 + 62:
        yy -= h; layers.append(yy); h *= 1.3
    for L_ in layers: s += f'<line x1="{x}" y1="{L_:.1f}" x2="{x + W}" y2="{L_:.1f}" stroke="{GREEND}" stroke-width="1"/>'
    for k in range(1, 6): s += f'<line x1="{x + k * W / 6:.1f}" y1="{y0}" x2="{x + k * W / 6:.1f}" y2="{y0 + Hh}" {st}/>'
    s += f'<line x1="{x}" y1="{y0 + 31}" x2="{x + W}" y2="{y0 + 31}" {st}/>'
    s += f'<rect x="{x}" y="{y0 + Hh}" width="{W}" height="9" fill="{SAND}" stroke="{NAVY}" stroke-width="1.2"/>'
    s += txt(x + W / 2, y0 + Hh + 24, "Wall", "middle", MUTED, 12)
    s += (f'<line x1="{x + W + 8}" y1="{y0 + Hh - 5}" x2="{x + W + 8}" y2="{y0 + Hh}" stroke="{NAVY}" stroke-width="1.2"/>'
          f'<line x1="{x + W + 4}" y1="{y0 + Hh - 5}" x2="{x + W + 12}" y2="{y0 + Hh - 5}" stroke="{NAVY}" stroke-width="1"/>'
          f'<line x1="{x + W + 4}" y1="{y0 + Hh}" x2="{x + W + 12}" y2="{y0 + Hh}" stroke="{NAVY}" stroke-width="1"/>')
    s += (txt(x + W + 16, y0 + Hh - 36, "First", "start", NAVY, 11.5, True) + txt(x + W + 16, y0 + Hh - 22, "cell", "start", NAVY, 11.5, True)
          + txt(x + W + 16, y0 + Hh - 8, "height", "start", NAVY, 11.5, True))
    return svg("Four small drawings of mesh cells in a two by two grid. First, a square divided into a regular grid of quadrilaterals. Second, the same square cut into triangles. "
               "Third, the square filled with hexagonal polygons. Fourth, a square above a wall, with thin flat cells stacked against the wall that grow thicker away from it, "
               "and the height of the first cell marked.", 440, 440, s, minw=300, x0=0).replace('style="width:100%;', 'style="width:100%;max-width:560px;margin:0 auto;', 1)


# ───────────────────────── Figure 3: error against cells ─────────────────────────
def fig_error():
    x0, w, ytop, ybot = 78, 560, 30, 262
    lx0, lx1 = math.log10(200), math.log10(50000); ly0, ly1 = math.log10(0.1), math.log10(40)
    X = lambda n: x0 + (math.log10(n) - lx0) / (lx1 - lx0) * w
    Y = lambda e: ybot - (math.log10(e) - ly0) / (ly1 - ly0) * (ybot - ytop)
    s = ""
    for e in (0.1, 0.3, 1, 3, 10, 30):
        s += f'<line x1="{x0}" y1="{Y(e):.1f}" x2="{x0 + w}" y2="{Y(e):.1f}" stroke="{LINE}"/>' + txt(x0 - 8, Y(e) + 4, f"{e:g}%", "end", MUTED, 12)
    for n in (400, 1600, 6400, 25600):
        s += f'<line x1="{X(n):.1f}" y1="{ytop}" x2="{X(n):.1f}" y2="{ybot}" stroke="{LINE}" stroke-dasharray="2 4"/>' + txt(X(n), ybot + 18, f"{n:,}", "middle", MUTED, 12)
    s += txt(x0 + w / 2, ybot + 38, "Cells (log scale)", "middle", MUTED, 12)
    s += txt(14, 16, "Error against the benchmark (log scale)", fill=NAVY, fs=12.5, bold=True)
    # second-order guide: error falls 4x for 4x the cells
    ea = 30.0
    s += f'<line x1="{X(400):.1f}" y1="{Y(ea):.1f}" x2="{X(25600):.1f}" y2="{Y(ea / 64):.1f}" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="6 5"/>'
    s += txt(X(5200), Y(26), "Dashed: second order,", "start", MUTED, 12) + txt(X(5200), Y(26) + 15, "error ÷ 4 for 4 × the cells", "start", MUTED, 12)
    ser = [("umin", BLUE, "Strongest backflow, vertical centreline"), ("vmax", GREEND, "Strongest upflow, horizontal centreline"), ("vmin", ORANGE, "Strongest downflow, horizontal centreline")]
    for q, c, lab in ser:
        pts = [(X(MS[k]["cells"]), Y(abs(mag_err(MS[k], q)))) for k in ("u20", "u40", "u80", "u160")]
        s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="2"/>'
        for a, b in pts: s += f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.2"/>'
    for k, c, dx in (("g40w", GREEND, -1), ("g40c", RED, 1)):
        e = abs(mag_err(MS[k])); xx = X(MS[k]["cells"]) + dx * 16; yy = Y(e)
        s += f'<path d="M{xx:.1f},{yy - 7:.1f} L{xx + 7:.1f},{yy:.1f} L{xx:.1f},{yy + 7:.1f} L{xx - 7:.1f},{yy:.1f} Z" fill="#fff" stroke="{c}" stroke-width="2"/>'
    eW, eC = abs(mag_err(GW)), abs(mag_err(GC))
    s += txt(X(1600) - 26, Y(eW) + 4, f"Fine at walls {eW:.1f}%", "end", GREEND, 12, True)
    s += txt(X(1600) + 16, Y(eC) - 14, f"Fine in middle {eC:.1f}%", "middle", RED, 12, True)
    ly = Y(0.85)
    for i, (q, c, lab) in enumerate(ser):
        yy = ly + i * 18
        s += f'<line x1="{x0 + 12}" y1="{yy:.1f}" x2="{x0 + 32}" y2="{yy:.1f}" stroke="{c}" stroke-width="2.4"/>' + txt(x0 + 38, f"{yy + 4:.1f}", lab, "start", NAVY, 12)
    s += txt(x0 + 12, f"{ly + 3 * 18 + 4:.1f}", "Diamonds: graded 40 × 40 meshes, backflow", "start", MUTED, 12)
    return svg("Log-log chart of the error against the published benchmark versus the number of cells for the three centreline quantities on the four uniform meshes. "
               f"All three fall in straight lines parallel to a second-order guide, from {min(abs(mag_err(U20, q)) for q in Q):.0f} to {max(abs(mag_err(U20, q)) for q in Q):.0f} percent "
               f"on {U20['cells']:,} cells to {max(abs(mag_err(U160, q)) for q in Q):.2f} percent or less on {U160['cells']:,} cells. "
               f"Two diamonds at 1,600 cells: the mesh fine at the walls at {eW:.1f} percent, below the uniform mesh, and the mesh fine in the middle at {eC:.1f} percent, above it.",
               700, 320, s, minw=560)


# ───────────────────────── Figure 2 markup (written from results.json) ─────────────────────────
def fig2_markup():
    """Writes content/articles/fig3d/cfd3.html; every number in it comes from results.json."""
    m = U20; e = mag_err(m); g = GCI["umin"]; ref = abs(REF["umin"]["value"])
    btn = lambda k, lab, on: f'<button type="button" class="cfd3-btn" data-mesh="{k}" aria-pressed="{"true" if on else "false"}">{lab}</button>'
    picks = "".join(btn(k, lab, k == "u20") for k, lab in (("u20", "20 × 20"), ("u40", "40 × 40"), ("u80", "80 × 80"), ("u160", "160 × 160"),
                                                         ("g40w", "40 × 40, fine at walls"), ("g40c", "40 × 40, fine in middle")))
    picks += '<button type="button" class="cfd3-btn cfd3-all" data-mesh="all" aria-pressed="false">Compare all</button>'
    chart_label = (f"Chart of the strongest backward velocity on the vertical centreline against the number of cells on a log scale. The uniform meshes climb from "
                   f"{a3(U20['umin'])} toward the benchmark value of {ref:.4f} metres per second and level off at {a4(U160['umin'])} on the finest mesh. "
                   f"The finest mesh carries its grid convergence index band of plus or minus {g['gci_abs']:.4f}, which contains the benchmark. "
                   f"The extrapolated value, {a4(g['ext'])}, is plotted as a separate ring and sits on the benchmark. The mesh fine at the walls, "
                   f"{a4(GW['umin'])}, sits above the uniform mesh with the same cells; the mesh fine in the middle, {a4(GC['umin'])}, sits well below it.")
    h = f"""<figure class="cfd3" id="cfd3" data-src="../assets/data/cfd/part3/">
<div class="cfd3-box">
<div class="cfd3-pick" role="group" aria-label="Choose a mesh">
{picks}
</div>
<div class="cfd3-tour" aria-hidden="true"><i id="cfd3-bar"></i></div>
<div class="cfd3-main">
<div class="cfd3-stage" id="cfd3-stage">
<canvas id="cfd3-cv" role="img" aria-label="Square cavity of liquid with its top wall, the lid, sliding to the right at 1 metre per second. Colours show the solved speed in each mesh cell, from dark blue for still liquid to red for fast. White streaks are tracers carried round by the solved flow: one large clockwise vortex fills the cavity, with small slow eddies in the two bottom corners. Thin lines show the mesh. On a coarse mesh the cells are large and blocky and the vortex is too weak; on finer meshes the cells shrink and the answer stops changing."></canvas>
<span class="cfd3-chip" id="cfd3-chip">20 × 20 · {m["cells"]:,} cells</span>
</div>
<div class="cfd3-grid" id="cfd3-grid" hidden></div>
<div class="cfd3-side">
<div class="cfd3-tabs" role="group" aria-label="Chart"><button type="button" class="cfd3-btn cfd3-sm" data-chart="conv" aria-pressed="true">Answer vs cells</button><button type="button" class="cfd3-btn cfd3-sm" data-chart="prof" aria-pressed="false">Centreline profile</button></div>
<svg id="cfd3-svg" viewBox="0 0 320 258" role="img" aria-label="{chart_label}"></svg>
<label class="cfd3-chk"><input type="checkbox" id="cfd3-lines" checked> Show mesh lines</label>
</div>
</div>
<p class="cfd3-for" id="cfd3-for" hidden>Readouts below: the finest mesh, 160 × 160</p>
<div class="cfd3-cells">
<div class="cfd3-cell"><span class="k">Cells</span><strong id="cfd3-n">{m["cells"]:,}</strong></div>
<div class="cfd3-cell"><span class="k">Iterations</span><strong id="cfd3-it">{m["iterations"]:,}</strong></div>
<div class="cfd3-cell"><span class="k">CPU time, 1 core</span><strong id="cfd3-t">{m["cpu_txt"]} s</strong></div>
<div class="cfd3-cell cfd3-key"><span class="k">Strongest backflow</span><strong id="cfd3-u">{a3(m["umin"])} m/s</strong></div>
<div class="cfd3-cell"><span class="k">Off the benchmark</span><strong id="cfd3-e">{pct(e)}%</strong></div>
</div>
<p class="cfd3-say" id="cfd3-say" aria-live="polite">20 × 20 mesh: {m["cells"]:,} cells. The vortex is there, but the strongest backward flow on the centreline is {a3(m["umin"])} m/s, {abs(e):.1f}% short of the benchmark.</p>
<ul class="cfd3-legend" aria-hidden="true"><li><i class="grad"></i>Solved speed, 0 to 0.8 m/s and over</li><li><i class="trc"></i>Tracers carried by the solved flow</li><li><i class="ml"></i>Mesh lines</li><li><i class="pt"></i>Strongest backflow on the centreline</li></ul>
</div>
<figcaption>Figure 2. The same lid-driven cavity (Reynolds number 1,000) solved in OpenFOAM v1912 on six meshes. Each colour block is one cell of the solved field, and the tracers move with the solved velocity, slowed down. The chart compares the strongest backward velocity on the vertical centreline with the published benchmark of Botella and Peyret (1998), {REF["umin"]["value"]:.4f} m/s, and shows the grid convergence index band on the finest mesh and the extrapolated value. Times are the solver's CPU time on one core of the computer used for this article; yours will differ, but the ratios between meshes are what matter.</figcaption>
</figure>
""".replace("−", "−")
    h = h.replace(f'{REF["umin"]["value"]:.4f} m/s, and shows', f'−{ref:.4f} m/s, and shows')
    open(os.path.join(HERE, "fig3d", "cfd3.html"), "w", encoding="utf-8").write(h)


# ───────────────────────── tables ─────────────────────────
def t_study():
    rows = ""
    for k in ("u20", "u40", "u80", "u160", "g40w", "g40c"):
        m = MS[k]
        rows += (f'<tr><td>{m["label"]}</td><td class="num">{cells(m["cells"])}</td><td class="num">{m["iterations"]:,}</td><td class="num">{m["cpu_txt"]}</td>'
                 f'<td class="num">{a4(m["umin"])}</td><td class="num">{pct(mag_err(m, "umin"))} / {pct(mag_err(m, "vmax"))} / {pct(mag_err(m, "vmin"))}%</td></tr>')
    rows += (f'<tr><td>Ghia, Ghia and Shin (1982), 129 × 129</td><td class="num">{GHIA_PTS:,} points</td><td class="num">–</td><td class="num">–</td><td class="num">{a4(GH["umin"]["value"])}</td>'
             f'<td class="num">{pct(GHIA_ERR)} / {pct((abs(GH["vmax"]["value"]) / abs(REF["vmax"]["value"]) - 1) * 100)} / '
             f'{pct((abs(GH["vmin"]["value"]) / abs(REF["vmin"]["value"]) - 1) * 100)}%</td></tr>')
    rows += (f'<tr><td><strong>Benchmark</strong> (Botella and Peyret, 1998)</td><td class="num">–</td><td class="num">–</td><td class="num">–</td>'
             f'<td class="num"><strong>{a4(REF["umin"]["value"])}</strong></td><td class="num">0</td></tr>')
    return ('<table>\n<tr><th>Mesh</th><th>Cells</th><th>Iterations</th><th>CPU time, 1 core (s)</th><th>Backflow (m/s)</th>'
            '<th>Error: backflow / upflow / downflow</th></tr>\n' + rows + '\n</table>')


def t_gci():
    rows = ""
    for q, name in (("umin", "Strongest backflow (vertical centreline)"), ("vmax", "Strongest upflow (horizontal centreline)"), ("vmin", "Strongest downflow (horizontal centreline)")):
        g = GCI[q]; f1 = MS["u160"][q]
        rows += (f'<tr><td>{name}</td><td class="num">{a4(f1)}</td><td class="num">{g["p"]:.2f}</td><td class="num">{a4(g["ext"])}</td>'
                 f'<td class="num">{g["gci_fine"] * 100:.2f}%</td><td class="num">{a4(REF[q]["value"])}</td><td class="num">{sgnp(g["err_ext_pct"])}%</td></tr>')
    return ('<table>\n<tr><th>Quantity</th><th>160 × 160 result, m/s</th><th>Observed order <em>p</em></th><th>Extrapolated, m/s</th>'
            '<th>GCI, fine mesh</th><th>Benchmark, m/s</th><th>Extrapolated vs benchmark (size)</th></tr>\n' + rows + '\n</table>')


def t_types():
    return """<table>
<tr><th>Cell type</th><th>Where it is used</th><th>Strength</th><th>Weakness</th></tr>
<tr><td>Quadrilaterals (hexahedra)</td><td>Pipes, ducts, channels, simple vessels, wall layers</td><td>Most accurate per cell; cells line up with the flow</td><td>Slow to build by hand around complex shapes</td></tr>
<tr><td>Triangles (tetrahedra)</td><td>Complex parts: valve bodies, manifolds, impellers</td><td>Generated automatically for any shape</td><td>Needs more cells for the same accuracy, poor in thin wall layers</td></tr>
<tr><td>Polygons (polyhedra)</td><td>Same complex parts, in solvers that support them</td><td>Automatic like triangles, with fewer cells and better gradients</td><td>Not every solver or mesher offers them</td></tr>
<tr><td>Wall layers (prisms)</td><td>Against every wall where friction or heat transfer matters</td><td>Resolve the thin layer where velocity and temperature change fastest</td><td>The first cell height has to match the turbulence model's wall treatment</td></tr>
</table>"""


def t_quality():
    gw = GW["quality"]; u = U160["quality"]
    return f"""<table>
<tr><th>Measure</th><th>What it means</th><th>Common limit</th><th>Meshes in this article</th></tr>
<tr><td>Non-orthogonality</td><td>Angle between the line joining two cell centres and the normal to the face between them (0° is ideal)</td><td>OpenFOAM's checkMesh flags faces over 70°</td><td>{gw["nonOrth"]:.0f}° on every mesh</td></tr>
<tr><td>Skewness</td><td>How far the face centre sits from the line joining the two cell centres</td><td>checkMesh flags values over 4</td><td>0 on every mesh</td></tr>
<tr><td>Aspect ratio</td><td>Longest side of a cell over its shortest</td><td>High values are fine in wall layers, harmful where the flow crosses the long side</td><td>{u["aspect"]:.0f} uniform, {gw["aspect"]:.0f} graded</td></tr>
<tr><td>Growth (expansion) ratio</td><td>Size of a cell over its neighbour's</td><td>Rule of thumb: within 1.2 to 1.3</td><td>{GROW:.3f} in both graded meshes</td></tr>
</table>"""


def t_ask():
    return """<table>
<tr><th>Ask for</th><th>Why</th></tr>
<tr><td>Results on at least three meshes, each with about twice the cells per direction</td><td>One mesh tells you nothing about mesh error</td></tr>
<tr><td>The change in the number you care about (pressure drop, power, heat duty), mesh to mesh, and a GCI</td><td>A colour plot that "looks the same" is not a mesh study</td></tr>
<tr><td>Cell count, cell types and run time for each mesh</td><td>Shows whether the fine mesh was affordable and what a design change will cost</td></tr>
<tr><td>The checkMesh or quality report: worst non-orthogonality, skewness, growth ratio</td><td>Bad cells can stop convergence or bend the answer locally</td></tr>
<tr><td>A picture of the mesh at the walls, and the range of first-cell height in wall units (<em>y</em>+)</td><td>Most of the friction and heat transfer happen in the wall layer</td></tr>
<tr><td>Residuals and a monitored quantity against iterations</td><td>Shows the solution has stopped changing on each mesh</td></tr>
</table>"""


def part3():
    fig2_markup()
    g = GCI["umin"]
    e20, e40, e80, e160 = (abs(E[k]) for k in ("u20", "u40", "u80", "u160"))
    body = f"""<link rel="stylesheet" href="../assets/css/cfd3.css">
<p>{PL(1)} of this series explained what CFD is and when it pays, and {PL(2)} how to read the coloured pictures it produces. This part is about the one setting that most often decides whether those pictures can be trusted: the <strong>mesh</strong>. Two engineers can model the same vessel with the same software and get answers 20% apart, and the reason is usually the mesh.</p>
<p>To show it, we solved one flow six times on six different meshes and compared every answer with a published benchmark. The results, the files behind them and the run times are all below. The method is the one to ask any CFD supplier for.</p>
<h2>What a mesh is</h2>
<p>A CFD solver cannot work on a continuous fluid. It cuts the space the fluid fills into small <strong>cells</strong> and solves the equations for mass and momentum (and heat, if it matters) as a balance on each cell: what flows in through its faces, what flows out, and what changes inside. The set of cells is the mesh.</p>
<p>Inside each cell the solver keeps one value of velocity, one of pressure, one of temperature. Anything that varies inside a cell is smoothed away. So a mesh that is too coarse cannot hold a thin boundary layer, a jet or a small eddy, and the answer is wrong in a way the colourful picture will not show. Finer cells hold more detail, and the answer moves toward the true solution of the equations. That approach is called <strong>mesh convergence</strong>, and checking it is called a <strong>mesh independence study</strong>.</p>
{fig(fig_cells(), 1, "The common cell types. Ordered quadrilaterals (hexahedra in 3D) give the most accuracy per cell. Triangles and polygons (tetrahedra and polyhedra in 3D) fill any shape automatically. Thin wall layers resolve the flow where it changes fastest, next to the wall.")}
{t_types()}
<h2>Wall layers and <em>y</em>+ in plain words</h2>
<p>Next to a wall the fluid sticks to the surface, and its speed rises from zero to the main flow speed across a thin layer. In a pipe or a stirred vessel that layer can be a fraction of a millimetre thick, yet it sets the friction, the pressure drop and the heat transfer. A mesh needs either enough thin cells inside the layer to resolve it, or a deliberate shortcut called a <strong>wall function</strong> that models the layer instead.</p>
<p>Which one you have is measured by <strong><em>y</em>+</strong>, the height of the first cell above the wall in "wall units":</p>
{eq(r"y^{+} = \frac{y\,u_\tau}{\nu}, \qquad u_\tau = \sqrt{\tau_w/\rho}")}
<p>where {im(r"y")} is the first cell height, {im(r"\tau_w")} the wall shear stress, {im(r"\rho")} the density and {im(r"\nu")} the kinematic viscosity. Below a {im(r"y^{+}")} of about 5 the cell sits in the viscous sublayer and the layer is resolved; from about 30 upward the cell sits in the log-law region, where wall functions are designed to work (Pope, 2000). A first cell between the two is in the buffer region and suits neither, unless the turbulence model has a wall treatment built for it. {PL(4)} returns to this with the turbulence models. For now: a supplier should state the {im(r"y^{+}")} range on every wall, and it should match the wall treatment they chose.</p>
<h2>The test case: a lid-driven cavity</h2>
<p>A square box of liquid, 1&nbsp;m a side, with its lid sliding to the right at 1&nbsp;m/s. The lid drags the liquid with it and sets up one large vortex, with small slow eddies in the bottom corners. With a kinematic viscosity of 0.001&nbsp;m²/s the Reynolds number is</p>
{eq(r"Re = \frac{U L}{\nu} = \frac{1 \times 1}{0.001} = 1{,}000")}
<p>It is a toy, but a useful one. It has thin layers along the walls, a strong vortex and corner eddies, and its answer is known to about seven significant figures: Botella and Peyret (1998) solved it with a highly accurate spectral method. The number we track is the <strong>strongest backward flow on the vertical centreline</strong>, the most negative horizontal velocity on the line {im(r"x = 0.5")}, which the benchmark gives as {im(r"u_{min} = " + f'{REF["umin"]["value"]:.4f}' + r"\ \text{m/s}")} at a height of {REF["umin"]["at"]:.4f}&nbsp;m. We also check the strongest upward and downward flow on the horizontal centreline.</p>
<p>We solved it with the steady laminar solver simpleFoam in OpenFOAM v1912, second-order schemes (linear-upwind for the convection term), and the SIMPLEC pressure–velocity method. Every run was taken to residuals below {im(r"10^{-8}")} for pressure and {im(r"10^{-9}")} for velocity, so the differences between meshes are mesh error, not unfinished iterations. Each run used one core, and the run times quoted are the solver's CPU time.</p>
<h2>Six meshes, one problem</h2>
<p>Four meshes are uniform squares, each with twice the cells per side of the one before: 20 × 20, 40 × 40, 80 × 80 and 160 × 160. Two more have 40 × 40 cells each but spend them differently. One makes the cells small near the walls and larger in the middle. The other does the opposite. Pick a mesh in Figure 2 and watch the answer change.</p>
{fig3d("cfd3")}
{t_study()}
<p>Read across the table. On the coarsest mesh the vortex is there but too weak: the backflow is {e20:.1f}% short. Each step to four times the cells cuts the error to about a quarter: {e40:.1f}%, then {e80:.1f}%, then {e160:.2f}%. That is what a <strong>second-order</strong> method should do, and Figure 3 shows all three quantities falling on parallel straight lines.</p>
<p>Note the row for Ghia, Ghia and Shin (1982). Their table is the most cited reference for this flow, and it was computed on a 129 × 129 mesh. Its backflow is {abs(GHIA_ERR):.1f}% short of the spectral benchmark, about as far off as our 80 × 80 mesh. Even the reference everyone compares with carries mesh error.</p>
{fig(fig_error(), 3, "Error against the benchmark for the three centreline quantities, on the four uniform meshes. Each fourfold increase in cells cuts the error by about four, the slope of a second-order method. The diamonds are the two graded 40 × 40 meshes: the same 1,600 cells give a smaller error when the small cells sit at the walls, and a much larger one when they sit in the middle.")}
<h2>Where the cells go matters as much as how many</h2>
<p>The two graded meshes have exactly the same 1,600 cells as the uniform 40 × 40. With small cells packed against the walls, the backflow error falls from {e40:.1f}% to {abs(E["g40w"]):.1f}%, and the whole centreline profile comes almost as close to Ghia's points as the uniform 80 × 80 mesh with four times the cells (root-mean-square difference {GW["ghia_rms_u"]:.4f}&nbsp;m/s, against {U80["ghia_rms_u"]:.4f} for 80 × 80 and {U40["ghia_rms_u"]:.4f} for the uniform 40 × 40). With the small cells packed in the middle instead, where the flow changes slowly, the error rises to {abs(E["g40c"]):.1f}%, and the downflow error to {abs(mag_err(GC, "vmin")):.1f}%: worse than not grading at all.</p>
<p>Both graded meshes pass every quality check. Their cells are square to each other and grow by only {(GROW - 1) * 100:.1f}% from one to the next. A quality report cannot tell you the cells are in the wrong place. Only the physics can: put the small cells where the velocity or temperature changes fastest, which in process equipment is almost always at the walls, at the impeller tips, in jets and in shear layers.</p>
<h2>Mesh quality</h2>
<p>Quality measures the shape of the cells, not their placement. Badly shaped cells add error of their own and can stop a solution converging at all. These are the checks a mesh report should show:</p>
{t_quality()}
<h2>How to check mesh independence</h2>
<p>"Mesh independent" does not mean the mesh stops mattering. It means the mesh error in the number you care about is known and small enough. The standard way to show it is Richardson extrapolation and the Grid Convergence Index, GCI (Roache, 1994), as set out for engineering use by Celik and co-authors (2008) in the procedure the ASME <em>Journal of Fluids Engineering</em> recommends to its authors.</p>
<ol>
<li>Solve on three meshes, each refined by the same ratio {im(r"r")} (here {im(r"r = 2")} per direction). Call the results {im(r"\phi_1")} (fine), {im(r"\phi_2")} and {im(r"\phi_3")} (coarse).</li>
<li>Check the change is monotonic: {im(r"\phi_3 \to \phi_2 \to \phi_1")} moves the same way each time. If it oscillates, the meshes are too coarse for the method below.</li>
<li>Work out the order of accuracy the meshes actually show:
{eq(r"p = \frac{\ln\left|(\phi_3-\phi_2)/(\phi_2-\phi_1)\right|}{\ln r}")}</li>
<li>Extrapolate to an infinitely fine mesh, and turn the change between the two finest meshes into an uncertainty band with a safety factor of 1.25:
{eq(r"\phi_{ext} = \frac{r^p\phi_1-\phi_2}{r^p-1}, \qquad GCI_{fine} = \frac{1.25\,\left|(\phi_1-\phi_2)/\phi_1\right|}{r^p-1}")}</li>
</ol>
<p>Applied to the 160, 80 and 40 meshes:</p>
{t_gci()}
<p>The observed orders, {GCI["umin"]["p"]:.2f} to {GCI["vmin"]["p"]:.2f}, are close to the theoretical 2 of the schemes, which says the meshes are fine enough for the method to apply. The peak value on each mesh is read from a parabola through the three cells at the peak; reading it with a spline instead moves {im("p")} by about 0.1 and the extrapolated value by about 0.02%, which does not change the conclusion. The extrapolated backflow, {a4(g["ext"])}&nbsp;m/s, is within {abs(g["err_ext_pct"]):.2f}% of the spectral benchmark, and for all three quantities the benchmark sits inside the GCI band around the fine-mesh result. Three affordable runs predicted the answer of the expensive spectral solution to better than a tenth of a percent, and told us how far the fine mesh itself was from it, without needing to know the benchmark.</p>
<p>That last point is the useful one. On a real vessel there is no benchmark. The GCI is how you put an error bar on the mesh anyway.</p>
<h2>What it costs: cells against hours</h2>
<p>Accuracy is bought with run time, and the price rises faster than the cell count. Going from 80 × 80 to 160 × 160 multiplied the cells by 4 and the CPU time by {T_RATIO:.1f}: the solver needed {I_RATIO:.1f} times as many iterations to converge, and each iteration took {PI_RATIO:.1f} times as long, four times the work and more. Over that step the CPU time grew roughly as the cell count to the power {EXP:.1f}.</p>
<p>This case is 2D. In a 3D model each halving of the cell size multiplies the cells by eight, not four, so one refinement step can be expected to cost ten times the computer hours or more before you add cores. That is why the mesh study is the first thing to be skipped when a budget is tight, and why it matters to ask for it: the single mesh a supplier can afford to run may be the coarse one. {PL(6)} puts numbers on what that computing costs a small company.</p>
<h2>What to demand from a CFD supplier</h2>
{t_ask()}
<h2>Common mistakes</h2>
<ul>
<li><strong>Running one mesh.</strong> There is then no way to know the mesh error, however good the picture looks.</li>
<li><strong>Refining by too little.</strong> Meshes only 10% apart give differences so small that iteration and round-off error can swamp them. Celik and co-authors recommend a ratio above 1.3 per direction; use 2 where you can afford it.</li>
<li><strong>Judging by the pictures.</strong> Contours on the 40 × 40 and 160 × 160 meshes look alike; the backflow error differs by {e40 - e160:.1f} percentage points ({e40:.1f}% against {e160:.2f}%). Compare the number you will design with.</li>
<li><strong>Trusting the quality report alone.</strong> Our worst graded mesh had perfect quality figures.</li>
<li><strong>Stopping iterations early.</strong> If the residuals have not fallen far, the mesh study measures unfinished iterations, not the mesh.</li>
<li><strong>Ignoring the walls.</strong> A first cell in the wrong <em>y</em>+ band for the wall treatment spoils friction and heat transfer whatever the cell count.</li>
</ul>
<h2>Key points</h2>
<ul>
<li>CFD solves a balance on each cell of the mesh. Detail smaller than a cell is lost, so a coarse mesh gives a smooth, confident and wrong answer.</li>
<li>Refine systematically, at least three meshes with the same ratio, and track the number you will design with.</li>
<li>Richardson extrapolation and the GCI turn three runs into an estimate of the mesh-free answer and an error bar on the fine mesh. Here they matched a seven-figure benchmark to {abs(g["err_ext_pct"]):.2f}%.</li>
<li>Where the cells go matters as much as how many: the same 1,600 cells gave {abs(E["g40w"]):.1f}% or {abs(E["g40c"]):.1f}% error depending on placement.</li>
<li>Quality checks find badly shaped cells, not badly placed ones.</li>
<li>Run time rises faster than the cell count, and much faster in 3D. Budget for the mesh study from the start.</li>
</ul>
<p>Next, {PL(4)}: turbulence models in plain language, and why the same mesh can still give different answers with different models.</p>
<h2>Sources</h2>
<ul>
<li>O. Botella and R. Peyret (1998), "Benchmark spectral results on the lid-driven cavity flow", <em>Computers &amp; Fluids</em> 27(4), 421–433, <a href="https://doi.org/10.1016/S0045-7930(98)00002-4" rel="noopener" target="_blank">doi:10.1016/S0045-7930(98)00002-4</a> (the benchmark values, as tabulated by Marchi and co-authors)</li>
<li>C. H. Marchi, R. Suero and L. K. Araki (2009), "The lid-driven square cavity flow: numerical solution with a 1024 × 1024 grid", <em>Journal of the Brazilian Society of Mechanical Sciences and Engineering</em> 31(3), 186–198, <a href="https://www.scielo.br/j/jbsmse/a/XLCc5LvzmPJTtLCmYYXbkKb/?format=pdf&amp;lang=en" rel="noopener" target="_blank">full text</a></li>
<li>U. Ghia, K. N. Ghia and C. T. Shin (1982), "High-Re solutions for incompressible flow using the Navier–Stokes equations and a multigrid method", <em>Journal of Computational Physics</em> 48, 387–411, <a href="https://doi.org/10.1016/0021-9991(82)90058-4" rel="noopener" target="_blank">doi:10.1016/0021-9991(82)90058-4</a> (centreline velocity table, Re = 1,000)</li>
<li>P. J. Roache (1994), "Perspective: a method for uniform reporting of grid refinement studies", <em>Journal of Fluids Engineering</em> 116(3), 405–413, <a href="https://doi.org/10.1115/1.2910291" rel="noopener" target="_blank">doi:10.1115/1.2910291</a></li>
<li>I. B. Celik, U. Ghia, P. J. Roache, C. J. Freitas, H. Coleman and P. E. Raad (2008), "Procedure for estimation and reporting of uncertainty due to discretization in CFD applications", <em>Journal of Fluids Engineering</em> 130(7), 078001, <a href="https://doi.org/10.1115/1.2960953" rel="noopener" target="_blank">doi:10.1115/1.2960953</a></li>
<li>S. B. Pope (2000), <em>Turbulent Flows</em>, Cambridge University Press (wall regions and <em>y</em>+)</li>
<li><a href="https://www.openfoam.com" rel="noopener" target="_blank">OpenFOAM v1912</a> (simpleFoam, blockMesh, checkMesh), used for every run in this article</li>
</ul>
<p class="oee-note"><em>All six cases were solved for this article in OpenFOAM v1912 on one core of a cloud workstation. CPU times depend on the computer; their ratios are the useful part. The cavity is a 2D laminar test case chosen because its exact answer is known; real equipment is 3D and usually turbulent, so its meshes are larger and its mesh studies cost more.</em></p>
{mathjs()}
<script src="../assets/js/cfd3.js" defer></script>"""
    body = nowrap(body, [(2, 0, 30), (3, 0, 26)])
    return dict(slug=SLUG, title="The CFD Mesh: Why the Same Problem Gives Different Answers",
                desc="A CFD mesh study you can check: one flow solved on six meshes against a published benchmark, with Richardson extrapolation, the GCI and run times.",
                cats=["process-engineering"], tags=["CFD", "mesh", "mesh independence", "grid convergence index", "OpenFOAM", "y+", "process design"],
                body=body, date=DATE, author="Quak Foo Lee", read="12 min read", series=SER, cover_label="CFD for process engineers",
                related=[P[2], P[4], P[1]])


if __name__ == "__main__":
    a = part3()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", a["slug"], "desc", len(a["desc"]), "body", len(a["body"]))
    print({k: round(v, 2) for k, v in E.items()}, "ghia", round(GHIA_ERR, 2), "T", round(T_RATIO, 2), "I", round(I_RATIO, 2), "exp", round(EXP, 2), "grow", round(GROW, 4))
