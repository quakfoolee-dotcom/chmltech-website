"""Figures for Vol. 106, Issue 41 (draft number): The Smart Manufacturing AI Stack for SMEs (reference architecture and value map). V1.
Data: content/journal/proc/models/valuemap/valuemap_inputs_V2.json and results_V2.json (written by valuemap_V2.py).
Usage: python3 valuemap_figs.py"""
import json, os, sys, textwrap
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.lines import Line2D
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map"
plt.rcParams["text.parse_math"] = False
M = os.path.join(HERE, "..", "proc", "models", "valuemap")
INP = json.load(open(os.path.join(M, "valuemap_inputs_V2.json")))
RES = json.load(open(os.path.join(M, "results_V2.json")))
UC = {u["id"]: u for u in INP["use_cases"]}
INK2 = "#4A5568"
TRACK_COL = {"A": BLUE, "B": GREEN_D, "-": ORANGE}

# ---------- Figure 1: reference architecture ----------
fig, ax = plt.subplots(figsize=(9.4, 6.4)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 74)
layers = [  # bottom to top
    ("1  Sensors and machines", "PLCs, drives, meters, cameras, lab instruments",
     "Machines with controller data that nobody collects; paper maintenance logs", "The signals the chosen use case needs, measured and calibrated"),
    ("2  Edge and connectivity", "Gateways, plant network, standard machine protocols, cloud link",
     "Islands: each machine or system reachable only on its own screen", "One read-only path from the needed signals to where data is kept"),
    ("3  Data", "Historian, shop-floor system, ERP, lab system, documents",
     "ERP with order and job history; spreadsheets; files in e-mail", "The use case's records in one place, with dates, units and owners"),
    ("4  Models", "Machine learning, optimization, language models",
     "None in production; trials of chat tools", "One model with a baseline it must beat and a test set kept apart"),
    ("5  Decisions and people", "Planners, supervisors, estimators, operators",
     "Decisions made from experience and the ERP screen", "A named owner and a defined step at which they act on the output"),
]
y0, h, gap = 5.0, 10.2, 2.2
xL, wL = 8.0, 30.0
xT, wT = 40.0, 28.0
xM, wM = 70.0, 29.0
for i, (name, ex, today, mini) in enumerate(layers):
    y = y0 + i * (h + gap)
    fc = "#EAF4FB"
    ax.add_patch(FancyBboxPatch((xL, y), wL, h, boxstyle="round,pad=0.2,rounding_size=1.0", fc=fc, ec=BLUE, lw=1.2))
    ax.text(xL + 1.4, y + h - 1.5, name, fontsize=10.6, color=NAVY, fontweight="600", va="top")
    ax.text(xL + 1.4, y + h - 4.6, textwrap.fill(ex, 34), fontsize=8.6, color=INK2, va="top", linespacing=1.25)
    for x, w, t in ((xT, wT, today), (xM, wM, mini)):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.0", fc="white", ec="#C9D3DF", lw=1.0))
        ax.text(x + 1.2, y + h / 2, textwrap.fill(t, 31), fontsize=8.7, color=NAVY, va="center", linespacing=1.3)
    if i < 4:
        ax.annotate("", xy=(xL + wL / 2, y + h + gap - 0.15), xytext=(xL + wL / 2, y + h + 0.15),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, mutation_scale=11))
for x, w, t in ((xL, wL, "Layer"), (xT, wT, "Typical small firm today"), (xM, wM, "Minimum for a first AI project")):
    ax.text(x + w / 2, y0 + 5 * (h + gap) + 0.4, t, ha="center", va="bottom", fontsize=10, color=NAVY, fontweight="600")
ax.add_patch(FancyBboxPatch((0.6, y0), 5.0, 5 * h + 4 * gap, boxstyle="round,pad=0.2,rounding_size=1.0", fc="#F1F3F6", ec=GREY, lw=1.0))
ax.text(3.1, y0 + (5 * h + 4 * gap) / 2, "Governance, security and model upkeep across all layers", rotation=90,
        ha="center", va="center", fontsize=9.2, color=NAVY)
save(fig, SLUG, "fig1-reference-architecture")


# ---------- Figure 2: value-readiness maps ----------
XB = 2.75   # x position of the "blocked" strip (left of the readiness axis)


def offsets(rows):
    """Readiness stays exact; points in the same value row that are closer than 0.2 on the readiness axis are
    stacked vertically (a small offset inside the row) so that they do not overlap."""
    off = {}
    for V in {r["V"] for r in rows}:
        rs = sorted((r for r in rows if r["V"] == V and not r["blocked"]), key=lambda r: (r["R"], int(r["id"][1:])))
        groups, cur = [], []
        for r in rs:
            if cur and r["R"] - cur[0]["R"] >= 0.2: groups.append(cur); cur = []
            cur.append(r)
        if cur: groups.append(cur)
        for g in groups:
            k = len(g)
            for j, r in enumerate(g): off[r["id"]] = (j - (k - 1) / 2) * 0.24
        bl = [r for r in rows if r["V"] == V and r["blocked"]]
        for j, r in enumerate(bl): off[r["id"]] = (j - (len(bl) - 1) / 2) * 0.24
    return off


