"""Figures for "How fine does the mesh need to be?" (Chmltech Online Journal, Vol. 106, Issue 31).
Data: content/journal/proc/models/meshcost/results.json (summarise.py). Also writes the live figure markup
content/journal/live/msh31.html (data for assets/js/msh31.js). Usage: python3 meshcost_figs.py"""
import json, math, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "meshcost"))
LIVE = os.path.normpath(os.path.join(HERE, "..", "live", "msh31.html"))
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"
plt.rcParams["text.parse_math"] = False
INK2 = "#4A5568"
R = json.load(open(os.path.join(MODEL, "results.json"), encoding="utf-8"))
CAV, HP, RX = R["cavity"], R["halfpipe"], R["reactor"]
FAM = {"lu": ("Uniform, second-order (linearUpwind)", BLUE, "-"), "gw": ("Packed toward the walls, second-order", GREEN_D, "-"),
       "up": ("Uniform, first-order (upwind)", ORANGE, "--")}


def lognum(v, _=None):
    """Plain tick labels on log axes (0.1, 1, 10, 1,000), since mathtext is off for the site fonts."""
    if v <= 0: return ""
    return f"{v:,.0f}" if v >= 1 else f"{v:g}"


def plain_log(ax, which="both"):
    from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
    axes = ([ax.xaxis] if which in ("x", "both") else []) + ([ax.yaxis] if which in ("y", "both") else [])
    for a in axes:
        a.set_major_locator(LogLocator(base=10)); a.set_major_formatter(FuncFormatter(lognum)); a.set_minor_formatter(NullFormatter())


def ct(s):
    """CPU time as the paper writes it (paper_v106_i31.ct)."""
    if s < 1: return f"{s:.1f} s"
    if s < 120: return f"{s:.0f} s" if s >= 10 else f"{s:.1f} s"
    if s < 3600: return f"{s / 60:.1f} min" if s < 600 else f"{s / 60:.0f} min"
    if s < 86400 * 2: return f"{s / 3600:.1f} h"
    if s < 86400 * 365 * 2: return f"{s / 86400:,.0f} days"
    return f"{s / 86400 / 365:,.0f} years"


def pcp(e):
    """Per cent as the paper's tables write it: two decimals below 10%, one above."""
    v = abs(e) * 100
    return f"{v:.2f}%" if v < 10 else f"{v:.1f}%"


def cpu_fmt(s):
    if s < 60: return f"{s:.1f} s"
    if s < 3600: return f"{s / 60:.1f} min"
    if s < 2 * 86400: return f"{s / 3600:.1f} h"
    if s < 2 * 365 * 86400: return f"{s / 86400:,.0f} days"
    return f"{s / 86400 / 365:,.0f} years"


def xticks_time(ax, lo=0.05, hi=2e5):
    T = [(0.1, "0.1 s"), (1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h"), (36000, "10 h"), (86400 * 4, "4 days"),
         (86400 * 365, "1 year"), (86400 * 3650, "10 years")]
    T = [t for t in T if lo <= t[0] <= hi]
    ax.set_xticks([t[0] for t in T]); ax.set_xticklabels([t[1] for t in T]); ax.minorticks_off()


def box(ax, x, y, w, h, title, body, fc="#F4F8FC", ec=BLUE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.3))
    ax.text(x + w / 2, y + h - 0.18, title, ha="center", va="top", fontsize=10.4, color=NAVY, fontweight="600")
    ax.text(x + w / 2, y + h - 0.5, body, ha="center", va="top", fontsize=8.8, color=INK2, linespacing=1.35)


def arrow(ax, x0, y0, x1, y1, dashed=False):
    """Connector whose line ends at the middle of the arrowhead's flat base; dashed lines too."""
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28", color=NAVY, lw=1.3, shrinkA=0, shrinkB=0,
                                linestyle=(0, (4, 3)) if dashed else "-"))


