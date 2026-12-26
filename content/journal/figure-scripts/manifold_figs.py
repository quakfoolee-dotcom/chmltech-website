"""Figures for the manifold paper (Chmltech Online Journal). Usage: python3 manifold_figs.py"""
import json, os, sys
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "manifold"); sys.path.insert(0, MOD)
import foamio as F
SLUG = "how-evenly-does-a-manifold-share-its-flow-cfd-and-a-sizing-rule"
R = json.load(open(MOD + "/results.json")); C = R["cases"]
def arrow(ax, a, b, c=NAVY, lw=1.6, ms=11): ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0))
def fig1():
    fig, ax = plt.subplots(2, 1, figsize=(10.4, 6.4), gridspec_kw=dict(height_ratios=[1, 1.45])); a = ax[0]; a.set_aspect("equal"); a.axis("off"); a.grid(False)
    a.add_patch(Rectangle((0, -10), 375, 20, fc="#D6E8F4", ec="none")); o = C["b26"]; e = o["exp"]
    for i in range(5): x = 100 + 60 * i; a.add_patch(Rectangle((x - 5, -22.5), 10, 12.5, fc="#D6E8F4", ec="none")); [a.plot([x + s * 5] * 2, [-22.5, -10], color=NAVY, lw=1.8) for s in (-1, 1)]; L = 70 * e[i] * 2; arrow(a, (x, -24), (x, -24 - L), ORANGE, 2.4, 13); a.text(x, -28 - L, f"{100*e[i]:.1f}%", ha="center", va="top", fontsize=10, color="#2D3748")
    xs = [0] + [v for i in range(5) for v in (95 + 60 * i, 105 + 60 * i)] + [375]; [a.plot(xs[j:j + 2], [-10, -10], color=NAVY, lw=1.8) for j in range(0, 12, 2)]; a.plot([0, 375, 375], [10, 10, -10], color=NAVY, lw=1.8)
    arrow(a, (-42, 0), (-4, 0), ORANGE, 2.4, 14); a.text(-46, 0, "air in\n20 m/s", ha="right", va="center", fontsize=10); a.text(382, 0, "closed end", va="center", fontsize=10); a.annotate("", (220, 16), (160, 16), arrowprops=dict(arrowstyle="<->", color=GREY, lw=1.2)); a.text(190, 19, "60 mm", ha="center", fontsize=9.5); a.text(20, 14, "header, 20 mm bore", fontsize=9.5); a.text(330, -24, "ports, 10 mm bore,\n12.5 mm long", fontsize=9.5, va="top" if False else "center", ha="left", x=356) if False else a.text(358, -30, "ports: 10 mm bore,\n12.5 mm long", fontsize=9.5, va="center")
    a.set_xlim(-95, 450); a.set_ylim(-72, 30); a.set_title("(a) The manifold, with the measured share of each port", loc="left")
    a = ax[1]; x = np.arange(1, 6); w = .165; H = [("Measured", o["exp"], NAVY), ("CFD, this paper", o["share"], BRIGHT), ("Textbook model", o["hand"]["share"], GREEN), ("Corrected model", o["hand"]["cshare"], ORANGE), ("CFD, source paper", o["src"], "#C3CEDC")]
    for j, (l, v, c) in enumerate(H): a.bar(x + (j - 2) * w, 100 * np.array(v), w * .94, color=c, label=l, zorder=2)
    a.errorbar(x - 2 * w, 100 * np.array(o["exp"]), yerr=100 * np.array(o["unc"]), fmt="none", ecolor="#E53E3E", capsize=3, lw=1.4, zorder=3); a.axhline(20, color=GREY, ls=":", lw=1.2); a.text(5.62, 20.2, "even", color="#4A5568", ha="right", fontsize=9.5); a.set_ylim(0, 30); a.set_xlim(.45, 5.65); a.set_xticks(x); a.grid(axis="x", visible=False); a.set_xlabel("Port, counted from the inlet"); a.set_ylabel("Share of the flow (%)"); a.legend(ncol=5, loc="upper left", fontsize=9); a.set_title("(b) Measured and calculated shares, header Reynolds number 26,000", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig1-manifold")
def field(n):
    d = f"{MOD}/cases/{n}"; m = F.Mesh(d); t = max((q for q in os.listdir(d) if q.isdigit()), key=int); U, _ = F.read_field(d, t, "U", m); p, _ = F.read_field(d, t, "p", m); s = m.C[:, 2] < .0011; return m.C[s] * 1e3, U[s], p[s]
def fig2():
    from scipy.interpolate import griddata
    fig, ax = plt.subplots(3, 1, figsize=(10.4, 6.9), constrained_layout=True)
    for a, (n, t) in zip(ax, (("b26", "(a) 10 mm ports: port area 1.25 times the header"), ("d5", "(b) 5 mm ports: port area 0.31 times the header"), ("taper", "(c) 10 mm ports, header tapered to 30% of its height"))):
        c, U, p = field(n); o = C[n]; q = .5 * 20.05 ** 2; gx = np.arange(50, 382, .4); gy = np.arange(-40, 11, .4); X, Y = np.meshgrid(gx, gy); g = lambda v: griddata(c[:, :2], v, (X, Y), method="nearest"); from scipy.spatial import cKDTree; dist = cKDTree(c[:, :2]).query(np.c_[X.ravel(), Y.ravel()])[0].reshape(X.shape); u, v = g(U[:, 0]), g(U[:, 1]); s = np.hypot(u, v); bad = dist > 1.0; s = np.where(bad, np.nan, s); vm = {"b26": 34, "d5": 108, "taper": 40}[n]
        im = a.imshow(s, extent=(gx[0], gx[-1], gy[0], gy[-1]), origin="lower", cmap="Blues", vmin=0, vmax=vm, aspect="equal", interpolation="bilinear"); u = np.where(bad, np.nan, u); v = np.where(bad, np.nan, v); a.streamplot(gx, gy, u, v, color="#23395D", density=(2.6, .9), linewidth=.55, arrowsize=.7); a.set_xlim(50, 381); a.set_ylim(-40, 11); a.grid(False); a.set_yticks([]); a.set_xticks([]); [q_.set_visible(False) for q_ in a.spines.values()]; a.set_title(t + f"; spread {100*o['spread']:.0f}%", loc="left")
        cb = fig.colorbar(im, ax=a, pad=.01, shrink=.95); cb.set_label("m/s")
        for i, x in enumerate(o["xp"] if "xp" in o else [100 + 60 * i for i in range(5)]): a.text(x + o["d"] / 2 + 2.5, -16.5, f"{100*o['share'][i]:.1f}%", fontsize=9.5, color=NAVY, va="center")
    save(fig, SLUG, "fig2-fields")
def fig3():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.4)); a = ax[0]; AR = np.array(R["AR"]); a.plot(AR, 100 * np.array(R["sweep"]["n5"]), color=GREEN_D, label="Textbook model"); a.plot(AR, 100 * np.array(R["csweep"]["n5"]), color=ORANGE, label="Corrected model"); a.plot(AR, 100 * AR ** 2 / 3, "--", color=NAVY, lw=1.5, label="Rule: AR² ÷ 3"); k = ["d4", "d5", "d6", "d7", "d85", "b26"]; k = [q for q in k if q in C]; a.plot([C[q]["AR"] for q in k], [100 * C[q]["spread"] for q in k], "o", color=BRIGHT, ms=8, label="CFD, 5 ports", zorder=4); a.plot([C["n10d5"]["AR"]], [100 * C["n10d5"]["spread"]], "^", color=BRIGHT, ms=8, label="CFD, ten 5 mm ports", zorder=4); a.plot([C["b26"]["AR"]], [100 * C["b26"]["exp_spread"]], "s", color=NAVY, ms=9, label="Measured", zorder=5, mfc="none", mew=2)
    a.set_xlim(0, 1.5); a.set_ylim(0, 70); a.axhline(10, color=GREY, ls=":", lw=1.1); a.set_xlabel("AR, total port area ÷ header area"); a.set_ylabel("Spread, (max − min) ÷ average (%)"); a.legend(loc="upper left", fontsize=8.8); a.set_title("(a) The area ratio sets the spread", loc="left")
    a = ax[1]
    for n, c, l in (("b26", BLUE, "10 mm ports"), ("d7", GREEN_D, "7 mm ports"), ("taper", ORANGE, "10 mm ports, tapered")):
        o = C[n]; x = np.array(o["x"]); y = np.array(o["cp"]); s = x > 50; a.plot(x[s], y[s] - np.interp(80, x, y), color=c, label=l)
    [a.axvline(100 + 60 * i, color=GREY, lw=.8, ls=":") for i in range(5)]; a.set_xlabel("Distance along the header (mm)"); a.set_ylabel("Rise in static pressure (inlet velocity heads)"); a.legend(loc="upper left"); a.set_title("(b) Pressure rises toward the closed end", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig3-rule")
def fig4():
    fig, a = plt.subplots(figsize=(8.6, 4.3)); G = (("five 10 mm", ("b13", "b26", "b39", "end5"), NAVY, "o"), ("8.5 mm", ("d85",), BLUE, "s"), ("4 to 7 mm", ("d4", "d5", "d6", "d7"), BRIGHT, "^"), ("ten 5 mm", ("n10d5",), GREEN, "D"), ("ten 10 mm", ("n10",), ORANGE, "o")); k = R["fit"]; x = np.linspace(0, 5.6, 100); a.plot(x, k["z0"] + k["b"] * x ** k["m"], color=GREY, lw=1.8, label="Eq. (4)")
    for l, N, c, m in G: a.plot(np.concatenate([C[n]["ratio"] for n in N]), np.concatenate([C[n]["zeta"] for n in N]), m, color=c, ms=6.5, label=l, mec="white", mew=.6)
    a.axhline(1.5, color="#718096", ls="--", lw=1.3); a.text(5.55, 1.18, "textbook, 1.5", ha="right", va="center", color="#4A5568", fontsize=9.5); a.set_xlim(0, 5.6); a.set_ylim(0, 8); a.set_xlabel("Header velocity ÷ port velocity, at that port"); a.set_ylabel("Port loss coefficient"); a.legend(loc="upper left", ncol=2); fig.tight_layout(); save(fig, SLUG, "fig4-loss")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4"]): globals()[q](); print(q)
