"""Figures for Vol. 106, Issue 42 (provisional number): Predictive maintenance when failures are rare (paper A2). V2.
Data: content/journal/proc/models/pdm/results_V2.json (written by pdm_V2.py) and, for Figure 2, the NASA C-MAPSS FD001 file.
Usage: python3 pdm_figs.py DATA_DIR
Changelog
  V1 (Dec 14 2026): first issue.
  V2 (Dec 14 2026): figures renumbered in order of appearance (cost chart is Figure 1, one machine is Figure 2); results and
      label-free alarm from pdm_V2; Figure 3 x-axis names machine histories run to failure; Figure 4 left shows the saving
      against the fixed interval, right adds the label-free alarm."""
import json, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from style import *
import style
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost"
plt.rcParams["text.parse_math"] = False
M = os.path.join(HERE, "..", "proc", "models", "pdm"); sys.path.insert(0, M)
import pdm_V2 as pdm
RES = json.load(open(os.path.join(M, "results_V2.json")))
DD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(M, "data")
INK2 = "#4A5568"
COL = {"RTF": GREY, "FIXED": ORANGE, "HI-0": "#9AA8BA", "HI": GREEN_D, "RUL": BLUE}
NAME = {"RTF": "Run to failure", "FIXED": "Fixed interval", "HI-0": "Health alarm,\nno failures used",
        "HI": "Health alarm,\ntuned on failures", "RUL": "Remaining-life\nmodel"}

# ---------- Figure 2: what the two condition signals look like on one machine ----------
F = pdm.features(pdm.load(os.path.join(DD, "train_FD001.txt")))
units = np.array(sorted(F)); rng = np.random.default_rng(pdm.SEED)
test = rng.permutation(units)[:20]; train = np.array([u for u in units if u not in set(test)])
act, lives, prm = pdm.policies(F, train, test, pdm.RATIO0, pdm.LEAD, pdm.SEED)
h = pdm.hi_fit(F, train); m = pdm.rul_model(F, train, pdm.SEED)
u = int(test[np.argsort(lives)[len(lives) // 2]])   # a machine of median life in the held-out set
k = list(test).index(u)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.8, 6.0), sharex=True)
t = F[u]["age"]; L = F[u]["life"]
s = pdm.hi_score(F, u, h)
a1.plot(t, s, color=GREEN_D, lw=1.6)
a1.axhline(prm["hi_thr"], color=GREEN_D, ls="--", lw=1.1); a1.axhline(prm["hi_thr0"], color="#8A97A8", ls=":", lw=1.2)
a1.text(4, prm["hi_thr"] + 2, "Alarm level tuned on recorded failures", color=GREEN_D, fontsize=8.6)
a1.text(4, prm["hi_thr0"] + 2, "Alarm level from healthy data only (99.5th percentile)", color=INK2, fontsize=8.6)
a1.set_ylabel("Health indicator\n(distance from own baseline)")
p = pdm.rul_pred(F, u, m); true = np.minimum(L - t, pdm.CAP)
a2.plot(t, true, color=GREY, lw=1.3, ls="--", label="True remaining life (capped at 125)")
a2.plot(t, p, color=BLUE, lw=1.6, label="Model's estimate")
a2.axhline(prm["rul_h"], color=BLUE, ls=":", lw=1.1)
a2.text(4, prm["rul_h"] + 3, f"Act when the estimate falls to {prm['rul_h']:.0f} cycles", color=BLUE, fontsize=8.6)
a2.set_ylabel("Remaining life (cycles)"); a2.set_xlabel("Machine age (operating cycles)")
a2.legend(loc="upper right", fontsize=8.6)
for ax in (a1, a2):
    ax.axvline(L, color=NAVY, lw=1.4)
    ax.grid(False)
    for nm, x in (("FIXED", act["FIXED"][k]), ("HI-0", act["HI-0"][k]), ("HI", act["HI"][k]), ("RUL", act["RUL"][k])):
        if np.isfinite(x) and x < L: ax.axvline(x, color=COL[nm] if nm != "HI-0" else "#8A97A8", lw=1.0, alpha=0.9)
a1.text(L - 2, a1.get_ylim()[1] * 0.92, "Failure", ha="right", color=NAVY, fontsize=8.8, fontweight="600")
ymax = a1.get_ylim()[1]
for nm, x, lab in (("FIXED", act["FIXED"][k], "Fixed overhaul"), ("HI-0", act["HI-0"][k], "Untuned alarm"),
                   ("HI", act["HI"][k], "Tuned alarm"), ("RUL", act["RUL"][k], "Model acts")):
    if np.isfinite(x) and x < L:
        a1.text(x + (-1.5 if nm == "HI" else 1.5), ymax * (0.80 if nm in ("FIXED", "HI") else 0.66), lab, rotation=90, va="top",
                ha="right" if nm == "HI" else "left", fontsize=8.0,
                color=COL[nm] if nm != "HI-0" else INK2)
fig.tight_layout()
save(fig, SLUG, "fig2-one-machine")
# fleet-wide timing of the label-free alarm (same 5-fold split as the main comparison), as a share of each machine's life
_fr = []; _rng = np.random.default_rng(pdm.SEED)
for _fold in pdm.kfold(units, 5, _rng):
    _tr = np.array([x for x in units if x not in set(_fold)])
    _a, _l, _ = pdm.policies(F, _tr, _fold, pdm.RATIO0, pdm.LEAD, pdm.SEED, with_rul=False, healthy_units=_tr)
    _fr += list(np.minimum(_a["HI-0"], _l) / _l)
FIG1 = dict(unit=u, life=int(L), fixed=float(act["FIXED"][k]), hi0=float(act["HI-0"][k]), hi=float(act["HI"][k]), rul=float(act["RUL"][k]),
            hi0_median_frac=float(np.median(_fr)))
json.dump(FIG1, open(os.path.join(M, "fig2_example_V2.json"), "w"))

# ---------- Figure 1: cost of each policy, FD001 and FD003 ----------
POL = ["RTF", "FIXED", "HI-0", "HI", "RUL"]
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.6), sharey=True)
for ax, ds, ttl in zip(axs, ("FD001", "FD003"), ("FD001: one fault mode", "FD003: two fault modes")):
    r = RES[ds]["main"]; ax.grid(False)
    ys = [r[p_]["rate"] for p_ in POL]
    bars = ax.bar(range(len(POL)), ys, color=[COL[p_] for p_ in POL], width=0.66)
    for i, p_ in enumerate(POL):
        ax.text(i, ys[i] + 0.3, f"{ys[i]:.1f}", ha="center", va="bottom", fontsize=9.6, color=NAVY, fontweight="600")
        if p_ != "RTF":
            ax.text(i, ys[i] + 1.7, f"{100 * r[p_]['prevented']:.0f}% prevented\n{r[p_]['unused_mean']:.0f} cycles unused",
                    ha="center", va="bottom", fontsize=7.2, color=INK2, linespacing=1.15)
    ax.set_xticks(range(len(POL))); ax.set_xticklabels([NAME[p_] for p_ in POL], fontsize=8.0)
    ax.set_ylim(0, 27)
    ax.set_title(ttl, fontsize=10.2)
