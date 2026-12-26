"""Figures for the mixing tee paper (Chmltech Online Journal). Usage: python3 mixtee_figs.py"""
import glob, json, os, sys
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "mixtee"); sys.path.insert(0, MOD)
SLUG = "temperature-swings-at-a-mixing-tee-what-steady-cfd-cannot-see"
R = json.load(open(MOD + "/results.json")); FN = R["fine"]; CO = R["coarse"]; ST = R["urans"]; CM = "RdYlBu_r"
TEE = [(-.3, -.07), (1.45, -.07), (1.45, .07), (.05, .07), (.05, .3), (-.05, .3), (-.05, .07), (-.3, .07)]
def arrow(ax, a, b, c=NAVY, lw=1.6, ms=12): ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0))
def plane(xyz, T):
    from scipy.interpolate import griddata
    gx, gy = np.meshgrid(np.arange(-.3, 1.45, .0025), np.arange(-.07, .3, .0025)); v = griddata(xyz[:, :2], T, (gx, gy), method="linear"); return np.where((abs(gy) > .07) & (abs(gx) > .05), np.nan, v), gx, gy
def outline(a): a.plot(*zip(*TEE[1:3]), color="none"); [a.plot(*zip(*s), color=NAVY, lw=1.6) for s in ([(-.3, -.07), (1.45, -.07)], [(1.45, .07), (.05, .07), (.05, .3)], [(-.05, .3), (-.05, .07), (-.3, .07)])]
def fig1():
    fig, ax = plt.subplots(3, 1, figsize=(10.4, 8.2), constrained_layout=True); s = dict(xyz=np.load(f"{MOD}/cases/{ST['name']}/mid_xyz.npy"), T=np.load(sorted(glob.glob(f"{MOD}/cases/{ST['name']}/mid_[0-9]*.npy"))[-1])[:, 0]); x = np.load(f"{MOD}/cases/{FN['name']}/mid_xyz.npy"); fr = sorted(glob.glob(f"{MOD}/cases/{FN['name']}/mid_[0-9]*.npy")); mean = np.mean([np.load(f)[:, 0] for f in fr], 0)
    for a, (xyz, T, t) in zip(ax, ((s["xyz"], s["T"], "(a) Steady CFD: one fixed answer"), (x, np.load(fr[-1])[:, 0], "(b) Time-resolved CFD: one instant"), (x, mean, "(c) Time-resolved CFD: average over the run"))):
        v, gx, gy = plane(xyz, T); im = a.imshow(np.clip(v, 0, 1), extent=(-.3, 1.45, -.07, .3), origin="lower", cmap=CM, vmin=0, vmax=1, aspect="equal", interpolation="bilinear"); outline(a); a.axis("off"); a.set_title(t, loc="left"); arrow(a, (-.42, 0), (-.31, 0), BLUE, 2.4); arrow(a, (0, .4), (0, .31), ORANGE, 2.4); a.set_xlim(-.62, 1.47); a.set_ylim(-.12, .41); a.text(-.44, 0, "cold, 19 °C\n9 L/s", ha="right", va="center", fontsize=9.5); a.text(.025, .36, "hot, 36 °C, 6 L/s", va="center", fontsize=9.5)
        for q in (2, 4, 6, 8, 10): a.plot([q * .14] * 2, [-.07, -.085], color=GREY, lw=1); a.text(q * .14, -.092, str(q), ha="center", va="top", fontsize=9, color="#4A5568")
    ax[2].text(-.3, -.092, "Distance in pipe diameters:", ha="left", va="top", fontsize=9, color="#4A5568"); cb = fig.colorbar(im, ax=ax, shrink=.6, pad=.01); cb.set_label("T*, 0 = cold inlet, 1 = hot inlet"); save(fig, SLUG, "fig1-tee")
