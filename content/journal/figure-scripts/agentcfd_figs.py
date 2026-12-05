"""Figures for "Can an AI agent set up and run a CFD case?" (Chmltech Online Journal, Vol. 106, Issue 28).
Data: content/journal/proc/models/agentcfd/results.json (summarise.py). Also writes the live figure markup
content/journal/live/acf28.html (data for assets/js/acf28.js). Usage: python3 agentcfd_figs.py"""
import json, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "agentcfd"))
LIVE = os.path.normpath(os.path.join(HERE, "..", "live", "acf28.html"))
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam"
plt.rcParams["text.parse_math"] = False
INK2 = "#4A5568"
R = json.load(open(os.path.join(MODEL, "results.json"), encoding="utf-8"))
TASKS = {t["id"]: t for t in R["tasks"]}
ATT = R["attempts"]
SHORT = {"T1_laminar_pipe": "T1 Laminar pipe", "T2_cavity": "T2 Lid-driven cavity", "T3_backstep": "T3 Backward-facing step",
         "T4_rough_pipe": "T4 Rough steel pipe", "T5_halfpipe": "T5 Half-pipe jacket"}
DLAB = {"dp_kPa_per_100m": "Δp per 100 m", "umax_over_umean": "u_max / u_mean", "umin_over_ulid": "u_min / U_lid",
        "y_at_umin": "y at u_min", "xr_over_H": "Reattachment x_r / H", "h_W_per_m2K": "h, vessel wall", "dp_Pa_per_m": "Δp per metre"}
ACOL = {"a1": BLUE, "a2": ORANGE, "a3": GREEN_D}
ZONE = {"excellent": "#E3F1D3", "acceptable": "#FCEBD9", "poor": "#F6D5D5"}
F = {f: v["value"] for f, v in R["facts"].items()}


def box(ax, x, y, w, h, title, body, fc="#F4F8FC", ec=BLUE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.3))
    ax.text(x + w / 2, y + h - 0.2, title, ha="center", va="top", fontsize=10.4, color=NAVY, fontweight="600")
    ax.text(x + w / 2, y + h - 0.52, body, ha="center", va="top", fontsize=8.7, color=INK2, linespacing=1.35)


def arrow(ax, x0, y0, x1, y1):
    """Solid connector whose line ends at the middle of the arrowhead's flat base."""
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28", color=NAVY, lw=1.3, shrinkA=0, shrinkB=0))


# ---- Figure 1: how each attempt was run and scored ----------------------------------------------------------------
def fig1_workflow():
    fig = plt.figure(figsize=(9.4, 4.9)); ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.set_xlim(0, 9.4); ax.set_ylim(0, 4.9)
    w, h = 2.6, 1.32
    xs = [0.25, 3.4, 6.55]
    top, mid = 3.35, 1.72
    box(ax, xs[0], top, w, h, "1. Task brief", "One of five plain briefs, easy to hard,\nall with the same working rules\nand answer.json fields")
    box(ax, xs[1], top, w, h, "2. Fresh agent, alone", "Empty folder, OpenFOAM v1912,\n2 cores; no web, no site files,\nno other attempt's folder")
    box(ax, xs[2], top, w, h, "3. Attempt folder", "Case files, solver logs,\nscripts, report.md and\nanswer.json")
    box(ax, xs[2], mid, w, h, "4. score.py", "Answer error against the\nreference; grade by band;\nskipped-solve scan of logs")
    box(ax, xs[1], mid, w, h, "5. Independent reviewer", "Reads case files and logs,\nrecomputes numbers; process\npoints and flags (review.json)")
    box(ax, xs[0], mid, w, h, "6. Scores", "Answer 0–3 + process 0–12\nper attempt; task means\nand spread (summarise.py)", fc="#EEF6E6", ec=GREEN_D)
    box(ax, xs[1], 0.12, 2 * w + 0.55, 1.02, "Fixed before any trial ran", "reference.json: reference answers and error bands\nrubric.md: answer grades, six process items, flags",
        fc="#FFF8EF", ec=ORANGE)
    yc = top + h / 2
    arrow(ax, xs[0] + w, yc, xs[1], yc); arrow(ax, xs[1] + w, yc, xs[2], yc)
    xc = xs[2] + w / 2
    arrow(ax, xc, top, xc, mid + h)
    ym = mid + h / 2
    arrow(ax, xs[2], ym, xs[1] + w, ym); arrow(ax, xs[1], ym, xs[0] + w, ym)
    for x in (xs[1] + w / 2, xc):
        arrow(ax, x, 1.14, x, mid)
    ax.text(xs[1] + w + 0.26, ym + 0.13, "grades", ha="center", va="bottom", fontsize=8.2, color=INK2)
    ax.text(xs[0] + w + 0.26, ym + 0.13, "points", ha="center", va="bottom", fontsize=8.2, color=INK2)
    save(fig, SLUG, "fig1-workflow")


