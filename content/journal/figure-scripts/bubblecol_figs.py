"""Figures for the bubble column paper (Chmltech Online Journal). Usage: python3 bubblecol_figs.py [fig1 ...]"""
import json, os, sys
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "bubblecol"); sys.path.insert(0, MOD)
import foamio as F, hand
SLUG = "gas-holdup-in-a-bubble-column-how-far-to-trust-two-phase-cfd"
R = json.load(open(MOD + "/results.json")); C = R["cases"]; E = {float(k): v for k, v in R["exp"].items()}
def fig1():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.5), gridspec_kw=dict(width_ratios=[1, 1.7])); a = ax[0]; a.axis("off"); a.grid(False); a.set_aspect("equal"); rng = np.random.default_rng(3); hd = C["n4_U16"]["Hd"] if False else 2.17
    a.add_patch(Rectangle((-.2, 0), .4, hd, fc="#CFE4F2", ec="none")); r = rng.uniform(-.185, .185, 260); y = rng.uniform(.03, hd - .03, 260); a.scatter(r, y, s=rng.uniform(4, 15, 260), fc="white", ec=BLUE, lw=.6)
    a.plot([-.2, -.2, .2, .2], [3.2, 0, 0, 3.2], color=NAVY, lw=2.2); a.plot([-.2, .2], [hd, hd], color=BLUE, lw=1.4); a.plot([-.2, .2], [1.6, 1.6], "--", color=ORANGE, lw=1.4)
    for x in (-.12, 0, .12): a.add_patch(FancyArrowPatch((x, -.3), (x, -.03), arrowstyle="-|>", mutation_scale=9, color=GREY, lw=1.4, shrinkA=0, shrinkB=0))
    for y, t, c in ((hd, "level with gas flowing", BLUE), (1.6, "level at rest, 1.6 m", ORANGE), (.7, "column 0.4 m across\nair and water, 20 °C", "#2D3748"), (-.2, "perforated plate, air in", "#2D3748")): a.text(.3, y, t, va="center", fontsize=9.5, color=c)
    a.set_xlim(-.3, 1.5); a.set_ylim(-.35, 3.25); a.set_title("(a) The column", loc="left"); a = ax[1]; U = np.linspace(.02, .36, 80)
    for (n, fn), c, ls in zip(hand.CORR.items(), (BLUE, GREEN_D, GREY, ORANGE), ("-", "--", "-.", "-")): a.plot(U, [100 * fn(u) for u in U], color=c, ls=ls, label=n)
    a.plot(list(E), [100 * v for v in E.values()], "s", color=NAVY, ms=7, label="Measured, 0.4 m column"); a.set_xlabel("Superficial gas velocity (m/s)"); a.set_ylabel("Gas holdup (%)"); a.set_xlim(0, .37); a.set_ylim(0, 45); a.legend(loc="lower right"); a.set_title("(b) Four correlations and the measurements", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig1-correlations")
def fig2():
    fig, a = plt.subplots(figsize=(7.4, 4.8)); a.plot(list(E), [100 * v for v in E.values()], "s-", color=NAVY, ms=7, lw=1.4, label="Measured")
    for n, c, l, m in ((0, GREY, "CFD, single-bubble drag (n = 0)", "o"), (2, GREEN_D, "CFD, drag × (1 − ε)²", "^"), (4, ORANGE, "CFD, drag × (1 − ε)⁴", "D")):
        q = sorted((o["U"], 100 * o["holdup"]) for k, o in C.items() if not o.get("overflow") and o["n"] == n and o["lev"] == .75 and o["d"] == .0065 and not o["td"]); a.plot(*zip(*q), m + "--", color=c, ms=7, mfc="white", mew=1.8, lw=1.4, label=l)
    a.annotate("n = 0 overflows the\n3.6 m column from 0.16 m/s", (.092, 42), (.115, 51), fontsize=9, color="#4A5568"); a.set_xlim(0, .37); a.set_ylim(0, 58); a.set_xlabel("Superficial gas velocity (m/s)"); a.set_ylabel("Gas holdup (%)"); a.legend(loc="lower right", fontsize=9.5); fig.tight_layout(); save(fig, SLUG, "fig2-holdup")
def fig3():
    fig, ax = plt.subplots(1, 4, figsize=(7.6, 5.6), sharey=True, constrained_layout=True, gridspec_kw=dict(width_ratios=[1, 1, 1, 1]))
    for a, k in zip(ax, ("n4_U03", "n4_U09", "n4_U16", "n4_U35")):
        d = f"{MOD}/cases/{k}"; m = F.Mesh(d); al, _ = F.read_field(d, "40", "alpha.air", m); U, _ = F.read_field(d, "40", "U.water", m); s = (m.C[:, 2] > 0) & (m.C[:, 2] < C[k]["dx"]); x, y = m.C[s, 0], m.C[s, 1]; X, Y = np.unique(np.round(x, 5)), np.unique(np.round(y, 5)); G = np.full((len(Y), len(X)), np.nan); Vx, Vy = G.copy(), G.copy(); i, j = np.searchsorted(X, np.round(x, 5)), np.searchsorted(Y, np.round(y, 5)); G[j, i] = al[s]; Vx[j, i] = U[s, 0]; Vy[j, i] = U[s, 1]
        h = C[k]["dx"] / 2; top = np.array([np.nanmean(q) > .6 for q in G]) & (Y > 1.6); top = np.maximum.accumulate(top); G = np.where(top[:, None], np.nan, G); im = a.imshow(100 * G, origin="lower", extent=(X[0] - h, X[-1] + h, Y[0], Y[-1]), cmap="Blues", vmin=0, vmax=60, interpolation="nearest", aspect="equal"); w = np.isnan(G) | (G > .6); a.quiver(X[::2], Y[::4], np.where(w, np.nan, Vx)[::4, ::2], np.where(w, np.nan, Vy)[::4, ::2], color=NAVY, scale=4.5, width=.012, headwidth=4)
        a.set_ylim(0, 3.0); a.grid(False); a.set_title(f"{C[k]['U']:.2f} m/s", loc="left"); a.set_xticks([]); a.axhline(1.6, color=ORANGE, ls="--", lw=1.2)
    ax[0].set_ylabel("Height (m)"); cb = fig.colorbar(im, ax=ax, shrink=.8, pad=.01); cb.set_label("Gas (vol%)"); save(fig, SLUG, "fig3-fields")
def fig4():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.2))
    for k, c in (("n4_U03", GREY), ("n4_U09", GREEN_D), ("n4_U16", BLUE), ("n4_U35", ORANGE)):
        o = json.load(open(f"{MOD}/cases/{k}/post.json")); r = np.array([a / .2 for a, b in zip(o["r"], o["a_r"]) if b is not None])
        for a, q, s in ((ax[0], "a_r", 100), (ax[1], "u_r", 1)): a.plot(r, [s * b for b in o[q] if b is not None], "o-", ms=4, color=c, label=f"{o['U']:.2f} m/s")
    ax[1].axhline(0, color=GREY, lw=1); ax[0].set_ylabel("Gas (vol%)"); ax[1].set_ylabel("Upward liquid velocity (m/s)"); ax[0].set_ylim(0, None); ax[0].set_title("(a) Gas collects in the middle", loc="left"); ax[1].set_title("(b) Liquid rises there and falls at the wall", loc="left"); ax[1].legend(title="Gas velocity", loc="upper right")
    for a in ax: a.set_xlabel("Radius ÷ column radius")
    fig.tight_layout(); save(fig, SLUG, "fig4-profiles")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4"]): globals()[q](); print(q)
