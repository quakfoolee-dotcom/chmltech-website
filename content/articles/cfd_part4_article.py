"""CFD series, Part 4: turbulence models in plain language (V5.88).

One case, six RANS models, one measured answer: the backward-facing step of Driver and Seegmiller (1985), solved here
with OpenFOAM v1912 simpleFoam (cases, scripts and logs in content/cfd/part4/). Every number comes from
content/cfd/part4/results.json, written by content/cfd/part4/export.py from the solver output.

Usage:  (cd content/cfd/part4 && ./run_all.sh "<model:level ...>" && ./run_extra.sh && python3 export.py)
        python3 content/articles/cfd_part4_article.py     # writes the article JSON and assets/data/cfd/part4/summary.json
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from sizing_articles import fig3d, svg, fig, txt, CSS, NAVY, BLUE, GREEN, GREEND, ORANGE, RED, MUTED, LINE, PALE, GREENF, ORANGEF, eq, im, mathjs, tn
from feed_articles import nowrap, DEFS

DATE = "2026-11-29"
SLUG = "turbulence-models-in-plain-language"
SER = {"name": "CFD series", "part": 4, "of": 6}
C1 = "what-cfd-is-and-when-it-is-worth-paying-for"
C2 = "how-to-read-a-cfd-result-contours-vectors-and-streamlines"
C3 = "the-cfd-mesh-why-the-same-problem-gives-different-answers"
C5 = "can-you-trust-cfd-checking-it-against-hand-calculations"
C6 = "buy-outsource-or-build-what-cfd-costs-a-small-company"
AG = "sizing-an-agitator-impeller-types-flow-patterns-and-power"
JK = "sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity"
LINE_POST = "sizing-a-line-velocity-pressure-drop-and-pipe-schedule"
P = lambda n, s: f'<a href="{s}.html">Part&nbsp;{n}</a>'

R = json.load(open(os.path.join(ROOT, "content", "cfd", "part4", "results.json"), encoding="utf-8"))
MS = R["measured"]
MOD = {m["id"]: m for m in R["models"]}
MESH = {(m["model"], m["level"]): m for m in R["mesh"]}
H_MM, UREF, ν = 12.7, 44.2, 44.2 * 0.0127 / 36000

f0 = lambda x: f"{x:,.0f}"
f1 = lambda x: f"{x:,.1f}"
f2 = lambda x: f"{x:,.2f}"
pct = lambda m: ("+" if m["err_pct"] >= 0 else "−") + f1(abs(m["err_pct"])) + "%"
ORDER = ["ke", "rng", "rke", "kw", "sst", "sa"]
REF = {"ke": "Launder and Spalding (1974)", "rng": "Yakhot et al. (1992)", "rke": "Shih et al. (1995)",
       "kw": "Wilcox (1998)", "sst": "Menter (1994); Menter et al. (2003)", "sa": "Spalart and Allmaras (1992)"}
best = min(R["models"], key=lambda m: abs(m["err_pct"]))
LOW_NU = min(R["models"], key=lambda m: m["nut_sl"]); LONG = max(R["models"], key=lambda m: m["xr_H"])
worst = max(R["models"], key=lambda m: abs(m["err_pct"]))
spread_lo = min(m["xr_H"] for m in R["models"]); spread_hi = max(m["xr_H"] for m in R["models"])
within = [m for m in R["models"] if abs(m["xr_H"] - MS["xr"]) <= MS["unc"]]
cells_med = MOD["sst"]["ncells"]
t_med = [m["runtime_s"] for m in R["models"]]
RES_LO = min(v for m in R["models"] for k, v in m["residuals"].items() if k in ("Ux", "Uy", "p")); RES_HI = max(v for m in R["models"] for k, v in m["residuals"].items() if k in ("Ux", "Uy", "p"))
BND = {m["id"]: m["bounded_iters"] / m["iters"] * 100 for m in R["models"]}
sci = lambda x: f"{x:.0e}".replace("e-0", "×10<sup>−").replace("e-", "×10<sup>−") + "</sup>"
XR_DRIFT = max(abs(m["xr_history"][-1][1] - m["xr_history"][1][1]) for m in R["models"])   # from the half-way write to the end

# mesh and wall-treatment study
def ms(model, lev): return MESH.get((model, lev))
WR_SST = (ms("kOmegaSST", "resolved")["xr_H"] / ms("kOmegaSST", "medium")["xr_H"] - 1) * 100
WR_SA = (ms("SpalartAllmaras", "resolved")["xr_H"] / ms("SpalartAllmaras", "medium")["xr_H"] - 1) * 100
mesh_models = [("kOmegaSST", "k–ω SST"), ("kEpsilon", "Standard k–ε"), ("SpalartAllmaras", "Spalart–Allmaras")]
mesh_span = {m: [ms(m, l)["xr_H"] for l in ("coarse", "medium", "fine") if ms(m, l)] for m, _ in mesh_models}
mesh_dev = max([abs(v[2] - v[1]) / v[2] * 100 for v in mesh_span.values() if len(v) == 3] or [float("nan")])   # medium against fine, worst model
model_dev = (spread_hi - spread_lo) / MS["xr"] * 100


SAY = {
    "ke": "Standard k–ε gives the shortest bubble of the six, the model's well-known weakness in separated flow. It also leans hardest on its wall function, used here in reversed flow.",
    "rng": "RNG k–ε adds a term that cuts the eddy viscosity where the flow is strained hard, as it is in the separated shear layer. The bubble grows back close to the measured length.",
    "rke": "Realizable k–ε lets the model constant Cμ fall where the strain is high, so the stresses stay physically possible. It has the least eddy viscosity in the early shear layer of the six, and the longest bubble.",
    "kw": "Wilcox's k–ω carries the turbulence frequency ω instead of ε. It puts more eddy viscosity into the early shear layer than SST does, and reattaches earlier.",
    "sst": "SST uses k–ω near the wall and k–ε further out, and caps the eddy viscosity where the shear stress would exceed what a boundary layer can carry. That cap is what keeps the bubble long.",
    "sa": "Spalart–Allmaras carries a single equation for the eddy viscosity itself. It has the most eddy viscosity in the early shear layer of the six and reattaches early on this wall-function mesh; it was built to be used with the wall layer resolved.",
}


def fig_case():
    """Figure 1: the step, its dimensions and the recirculation bubble (heights to scale, lengths shortened)."""
    Hp = 30; y_t = 40; y_b = y_t + 9 * Hp; y_s = y_b - Hp; xs = 236; xr = xs + MS["xr"] * Hp
    s = DEFS + f'<defs><marker id="dm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker><marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker><marker id="ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker></defs>'
    s += f'<rect x="20" y="{y_t}" width="{xs - 20}" height="{y_s - y_t}" fill="{PALE}"/><rect x="{xs}" y="{y_t}" width="{740 - xs}" height="{y_b - y_t}" fill="{PALE}"/>'
    s += f'<path d="M{xs},{y_s} C{xs + 50},{y_s - 2} {xr - 70},{y_b - 18} {xr},{y_b} L{xs},{y_b} Z" fill="{ORANGEF}" stroke="{ORANGE}" stroke-dasharray="5 4"/>'
    s += f'<rect x="20" y="{y_s}" width="{xs - 20}" height="{y_b - y_s + 16}" fill="#C9CED8"/>'
    s += f'<path d="M20,{y_t} H740 M20,{y_s} H{xs} V{y_b} H740" fill="none" stroke="{NAVY}" stroke-width="2.2"/>'
    s += f'<line x1="20" y1="{y_t - 6}" x2="20" y2="{y_s + 6}" stroke="{NAVY}" stroke-dasharray="2 3"/><line x1="740" y1="{y_t - 6}" x2="740" y2="{y_b + 6}" stroke="{NAVY}" stroke-dasharray="2 3"/>'
    s += f'<line x1="90" y1="140" x2="210" y2="140" stroke="{BLUE}" stroke-width="2.4" marker-end="url(#ab)"/>' + txt(90, 128, f"U<tspan dy='3' font-size='9'>ref</tspan><tspan dy='-3'> = {UREF} m/s</tspan>", fill=BLUE, fs=12.5, bold=True)
    s += txt(70, y_s - 14, "Boundary layer about 1.5 H thick at x = −4 H", fill=MUTED, fs=11.5)
    s += txt(xs + 8, y_s + 15, "Reverse flow", fill=ORANGE, fs=11, bold=True)
    s += f'<line x1="{xs + 92}" y1="{y_b - 7}" x2="{xs + 26}" y2="{y_b - 7}" stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#ao)"/>'
    s += f'<line x1="{xr}" y1="{y_b}" x2="{xr}" y2="{y_b + 14}" stroke="{GREEND}" stroke-width="2"/>' + txt(xr, y_b + 30, f"Reattachment, measured x<tspan dy='3' font-size='9'>r</tspan><tspan dy='-3'> = {f2(MS['xr'])} H</tspan>", "middle", GREEND, 12, True)
    s += f'<line x1="{xs + 2}" y1="{y_b + 9}" x2="{xr - 2}" y2="{y_b + 9}" stroke="{MUTED}" marker-start="url(#dm)" marker-end="url(#dm)"/>'
    s += f'<line x1="{xs - 14}" y1="{y_s + 2}" x2="{xs - 14}" y2="{y_b - 2}" stroke="{MUTED}" marker-start="url(#dm)" marker-end="url(#dm)"/>' + txt(xs - 22, y_s + 20, f"H = {H_MM} mm", "end", NAVY, 12, True)
    s += f'<line x1="40" y1="{y_t + 2}" x2="40" y2="{y_s - 2}" stroke="{MUTED}" marker-start="url(#dm)" marker-end="url(#dm)"/>' + txt(48, 96, "8 H", fill=NAVY, fs=12, bold=True)
    s += f'<line x1="716" y1="{y_t + 2}" x2="716" y2="{y_b - 2}" stroke="{MUTED}" marker-start="url(#dm)" marker-end="url(#dm)"/>' + txt(708, 180, "9 H", "end", NAVY, 12, True)
    s += txt(28, 26, "Inlet 120 H upstream of the step (shortened here)", fill=MUTED, fs=11.5) + txt(734, 26, "Outlet 50 H downstream (shortened)", "end", MUTED, 11.5)
    s += txt(500, 178, "Main stream", "middle", BLUE, 12, True) + f'<line x1="450" y1="190" x2="550" y2="190" stroke="{BLUE}" stroke-width="2" marker-end="url(#ab)"/>'
    return svg("Sketch of the backward-facing step: a channel 8 step heights tall drops by one step height of 12.7 millimetres into a channel 9 step heights tall. "
               f"Air arrives at {UREF} metres per second with a boundary layer about 1.5 step heights thick. Behind the step the flow separates, a recirculating bubble "
               f"with reverse flow forms against the lower wall, and the main stream reattaches to the wall {f2(MS['xr'])} step heights downstream, as measured by Driver and Seegmiller.",
               760, y_b + 42, s)


def fig_mesh():
    """Figure 3: reattachment length on three meshes and on a wall-resolved mesh, three models."""
    x0, x1, X = 200, 720, lambda v: 200 + (v - 4.5) / 2.5 * 520
    levs = [("coarse", "Coarse", "#9DB7CC"), ("medium", "Medium", BLUE), ("fine", "Fine", NAVY), ("resolved", "Walls resolved", ORANGE)]
    s = ""; y = 44; rows = []
    for of, name in mesh_models:
        rows.append((of, name, y)); y += 22 + 22 * sum(1 for l, _, _ in levs if ms(of, l)) + 12
    h = y + 30
    s += f'<rect x="{X(MS["xr"] - MS["unc"]):.1f}" y="34" width="{X(MS["xr"] + MS["unc"]) - X(MS["xr"] - MS["unc"]):.1f}" height="{y - 44}" fill="{GREENF}"/>'
    s += f'<line x1="{X(MS["xr"]):.1f}" y1="34" x2="{X(MS["xr"]):.1f}" y2="{y - 10}" stroke="{GREEND}" stroke-width="1.5" stroke-dasharray="4 3"/>'
    s += txt(X(MS["xr"]), 26, f"Measured {f2(MS['xr'])} ± {f2(MS['unc'])}", "middle", GREEND, 12, True)
    for v in (4.5, 5.0, 5.5, 6.0, 6.5, 7.0):
        s += f'<line x1="{X(v):.1f}" y1="{y - 10}" x2="{X(v):.1f}" y2="{y - 4}" stroke="{MUTED}"/>' + txt(X(v), y + 10, f"{v:.1f}", "middle", MUTED, 12)
    s += txt(x1, y + 26, "Reattachment length, step heights (axis starts at 4.5)", "end", MUTED, 12)
    for of, name, yy in rows:
        s += txt(10, yy + 14, name, fill=NAVY, fs=13.5, bold=True)
        k = 1
        for l, lname, col in levs:
            m = ms(of, l)
            if not m: continue
            yb = yy + k * 22; k += 1
            s += txt(x0 - 10, yb + 12, f"{lname}, {f0(m['cells'] / 1000)}k cells", "end", MUTED, 11.5)
            s += f'<rect x="{x0}" y="{yb + 2}" width="{X(m["xr_H"]) - x0:.1f}" height="16" rx="3" fill="{col}"/>' + txt(X(m["xr_H"]) - 6, yb + 14, f2(m["xr_H"]), "end", "#FFFFFF" if l != "coarse" else NAVY, 12, True)
    label = "; ".join(f"{name}: " + ", ".join(f"{lname.lower()} {f2(ms(of, l)['xr_H'])}" for l, lname, _ in levs if ms(of, l)) for of, name in mesh_models)
    return svg("Bar chart of the computed reattachment length on coarse, medium and fine meshes with wall functions, and on a mesh that resolves the walls, "
               f"for three turbulence models, against the measured {f2(MS['xr'])} step heights. {label}.", 740, h, s)


def table_models():
    rows = [
        ("Spalart–Allmaras", "1: a working eddy viscosity", "Turbulence is carried along and grows or decays like a single substance, the eddy viscosity itself.",
         "Cheap and robust; attached boundary layers on walls", "Round jets, swirl and rotation, decaying turbulence; built for aircraft"),
        ("Standard k–ε", "2: energy k, dissipation ε", "Eddies have one size and one speed, set by how much energy they hold and how fast they lose it.",
         "Robust; flows away from walls; the long-time industrial default", "Separation, strong curvature, swirl and stagnation points; too much eddy viscosity in strained flow"),
        ("RNG k–ε", "2: k, ε", "As k–ε, with constants from a theory of the eddy scales and an extra term that lowers the eddy viscosity in rapidly strained flow.",
         "Separation and recirculation; moderate swirl", "Still an eddy-viscosity model: no real anisotropy"),
        ("Realizable k–ε", "2: k, ε", "As k–ε, with a model constant Cμ that changes with the strain so the stresses can never become physically impossible.",
         "Round jets, spreading, rotation, separation", "Still an eddy-viscosity model: no real anisotropy"),
        ("Wilcox k–ω", "2: k, frequency ω", "Carries the eddy frequency ω instead of ε, which behaves well right down to the wall.",
         "Boundary layers in adverse pressure gradients; needs no wall damping", "Sensitive to the ω value set in the free stream"),
        ("k–ω SST", "2: k, ω", "k–ω near walls, k–ε away from them, and a cap that keeps the shear stress below about 0.3 times the turbulent kinetic energy, as measured in boundary layers.",
         "Boundary layers heading into separation; a common default today", "Can over-predict the size of separated regions; strong swirl and stagnation still need care"),
    ]
    t = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in rows)
    return f'<p class="oee-cap">Table 1. The six turbulence models compared here</p>\n' + f"<table>\n<tr><th>Model</th><th>Equations added</th><th>What it assumes, in plain words</th><th>Usually good at</th><th>Usually weak at</th></tr>\n{t}\n</table>"


def table_results():
    t = ""
    for k in ORDER:
        m = MOD[k]
        t += (f"<tr><td>{m['name']}</td><td class=\"num\">{f2(m['xr_H'])}</td><td class=\"num\">{pct(m)}</td><td class=\"num\">{f0(m['nut_sl'])}</td>"
              f"<td class=\"num\">{f2(m['delta99_H_at_m4'])}</td><td class=\"num\">{f0(m['iters'])}</td><td class=\"num\">{f0(m['runtime_s'])}</td></tr>")
    return ('<p class="oee-cap">Table 3. Reattachment length and run data for the six models, medium mesh</p>\n' + "<table>\n<tr><th>Model</th><th class=\"num\">x<sub>r</sub>/H</th><th class=\"num\">Against measured</th><th class=\"num\">Mean ν<sub>t</sub>/ν, early shear layer</th>"
            "<th class=\"num\">Boundary layer at −4&nbsp;H, in&nbsp;H</th><th class=\"num\">Iterations</th><th class=\"num\">CPU time, 1 core, s</th></tr>\n"
            f"{t}\n<tr><td>Measured (Driver and Seegmiller)</td><td class=\"num\">{f2(MS['xr'])} ± {f2(MS['unc'])}</td><td class=\"num\">–</td><td class=\"num\">–</td><td class=\"num\">about 1.5</td><td class=\"num\">–</td><td class=\"num\">–</td></tr>\n</table>")


def table_mesh():
    t = ""
    for of, name in mesh_models:
        for l, lname in (("coarse", "Coarse, wall functions"), ("medium", "Medium, wall functions"), ("fine", "Fine, wall functions"), ("resolved", "Walls resolved")):
            m = ms(of, l)
            if not m: continue
            yp = f"{f1(m['yplus_up_mean'])}" if l != "resolved" else f"{f2(m['yplus_up_mean'])}"
            t += f"<tr><td>{name}</td><td>{lname}</td><td class=\"num\">{f0(m['cells'])}</td><td class=\"num\">{yp}</td><td class=\"num\">{f2(m['xr_H'])}</td><td class=\"num\">{f0(m['runtime_s'])}</td></tr>"
    return ('<p class="oee-cap">Table 4. Mesh and wall-treatment study</p>\n' + "<table>\n<tr><th>Model</th><th>Mesh</th><th class=\"num\">Cells</th><th class=\"num\">y<sup>+</sup> of first cell, upstream wall</th>"
            f"<th class=\"num\">x<sub>r</sub>/H</th><th class=\"num\">CPU time, 1 core, s</th></tr>\n{t}\n</table>"
            + f'<p class="oee-note"><em>Coarse standard k–ε diverged at the relaxation used elsewhere (0.9 for velocity, 0.7 for k and ε) and was run at 0.7 and 0.5. Spalart–Allmaras on the wall-resolved mesh diverged from a uniform start and was started from its medium-mesh solution, at 0.7 and 0.5. All other runs used 0.9 and 0.7.</em></p>')


def table_process():
    rows = [
        ("Pressure drop in straight pipe and fittings", "Attached flow, well understood", "k–ε or SST with wall functions; check against Darcy–Weisbach first (" + P(5, C5) + ")"),
        ("Sudden expansions, orifices, valve outlets, nozzles into vessels", "Separation and reattachment, like this step", "SST, RNG or realizable k–ε; never trust one model's bubble length"),
        ("Stirred tanks: power, pumping, blend pattern", "Rotating impeller, swirl, trailing vortices", "Realizable or RNG k–ε or SST with a rotating zone; power numbers are usually fine, blend time and gas cavities less so; LES for local detail"),
        ("Cyclones, swirl tubes, vortex breakers", "Strong swirl and a forced vortex core", "Eddy-viscosity models smear the vortex; use a Reynolds stress model or LES"),
        ("Heat transfer at a wall: jackets, coils, exchanger shells", "The thin layer next to the wall sets the coefficient", "SST with the walls resolved (y⁺ near 1); wall functions can be badly wrong where the flow separates or impinges"),
        ("Jets and plumes: feed pipes, sparger lines, vents", "Free shear away from walls", "Realizable k–ε for round jets; standard k–ε over-spreads round jets"),
        ("Natural convection, buoyant plumes, stratified tanks", "Buoyancy changes the turbulence", "A model with buoyancy terms and resolved walls, checked against a correlation"),
    ]
    t = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f'<p class="oee-cap">Table 5. A starting point for choosing a model in process equipment</p>\n' + f"<table>\n<tr><th>Process equipment</th><th>What the flow does</th><th>Reasonable starting choice</th></tr>\n{t}\n</table>"


def part4():
    ke, rng, rke, kw, sst, sa = (MOD[k] for k in ORDER)
    sa_r, sst_r = ms("SpalartAllmaras", "resolved"), ms("kOmegaSST", "resolved")
    cap = (f"Figure 2. Flow over the backward-facing step solved with six turbulence models in OpenFOAM v1912 (simpleFoam, steady RANS, "
           f"{f0(cells_med)} cells, wall functions, first-cell y⁺ about {f0(sst['yplus_up_mean'])} upstream). Same mesh, inlet and boundary conditions for every model; "
           f"only the turbulence model changes. Shown: 2 step heights upstream to 14 downstream, 3 step heights tall (10 downstream on narrow screens). "
           f"The tracers move with each model's solved mean velocity, slowed down; the real flow is unsteady and the eddies are not drawn. "
           f"Measured reattachment from Driver and Seegmiller (1985).")
    body = f"""{CSS}