# ---- Figure 1: the mesh study as a decision ------------------------------------------------------------------------
def fig1_procedure():
    fig = plt.figure(figsize=(9.4, 4.3)); ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.set_xlim(0, 9.4); ax.set_ylim(0, 4.3)
    w, h = 2.05, 1.5
    xs = [0.2, 2.5, 4.8, 7.1]
    y = 2.55
    box(ax, xs[0], y, w, h, "1. Three meshes", "Coarse, medium, fine;\neach about 1.3 to 2 times\nfiner in every direction")
    box(ax, xs[1], y, w, h, "2. Same quantity", "The number the design\nneeds (h, Np, Δp), from\nconverged runs")
    box(ax, xs[2], y, w, h, "3. Observed order p", "From the two changes;\nmonotonic and shrinking,\nor the study is not done")
    box(ax, xs[3], y, w, h, "4. Extrapolate, GCI", "Richardson value and the\nGCI = Fs × change / (rᵖ − 1);\nFs 1.25, or 3 at low p")
    for a, b in zip(xs, xs[1:]):
        arrow(ax, a + w, y + h / 2, b, y + h / 2)
    box(ax, 4.8, 0.25, 4.35, 1.6, "5. Compare the GCI with what the design needs",
        "Smaller than the correlation or design margin: use the fine mesh.\nLarger: refine once more, or change the mesh where it\nmatters (wall cells, scheme) before adding cells everywhere.",
        fc="#EEF6E6", ec=GREEN_D)
    box(ax, 0.2, 0.25, 4.3, 1.6, "Cost of each step finer",
        "2D cavity: about 10 to 15 times the CPU time per\nhalving of the cell size at these sizes; 3D reactor:\n5 times for 2.5 times the cells. The last mesh costs\nmore than the first two together.",
        fc="#FFF8EF", ec=ORANGE)
    arrow(ax, xs[3] + w / 2, y, xs[3] + w / 2, 0.25 + 1.6)
    arrow(ax, 4.8, 1.05, 4.5, 1.05, dashed=True)
    return save(fig, SLUG, "fig1-procedure")


# ---- Figure 2: cavity error against cells and against CPU time -----------------------------------------------------
def fig2_cavity():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.1))
    for fam, (lab, col, ls) in FAM.items():
        runs = CAV["families"][fam]
        c = [r["cells"] for r in runs]; e = [abs(r["err"]["umin"]) * 100 for r in runs]; t = [r["cpu_s"] for r in runs]
        a.loglog(c, e, ls, color=col, marker="o", ms=5, label=lab)
        b.loglog(t, e, ls, color=col, marker="o", ms=5, label=lab)
    # order guides
    c0 = 2000
    for p, yy in ((1, 30), (2, 6)):
        cc = np.array([c0, c0 * 16]); a.loglog(cc, yy * (cc / c0) ** (-p / 2), color=GREY, lw=1, ls=":")
        a.text(cc[1] * 1.1, yy * 16 ** (-p / 2), f"order {p}", color=GREY, fontsize=9, va="center")
    for ax in (a, b):
        ax.axhline(1, color="#C05621", lw=0.9, ls=(0, (4, 3))); ax.set_ylabel("Error in the minimum centreline velocity (%)")
        ax.set_ylim(0.01, 100)
    a.set_xlabel("Cells"); b.set_xlabel("Solver CPU time, one core")
    plain_log(a); plain_log(b, "y")
    xticks_time(b, 0.05, 4000)
    a.set_title("(a) Error against mesh size"); b.set_title("(b) Error against computing time")
    a.legend(loc="lower left", fontsize=8.6)
    fig.tight_layout()
    return save(fig, SLUG, "fig2-cavity")


# ---- Figure 3 (live; static version for print): all cases on one chart -----------------------------------------------
def all_series():
    S = []
    for fam in ("lu", "gw", "up"):
        S.append(dict(case="cavity", key=fam, short={"lu": "Cavity, uniform", "gw": "Cavity, wall-packed", "up": "Cavity, first-order"}[fam],
                      color=FAM[fam][1], dash="4 3" if fam == "up" else "",
                      pts=[dict(n=r["n"], cells=r["cells"], cpu=r["cpu_s"], err=abs(r["err"]["umin"])) for r in CAV["families"][fam]]))
    ext_h = HP["best"]["h_ext"]
    S.append(dict(case="halfpipe", key="L", short="Jacket h", color=NAVY, dash="",
                  pts=[dict(cells=r["cells"], cpu=r["cpu_s"], err=abs(r["h"] - ext_h) / ext_h, mesh="|".join(str(x) for x in r["n_plane"]), first=r["first"]) for r in HP["L"]]))
    ext_np = RX["gci"]["Np"]["ext"]
    S.append(dict(case="reactor", key="pbt", short="Reactor Np", color="#7B3FA0", dash="",
                  pts=[dict(cells=r["cells"], cpu=r["cpu_s"], err=abs(r["Np"] - ext_np) / ext_np, mesh=dict(nr=m[0], nt=m[1]))
                       for r, m in zip(RX["runs"], ((32, 28), (44, 40), (60, 56)))]))
    return S


