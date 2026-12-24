"""Figures for the hydrogen leak paper (Chmltech Online Journal). Usage: python3 h2vent_figs.py [fig1 ...]"""
import json, os, sys
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch, Polygon
from matplotlib.colors import LogNorm
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "h2vent"); sys.path.insert(0, MOD)
import foamio as F, hand, case as CS
SLUG = "hydrogen-leak-in-a-ventilated-enclosure-why-release-height-matters"
R = json.load(open(MOD + "/results.json")); C = R["cases"]
P = lambda n: json.load(open(f"{MOD}/cases/{n}/post.json"))
def arrow(ax, a, b, c=NAVY, lw=1.8): ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, color=c, lw=lw, shrinkA=0, shrinkB=0))
def fig1():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.7), gridspec_kw=dict(width_ratios=[1, 1.35])); a = ax[0]; a.axis("off"); a.grid(False); a.set_aspect("equal")
    a.add_patch(Rectangle((0, 1.44), .96, .66, fc="#F6D9C5", ec="none")); a.add_patch(Polygon([(.48, .27), (.36, 1.44), (.60, 1.44)], fc="#F6D9C5", ec="none")); a.add_patch(Rectangle((.466, 0), .028, .27, fc=GREY, ec="none"))
    for s in (((0, 0), (.96, 0)), ((0, 0), (0, 2.1)), ((0, 2.1), (.96, 2.1)), ((.96, .19), (.96, 1.91))): a.plot(*zip(*s), color=NAVY, lw=2.4, solid_capstyle="butt")
    a.plot([.02, .94], [1.44, 1.44], "--", color=ORANGE, lw=1.4); arrow(a, (1.32, .095), (.80, .095), BLUE); arrow(a, (.80, 2.0), (1.32, 2.0), ORANGE)
    a.text(1.36, .095, "air in, bottom vent\n190 × 900 mm", va="center", fontsize=9.5); a.text(1.36, 2.0, "gas and air out,\ntop vent 190 × 900 mm", va="center", fontsize=9.5); a.text(.48, 1.77, "light layer", ha="center", va="center"); a.text(1.02, 1.44, "interface", va="center", color=ORANGE, fontsize=9.5); a.text(.53, .14, "leak", va="center", fontsize=9.5)
    a.plot([-.1, -.1], [0, 2.1], color=GREY, lw=1); a.text(-.15, 1.05, "2.10 m", rotation=90, ha="right", va="center", color="#4A5568", fontsize=9.5); a.text(.48, -.12, "0.96 × 0.96 m", ha="center", color="#4A5568", fontsize=9.5); a.set_xlim(-.35, 2.35); a.set_ylim(-.2, 2.2); a.set_title("(a) The test enclosure", loc="left")
    a = ax[1]; hs = np.linspace(0.001, 1.75, 80); a.axhline(hand.layer(210)[0], color=GREY, lw=2, label="Standard formula: leak at the floor"); a.plot(hs, [hand.layer(210, h=h)[0] for h in hs], color=BLUE, label="Same formula, measured from the leak")
    e = [(h, np.mean(d[210])) for (h, ht), d in hand.EXP.items() if ht == .19]; a.plot(*zip(*e), "s", color=NAVY, ms=8, label="Measured (Houssin-Agbomson et al.)")
    q = sorted((o["h"], o["peak"]) for n, o in C.items() if o["gas"] == "He" and o["Q"] == 210 and o["lev"] == .7 and o["ht"] == .19 and o["model"] == "buoyantKEpsilon"); a.plot(*zip(*q), "o", color=ORANGE, ms=8, mfc="white", mew=2, label="CFD")
    a.set_ylim(0, 65); a.set_xlim(0, 2.1); a.axvline(1.91, color=GREY, ls=":", lw=1); a.text(1.9, 13, "bottom edge of top vent", rotation=90, ha="right", va="center", fontsize=9, color="#4A5568"); a.set_xlabel("Height of the leak above the floor (m)"); a.set_ylabel("Peak helium concentration away from the plume (vol%)"); a.legend(loc="upper left"); a.set_title("(b) Same leak, 210 NL/min, at different heights", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig1-height")
def slice_(n):
    d = f"{MOD}/cases/{n}"; m = F.Mesh(d); o = json.load(open(d + "/case.json")); ts = [t for t in os.listdir(d) if t.isdigit() and int(t) >= 4500]; g = o["gas"]; X = 0
    for t in ts: Y = np.clip(F.read_field(d, t, g, m)[0], 0, 1); X = X + (Y / CS.W_[g]) / (Y / CS.W_[g] + (1 - Y) / CS.W_["AIR"]) / len(ts)
    s = m.C[:, 1] < .0075; return m.C[s, 0], m.C[s, 2], 100 * X[s], o
def fig2():
    from scipy.interpolate import griddata
    N = [("H2_h27_q70", "(a) leak at 0.27 m"), ("H2_h138_q70", "(b) leak at 1.38 m"), ("H2_h197_q70", "(c) leak at 1.97 m")]
    fig, ax = plt.subplots(1, 3, figsize=(10.8, 5.2), sharey=True, constrained_layout=True); cm = plt.get_cmap("YlOrRd").copy(); cm.set_under("#F7FAFD")
    for a, (n, t) in zip(ax, N):
        x, z, X, o = slice_(n); gx = np.linspace(0, 1.45, 290); gz = np.linspace(0, 2.6, 520); GX, GZ = np.meshgrid(gx, gz); V = griddata((x, z), X, (GX, GZ), method="linear"); near = griddata((x, z), X, (GX, GZ), method="nearest"); V = np.where(np.isnan(V), near, V)
        hole = ((GX > .96) & (GX < .98) & (GZ > .19) & (GZ < 1.91)) | ((GZ > 2.10) & (GX < .98)); V = np.where(hole, np.nan, V)
        im = a.pcolormesh(gx, gz, np.where(V < .1, .05, V), norm=LogNorm(.1, 30), cmap=cm, shading="auto", rasterized=True); a.contour(gx, gz, np.nan_to_num(V), levels=[1, 4], colors=[NAVY, "#7A0019"], linewidths=[1.2, 1.8], linestyles=["--", "-"])
        for s in (((0, 0), (.97, 0)), ((0, 0), (0, 2.1)), ((0, 2.1), (.97, 2.1)), ((.97, .19), (.97, 1.91))): a.plot(*zip(*s), color=NAVY, lw=2.4)
        a.add_patch(Rectangle((.466, 0), .028, o["h"], fc=GREY, ec="none")); a.set_aspect("equal"); a.set_xlim(-.03, 1.4); a.set_ylim(-.03, 2.5); a.grid(False); a.set_title(t, loc="left"); a.set_xlabel("Distance (m)"); a.text(.53, .06, f"at sensors {C[n]['peak']:.1f}%", fontsize=9)
    ax[0].set_ylabel("Height (m)"); cb = fig.colorbar(im, ax=ax, shrink=.85, pad=.01, ticks=[.1, .3, 1, 4, 10, 30]); cb.ax.set_yticklabels(["0.1", "0.3", "1", "4", "10", "30"]); cb.set_label("Hydrogen (vol%)"); save(fig, SLUG, "fig2-fields")
def fig3():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.5), sharey=True)
    for a, q, t in ((ax[0], 210, "(a) 210 NL/min of helium at 0.27 m"), (ax[1], 70, "(b) 70 NL/min of helium at 0.27 m")):
        for sfx, c, ls, l in (("", BLUE, "-", "Base: buoyant k–ε, 36,000 cells"), ("_f", GREEN_D, "-", "Finer mesh, 103,000 cells"), ("_lam", ORANGE, "--", "No turbulence model")):
            n = f"He_h27_q{q}{sfx}"
            if n in C: o = P(n); a.plot((np.array(o["pole1"][0]) + np.array(o["pole2"][0])) / 2, o["z"], color=c, ls=ls, label=l)
        if q == 210:
            for k, mk, l in (("pole1", "s", "Measured, pole 1"), ("pole2", "D", "Measured, pole 2")): a.plot([v for _, v in hand.PROF[k]], [z for z, _ in hand.PROF[k]], mk, color=NAVY, ms=6, mfc=NAVY if k == "pole1" else "white", label=l)
        else: a.plot([.05, .06, .08, 1.0, 3.32, 3.42, 3.45], [.73, .95, 1.17, 1.39, 1.61, 1.83, 2.05], "s", color=NAVY, ms=6, label="Measured, pole 1")
        a.set_xlabel("Helium (vol%)"); a.set_title(t, loc="left"); a.legend(loc="lower right", fontsize=9); a.set_xlim(left=-.1)
    ax[0].set_ylabel("Height (m)"); ax[0].set_ylim(0, 2.1); fig.tight_layout(); save(fig, SLUG, "fig3-profiles")
