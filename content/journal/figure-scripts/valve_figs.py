"""Figures for Chmltech Online Journal, Vol. 106, Issue 34: Cavitation in a Globe Valve: CFD Against the Recovery-Factor
Method. Data: content/journal/proc/models/valve/results.json (summarise.py) and the resampled fields in
content/journal/proc/models/valve/fields/*.json (export.py; not committed). Writes SVGs to content/journal/figures/<slug>/ and the live Figure 3
(content/journal/live/vlv34.html; script assets/js/vlv34.js)."""
import json, math, os, sys
import numpy as np
import matplotlib, matplotlib.ticker
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from style import save, NAVY, BLUE, BRIGHT, GREEN, GREEN_D, ORANGE, GREY, LIGHT

ROOT = os.path.join(HERE, "..", "..", "..")
MOD = os.path.join(HERE, "..", "proc", "models", "valve")
sys.path.insert(0, MOD)
import valve as Vv
DATA = os.path.join(ROOT, "content", "journal", "proc", "models", "valve", "fields")
SLUG = "cavitation-in-a-globe-valve-cfd-against-the-recovery-factor-method"
RES = json.load(open(os.path.join(MOD, "results.json"))) if os.path.exists(os.path.join(MOD, "results.json")) else None
WALL = "#C9D2DE"; WALL_E = "#4A5568"
CP_MAP = LinearSegmentedColormap.from_list("cp", ["#2B0A3D", "#6A1B6E", "#B53A5E", "#E9794A", "#F7C873", "#F4F7FB", "#A9CBE4", "#4C93C6", "#0B4F8A"])
VAP_MAP = LinearSegmentedColormap.from_list("vap", ["#FFF1E2", "#FDD2A6", "#F8A55C", "#EE7D2C", "#D2601A"])


def load(name):
    return json.load(open(os.path.join(DATA, name + ".json")))


def arr(a):
    return np.array([[np.nan if v is None else v for v in row] for row in a], float)


def walls_orifice(ax, mm=True, mirror=True, x0=-30, x1=100):
    R, r_, e = Vv.R * 1e3, Vv.D_O / 2 * 1e3, Vv.E_PLATE * 1e3
    for s in ((1, -1) if mirror else (1,)):
        ax.add_patch(Rectangle((x0, s * R), x1 - x0, s * 4, fc=WALL, ec="none"))
        ax.add_patch(Rectangle((0, s * r_), e, s * (R - r_), fc=WALL, ec=WALL_E, lw=0.8))
        ax.plot([x0, x1], [s * R, s * R], color=WALL_E, lw=0.9)


def trim_outline(lift="full"):
    """Polygons (mm) of the solid parts of the trim in the upper half plane."""
    g = Vv.trim(lift); k = 1e3
    R, Rst, Rs, Rp, Rb = Vv.R * k, g["Dstem"] / 2 * k, g["Ds"] / 2 * k, g["Dp"] / 2 * k, g["Db"] / 2 * k
    R1, R2 = g["Rstep"][0] * k, g["Rstep"][1] * k
    ts, h, tp, Lc, Lt = g["ts"] * k, g["h"] * k, g["tp"] * k, g["Lc"] * k, g["Lt"] * k
    x2, x3, x4 = ts + h, ts + h + tp, ts + h + tp + Lc; Ls = Lt / 3; x5 = x4 + Lt
    seat = [(0, R), (0, Rs), (ts, Rs), (ts, Rb), (0, Rb)]
    plug = [(x2, 0), (x2, Rp), (x3, Rp), (x3, Rst), (600, Rst), (600, 0)]
    body = ([(-200, R), (0, R), (0, Rb + 4), (-200, Rb + 4)],
            [(ts, Rb), (x4, Rb), (x4, R1), (x4 + Ls, R1), (x4 + Ls, R2), (x4 + 2 * Ls, R2), (x4 + 2 * Ls, R), (600, R), (600, Rb + 6), (ts, Rb + 6)])
    return dict(seat=seat, plug=plug, body=body, x5=x5, x2=x2, x3=x3, x4=x4, R=R, Rb=Rb, Rs=Rs, Rp=Rp, Rst=Rst, ts=ts, h=h)


def draw_trim(ax, lift="full", mirror=True, xlim=(-20, 100)):
    o = trim_outline(lift)
    for s in ((1, -1) if mirror else (1,)):
        for poly in (o["seat"], o["plug"]) + tuple(o["body"]):
            ax.add_patch(Polygon([(x, s * y) for x, y in poly], closed=True, fc=WALL, ec=WALL_E, lw=0.8))
    return o


