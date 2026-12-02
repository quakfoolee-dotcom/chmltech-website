"""Figures for the jacket heat transfer paper (Chmltech Online Journal, Vol. 106, Issue 26).
Data: content/journal/proc/models/jacket/results.json and validation.json (summarise.py, validate.py) and the solved
fields in assets/data/cfd/jacket/<jacket>.json (export.py).  Usage: python3 jacket_figs.py"""
import json, math, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Wedge, FancyArrowPatch
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "jacket"))
sys.path.insert(0, MODEL)
import jacket as J

style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations"
INK2 = "#4A5568"
STEEL, WATER = "#C9D3E0", "#EAF3FA"
plt.rcParams["axes.axisbelow"] = True
plt.rcParams["text.parse_math"] = False
RES = json.load(open(os.path.join(MODEL, "results.json")))
VAL = json.load(open(os.path.join(MODEL, "validation.json")))
DATA = os.path.normpath(os.path.join(HERE, "..", "..", "..", "assets", "data", "cfd", "jacket"))
FAMS = ["plain", "dimple", "halfpipe"]
NAME = {"plain": "Plain jacket,\nspiral baffle", "dimple": "Dimple jacket", "halfpipe": "Half-pipe coil"}
NAME1 = {"plain": "Plain jacket (spiral baffle)", "dimple": "Dimple jacket", "halfpipe": "Half-pipe coil jacket"}
COL = {"plain": BLUE, "dimple": GREEN_D, "halfpipe": ORANGE}


def load(fam):
    return json.load(open(os.path.join(DATA, fam + ".json")))


def arr(a):
    return np.array([[np.nan if v is None else v for v in row] for row in a], float)


def filled(Z):
    """NaN cells (outside the fluid) take the nearest fluid value, so a clipped colour map has clean edges."""
    from scipy.ndimage import distance_transform_edt
    bad = ~np.isfinite(Z)
    if not bad.any(): return Z
    idx = distance_transform_edt(bad, return_distances=False, return_indices=True)
    return Z[tuple(idx)]


def dim(ax, x0, y0, x1, y1, label, off=(0, 0), ha="center", va="center", fs=8.8):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], label, ha=ha, va=va, color=NAVY, fontsize=fs)