def fig4():
    fig, a = plt.subplots(figsize=(6.6, 5.2)); p = [q for q in R["parity"] if q["Q"] >= 5]; l = np.array([.3, 80]); a.fill_between(l, l * .75, l * 1.25, color=LIGHT, alpha=.6, lw=0, label="±25%"); a.plot(l, l, color=NAVY, lw=1.2)
    a.plot([q["exp"] for q in p], [q["floor"] for q in p], "v", color=GREY, ms=7, label="Formula, leak at the floor"); q_ = [q for q in p if q["h"] < 1.7]; a.plot([q["exp"] for q in q_], [q["height"] for q in q_], "^", color=BLUE, ms=7, label="Formula, measured from the leak")
    c = [o for n, o in C.items() if o["exp"] and o["lev"] == .7 and o["model"] == "buoyantKEpsilon"]; a.plot([o["exp"] for o in c], [o["peak"] for o in c], "o", color=ORANGE, ms=8, mfc="white", mew=2, label="CFD")
    a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(.4, 80); a.set_ylim(.4, 80); tk = [.5, 1, 2, 5, 10, 20, 50]; a.set_xticks(tk, [str(t) for t in tk]); a.set_yticks(tk, [str(t) for t in tk]); a.minorticks_off(); a.set_xlabel("Measured peak helium (vol%)"); a.set_ylabel("Calculated peak helium (vol%)"); a.legend(loc="upper left"); fig.tight_layout(); save(fig, SLUG, "fig4-parity")