def dim(ax, x0, y0, x1, y1, label, off=(0, 0), fs=8.6, color=NAVY, ha="center", va="center"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<|-|>", color=color, lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=7))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], label, fontsize=fs, color=color, ha=ha, va=va)


def stream(ax, d, lw=0.7, color="white", density=1.2, mirror=True):
    """Streamlines of the solved flow from a resampled field (x, r in m -> mm), drawn on both sides of the axis."""
    x = np.array(d["x"]) * 1e3; r = np.array(d["r"]) * 1e3
    x = np.linspace(x[0], x[-1], len(x)); r = np.linspace(r[0], r[-1], len(r))
    ux, ur = np.nan_to_num(arr(d["fields"]["ux"])), np.nan_to_num(arr(d["fields"]["ur"]))
    rf = np.concatenate([-r[::-1], r[1:]])
    uxf = np.vstack([ux[::-1], ux[1:]]); urf = np.vstack([-ur[::-1], ur[1:]])
    ax.streamplot(x, rf, uxf, urf, color=color, linewidth=lw, density=density, arrowsize=0.6, broken_streamlines=True)


# ---- Figure 1: geometry ----------------------------------------------------------------------------------------------
def fig1_geometry():
    fig = plt.figure(figsize=(11.2, 6.0))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.3, 0.42], width_ratios=[0.8, 1.2], hspace=0.32, wspace=0.12)
    a, b, c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])
    for ax in (a, b, c):
        ax.set_aspect("equal"); ax.grid(False)
        for s in ax.spines.values(): s.set_visible(False)
        ax.set_xticks([]); ax.set_yticks([])
    # (a) orifice
    walls_orifice(a, x0=-25, x1=45)
    R, r_ = Vv.R * 1e3, Vv.D_O / 2 * 1e3
    a.plot([-25, 45], [0, 0], color=GREY, lw=0.8, ls=(0, (6, 3, 1, 3)))
    for y in (-18, -8, 8, 18):
        a.annotate("", xy=(-10, y), xytext=(-24, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=9))
    dim(a, 8, -r_, 8, r_, f"d = {Vv.D_O * 1e3:.2f} mm", off=(1.5, 4), ha="left")
    dim(a, 36, -R, 36, R, f"D = {Vv.D * 1e3:.1f} mm", off=(1.5, 4), ha="left")
    a.text(0.5, R + 6, f"plate {Vv.E_PLATE * 1e3:.0f} mm, square edge, β = {Vv.BETA}", fontsize=8.8, color=NAVY, ha="center")
    a.set_xlim(-26, 52); a.set_ylim(-R - 6, R + 11)
    a.set_title("(a) Orifice plate (check case)", loc="left", fontsize=10.5)
    # (b) trim
    o = draw_trim(b, "full")
    b.plot([-20, 100], [0, 0], color=GREY, lw=0.8, ls=(0, (6, 3, 1, 3)))
    for y in (-13, -5, 5, 13):
        b.annotate("", xy=(-8, y), xytext=(-20, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=9))
    # flow path arrows: through the bore, out through the gap, round the plug, into the chamber
    xg = o["ts"] + o["h"] / 2
    b.annotate("", xy=(xg, o["Rp"] + 5), xytext=(xg, o["Rs"] - 2), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=9))
    b.annotate("", xy=(o["x3"] + 14, o["Rp"] + 6), xytext=(o["x2"] + 2, o["Rp"] + 7.5), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=9))
    b.annotate("", xy=(o["x5"] + 14, (o["R"] + o["Rst"]) / 2), xytext=(o["x4"] - 4, (o["R"] + o["Rst"]) / 2 + 3), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=9))
    g = Vv.trim("full")
    dim(b, -3, -o["Rs"], -3, o["Rs"], "", fs=8.2)
    b.text(-4.5, o["Rs"] + 2.2, f"seat bore {g['Ds'] * 1e3:.0f} mm", fontsize=8.2, color=NAVY, ha="right", va="bottom")
    dim(b, o["ts"], -o["Rp"] - 3, o["x2"], -o["Rp"] - 3, "lift h", off=(0, -3.4), fs=8.2)
    b.text(o["x2"] + 5, o["Rb"] - 4.5, f"disc plug {g['Dp'] * 1e3:.0f} mm", fontsize=8.2, color=NAVY, ha="left", va="center")
    b.annotate("", xy=(o["x2"] + 5, o["Rp"] - 1), xytext=(o["x2"] + 8, o["Rb"] - 6.5), arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.7))
    b.text(o["x4"] - 26, -o["Rb"] + 5, f"body chamber {g['Db'] * 1e3:.0f} mm", fontsize=8.2, color=NAVY, ha="center")
    b.text(o["x5"] + 12, -o["Rst"] - 3.5, f"stem {g['Dstem'] * 1e3:.0f} mm", fontsize=8.2, color=NAVY, ha="center", va="top")
    b.text(-2, o["Rb"] - 3, "seat ring", fontsize=8.2, color=NAVY, ha="right", va="center")
    b.set_xlim(-24, 112); b.set_ylim(-o["Rb"] - 8, o["Rb"] + 8)
    b.set_title("(b) Globe valve trim: flat disc plug, flow under the plug, full lift", loc="left", fontsize=10.5)
    # (c) the test line, lengths in pipe diameters to scale
    c.add_patch(Rectangle((0, -0.5), 22, 1.0, fc="#EAF2FA", ec=WALL_E, lw=0.8))
    c.add_patch(Rectangle((9.9, -0.75), 0.6, 1.5, fc=GREY, ec=WALL_E, lw=0.8))
    c.annotate("", xy=(1.6, 0), xytext=(0.3, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3, mutation_scale=9))
    c.annotate("", xy=(21.7, 0), xytext=(20.4, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3, mutation_scale=9))
    for xp, lab in ((8.0, "p$_1$, 2D upstream"), (16.5, "p$_2$, 6D downstream")):
        c.plot([xp, xp], [0.5, 0.95], color=ORANGE, lw=1.6); c.plot(xp, 1.0, "o", ms=4, color=ORANGE)
        c.text(xp, 1.25, lab, fontsize=8.8, color=NAVY, ha="center")
    c.text(10.2, -1.15, "restriction (orifice plate or valve trim)", fontsize=8.8, color=NAVY, ha="center", va="top")
    c.text(4.0, -0.95, "10D of pipe", fontsize=8.6, color=GREY, ha="center", va="top")
    c.text(18.5, -0.95, "12D of pipe", fontsize=8.6, color=GREY, ha="center", va="top")
    c.set_xlim(-0.3, 22.3); c.set_ylim(-2.1, 1.9)
    c.set_title("(c) The modelled line, with the pressure taps of IEC 60534-2-3 (lengths to scale, in pipe diameters D)", loc="left", fontsize=10.5)
    save(fig, SLUG, "fig1-geometry")