def fig3_static(S):
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    for s in S:
        ax.loglog([p["cpu"] for p in s["pts"]], [p["err"] * 100 for p in s["pts"]], color=s["color"], marker="o", ms=5,
                  ls="--" if s["dash"] else "-", label=s["short"])
    ax.axhline(10, color="#C05621", lw=0.9, ls=(0, (4, 3))); ax.axhline(1, color="#C05621", lw=0.9, ls=(0, (4, 3)))
    ax.set_ylim(0.01, 100); plain_log(ax, "y"); xticks_time(ax, 0.05, 2e5)
    ax.set_xlabel("Solver CPU time, one core"); ax.set_ylabel("Error (%): cavity against the benchmark;\njacket and reactor against the extrapolated value")
    ax.legend(loc="lower left", fontsize=8.8, ncol=2)
    fig.tight_layout()
    return save(fig, SLUG, "fig5-accuracy-per-hour")


# ---- Figure 4: does the GCI cover the true error? --------------------------------------------------------------------
def fig4_coverage():
    fig, ax = plt.subplots(figsize=(9.4, 4.6))
    mk = {"umin": "o", "vmax": "s", "vmin": "^"}
    for t in CAV["triplets"]:
        if t["gci"] is None: continue
        ax.loglog(t["gci"] * 100, t["true_err"] * 100, mk[t["q"]], color=FAM[t["family"]][1], ms=7, mec="white", mew=0.6)
    lo, hi = 0.05, 8000
    ax.plot([lo, hi], [lo, hi], color=NAVY, lw=1.2); ax.fill_between([lo, hi], [lo, hi], [lo / 1e3, hi / 1e3], color="#E3F1D3", alpha=0.6, lw=0)
    ax.text(60, 0.12, "Error smaller than the GCI:\nthe band covers it", color=GREEN_D, fontsize=9.5)
    ax.text(0.07, 30, "Error larger than the GCI", color="#C05621", fontsize=9.5)
    ax.set_xlim(lo, hi); ax.set_ylim(0.05, 100)
    ax.set_xlabel("GCI of the finest mesh in the triplet (%)"); ax.set_ylabel("True error of that mesh (%)")
    for fam, (lab, col, _) in FAM.items(): ax.plot([], [], "o", color=col, label=lab)
    for q, m in mk.items(): ax.plot([], [], m, color=GREY, label={"umin": "u min", "vmax": "v max", "vmin": "v min"}[q])
    plain_log(ax)
    ax.legend(loc="upper left", fontsize=8.6, ncol=1, bbox_to_anchor=(1.01, 1.0))
    fig.tight_layout()
    return save(fig, SLUG, "fig3-gci-coverage")


# ---- Figure 5: half-pipe ladders -------------------------------------------------------------------------------------
def fig5_halfpipe():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.1))
    L, W = HP["L"], HP["W"]
    a.semilogx([r["cells"] for r in L], [r["h"] for r in L], "-o", color=NAVY, ms=5, label="All directions and first cell refined")
    e = HP["best"]
    a.axhspan(e["h_ext"] * (1 - e["h_gci"]), e["h_ext"] * (1 + e["h_gci"]), color="#E3F1D3", alpha=0.7, lw=0)
    a.axhline(e["h_ext"], color=GREEN_D, lw=1, ls=(0, (4, 3)))
    a.text(L[0]["cells"] * 1.05, e["h_ext"] * 1.003, f"Extrapolated {e['h_ext']:,.0f}", color=GREEN_D, fontsize=9, va="bottom")
    a.axhline(R["halfpipe"]["correlations"]["h_gnielinski"], color=ORANGE, lw=1, ls=(0, (4, 3)))
    a.text(L[0]["cells"] * 1.05, R["halfpipe"]["correlations"]["h_gnielinski"] * 1.003, "Gnielinski, straight duct", color=ORANGE, fontsize=9, va="bottom")
    for r in L: a.annotate(cpu_fmt(r["cpu_s"]), (r["cells"], r["h"]), textcoords="offset points", xytext=(4, -13), fontsize=8.3, color=INK2)
    a.set_xlabel("Cells"); a.set_ylabel("Heat transfer coefficient, vessel wall (W/m²K)"); a.set_title("(a) Refining everything")
    plain_log(a, "x")
    G = HP["G"]
    b.semilogx([r["first"] * 1e6 for r in W], [r["h"] for r in W], "-o", color=BLUE, ms=5, label="Cell counts fixed (growth rate rises)")
    if G: b.semilogx([r["first"] * 1e6 for r in G], [r["h"] for r in G], "-s", color=ORANGE, ms=5, label="Growth rate fixed (cells added at the walls)")
    b.legend(loc="lower right", fontsize=8.2)
    for r in W: b.annotate(f"y⁺ {r['yplus_max']:.2f}", (r["first"] * 1e6, r["h"]), textcoords="offset points", xytext=(4, 6), fontsize=8.3, color=INK2)
    from matplotlib.ticker import NullFormatter, FixedLocator
    fx = [r["first"] * 1e6 for r in W]
    b.xaxis.set_major_locator(FixedLocator(fx)); b.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.1f}")); b.xaxis.set_minor_formatter(NullFormatter())
    b.invert_xaxis(); b.set_xlabel("Height of the first cell at the wall (µm)"); b.set_ylabel("Heat transfer coefficient (W/m²K)")
    b.plot([L[-1]["first"] * 1e6], [L[-1]["h"]], "D", color=NAVY, ms=6)
    b.annotate(f"Level 3: {L[-1]['cells']:,} cells", (L[-1]["first"] * 1e6, L[-1]["h"]), textcoords="offset points", xytext=(-10, -16), fontsize=8.3, color=NAVY, ha="right")
    b.set_title("(b) Medium cross-section, near-wall cells only")
    for ax in (a, b): ax.ticklabel_format(axis="y", style="plain"); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    fig.tight_layout()
    return save(fig, SLUG, "fig4-halfpipe")