fig, axs = plt.subplots(1, 3, figsize=(10.6, 4.6), sharey=True)
for ax, p in zip(axs, RES["profiles"]):
    ax.grid(False)
    for (x0, y0_, w, hh, c) in ((4.0, 3.5, 1.15, 2.0, "#E3EEDA"), (3.0, 3.5, 1.0, 2.0, "#FBE9DE"),
                                (4.0, 0.5, 1.15, 3.0, "#EAF4FB"), (3.0, 0.5, 1.0, 3.0, "#F1F3F6")):
        ax.add_patch(Rectangle((x0, y0_), w, hh, color=c, zorder=0, lw=0))
    ax.add_patch(Rectangle((2.55, 0.5), 0.4, 5.0, facecolor="white", edgecolor="#C9D3DF", hatch="///", lw=0.8, zorder=0))
    ax.text(XB, 5.42, "Blocked", ha="center", va="top", fontsize=7.6, color=INK2)
    off = offsets(p["rows"])
    for r in p["rows"]:
        col = TRACK_COL[UC[r["id"]]["track"]]
        x = XB if r["blocked"] else r["R"]; y = r["V"] + off.get(r["id"], 0)
        if r["blocked"]:
            ax.scatter([x], [y], s=210, facecolor="white", edgecolor=col, lw=1.6, zorder=3)
            ax.text(x, y, r["id"][1:], color=col, fontsize=7.4, ha="center", va="center", zorder=4, fontweight="600")
        else:
            ax.scatter([x], [y], s=210, color=col, zorder=3, lw=0)
            ax.text(x, y, r["id"][1:], color="white", fontsize=7.4, ha="center", va="center", zorder=4, fontweight="600")
        if r["id"] in p["leaders"]:
            ax.scatter([x], [y], s=400, facecolor="none", edgecolor=NAVY, lw=1.8, zorder=5)
    ax.set_xlim(2.5, 5.18); ax.set_ylim(0.5, 5.5)
    ax.set_xticks([3, 3.5, 4, 4.5, 5]); ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_title(f"{p['id']}  {p['name']}", fontsize=10.2)
    ax.set_xlabel("Readiness R")
    for s_ in ("left", "bottom"): ax.spines[s_].set_color("#9AA8BA")
axs[0].set_ylabel("Value at stake V")
for t, x, y, ha, va in (("Start here", 5.14, 5.4, "right", "top"), ("Build foundations", 3.04, 5.4, "left", "top"),
                        ("Ready, lower value", 5.14, 0.6, "right", "bottom"), ("Not now", 3.04, 0.6, "left", "bottom")):
    axs[0].text(x, y, t, fontsize=8.0, color=NAVY, ha=ha, va=va, zorder=6)
fig.legend(handles=[Line2D([], [], marker="o", ls="", color=BLUE, ms=9, label="Track A: plant floor"),
                    Line2D([], [], marker="o", ls="", color=GREEN_D, ms=9, label="Track B: planning, supply chain, product"),
                    Line2D([], [], marker="o", ls="", color=ORANGE, ms=9, label="Documents (earlier papers)"),
                    Line2D([], [], marker="o", ls="", mfc="white", mec=GREY, mew=1.6, ms=9, label="Blocked (a shortfall of 3 or more)"),
                    Line2D([], [], marker="o", ls="", mfc="none", mec=NAVY, mew=1.8, ms=13, label="First choice (both rings: a tie)")],
           loc="lower center", bbox_to_anchor=(0.5, -0.17), ncol=3, fontsize=8.8)
fig.subplots_adjust(wspace=0.08)
save(fig, SLUG, "fig2-value-readiness-maps")


# ---------- Figure 3: readiness heat map by profile ----------
ids = [u["id"] for u in INP["use_cases"]]
fig, ax = plt.subplots(figsize=(8.8, 6.9)); ax.grid(False)
cmap = plt.get_cmap("Blues")
norm = lambda R: 0.15 + 0.75 * (R - 3.0) / 2.0
for j, p in enumerate(RES["profiles"]):
    rows = {r["id"]: r for r in p["rows"]}
    for i, u in enumerate(ids):
        r = rows[u]; y = len(ids) - 1 - i
        if r["blocked"]:
            ax.add_patch(Rectangle((j, y), 1, 1, facecolor="#E2E6EC", edgecolor="white", lw=2, zorder=1))
            ax.add_patch(Rectangle((j, y), 1, 1, facecolor="none", edgecolor="#8A97A8", hatch="////", lw=0, zorder=2))
            col = NAVY
        else:
            ax.add_patch(Rectangle((j, y), 1, 1, facecolor=cmap(norm(r["R"])), edgecolor="white", lw=2, zorder=1))
            col = "white" if r["R"] >= 4.5 else NAVY
        lab = f"V {r['V']}   R {r['R']:.2f}" + ("  blocked" if r["blocked"] else "")
        ax.text(j + 0.5, y + 0.5, lab, ha="center", va="center", fontsize=8.6, color=col, zorder=3,
                fontweight="600" if r["zone"] == "Start here" else "normal",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85) if r["blocked"] else None)
        if r["zone"] == "Start here":
            ax.add_patch(Rectangle((j + 0.04, y + 0.06), 0.92, 0.88, fill=False, edgecolor=ORANGE, lw=1.8, zorder=4))