A = ((0, "(a) Top"), (90, "(b) Side"), (180, "(c) Bottom"), (270, "(d) Other side"))
def lines(key, ekey, eb, name, yl, ym, rans=True):
    fig, ax = plt.subplots(2, 2, figsize=(10.4, 6.6), sharex=True, sharey=True)
    for a, (g, t) in zip(ax.ravel(), A):
        for o, c, l, ls in ((FN, BRIGHT, "Time-resolved, finer mesh", "-"), (CO, GREEN_D, "Time-resolved, coarse mesh", "-"), (ST, ORANGE, "Steady CFD", "--")): p = [q for q in o["pts"] if q["a"] == g]; a.plot([q["x"] for q in p], [q[key] for q in p], ls, color=c, marker="o", ms=3.5, label=l, lw=2)
        p = [q for q in FN["pts"] if q["a"] == g and q[ekey] is not None]; a.errorbar([q["x"] for q in p], [q[ekey] for q in p], yerr=eb, fmt="s", color=NAVY, ms=6, capsize=3, lw=1.3, label="Measured", zorder=5); a.set_title(t, loc="left"); a.set_ylim(*ym)
        if key == "mean": a.axhline(.4, color=GREY, ls=":", lw=1.1)
    [a.set_xlabel("Distance from the tee (main pipe diameters)") for a in ax[1]]; [a.set_ylabel(yl) for a in ax[:, 0]]; h, l = ax[0][0].get_legend_handles_labels(); fig.legend(h, l, ncol=4, loc="upper center", bbox_to_anchor=(.5, 1.03), fontsize=9.5); fig.tight_layout(rect=(0, 0, 1, .98)); save(fig, SLUG, name)
def fig2(): lines("mean", "em", .035, "fig2-mean", "Mean T* near the wall", (-.03, .85))
def fig3(): lines("rms", "er", .005, "fig3-rms", "RMS of T* near the wall", (-.01, .27))
def fig4():
    fig, ax = plt.subplots(1, 3, figsize=(10.8, 4.1), gridspec_kw=dict(width_ratios=[1.25, 1, 1])); a = ax[0]; t = FN["trace"]; a.plot(t["t"], t["T"], color=BRIGHT, lw=1.4); a.axhline([q["mean"] for q in ST["pts"] if q["x"] == 2 and q["a"] == 90][0], color=ORANGE, ls="--", lw=1.6); a.text(.08, .955, "dashed: steady CFD", color="#B45309", fontsize=9); a.set_xlabel("Time (s)"); a.set_ylabel("T* at the side wall, 2 diameters"); a.set_ylim(-.05, 1.02); a.set_xlim(0, 6); a.set_title("(a) What the wall sees", loc="left")
    a = ax[1]
    for o, c, l in ((FN, BRIGHT, "Finer mesh"), (CO, GREEN_D, "Coarse mesh")): s = o["spec"]; f = np.array(s["f"]); P = np.array(s["P"]); a.semilogx(f[1:], f[1:] * P[1:] * 1e3, color=c, label=l)
    a.axvspan(3, 4, color="#DCE4EE", zorder=0, label="Measured peak"); a.set_xlabel("Frequency (Hz)"); a.set_ylabel("Frequency × power density (×10⁻³)"); a.legend(fontsize=9, loc="upper left"); a.set_ylim(0, None); a.set_ylim(0, a.get_ylim()[1] * 1.25); a.set_title("(b) How fast it swings", loc="left"); a.set_xticks([.3, 1, 3, 10], ["0.3", "1", "3", "10"])
    a = ax[2]; h = R["hand"]; a.semilogx(h["f"], 100 * np.array(h["ss"]), color=BLUE, label="Stainless steel"); a.semilogx(h["f"], 100 * np.array(h["cs"]), color=GREEN_D, label="Carbon steel"); a.semilogx(h["f"], 100 * np.array(h["ss5"]), "--", color=BLUE, label="Stainless, 5× velocity"); a.axvspan(3, 4, color="#DCE4EE", zorder=0); a.set_ylim(0, 100); a.set_xlabel("Frequency (Hz)"); a.set_ylabel("Swing reaching the metal (%)"); a.legend(fontsize=9); a.set_xticks([.01, .1, 1, 10], ["0.01", "0.1", "1", "10"]); a.set_title("(c) How much gets through", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig4-swing")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4"]): globals()[q](); print(q)