# ---- Figure 2: the orifice check ------------------------------------------------------------------------------------------
def fig2_orifice():
    O = RES.get("orifice_dev") if RES.get("orifice_dev", {}).get("meshes") else RES["orifice"]; iso = RES["iso"]
    pre = "orificedev" if O is RES.get("orifice_dev") else "orifice"
    U_ = RES["orifice"]
    fig, axs = plt.subplots(1, 2, figsize=(11.2, 3.9), gridspec_kw=dict(width_ratios=[1.35, 1]))
    a, b = axs
    D = Vv.D
    for lv, col, lab in (("c", GREY, "coarse"), ("m", BLUE, "medium"), ("f", NAVY, "fine")):
        p = os.path.join(MOD, "cases", f"{pre}_{lv}", "post.json")
        if not os.path.exists(p): continue
        pr = json.load(open(p)); P = pr["profile"]
        dp = pr["p1"] - pr["p2"]
        x = np.array(P["x_wall"]) / D; y = (np.array(P["p_wall"]) - pr["p2"]) / dp
        a.plot(x, y, color=col, lw=1.6 if lv != "m" else 2.2, label=f"CFD, wall pressure, {lab} mesh" + (", developed inlet" if lv == "c" and pre == "orificedev" else ""))
    a.axvline(-2, color=ORANGE, lw=1.2, ls=(0, (4, 3))); a.axvline(6, color=ORANGE, lw=1.2, ls=(0, (4, 3)))
    a.text(-2.2, 1.55, "p₁ tap", color=ORANGE, fontsize=9, ha="right"); a.text(6.2, 1.55, "p₂ tap", color=ORANGE, fontsize=9)
    m = O["meshes"]["m"]
    a.axhline(1 - 1 / m["FL_sp"] ** 2, color=GREY, lw=1.0, ls=":")
    a.text(11.8, 1 - 1 / m["FL_sp"] ** 2 - 0.04, "lowest section-mean pressure (vena contracta)", fontsize=8.4, color=GREY, ha="right", va="top")
    a.set_xlim(-5, 12); a.set_ylim(-0.6, 1.7)
    a.set_xlabel("Distance from the plate, pipe diameters"); a.set_ylabel("(p − p₂) / (p₁ − p₂)")
    a.legend(fontsize=8.6, loc="center right", bbox_to_anchor=(1.0, 0.62))
    a.set_title("(a) Pressure along the pipe wall", loc="left")
    # (b) C and loss ratio against ISO 5167-2
    lv = [k for k in ("c", "m", "f") if k in O["meshes"]]
    xs = np.arange(len(lv))
    cc = [O["meshes"][k]["C_corner"] for k in lv]; cd = [O["meshes"][k]["C_DD2"] for k in lv]; lr = [O["meshes"][k]["loss_ratio"] for k in lv]
    b.plot(xs, [v / iso["C_corner"] - 1 for v in cc], "o-", color=BLUE, label="C, corner taps")
    b.plot(xs, [v / iso["C_DD2"] - 1 for v in cd], "s-", color=GREEN_D, label="C, D and D/2 taps")
    b.plot(xs, [v / iso["loss_ratio"] - 1 for v in lr], "^-", color=ORANGE, label="Pressure loss / Δp")
    cu = [U_["meshes"][k]["C_corner"] for k in lv if k in U_["meshes"]]
    b.plot(xs[:len(cu)], [v / iso["C_corner"] - 1 for v in cu], "o--", color=GREY, mfc="white", label="C, corner taps, uniform inlet")
    b.axhline(0, color=NAVY, lw=1)
    u = 0.005 + 0.9 * (0.75 - RES["geometry"]["beta"]) * (2.8 - RES["line"]["D"] / 0.0254) / 100
    b.axhspan(-u, u, color=LIGHT, alpha=0.6, lw=0)
    b.text(len(lv) - 1 + 0.08, u + 0.0002, f"±{u * 100:.2f}%: ISO 5167-2 uncertainty of C for this β and pipe", fontsize=8.2, color=GREY, ha="right", va="bottom")
    b.set_xticks(xs); b.set_xticklabels([{"c": "Coarse", "m": "Medium", "f": "Fine"}[k] + f"\n{O['meshes'][k]['cells']:,} cells" for k in lv])
    b.set_ylabel("CFD over ISO 5167-2, minus 1")
    b.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v * 100:+.1f}%"))
    b.legend(fontsize=8.6, loc="lower left", bbox_to_anchor=(0.0, 0.0))
    lo = min(min(v / iso["C_corner"] - 1 for v in cc + cu), min(v / iso["C_DD2"] - 1 for v in cd), min(v / iso["loss_ratio"] - 1 for v in lr))
    b.set_ylim(min(-0.012, lo - 0.006), 0.009)
    b.set_title("(b) Against ISO 5167-2", loc="left")
    fig.subplots_adjust(wspace=0.28)
    save(fig, SLUG, "fig2-orifice")


