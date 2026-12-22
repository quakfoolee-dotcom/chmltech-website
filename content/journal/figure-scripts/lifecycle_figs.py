"""Figures for Vol. 106, Issue 48 (provisional number): keeping plant AI alive (paper A8). V3.
Data: content/journal/proc/models/lifecycle/results_V3.json (written by lifecycle_V3.py).
Usage: python3 lifecycle_figs.py
Changelog
  V1 (Dec 22 2026): first issue.
  V2 (Dec 22 2026): model V2, six policies; Figures 2 and 3 now show the joint uncertainty over all assumptions; Figure 4
      shows two comparisons, one assumption at a time.
  V3 (Dec 22 2026): model V3 (24 combinations and a no-repair policy); Figure 3 shows every run of the joint test for the
      review and the tool; Figure 4 groups the policies."""
import json, os, sys
import numpy as np
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs"
plt.rcParams["text.parse_math"] = False
R = json.load(open(os.path.join(HERE, "..", "proc", "models", "lifecycle", "results_V3.json")))
INK2 = "#4A5568"; J = R["joint"]
NAME = {"RETIRE": "No repairs, switch off", "0": "Repairs only", "R": "Review", "C": "Change control", "A": "Alarms", "AC": "Alarms, change control", "RAC": "Alarms, change control, review",
        "TC": "Tool, change control", "ACP": "Alarms, change control, person", "RTCP": "Tool, change control, review, person"}
COL = {"RETIRE": "#B23A48", "0": GREY, "R": GREEN_D, "C": "#C9A227", "A": BRIGHT, "AC": NAVY, "RAC": BLUE, "TC": "#8E6CCF", "ACP": ORANGE, "RTCP": "#7A4B2A"}

# ---------- Figure 1: value kept month by month (base case) ----------
fig, ax = plt.subplots(figsize=(10.0, 4.8)); mo = np.arange(1, 37)
for k, ls in (("RETIRE", ":"), ("0", ":"), ("C", "--"), ("R", "--"), ("A", "-"), ("AC", "-"), ("RAC", "-"), ("RTCP", "-.")):
    ax.plot(mo, R["results"][k]["monthly"], color=COL[k], ls=ls, lw=2.1, label=NAME[k])
ax.set_xlabel("Month since the models went into use"); ax.set_ylabel("Share of the models' value delivered"); ax.grid(False)
ax.set_xlim(1, 36); ax.set_ylim(0, 1.02); ax.set_xticks([1, 6, 12, 18, 24, 30, 36])
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.17, 1, 1)); save(fig, SLUG, "fig1-value-over-time")

# ---------- Figure 2: value and net value over all assumptions together ----------
fig, axs = plt.subplots(1, 2, figsize=(10.0, 5.0), sharey=True); ks = list(NAME); y = np.arange(len(ks))[::-1]
for k, yy in zip(ks, y):
    for a, q, b in ((axs[0], J["value"][k], R["results"][k]["value"]), (axs[1], [x / 1000 for x in J["net"][k]], R["results"][k]["net"] / 1000)):
        a.plot([q[0], q[2]], [yy, yy], color=COL[k], lw=7, alpha=0.35, solid_capstyle="butt"); a.plot([q[1]] * 2, [yy - .22, yy + .22], color=COL[k], lw=2.6); a.plot([b], [yy], "o", color="white", mec=COL[k], mew=1.8, ms=6.5)
axs[0].set_yticks(y); axs[0].set_yticklabels([NAME[k].replace("review, person", "\nreview, person") for k in ks], fontsize=8.6)
axs[0].set_xlabel("Share of value kept over three years"); axs[1].set_xlabel("Net value, three models (thousand C$ a year)"); axs[0].set_xlim(0, 1); axs[1].set_xlim(0, 100)
for a in axs: a.grid(False)
axs[1].plot([], [], color=INK2, lw=7, alpha=0.35, label="5th to 95th percentile"); axs[1].plot([], [], color=INK2, lw=2.6, label="Median"); axs[1].plot([], [], "o", color="white", mec=INK2, mew=1.8, ms=6.5, label="Base case")
fig.legend(*axs[1].get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.06, 1, 1)); save(fig, SLUG, "fig2-range-over-all-assumptions")

