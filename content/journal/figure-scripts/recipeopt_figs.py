"""Figures for Vol. 106, Issue 46 (provisional number): Bayesian optimization vs design of experiments (paper A5). V3.
Data: content/journal/proc/models/recipeopt/results_V3.json (written by recipeopt_V3.py); Figure 1 re-runs the reactor model.
Usage: python3 recipeopt_figs.py
Changelog
  V1 (Dec 19 2026): first issue.
  V2 (Dec 19 2026): model V2 (interlock, thermal check, cooling-use limit, three campaigns per plant); Figure 1 shows the
      cooling-check boundary and the trip region; Figures 2-4 redrawn for the V2 methods.
  V3 (Dec 19 2026): model V3; Figure 1 adds the 90% limit at the current feed concentration (the current recipe lies well
      inside it); Figures 2-3 add sequential designs with a cooling model and Bayesian optimization with the 90% rule;
      Figure 3 labels end values; Figure 4 compares the start and the use of the cooling reading."""
import json, os, sys
import numpy as np
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit"
plt.rcParams["text.parse_math"] = False
M = os.path.join(HERE, "..", "proc", "models", "recipeopt"); sys.path.insert(0, M)
sys.argv = sys.argv[:1]
import recipeopt_V3 as ro
R = json.load(open(os.path.join(M, "results_V3.json")))
INK2 = "#4A5568"
COL = {"OFAT": ORANGE, "RANDOM": GREY, "BO": BRIGHT, "BO-S": NAVY, "DOE-frac": GREEN_D, "DOE-ccd": GREEN_D, "DOE-box": "#7FB069"}
COL.update({"DOE-seq": GREEN_D, "DOE-seq-C": "#2A9D8F", "BO-R": "#8E6CCF", "BO-S-LHS": NAVY})
LAB = {"OFAT": "One factor at a time", "RANDOM": "Random (Latin hypercube)", "BO": "Bayesian optimization",
       "BO-S": "Bayesian optimization with safety model", "DOE-seq": "Sequential designed experiments",
       "DOE-ccd": "Central composite, full ranges (30 batches)", "DOE-box": "Central composite, cautious box (30 batches)",
       "DOE-seq-C": "Sequential designs with cooling model", "BO-R": "Bayesian optimization with 90% rule",
       "BO-S-LHS": "With safety model, started over full range"}

# ---------- Figure 1: the landscape on a typical plant ----------
plant = np.array([1.0, 1.0])
xo, vo = ro.optimum(plant, np.random.default_rng(1))
nT, nC = 46, 46
Ts = np.linspace(ro.LO[0], ro.HI[0], nT); Cs = np.linspace(ro.LO[1], ro.HI[1], nC)
G = np.array([[t, c, xo[2], xo[3]] for c in Cs for t in Ts])
v, pu = ro.value(G, plant, ro.EVAL_E[:32]); v = v.reshape(nC, nT); pu = pu.reshape(nC, nT)
chk = ro.passes_check(G, plant).reshape(nC, nT)
Gc = G.copy(); Gc[:, 2] = ro.CURRENT[2]; chk_c = ro.passes_check(Gc, plant).reshape(nC, nT)
fig, ax = plt.subplots(figsize=(8.6, 5.4))
vv = np.where(pu > 0.0, np.nan, v)
ax.contour(Ts, Cs, chk.astype(float), levels=[0.5], colors=[GREEN_D], linewidths=1.6, linestyles="--")
ax.contour(Ts, Cs, chk_c.astype(float), levels=[0.5], colors=["#1A202C"], linewidths=2.2, linestyles=":")
lv = np.arange(np.floor(np.nanmin(vv) / 5) * 5, np.nanmax(vv) + 5, 5)
cf = ax.contourf(Ts, Cs, vv, levels=lv, cmap="Blues")
ax.contourf(Ts, Cs, (pu > 0).astype(float), levels=[0.5, 1.5], colors="none", hatches=["////"])
ax.contour(Ts, Cs, (pu > 0).astype(float), levels=[0.5], colors=[ORANGE], linewidths=1.8)
ax.plot(*ro.CURRENT[:2], "o", ms=9, color="white", mec=INK2, mew=1.6); ax.annotate("Current recipe\n(its own feed 2.5)", ro.CURRENT[:2], xytext=(-40, -30), textcoords="offset points", fontsize=8.8, color=INK2,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
ax.plot(*xo[:2], "*", ms=15, color=ORANGE, mec="white", mew=1.0); ax.annotate("Best recipe", xo[:2], xytext=(-78, -4), textcoords="offset points", fontsize=8.8, color=ORANGE,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
ax.text(372, 2.8, "Trip region: some batches\nexceed setpoint + 10 K\ndashed: 90% cooling limit at feed 4.0\ndotted: 90% limit at current feed 2.5", ha="right", va="top", fontsize=8.6, color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.85))
cb = fig.colorbar(cf, ax=ax); cb.set_label("Expected profit ($ per reactor hour)")
ax.set_xlabel(ro.NAMES[0]); ax.set_ylabel(ro.NAMES[1]); ax.grid(False)
ax.set_title(f"Profit map at initial A {xo[2]:.1f} kmol/m3 and batch time {xo[3]:.1f} h (the best recipe's values)", fontsize=9.4, color=INK2)
fig.tight_layout(); save(fig, SLUG, "fig1-landscape")

# ---------- Figure 2: how close each method gets ----------
Mt = R["methods"]; ck = R["check"]
fig, ax = plt.subplots(figsize=(10.0, 5.0))
STY = {"DOE-seq": "--", "DOE-seq-C": "--", "BO-R": "-."}
for k in ("RANDOM", "OFAT", "DOE-seq", "DOE-seq-C", "BO", "BO-R", "BO-S"):
    mu = np.array([Mt[k]["median"][str(n)] for n in ck]); lo = np.array([Mt[k]["p25"][str(n)] for n in ck]); hi = np.array([Mt[k]["p75"][str(n)] for n in ck])
    if k == "BO-S": ax.fill_between(ck, lo, hi, color=COL[k], alpha=0.12, lw=0)
    ax.plot(ck, mu, color=COL[k], lw=2.4 if k == "BO-S" else 1.8, marker="o", ms=4, label=LAB[k], ls=STY.get(k, "-"))
for k, mk in (("DOE-ccd", "D"), ("DOE-box", "^")):
    ax.plot([30], [Mt[k]["median"]["30"]], mk, ms=9, color=COL[k], mec="white", label=LAB[k])
ax.axhline(0, color=INK2, lw=0.9); ax.axhline(1, color=INK2, lw=0.9, ls=":")
ax.text(40, 1.02, "Best recipe", ha="right", va="bottom", fontsize=8.4, color=INK2); ax.text(40, 0.02, "Current recipe", ha="right", va="bottom", fontsize=8.4, color=INK2)
ax.set_xlabel("Trial batches run"); ax.set_ylabel("Share of the possible gain captured (median)"); ax.grid(False); ax.set_xlim(4, 41); ax.set_ylim(-0.05, 1.1)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.2, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.14, 1, 1)); save(fig, SLUG, "fig2-batches-needed")