def fig5():
    from scipy.optimize import brentq
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.3), sharey=True); hs = np.linspace(.02, 1.68, 60); SF = 1.5
    for a, ht, t in ((ax[0], .19, "(a) Top vent 190 mm high"), (ax[1], .045, "(b) Top vent 45 mm high")):
        for X, c, l in ((4, ORANGE, "4%: lower flammable limit"), (1, BLUE, "1%: a quarter of the limit")):
            q = [brentq(lambda Q: SF * hand.layer(Q, "H2", h, ht)[0] - X, 1e-3, 5000) for h in hs]; a.semilogy(hs, q, color=c, label=l); a.semilogy(hs, [brentq(lambda Q: SF * hand.layer(Q, "H2", 0, ht)[0] - X, 1e-3, 5000)] * len(hs), color=c, lw=1.2, ls=":")
        a.set_xlabel("Height of the leak above the floor (m)"); a.set_title(t, loc="left"); a.set_xlim(0, 1.8)
    for n, o in C.items():
        if o["gas"] == "H2" and o["h"] < 1.8:
            for X, c in ((4, ORANGE), (1, BLUE)):
                pass
    for h in (.27, 1.38):
        o = sorted((q["Q"], q["peak"]) for q in C.values() if q["gas"] == "H2" and q["h"] == h); Q, pk = map(np.array, zip(*o))
        for X, c in ((4, ORANGE), (1, BLUE)):
            if pk.min() <= X <= pk.max(): ax[0].plot(h, np.exp(np.interp(np.log(X), np.log(pk), np.log(Q))), "o", color=c, mfc="white", mew=2, ms=8)
    ax[0].plot([], [], "o", color="#4A5568", mfc="white", mew=2, ms=8, label="CFD, no factor, between solved flows"); ax[0].plot([], [], ":", color="#4A5568", lw=1.2, label="Formula with the leak at the floor"); ax[0].legend(loc="lower left", fontsize=9); ax[0].set_ylabel("Hydrogen leak that reaches the level (NL/min)"); tk = [.3, 1, 3, 10, 30, 100, 300]; ax[0].set_yticks(tk, [str(t) for t in tk]); ax[0].set_ylim(.2, 300); fig.tight_layout(); save(fig, SLUG, "fig5-design")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4", "fig5"]): globals()[q](); print(q)