# ---- Figure 4: choked flow ------------------------------------------------------------------------------------------------
def fig4_choking():
    fig, axs = plt.subplots(1, 2, figsize=(11.2, 4.2), sharey=False)
    for ax, (blk, title) in zip(axs, ((RES["orifice"], "(a) Orifice plate"), (RES["trim"]["full"], "(b) Globe valve trim, full lift"))):
        c = blk["cav"]; pts = c["points"]
        x = np.array([p["x"] for p in pts]); q = np.array([p["q_m3h"] for p in pts]); vap = np.array([p["vap_mm3"] for p in pts])
        xx = np.linspace(0, 1, 300)
        dpr = (c["p1"] - RES["water"]["FF"] * RES["water"]["pv"]) / 1e5 / (RES["water"]["rho"] / 999.1)
        ax.plot(xx, c["kv"] * np.sqrt(xx * dpr), color=GREY, lw=1.1, ls=":", label="Eq. (1) without choking")
        is_trim = blk is RES["trim"]["full"]; ll0 = blk.get("cav_ll") if is_trim else None
        FLc, kvc = (ll0["FL"], ll0["kv"]) if ll0 else (c["FL"], c["kv"])
        if is_trim:
            ax.plot(xx, c["kv"] * np.sqrt(np.minimum(xx, c["FL"] ** 2) * dpr), color=BLUE, lw=1.2, ls=(0, (2, 2)), label=f"IEC, first-sweep $F_L$ = {c['FL']:.2f}")
            ax.plot(xx, kvc * np.sqrt(np.minimum(xx, FLc ** 2) * dpr), color=BLUE, lw=2.2, label=f"IEC, matched-run $F_L$ = {FLc:.2f}")
            ax.plot(xx, kvc * np.sqrt(np.minimum(xx, 0.81) * dpr), color=GREEN_D, lw=1.6, ls=(0, (5, 3)), label="IEC with typical $F_L$ = 0.90")
        else:
            ax.plot(xx, c["kv"] * np.sqrt(np.minimum(xx, c["FL"] ** 2) * dpr), color=BLUE, lw=2.2, label=f"IEC with the CFD $F_L$ = {c['FL']:.2f}")
        free = vap < 0.5
        sweep = ", first sweep" if is_trim else ""
        ax.plot(x[free], q[free], "o", color=NAVY, ms=7, mfc="white", mew=1.6, label=f"CFD, no vapour{sweep}")
        ax.plot(x[~free], q[~free], "o", color=ORANGE, ms=7, label=f"CFD, with vapour{sweep}")
        ll = blk.get("cav_ll") if blk is RES["trim"]["full"] else None
        if ll and ll.get("points"):
            xl_ = [p["x"] for p in ll["points"]]; ql_ = [p["q_m3h"] for p in ll["points"]]
            ax.plot(xl_, ql_, "s", color=GREEN_D, ms=6.5, mfc="none", mew=1.6, label="CFD, matched (single-phase) schemes")
        ax.axvline(FLc ** 2, color=BLUE, lw=0.8, ls=(0, (2, 3)))
        ax.set_xlim(0, 1.02); ax.set_ylim(0, max(q) * 1.18)
        ax.set_xlabel("x = (p₁ − p₂) / (p₁ − $F_F\\,p_v$), at p₁ = 500 kPa(a)"); ax.set_ylabel("Flow, m³/h")
        ax.set_title(title, loc="left")
        # legend in the lower band, left of the choke line at x = F_L²
        ax.legend(fontsize=8.0, loc="lower left", bbox_to_anchor=(0.22 if is_trim else 0.18, 0.01), framealpha=0.95)
    fig.subplots_adjust(wspace=0.25)
    save(fig, SLUG, "fig4-choking")


