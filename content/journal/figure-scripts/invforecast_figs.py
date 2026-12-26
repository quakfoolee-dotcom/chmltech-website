"""Figures of Vol. 106, Issue 51 (what a better forecast is worth, B2). Reads models/invforecast/results_V3.json.
V1 (Dec 22 2026): first version. V2 (Dec 22 2026): both forecasts under both rules. V3 (Dec 26 2026): AI average under weeks of cover, 95% ranges."""
import json, os, numpy as np
from style import *
plt.rcParams["axes.axisbelow"] = True
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, "..", "proc", "models", "invforecast", "results_V3.json")))
SLUG = "what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales"
# ---------- Figure 1: stock against fill rate
fig, ax = plt.subplots(figsize=(8.6, 4.3))
for k, lab, c, ls in (("ma13|cover|L2", "13-week average, weeks of cover", GREY, "--"), ("ses|cover|L2", "Exponential smoothing, weeks of cover", BLUE, "--"), ("ma13|err|L2", "13-week average, error-based safety stock", NAVY, "-"), ("ses|err|L2", "Exponential smoothing", BLUE, "-"), ("lgb|err|L2", "Gradient boosting", GREEN_D, "-"), ("c2|err|L2", "Pretrained (Chronos-2)", BRIGHT, "-"), ("combo|err|L2", "Average of three", ORANGE, "-")):
    a = np.array(R[k]["curve"]); m = (a[:, 1] > .9) & (a[:, 1] < .993); ax.plot(100 * a[m, 1], a[m, 0] / 1000, color=c, ls=ls, label=lab)
ax.set_xlabel("Share of demand filled from the shelf, %"); ax.set_ylabel("Average stock, US$ thousand"); ax.set_xlim(90, 99.3); ax.set_ylim(0, None); ax.legend(loc="upper left"); save(fig, SLUG, "fig1-stock-against-service")
# ---------- Figure 2: cost against accuracy
fig, ax = plt.subplots(figsize=(8.6, 4.2)); b = R["blend"]; x = [100 * v["wape"] for v in b.values()]; y = [v["best"]["cost"] / 1000 for v in b.values()]; ax.plot(x, y, color=BLUE, marker="o", ms=4, label="Smoothing forecast moved step by step towards the truth")
for k, lab, c, m in (("combo", "Average of three", ORANGE, "D"), ("c2", "Chronos-2", BRIGHT, "o"), ("lgb", "Gradient boosting", GREEN_D, "^"), ("ses", "Exponential smoothing", BLUE, "o"), ("ma13", "13-week average", NAVY, "o"), ("sba", "Croston (SBA)", GREY, "o"), ("ma13|cover", "13-week average, weeks of cover", GREY, "s"), ("ses|cover", "Exponential smoothing, weeks of cover", BLUE, "s")):
    v = R[(k if "|" in k else k + "|err") + "|L2"]; ax.scatter(100 * v["wape"], v["best"]["cost"] / 1000, color=c, marker=m, s=52, zorder=4, edgecolor="white", linewidth=.7, label=lab)
ax.set_xlabel("Forecast error over the three-week order cycle, % of sales"); ax.set_ylabel("Holding cost and lost margin, US$ thousand a year"); ax.set_xlim(0, 42); ax.set_ylim(0, 138); ax.legend(loc="upper left", fontsize=9, ncol=2); save(fig, SLUG, "fig2-cost-against-accuracy")
# ---------- Figure 3: what each change saves
c = lambda k: R[k]["best"]["cost"]; mc, sc, me, se = c("ma13|cover|L2"), c("ses|cover|L2"), c("ma13|err|L2"), c("ses|err|L2")
G = R["ranges"]; g = lambda a, b, base: [G[f"{a}|L2>{b}|L2"][q] * c(a + "|L2") / 1000 for q in (0, 1, 2)]
P = [("Rule: weeks of cover to error-based,\nwith the 13-week average", g("ma13|cover", "ma13|err", 0), ORANGE), ("Rule: weeks of cover to error-based,\nwith smoothing", g("ses|cover", "ses|err", 0), ORANGE), ("Forecast: 13-week average to smoothing,\nunder weeks of cover", g("ma13|cover", "ses|cover", 0), BLUE), ("Forecast: 13-week average to smoothing,\nunder the error-based rule", g("ma13|err", "ses|err", 0), BLUE), ("Smoothing to the average of three,\nunder weeks of cover", g("ses|cover", "combo|cover", 0), GREEN_D), ("Smoothing to the average of three,\nunder the error-based rule", g("ses|err", "combo|err", 0), GREEN_D), ("Smoothing to gradient boosting,\nunder the error-based rule", g("ses|err", "lgb|err", 0), GREEN_D), ("Smoothing to Chronos-2,\nunder the error-based rule", g("ses|err", "c2|err", 0), GREEN_D)][::-1]
fig, ax = plt.subplots(figsize=(8.8, 5.4)); v = [p[1][0] for p in P]; ax.barh(range(len(P)), v, color=[p[2] for p in P], height=.62); ax.axvline(0, color=NAVY, lw=1)
for i, p in enumerate(P): ax.plot(p[1][1:], [i, i], color=NAVY, lw=1.4); ax.text(p[1][2] + .4, i, f"{p[1][0]:.1f}", va="center", color=NAVY)
ax.set_yticks(range(len(P)), [p[0] for p in P]); ax.set_xlabel("Saving, US$ thousand a year"); ax.grid(axis="y", visible=False); ax.set_xlim(-1.2, 28); save(fig, SLUG, "fig3-what-each-change-saves")
