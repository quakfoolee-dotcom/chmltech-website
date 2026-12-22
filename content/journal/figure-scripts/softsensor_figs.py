"""Figures for Vol. 106, Issue 44 (provisional number): Soft sensors when lab samples are few (paper A4). V2.
Data: content/journal/proc/models/softsensor/results_V2.json (written by softsensor_V2.py).
Usage: python3 softsensor_figs.py
Changelog
  V1 (Dec 15 2026): first issue.
  V2 (Dec 17 2026): model V2 results; Figure 1 adds the training mean; Figure 2 compares with the mean of the training lab
      results instead of the test-period spread; Figure 3 rescaled so the recalibration rules can be told apart."""
import json, os, sys
import numpy as np
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it"
plt.rcParams["text.parse_math"] = False
R = json.load(open(os.path.join(HERE, "..", "proc", "models", "softsensor", "results_V2.json")))
INK2 = "#4A5568"
COL = {"LAB": ORANGE, "PLS": NAVY, "GBM": GREEN_D, "MLP": BRIGHT, "none": GREY, "bias": NAVY, "window": GREEN_D, "cusum": BRIGHT}

# ---------- Figure 1: one week of the test period ----------
E = R["example"]; h = np.array(E["hours"])
fig, ax = plt.subplots(figsize=(10.4, 4.6))
ax.plot(h / 24, E["truth"], color="#B8C4D3", lw=1.0, label="Analyzer (true value)")
ax.step(h / 24, E["lab"], where="post", color=ORANGE, lw=2.0, label="Last lab result received")
ax.plot(h / 24, E["pls_bias"], color=NAVY, lw=1.3, label="Soft sensor (PLS with bias update)")
ax.scatter(np.array(E["lab_t"]) / 24, E["lab_y"], s=26, color=ORANGE, edgecolor="white", zorder=5, label="Lab sample taken")
ax.axhline(E["mean"], color=GREEN_D, ls="--", lw=1.1, label="Mean of the training lab results")
ax.axhline(E["thr"], color=INK2, ls=":", lw=1.1); ax.text(h[-1] / 24, E["thr"] + 0.03, "High-loss limit (training 95th percentile)", ha="right", fontsize=8.2, color=INK2)
ax.set_xlabel("Day of the test period"); ax.set_ylabel("Product G in purge gas (mol%)"); ax.grid(False)
ax.set_xlim(0, h[-1] / 24); fig.legend(*ax.get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.11, 1, 1)); save(fig, SLUG, "fig1-one-week")

# ---------- Figure 2: lab results needed ----------
L = R["learning"]; ns = R["ns"]
fig, ax = plt.subplots(figsize=(8.6, 4.6))
for m, lab in (("PLS", "Partial least squares"), ("MLP", "Small neural network"), ("GBM", "Gradient-boosted trees")):
    mu = [L[m][str(n)]["mean"] for n in ns]; lo = [L[m][str(n)]["lo"] for n in ns]; hi = [L[m][str(n)]["hi"] for n in ns]
    ax.fill_between(ns, lo, hi, color=COL[m], alpha=0.13, lw=0); ax.plot(ns, mu, color=COL[m], marker="o", lw=2, label=lab)
ax.axhline(L["LAB"][str(ns[0])]["mean"], color=ORANGE, lw=2, ls="--"); ax.text(ns[-1], L["LAB"][str(ns[0])]["mean"] + 0.008, "Act on the last lab result", ha="right", fontsize=8.6, color=ORANGE)
mean90 = L["MEAN"]["90"]["mean"]
ax.axhline(mean90, color=GREY, lw=1.4, ls=":"); ax.text(ns[-1], mean90 + 0.008, "Use the mean of past lab results", ha="right", fontsize=8.6, color=INK2)
ax.set_xscale("log"); ax.set_xticks(ns); ax.set_xticklabels([str(n) for n in ns]); ax.minorticks_off(); ax.grid(False)
ax.set_ylim(0, None); ax.set_xlabel("Lab results used to train the model (log scale; one per 8-hour shift)")
ax.set_ylabel("Error of the estimate (RMSE, mol%)"); ax.legend(fontsize=8.6, loc="center right")
fig.tight_layout(); save(fig, SLUG, "fig2-lab-results-needed")

# ---------- Figure 3: drift and recalibration ----------
D = R["drift"]; tl = D["timeline"]; days = np.arange(1, len(tl["none"]) + 1)
fig, ax = plt.subplots(figsize=(10.4, 4.7))
ax.axvspan(10, 40, color="#EEF2F7", lw=0); ax.text(25, 0.012, "Stripper pressure reading drifting (XMEAS 16)", ha="center", fontsize=8.4, color=INK2)
ax.text(1.5, 0.30, f"Last lab result: about {D['rules']['LAB']:.2f} throughout (off scale)", ha="left", va="top", fontsize=8.2, color=ORANGE)
for k, lab in (("none", "Soft sensor, never updated"), ("bias", "Bias update after each lab result"),
               ("window", "Weekly retrain on recent lab results"), ("cusum", "Retrain when a CUSUM alarm fires")):
    ax.plot(days, tl[k], color=COL[k], lw=2 if k in ("none", "bias", "LAB") else 1.4, ls={"cusum": "--", "window": ":"}.get(k, "-"), label=lab)
ax.set_xlabel("Day of the test period"); ax.set_ylabel("Daily error (RMSE, mol%)"); ax.grid(False); ax.set_xlim(1, days[-1]); ax.set_ylim(0, 0.31)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.2, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.11, 1, 1)); save(fig, SLUG, "fig3-drift")
print("figures written")