# ---- Figure 1: the three jackets and the domains solved -------------------------------------------------------------
def fig1_geometry():
    fig = plt.figure(figsize=(9.4, 5.3))
    mm = 1000
    # (a) plain jacket with spiral baffle, section through the wall (wall along x, outward up)
    a = fig.add_axes([0.0, 0.53, 1.0, 0.42])
    W, G, T, B = J.PJ_PITCH * mm, J.PJ_GAP * mm, J.WALL_T * mm, J.PJ_BAFFLE_T * mm
    x0, x1 = -0.55 * W, 1.55 * W
    a.add_patch(Rectangle((x0, -T), x1 - x0, T, fc=STEEL, ec=INK2, lw=0.8))
    a.add_patch(Rectangle((x0, G), x1 - x0, 6, fc=STEEL, ec=INK2, lw=0.8))
    for xb in (-B, W, 2 * W + B):
        a.add_patch(Rectangle((xb - (0 if xb < W else 0), 0), B, G, fc=INK2, ec=INK2))
    for xc in (-W / 2 - B, W / 2, 1.5 * W + B):
        a.add_patch(Rectangle((xc - W / 2, 0), W, G, fc=WATER, ec="none", zorder=0))
    a.add_patch(Rectangle((0, 0), W, G, fc="#CFE6F5", ec=BLUE, lw=1.2, ls=(0, (4, 3)), zorder=0.5))
    for xc in (-W / 2 - B / 2, W / 2, 1.5 * W + B):
        a.plot(xc, G / 2, marker="o", ms=9, mfc="white", mec=NAVY, mew=1.0); a.plot(xc, G / 2, marker=".", ms=4, color=NAVY)
    a.text(W / 2 + 14, G / 2, "Solved channel\n(flow out of the page)", ha="left", va="center", fontsize=8.6, color=BLUE)
    a.text(x0 + 4, -T / 2, f"Vessel wall, {T:.0f} mm stainless (heated face of the channel)", ha="left", va="center", fontsize=8.4, color=NAVY)
    a.text(x0 + 4, G + 3, "Jacket shell (adiabatic)", ha="left", va="center", fontsize=8.4, color=NAVY)
    dim(a, 0, G + 18, W, G + 18, f"Baffle pitch {W:.0f} mm", off=(0, 7))
    dim(a, W + 0.08 * W + B, 0, W + 0.08 * W + B, G, f"Gap {G:.0f} mm", off=(6, 0), ha="left")
    a.annotate(f"Spiral baffle, {B:.0f} mm", xy=(W + B / 2, G * 0.8), xytext=(W + 0.35 * W, G + 18), fontsize=8.4, color=NAVY,
               ha="left", va="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7))
    a.set_xlim(x0, x1); a.set_ylim(-T - 6, G + 34); a.set_aspect("equal"); a.axis("off")
    a.set_title("(a) Plain jacket with a spiral baffle: section through the wall, vessel below", fontsize=10.2, loc="left")
    # (b) half-pipe coil: section through the wall
    b = fig.add_axes([0.0, 0.02, 0.50, 0.44])
    R, P, Tp = J.HP_R * mm, J.HP_PITCH * mm, J.HP_WALL * mm
    xb0, xb1 = -1.5 * P, 1.5 * P
    b.add_patch(Rectangle((xb0, -T), xb1 - xb0, T, fc=STEEL, ec=INK2, lw=0.8))
    for k in (-1, 0, 1):
        c = k * P
        b.add_patch(Wedge((c, 0), R + Tp, 0, 180, width=Tp, fc=STEEL, ec=INK2, lw=0.8))
        b.add_patch(Wedge((c, 0), R, 0, 180, fc="#CFE6F5" if k == 0 else WATER, ec=BLUE if k == 0 else "none", lw=1.2,
                          ls=(0, (4, 3)), zorder=0.5))
        b.plot(c, R * 0.42, marker="o", ms=8, mfc="white", mec=NAVY, mew=1.0); b.plot(c, R * 0.42, marker=".", ms=4, color=NAVY)
    dim(b, -R, -T - 8, R, -T - 8, f"ID {2 * R:.1f} mm", off=(0, -6))
    dim(b, 0, R + Tp + 10, P, R + Tp + 10, f"Pitch {P:.1f} mm", off=(0, 7))
    b.annotate(f"Weld gap {J.HP_WELD_GAP * mm:.0f} mm", xy=(P / 2, -T / 2), xytext=(P / 2 + 12, -T - 20),
               fontsize=8.2, color=NAVY, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7), ha="left", va="center")
    b.text(xb0, -T - 22, "Flat side on the vessel: heated; arc: adiabatic", ha="left", va="center", fontsize=8.2, color=INK2)
    b.set_xlim(xb0, xb1); b.set_ylim(-T - 30, R + 40); b.set_aspect("equal"); b.axis("off")
    b.set_title("(b) Half-pipe coil, 3 in. Sch 10S", fontsize=10.2, loc="left")
    # (c) dimple jacket: plan view of the weld posts and the periodic cell
    c = fig.add_axes([0.53, 0.02, 0.47, 0.44])
    Pd, rp = J.DJ_PITCH * mm, J.DJ_POST_D / 2 * mm
    Wc, Lc = Pd * math.sqrt(3), 2 * Pd
    c.add_patch(Rectangle((-0.9 * Lc, -0.25 * Wc), 2.5 * Lc, 1.5 * Wc, fc=WATER, ec="none", zorder=0))
    c.add_patch(Rectangle((0, 0), Lc, Wc, fc="#CFE6F5", ec=BLUE, lw=1.2, ls=(0, (4, 3)), zorder=0.5))
    import case as CASE
    cell = CASE.spec("dimple", "coarse")["posts"]          # (across, along) in m, the posts of the solved cell
    for i in range(-1, 3):
        for j in range(-1, 3):
            for (px_, pz_) in cell:
                px, py = pz_ * mm + i * Lc, px_ * mm + j * Wc
                if -0.9 * Lc - rp < px < 1.6 * Lc + rp and -0.25 * Wc - rp < py < 1.25 * Wc + rp:
                    c.add_patch(Circle((px, py), rp, fc=INK2, ec="none", zorder=1))
    c.annotate("", xy=(1.55 * Lc, 1.33 * Wc), xytext=(1.05 * Lc, 1.33 * Wc), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2, mutation_scale=10))
    c.text(1.05 * Lc, 1.33 * Wc + 9, "Flow", ha="left", va="bottom", fontsize=8.6, color=NAVY)
    dim(c, 0, -0.33 * Wc, Lc, -0.33 * Wc, f"{Lc:.0f} mm", off=(0, -7))
    dim(c, -0.06 * Lc, 0, -0.06 * Lc, Wc, f"{Wc:.0f} mm", off=(-6, 0), ha="right")
    c.text(Lc / 2, Wc / 2, "Solved\ncell", ha="center", va="center", fontsize=8.6, color=BLUE, zorder=2,
           bbox=dict(fc="#CFE6F5", ec="none", pad=1))
    c.text(-0.9 * Lc, -0.52 * Wc, f"Weld posts {J.DJ_POST_D * mm:.0f} mm, triangular pitch {Pd:.0f} mm; gap {J.DJ_GAP * mm:.0f} mm",
           ha="left", va="center", fontsize=8.2, color=INK2)
    c.set_xlim(-0.9 * Lc, 1.6 * Lc); c.set_ylim(-0.6 * Wc, 1.5 * Wc); c.set_aspect("equal"); c.axis("off")
    c.set_title("(c) Dimple jacket, plan view of the wall", fontsize=10.2, loc="left")
    fig.set_dpi(170)
    save(fig, SLUG, "fig1-geometry")


