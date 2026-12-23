"""Figures of Vol. 106, Issue 53 (how many options, B6). Reads models/variety/results_V2.json.
V1 (Dec 22 2026): first version. V2 (Dec 22 2026): every input halved and doubled; middle firm beside the mean."""
import json, os, numpy as np
from style import *
plt.rcParams["axes.axisbelow"] = True
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, "..", "proc", "models", "variety", "results_V2.json"))); SLUG = "how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell"
P = np.array(R["cases"]["Base case"]["path"]); n = P[:, 0]
# ---------- Figure 1: profit and costs against number of variants
fig, ax = plt.subplots(1, 2, figsize=(9.4, 4.1), gridspec_kw=dict(wspace=.24)); ax[0].plot(n, P[:, 2] / 1000, color=GREY, ls="--", label="Margin before variety costs"); ax[0].plot(n, P[:, 1] / 1000, color=NAVY, label="Result after variety costs"); b = np.argmax(P[:, 1]); ax[0].scatter([n[b]], [P[b, 1] / 1000], color=ORANGE, zorder=4, s=50); ax[0].annotate(f"best: {n[b]:.0f} variants", (n[b], P[b, 1] / 1000), (0, -22), textcoords="offset points", ha="center", color=ORANGE)
ax[0].set_ylim(0, None); ax[0].set_xlabel("Variants offered"); ax[0].set_ylabel("C$ thousand a year"); ax[0].legend(loc="lower right")
ax[1].stackplot(n, *[P[:, k] / 1000 for k in (4, 3, 5, 6)], colors=[BLUE, BRIGHT, GREEN_D, ORANGE], labels=["Stock", "Changeovers", "Upkeep of variants", "Order errors"], alpha=.85); ax[1].set_xlabel("Variants offered"); ax[1].set_ylabel("Cost of variety, C$ thousand a year"); ax[1].legend(loc="upper left"); save(fig, SLUG, "fig1-profit-and-variants")
# ---------- Figure 2: what moves the best number
m = lambda k: np.mean(R["cases"][k]["n"]); b0 = m("Base case"); N2 = dict(margin="Margin per unit", skew="Concentration of tastes", quotes="Quotes a year", upkeep="Upkeep per variant", error="Cost of order errors", setup_h="Changeover time", lead="Replenishment time", picky="How particular customers are"); K = sorted(N2, key=lambda k: abs(m(k + " x2") - m(k + " x0.5"))); fig, ax = plt.subplots(figsize=(8.8, 4.2))
for i, k in enumerate(K):
    a, b = m(k + " x0.5"), m(k + " x2"); ax.plot([a, b], [i, i], color=LIGHT, lw=6, solid_capstyle="round", zorder=1)
    for v, c, o in ((a, ORANGE, b), (b, BLUE, a)):
        ax.scatter([v], [i], color=c, s=60, zorder=3)
        if abs(a - b) > 1.5 or v == max(a, b): ax.text(v + (1. if v >= o else -1.), i, f"{v:.0f}", va="center", ha="left" if v >= o else "right", color=NAVY)
ax.scatter([], [], color=ORANGE, s=60, label="Halved"); ax.scatter([], [], color=BLUE, s=60, label="Doubled"); ax.axvline(b0, color=NAVY, lw=1.2, zorder=0); ax.text(b0 + .3, len(K) - .45, f"base case: {b0:.0f}", color=NAVY, fontsize=9.5); ax.set_yticks(range(len(K)), [N2[k] for k in K]); ax.set_xlabel("Best number of variants, out of 60 (mean of 40 firms)"); ax.set_xlim(8, 48); ax.set_ylim(-.6, len(K) - .1); ax.grid(axis="y", visible=False); ax.legend(loc="lower right"); save(fig, SLUG, "fig2-what-moves-the-best-number")
# ---------- Figure 3: how close each way of choosing comes
F = R["firms"]; W = ["Choice model, one segment", "Choice model, five segments", "Distance model + search", "Own costs, half switch", "Own costs, counted switching", "Top 80% of sales", "Own costs, no switching", "One switching rate + search", "Average cost per unit", "Keep everything"][::-1]
L = {k: np.array([(f["best"] - f["rules"]["1000"][k][0]) / f["best"] for f in F]) * 100 for k in W}; fig, ax = plt.subplots(figsize=(8.8, 4.6)); y = np.arange(len(W))
for j, (g, c, lab) in enumerate(((np.median, NAVY, "Middle firm"), (np.mean, BRIGHT, "Mean"))):
    v = [g(L[k]) for k in W]; ax.barh(y + (.5 - j) * .38, v, .36, color=c, label=lab)
    for a, b in zip(y, v): ax.text(b + .4, a + (.5 - j) * .38, f"{b:.1f}", va="center", fontsize=8.5, color=NAVY)
ax.set_yticks(y, W); ax.set_xlabel("Yearly result lost against the best range, %"); ax.set_xlim(0, 38); ax.grid(axis="y", visible=False); ax.legend(loc="upper right"); save(fig, SLUG, "fig3-how-close-each-rule-comes")
