"""Figures for the browser lattice Boltzmann paper (Chmltech Online Journal, Vol. 106, Issue 27).
Data: content/journal/proc/models/lbm/results.json (summarise.py, from the Node runs of cases.js).
Usage: python3 lbm_figs.py   (writes the SVGs and content/journal/live/lbm27.html)"""
import json, math, os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "lbm"))
style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures"
RES = json.load(open(os.path.join(MODEL, "results.json")))
INK2 = "#4A5568"
plt.rcParams["text.parse_math"] = False
plt.rcParams["axes.axisbelow"] = True
from matplotlib.ticker import FuncFormatter, NullLocator
_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def decades(axis):
    """Plain-text 10ⁿ labels on a log axis (mathtext is off, so the default formatter would print raw TeX)."""
    axis.set_major_formatter(FuncFormatter(lambda v, _: "10" + str(int(round(math.log10(v)))).translate(_SUP) if v > 0 else ""))
    axis.set_minor_locator(NullLocator())


def arrow(ax, p0, p1, c=NAVY, lw=1.6, ms=12, ls="-"):
    """Arrow whose shaft ends at the middle of the arrowhead's base (shrinkB=0, head drawn at p1)."""
    a = FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, capstyle="butt")
    ax.add_patch(a)


# ---- Figure 1: the D2Q9 lattice and one time step ------------------------------------------------------------------------
def fig1_method():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.6), gridspec_kw=dict(width_ratios=[1, 1.15, 1.15]))
    EX = [0, 1, 0, -1, 0, 1, -1, -1, 1]; EY = [0, 0, 1, 0, -1, 1, 1, -1, -1]
    W = ["4/9", "1/9", "1/9", "1/9", "1/9", "1/36", "1/36", "1/36", "1/36"]
    ax = axs[0]
    for x in (-1, 0, 1):
        for y in (-1, 0, 1): ax.plot(x, y, "o", ms=6, color=GREY, zorder=2)
    for i in range(1, 9):
        arrow(ax, (0, 0), (EX[i] * 0.92, EY[i] * 0.92), c=BLUE if i < 5 else ORANGE, ms=11)
        ax.text(EX[i] * 1.28, EY[i] * 1.28, f"e{i}", ha="center", va="center", fontsize=9.5, color=NAVY)
    ax.plot(0, 0, "o", ms=9, color=NAVY, zorder=3); ax.text(-0.36, -0.3, "e0", fontsize=9.5, color=NAVY, ha="center", va="center")
    ax.text(0, -1.78, "Weights: rest 4/9, axes 1/9 (blue),\ndiagonals 1/36 (orange)", ha="center", va="center", fontsize=9, color=INK2)
    ax.set_title("(a) D2Q9: nine packet directions", loc="left")
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-2.15, 1.55); ax.set_aspect("equal"); ax.axis("off")
    # (b) collide: packets at one node relax toward equilibrium
    ax = axs[1]
    rng = [0.36, 0.13, 0.10, 0.09, 0.12, 0.03, 0.02, 0.025, 0.035]
    eq = [0.44, 0.115, 0.111, 0.107, 0.111, 0.029, 0.026, 0.026, 0.029]
    xs = np.arange(9)
    ax.bar(xs - 0.2, rng, 0.38, color=LIGHT, edgecolor=GREY, label="Before collision")
    ax.bar(xs + 0.2, [r + (e - r) * 0.55 for r, e in zip(rng, eq)], 0.38, color=BLUE, label="After collision")
    ax.plot(xs, eq, "_", ms=16, mew=2.4, color=ORANGE, label="Equilibrium (Eq. 1)")
    ax.set_xticks(xs); ax.set_xticklabels([f"f{i}" for i in range(9)]); ax.set_yticks([]); ax.grid(False)
    ax.set_title("(b) Collide: relax toward equilibrium", loc="left"); ax.legend(loc="upper right", fontsize=8.6)
    ax.spines["left"].set_visible(False)
    # (c) stream: each packet moves one node; at a wall it bounces back
    ax = axs[2]
    for x in range(4):
        for y in range(3): ax.plot(x, y, "o", ms=6, color=GREY, zorder=2)
    ax.add_patch(Rectangle((-0.5, -0.95), 4.0, 0.45, color="#4A5568", alpha=0.85, zorder=1))
    ax.text(1.5, -0.73, "solid wall", ha="center", va="center", color="white", fontsize=9)
    arrow(ax, (1, 1), (1.9, 1.9), c=ORANGE); arrow(ax, (1, 1), (1.92, 1), c=BLUE); arrow(ax, (1, 1), (1.0, 1.92), c=BLUE)
    arrow(ax, (1.92, 0), (1.92, -0.42), c=BLUE)
    arrow(ax, (2.12, -0.42), (2.12, 0.0), c=GREEN_D, ls=(0, (3, 2)))
    ax.text(2.3, -0.25, "bounces back", fontsize=8.8, color=GREEN_D, va="center")
    ax.text(1.0, 2.55, "each packet moves to the\nneighbouring node in its direction", ha="center", fontsize=8.8, color=INK2)
    ax.set_title("(c) Stream, with bounce-back at walls", loc="left")
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.1, 3.05); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(w_pad=1.2)
    return save(fig, SLUG, "fig1-method")