# ---- Figure 2: validation ------------------------------------------------------------------------------------------------
def fig2_validation():
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.9), gridspec_kw=dict(width_ratios=[1.05, 1]))
    a = axs[0]
    lab = dict(pipe="Circular pipe, Nu = 3.657", plates_one="Plates, one wall heated, Nu = 4.861", plates_two="Plates, both heated, Nu = 7.541")
    for k, c, m in (("pipe", BLUE, "o"), ("plates_one", GREEN_D, "s"), ("plates_two", ORANGE, "^")):
        rows = VAL[k]
        a.plot([r["cells"] for r in rows], [abs(r["error"]) * 100 for r in rows], marker=m, color=c, label=lab[k])
    a.set_xscale("log"); a.set_yscale("log")
    a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%")); a.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    a.set_xlabel("Cells in the cross-section (log scale)"); a.set_ylabel("|Error| in Nu against the exact value")
    a.legend(fontsize=8.2, loc="upper right"); a.set_title("(a) Laminar flow, exact velocity profile", loc="left", fontsize=10.2)
    b = axs[1]
    v = RES["validation"]
    labels = ["CFD, k–ω SST", "Gnielinski", "Dittus–Boelter"]
    vals = [v["Nu_cfd"], v["Nu_gnielinski"], v["Nu_db"]]
    b.barh(range(3), vals, color=[BLUE, NAVY, GREY], height=0.6)
    for i, x in enumerate(vals): b.text(x + 10, i, f"{x:,.0f}", va="center", fontsize=9, color=NAVY)
    b.set_yticks(range(3)); b.set_yticklabels(labels); b.invert_yaxis()
    b.set_xlim(0, max(vals) * 1.22); b.set_xlabel("Nusselt number")
    b.text(0.02, -0.27, f"Friction factor: CFD {v['f_cfd']:.4f}, Petukhov {v['f_petukhov']:.4f}", transform=b.transAxes, fontsize=8.6, color=INK2)
    b.set_title(f"(b) Turbulent pipe, Re = {v['Re']:,.0f}, Pr = {J.PR:.2f}", loc="left", fontsize=10.2)
    b.grid(axis="y", visible=False)
    fig.subplots_adjust(wspace=0.42)
    save(fig, SLUG, "fig2-validation")