axs[0].set_ylabel("Cost per 1,000 operating cycles\n(planned job = 1, failure = 5)")
fig.tight_layout()
save(fig, SLUG, "fig1-cost-by-policy")

# ---------- Figure 3: how many recorded failures are needed ----------
DQ = RES["FD001"]["data_quantity"]; ns = sorted(int(n) for n in DQ)
fig, ax = plt.subplots(figsize=(8.8, 4.8)); ax.grid(False)
for p_ in ("FIXED", "HI", "RUL"):
    mu = [DQ[str(n)][p_]["mean"] for n in ns]; lo = [DQ[str(n)][p_]["p10"] for n in ns]; hi = [DQ[str(n)][p_]["p90"] for n in ns]
    ax.fill_between(ns, lo, hi, color=COL[p_], alpha=0.14, lw=0)
    ax.plot(ns, mu, color=COL[p_], lw=2.0, marker="o", ms=5, label=NAME[p_].replace("\n", " "))
rtf = DQ[str(ns[0])]["RTF"]["mean"]; h0 = np.mean([DQ[str(n)]["HI-0"]["mean"] for n in ns])
ax.axhline(rtf, color=GREY, ls="--", lw=1.2); ax.text(ns[-1], rtf - 0.6, "Run to failure", ha="right", va="top", fontsize=8.6, color=INK2)
ax.set_xscale("log"); ax.set_xticks(ns); ax.set_xticklabels([str(n) for n in ns]); ax.minorticks_off()
ax.set_xlabel("Machine histories run to failure, with condition data, used to set up the policy (log scale)")
ax.set_ylabel("Cost per 1,000 operating cycles")
ax.set_ylim(0, rtf + 2)
ax.legend(loc="upper right", fontsize=8.8, bbox_to_anchor=(1.0, 0.82))
fig.text(0.99, -0.01, "Lines: mean of the runs; bands: 10th to 90th percentile across training sets", ha="right", fontsize=8.0, color=INK2)
fig.tight_layout()
save(fig, SLUG, "fig3-failures-needed")

# ---------- Figure 4: cost ratio and lead time ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
RS = RES["FD001"]["ratio_sweep"]; rs = sorted(int(x) for x in RS)
for p_ in ("HI", "RUL"):
    a1.plot(rs, [100 * (1 - RS[str(r_)][p_] / RS[str(r_)]["FIXED"]) for r_ in rs], color=COL[p_], marker="o", lw=2, label=NAME[p_].replace("\n", " "))
a1.axhline(0, color=ORANGE, lw=1.2, ls="--"); a1.text(rs[0], 1.2, "Fixed interval (zero line)", color=ORANGE, fontsize=8.4)
a1.set_xscale("log"); a1.set_xticks(rs); a1.set_xticklabels([str(r_) for r_ in rs]); a1.minorticks_off()
a1.set_xlabel("Cost of a failure / cost of a planned job"); a1.set_ylabel("Saving against the fixed interval (%)")
a1.set_title("Saving against the fixed interval stays roughly flat", fontsize=10); a1.grid(False); a1.set_ylim(-3, 50); a1.legend(fontsize=8.4, loc="lower right", bbox_to_anchor=(1.0, 0.12))
LS = RES["FD001"]["lead_sweep"]; ls_ = sorted(int(x) for x in LS)
for p_ in ("HI-0", "FIXED", "HI", "RUL"):
    a2.plot(ls_, [LS[str(l_)][p_] for l_ in ls_], color=COL[p_], marker="o", lw=2, label=NAME[p_].replace("\n", " "))
a2.set_xlabel("Lead time from alarm to maintenance (cycles)"); a2.set_ylabel("Cost per 1,000 operating cycles")
a2.set_title("Lead time costs little on these data", fontsize=10); a2.grid(False); a2.set_ylim(0, None)
a2.legend(fontsize=7.8, loc="lower left")
fig.tight_layout()
save(fig, SLUG, "fig4-cost-ratio-and-lead-time")
print("figures written", FIG1)