# ---- Figure 5: vapour as p2 falls -----------------------------------------------------------------------------------------
def fig5_vapour():
    from scipy.ndimage import median_filter
    pts = [p for p in RES["trim"]["full"]["cav"]["points"]]
    pick = [p for p in pts if p["vap_mm3"] >= 0.5]
    pick = pick[:1] + pick[len(pick) // 2: len(pick) // 2 + 1] + pick[-2:] if len(pick) > 4 else pick
    n = len(pick)
    fig, axs = plt.subplots(n, 1, figsize=(11.2, 1.75 * n + 0.4))
    if n == 1: axs = [axs]
    tap = (RES["geometry"]["trim"]["ts"] + RES["geometry"]["lifts"]["full"] + RES["geometry"]["trim"]["tp"] + RES["geometry"]["trim"]["Lc"]
           + RES["geometry"]["trim"]["Lt"]) * 1e3 + 6 * RES["line"]["D"] * 1e3
    for ax, p in zip(axs, pick):
        nm = p["name"] + "_wide" if os.path.exists(os.path.join(DATA, p["name"] + "_wide.json")) else p["name"]
        d = load(nm)
        x = np.array(d["x"]) * 1e3; r = np.array(d["r"]) * 1e3
        v = arr(d["fields"]["vap"]); sp = arr(d["fields"]["speed"])
        # nearest-cell resampling leaves one-column seams at block faces; a 3-point median along x removes them
        vf = np.where(np.isnan(v), 0.0, v); vf = median_filter(vf, size=(1, 3)); vf[np.isnan(v)] = np.nan
        # the solution has a thin seam of low vapour fraction along the mesh block face in the plane of the disc's downstream
        # face (x = ts + h + tp), beyond the disc radius, where there is no wall; it is bridged here by interpolating along x
        # (stated in the caption)
        g_ = RES["geometry"]["trim"]; xf = (g_["ts"] + RES["geometry"]["lifts"]["full"] + g_["tp"]) * 1e3; rp = g_["Dp"] / 2 * 1e3
        band = np.where(np.abs(x - xf - 0.8) < 1.3)[0]
        if len(band) and band[0] > 0 and band[-1] < len(x) - 1:
            j0, j1 = band[0] - 1, band[-1] + 1
            for i_ in np.where(r > rp + 0.5)[0]:
                a0, a1 = vf[i_, j0], vf[i_, j1]
                if not (np.isnan(a0) or np.isnan(a1)):
                    vf[i_, band] = a0 + (a1 - a0) * (x[band] - x[j0]) / (x[j1] - x[j0])
        ext = [x[0], x[-1], 0, r[-1]]
        ax.imshow(sp, origin="lower", extent=ext, cmap="Blues", vmin=0, vmax=7, aspect="equal", interpolation="bilinear", alpha=0.85)
        vm = np.ma.masked_less(np.ma.masked_invalid(vf), 0.02)
        ax.imshow(vm, origin="lower", extent=ext, cmap=VAP_MAP, vmin=0, vmax=1, aspect="equal", interpolation="bilinear")
        draw_trim(ax, "full", mirror=False, xlim=(x[0], x[-1]))
        if tap < x[-1]:
            ax.plot([tap, tap], [r[-1] * 0.62, r[-1] * 0.98], color=NAVY, lw=1.2); ax.text(tap + 3, r[-1] * 0.75, "p₂ tap", fontsize=8.5, color=NAVY)
        ax.set_xlim(x[0], x[-1]); ax.set_ylim(0, r[-1]); ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
        for s_ in ax.spines.values(): s_.set_visible(False)
        ax.set_title(f"Outlet set to {p['p2_set'] / 1e3:.0f} kPa(a); last-0.02 s means: tap {p['p2'] / 1e3:.0f} kPa(a), x = {p['x']:.2f}, "
                     f"vapour {p['vap_mm3'] / 1000:.0f} cm³ ({p['history'][-1]['vap'] / 1000:.0f} cm³ at the end)", fontsize=9.6, loc="left")
    fig.subplots_adjust(hspace=0.35)
    save(fig, SLUG, "fig5-vapour")


# ---- Figure 6: mesh study -------------------------------------------------------------------------------------------------
def fig6_mesh():
    fig, axs = plt.subplots(1, 3, figsize=(11.2, 3.7))
    OD = RES.get("orifice_dev", RES["orifice"])
    def series(blk, key):
        lv = [k for k in ("c", "m", "f") if k in blk["meshes"]]
        return [blk["meshes"][k]["cells"] for k in lv], [blk["meshes"][k][key] for k in lv]
    def ticks(ax, ns):
        ax.set_xscale("log"); ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.xaxis.set_major_locator(matplotlib.ticker.FixedLocator(sorted(ns)))
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1e3:.0f}k"))
        ax.set_xlabel("Cells in the 5° wedge")
    a0, a1, a2 = axs
    n, v = series(OD, "C_corner"); a0.plot(n, v, "o-", color=BLUE, label="developed inlet")
    n2, v2 = series(RES["orifice"], "C_corner"); a0.plot(n2, v2, "o--", color=GREY, label="uniform inlet")
    iso = RES["iso"]["C_corner"]; u = 0.005 + 0.9 * (0.75 - RES["geometry"]["beta"]) * (2.8 - RES["line"]["D"] / 0.0254) / 100
    a0.axhspan(iso * (1 - u), iso * (1 + u), color=GREEN, alpha=0.18, lw=0); a0.axhline(iso, color=GREEN_D, lw=1.2, label="ISO 5167-2 ± uncertainty")
    g = OD.get("gci", {}).get("C_corner", {})
    if g.get("converging") and g.get("extrapolated"): a0.axhline(g["extrapolated"], color=BLUE, lw=1, ls=(0, (4, 3)))
    a0.set_title("Orifice: $C$, corner taps", loc="left", fontsize=10.5); a0.legend(fontsize=8.2, loc="center right"); ticks(a0, n)
    n, v = series(RES["trim"]["full"], "kv"); a1.plot(n, v, "o-", color=GREEN_D)
    a1.set_title("Trim, full lift: $K_v$ (m³/h)", loc="left", fontsize=10.5); ticks(a1, n)
    nA, vA = series(OD, "sigma_i"); a2.plot(nA, vA, "o-", color=BLUE, label="orifice, developed inlet")
    nB, vB = series(RES["trim"]["full"], "sigma_i"); a2.plot(nB, vB, "o-", color=GREEN_D, label="trim, full lift")
    a2.set_title("σᵢ from the lowest mean pressure", loc="left", fontsize=10.5); a2.legend(fontsize=8.4); ticks(a2, [15e3, 30e3, 60e3, 100e3])
    fig.subplots_adjust(wspace=0.32)
    save(fig, SLUG, "fig6-mesh")