# ---------- Figure 3: tripped batches ----------
nb = np.arange(1, R["budget"] + 1)
fig, ax = plt.subplots(figsize=(10.0, 4.6))
for k in ("RANDOM", "BO", "BO-R", "DOE-seq-C", "DOE-seq", "BO-S", "OFAT"):
    y = Mt[k]["trips_cum_mean"][:40]
    ax.plot(nb, y, color=COL[k], lw=2.8 if k == "OFAT" else (2.4 if k == "BO-S" else 1.8), label=LAB[k], ls=STY.get(k, "-"))
ends = sorted(((Mt[k]["trips_cum_mean"][39], k) for k in ("RANDOM", "BO", "BO-R", "DOE-seq-C", "DOE-seq", "BO-S", "OFAT")))
yl = []
for yv, k in ends:
    yt = max(yv, yl[-1] + 0.55) if yl else yv; yl.append(yt)
    ax.text(40.6, yt, f"{yv:.1f}", fontsize=8.2, color=COL[k], va="center")
for k, mk in (("DOE-ccd", "D"), ("DOE-box", "^")):
    ax.plot([30], [Mt[k]["trips_mean"]], mk, ms=9, color=COL[k], mec="white", label=LAB[k])
ax.set_xlabel("Trial batches run"); ax.set_ylabel("Tripped batches so far (mean)"); ax.grid(False); ax.set_xlim(1, 42.5); ax.set_ylim(0, None)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.2, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.16, 1, 1)); save(fig, SLUG, "fig3-tripped-batches")

# ---------- Figure 4: the effect of where the search starts ----------
fig, ax = plt.subplots(figsize=(10.0, 4.6))
for k, ls in (("BO", "-"), ("BO-R", "-."), ("BO-S", "-"), ("BO-S-LHS", ":")):
    ax.plot(ck, [Mt[k]["median"][str(n)] for n in ck], color=COL[k], lw=2.2, ls=ls, marker="o", ms=4, label=LAB[k] + (" (near current recipe)" if "LHS" not in k else ""))
ax.axhline(0, color=INK2, lw=0.9); ax.axhline(1, color=INK2, lw=0.9, ls=":")
ax.set_xlabel("Trial batches run"); ax.set_ylabel("Share of the possible gain captured (median)"); ax.grid(False); ax.set_xlim(4, 41); ax.set_ylim(-0.05, 1.1)
fig.legend(*ax.get_legend_handles_labels(), fontsize=8.2, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.16, 1, 1)); save(fig, SLUG, "fig4-start-and-safety-model")
print("figures written")