def field(ax, x, y, Z, cmap, vmin, vmax, aspect="equal"):
    pc = ax.pcolormesh(x, y, Z, cmap=cmap, vmin=vmin, vmax=vmax, shading="gouraud", rasterized=True)
    ax.set_aspect(aspect); ax.grid(False)
    return pc


# ---- Figure 3: plain jacket channel ---------------------------------------------------------------------------------
def fig3_plain():
    d = load("plain")
    x, y = np.array(d["x"]) * 1000, np.array(d["y"]) * 1000
    sp, th = arr(d["speed"]), arr(d["theta"])
    fig = plt.figure(figsize=(9.4, 5.4))
    a1 = fig.add_axes([0.07, 0.69, 0.80, 0.23]); a2 = fig.add_axes([0.07, 0.39, 0.80, 0.23]); a3 = fig.add_axes([0.07, 0.08, 0.80, 0.22])
    p1 = field(a1, x, y, sp / d["ub"], "Blues", 0, 1.3, aspect="auto"); p2 = field(a2, x, y, th, "YlOrRd", 0, 1.15, aspect="auto")
    for a, p, lab, t in ((a1, p1, "u / mean u", "(a) Speed over the mean speed (vessel wall, heated, along the bottom)"),
                         (a2, p2, "θ / bulk θ", "(b) Temperature excess over the wall, over its bulk value")):
        a.plot([x[0], x[-1]], [0, 0], color=NAVY, lw=3, solid_capstyle="butt", clip_on=False)
        a.set_ylabel("Gap (mm)"); a.set_title(t, loc="left", fontsize=10.2); a.set_xlim(x[0], x[-1])
        a.set_yticks([0, 25, 50]); a.tick_params(labelbottom=False)
        cax = fig.add_axes([0.89, a.get_position().y0, 0.015, a.get_position().height])
        cb = fig.colorbar(p, cax=cax); cb.set_label(lab, fontsize=8.6); cb.ax.tick_params(labelsize=8)
    hx, hh = np.array(d["wall_x"]) * 1000, np.array(d["wall_h"])
    hmean = RES["cases"][d["case"]]["h"]
    a3.plot(hx, hh, color=COL["plain"]); a3.axhline(hmean, color=NAVY, lw=1, ls=(0, (4, 3)))
    a3.text(x[-1] - 3, hmean * 1.04, f"Mean {hmean:,.0f} W/m²K", ha="right", va="bottom", fontsize=8.6, color=NAVY)
    a3.set_xlim(x[0], x[-1]); a3.set_ylim(0, hh.max() * 1.25); a3.set_xlabel("Distance across the channel, baffle to baffle (mm)")
    a3.set_ylabel("Local h (W/m²K)"); a3.set_title("(c) Local coefficient on the vessel wall", loc="left", fontsize=10.2)
    save(fig, SLUG, "fig3-plain-channel")