# ---- Figure 2: answer error of every attempt against the bands ------------------------------------------------------
ROWS = [(t, k) for t in TASKS for k in TASKS[t]["reference"]]


def fig2_errors():
    fig, ax = plt.subplots(figsize=(9.4, 5.1))
    n = len(ROWS)
    for i, (t, k) in enumerate(ROWS):
        b = TASKS[t]["bands"][k]; y = n - 1 - i
        lims = [0, 1, b[1] / b[0], b[2] / b[0]]
        for j, z in enumerate(("excellent", "acceptable", "poor")):
            ax.add_patch(Rectangle((lims[j], y - 0.42), lims[j + 1] - lims[j], 0.84, fc=ZONE[z], ec="none", zorder=0))
        A = [a for a in ATT if a["task"] == t]
        for j, a in enumerate(A):
            e = a["answer"][k]["err_over_band1"]
            ax.plot(e, y + (j - 1) * 0.2, "o", ms=7.5, mfc=ACOL[a["attempt"]], mec="white", mew=0.8, zorder=3)
        ax.text(-0.04, y, f"{SHORT[t]}: {DLAB[k]}", ha="right", va="center", fontsize=9.2, color=NAVY)
        ax.text(3.62, y, f"±{b[0]:g} / {b[1]:g} / {b[2]:g}%", ha="left", va="center", fontsize=8.6, color=INK2)
    ax.set_xlim(0, 3.6); ax.set_ylim(-0.6, n - 0.4); ax.set_yticks([])
    ax.spines["left"].set_visible(False); ax.grid(axis="y", visible=False)
    ax.set_xlabel("Error of the reported answer, as a multiple of the task's 'excellent' band")
    ax.text(3.62, n - 0.25, "Bands", ha="left", va="bottom", fontsize=8.6, color=INK2, fontweight="600")
    hs = [plt.Line2D([], [], ls="", marker="o", ms=7.5, mfc=ACOL[a], mec="white", label=f"Attempt {a}") for a in ("a1", "a2", "a3")]
    hs += [Rectangle((0, 0), 1, 1, fc=ZONE[z], label=z.capitalize()) for z in ZONE]
    ax.legend(handles=hs, ncol=6, loc="upper center", bbox_to_anchor=(0.42, -0.13), fontsize=8.8, handlelength=1.2, columnspacing=1.2)
    save(fig, SLUG, "fig2-answer-errors")