ax.set_xlim(0, 3); ax.set_ylim(0, len(ids))
ax.set_xticks([0.5, 1.5, 2.5]); ax.set_xticklabels([f"{p['id']} {p['name']}" for p in RES["profiles"]], fontsize=9)
ax.xaxis.tick_top()
ax.set_yticks([len(ids) - 0.5 - i for i in range(len(ids))])
ax.set_yticklabels([f"{u}  {UC[u]['name']}" for u in ids], fontsize=9)
for s_ in ax.spines.values(): s_.set_visible(False)
ax.tick_params(length=0)
cax = fig.add_axes([0.40, 0.035, 0.36, 0.018])
import numpy as _np
cax.imshow(_np.linspace(0, 1, 200)[None, :], aspect="auto", cmap=cmap, vmin=-0.2, vmax=1.13, extent=[3, 5, 0, 1])
cax.set_yticks([]); cax.set_xticks([3, 3.5, 4, 4.5, 5]); cax.tick_params(labelsize=8, length=2)
cax.set_title("Readiness R (darker = more ready)", fontsize=8.4, color=INK2, pad=3)
fig.text(0.79, 0.04, "Orange outline: start here", fontsize=8.4, color=INK2, va="center")
fig.subplots_adjust(bottom=0.12)
save(fig, SLUG, "fig3-readiness-by-profile")


# ---------- Figure 4: sensitivity of the first choice ----------
SC = [("weights_wide", "Any weighting"), ("req_noise", "Requirement scores moved"),
      ("firm_noise", "Firm's own scores moved"), ("scores_noise", "All judged scores moved")]
SHADES = {"A": ["#1F6FA8", "#4E95C7", "#8DBCE0"], "B": ["#3E7A28", "#6FA552", "#A8CC92"], "-": ["#D9692B", "#EE9A63"]}
fig, axs = plt.subplots(3, 1, figsize=(8.8, 6.6), sharex=True)
for ax, p in zip(axs, RES["profiles"]):
    ax.grid(False)
    keys = []
    for k, _ in SC:
        for u, v in p["sensitivity"][k]["first"].items():
            if v >= 0.02 and u not in keys: keys.append(u)
    keys.sort(key=lambda u: int(u[1:]))
    cnt = {"A": 0, "B": 0, "-": 0}; col = {}
    for u in keys:
        t = UC[u]["track"]; col[u] = SHADES[t][cnt[t] % len(SHADES[t])]; cnt[t] += 1
    for yi, (k, lab) in enumerate(SC):
        y = len(SC) - 1 - yi; left = 0.0
        first = p["sensitivity"][k]["first"]
        other = sum(v for u, v in first.items() if u not in keys)
        for u in keys:
            v = first.get(u, 0)
            if v <= 0: continue
            ax.barh(y, v * 100, left=left, color=col[u], height=0.62, edgecolor="white", lw=0.8)
            if v >= 0.06: ax.text(left + v * 50, y, f"{u} {v * 100:.0f}%", ha="center", va="center", color="white", fontsize=8.0, fontweight="600")
            elif v >= 0.025: ax.text(left + v * 50, y, u, ha="center", va="center", color="white", fontsize=7.0, fontweight="600")
            left += v * 100
        if other > 0: ax.barh(y, other * 100, left=left, color=LIGHT, height=0.62, edgecolor="white", lw=0.8)
    ax.set_yticks(range(len(SC))); ax.set_yticklabels([lab for _, lab in SC][::-1], fontsize=8.8)
    tie = f" (U7 and U9 tie in the base case)" if len(p["leaders"]) > 1 else ""
    ax.set_title(f"{p['id']}  {p['name']}: which use case comes first{tie}", fontsize=9.8, loc="left")
    ax.set_xlim(0, 100)
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
axs[-1].set_xlabel("Share of 4,000 runs (%)")
fig.text(0.99, -0.01, "Colours follow the tracks of Figure 2 (blue A, green B, orange documents); grey: use cases first in under 2% of runs",
         ha="right", fontsize=8.0, color=INK2)
fig.tight_layout()
save(fig, SLUG, "fig4-first-choice-sensitivity")
print("figures written")
