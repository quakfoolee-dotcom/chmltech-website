"""Figures for the stirred-reactor CFD paper (Chmltech Online Journal, Vol. 106, Issue 24).
Data: content/journal/proc/models/stirred/results.json and assets/data/cfd/stirred/<impeller>.json, written by
summarise.py and export.py.  Usage: python3 stirred_figs.py"""
import json, math, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Wedge
from matplotlib.collections import PolyCollection
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "stirred"))
sys.path.insert(0, MODEL)
import reactor as R, geometry as G

style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers"
INK2 = "#4A5568"
plt.rcParams["axes.axisbelow"] = True
plt.rcParams["text.parse_math"] = False
RES = json.load(open(os.path.join(MODEL, "results.json"))) if os.path.exists(os.path.join(MODEL, "results.json")) else {}
DATA = os.path.normpath(os.path.join(HERE, "..", "..", "..", "assets", "data", "cfd", "stirred"))
IMPS = ["rushton", "pbt", "hydrofoil"]
COL = {"rushton": ORANGE, "pbt": BLUE, "hydrofoil": GREEN_D}


def fig1_geometry():
    fig = plt.figure(figsize=(9.4, 4.6))
    ax = fig.add_axes([0.0, 0.04, 0.34, 0.92])
    Rr = R.R
    ax.add_patch(Rectangle((-Rr, 0), 2 * Rr, R.H, fill=False, ec=NAVY, lw=1.8))
    ax.fill_between([-Rr, Rr], 0, R.H, color="#EAF3FA", zorder=0)
    for x0 in (-Rr, Rr - R.B):
        ax.add_patch(Rectangle((x0, 0.04), R.B, R.H - 0.04, fc="#C9D3E0", ec=INK2, lw=0.8))
    ax.add_patch(Rectangle((-R.R_SHAFT, R.C - 0.15), 2 * R.R_SHAFT, R.H + 0.3 - (R.C - 0.15), fc=NAVY, ec=NAVY))
    for xs in (-R.R_SHAFT, R.R_SHAFT):   # frictionless core below the shaft (axis of the mesh)
        ax.plot([xs, xs], [0, R.C - 0.15], color=NAVY, lw=0.9, ls=(0, (3, 2)))
    ax.text(R.R_SHAFT + 0.04, 0.12, "Core (slip)", ha="left", va="center", fontsize=7.8, color=INK2)
    w = R.RT["w"]
    ax.add_patch(Rectangle((-R.D / 2, R.C - w / 2), R.D / 4, w, fc=ORANGE, ec=NAVY, lw=0.8))
    ax.add_patch(Rectangle((R.D / 4, R.C - w / 2), R.D / 4, w, fc=ORANGE, ec=NAVY, lw=0.8))
    ax.plot([-R.RT["disc_r"], R.RT["disc_r"]], [R.C, R.C], color=NAVY, lw=2.2)
    ax.add_patch(Rectangle((-R.MRF_R, R.MRF_Z[0]), 2 * R.MRF_R, R.MRF_Z[1] - R.MRF_Z[0], fill=False, ec=BLUE, lw=1.1, ls=(0, (4, 3))))
    ax.text(R.R_SHAFT + 0.05, R.MRF_Z[1] + 0.04, "Rotating\n(MRF) zone", ha="left", va="bottom", color=BLUE, fontsize=8.4)
    def dim(x0, y0, x1, y1, label, off=(0, 0), ha="center", va="center"):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=9))
        ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], label, ha=ha, va=va, color=NAVY, fontsize=9)
    dim(-Rr, -0.16, Rr, -0.16, f"T = {R.T:.2f} m", off=(0, -0.12))
    dim(Rr + 0.14, 0, Rr + 0.14, R.H, f"H = T", off=(0.08, 0), ha="left")
    dim(-R.D / 2, R.C - w / 2 - 0.09, R.D / 2, R.C - w / 2 - 0.09, f"D = {R.D:.2f} m", off=(0.47, -0.15), va="top")
    dim(-0.86, 0, -0.86, R.C, f"C = T/3\n= {R.C:.2f} m", off=(0.05, -0.12), ha="left")
    ax.text(-Rr + R.B + 0.05, R.H * 0.8, "Baffle, B = T/12", ha="left", va="center", fontsize=8.4, color=NAVY, rotation=90)
    ax.text(0.12, R.H + 0.06, "Liquid surface (free-slip)", ha="left", va="bottom", fontsize=8.6, color=INK2)
    ax.set_xlim(-Rr - 0.35, Rr + 0.75); ax.set_ylim(-0.5, R.H + 0.45); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("(a) R-101, side view (Rushton shown)", fontsize=10.5, loc="left")
    # top views of the three impellers in their periodic sectors
    for j, imp in enumerate(IMPS):
        a = fig.add_axes([0.36 + j * 0.215, 0.12, 0.2, 0.74])
        sec = R.SECTOR[imp]
        a.add_patch(Circle((0, 0), Rr, fill=False, ec=NAVY, lw=1.4))
        a.add_patch(Wedge((0, 0), Rr, 0, sec, fc="#EAF3FA", ec="none"))
        for t in (0, sec):
            a.plot([0, Rr * math.cos(math.radians(t))], [0, Rr * math.sin(math.radians(t))], color=BLUE, lw=1.0, ls=(0, (4, 3)))
        for b in range(4):
            t = math.radians(R.BAFFLES[imp][0] + 90 * b)
            a.plot([(Rr - R.B) * math.cos(t), Rr * math.cos(t)], [(Rr - R.B) * math.sin(t), Rr * math.sin(t)], color=INK2, lw=2.6)
        tris = [np.array(tri)[:, :2] for tri in G.SURF[imp]()]
        tris = [p for p in tris if np.ptp(p[:, 0]) + np.ptp(p[:, 1]) > 1e-9]
        a.add_collection(PolyCollection(tris, fc=COL[imp], ec="none", alpha=0.9 if imp != "rushton" else 0.55, rasterized=True))
        if imp == "rushton":
            for k in range(6):
                t = math.radians(R.BLADES["rushton"][0] + 60 * k)
                a.plot([R.RT["blade_r0"] * math.cos(t), R.RT["blade_r1"] * math.cos(t)], [R.RT["blade_r0"] * math.sin(t), R.RT["blade_r1"] * math.sin(t)], color=NAVY, lw=2.4)
        a.add_patch(Circle((0, 0), R.R_SHAFT, fc=NAVY))
        a.annotate("", xy=(0.62 * math.cos(2.3), 0.62 * math.sin(2.3)), xytext=(0.62 * math.cos(1.6), 0.62 * math.sin(1.6)),
                   arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.0, connectionstyle="arc3,rad=0.25", mutation_scale=10))
        a.set_xlim(-Rr - 0.05, Rr + 0.05); a.set_ylim(-Rr - 0.05, Rr + 0.05); a.set_aspect("equal"); a.axis("off")
        a.set_title(f"({'bcd'[j]}) {R.NAMES[imp]}", fontsize=10, loc="center")
        a.text(0, -Rr - 0.22, f"{int(sec)}° sector solved\n(shaded, dashed edges periodic)", ha="center", va="top", fontsize=8.4, color=BLUE)
    fig.set_dpi(170)
    save(fig, SLUG, "fig1-geometry")