# ---- Figure 4: half-pipe ----------------------------------------------------------------------------------------------
def fig4_halfpipe():
    d = load("halfpipe")
    x, y = np.array(d["x"]) * 1000, np.array(d["y"]) * 1000
    sp, th = arr(d["speed"]), arr(d["theta"])
    fig = plt.figure(figsize=(9.4, 4.4))
    a1 = fig.add_axes([0.02, 0.50, 0.36, 0.40]); a2 = fig.add_axes([0.02, 0.04, 0.36, 0.40])
    p1 = field(a1, x, y, filled(sp) / d["ub"], "Blues", 0, 1.3); p2 = field(a2, x, y, filled(th), "YlOrRd", 0, 1.15)
    R = J.HP_R * 1000
    for a, p in ((a1, p1), (a2, p2)):
        clip = Wedge((0, 0), R, 0, 180, transform=a.transData, fc="none", ec="none"); a.add_patch(clip); p.set_clip_path(clip)
    for a, p, lab, t in ((a1, p1, "u / mean u", "(a) Speed"), (a2, p2, "θ / bulk θ", "(b) Temperature excess")):
        tt = np.linspace(0, math.pi, 100); a.plot(R * np.cos(tt), R * np.sin(tt), color=INK2, lw=1.0); a.plot([-R, R], [0, 0], color=NAVY, lw=2.2)
        a.axis("off"); a.set_title(t, loc="left", fontsize=10.2); a.set_xlim(-R * 1.02, R * 1.02); a.set_ylim(-3, R * 1.03)
        cax = fig.add_axes([0.39, a.get_position().y0 + 0.02, 0.012, a.get_position().height - 0.04])
        cb = fig.colorbar(p, cax=cax); cb.set_label(lab, fontsize=8.4); cb.ax.tick_params(labelsize=8)
    a2.text(0, -3, "Vessel wall (heated)", ha="center", va="top", fontsize=8.2, color=NAVY)
    a3 = fig.add_axes([0.54, 0.14, 0.44, 0.72])
    hx, hh = np.array(d["wall_x"]) * 1000, np.array(d["wall_h"])
    hmean = RES["cases"][d["case"]]["h"]
    a3.plot(hx, hh, color=COL["halfpipe"]); a3.axhline(hmean, color=NAVY, lw=1, ls=(0, (4, 3)))
    a3.text(0, hmean * 1.03, f"Mean {hmean:,.0f} W/m²K", ha="center", va="bottom", fontsize=8.6, color=NAVY)
    a3.set_xlim(-R, R); a3.set_ylim(0, hh.max() * 1.2)
    a3.set_xlabel("Position across the flat side (mm)"); a3.set_ylabel("Local h (W/m²K)")
    a3.set_title("(c) Local coefficient on the vessel wall", loc="left", fontsize=10.2)
    save(fig, SLUG, "fig4-half-pipe")


# ---- Figure 5: dimple cell ------------------------------------------------------------------------------------------
def fig5_dimple():
    d = load("dimple")
    x, z = np.array(d["x"]) * 1000, np.array(d["z"]) * 1000
    sp, ux, uz, hw = arr(d["speed"]), arr(d["ux"]), arr(d["uz"]), arr(d["wall_h"])
    fig = plt.figure(figsize=(9.4, 4.5))
    a1 = fig.add_axes([0.02, 0.10, 0.38, 0.78]); a2 = fig.add_axes([0.52, 0.10, 0.38, 0.78])
    # plot with the flow along the horizontal axis: arrays are [z][x]
    sp, hw = filled(sp), filled(hw)                     # posts are drawn over the filled field: no notches at the masked cells
    p1 = field(a1, z, x, sp.T / d["ub"], "Blues", 0, 2.0)
    s = 4
    Zg, Xg = np.meshgrid(z, x)
    a1.quiver(Zg[::s, ::s], Xg[::s, ::s], uz.T[::s, ::s], ux.T[::s, ::s], color=NAVY, scale=26, width=0.0035, headwidth=4)
    hm = np.nanmean(hw)
    p2 = field(a2, z, x, hw.T, "magma", 0, np.nanpercentile(hw, 98))
    for a, p, lab, t in ((a1, p1, "u / superficial u", "(a) Mid-gap speed and direction"), (a2, p2, "h (W/m²K)", "(b) Local h on the vessel wall")):
        for px, pz in d["posts"]:
            for dx in (-d["x"][-1], 0, d["x"][-1]):
                a.add_patch(Circle((pz * 1000, (px + dx) * 1000), d["post_r"] * 1000, fc="white", ec=INK2, lw=0.8))
        a.set_xlim(z[0], z[-1]); a.set_ylim(x[0], x[-1]); a.set_xlabel("Along the flow (mm)"); a.set_title(t, loc="left", fontsize=10.2)
        cax = fig.add_axes([a.get_position().x1 + 0.01, a.get_position().y0, 0.012, a.get_position().height])
        cb = fig.colorbar(p, cax=cax); cb.set_label(lab, fontsize=8.4); cb.ax.tick_params(labelsize=8)
    a1.set_ylabel("Across the flow (mm)")
    save(fig, SLUG, "fig5-dimple-cell")