# ---- Figure 2 (static version of the live figure): the three test cases --------------------------------------------------
def vorticity(ux, uy):
    ux, uy = np.array(ux, float), np.array(uy, float)
    return np.gradient(uy, axis=1) - np.gradient(ux, axis=0)


def fig2_live_static():
    fig = plt.figure(figsize=(10.4, 3.5))
    gs = fig.add_gridspec(1, 3, width_ratios=[2.4, 1.0, 1.0], wspace=0.28)
    c = RES["cylinder"]["100"]["field"]
    ux, uy, solid = np.array(c["ux"], float), np.array(c["uy"], float), np.array(c["solid"], bool)
    w = vorticity(ux, uy); w[solid] = np.nan
    ax = fig.add_subplot(gs[0])
    lim = np.nanpercentile(np.abs(w), 97)
    ax.imshow(np.ma.masked_invalid(w), origin="lower", cmap="RdBu_r", vmin=-lim, vmax=lim, aspect="equal", interpolation="bilinear")
    ax.add_patch(Circle((c["cx"], c["cy"]), c["d"] / 2, color="#4A5568"))
    ax.set_title("(a) Cylinder, Re 100: vorticity", loc="left"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    cv = RES["cavity"]["1000"]["field_fine"]; uv = np.array(cv["uv"], float)
    sp = np.hypot(uv[..., 0], uv[..., 1])
    ax = fig.add_subplot(gs[1])
    ax.imshow(sp, origin="lower", cmap="Blues", vmin=0, vmax=1, extent=[0, 1, 0, 1], interpolation="bilinear")
    n = sp.shape[0]; X, Y = np.meshgrid((np.arange(n) + 0.5) / n, (np.arange(n) + 0.5) / n)
    ax.streamplot(X, Y, uv[..., 0], uv[..., 1], color="white", linewidth=0.6, density=0.9, arrowsize=0.6)
    ax.set_title("(b) Cavity, Re 1000", loc="left"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    ax = fig.add_subplot(gs[2])
    p = RES["poiseuille"]["profile_H16_m14"]; H = len(p["profile"]); y = np.arange(1, H + 1)
    yy = np.linspace(0.5, H + 0.5, 100); sm = np.mean(1 - ((y - (H + 1) / 2) / (H / 2)) ** 2)
    ax.plot((1 - ((yy - (H + 1) / 2) / (H / 2)) ** 2) / sm, yy, color=ORANGE, lw=2, label="Exact")
    ax.plot(p["profile"], y, "o", color=BLUE, ms=4.5, label="LBM, 16 nodes")
    ax.axhline(0.5, color="#4A5568", lw=3); ax.axhline(H + 0.5, color="#4A5568", lw=3)
    ax.set_xlabel("u / mean u"); ax.set_ylabel("Node across the channel"); ax.set_xlim(0, 1.7)
    ax.set_title("(c) Channel flow", loc="left"); ax.legend(loc="lower right", fontsize=8.5)
    return save(fig, SLUG, "fig2-live")


# ---- Figure 3: Poiseuille verification -------------------------------------------------------------------------------------
def fig3_poiseuille():
    P = RES["poiseuille"]
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.9))
    ax = axs[0]
    lab = {"m14": "TRT, Λ = 1/4 (the site's engine)", "m316": "TRT, Λ = 3/16", "bgk": "BGK at τ = 0.8 (Λ = 0.09)"}
    col = {"m14": BLUE, "m316": GREEN_D, "bgk": ORANGE}
    for t in ("m14", "bgk", "m316"):
        H = [r["H"] for r in P[t]["runs"]]; e = [r["l2"] for r in P[t]["runs"]]
        ax.loglog(H, e, "o-", color=col[t], label=lab[t], ms=5)
    H = np.array([7, 38]); e0 = P["m14"]["runs"][0]["l2"]
    ax.loglog(H, e0 * (H / 8.0) ** -2 * 1.6, ":", color=GREY, lw=1.4); ax.text(17, 1.3e-4, "dotted: slope −2", color=INK2, fontsize=9)
    ax.set_xlabel("Nodes across the channel, H"); ax.set_ylabel("RMS error of the profile")
    ax.set_xlim(6, 40); ax.set_xticks([8, 16, 32]); ax.set_xticklabels(["8", "16", "32"]); ax.xaxis.set_minor_locator(NullLocator()); decades(ax.yaxis)
    ax.set_title("(a) Error against the exact profile", loc="left"); ax.legend(fontsize=8.3, loc="upper right", framealpha=1)
    ax = axs[1]; S = P["tau_sweep"]; F = P["offset_fit"]
    for t, m in (("m14", "o"), ("bgk", "s")):
        ax.plot([r["magic"] for r in S[t]], [r["offset_times_H"] for r in S[t]], m, color=col[t], ms=6,
                label="TRT, Λ = 1/4, τ from 0.55 to 1.5" if t == "m14" else "BGK, τ from 0.55 to 1.5 (Λ = (τ − ½)²)")
    ax.plot([P["m316"]["magic"]] * len(P["m316"]["offset_times_H"]), P["m316"]["offset_times_H"], "D", color=GREEN_D, ms=6, label="TRT, Λ = 3/16, H = 8 to 32")
    xs = np.linspace(0, 1.1, 50); ax.plot(xs, F["slope"] * xs + F["intercept"], color=GREY, lw=1.2, zorder=1)
    ax.axhline(0, color="#9AA8BA", lw=0.8); ax.axvline(3 / 16, color=GREEN_D, lw=0.8, ls="--")
    ax.set_xlabel("Magic parameter Λ"); ax.set_ylabel("Wall offset × H (lattice units²)")
    ax.set_title("(b) Where the bounce-back wall sits", loc="left"); ax.legend(fontsize=8.3, loc="lower right", framealpha=1)
    fig.tight_layout(w_pad=2)
    return save(fig, SLUG, "fig3-poiseuille")