# ---------- Figure 4: which policy pays best, by what a model is worth ----------
GRP = [("No repairs, switch off when it fails", ["RETIRE"], "#B23A48"), ("Repairs only", ["0"], GREY), ("Review, alarms or tool without change control", ["R", "A", "T", "RA", "RT"], GREEN_D),
       ("Change control without alarms", ["C", "RC"], "#C9A227"), ("Home-made alarms and change control", ["AC", "RAC"], NAVY), ("Tool and change control", ["TC", "RTC"], "#8E6CCF"),
       ("Any policy with a second person", [k for k in J["best"]["5000"] if k.endswith("P")], ORANGE)]
assert sorted(sum((g[1] for g in GRP), [])) == sorted(J["best"]["5000"])
vs = ["5000", "10000", "20000", "40000", "80000"]; fig, ax = plt.subplots(figsize=(10.0, 4.8)); x = np.arange(5); bot = np.zeros(5)
for lab, mem, c in GRP:
    h = np.array([sum(J["best"][v][k] for k in mem) for v in vs]); ax.bar(x, h, 0.62, bottom=bot, color=c, label=lab)
    for a, b, hh in zip(x, bot, h):
        if hh >= 0.045: ax.text(a, b + hh / 2, f"{100 * hh:.0f}%", ha="center", va="center", color="white", fontsize=9)
    bot += h
ax.set_xticks(x); ax.set_xticklabels(["5", "10", "20", "40", "80"]); ax.set_xlabel("Value of each model when it works (thousand C$ a year)"); ax.set_ylabel("Share of 1,000 sets of assumptions\nin which the policy pays best"); ax.grid(False); ax.set_ylim(0, 1)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.21, 1, 1)); save(fig, SLUG, "fig4-which-policy-pays-best")

# ---------- Figure 3: every run of the joint test ----------
S = J["scatter"]; fig, axs = plt.subplots(1, 2, figsize=(10.0, 4.4), sharey=True)
for ax, xx, yy, t, xl in ((axs[0], np.array(S["det_silent"]), np.array(S["review_gain"]) / 1000, "Adding a review to alarms and change control", "Days until a silent fault shows by itself"),
                      (axs[1], np.array(S["tool_extra"]) / 1000, np.array(S["tool_gain"]) / 1000, "Tool instead of home-made alarms", "Extra yearly cost of the tool (thousand C$)")):
    up = yy > 0; ax.scatter(xx[up], yy[up], s=9, color=BLUE, alpha=0.55, lw=0, label="Pays"); ax.scatter(xx[~up], yy[~up], s=9, color=ORANGE, alpha=0.55, lw=0, label="Does not pay")
    ax.axhline(0, color=INK2, lw=0.9); ax.set_title(t, fontsize=10); ax.set_xlabel(xl); ax.grid(False)
axs[0].set_ylabel("Gain in net value (thousand C$ a year)"); axs[0].set_xscale("log"); axs[0].set_xticks([30, 60, 120, 200, 300]); axs[0].set_xticklabels(["30", "60", "120", "200", "300"])
from matplotlib.ticker import NullFormatter, NullLocator
axs[0].xaxis.set_minor_locator(NullLocator()); axs[0].xaxis.set_minor_formatter(NullFormatter()); axs[0].set_ylim(-38, 38)
fig.legend(*axs[0].get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01), markerscale=2)
fig.tight_layout(rect=(0, 0.06, 1, 1)); save(fig, SLUG, "fig3-when-a-review-and-a-tool-pay")
print("figures written", min(S["review_gain"] + S["tool_gain"]), max(S["review_gain"] + S["tool_gain"]))