# ---- Figure 6: h against the correlations -------------------------------------------------------------------------------
def fig6_comparison():
    D, C = RES["duty"], RES["correlations"]
    fig, ax = plt.subplots(figsize=(9.4, 4.2))
    keys = [("h_cfd", "CFD (finest mesh)", BLUE), ("h_gnielinski", "Gnielinski", NAVY), ("h_db", "Dittus–Boelter", GREY),
            ("h_curved", "Gnielinski × curvature factor", BRIGHT), ("h_post", "Value used in the Insights post", GREEN)]
    x = np.arange(3); w = 0.8 / len(keys)
    for i, (k, lab, c) in enumerate(keys):
        vals = []
        for fam in FAMS:
            if k == "h_curved": vals.append(C[fam].get("h_gnielinski_curved"))
            else: vals.append(D[fam][k])
        xs = x - 0.4 + w * (i + 0.5)
        ax.bar(xs, [v or 0 for v in vals], w * 0.92, color=c, label=lab)
        for xx, v in zip(xs, vals):
            if v: ax.text(xx, v + 70, f"{v:,.0f}", ha="center", va="bottom", fontsize=7.6, color=NAVY, rotation=90)
    ax.set_xticks(x); ax.set_xticklabels([NAME1[f] for f in FAMS]); ax.set_ylabel("Jacket-side h (W/m²K)")
    ax.set_ylim(0, max(D[f]["h_cfd"] for f in FAMS) * 1.5); ax.legend(fontsize=8.4, loc="upper left", ncol=2)
    ax.grid(axis="x", visible=False)
    save(fig, SLUG, "fig6-h-comparison")


# ---- Figure 7: mesh study --------------------------------------------------------------------------------------------
def fig7_mesh():
    M = RES["mesh_study"]
    fams = [f for f in FAMS if f in M]
    fig, axs = plt.subplots(1, len(fams), figsize=(9.4, 3.6))
    axs = np.atleast_1d(axs)
    for a, fam in zip(axs, fams):
        L = M[fam]["levels"]; n = [r["cells"] for r in L]; v = [r["Nu"] for r in L]
        a.plot(n, v, "o-", color=COL[fam])
        rising = v[-1] >= v[0]          # labels up and to the side the line does not pass through
        for nn, vv in zip(n, v):
            a.annotate(f"{vv:.1f}", (nn, vv), textcoords="offset points", xytext=(-7, 5) if rising else (7, 5),
                       ha="right" if rising else "left", va="bottom", fontsize=8.4, color=NAVY)
        g = M[fam]["gci"]["Nu"]
        if g.get("extrapolated"):
            a.axhline(g["extrapolated"], color=GREY, lw=1, ls=(0, (4, 3)))
            a.text(n[0], g["extrapolated"], f" Extrapolated {g['extrapolated']:.1f}", fontsize=8, color=INK2, va="bottom")
        a.set_xscale("log"); a.xaxis.set_major_locator(FixedLocator(n)); a.xaxis.set_minor_locator(NullLocator())
        a.xaxis.set_major_formatter(FuncFormatter(lambda q, _: f"{q / 1000:,.0f}k")); a.set_xlim(n[0] / 1.5, n[-1] * 1.5)
        allv = v + ([g["extrapolated"]] if g.get("extrapolated") else [])
        lo, hi = min(allv), max(allv); pad = max(hi - lo, 0.02 * hi)
        a.set_ylim(lo - 0.3 * pad, hi + 0.5 * pad)
        a.set_title(NAME1[fam], fontsize=10, loc="left"); a.set_xlabel("Cells (log scale)")
    axs[0].set_ylabel("Nusselt number on Dh")
    fig.subplots_adjust(wspace=0.38)
    save(fig, SLUG, "fig7-mesh-study")