def field_panel(ax, name, title, show_min=True, xl=None, rlim=None):
    d = load(name)
    x = np.array(d["x"]) * 1e3; r = np.array(d["r"]) * 1e3
    cp = arr(d["fields"]["cp"])
    ext = [x[0], x[-1], -r[-1], r[-1]]
    full = np.vstack([cp[::-1], cp[1:]])
    im = ax.imshow(full, origin="lower", extent=ext, cmap=CP_MAP, vmin=-1.0, vmax=1.6, aspect="equal", interpolation="bilinear")
    stream(ax, d, color="white", lw=0.6, density=1.0)
    if d["kind"] == "trim": draw_trim(ax, d["lift"])
    else: walls_orifice(ax, x0=x[0], x1=x[-1])
    if show_min:
        ax.plot(d["x_min"] * 1e3, d["r_min"] * 1e3, marker="o", ms=6, mfc="none", mec=ORANGE, mew=1.6)
    rl = rlim or r[-1]
    if d["kind"] != "trim" and rl > Vv.R * 1e3 + 4:          # same box as the trim panels: pipe wall drawn out to the panel edge
        for s_ in (1, -1): ax.add_patch(Rectangle((-200, s_ * Vv.R * 1e3), 400, s_ * (rl - Vv.R * 1e3), fc=WALL, ec="none"))
    ax.set_xlim(xl or (x[0], x[-1])); ax.set_ylim(-rl, rl)
    ax.set_title(title, loc="left", fontsize=10.2); ax.grid(False)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    return im


def fig3_fields(level="m"):
    fig, axs = plt.subplots(2, 2, figsize=(11.2, 6.4))
    names = [(f"orifice_{level}", "(a) Orifice plate"), (f"trim_full_{level}", "(b) Trim, full lift"),
             (f"trim_half_{level}", "(c) Trim, half lift"), (f"trim_quarter_{level}", "(d) Trim, quarter lift")]
    im = None
    rl = max(np.array(load(n)["r"])[-1] * 1e3 for n, _ in names if os.path.exists(os.path.join(DATA, n + ".json")))
    for ax, (n, t) in zip(axs.ravel(), names):
        if os.path.exists(os.path.join(DATA, n + ".json")): im = field_panel(ax, n, t, xl=(-25, 100), rlim=rl)
        else: ax.set_visible(False)
    cb = fig.colorbar(im, ax=axs, orientation="horizontal", fraction=0.04, pad=0.04, aspect=50)
    cb.set_label("Pressure coefficient (p − p₂) / (p₁ − p₂); circle: lowest mean pressure", color=NAVY)
    save(fig, SLUG, "fig3-fields")