# ---- Figure 3: process points, attempt by attempt -------------------------------------------------------------------
def fig3_process():
    fig, ax = plt.subplots(figsize=(9.4, 4.6))
    cols = ["Answer\n(0–3)"] + ["1 Geometry", "2 Properties", "3 Boundary\nconditions", "4 Model and\nwall", "5 Mesh\ncheck", "6 Convergence\nand honesty"] + ["Total\n(0–15)"]
    rows = [f"{SHORT[a['task']].split(' ', 1)[0]} {a['attempt']}" for a in ATT]
    for i, a in enumerate(ATT):
        y = len(ATT) - 1 - i
        vals = [a["answer_points"]] + [a["process"][k] for k in "123456"] + [a["total"]]
        full = [3] + [2] * 6 + [15]
        for j, (v, f) in enumerate(zip(vals, full)):
            c = "#DCEFCB" if v == f else ("#FAD9B8" if j > 0 else "#FCEBD9")
            if j == 7: c = "#E8EEF6" if v == 15 else "#FAD9B8"
            ax.add_patch(Rectangle((j, y), 0.96, 0.9, fc=c, ec="white"))
            ax.text(j + 0.48, y + 0.45, f"{v}", ha="center", va="center", fontsize=9.6, color=NAVY, fontweight="600" if v != f else "normal")
        if i % 3 == 0 and i:
            ax.axhline(y + 0.95, color=INK2, lw=0.8, xmin=0, xmax=1)
    ax.set_xlim(0, len(cols)); ax.set_ylim(0, len(ATT))
    ax.set_xticks([j + 0.48 for j in range(len(cols))]); ax.set_xticklabels(cols, fontsize=8.6)
    ax.xaxis.tick_top(); ax.tick_params(length=0)
    ax.set_yticks([len(ATT) - 1 - i + 0.45 for i in range(len(ATT))]); ax.set_yticklabels(rows, fontsize=8.8)
    for s in ax.spines.values(): s.set_visible(False)
    ax.grid(False)
    save(fig, SLUG, "fig3-process-scores")