# ---- Figure 6: CPU time to reach a stated uncertainty ---------------------------------------------------------------
def fig6_cost():
    rows = R["summary"]["cost_rows"]
    fig, ax = plt.subplots(figsize=(9.6, 4.6))
    tols = ["10", "5", "1"]
    cols = {"10": GREEN_D, "5": BLUE, "1": NAVY}
    yl = [r["label"] for r in rows]
    for k, t in enumerate(tols):
        for i, r in enumerate(rows):
            v = r["cpu"].get(t)
            if v is None: continue
            proj = r.get("projected", {}).get(t, False)
            y = i + (k - 1) * 0.26
            ax.barh(y, v, height=0.24, color="white" if proj else cols[t], edgecolor=cols[t], hatch="///" if proj else None, lw=1)
            if proj:
                lo, hi = r["spread"][t]
                ax.plot([lo, hi], [y, y], color=INK2, lw=1.1); ax.plot([lo, lo], [y - 0.08, y + 0.08], color=INK2, lw=1.1); ax.plot([hi, hi], [y - 0.08, y + 0.08], color=INK2, lw=1.1)
                ax.text(hi * 1.3, y, f"projected, {cpu_fmt(lo)} to {cpu_fmt(hi)}", va="center", fontsize=8.2, color=INK2)
            else:
                ax.text(v * 1.15, y, cpu_fmt(v), va="center", fontsize=8.4, color=INK2)
    ax.set_xscale("log"); ax.set_yticks(range(len(rows))); ax.set_yticklabels(yl); ax.invert_yaxis()
    xmax = max([v for r in rows for v in r["cpu"].values() if v] + [s[1] for r in rows for s in r["spread"].values()]) * 400
    xticks_time(ax, 0.1, xmax)
    ax.set_xlim(0.1, xmax)
    from matplotlib.patches import Patch
    hs = [Patch(facecolor=cols[t], edgecolor=cols[t], label=f"{t}%") for t in tols] + [Patch(facecolor="white", edgecolor=GREY, hatch="///", label="Projected beyond the meshes run (bar: method of the paper; line: spread)")]
    ax.legend(handles=hs, loc="upper center", fontsize=8.6, ncol=4, bbox_to_anchor=(0.45, -0.16))
    ax.set_xlabel("Solver CPU time of the mesh that reaches it, one core")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return save(fig, SLUG, "fig6-cost-to-tolerance")