# ---- Figure 4: lid-driven cavity -------------------------------------------------------------------------------------------
def fig4_cavity():
    C = RES["cavity"]; ref = RES["reference"]
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.7), gridspec_kw=dict(width_ratios=[1, 1, 1.15]))
    for ax, Re in zip(axs[:2], ("100", "1000")):
        pr = C[Re]["profile_fine"]; u = np.array(pr["u"])
        ax.plot(u[:, 1], u[:, 0], color=BLUE, lw=2, label=f"LBM, {pr['N']} × {pr['N']}")
        if Re == "100":
            g = np.array(ref["ghia100_u"]); ax.plot(g[:, 1], g[:, 0], "o", mfc="none", mec=ORANGE, mew=1.5, ms=5.5, label="Ghia et al. (1982)")
        else:
            b = ref["botella1000"]["umin"]; ax.plot(b["value"], b["at"], "D", color=ORANGE, ms=7, label="Botella & Peyret (1998), u min")
        ax.set_xlabel("u / U (vertical centre line)"); ax.set_ylabel("y / L"); ax.set_ylim(0, 1); ax.axvline(0, color="#9AA8BA", lw=0.8)
        ax.set_title(f"({'a' if Re == '100' else 'b'}) Re {int(Re):,}", loc="left"); ax.legend(fontsize=8, loc="center right" if Re == "100" else "lower right", framealpha=1)
    ax = axs[2]
    l = C["1000"]["runs"]; of = C["openfoam_part3"]
    ax.loglog([r["N"] for r in l], [abs(r["err"]["umin"]) * 100 for r in l], "o-", color=BLUE, label="LBM (this paper)")
    ax.loglog([r["n"] for r in of], [abs(r["umin_err"]) * 100 for r in of], "s-", color=ORANGE, label="OpenFOAM, CFD series Part 3")
    ax.set_xlabel("Grid points across the cavity"); ax.set_ylabel("Error in u min (%)")
    allt = sorted({r["N"] for r in l} | {r["n"] for r in of}); ticks = [t for t in (20, 40, 64, 128, 160) if min(allt) <= t <= max(allt)] or allt
    ax.set_xticks(ticks); ax.set_xticklabels([str(t) for t in ticks], fontsize=8.5); ax.xaxis.set_minor_locator(NullLocator()); decades(ax.yaxis)
    ax.set_title("(c) Re 1,000: error against Botella", loc="left"); ax.legend(fontsize=8, loc="lower left", framealpha=1)
    fig.tight_layout(w_pad=1.4)
    return save(fig, SLUG, "fig4-cavity")