# ---- Figure 8: overall coefficient and capacity -----------------------------------------------------------------------
def fig8_duty():
    D = RES["duty"]
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 3.9))
    x = np.arange(3); w = 0.36
    for a, (kc, kp, lab, fmt) in zip(axs, (("u_cfd", "u_post", "Overall U (W/m²K)", "{:.0f}"), ("q_cfd", "q_post", "Heat removed at the batch temperature (kW)", "{:.0f}"))):
        vc = [D[f][kc] for f in FAMS]; vp = [D[f][kp] for f in FAMS]
        a.bar(x - w / 2, vc, w * 0.92, color=BLUE, label="CFD jacket coefficient, effective area")
        a.bar(x + w / 2, vp, w * 0.92, color=GREEN, label="Insights post")
        for xx, v in zip(list(x - w / 2) + list(x + w / 2), vc + vp):
            a.text(xx, v * 1.01, fmt.format(v), ha="center", va="bottom", fontsize=8.4, color=NAVY)
        a.set_xticks(x); a.set_xticklabels([NAME[f] for f in FAMS], fontsize=9); a.set_ylabel(lab)
        a.set_ylim(0, max(vc + vp) * 1.3); a.grid(axis="x", visible=False)
    axs[0].legend(fontsize=8.2, loc="upper left")
    fig.subplots_adjust(wspace=0.32)
    save(fig, SLUG, "fig8-duty")