# ---- live Figure 3 (content/journal/live/vlv34.html; assets/js/vlv34.js) -----------------------------------------------
def _interp(F, x, r, xs, rs):
    i = (x - xs[0]) / (xs[1] - xs[0]); j = (r - rs[0]) / (rs[1] - rs[0])
    if i < 0 or j < 0 or i >= len(xs) - 1 or j >= len(rs) - 1: return None
    i0, j0 = int(i), int(j); a, b = i - i0, j - j0
    q = (F[j0, i0], F[j0, i0 + 1], F[j0 + 1, i0], F[j0 + 1, i0 + 1])
    w = ((1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b)
    ok = [(wi, qi) for wi, qi in zip(w, q) if not np.isnan(qi)]
    if len(ok) < 2 or sum(wi for wi, _ in ok) < 0.25: return None      # in or against a wall
    return sum(wi * qi for wi, qi in ok) / sum(wi for wi, _ in ok)


def streamlines(d, seeds, ds=0.25, nmax=2400, closed=False):
    """Trace streamlines (mm) through the resampled field with Heun steps of fixed length; returns lists of [x, r, t]
    with t the travel time in mm per (mean pipe speed)."""
    xs = np.array(d["x"]) * 1e3; rs = np.array(d["r"]) * 1e3
    xs = np.linspace(xs[0], xs[-1], len(xs)); rs = np.linspace(rs[0], rs[-1], len(rs))
    ux, ur = arr(d["fields"]["ux"]), arr(d["fields"]["ur"])
    out = []
    for x, r in seeds:
        pts, t = [[x, r, 0.0]], 0.0; x0, r0 = x, r
        for n in range(nmax):
            u1, v1 = _interp(ux, x, r, xs, rs), _interp(ur, x, r, xs, rs)
            if u1 is None or v1 is None: break
            sp = math.hypot(u1, v1)
            if sp < 1e-3: break
            xm, rm = x + 0.5 * ds * u1 / sp, max(0.0, r + 0.5 * ds * v1 / sp)
            u2, v2 = _interp(ux, xm, rm, xs, rs), _interp(ur, xm, rm, xs, rs)
            if u2 is None or v2 is None: break
            s2 = math.hypot(u2, v2)
            if s2 < 1e-3: break
            x, r = x + ds * u2 / s2, max(0.0, r + ds * v2 / s2); t += ds / s2
            if n % 5 == 4: pts.append([round(x, 1), round(r, 1), round(t, 1)])
            if closed and n > 60 and math.hypot(x - x0, r - r0) < 0.6: pts.append([round(x0, 2), round(r0, 2), round(t, 3)]); break
        if len(pts) > 8: out.append(pts)
    return out


def live_case(name, x0=-25.0, x1=100.0, nx=140):
    d = load(name)
    xs = np.array(d["x"]) * 1e3; rs = np.array(d["r"]) * 1e3
    rmax = rs[-1]; nr = int(round(nx * rmax / (x1 - x0))) + 1
    gx = np.linspace(x0, x1, nx); gr = np.linspace(0, rmax, nr)
    cp = arr(d["fields"]["cp"])
    ii = np.clip(np.round((gx - xs[0]) / (xs[1] - xs[0])).astype(int), 0, len(xs) - 1)
    jj = np.clip(np.round(gr / (rs[1] - rs[0])).astype(int), 0, len(rs) - 1)
    g = cp[np.ix_(jj, ii)]
    q = [[-999 if np.isnan(v) else int(round(v * 100)) for v in row] for row in g]
    R = Vv.R * 1e3
    if d["kind"] == "orifice":
        seeds = [(max(x0, xs[0]) + 0.5, R * math.sqrt((k + 0.5) / 16)) for k in range(16)]
        loops = [(30.0, 21.0), (55.0, 22.0), (12.0, 18.0)]
    else:
        seeds = [(max(x0, xs[0]) + 0.5, R * math.sqrt((k + 0.5) / 16)) for k in range(16)]
        o = trim_outline(d["lift"])
        loops = [((o["x3"] + o["x4"]) / 2, (o["Rp"] + o["Rb"]) / 2), (o["x4"] - 6, o["R"] + 6), (o["ts"] + 1.2, o["Rb"] - 3)]
    thru = [l for l in streamlines(d, seeds) if l[-1][0] > x1 - 6]          # keep lines that leave through the outlet
    lines = thru + streamlines(d, loops, closed=True, nmax=3000)
    out = dict(kind=d["kind"], lift=d["lift"], x0=x0, x1=x1, rmax=round(float(rmax), 2), nx=nx, nr=nr, cp=q, lines=lines,
               pmin=[round(d["x_min"] * 1e3, 2), round(d["r_min"] * 1e3, 2)])
    if d["kind"] == "trim":
        o = trim_outline(d["lift"])
        out["solids"] = [[[round(a, 2), round(b, 2)] for a, b in poly] for poly in (o["seat"], o["plug"]) + tuple(o["body"])]
    else:
        e = Vv.E_PLATE * 1e3; r_ = Vv.D_O / 2 * 1e3
        out["solids"] = [[[0, r_], [e, r_], [e, R + 4], [0, R + 4]], [[-200, R], [200, R], [200, R + 4], [-200, R + 4]]]
    return out


def live_vap(name, x0=-25.0, x1=100.0, nx=140):
    d = load(name)
    xs = np.array(d["x"]) * 1e3; rs = np.array(d["r"]) * 1e3
    rmax = rs[-1]; nr = int(round(nx * rmax / (x1 - x0))) + 1
    gx = np.linspace(x0, x1, nx); gr = np.linspace(0, rmax, nr)
    v = arr(d["fields"]["vap"])
    ii = np.clip(np.round((gx - xs[0]) / (xs[1] - xs[0])).astype(int), 0, len(xs) - 1)
    jj = np.clip(np.round(gr / (rs[1] - rs[0])).astype(int), 0, len(rs) - 1)
    g = v[np.ix_(jj, ii)]
    sparse = [[int(j), int(i), int(round(float(g[j, i]) * 100))] for j in range(nr) for i in range(nx) if np.isfinite(g[j, i]) and g[j, i] >= 0.02]
    return sparse


NAMES = {"orifice": "Orifice plate", "full": "Trim, full lift", "half": "Trim, half lift", "quarter": "Trim, quarter lift"}


MESHW = {"c": "coarse", "m": "medium", "f": "fine"}


def live_html(level="m", res_path=None, out_path=None):
    # "[ " after every bracket: the page builder links any [digits] it finds as a citation, which would break the JSON
    R = json.load(open(res_path or os.path.join(MOD, "results.json")))
    out = dict(cases={}, speed=11.0)
    ref = {}
    for key in ("orifice", "full", "half", "quarter"):
        name = f"orifice_{level}" if key == "orifice" else f"trim_{key}_{level}"
        m = R["orifice"]["meshes"][level] if key == "orifice" else R["trim"][key]["meshes"][level]
        c = live_case(name)
        c["name"] = NAMES[key]; c["kv"] = m["kv"]; c["sigma"] = m["sigma_i"]
        lift = "" if key == "orifice" else f", lift {R['geometry']['lifts'][key] * 1e3:.1f} mm"
        c["rows"] = [["Kv", f"{m['kv']:.1f} m³/h"], ["Loss coefficient K", f"{m['K']:.1f}"],
                     ["σᵢ, lowest mean pressure", f"{m['sigma_i']:.2f}"], ["Lowest pressure", f"x = {m['x_min'] * 1e3:.1f} mm, r = {m['r_min'] * 1e3:.1f} mm"]]
        marks = [dict(x=1 / m["sigma_i"], t=f"Lowest mean pressure reaches pᵥ (single-phase, {MESHW[level]} mesh): x = 1/σᵢ = {1 / m['sigma_i']:.2f}", c="#E07A3A")]
        cav = R["orifice"].get("cav") if key == "orifice" else (R["trim"]["full"].get("cav") if key == "full" else None)
        if cav and "FL" in cav: marks.append(dict(x=cav["x_choke"], t=f"Flow chokes (cavitating runs, coarse mesh): x = F{{L}}² = {cav['x_choke']:.2f}", c="#0B6FA4"))
        if key == "full": marks.append(dict(lo=0.2, hi=0.35, t="Typical onset in globe valves > 2 in. (one maker), at 75% travel: x{Fz} 0.2–0.35", c="#4D7F12"))
        c["marks"] = marks
        c["note"] = {"orifice": "The water accelerates through the hole and leaves as a jet; the lowest pressure is at the sharp edge, where the flow separates. Long eddies fill the pipe on both sides of the jet.",
                     "full": "The water runs through the seat bore, turns outward between seat and disc, and round the edge of the disc into the body, where a large eddy fills the chamber. The ring marks the lowest mean pressure.",
                     "half": "At half lift the gap between seat and disc is the throttle and the jet out of it is faster. The ring marks the lowest mean pressure.",
                     "quarter": "At quarter lift almost all the pressure drop is taken across the narrow gap between seat and disc. The ring marks the lowest mean pressure."}[key]
        out["cases"][key] = c
    cav = R["trim"]["full"]["cav"]
    frames = []
    for p in cav["points"]:
        nm = p["name"]
        if not os.path.exists(os.path.join(DATA, nm + ".json")): continue
        vl = "none" if p["vap_mm3"] < 0.5 else f"{p['vap_mm3']:.0f} mm³" if p["vap_mm3"] < 1000 else f"{p['vap_mm3'] / 1000:.1f} cm³"
        frames.append(dict(p2=p["p2"] / 1e3, x=p["x"], q=p["q_m3h"], vapl=vl, vap=live_vap(nm)))
    qmax = max(f["q"] for f in frames) if frames else 1
    _ll = R["trim"]["full"].get("cav_ll", {})
    out["sweep"] = dict(frames=frames, kv=cav.get("kv", 1), FL_cfd=cav.get("FL", 0.9), kv_ll=_ll.get("kv", cav.get("kv", 1)),
                        FL_ll=_ll.get("FL", cav.get("FL", 0.9)), qmax=qmax, q_ref=R["trim"]["full"]["meshes"][level]["q_m3h"],
                        dp_ref=(cav.get("p1", 5e5) - R["water"]["FF"] * R["water"]["pv"]) / 1e5 / (R["water"]["rho"] / 999.1),
                        qticks=[v for v in range(0, int(qmax * 1.12) + 1, 20)], step=1.6,
                        note="Lowering p₂ at fixed p₁ raises the flow until vapour forms and spreads into the body; then the flow stops rising: the valve is choked. The IEC method draws this as a sharp corner at x = F{L}²; the solid curve uses the F{L} and Kv of the runs repeated with the single-phase schemes, the dotted one the first sweep shown here. Vapour from the first sweep (coarse mesh, end of each run).")
    out["all_rows"] = [[NAMES[k], f"Kv {out['cases'][k]['kv']:.1f}, σᵢ {out['cases'][k]['sigma']:.2f}"] for k in ("orifice", "full", "half", "quarter")]
    out["note_all"] = "Closing the valve lowers Kv and raises the jet speed at the throttle for the same flow. The mean-flow cavitation index σᵢ = (p₁ − pmin)/(p₁ − p₂) changes with lift; its inverse, 1/σᵢ, is the pressure drop ratio at which the lowest mean pressure reaches the vapour pressure."
    tabs = "".join(f'<button type="button" class="v34-tab" data-v="{k}" aria-pressed="{"true" if k == "orifice" else "false"}">{t}</button>'
                   for k, t in (("orifice", "Orifice plate"), ("full", "Trim, full lift"), ("half", "Half lift"), ("quarter", "Quarter lift"),
                                ("choke", "Choking"), ("all", "Compare all")))
    html = (f'<link rel="stylesheet" href="../assets/css/vlv34.css">\n<div class="v34" id="v34" hidden>\n'
            f'<div class="v34-tabs" role="group" aria-label="Choose a view">{tabs}</div>\n'
            '<div class="v34-body"><div><canvas id="v34-canvas" class="v34-canvas" width="660" height="430" role="img" aria-label="Solved flow through the chosen restriction, mirrored about the pipe axis"></canvas>'
            '<div class="v34-keyrow"><span id="v34-klo">−1.0</span><span class="v34-key" id="v34-key"></span><span class="v34-vkey" id="v34-vkey" style="display:none"></span><span id="v34-khi">1.6</span></div>'
            '<div class="v34-kname">Colour: pressure coefficient (p − p₂)/(p₁ − p₂), single-phase; in the choking view, orange is vapour (volume fraction 0.02 to 1). Lines: tracers moving with the solved flow; ring: lowest pressure.</div></div>\n'
            '<div class="v34-side"><h4 id="v34-h"></h4><svg id="v34-chart" class="v34-chart" viewBox="0 0 440 250" role="img" aria-label="Chart for the chosen view"></svg>\n'
            '<div class="v34-read" id="v34-read" aria-live="polite"></div>\n<p class="v34-note" id="v34-note"></p></div></div>\n'
            f'<script type="application/json" id="v34-data">{json.dumps(out, separators=(",", ":"), ensure_ascii=False).replace("[", "[ ")}</script>\n'
            '</div>\n<script src="../assets/js/vlv34.js" defer></script>\n')
    p = out_path or os.path.join(HERE, "..", "live", "vlv34.html")
    open(p, "w", encoding="utf-8").write(html)
    return p


if __name__ == "__main__":
    fig1_geometry(); fig2_orifice(); fig3_fields(); fig4_choking(); fig5_vapour(); fig6_mesh(); live_html()
    print("figures written")