# ---- live figure markup -------------------------------------------------------------------------------------------
def live(S):
    lu = CAV["families"]["lu"]
    cav_notes = [f"{r['n']} × {r['n']}: error {pcp(r['err']['umin'])} uniform, "
                 f"{pcp(CAV['families']['gw'][i]['err']['umin'])} packed toward the walls, "
                 f"{pcp(CAV['families']['up'][i]['err']['umin'])} first-order; CPU {ct(r['cpu_s'])} uniform."
                 if i < len(CAV["families"]["gw"]) and i < len(CAV["families"]["up"]) else
                 f"{r['n']} × {r['n']}: error {pcp(r['err']['umin'])} uniform, CPU {ct(r['cpu_s'])}."
                 for i, r in enumerate(lu)]
    ext_h = HP["best"]["h_ext"]
    hp_notes = [f"{r['cells']:,} cells, first cell {r['first'] * 1e6:.1f} µm: h {r['h']:,.0f} W/m²K, "
                f"{(r['h'] - ext_h) / ext_h * 100:+.1f}% from the extrapolated {ext_h:,.0f}; CPU {ct(r['cpu_s'])}.".replace("-", "−") for r in HP["L"]]
    ext_np = RX["gci"]["Np"]["ext"]
    rx_notes = [f"{r['level']} mesh, {r['cells']:,} cells: Np {r['Np']:.3f}, {(r['Np'] - ext_np) / ext_np * 100:+.1f}% from the extrapolated "
                f"{ext_np:.2f}; CPU {ct(r['cpu_s'])} (Issue 24).".replace("-", "−") for r in RX["runs"]]
    cav_series = [s for s in S if s["case"] == "cavity"]
    views = [
        dict(kind="cavity", series=cav_series, ylabel="Error in u min against the spectral benchmark", notes=cav_notes, note="",
             cap="Square cavity at Re 1,000, lid (orange) moving right. Left: uniform mesh; right: the same number of cells packed toward the walls."),
        dict(kind="halfpipe", series=[s for s in S if s["case"] == "halfpipe"], ylabel="Change in h from the extrapolated value", notes=hp_notes, note="",
             cap="Half-pipe jacket channel, cross-section: water flows out of the page; the vessel wall (orange) is heated. Each level refines every direction and the first cell by √2. The mesh drawing is schematic: it shows the cell counts, not the real four-block mesh."),
        dict(kind="reactor", series=[s for s in S if s["case"] == "reactor"], ylabel="Change in Np from the extrapolated value", notes=rx_notes, note="",
             cap="Pitched-blade turbine, one 90° sector of the tank from above (one blade in orange). The mesh drawing shows the cell counts, not the solved field."),
    ]
    allnote = {i: f"{s['short']}: " + ("each step finer costs more than the last; " if s["case"] != "cavity" or s["key"] != "up" else "first-order convection barely improves with refinement; ")
               + f"finest run {ct(s['pts'][-1]['cpu'])} for {pcp(s['pts'][-1]['err'])}." for i, s in enumerate(S)}
    data = dict(views=views, all=S, allylabel="Error or change from the extrapolated value", allnote=allnote,
                allcap=(f"All three cases on one time axis: the 2D cavity reaches 1% in seconds; the jacket slice is still about "
                        f"{abs(HP['L'][-1]['h'] - ext_h) / ext_h * 100:.0f}% off after {ct(HP['L'][-1]['cpu_s'])}, and the 3D reactor about "
                        f"{abs(RX['runs'][-1]['Np'] - ext_np) / ext_np * 100:.0f}% after {ct(RX['runs'][-1]['cpu_s'])}."))
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # the journal renderer turns "[12, 34]" into citation links: no bare lists of integers in the page data
    import re as _re
    assert not _re.search(r"\[\d+(?:\s*[,–-]\s*\d+)*\]", js), "integer list in live data"
    tabs = "".join(f'<button type="button" class="m30-tab" data-v="{i}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>'
                   for i, n in enumerate(["Lid-driven cavity", "Half-pipe jacket", "Stirred reactor"])) + \
        '<button type="button" class="m30-tab" data-v="all" aria-pressed="false">Compare all</button>'
    html = f"""<link rel="stylesheet" href="../assets/css/msh31.css">
<div class="m30" id="m30" hidden>
<div class="m30-tabs" role="group" aria-label="Choose a case">{tabs}</div>
<div class="m30-body"><div><canvas id="m30-mesh" class="m30-canvas" width="560" height="340" role="img" aria-label="The mesh of the current refinement level, with tracers moving in the direction of the flow"></canvas><div class="m30-cap" id="m30-cap"></div></div>
<div class="m30-side"><h4 id="m30-h">Error against computing time</h4><svg id="m30-chart" class="m30-svg" viewBox="0 0 360 250" role="img" aria-label="Error against solver CPU time on log scales, the current mesh highlighted"></svg><p class="m30-note" id="m30-note" aria-live="polite"></p></div></div>
<script type="application/json" id="m30-data">{js}</script>
</div>
<script src="../assets/js/msh31.js" defer></script>
"""
    open(LIVE, "w", encoding="utf-8").write(html)
    return LIVE


if __name__ == "__main__":
    S = all_series()
    for p in (fig1_procedure(), fig2_cavity(), fig3_static(S), fig4_coverage(), fig5_halfpipe(), fig6_cost(), live(S)):
        print(p)
