"""Figures for Vol. 106, Issue 37: Where AI fits in process design (capability map and assurance gate). V1.
Data: data/assurance/tasks.json (capability-map scores, author's assessment) and
content/journal/proc/models/assurance/results_V1.json (gate results, written by errors_V1.py).
Usage: python3 assurance_figs.py
V2 (Dec 8 2026, paper Draft V2): Figure 2 x-range widened so the "S1 fresh" label clears the M-101 box; Figure 3 row
labels follow the corrected results_V1.json (E10 "Design pressure")."""
import json, os, sys
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances"
INK2 = "#4A5568"
plt.rcParams["text.parse_math"] = False
TASKS = json.load(open(os.path.join(HERE, "data", "assurance", "tasks.json")))
RES = json.load(open(os.path.join(HERE, "..", "proc", "models", "assurance", "results_V1.json")))
AREA_COL = {"PFD": BLUE, "MEB": GREEN_D, "P&ID": NAVY, "Review": GREY}


def level(t):
    hiV, hiC = t["V"] >= 4, t["C"] >= 4
    return {(True, False): "D1", (True, True): "D2", (False, False): "D3", (False, True): "D4"}[(hiV, hiC)]


# ---------- Figure 1: capability map ----------
fig, ax = plt.subplots(figsize=(8.6, 5.6))
ax.grid(False)
zones = [((3.5, 0.5), 2.0, 3.0, "#EAF4FB", "D1  Delegate with automatic checks"),
         ((3.5, 3.5), 2.0, 2.0, "#E3EEDA", "D2  Delegate with full engineer review"),
         ((0.5, 0.5), 3.0, 3.0, "#F1F3F6", "D3  AI advises, engineer decides"),
         ((0.5, 3.5), 3.0, 2.0, "#FBE9DE", "D4  Engineer decides; AI as a prompt list")]
for (x0, y0), w, h, c, lab in zones:
    ax.add_patch(Rectangle((x0, y0), w, h, color=c, zorder=0, lw=0))
    ax.text(x0 + 0.08, y0 + h - 0.1 if y0 > 1 else y0 + 0.1, lab, fontsize=9.2, color=NAVY, va="top" if y0 > 1 else "bottom", ha="left", zorder=1)
off = {}
groups = {}
for t in TASKS: groups.setdefault((t["V"], t["C"]), []).append(t)
SP = 0.26
for (v, c), ts in groups.items():
    k = len(ts)
    for i, t in enumerate(ts):
        off[t["n"]] = ((i - (k - 1) / 2) * SP, 0.0)
for t in TASKS:
    dx, dy = off[t["n"]]
    x, y = t["V"] + dx, t["C"] + dy
    ax.scatter([x], [y], s=330, color=AREA_COL[t["area"]], zorder=3, lw=0)
    ax.text(x, y, str(t["n"]), color="white", fontsize=8.4, ha="center", va="center", zorder=4, fontweight="600")
ax.set_xlim(0.5, 5.5); ax.set_ylim(0.5, 5.5); ax.set_aspect("auto")
ax.set_xticks([1, 2, 3, 4, 5]); ax.set_yticks([1, 2, 3, 4, 5])
ax.set_xticklabels(["1\nonly judgement", "2", "3", "4", "5\nfully by rule"], fontsize=9)
ax.set_yticklabels(["1 minor", "2", "3", "4", "5 severe"], fontsize=9)
ax.set_xlabel("How far a deterministic check can verify the output")
ax.set_ylabel("Consequence if an error goes undetected")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=AREA_COL[a], ms=9, label=lab) for a, lab in
                   (("PFD", "PFD"), ("MEB", "Mass and energy balance"), ("P&ID", "P&ID and lists"), ("Review", "Review and HAZOP"))],
          loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=4, fontsize=9)
for s in ("left", "bottom"): ax.spines[s].set_color("#9AA8BA")
save(fig, SLUG, "fig1-capability-map")


