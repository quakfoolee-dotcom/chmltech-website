"""Figures for the cyclone paper (Chmltech Online Journal). Usage: python3 cyclone_figs.py"""
import json, os, sys
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "cyclone"); sys.path.insert(0, MOD)
SLUG = "cyclone-separator-pressure-drop-swirl-and-cut-size-by-hand-and-by-cfd"
R = json.load(open(MOD + "/results.json")); L = json.load(open(MOD + "/lda.json")); C = R["cases"]; RS, KE, LE = R["rsm"], R["ke"], R["les"]
OUTL = [(-.5, 4), (-.5, 2.5), (-.1875, 0), (-.5, 0), (-.5, -1), (.5, -1), (.5, 0), (.1875, 0), (.5, 2.5), (.5, 4)]
def arrow(ax, a, b, c=NAVY, lw=1.6, ms=11, cs=None): ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0, connectionstyle=cs or "arc3"))
def fig1():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 5.6), gridspec_kw=dict(width_ratios=[1, 1.5])); a = ax[0]; a.set_aspect("equal"); a.axis("off"); a.grid(False); a.add_patch(Polygon(OUTL, closed=True, fc="#E8F1F8", ec=NAVY, lw=1.7))
    a.add_patch(Polygon([(-.25, 3.5), (-.25, 5.2), (.25, 5.2), (.25, 3.5)], closed=False, fc="#E8F1F8", ec="none")); [a.plot([s * .25] * 2, [3.5, 5.2], color=NAVY, lw=1.7) for s in (-1, 1)]; a.add_patch(Polygon([(-.5, 3.5), (-.5, 4), (-.3, 4), (-.3, 3.5)], closed=True, fc="#BFD9EA", ec=NAVY, lw=1.1))
    arrow(a, (-1.15, 3.75), (-.52, 3.75), ORANGE, 2.3, 13); a.text(-1.2, 3.75, "gas and dust\nin, 16.1 m/s", ha="right", va="center", fontsize=9.5); arrow(a, (0, 4.6), (0, 5.55), ORANGE, 2.3, 13); a.text(.34, 5.1, "clean gas out", fontsize=9.5, va="center")
    t = np.linspace(0, 9 * np.pi, 400); z = 3.6 - 3.3 * t / t[-1]; rr = np.where(z > 2.5, .43, .43 * (.375 + .625 * np.clip(z, 0, 2.5) / 2.5)); a.plot(rr * np.cos(t), z + .06 * np.sin(t), color=BRIGHT, lw=1.1, alpha=.9); a.text(.62, -.5, "dust bin", fontsize=9.5, va="center")
    for k, zz in (("1", 3.25), ("2", 2.0), ("3", 1.5)): a.plot([-.62, .62], [zz, zz], color=GREY, lw=1.1, ls="--"); a.text(.66, zz, f"plane {k}", fontsize=9.5, va="center", color="#4A5568")
    a.annotate("", (1.62, 0), (1.62, 4), arrowprops=dict(arrowstyle="<->", color=GREY)); a.text(1.68, 2.7, "4D", fontsize=9.5); a.annotate("", (-.5, -1.2), (.5, -1.2), arrowprops=dict(arrowstyle="<->", color=GREY)); a.text(0, -1.45, "D = 0.29 m", ha="center", fontsize=9.5); a.set_xlim(-2.1, 1.95); a.set_ylim(-1.6, 5.7); a.set_title("(a) The cyclone", loc="left")
    a = ax[1]; q = R["hand"]["q"]; row = [("Measured", R["dp_exp"], NAVY)] + [(k, v * q, GREEN) for k, v in R["hand"]["Eu"].items()] + [("Muschelknautz", R["hand"]["swirl"]["Eu"] * q, GREEN)] + [("CFD, k–ε", C[KE]["dp"], ORANGE), ("CFD, Reynolds-stress", C[RS]["dp"], "#8B5CB8"), ("CFD, large-eddy", C[LE]["dp"], BRIGHT), ("CFD, large-eddy, finer mesh", C["ld90"]["dp"], BRIGHT), ("Published CFD, Reynolds-stress", 718.1, "#B9C7D8"), ("Published CFD, large-eddy", 691.7, "#B9C7D8")]; y = np.arange(len(row))[::-1]; a.barh(y, [r[1] for r in row], color=[r[2] for r in row], height=.66, zorder=2); [a.text(14, yy, f"{r[1]:,.0f}", va="center", ha="left", fontsize=10, fontweight="bold", color="#1A2B45" if r[2] in (GREEN, "#B9C7D8", ORANGE) else "white") for r, yy in zip(row, y)]; a.axvline(R["dp_exp"], color=NAVY, ls=":", lw=1.3); a.set_yticks(y, [r[0] for r in row]); a.grid(axis="y", visible=False); a.set_xlabel("Pressure drop at 16.1 m/s (Pa)"); a.set_xlim(0, 1500); a.set_title("(b) Pressure drop", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig1-cyclone")
def fig2():
    fig, ax = plt.subplots(2, 3, figsize=(10.8, 6.4), sharex=True, sharey="row")
    for j, k in enumerate("123"):
        for i, (q, l) in enumerate((("t", "ut"), ("a", "uz"))):
            a = ax[i][j]; D = np.array(L[q + k]); s = np.sign(D[:, 0]) if q == "t" else 1; a.plot(np.where(D[:, 0] < 0, abs(D[:, 0]), np.nan), D[:, 1] * s, "o", mfc="none", mec=NAVY, ms=5, label="Measured, one side of axis"); a.plot(np.where(D[:, 0] >= 0, D[:, 0], np.nan), D[:, 1] * s, "s", color=NAVY, ms=4.5, label="Measured, other side")
            for n, c, t in ((LE, BRIGHT, "CFD, large-eddy"), (RS, "#8B5CB8", "CFD, Reynolds-stress"), (KE, ORANGE, "CFD, k–ε")): o = C[n]["planes"][k]; a.plot(o["r"], o[l], color=c, label=t)
            a.axhline(0, color=GREY, lw=.8); a.set_xlim(0, 1)
        ax[0][j].set_title(f"Plane {k}", loc="left"); ax[1][j].set_xlabel("Radius ÷ cyclone radius")
    ax[0][0].set_ylabel("Swirl ÷ inlet velocity"); ax[1][0].set_ylabel("Upward velocity ÷ inlet velocity"); h, l = ax[0][0].get_legend_handles_labels(); fig.legend(h, l, ncol=5, loc="upper center", bbox_to_anchor=(.5, 1.03), fontsize=9); fig.tight_layout(rect=(0, 0, 1, .98)); save(fig, SLUG, "fig2-profiles")
def fig3():
    from scipy.interpolate import griddata
    fig, ax = plt.subplots(1, 4, figsize=(10.8, 6.2), sharey=True, constrained_layout=True)
    for i, (n, t) in enumerate(((KE, "k–ε"), (LE, "large-eddy"))):
        z = np.load(f"{MOD}/cases/{n}/rz.npz"); r, zz = z["r"] / .29, z["z"] / .29; gr = np.linspace(-.5, .5, 121); gz = np.linspace(-1, 4.6, 560); X, Y = np.meshgrid(gr, gz); Rw = np.where(Y > 4, .25, np.where(Y > 2.5, .5, np.where(Y > 0, .1875 + .3125 * Y / 2.5, .5)))
        for j, (f, cm, a0, a1, nm) in enumerate((("ut", "YlGnBu", 0, 2, "swirl"), ("uz", "RdBu_r", -1, 1, "upward velocity"))):
            a = ax[2 * j + i]; v = griddata((r, zz), z[f], (np.maximum(abs(X), .016), np.clip(Y, -.9, None)), method="linear"); v = np.where(abs(X) > Rw, np.nan, v); im = a.imshow(v, extent=(-.5, .5, -1, 4.6), origin="lower", cmap=cm, vmin=a0, vmax=a1, aspect="equal"); a.plot(*zip(*OUTL), color=NAVY, lw=1.1); [a.plot([s * .25, s * .5], [4, 4], color=NAVY, lw=1.1) for s in (-1, 1)]; [a.plot([s * .25] * 2, [3.5, 4.6], color=NAVY, lw=1.3) for s in (-1, 1)]; a.axis("off"); a.set_title(f"({'abcd'[2*j+i]}) {t}:\n{nm}", loc="left", fontsize=10.5)
        if True: pass
    for j, (cm, a0, a1, l) in enumerate((("YlGnBu", 0, 2, "Swirl ÷ inlet velocity"), ("RdBu_r", -1, 1, "Upward velocity ÷ inlet velocity"))): cb = fig.colorbar(plt.cm.ScalarMappable(plt.Normalize(a0, a1), cm), ax=ax[2 * j:2 * j + 2], orientation="horizontal", pad=.01, shrink=.8, aspect=26); cb.set_label(l)
    save(fig, SLUG, "fig3-fields")
def fig4():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.4)); a = ax[0]; v = np.linspace(.7, 2.0, 60); k = C[LE]["d50"] * C[LE]["v_core"]; a.plot(v, 1e6 * k / v, color=NAVY, lw=1.6, label="Force balance, Eq. (2)"); a.axhspan(R["d50_exp"][0] * 1e6, R["d50_exp"][1] * 1e6, color="#DCE4EE", zorder=0, label="Published prediction")
    for n, c, t, m in ((KE, ORANGE, "k–ε swirl", "o"), (RS, "#8B5CB8", "Reynolds-stress swirl", "s"), (LE, BRIGHT, "Large-eddy swirl", "D"), ("ld90", "#0B2A5A", "Large-eddy, finer mesh", "v")): a.plot([C[n]["v_core"]], [C[n]["d50"] * 1e6], m, color=c, ms=9, label=t, zorder=4)
    a.plot([R["hand"]["swirl"]["vcs"]], [R["hand"]["d50"]["Barth"] * 1e6], "^", color=GREEN_D, ms=9, label="Hand swirl", zorder=4); a.plot([R["v_core_exp"]], [R["d50_lda"] * 1e6], "P", mfc="none", mec="#C53030", mew=1.6, ms=13, label="Measured swirl", zorder=5); a.axhline(R["hand"]["d50"]["Lapple"] * 1e6, color=GREY, ls="--", lw=1.4, label="Lapple"); a.set_xlabel("Swirl at the edge of the core ÷ inlet velocity"); a.set_ylabel("Cut size (µm), density 2,740 kg/m³"); a.set_ylim(0, 5.4); a.legend(fontsize=8.3, loc="upper right", ncol=2); a.set_title("(a) Cut size follows the swirl", loc="left"); a = ax[1]
    for n, c, t in (("ld90", "#0B2A5A", "Large-eddy, finer mesh"), (LE, BRIGHT, "Large-eddy"), (RS, "#8B5CB8", "Reynolds-stress"), (KE, ORANGE, "k–ε")): h = C[n]["dp_t"]; a.plot(h["t"], h["dp"], color=c, label=t)
    a.axhline(R["dp_exp"], color=NAVY, ls=":", lw=1.3); a.text(2.2, R["dp_exp"] + 14, "measured", color=NAVY, fontsize=9.5, ha="right"); a.set_ylim(0, 1100); a.set_xlabel("Time in the run (s)"); a.set_ylabel("Pressure drop (Pa)"); a.legend(loc="lower right"); a.set_title("(b) Settling of the solution", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig4-cut")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4"]): globals()[q](); print(q)