# ---- live version of Figure 6 (content/journal/live/jkt26.html; assets/js/jkt26.js) -------------------------------------
def live_html():
    D, C = RES["duty"], RES["correlations"]
    out = dict(jackets={}, animScale=0.05)
    def r(a, d=3): return [[None if (v is None or not np.isfinite(v)) else round(float(v), d) for v in row] for row in a]
    hmax = 0
    for fam in FAMS:
        d = load(fam); du = D[fam]; c = C[fam]
        bars = [dict(label="CFD", v=du["h_cfd"], c=BLUE), dict(label="Gnielinski", v=c["h_gnielinski"], c=NAVY),
                dict(label="Dittus–Boelter", v=c["h_db"], c=GREY)]
        if c.get("h_gnielinski_curved"): bars.append(dict(label="Gnielinski × curvature", v=c["h_gnielinski_curved"], c=BRIGHT))
        bars.append(dict(label="Insights post", v=du["h_post"], c=GREEN))
        hmax = max(hmax, max(b["v"] for b in bars))
        j = dict(bars=bars, u_cfd=du["u_cfd"], u_post=du["u_post"], q_cfd=du["q_cfd"], q_post=du["q_post"], v=du["v"], re=du["Re"],
                 dp=du["dp_per_m"])
        if fam in ("plain", "halfpipe"):
            x, y = np.array(d["x"]), np.array(d["y"])
            sp = arr(d["speed"]) / d["ub"]; th = arr(d["theta"])
            j.update(kind="rect" if fam == "plain" else "half", exaggerate=2 if fam == "plain" else 1,
                     grid=dict(nu=len(x), nv=len(y), u0=float(x[0]), u1=float(x[-1]), v0=float(y[0]), v1=float(y[-1])),
                     caption="Cross-section, with the heated vessel wall along the bottom",
                     fields=dict(speed=dict(button="Speed", label="Speed over the mean speed", cmap="Blues", lo=0, hi=1.3, lo_label="0", hi_label="1.3",
                                            data=r(sp, 3)),
                                 theta=dict(button="Temperature", label="Temperature excess over the wall, over its bulk value", cmap="YlOrRd", lo=0, hi=1.3,
                                            lo_label="0 (wall)", hi_label="1.3", data=r(th, 3))))
            j["note"] = {"plain": "One channel of the spiral baffle. The coefficient falls near the baffles, where the water is slow (side view: the tracers slow down near the walls); the baffle strips themselves are cooled only through the wall.",
                         "halfpipe": "The flat side on the vessel is heated; the arc is not. The coefficient is highest in the middle of the flat side and falls into the corners."}[fam]
        else:
            x, z = np.array(d["x"]), np.array(d["z"])
            sx = slice(None, None, 2); sz = slice(None, None, 2)
            xs, zs = x[sx], z[sz]
            sp = arr(d["speed"])[sz, sx] / d["ub"]; ux = arr(d["ux"])[sz, sx]; uz = arr(d["uz"])[sz, sx]; hw = arr(d["wall_h"])[sz, sx]
            hi = float(np.nanpercentile(hw, 98))
            j.update(kind="dimple", grid=dict(nu=len(zs), nv=len(xs), u0=float(zs[0]), u1=float(zs[-1]), v0=float(xs[0]), v1=float(xs[-1])),
                     caption="Dimple cell from outside, flow left to right (mid-gap)",
                     posts=[[pz, px] for px, pz in d["posts"]], post_r=d["post_r"],
                     uu=r(uz.T, 3), vv=r(ux.T, 3),
                     fields=dict(speed=dict(button="Speed and tracers", label="Speed mid-gap over the superficial speed", cmap="Blues", lo=0, hi=2.0,
                                            lo_label="0", hi_label="2", data=r(sp.T, 3)),
                                 h=dict(button="Local h on the wall", label="Local h on the vessel wall, W/m²K", cmap="magma", lo=0, hi=hi,
                                        lo_label="0", hi_label=f"{hi:,.0f}", data=r(hw.T, 0))))
            j["note"] = "The posts break up the flow: the water speeds up between them and leaves slow wakes behind. The coefficient is highest in the fast lanes between the rows of posts and lowest in the wakes."
        out["jackets"][fam] = j
    out["hmax"] = hmax * 1.12
    tabs = "".join(f'<button type="button" class="j26-tab" data-j="{f}" aria-pressed="{"true" if f == "plain" else "false"}">{NAME1[f]}</button>' for f in FAMS)
    tabs += '<button type="button" class="j26-tab" data-j="all" aria-pressed="false">Compare all</button>'
    out["note_all"] = ("The dimple cell has the highest coefficient but, as an idealized cell, the least certain one (at least ±20%); "
                       "the two straight channels are within a few percent of Gnielinski. All three end within 11% of the post's overall coefficient.")
    html = (f'<link rel="stylesheet" href="../assets/css/jkt26.css">\n<div class="j26" id="j26" hidden>\n'
            f'<div class="j26-tabs" role="group" aria-label="Choose a jacket">{tabs}</div>\n'
            '<div class="j26-fields" id="j26-fields" role="group" aria-label="Choose the field shown"></div>\n'
            '<div class="j26-body"><div><canvas id="j26-canvas" class="j26-canvas" width="640" height="380" role="img" aria-label="Solved section of the chosen jacket"></canvas>'
            '<div class="j26-keyrow"><span id="j26-klo"></span><span class="j26-key" id="j26-key"></span><span id="j26-khi"></span></div><div class="j26-kname" id="j26-kname"></div></div>\n'
            '<div class="j26-side"><h4>Jacket-side h (W/m²K)</h4><svg id="j26-bars" class="j26-bars" viewBox="0 0 340 140" role="img" aria-label="Jacket-side coefficient from CFD, correlations and the post"></svg>\n'
            '<div class="j26-read" aria-live="polite"><div><b id="j26-l-u">U, CFD / post (W/m²K)</b><span id="j26-v-u"></span></div><div><b id="j26-l-q">Capacity, CFD / post (kW)</b><span id="j26-v-q"></span></div>'
            '<div><b>Water</b><span id="j26-v-v"></span></div><div><b>Pressure gradient</b><span id="j26-v-dp"></span></div></div>\n'
            '<p class="j26-note" id="j26-note"></p></div></div>\n'
            f'<script type="application/json" id="j26-data">{json.dumps(out, separators=(",", ":"), ensure_ascii=False)}</script>\n'
            '</div>\n<script src="../assets/js/jkt26.js" defer></script>\n')
    p = os.path.join(HERE, "..", "live", "jkt26.html")
    open(p, "w", encoding="utf-8").write(html)
    return p


if __name__ == "__main__":
    fig1_geometry(); fig2_validation(); fig3_plain(); fig4_halfpipe(); fig5_dimple(); fig6_comparison(); fig7_mesh(); fig8_duty(); live_html()
    print("figures written")
