"""Figures of Vol. 106, Issue 60 (evidence on physical AI deployments). Reads models/evidence/cases.py. V1 (Dec 23 2026)."""
import os, sys, numpy as np
from schem import *
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "proc", "models", "evidence")); import cases as K
S = "who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments"
# ---- schematic: what each item is for
fig, a = canvas(10, 4.3)
for x, h, b in ((1, "Output an hour", "parts, totes or\ninspections done well"), (25, "Hours it runs", "out of the hours\nit is scheduled"), (49, "Human help", "minutes an hour spent\nclearing and helping")): box(a, x, 28, 21, 11.5, h, b); txt(a, x + 22.5, 33.7, "+", NAVY, 15) if x < 49 else arrow(a, (70.3, 33.7), (76.5, 33.7))
box(a, 77, 28, 21, 11.5, "Payback", "with price and wage,\ncan be worked out", fc=PALEG, ec=GREEN_D); head(a, 1, 41.3, "What a payback sum needs from the site", "left")
head(a, 1, 21.5, "Reasons to believe it", "left")
for i, (h, b) in enumerate((("Robots", "how many\nshared the work"), ("Work done", "in total, over\nthe period"), ("Success rate", "and what counts\nas success"), ("Attempts", "how many the\nrate rests on"), ("Comparison", "with the old way,\nor in money"))): box(a, 1 + i * 19.6, 7, 18, 12, h, b, fc="#F3F5F9", ec=GREY)
a.plot([1, 1, 97.4, 97.4], [5.6, 4.4, 4.4, 5.6], color=GREY, lw=1.2); txt(a, 49, 2.2, "each one makes the three numbers above easier to trust", INK, 9.5); save(fig, S, "s1-what-a-buyer-needs")
# ---- Figure: the matrix
D = sorted(K.D, key=lambda d: (d["set"], -d["score"], d["stage"], d["host"])); lab = ["Work\ndone", "Time", "Robots", "Output\nan hour", "Success\nrate", "Attempts", "Human\nhelp", "Gain"]
E = [d for d in D if d["set"] == "H" and not d["score"]]; WHO = f"{sum(d['who'] == 'user' for d in E)} users, {sum(d['who'] == 'supplier' for d in E)} suppliers"; D = [d for d in D if d not in E]; k0 = sum(d["set"] == "H" for d in D); D.insert(k0, dict(set="H", host=f"{len(E)} more humanoid deployments", robot="", who="", score=0, **{k: 0 for k in K.I}))
fig, a = plt.subplots(figsize=(5.4, 7.4)); y = 0; ys = []
for i, d in enumerate(D):
    if i and d["set"] != D[i - 1]["set"]: y += 1.9
    ys.append(y); y += 1
for d, y in zip(D, ys):
    a.axhspan(y - .5, y + .5, color="#F6F9FC" if d["score"] else "#FBF3EC", lw=0)
    for j, k in enumerate(K.I): a.scatter(j, y, s=62 if d[k] else 14, color=BLUE if d[k] else "#CBD5E1", zorder=3)
    a.text(-.75, y, d['host'] + (f"  ·  {d['robot']}" if d['robot'] else ''), ha="right", va="center", fontsize=8.6, color=INK); a.text(7.75, y, {"user": "user", "supplier": "supplier only", "independent": "press", "": WHO}[d["who"]], ha="left", va="center", fontsize=8.6, color=INK)
n = sum(d["set"] == "H" for d in D)
for y0, t in ((ys[0], "Humanoids: every pilot and commercial row of one tracker (21)"), (ys[n], "Other cases, found by search (20)")): a.text(-.75, y0 - 1.05, t, ha="right", va="center", color=NAVY, fontweight="600", fontsize=9.6)
a.text(7.75, ys[0] - 1.05, "Confirmed by", ha="left", va="center", color=NAVY, fontweight="600", fontsize=9)
a.set_ylim(ys[-1] + .6, ys[0] - 1.7); a.set_xlim(-.6, 7.6); a.set_xticks(range(8), lab, fontsize=8.4); a.xaxis.tick_top(); a.tick_params(length=0); a.set_yticks([]); a.grid(False); [s.set_visible(False) for s in a.spines.values()]; save(fig, S, "fig1-what-41-deployments-published")
# ---- Figure: what 96% could mean
fig, a = plt.subplots(figsize=(8.6, 3.9)); x = np.unique(np.round(np.logspace(1, 4, 200)).astype(int)); lo, hi = np.array([K.wilson(.96 * n, n) for n in x]).T * 100
a.fill_between(x, lo, hi, color="#BFD9EA", lw=0, label="95% interval"); a.axhline(96, color=NAVY, lw=2, label="Reported: 96%"); a.set_xscale("log"); a.set_xticks([10, 25, 100, 1000, 10000], ["10", "25", "100", "1,000", "10,000"]); a.minorticks_off(); a.set_ylim(60, 101); a.set_xlim(10, 10000)
l, h = [100 * v for v in K.wilson(24, 25)]; a.plot([25, 25], [l, h], color=ORANGE, lw=2.4); a.annotate(f"25 attempts: the true rate\ncould be {l:.0f}% to {h:.0f}%", (25, l), (40, 71), color="#B9561F", fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1)); a.set_xlabel("Number of attempts"); a.set_ylabel("Success rate, %"); a.legend(loc="lower right"); save(fig, S, "fig2-what-96-percent-could-mean")