# ---- Figure 5: cylinder ---------------------------------------------------------------------------------------------------------
def fig5_cylinder():
    C = RES["cylinder"]; ref = RES["reference"]
    fig = plt.figure(figsize=(10.4, 4.3)); gs = fig.add_gridspec(1, 3, width_ratios=[1.7, 1, 1], wspace=0.42)
    f = C["40"]["field"]; ux, uy, solid = np.array(f["ux"], float), np.array(f["uy"], float), np.array(f["solid"], bool)
    sp = np.hypot(ux, uy); sp[solid] = np.nan
    x0, x1 = int(f["cx"] - 1.5 * f["d"]), int(f["cx"] + 5.5 * f["d"]); y0, y1 = int(f["cy"] - 1.6 * f["d"]), int(f["cy"] + 1.6 * f["d"]) + 1
    ax = fig.add_subplot(gs[0])
    ax.imshow(np.ma.masked_invalid(sp[y0:y1, x0:x1]), origin="lower", cmap="Blues", vmin=0, vmax=1.3, extent=[x0, x1, y0, y1], interpolation="bilinear")
    X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
    U, V = ux[y0:y1, x0:x1].copy(), uy[y0:y1, x0:x1].copy(); U[solid[y0:y1, x0:x1]] = 0; V[solid[y0:y1, x0:x1]] = 0
    ax.streamplot(X, Y, U, V, color="white", linewidth=0.7, density=1.4, arrowsize=0.6)
    ax.add_patch(Circle((f["cx"], f["cy"]), f["d"] / 2, color="#4A5568"))
    L = C["40"]["runs"]["cyl_Re40_D12_H8"]["Lw_D"]; xr = f["cx"] + f["d"] / 2 + L * f["d"]
    ax.plot([f["cx"] + f["d"] / 2, xr], [f["cy"] - 1.1 * f["d"]] * 2, color=ORANGE, lw=1.6)
    for xx in (f["cx"] + f["d"] / 2, xr): ax.plot([xx, xx], [f["cy"] - 1.25 * f["d"], f["cy"] - 0.95 * f["d"]], color=ORANGE, lw=1.6)
    ax.text((f["cx"] + f["d"] / 2 + xr) / 2, f["cy"] - 1.45 * f["d"], f"L = {L:.2f} D", ha="center", color=ORANGE, fontsize=9.5,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"), zorder=5)
    ax.set_title("(a) Re 40: steady wake, 12 nodes across", loc="left"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)

    def vlab(ax, x, v, cc, fmt):   # value label inside the foot of its bar, clear of the reference lines near the tops
        ax.text(x, 0.025, fmt.format(v), ha="center", va="bottom", fontsize=7.6, rotation=90, zorder=6,
                transform=ax.get_xaxis_transform(), color="white" if cc in (BLUE, NAVY) else "#1F2937")

    def bars(ax, Re, qs, refv, title, labels, modern=None, reflab="Published, unconfined"):
        runs = C[Re]["runs"]; z = C[Re]["zero_blockage"]
        keys = [("cyl_Re%s_D12_H8" % Re, "12 nodes, B = 1/8", LIGHT), ("cyl_Re%s_D16_H8" % Re, "16 nodes, B = 1/8", "#9ECAE1"),
                ("cyl_Re%s_D12_H16" % Re, "12 nodes, B = 1/16", BLUE)]
        for qi, q in enumerate(qs):
            for ki, (k, lb, cc) in enumerate(keys):
                v = runs.get(k, {}).get(q)
                if v is None: continue
                ax.bar(qi * 5 + ki, v, 0.85, color=cc, edgecolor="#4A5568", lw=0.5, label=lb if qi == 0 else None)
                vlab(ax, qi * 5 + ki, v, cc, "{:.3g}")
            if q in z: ax.bar(qi * 5 + 3, z[q], 0.85, color=NAVY, label="Extrapolated to B = 0" if qi == 0 else None); vlab(ax, qi * 5 + 3, z[q], NAVY, "{:.3g}")
            ax.plot([qi * 5 - 0.5, qi * 5 + 3.5], [refv[qi]] * 2, color=ORANGE, lw=2, label=reflab if qi == 0 else None)
            if modern: ax.plot([qi * 5 - 0.5, qi * 5 + 3.5], [modern[qi]] * 2, color=GREEN_D, lw=1.6, ls="--", label="Gautier et al. (2013)" if qi == 0 else None)
        ax.set_xticks([qi * 5 + 1.5 for qi in range(len(qs))]); ax.set_xticklabels(labels); ax.grid(axis="x", visible=False)
        ax.set_title(title, loc="left")
    ax = fig.add_subplot(gs[1]); bars(ax, "40", ["Cd", "Lw_D"], [ref["dc40"]["Cd"], ref["dc40"]["Lw_D"]], "(b) Re 40", ["Drag Cd", "Wake L/D"],
                                     modern=[ref["gbl40"]["Cd"], ref["gbl40"]["Lw_D"]], reflab="Published (Dennis & Chang; Posdziech & Grundmann; Williamson)")
    ax.set_ylim(0, 3.3)
    ax = fig.add_subplot(gs[2]); bars(ax, "100", ["Cd"], [ref["pg07_Cd100"]], "(c) Re 100", ["Drag Cd"])
    ax2 = ax.twinx(); ax2.grid(False); ax2.spines["right"].set_visible(True)
    S = C["100"]["runs"]; zs = C["100"]["zero_blockage"].get("St")
    pts = [(6, S.get("cyl_Re100_D12_H8", {}).get("St"), LIGHT), (7, S.get("cyl_Re100_D16_H8", {}).get("St"), "#9ECAE1"), (8, S.get("cyl_Re100_D12_H16", {}).get("St"), BLUE), (9, zs, NAVY)]
    for x, v, cc in pts:
        if v: ax2.bar(x, v, 0.85, color=cc, edgecolor="#4A5568", lw=0.5); vlab(ax2, x, v, cc, "{:.3f}")
    ax2.plot([5.5, 9.5], [ref["w88_St100"]] * 2, color=ORANGE, lw=2); ax2.set_ylim(0, 0.25); ax2.set_ylabel("Strouhal number St")
    ax.set_xticks([1.5, 7.5]); ax.set_xticklabels(["Drag Cd", "St (right axis)"]); ax.set_ylim(0, 2.3)
    h1, l1 = fig.axes[1].get_legend_handles_labels()
    fig.subplots_adjust(bottom=0.27, top=0.9)
    fig.legend(h1, l1, loc="lower center", ncol=3, fontsize=8.2, bbox_to_anchor=(0.5, 0.0), frameon=False)
    return save(fig, SLUG, "fig5-cylinder")


# ---- Figure 6: Mach number and stability ----------------------------------------------------------------------------------
def fig6_mach_stability():
    M = RES["mach"]; S = RES["stability"]
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.8), gridspec_kw=dict(width_ratios=[1, 1.15]))
    ax = axs[0]
    D = M["rel_diff_vs_smallest_U"]; ma2 = [r["Ma"] ** 2 for r in D]; dv = [r["rel"] * 100 for r in D]
    ax.axhline(0, color="#9AA8BA", lw=0.8)
    ax.plot(ma2, dv, "o", color=BLUE, ms=7, label="Cavity, Re 100, 64 × 64")
    for i, r in enumerate(D): ax.annotate(f"U = {r['U']}", (r["Ma"] ** 2, r["rel"] * 100), textcoords="offset points", xytext=(-4, 9) if i == 0 else (6, -14) if i == 1 else (6, 7), fontsize=8.5, color=INK2)
    ax.set_ylim(-0.1, 0.1); ax.set_xlim(-0.005, 0.135)
    ax.set_xlabel("Ma² (lid speed over lattice sound speed, squared)"); ax.set_ylabel("Change in u min from U = 0.025 (%)")
    ax.set_title("(a) Compressibility error", loc="left"); ax.legend(fontsize=8.5, loc="upper right", framealpha=1)
    ax = axs[1]
    Ds = sorted({r["D"] for r in S}); Res = sorted({r["Re"] for r in S})
    for r in S:
        x, y = Res.index(r["Re"]), Ds.index(r["D"])
        ax.add_patch(Rectangle((x - 0.45, y - 0.42), 0.9, 0.84, color="#C7E9C0" if r["stable"] else "#FCBBA1"))
        ax.text(x, y + 0.12, "stable" if r["stable"] else "diverged", ha="center", va="center", fontsize=8.2, color=NAVY)
        ax.text(x, y - 0.18, f"τ = {r['tau']:.3f}", ha="center", va="center", fontsize=7.6, color=INK2)
    ax.set_xticks(range(len(Res))); ax.set_xticklabels([str(v) for v in Res]); ax.set_yticks(range(len(Ds))); ax.set_yticklabels([str(v) for v in Ds])
    ax.set_xlim(-0.6, len(Res) - 0.4); ax.set_ylim(-0.6, len(Ds) - 0.4); ax.grid(False)
    ax.set_xlabel("Reynolds number"); ax.set_ylabel("Nodes across the cylinder, D")
    ax.set_title("(b) Stability over 400 passes, u = 0.1, B = 1/8", loc="left")
    fig.tight_layout(w_pad=2)
    return save(fig, SLUG, "fig6-mach-stability")


