"""Figures for Vol. 106, Issue 47 (provisional number): cutting the demand charge at a small plant (paper A6). V2.
Data: content/journal/proc/models/peakshave/results_V2.json (written by peakshave_V2.py).
Usage: python3 peakshave_figs.py
Changelog
  V1 (Dec 21 2026): first issue.
  V2 (Dec 22 2026): model V2; no-forecast running-peak rule and four-week maximum forecast added; Figure 3 shows the
      month-level bootstrap interval for the no-forecast rule."""
import json, os, sys
import numpy as np
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "cutting-the-demand-charge-at-a-small-plant-load-forecasts-battery-peak-shaving-and-power-factor-correction-compared"
plt.rcParams["text.parse_math"] = False
R = json.load(open(os.path.join(HERE, "..", "proc", "models", "peakshave", "results_V2.json")))
INK2 = "#4A5568"
ANN = 12 / R["test_months"]                                   # annualise the 10 test months

# ---------- Figure 1: the highest-load day ----------
ex = R["example_day"]; h = np.arange(96) / 4
fig, ax = plt.subplots(figsize=(10.0, 4.6))
ax.step(h, ex["load"], where="post", color=GREY, lw=1.6, label="Actual load")
ax.plot(h, ex["gbm"], color=BLUE, lw=2.0, label="Day-ahead forecast (gradient boosting)")
ax.plot(h, ex["q90"], color=BLUE, lw=1.4, ls="--", label="Day-ahead 90th-percentile forecast")
ax.step(h, ex["grid_gbm100"], where="post", color=ORANGE, lw=2.0, label="Grid demand with a 100 kWh battery")
ax.set_xlabel(f"Hour of the day ({ex['date']})"); ax.set_ylabel("Demand (kW, 15-minute average)"); ax.grid(False)
ax.set_xlim(0, 24); ax.set_xticks(range(0, 25, 3)); ax.set_ylim(0, None)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.6, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.13, 1, 1)); save(fig, SLUG, "fig1-highest-load-day")

# ---------- Figure 2: demand-charge saving against battery size, with the battery's annual cost ----------
S = R["sizes"]; res = R["results"]
pol = [("RATCHET", "No forecast (running monthly peak)", GREY, "-"), ("FC-PROFILE", "Weekday profile forecast", GREEN_D, "--"),
       ("FC-MAX4", "Four-week maximum forecast", "#8E6CCF", "-."), ("FC-GBM", "Gradient-boosting forecast", BLUE, "-"),
       ("FC-GBM-Q90", "90th-percentile forecast", BRIGHT, "--"), ("OPTIMAL", "Perfect foresight", ORANGE, "-")]
fig, ax = plt.subplots(figsize=(10.0, 5.0))
for k, lab, c, ls in pol:
    ax.plot(S, [res[f"{k}|{E}"]["demand_saving"] * ANN / 1000 for E in S], color=c, ls=ls, lw=2.4 if k == "OPTIMAL" else 1.9, marker="o", ms=4, label=lab)
ax.plot(S, [res[f"OPTIMAL|{E}"]["annual_cost"] * ANN / 1000 for E in S], color="#B23A48", lw=2.0, ls=":", label="Battery's annual cost (capital and upkeep)")
ax.set_xlabel("Battery energy (kWh; power in kW equal to energy)"); ax.set_ylabel("Thousand dollars per year"); ax.grid(False)
ax.set_xlim(0, 410); ax.set_ylim(0, None)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.15, 1, 1)); save(fig, SLUG, "fig2-saving-against-size")

# ---------- Figure 3: share of the perfect-foresight saving, fast and slow battery ----------
sens = R["sensitivity_c05"]
fig, axs = plt.subplots(1, 2, figsize=(10.0, 4.4), sharey=True)
bt = R["bootstrap"]
axs[0].fill_between(S, [bt[f"RATCHET|{E}"][0] for E in S], [bt[f"RATCHET|{E}"][1] for E in S], color=GREY, alpha=0.18, lw=0)
for k, lab, c, ls in pol[:-1]:
    axs[0].plot(S, [res[f"{k}|{E}"]["demand_saving"] / res[f"OPTIMAL|{E}"]["demand_saving"] for E in S], color=c, ls=ls, lw=1.9, marker="o", ms=4, label=lab)
for k, lab, c, ls in (pol[0], pol[4]):
    axs[1].plot(S, [sens[f"{k}|{E}"]["demand_saving"] / sens[f"OPTIMAL|{E}"]["demand_saving"] for E in S], color=c, ls=ls, lw=1.9, marker="o", ms=4)
axs[0].set_title("Power equal to energy (1 hour)", fontsize=10.2); axs[1].set_title("Power half the energy (2 hours)", fontsize=10.2)
for a in axs:
    a.axhline(1, color=INK2, lw=0.9, ls=":"); a.set_xlabel("Battery energy (kWh)"); a.grid(False); a.set_xlim(0, 410); a.set_ylim(0, 1.08)
axs[0].set_ylabel("Share of the perfect-foresight saving")
fig.legend(*axs[0].get_legend_handles_labels(), fontsize=8.4, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.14, 1, 1)); save(fig, SLUG, "fig3-share-of-perfect-foresight")
print("figures written")