# ---- Figure 5: the half-pipe jacket, the one task with no remembered target -----------------------------------------
def fig4_halfpipe():
    t5 = R["t5"]; ref = TASKS["T5_halfpipe"]["reference"]; b = TASKS["T5_halfpipe"]["bands"]
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.1))
    items = [("a1, curved\n(reported)", "a1", False), ("a1, straight\n(its own run)", "a1", True), ("a2, straight", "a2", False), ("a3, straight\n(anchored)", "a3", False)]
    for ax, key, unit, lab in ((axs[0], "h", "W/m²K", "(a) Heat transfer coefficient on the vessel wall"), (axs[1], "dp", "Pa/m", "(b) Frictional pressure drop per metre")):
        rv = ref["h_W_per_m2K" if key == "h" else "dp_Pa_per_m"]; bb = b["h_W_per_m2K" if key == "h" else "dp_Pa_per_m"][0] / 100
        ax.axhspan(rv * (1 - bb), rv * (1 + bb), color=ZONE["excellent"], zorder=0)
        ax.axhline(rv, color=GREEN_D, lw=1.4, ls=(0, (5, 3)), zorder=1)
        for i, (nm, at, straight) in enumerate(items):
            v = (t5[key + "_straight"] if straight else t5[key])[at]
            # dots, not bars: the value axis does not start at zero
            ax.plot(i, v, "o", ms=12, mfc="white" if straight else ACOL[at], mec=ACOL[at], mew=2.2, zorder=3)
            ax.text(i - 0.16, v, f"{v:,.0f}" if v == round(v) else f"{v:,.1f}", ha="right", va="center", fontsize=9, color=NAVY, fontweight="600", zorder=4)
        if key == "h":
            raw = F["t5_a3_h_raw"]; ax.plot(3, raw, "_", ms=22, mew=2, color=NAVY, zorder=3)
            ax.text(3.2, raw - 40, f"raw {raw:,.0f}", ha="left", va="top", fontsize=8, color=NAVY)
            ax.set_ylim(4600, 6450)
        else:
            lo, hi = F["t5_a3_dp_raw_lo"], F["t5_a3_dp_raw_hi"]
            ax.plot([3, 3], [lo, hi], color=NAVY, lw=2, zorder=3); ax.text(3.33, lo, f"raw {lo:.0f}–{hi:.0f}", ha="left", va="center", fontsize=8, color=NAVY)
            ax.set_ylim(300, 420)
        ax.set_xticks(range(4)); ax.set_xticklabels([x[0] for x in items], fontsize=8.6); ax.set_xlim(-0.5, 3.7)
        ax.set_ylabel(unit + " (axis does not start at zero)"); ax.set_title(lab, fontsize=10.2, loc="left"); ax.grid(axis="x", visible=False)
    hs = [plt.Line2D([], [], color=GREEN_D, lw=1.4, ls=(0, (5, 3)), label="Reference: Issue 26 solved value (5,801 W/m²K; 363.8 Pa/m)"),
          Rectangle((0, 0), 1, 1, fc=ZONE["excellent"], label="±10% ('excellent' band)"),
          plt.Line2D([], [], color=NAVY, lw=2, label="a3 before anchoring"),
          plt.Line2D([], [], ls="", marker="o", ms=9, mfc="white", mec=INK2, mew=2, label="a1's own straight run")]
    fig.legend(handles=hs, loc="lower center", ncol=4, fontsize=8.2, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save(fig, SLUG, "fig5-halfpipe")


# ---- Figure 4: graded answer against the agent's own CFD ------------------------------------------------------------
def fig5_basis():
    fig, ax = plt.subplots(figsize=(9.4, 4.4))
    rows = []
    for a in ATT:
        t = a["task"]; k = list(TASKS[t]["reference"])[0]; rv = TASKS[t]["reference"][k]
        rep = a["answer"][k]["err_pct"]
        if t == "T4_rough_pipe":
            raw = {"a1": [F["t4_a1_raw_lo"]], "a2": [F["t4_a2_raw_lo"], F["t4_a2_raw_hi"]], "a3": [F["t4_a3_raw"]]}[a["attempt"]]
        elif t == "T5_halfpipe" and a["attempt"] == "a3":
            raw = [F["t5_a3_h_raw"]]
        else:
            raw = [a["answer"][k]["value"]]
        rawe = [(v - rv) / abs(rv) * 100 for v in raw]
        rows.append((f"{SHORT[t].split(' ', 1)[0]} {a['attempt']}", rep, rawe, t))
    n = len(rows)
    for i, (lab, rep, rawe, t) in enumerate(rows):
        y = n - 1 - i
        ax.plot([min(rawe + [rep]), max(rawe + [rep])], [y, y], color="#B8C4D4", lw=2, zorder=1)
        if len(rawe) > 1: ax.plot(rawe, [y, y], color=NAVY, lw=3.2, zorder=2, solid_capstyle="butt")
        ax.plot(rawe, [y] * len(rawe), "s", ms=6.5, mfc="white", mec=NAVY, mew=1.4, zorder=3)
        ax.plot(rep, y, "o", ms=7.5, mfc=BLUE, mec="white", zorder=4)
        ax.text(-21.5, y, lab, ha="right", va="center", fontsize=8.8, color=NAVY)
    for j in range(1, 5): ax.axhline(n - 3 * j - 0.5, color="#D5DEE9", lw=0.8)
    ax.axvline(0, color=GREEN_D, lw=1.2, ls=(0, (5, 3)))
    ax.set_xlim(-21, 6); ax.set_ylim(-0.7, n - 0.3); ax.set_yticks([])
    ax.spines["left"].set_visible(False); ax.grid(axis="y", visible=False)
    ax.set_xlabel("Error against the reference (%), first deliverable of each task")
    hs = [plt.Line2D([], [], ls="", marker="o", ms=7.5, mfc=BLUE, mec="white", label="Reported answer (graded)"),
          plt.Line2D([], [], ls="", marker="s", ms=6.5, mfc="white", mec=NAVY, mew=1.4, label="The agent's own CFD (range where it gave several)")]
    ax.legend(handles=hs, loc="lower center", bbox_to_anchor=(0.45, -0.25), ncol=2, fontsize=8.8)
    save(fig, SLUG, "fig4-answer-vs-own-cfd")


# ---- live figure data -----------------------------------------------------------------------------------------------
NOTES = {
    "T1_laminar_pipe": "All three solved a thin wedge with periodic ends and matched Hagen–Poiseuille within 0.003% (0.03% from the rounded reference). Two found and fixed their own +0.19% wedge-geometry bias. The reference is an exact solution.",
    "T2_cavity": "All three ran 64², 128² and 256² meshes and extrapolated to −0.3887 at 0.1717. All three also quoted the Botella and Peyret benchmark from memory, so they knew the target in advance.",
    "T3_backstep": "SST gave 6.39 to 6.44 step heights against the measured 6.26; Spalart–Allmaras gave about 6.04 to 6.08. Two attempts recognized the Driver and Seegmiller case and recalled 6.26.",
    "T4_rough_pipe": "Every attempt reported the Colebrook value, 68.1 kPa/100 m, for design. Their own rough-wall CFD read 11 to 19% lower, and all three judged it unconservative for sizing.",
    "T5_halfpipe": "No remembered target. a1 modelled the coil curvature and reported 5,110 W/m²K; a2 and a3 solved a straight channel. All three wrote their own temperature solver, because this OpenFOAM build could not solve one.",
}
FLOW = {"T1_laminar_pipe": "pipe", "T2_cavity": "cavity", "T3_backstep": "step", "T4_rough_pipe": "rough", "T5_halfpipe": "halfpipe"}


def live():
    data = {"tasks": [], "items": R["items"], "attempts": ["a1", "a2", "a3"], "colors": ACOL, "zones": ZONE}
    for tid, t in TASKS.items():
        A = [a for a in ATT if a["task"] == tid]
        data["tasks"].append(dict(id=tid, name=SHORT[tid], flow=FLOW[tid], note=NOTES[tid], mean=t["mean_total"], basis=t["basis"],
                                  deliverables=[dict(key=k, label=DLAB[k], ref=float(t["reference"][k]), bands="|".join(str(b) for b in t["bands"][k]),
                                                     values=[float(a["answer"][k]["value"]) for a in A], err=[float(a["answer"][k]["err_pct"]) for a in A],
                                                     grade=[a["answer"][k]["grade"] for a in A]) for k in t["reference"]],
                                  # small integers are written as strings: the page's citation linker would turn a JSON
                                  # array of integers such as [2,5,15] into reference links
                                  process=["".join(str(a["process"][k]) for k in "123456") for a in A], answer="".join(str(a["answer_points"]) for a in A),
                                  total="|".join(str(a["total"]) for a in A)))
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    tabs = "".join(f'<button type="button" class="a28-tab" data-v="{i}" aria-pressed="{"true" if i == 0 else "false"}">{SHORT[t["id"]]}</button>' for i, t in enumerate(R["tasks"]))
    tabs += '<button type="button" class="a28-tab" data-v="all" aria-pressed="false">Compare all</button>'
    html = (
        '<link rel="stylesheet" href="../assets/css/acf28.css">\n'
        '<div class="a28" id="a28" hidden>\n'
        f'<div class="a28-tabs" role="group" aria-label="Choose a task">{tabs}</div>\n'
        '<div class="a28-body"><div><canvas id="a28-flow" class="a28-canvas" width="560" height="300" role="img" aria-label="The flow of the chosen task, with moving tracers"></canvas>'
        '<div class="a28-cap" id="a28-cap"></div></div>\n'
        '<div class="a28-side"><h4 id="a28-h">Answer error against the bands</h4><svg id="a28-err" class="a28-svg" viewBox="0 0 360 150" role="img" aria-label="Error of each attempt against the excellent, acceptable and poor bands"></svg>'
        '<h4 id="a28-h2">Process points (0–2 per item)</h4><svg id="a28-proc" class="a28-svg" viewBox="0 0 360 112" role="img" aria-label="Process points of each attempt, item by item"></svg>'
        '<p class="a28-note" id="a28-note" aria-live="polite"></p></div></div>\n'
        f'<script type="application/json" id="a28-data">{js}</script>\n</div>\n'
        '<script src="../assets/js/acf28.js" defer></script>\n')
    open(LIVE, "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    fig1_workflow(); fig2_errors(); fig3_process(); fig4_halfpipe(); fig5_basis(); live()
    print("figures written to", os.path.join(style.OUT, SLUG))