# ---------- Figure 2: reference ammonia loop ----------
fig, ax = plt.subplots(figsize=(8.6, 3.5)); ax.axis("off"); ax.set_xlim(-6, 100); ax.set_ylim(0, 42)
W, Hh, Y = 10.5, 7.5, 16
X = {"M-101": 12, "K-101": 26, "E-101": 40, "R-101": 54, "E-102": 68, "V-101": 82}
names = {"M-101": "Mixer", "K-101": "Circulator", "E-101": "Feed heater", "R-101": "Converter", "E-102": "Cooler and\nchiller", "V-101": "Separator"}
def box(tag, x, y, w=W, h=Hh, fill="#EAF4FB"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.25,rounding_size=0.8", fc=fill, ec=BLUE, lw=1.3))
    ax.text(x, y + 1.3, tag, ha="center", va="center", fontsize=9.2, color=NAVY, fontweight="600")
    ax.text(x, y - 1.6, names.get(tag, ""), ha="center", va="center", fontsize=8, color=INK2, linespacing=0.95)
for t, x in X.items(): box(t, x, Y, fill="#FBE9DE" if t == "R-101" else "#EAF4FB")
names["X-101"] = "Purge split"; box("X-101", 82, 33, fill="#F1F3F6")
def arrow(p0, p1, lab=None, lpos=None, ha="center", va="bottom"):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.3, mutation_scale=11, shrinkA=0, shrinkB=0))
    if lab: ax.text(*lpos, lab, fontsize=8.4, color=BLUE, ha=ha, va=va, fontweight="600")
xs = list(X.items())
labs = ["S2", "S3", "S4", "S5", "S6"]
for (t0, x0), (t1, x1), lab in zip(xs[:-1], xs[1:], labs):
    a, b = x0 + W / 2 + 0.3, x1 - W / 2 - 0.3
    arrow((a, Y), (b, Y), lab, ((a + b) / 2, Y + 0.6))
arrow((-6, Y), (X["M-101"] - W / 2 - 0.3, Y), "S1 fresh", (-5.8, Y + 0.6), ha="left", va="bottom")
arrow((82, Y + Hh / 2 + 0.3), (82, 33 - Hh / 2 - 0.3), "S7", (82.8, (Y + 33) / 2), ha="left", va="center")
ax.plot([82 - W / 2 - 0.3, 12, 12], [33, 33, Y + Hh / 2 + 0.6], color=NAVY, lw=1.3)
arrow((12, Y + Hh / 2 + 3), (12, Y + Hh / 2 + 0.3))
ax.text(47, 33.6, "S9 recycle", fontsize=8.4, color=BLUE, ha="center", va="bottom", fontweight="600")
arrow((82 + W / 2 + 0.3, 33), (99.5, 33), "S8 purge", (99.5, 33.6), ha="right")
arrow((82, Y - Hh / 2 - 0.3), (82, 2.5), "S10 liquid NH₃", (82.8, 5), ha="left", va="center")
save(fig, SLUG, "fig2-reference-loop")


# ---------- Figure 3: detection matrix ----------
G = [f"G{i}" for i in range(1, 16)]
GN = ["Topology", "Physical sanity", "Mass closure", "Element balance", "Energy balance", "Property check", "Pressure profile",
      "Phase feasibility", "Splitter", "Basis vs brief", "Equipment list", "Design conditions", "Instruments", "Relief", "Line list"]
E = RES["errors"]
fig, ax = plt.subplots(figsize=(8.6, 6.4)); ax.grid(False)
for i, e in enumerate(E):
    y = len(E) - 1 - i
    miss = not e["caught_by"]
    if miss: ax.add_patch(Rectangle((-0.5, y - 0.5), len(G), 1, color="#FBE9DE", lw=0, zorder=0))
    for j, g in enumerate(G):
        hit = g in e["caught_by"]
        ax.add_patch(Rectangle((j - 0.42, y - 0.42), 0.84, 0.84, fc=NAVY if hit else "white", ec="#C9D3DF" if not hit else NAVY, lw=0.8, zorder=2))
    ax.text(len(G) - 0.2, y, "caught" if not miss else "missed", fontsize=8.6, va="center", ha="left", color=GREEN_D if not miss else ORANGE, fontweight="600")
ax.set_xlim(-0.5, len(G) + 1.3); ax.set_ylim(-0.5, len(E) - 0.5)
ax.set_yticks(range(len(E))); ax.set_yticklabels([f"{e['id']}  {e['class']}" for e in E][::-1], fontsize=8.8)
ax.set_xticks(range(len(G))); ax.set_xticklabels([f"{g} {n}" for g, n in zip(G, GN)], rotation=55, ha="right", fontsize=8.6)
ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.xaxis.tick_top(); plt.setp(ax.get_xticklabels(), rotation=55, ha="left")
save(fig, SLUG, "fig3-detection-matrix")
print("figures written")