# ---- live figure markup ------------------------------------------------------------------------------------------------------------
def live_html(V):
    out = dict(notes=V["live_notes"], cards=V["live_cards"], results={})
    tabs = "".join(f'<button type="button" class="l27-tab" data-v="{k}" aria-pressed="{"true" if k == "cyl" else "false"}">{n}</button>'
                   for k, n in (("cyl", "Cylinder wake"), ("cav", "Lid-driven cavity"), ("chan", "Channel flow"), ("all", "Compare all")))
    html = (f'<link rel="stylesheet" href="../assets/css/lbm27.css">\n<div class="l27" id="l27" hidden>\n'
            f'<div class="l27-tabs" role="group" aria-label="Choose a test case">{tabs}</div>\n'
            '<div class="l27-fields" id="l27-fields" role="group" aria-label="Choose the field shown"><button type="button" class="l27-fld" data-f="speed" aria-pressed="true">Speed</button>'
            '<button type="button" class="l27-fld" data-f="vort" aria-pressed="false">Vorticity</button></div>\n'
            '<canvas id="l27-canvas" class="l27-canvas" width="720" height="300" role="img" aria-label="The lattice Boltzmann solver running in the chosen test case"></canvas>\n'
            '<div class="l27-kname" id="l27-kname">Speed (white = still, dark blue = fast)</div>\n'
            '<div class="l27-ctl" id="l27-ctl"><label for="l27-re">Reynolds number</label><input type="range" id="l27-re" min="20" max="150" step="5" value="100"></div>\n'
            '<div class="l27-read" aria-live="polite"><div><b>Reynolds number</b><span id="l27-v-re"></span></div><div><b>Relaxation time τ</b><span id="l27-v-tau"></span></div>'
            '<div><b>Time steps run</b><span id="l27-v-steps"></span></div></div>\n'
            '<div class="l27-cards" id="l27-cards"></div>\n<p class="l27-note" id="l27-note"></p>\n'
            f'<script type="application/json" id="l27-data">{json.dumps(out, separators=(",", ":"), ensure_ascii=False)}</script>\n'
            '</div>\n<script src="../assets/js/cfd-lbm.js" defer></script>\n<script src="../assets/js/lbm27.js" defer></script>\n')
    p = os.path.join(HERE, "..", "live", "lbm27.html")
    open(p, "w", encoding="utf-8").write(html)
    return p


if __name__ == "__main__":
    import importlib.util, sys
    sp = importlib.util.spec_from_file_location("p27", os.path.join(HERE, "..", "proc", "paper_v106_i27.py"))
    p27 = importlib.util.module_from_spec(sp); sp.loader.exec_module(p27)
    fig1_method(); fig2_live_static(); fig3_poiseuille(); fig4_cavity(); fig5_cylinder(); fig6_mach_stability(); live_html(p27.V)
    print("figures written")