<link rel="stylesheet" href="../assets/css/cfd4.css">
<p>Open any CFD package and, before it will solve anything, it asks you to pick a turbulence model. The list is long, the names are cryptic, and the choice changes the answer. This part of the series explains what a turbulence model is, what the common ones assume, and what difference the choice makes, using one real test case and one measured answer.</p>
<p>The test is a classic: air flowing over a <strong>backward-facing step</strong>, measured in a wind tunnel at NASA Ames by Driver and Seegmiller in 1985. The same case was solved here six times with the open-source solver OpenFOAM, changing nothing but the turbulence model. The answers range from {f2(spread_lo)} to {f2(spread_hi)} step heights for a quantity measured at {f2(MS['xr'])}. {P(1, C1)} explained what CFD is, {P(2, C2)} how to read a result and {P(3, C3)} why the mesh matters. {P(5, C5)} checks CFD against hand calculations, and {P(6, C6)} looks at what it costs.</p>
<h2>What turbulence is</h2>
<p>Pour cream into coffee without stirring and it curls into swirls, which break into smaller swirls, until the colour is even. That is turbulence: a flow full of eddies of many sizes, each feeding the smaller ones, down to eddies so small that viscosity turns their motion into heat. The Reynolds number says when it happens. In a pipe, above about 4,000 the flow is turbulent ({P(5, LINE_POST)} of the equipment sizing series showed a 1½-inch feed line at about 99,000).</p>
<p>Nearly every flow in a process plant is turbulent: pipes, pumps, stirred tanks, heat exchanger shells, jets from feed nozzles. That is good for the plant, because turbulence mixes and carries heat far faster than smooth flow. It is bad for the simulation, because the smallest eddies are tiny. To compute every eddy, a method called direct numerical simulation, the work grows roughly with the cube of the Reynolds number (Pope, 2000). For an industrial flow that is out of reach on any computer a company owns.</p>
<h2>Why most CFD averages the turbulence</h2>
<p>The way out, used in almost all industrial CFD, is to stop computing the eddies and compute the <strong>average flow</strong> instead. Split each velocity into a mean part and a fluctuating part:</p>
{eq(r"u = \bar{u} + u'")}
<p>Average the flow equations and nearly everything stays the same, except for one new term: the average effect of the fluctuations on the mean flow, called the <strong>Reynolds stress</strong>, {im(r"-\rho\,\overline{u_i' u_j'}")}. These are the Reynolds-averaged Navier–Stokes (RANS) equations. They are cheap to solve, but they contain an unknown, and something has to supply it. That something is the turbulence model.</p>
<p>Most models used in industry make the same first guess, due to Boussinesq: the eddies act like extra viscosity. Turbulent mixing is treated as if the fluid were much thicker than it really is, by a factor that changes from place to place:</p>
{eq(r"-\overline{u_i' u_j'} = \nu_t \left( \dfrac{\partial \bar{u}_i}{\partial x_j} + \dfrac{\partial \bar{u}_j}{\partial x_i} \right) - \tfrac{2}{3}\,k\,\delta_{ij}")}
<p>Here {im(r"\nu_t")} is the <strong>eddy viscosity</strong> and {im("k")} is the turbulent kinetic energy, the energy per kilogram held in the eddies. Every model in this article exists to answer one question: how large is {im(r"\nu_t")}, here and now? The two-equation models build it from a velocity scale and a length scale of the eddies. In k–ε, for example:</p>
{eq(r"\nu_t = C_\mu \dfrac{k^{2}}{\varepsilon}, \qquad C_\mu = 0.09")}
<p>where {im(r"\varepsilon")} is the rate at which the eddies lose energy. Each model adds transport equations for its chosen quantities, with constants tuned to a handful of simple flows. Where your flow is like those flows, the model works. Where it is not, it can be wrong, and nothing in the output warns you.</p>
<h2>The models, in plain words</h2>
<p>Table 1 covers the six models tested here. All six are eddy-viscosity models, all are in OpenFOAM and in every commercial package under similar names, and between them they account for most industrial CFD.</p>
{table_models()}
<h2>The test: flow over a backward-facing step</h2>
<p>A backward-facing step is the simplest flow that separates. The flow leaves the corner, cannot turn down into the step, and leaves a slow, recirculating bubble behind it. The fast stream above mixes with the bubble through a <strong>shear layer</strong>, spreads, and reattaches to the wall some distance downstream. That distance, the <strong>reattachment length</strong> {im("x_r")}, is the one number that sums up how well a model handles separation.</p>
<p>It matters in a plant because the same thing happens wherever a flow meets a sudden widening: after an orifice plate, at a valve outlet, where a pipe enters a vessel, behind a weir or a baffle. The bubble length decides where pressure is recovered, where solids settle, where heat transfer drops and where erosion starts.</p>
{fig(fig_case(), 1, "The backward-facing step of Driver and Seegmiller (1985), in step heights H. The lengths upstream and downstream are shortened in this sketch; the heights are to scale.")}
<p>Driver and Seegmiller measured the reattachment at <strong>{f2(MS['xr'])} ± {f2(MS['unc'])}</strong> step heights, with a step 12.7&nbsp;mm high, air at 44.2&nbsp;m/s and a Reynolds number of about 36,000 based on the step height. NASA's Turbulence Modeling Resource uses the case to verify turbulence models, and the set-up here follows it: a channel 8 step heights tall dropping into one 9 tall, and an inlet far enough upstream for the boundary layer to grow to about 1.5 step heights before the step.</p>
<h2>How it was solved</h2>
<p class="oee-cap">Table 2. Solver set-up, the same for every model</p>
<table>
<tr><th>Item</th><th>Set-up</th></tr>
<tr><td>Solver</td><td>OpenFOAM v1912, simpleFoam: steady, incompressible RANS with the SIMPLEC algorithm; second-order upwind for velocity, bounded limited-linear for the turbulence quantities</td></tr>
<tr><td>Domain</td><td>2D; inlet 120&nbsp;H upstream of the step, outlet 50&nbsp;H downstream; channel 8&nbsp;H, then 9&nbsp;H high</td></tr>
<tr><td>Mesh</td><td>{f0(cells_med)} hexahedral cells (medium mesh), clustered at the walls, the step corner and the shear layer</td></tr>
<tr><td>Inlet</td><td>Uniform velocity, set so the centre speed 4&nbsp;H before the step is {f1(sst['Uref'])}&nbsp;m/s (Reynolds number {f0(sst['Re_H'])} on the step height); turbulence intensity 0.1%</td></tr>
<tr><td>Walls</td><td>No slip; Spalding's wall function, with the first cell at y⁺ of about {f0(sst['yplus_up_mean'])} upstream and {f0(sst['yplus_dn_mean'])} on average behind the step. A second, wall-resolved mesh (first cell y⁺ below 1) was run for two models</td></tr>
<tr><td>Outlet</td><td>Fixed pressure</td></tr>
<tr><td>Convergence</td><td>{f0(sst['iters'])} iterations per model. The initial residuals of velocity and pressure levelled off between {sci(RES_LO)} and {sci(RES_HI)}; no run met the targets set (10<sup>−5</sup> for pressure, 10<sup>−6</sup> for the rest), but the reattachment length, checked at every quarter of the run, had stopped changing to within {XR_DRIFT:.3f}&nbsp;H between the half-way point and the end. Every equation was solved at least once per iteration (checked in the logs). Small negative values of k, ε or ω were clipped to keep them positive ("bounding") in {f0(min(BND['ke'], BND['rng'], BND['rke']))} to {f0(max(BND['ke'], BND['rng'], BND['rke']))}% of the iterations of the three k–ε models, {f0(BND['kw'])}% for k–ω and {f0(BND['sst'])}% for SST, and almost never for Spalart–Allmaras. OpenFOAM does this routinely; it was not located in the domain here, and it is one more sign that these steady solutions are not perfectly settled</td></tr>
<tr><td>Reattachment</td><td>Where the wall shear stress on the lower wall changes from negative (reverse flow) to positive, by linear interpolation between cells</td></tr>
<tr><td>Computer</td><td>One core of a small cloud server; each medium-mesh run took {f0(min(t_med))} to {f0(max(t_med))} seconds of CPU time</td></tr>
</table>
<p>The inlet is 120&nbsp;H upstream of the step; with SST this gives a boundary layer {f2(sst['delta99_H_at_m4'])}&nbsp;H thick at −4&nbsp;H, close to the measured 1.5&nbsp;H. With the same inlet, the six models give boundary layers of {f2(min(m['delta99_H_at_m4'] for m in R['models']))} to {f2(max(m['delta99_H_at_m4'] for m in R['models']))}&nbsp;H (Table 3). That is part of the comparison: each model also decides how the incoming boundary layer develops.</p>
<h2>What the six models predict</h2>
{fig3d("cfd4").replace("__CAPTION__", cap)}
{table_results()}
<p>Switch Figure 2 to eddy viscosity and compare the models. Broadly, a model that puts more eddy viscosity into the shear layer just behind the step mixes that layer faster, spreads it faster and brings it down to the wall sooner. That is most of the story, not all of it: standard k–ε reattaches earliest without the highest value, because the near-wall treatment and the region around reattachment matter too.</p>
<p>The spread is the point. Same mesh, same inlet, same solver, and the reattachment length runs from {f2(spread_lo)} to {f2(spread_hi)} step heights. {f"Only {within[0]['name'] if len(within) == 1 else ' and '.join(m['name'] for m in within)} {'lands' if len(within) == 1 else 'land'} inside the measurement uncertainty." if within else "None of the six lands inside the measurement uncertainty."}</p>
<ul>
<li><strong>Standard k–ε ({f2(ke['xr_H'])}, {pct(ke)}).</strong> The shortest bubble, the well-known weakness of this model in separated flow. It is also the model most dependent on its wall function, which is used here in reversed flow, where it is least reliable.</li>
<li><strong>RNG k–ε ({f2(rng['xr_H'])}, {pct(rng)}).</strong> Its extra strain term lowers the eddy viscosity where the flow is strained hard: a mean of {f0(rng['nut_sl'])} times the molecular viscosity in the early shear layer, against {f0(ke['nut_sl'])} for standard k–ε. The bubble grows back to almost exactly the measured length.</li>
<li><strong>Realizable k–ε ({f2(rke['xr_H'])}, {pct(rke)}).</strong> {"The least" if LOW_NU is rke else "Little"} eddy viscosity in the shear layer of the six ({f0(rke['nut_sl'])}) and {"the longest bubble, just beyond the measured band" if LONG is rke and rke['xr_H'] > MS['xr'] + MS['unc'] else "a long bubble"}.</li>
<li><strong>Wilcox k–ω ({f2(kw['xr_H'])}, {pct(kw)}).</strong> More eddy viscosity in the shear layer ({f0(kw['nut_sl'])}) and an earlier reattachment.</li>
<li><strong>k–ω SST ({f2(sst['xr_H'])}, {pct(sst)}).</strong> Close to the measurement on this mesh. Its cap on the shear stress keeps the eddy viscosity in the shear layer at {f0(sst['nut_sl'])}, against {f0(kw['nut_sl'])} for the plain k–ω it is built on. SST was designed for boundary layers heading into separation, and is now a common default.</li>
<li><strong>Spalart–Allmaras ({f2(sa['xr_H'])}, {pct(sa)}).</strong> The most eddy viscosity in the early shear layer ({f0(sa['nut_sl'])}), and an early reattachment on this wall-function mesh.{f" On the wall-resolved mesh it predicts {f2(sa_r['xr_H'])}: this model was built to be used with the wall layer resolved, not bridged by a wall function." if sa_r else ""}</li>
</ul>
<p><strong>These figures are for wall functions.</strong> With the walls resolved, as in NASA's own reference computations, SST gives {f2(sst_r['xr_H'])}&nbsp;H, above the measured band, and Spalart–Allmaras {f2(sa_r['xr_H'])}&nbsp;H. That is close to NASA's published results for this case, about 6.5 for SST and 6.1 for Spalart–Allmaras (Turbulence Modeling Resource). So SST lands inside the band only on the wall-function mesh, partly because two errors cancel there. Which model comes out "closest" depends on the wall treatment as well as on the model.</p>
<p>Do not read Table 3 as a ranking to keep. One case, one measured number, one mesh family: a model that does well here can do badly on a swirling flow, and the published literature has case-by-case results that point in every direction. What the table shows reliably is the size of the effect. On this flow, changing the turbulence model moves the answer by {f0(model_dev)}% of the measured value.</p>
<h2>Is it the model or the mesh?</h2>
<p>Before blaming a model, rule out the mesh. Three of the models were also run on a coarse and a fine mesh with the same first-cell height, and SST and Spalart–Allmaras on a mesh that resolves the wall layer down to y⁺ below 1.</p>
{fig(fig_mesh(), 3, f"Computed reattachment length on three wall-function meshes (the first cell kept at the same height) and on a wall-resolved mesh. Refining the wall-function mesh changes almost nothing; resolving the walls moves SST by {WR_SST:+.1f}% and Spalart–Allmaras by {WR_SA:+.1f}%; changing the model moves the answer by up to {model_dev:.0f}%.")}
{table_mesh()}
<p>Between the medium and the fine wall-function mesh the reattachment length changes by at most {f1(mesh_dev)}%. That is not a full grid-convergence study: on all three levels the first cell next to the walls, and across the shear layer at the step lip, has the same height (0.03&nbsp;H), and only the cells further out were refined. The one change that did refine the wall-normal direction, the wall-resolved mesh, moved the answer by {WR_SST:+.1f}% (SST) and {WR_SA:+.1f}% (Spalart–Allmaras). Between the models the answer moves by {f0(model_dev)}%. So on this case the model and the wall treatment matter far more than the cell count, and adding cells will not rescue a model that is wrong for the flow. {P(3, C3)} shows how to do the mesh check properly, with Richardson extrapolation and a grid convergence index.</p>
<p>Where the wall is treated matters too. A <strong>wall function</strong> bridges the thin layer next to the wall with a formula instead of cells, which saves a lot of mesh. It is calibrated for attached boundary layers; behind a step, where the flow reverses, the formula is outside its comfort zone. Table 4 shows how much that moves each model on this case{f": SST changes from {f2(sst['xr_H'])} to {f2(sst_r['xr_H'])}" if sst_r else ""}{f" and Spalart–Allmaras from {f2(sa['xr_H'])} to {f2(sa_r['xr_H'])}" if sa_r else ""}. The wall-resolved runs were harder: Spalart–Allmaras diverged from a uniform start and was started instead from its medium-mesh solution, and both settled more slowly than the others: over the last three quarters of each run their reattachment length still moved by up to {f2(max(m["xr_drift"] for m in R["mesh"] if m["level"] == "resolved"))}&nbsp;H, small against the differences discussed here. For heat transfer at a wall the difference between wall functions and a resolved wall is usually larger, because the heat transfer coefficient is set inside that thin layer.</p>
<h2>Beyond RANS: Reynolds stress models, LES and DES</h2>
<p>Eddy-viscosity models assume the eddies mix equally in every direction. When that is clearly false, as in strong swirl, there are three steps up, each more expensive:</p>
<ul>
<li><strong>Reynolds stress models</strong> drop the eddy-viscosity idea and solve a transport equation for each Reynolds stress: seven equations instead of two. They handle swirl and curvature better, cost perhaps twice as much and are harder to converge. Cyclone separators are the classic process use.</li>
<li><strong>Large eddy simulation (LES)</strong> computes the large, energy-carrying eddies directly and models only the small ones. It is unsteady, needs a fine 3D mesh and runs for many flow-through times, so for wall-bounded industrial flow it typically costs a hundred to a thousand times as much as RANS. In return it gives what RANS cannot: fluctuations, mixing at the eddy scale, vortex shedding. It is the better tool when fluctuations matter: feed-jet mixing, shedding, noise, and blend time in a stirred tank when a RANS estimate is in doubt.</li>
<li><strong>Detached eddy simulation (DES)</strong> and other hybrids use RANS near the walls, where LES is most expensive, and LES in the separated regions. They were proposed by Spalart and co-workers in 1997 and are the practical middle ground for large separated flows.</li>
</ul>
<h2>Where each model fits in process equipment</h2>
<p>Table 5 is a starting point, not a rule. It reflects common practice and the strengths in Table 1; for any decision that matters, test the choice on a case like yours with a known answer.</p>
{table_process()}
<p>The agitator and jacket articles in the equipment sizing series ({P(7, AG)} and {P(6, JK)}) show velocity and temperature fields drawn to look like CFD. Those fields are schematic, not solved. Solved versions, with the turbulence model stated and checked against power numbers and jacket coefficients, will come in Chmltech Online Journal papers.</p>
<h2>How to choose</h2>
<ol>
<li><strong>Describe the flow first.</strong> Attached or separated? Swirling? Jets? Buoyant? Is heat transfer at a wall the answer you need? Table 5 then narrows the list.</li>
<li><strong>Start with SST</strong> unless the flow says otherwise. It is the most forgiving default for wall-bounded flow with separation.</li>
<li><strong>Match the wall treatment to the model and the mesh.</strong> Check the y⁺ the solver reports: about 1 for a resolved wall, about 30 to 100 (some wall functions accept less) for a standard wall function.</li>
<li><strong>Run a second model.</strong> If two sensible models agree, the answer is less sensitive to the choice. If they disagree, as here, you have learned how uncertain the result is.</li>
<li><strong>Validate on something with a known answer</strong> that resembles your flow: a correlation, a published experiment, plant data.</li>
<li><strong>Report the model with the result.</strong> A CFD number without the turbulence model, the mesh and the wall treatment is not a result.</li>
</ol>
<h2>What to ask a CFD supplier</h2>
<ul>
<li>Which turbulence model did you use, and why that one for this flow?</li>
<li>Did you try a second model? How much did the answer move?</li>
<li>What y⁺ did you have on the walls, and which wall treatment goes with it?</li>
<li>How did the answer change on a finer mesh?</li>
<li>Which validation case, close to this flow, have you run with the same settings?</li>
<li>Is the flow really steady? If it sheds vortices or swirls, why is a steady RANS result enough?</li>
<li>Did the residuals and the quantities you report stop changing?</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li><strong>Not reading the solver log.</strong> In an early run for this article the realizable k–ε model gave {f2(R['prev_rke'])}&nbsp;H. The log showed why: the k equation had fallen below an absolute tolerance and the solver had stopped iterating on it ("No Iterations 0"), so k stayed frozen while the rest of the solution looked converged. With every equation forced to iterate, the same model gives {f2(rke['xr_H'])}&nbsp;H.</li>
<li><strong>Taking the default without asking what it assumes.</strong> The default may be k–ε in an older package, which is short on separation.</li>
<li><strong>Mixing a wall function with a wall-resolved mesh</strong>, or the reverse, because the y⁺ was never checked.</li>
<li><strong>Refining the mesh to fix a model error.</strong> As Figure 3 shows, a finer mesh converges to the model's answer, not to the right one.</li>
<li><strong>Using RANS for swirl-dominated flow</strong> such as a cyclone, and trusting the vortex it gives.</li>
<li><strong>Trusting heat transfer coefficients from wall functions</strong> in separated or impinging flow.</li>
<li><strong>Treating one validation case as proof</strong> that a model is good for everything.</li>
</ul>
<h2>Key points</h2>
<ul>
<li>Industrial CFD averages the turbulence (RANS). The turbulence model supplies the one unknown that averaging creates, usually as an eddy viscosity.</li>
<li>Each model is tuned on simple flows. It is good where your flow resembles them and can be quietly wrong where it does not.</li>
<li>On the backward-facing step, six common models gave reattachment lengths from {f2(spread_lo)} to {f2(spread_hi)} step heights against a measured {f2(MS['xr'])}; on the wall-function mesh {best['name']} was closest and {worst['name']} furthest. With the walls resolved the ranking changes.</li>
<li>On this case the model moved the answer by {f0(model_dev)}%. Refining wall-function meshes with the same first cell moved it by at most {f1(mesh_dev)}%; resolving the walls moved it by {f0(min(WR_SST, WR_SA))} to {f0(max(WR_SST, WR_SA))}%.</li>
<li>Start with SST for wall-bounded flow, check y⁺ against the wall treatment, run a second model, and validate on a case with a known answer.</li>
<li>For strong swirl, use a Reynolds stress model or LES; for wall heat transfer, resolve the wall.</li>
</ul>
<p>Next in this series: {P(5, C5)} checks a CFD pressure drop against the hand calculation for the feed line of the equipment sizing series.</p>
<h2>References</h2>
<ol class="refs">
<li>Driver, D. M. and Seegmiller, H. L. (1985). Features of a reattaching turbulent shear layer in divergent channel flow. <em>AIAA Journal</em>, 23(2), 163–171. doi:10.2514/3.8890</li>
<li>NASA Langley Research Center. Turbulence Modeling Resource: 2D backward facing step validation case, with the SA and SST result pages (backstep_val.html, backstep_val_sa.html, backstep_val_sst.html). turbmodels.larc.nasa.gov (now also at tmbwg.github.io/turbmodels).</li>
<li>Launder, B. E. and Spalding, D. B. (1974). The numerical computation of turbulent flows. <em>Computer Methods in Applied Mechanics and Engineering</em>, 3(2), 269–289.</li>
<li>Yakhot, V., Orszag, S. A., Thangam, S., Gatski, T. B. and Speziale, C. G. (1992). Development of turbulence models for shear flows by a double expansion technique. <em>Physics of Fluids A</em>, 4(7), 1510–1520.</li>
<li>Shih, T.-H., Liou, W. W., Shabbir, A., Yang, Z. and Zhu, J. (1995). A new k–ε eddy viscosity model for high Reynolds number turbulent flows. <em>Computers &amp; Fluids</em>, 24(3), 227–238.</li>
<li>Wilcox, D. C. (1998). <em>Turbulence Modeling for CFD</em>, 2nd ed. DCW Industries.</li>
<li>Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal</em>, 32(8), 1598–1605.</li>
<li>Menter, F. R., Kuntz, M. and Langtry, R. (2003). Ten years of industrial experience with the SST turbulence model. <em>Turbulence, Heat and Mass Transfer 4</em>, 625–632.</li>
<li>Spalart, P. R. and Allmaras, S. R. (1992). A one-equation turbulence model for aerodynamic flows. AIAA Paper 92-0439.</li>
<li>Spalart, P. R., Jou, W.-H., Strelets, M. and Allmaras, S. R. (1997). Comments on the feasibility of LES for wings, and on a hybrid RANS/LES approach. <em>Advances in DNS/LES</em>, Greyden Press, 137–147.</li>
<li>Spalding, D. B. (1961). A single formula for the law of the wall. <em>Journal of Applied Mechanics</em>, 28(3), 455–458.</li>
<li>Pope, S. B. (2000). <em>Turbulent Flows</em>. Cambridge University Press.</li>
<li>OpenCFD Ltd. (2019). OpenFOAM v1912 (ESI). www.openfoam.com</li>
</ol>
<p class="oee-note"><em>The cases, run scripts, solver logs and post-processing used for this article are in the site's repository under content/cfd/part4. The results are for this one test case and set-up; they do not rank the models in general.</em></p>
<script src="../assets/js/cfd4.js" defer></script>{mathjs()}"""
    body = nowrap(body, [(1, 0, 18), (3, 0, 33), (4, 0, 18), (4, 1, 24)])
    return dict(slug=SLUG, title="Turbulence Models in Plain Language: Six Models, One Step and a Measured Answer",
                desc="What a turbulence model does, what k–ε, RNG, realizable, k–ω, SST and Spalart–Allmaras assume, and how much the choice moves a CFD answer.",
                cats=["process-engineering"], tags=["CFD", "turbulence models", "k-epsilon", "k-omega SST", "Spalart-Allmaras", "OpenFOAM", "backward-facing step"],
                body=body, date=DATE, author="Quak Foo Lee", read="13 min read", series=SER, cover_label="CFD for process engineers",
                related=[C3, C5, AG])


def summary():
    out = dict(H_mm=H_MM, Uref=UREF, measured=MS, grid=R["grid"], models=[])
    for k in ORDER:
        m = MOD[k]
        out["models"].append(dict(id=k, name=m["name"], short=m["short"], xr=m["xr_H"], err_pct=m["err_pct"], runtime_s=m["runtime_s"],
                                  iters=m["iters"], nut_sl=m["nut_sl"], say=SAY[k] + f" Reattachment at {f2(m['xr_H'])} step heights, {pct(m)} against the measured {f2(MS['xr'])}."))
    return out


def results_md():
    L = ["# CFD series Part 4: where every number comes from", "",
         "All numbers are computed by `content/cfd/part4/export.py` from the OpenFOAM v1912 runs in `content/cfd/part4/runs/<OpenFOAM model>_<mesh>/`",
         "(case files written by `make_case.py`, run by `run_all.sh` / `run_extra.sh`, logs `log.simpleFoam`) and stored in `results.json`.",
         "The article (`content/articles/cfd_part4_article.py`) and the figure data (`assets/data/cfd/part4/`) read only that file.", "",
         "Reattachment length: zero crossing (negative to positive, downstream-most) of the wall shear stress on `lowerWall`,",
         "computed as (nu + nut_wall) * Ux_cell / wall distance, linear interpolation between faces (`post.py`). y+ uses the same shear stress.", "",
         "## Measured value", "", f"- x_r/H = {MS['xr']} +/- {MS['unc']}: {MS['source']}; also NASA Turbulence Modeling Resource, 2D backward facing step validation case.",
         "- Reference conditions: U_ref = 44.2 m/s, Re_H about 36,000, boundary layer about 1.5 H at x = -4 H, H = 12.7 mm (NASA TMR; NPARC archive; OpenFOAM v2212 docs).", "",
         "## Six models, medium mesh (Table 3, Figure 2)", "",
         "| Model | Case | Cells | x_r/H | vs measured | mean nut/nu 0<x<3H, 0.5<y<1.5H | peak nut/nu | delta99 at -4H (H) | U_ref m/s | Re_H | y+ up (mean) | iterations | CPU s | final initial residuals | x_r history |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in ORDER:
        m = MOD[k]
        L.append(f"| {m['name']} | runs/{m['of']}_medium | {m['ncells']} | {m['xr_H']} | {m['err_pct']}% | {m['nut_sl']} | {m['nut_peak']} | {m['delta99_H_at_m4']} | {m['Uref']} | {m['Re_H']} | {m['yplus_up_mean']} | {m['iters']} | {m['runtime_s']} | "
                 + ", ".join(f"{a} {b:.1e}" for a, b in m["residuals"].items()) + " | " + ", ".join(f"{a}: {b}" for a, b in m["xr_history"]) + " |")
    FK = R["frozen_k"]
    L += ["", "## Finding B1 (red team): frozen k equation in the first realizable k-epsilon runs", "",
          f"- `runs/realizableKE_medium_frozenk_uniformstart`: {FK['realizableKE_medium_frozenk_uniformstart']['zero_iter_all']} k solves with 'No Iterations 0'; `runs/realizableKE_medium_frozenk_restart` (restart from the k-epsilon field): {FK['realizableKE_medium_frozenk_restart']['zero_iter_all']}. The restart gave x_r = {R['prev_rke']} H, quoted in the first draft and withdrawn.",
          "- Fix: `minIter 1` for every solved field in `make_case.py`; all six medium runs were rerun from a uniform start with it. The five other models give the same x_r as before to 4 decimals; realizable k-epsilon now gives the value in the table above. `export.py` stops if any turbulence equation does 0 iterations in the last 100 iterations of any run; the medium, coarse, fine and resolved runs all pass (counts per run below).", "",
          "## Bounding", "", "Iterations in which OpenFOAM clipped negative k, epsilon, omega or nuTilda ('bounding' in the log): " + ", ".join(f"{m['name']} {m['bounded_iters']}" for m in R["models"]) + "; mesh study " + ", ".join(f"{m['model']} {m['level']} {m['bounded_iters']}" for m in R["mesh"]) + ".", "",
          "## Times", "", "Run times are CPU time (the last ExecutionTime in each log, summed over log parts), one core. Spalart-Allmaras resolved ran in two parts that overlap by 540 iterations (part 1 to 4,290, part 2 from the 3,750 write); its CPU time counts both.", "",
          "## Mesh and wall-treatment study (Table 4, Figure 3)", "",
          "| Model | Mesh | Cells | y+ up (mean) | x_r/H | drift over last 3 quarters (H) | iterations | CPU s | relaxation U/turb | zero-iteration solves | field results |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in R["mesh"]:
        L.append(f"| {m['model']} | {m['level']} | {m['cells']} | {m['yplus_up_mean']} | {m['xr_H']} | {m['xr_drift']} | {m['iters']} | {m['runtime_s']} | {'/'.join(m['relax'])} | {m['zero_iter_all']} | {m['fields']} |")
    L += ["", f"- Spread between models (medium mesh): {spread_lo} to {spread_hi} H = {model_dev:.1f}% of the measured value.",
          f"- Largest change medium -> fine among the three models: {mesh_dev:.2f}%.",
          "- Wall-function meshes keep the first-cell height (0.03 H) the same on every level; only the cell counts change (`make_case.py`, LEVELS).",
          "- Wall-resolved mesh: first cell 0.0008 H. Spalart-Allmaras on it diverged from a uniform start at relaxation 0.9/0.7 and at 0.5/0.5 (`runs/SpalartAllmaras_resolved_relax09_diverged`, `_relax05_diverged`: nuTilda collapsed, then the pressure solver blew up).",
          "  The quoted run starts from the medium-mesh Spalart-Allmaras solution interpolated with mapFields, relaxation 0.7/0.5, 5,000 iterations (run in two parts: `log.simpleFoam.part1` to iteration 4,290, then from the 3,750 write to 5,000).",
          f"- Coarse standard k-epsilon diverged at relaxation 0.9/0.7 and was rerun at 0.7/0.5 (disclosed under Table 4); it met the residual targets at {ms('kEpsilon', 'coarse')['iters']} iterations.", "",
          "## Reproducing", "", "- The solved time folders and meshes were deleted to keep the repository small (logs kept, gzipped). The coarse, fine and resolved field results (x_r, y+, boundary layer) are carried from the first export (`results_before_redteam.json`); their log results (iterations, residuals, CPU time, zero-iteration and bounding checks) are recomputed from the logs on every export. The medium-mesh time folders were also deleted after the final export, so `export.py` needs the six medium runs repeated first (`NITER=2000 ./run_all.sh \"realizableKE:medium kOmegaSST:medium kEpsilon:medium RNGkEpsilon:medium kOmega:medium SpalartAllmaras:medium\"`, about 2.5 min CPU each); the coarse, fine and resolved runs need `./run_all.sh` / `./run_extra.sh` only to regenerate their fields. The first-draft medium logs are kept in `runs/old_medium/`.",
          "- OpenFOAM v1912 as packaged for Ubuntu here crashes in function objects (wallShearStress, yPlus: 'sha1' IOstream error), so `post.py` and `foamread.py` read the ASCII fields directly.", "",
          "## Not computed here", "", "- Model descriptions (Table 1) and the process-equipment guidance (Table 5) summarize the cited model papers and common practice; they are not results of these runs.",
          "- DNS cost scaling with Re^3: Pope (2000)."]
    open(os.path.join(ROOT, "content", "cfd", "part4", "RESULTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    results_md()
    a = part4()
    json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    p = os.path.join(ROOT, "assets", "data", "cfd", "part4", "summary.json")
    json.dump(summary(), open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("wrote", a["slug"], len(a["desc"]), "chars desc;", "spread", spread_lo, spread_hi, "model_dev", round(model_dev, 1), "mesh_dev", round(mesh_dev, 2))