def plane(imp, key="midway"):
    d = json.load(open(os.path.join(DATA, f"{imp}.json")))
    r = np.array(d["plane_grid"]["r"]); z = np.array(d["plane_grid"]["z"])
    r = np.linspace(r[0], r[-1], len(r)); z = np.linspace(z[0], z[-1], len(z))
    p = d["planes"][key]
    return r, z, np.array(p["ur"]).T, np.array(p["ut"]).T, np.array(p["uz"]).T, np.array(p["k"]).T


def fig2_patterns():
    fig, axs = plt.subplots(1, 3, figsize=(9.4, 4.9))
    tip = math.pi * R.D * R.N
    for a, imp in zip(axs, IMPS):
        r, z, ur, ut, uz, k = plane(imp)
        sp = np.hypot(ur, uz) / tip
        pc = a.pcolormesh(r, z, sp, cmap="Blues", vmin=0, vmax=0.45, shading="gouraud", rasterized=True)
        a.streamplot(r, z, ur, uz, color=NAVY, density=1.05, linewidth=0.7, arrowsize=0.8)
        a.plot([R.R_SHAFT, R.D / 2], [R.C, R.C], color=COL[imp], lw=4, solid_capstyle="butt")
        a.set_xlim(0, R.R); a.set_ylim(0, R.H); a.set_aspect("equal")
        a.set_title(R.NAMES[imp], fontsize=10.5); a.grid(False)
        a.set_xlabel("Radius (m)")
        if a is axs[0]: a.set_ylabel("Height (m)")
    cb = fig.colorbar(pc, ax=axs, orientation="horizontal", fraction=0.05, pad=0.16, aspect=40)
    cb.set_label("In-plane speed / tip speed (vertical plane midway between baffles)")
    fig.set_dpi(170)
    save(fig, SLUG, "fig2-flow-patterns")


def bars(ax, keys, vals_by_imp, labels, colors, ylabel):
    x = np.arange(len(IMPS)); n = len(keys); wdt = 0.8 / n
    for i, (kk, lab, c) in enumerate(zip(keys, labels, colors)):
        v = [vals_by_imp[imp].get(kk) for imp in IMPS]
        xs = x - 0.4 + wdt * (i + 0.5)
        hv = [vv if vv is not None else 0 for vv in v]
        ax.bar(xs, hv, wdt * 0.92, color=c, label=lab)
        for xx, vv in zip(xs, v):
            if vv is not None: ax.text(xx, vv, f"{vv:.2f}", ha="center", va="bottom", fontsize=8, color=NAVY)
    ax.set_xticks(x); ax.set_xticklabels([R.NAMES[i] for i in IMPS]); ax.set_ylabel(ylabel)


