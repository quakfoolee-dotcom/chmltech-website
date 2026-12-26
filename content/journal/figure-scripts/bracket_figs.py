"""Figures of Vol. 106, Issue 54 (design with few simulations, B5). Reads models/bracket/results_V1.json and topo_V1.json; draws stress with fea.py.
V1 (Dec 22 2026): first version. V2 (Dec 26 2026): random steps with the thickness rule added to the second chart."""
import json, os, sys, numpy as np
from style import *
plt.rcParams["axes.axisbelow"] = True
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, Polygon
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(H, "..", "proc", "models", "bracket"); sys.path.insert(0, M); import fea, topo_V1 as tp
R = json.load(open(os.path.join(M, "results_V1.json"))); T = json.load(open(os.path.join(M, "topo_V1.json"))); m0 = min(a["y"][0] for a in R["ref"]); best = min(R["ref"], key=lambda a: a["y"][0])
SLUG = "designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads"
# ---------- Figure 1: three brackets and their stress
CM = LinearSegmentedColormap.from_list("s", ["#EAF2F9", "#7FB8DC", "#0B6FA4", "#E9B44C", "#C8442B"]); fig, ax = plt.subplots(1, 3, figsize=(10.2, 3.7), sharey=True, gridspec_kw=dict(wspace=.05))
def stress(a, m, t, pin, title):
    s, d, A, vm, X, u, B = fea.run(m, t, pin, field=True); v = np.zeros(m.p.shape[1]); w = np.zeros(m.p.shape[1]); e = vm.mean(1)
    for k in range(3): np.add.at(v, m.t[k], e); np.add.at(w, m.t[k], 1)
    q = a.tripcolor(m.p[0], m.p[1], m.t.T, v / w, cmap=CM, vmin=0, vmax=fea.SMAX, shading="gouraud", rasterized=True); a.set_aspect("equal"); a.set_title(title); a.grid(False); a.set_xticks([]); a.set_yticks([]); [a.spines[x].set_visible(False) for x in a.spines]
    a.plot([-3, -3], [m.p[1][m.p[0] < 1e-6].min(), m.p[1][m.p[0] < 1e-6].max()], color=NAVY, lw=4); a.annotate("", (pin[0], pin[1] - 62), (pin[0], pin[1] - 14), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2)); return q
for a, d, n in ((ax[0], np.array(R["start"]["d"]), "First sketch"), (ax[1], np.array(best["d"]), "Best simple shape")):
    p = (fea.XP, fea.lower(fea.XP, *d[:3]) / 2, fea.RP); q = stress(a, fea.mesh(fea.outline(d), fea.holes(d) + [p], 5, 2.2), d[5], p, f"{n}: {fea.bracket(d)[0]:.2f} kg, {d[5]:.1f} mm")
b = min(T, key=lambda r: r["fine"]["mass"]); q = stress(ax[2], tp.meshpoly(np.array(b["outline"]), [np.array(h) for h in b["holes"]], 5, 2.2), b["fine"]["t"], (*tp.PIN, 12.), f"Free form: {b['fine']['mass']:.2f} kg, {b['fine']['t']:.1f} mm")
cb = fig.colorbar(q, ax=ax, orientation="horizontal", fraction=.05, pad=.03, aspect=50); cb.set_label("Stress, MPa (red: the allowable 213)"); cb.outline.set_visible(False); save(fig, SLUG, "fig1-three-brackets")
# ---------- Figure 2: how fast each search closes in
fig, ax = plt.subplots(figsize=(8.8, 4.4)); S = lambda k: np.array([[np.nan if v is None else v for v in a["best"]] for a in R["runs"] if a["kind"] == k and a["N"] == 80]) / m0 * 100 - 100
for k, lab, c, ls in (("random", "Spread at random, keep the best", GREY, "-"), ("hand", "One dimension at a time", NAVY, "-"), ("handscale", "One dimension at a time + thickness rule", NAVY, "--"), ("seq", "Guided search (Bayesian)", ORANGE, "-"), ("seqscale", "Guided search + thickness rule", ORANGE, "--")):
    a = S(k); x = np.arange(1, a.shape[1] + 1); md = np.nanmedian(np.where(np.isnan(a), 1e3, a), 0); md = np.where(md > 500, np.nan, md); ax.plot(x, md, color=c, ls=ls, label=lab)
    if k in ("hand", "seq"): lo, hi = np.nanpercentile(a, [10, 90], 0); ax.fill_between(x[11:], lo[11:], hi[11:], color=c, alpha=.10, lw=0)
q = np.median(np.array(json.load(open(os.path.join(M, "checks_V3.json")))["local"]), 0) * 100; ax.plot(np.arange(10, 81), q[9:], color=GREEN_D, lw=2.2, label="Random steps + thickness rule (no model)"); ax.set_ylim(0, 100); ax.set_xlim(1, 80); ax.set_xlabel("Simulations used"); ax.set_ylabel("Weight above the best simple shape, %"); ax.legend(loc="upper right"); save(fig, SLUG, "fig2-how-fast-each-search-closes-in")
# ---------- Figure 3: what the check found for the design each model promised would just pass
fig, ax = plt.subplots(figsize=(8.8, 4.3)); G = (("quad", "Quadratic\nformula"), ("gp", "Gaussian\nprocess"), ("nn", "Neural\nnetwork"), ("gp2", "Gaussian process,\ncautious"), ("nn2", "Neural network,\ncautious")); r = np.random.default_rng(1)
for i, (k, lab) in enumerate(G):
    for N, c, o in ((25, ORANGE, -.18), (80, BLUE, .18)):
        v = np.array([max(a["real"][0] / fea.SMAX, a["real"][1] / fea.DMAX) * 100 for a in R["runs"] if a["kind"] == k and a["N"] == N]); ax.scatter(i + o + r.uniform(-.09, .09, len(v)), v, color=c, s=22, alpha=.75, label=f"{N} simulations" if i == 0 else None); ax.plot([i + o - .14, i + o + .14], [np.median(v)] * 2, color=NAVY, lw=2.2, label="Middle of 20 repeats" if i == 0 and N == 25 else None)
ax.axhline(100, color=NAVY, lw=1.2, ls="--"); ax.text(4.46, 96, "limit", color=NAVY, ha="right", va="top", fontsize=9.5); ax.set_xticks(range(5), [g[1] for g in G]); ax.set_xlim(-.5, 4.5); ax.set_ylim(60, 360); ax.set_ylabel("Found by the check, % of the limit"); ax.legend(loc="upper right"); ax.grid(axis="x", visible=False); save(fig, SLUG, "fig3-promised-and-found")
