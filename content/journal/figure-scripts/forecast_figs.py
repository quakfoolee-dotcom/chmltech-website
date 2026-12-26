"""Figures of Vol. 106, Issue 50 (forecasting, B1). Reads models/forecast/score_V2.json and curve_V2.json.
V1 (Dec 22 2026): first version. V2 (Dec 22 2026): corrected gradient boosting forecasts; slow smoothing added.
V3 (Dec 23 2026): short-history runs from curve_V3.json."""
import json, os, numpy as np
from style import *
plt.rcParams["axes.axisbelow"] = True
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(H, "..", "proc", "models", "forecast"); R = json.load(open(os.path.join(M, "score_V2.json"))); C = json.load(open(os.path.join(M, "curve_V3.json")))["main"]
SLUG = "do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products"
NM = dict(snaive="Same week last year", naive="Last week", sba="Croston (SBA)", ma13="13-week average", tsb="TSB", ma4="4-week average", ses10="Slow smoothing", sess="Smoothing + season", ses="Exponential smoothing", lgb="Gradient boosting", c2="Pretrained (Chronos-2)", combo="Average of three")
# ---------- Figure 1: error and bias of every method
K = sorted(NM, key=lambda k: -R["all"][k]["wape4"]); fig, ax = plt.subplots(1, 2, figsize=(9.2, 4.3), sharey=True, gridspec_kw=dict(width_ratios=[1.9, 1], wspace=.06)); y = np.arange(len(K))
col = [ORANGE if k in ("lgb", "c2", "combo") else BLUE for k in K]; v = [100 * R["all"][k]["wape4"] for k in K]; ax[0].barh(y, v, color=col, height=.66)
for a, b in zip(y, v): ax[0].text(b + .5, a, f"{b:.1f}", va="center", color=NAVY, fontsize=9.5)
ax[0].set_yticks(y, [NM[k] for k in K]); ax[0].set_xlabel("Error of the four-week total, % of sales"); ax[0].set_xlim(0, max(v) * 1.13); ax[0].grid(axis="y", visible=False)
b = [100 * R["all"][k]["bias"] for k in K]; ax[1].axvline(0, color=NAVY, lw=1); ax[1].scatter(b, y, color=col, s=42, zorder=3); ax[1].set_xlabel("Bias, % of sales"); m = max(4, max(map(abs, b)) * 1.25); ax[1].set_xlim(-m, m); ax[1].grid(axis="y", visible=False)
ax[0].scatter([], [], marker="s", color=BLUE, label="Simple methods"); ax[0].scatter([], [], marker="s", color=ORANGE, label="Using machine learning"); fig.legend(*ax[0].get_legend_handles_labels(), loc="upper center", ncol=2, bbox_to_anchor=(.5, 1.0)); save(fig, SLUG, "fig1-error-and-bias")
# ---------- Figure 2: by demand pattern
cl = ["Smooth", "Erratic", "Intermittent", "Lumpy"]; ks = ["ma13", "ses", "lgb", "c2", "combo"]; co = [GREY, BLUE, GREEN_D, ORANGE, NAVY]; fig, ax = plt.subplots(figsize=(8.8, 3.9)); x = np.arange(4)
for j, k in enumerate(ks): ax.bar(x + (j - 2) * .16, [100 * R["class"][c][k] for c in cl], .15, color=co[j], label=NM[k])
ax.set_xticks(x, [f"{c}\n{R['class'][c]['n']:,} products\n{100 * R['class'][c]['sales']:.0f}% of units" for c in cl]); ax.set_ylabel("Error of the four-week total, % of sales"); ax.grid(axis="x", visible=False); ax.legend(ncol=3, loc="upper left"); ax.set_ylim(0, 100 * max(R["class"][c][k] for c in cl for k in ks) * 1.3); save(fig, SLUG, "fig2-by-demand-pattern")
# ---------- Figure 3: how much data the machine learning model needs
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.8), sharey=True, gridspec_kw=dict(width_ratios=[1.7, 1], wspace=.08)); rel = lambda r: 100 * (r["lgb"] / r["ses"] - 1)
a = [r for r in C if r["years"] == 9]; ax[0].axhline(0, color=NAVY, lw=1.2); ax[0].scatter([r["n"] for r in a], [rel(r) for r in a], color=BLUE, s=22, alpha=.55); tg = lambda r: r["n"] if r["n"] <= 1000 else 2600; g = [50, 100, 300, 1000, 2600]; ax[0].plot([np.mean([r["n"] for r in a if tg(r) == t]) for t in g], [np.median([rel(r) for r in a if tg(r) == t]) for t in g], color=ORANGE, marker="o", label="Median")
ax[0].set_xscale("log"); ax[0].set_xticks([50, 100, 300, 1000, 2600], ["50", "100", "300", "1,000", "2,600"]); ax[0].minorticks_off(); ax[0].set_xlabel("Products the model learns from (about four years)"); ax[0].set_ylabel("Error against exponential smoothing, %"); ax[0].legend(loc="upper right")
yr = [(1, "1"), (2, "2"), (9, "About 4")]; q = [[rel(r) for r in C if r["n"] == 1000 and r["years"] == n] for n, _ in yr]; ax[1].axhline(0, color=NAVY, lw=1.2)
for i, v in enumerate(q): ax[1].scatter([i] * len(v), v, color=BLUE, s=22, alpha=.7); ax[1].plot([i - .2, i + .2], [np.median(v)] * 2, color=ORANGE, lw=2.6)
ax[1].set_xticks(range(3), [b for _, b in yr]); ax[1].set_xlabel("Years of history (1,000 products)"); ax[1].set_xlim(-.5, 2.5); save(fig, SLUG, "fig3-how-much-data")