def fig3_power():
    C = RES["comparison"]
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    keys = ["Np_torque", "Np_walls", "Np_eps", "Np_ref", "Np_post"]
    labs = ["CFD, impeller torque", "CFD, torque on tank walls", "CFD, integral of ε", "Published value (hydrofoil: three-blade A310)", "Value used in the Insights post"]
    bars(ax, keys, C, labs, [BLUE, BRIGHT, GREY, NAVY, GREEN], "Power number, Np")
    ax.set_yscale("log"); ax.set_ylim(0.1, 12)
    ax.yaxis.set_major_locator(FixedLocator([0.1, 0.2, 0.5, 1, 2, 5, 10])); ax.yaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.legend(loc="upper right", fontsize=8.6, ncol=1)
    save(fig, SLUG, "fig3-power-numbers")


def fig4_pumping():
    C = RES["comparison"]
    fig, ax = plt.subplots(figsize=(8.6, 4.0))
    keys = ["Nq_cfd", "Nq_cfd_alt", "Nq_post"]
    labs = ["CFD, discharge surface", "CFD, alternative surface", "Value used in the Insights post"]
    bars(ax, keys, C, labs, [BLUE, BRIGHT, GREEN], "Pumping number, Nq")
    ax.set_ylim(0, 1.2); ax.legend(loc="upper right", fontsize=8.6)
    save(fig, SLUG, "fig4-pumping-numbers")


def fig5_mesh():
    M = RES["mesh_study"]
    fig, axs = plt.subplots(1, 2, figsize=(8.8, 3.8))
    for a, q, lab in ((axs[0], "Np", "Power number, Np"), (axs[1], "Nq", "Pumping number, Nq")):
        n = [r["cells"] for r in M["runs"]]; v = [r[q] for r in M["runs"]]
        a.plot(n, v, "o-", color=BLUE)
        for nn, vv, name in zip(n, v, [r["level"] for r in M["runs"]]):
            a.annotate(f"{name}\n{vv:.3f}", (nn, vv), textcoords="offset points", xytext=(0, 9), ha="center", fontsize=8.4, color=NAVY)
        g = M["gci"][q]
        if g.get("extrapolated") is not None:
            a.axhline(g["extrapolated"], color=ORANGE, lw=1.2, ls=(0, (4, 3)))
            a.text(n[0], g["extrapolated"], f"  Extrapolated {g['extrapolated']:.3f}", color=ORANGE, fontsize=8.4, va="bottom")
        a.set_xscale("log"); a.set_xlabel("Cells in the 90° sector (log scale)"); a.set_ylabel(lab)
        a.xaxis.set_major_locator(FixedLocator(n)); a.xaxis.set_minor_locator(NullLocator())
        a.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}")); a.set_xlim(n[0] / 1.45, n[-1] * 1.45)
        lo, hi = min(v + [g.get("extrapolated") or v[0]]), max(v + [g.get("extrapolated") or v[0]])
        a.set_ylim(lo - 0.12 * (hi - lo + 0.02), hi + 0.35 * (hi - lo + 0.02))
    axs[0].set_title("Pitched blade turbine, three meshes", loc="left", fontsize=10.5)
    fig.subplots_adjust(wspace=0.38)
    save(fig, SLUG, "fig5-mesh-study")


def fig6_convergence():
    fig, axs = plt.subplots(1, 2, figsize=(8.8, 3.6))
    for imp in IMPS:
        mon = [m for m in RES["runs"][imp]["monitor"] if m["it"] >= 500]
        it = [m["it"] for m in mon]
        fin = mon[-1]["Np"]
        axs[0].plot(it, [m["Np"] / fin for m in mon], color=COL[imp], label=R.NAMES[imp])
        axs[0].plot(it, [m["Np_stat"] / fin for m in mon], color=COL[imp], ls=(0, (3, 2)), lw=1.4)
        axs[1].plot(it, [m["Nq"] / mon[-1]["Nq"] for m in mon], color=COL[imp])
    axs[0].set_ylim(0.7, 1.3); axs[0].axhline(1, color=GREY, lw=0.8)
    axs[0].set_xlabel("Iteration"); axs[0].set_ylabel("Np / final value (solid: impeller, dashed: walls)", fontsize=9)
    axs[1].set_ylim(0.85, 1.05); axs[1].axhline(1, color=GREY, lw=0.8)
    axs[1].set_xlabel("Iteration"); axs[1].set_ylabel("Nq / final value")
    axs[0].legend(fontsize=8.4, loc="lower right")
    fig.subplots_adjust(wspace=0.3)
    save(fig, SLUG, "fig6-convergence")


if __name__ == "__main__":
    fig1_geometry(); fig2_patterns(); fig3_power(); fig4_pumping(); fig5_mesh(); fig6_convergence()
    print("figures written")
