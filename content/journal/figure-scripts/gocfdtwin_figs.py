"""Figures for Chmltech Online Journal, Vol. 106 (issue set at integration): the CFD-derived digital twin of a graphene
oxide oxidation reactor (paper_v106_i67.py).
Data: content/journal/proc/models/gocfdtwin/results.json (summarise.py) and fields/*.json (fields.py).
Writes SVGs to content/journal/figures/<slug>/ and the live Figure 5 data into content/journal/live/gtw.html.
Usage: python3 -I content/journal/figure-scripts/gocfdtwin_figs.py [fig ids]"""
import json, math, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from style import save, NAVY, BLUE, BRIGHT, GREEN, GREEN_D, ORANGE, GREY, LIGHT

ROOT = os.path.join(HERE, "..", "..", "..")
MOD = os.path.join(HERE, "..", "proc", "models", "gocfdtwin")
sys.path.insert(0, os.path.join(HERE, "..", "proc"))
import paper_v106_i67 as PAPER
SLUG = PAPER.SLUG
RES = json.load(open(os.path.join(MOD, "results.json")))
HOT = LinearSegmentedColormap.from_list("hot", ["#F4F7FB", "#FCE3C9", "#F7B27A", "#E9794A", "#C2412D", "#7A1F1F"])
WALL, ANCH = "#C9D2DE", "#2D3748"
RED = "#C2412D"
NAMES = PAPER.BATCH_NAMES


def F(name):
    p = os.path.join(MOD, "fields", name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def arrow(ax, p0, p1, color=NAVY, dashed=False, lw=1.4, head=0.018, width=0.011, zorder=3):
    """line from p0 to the base of a solid head whose tip is p1; the line meets the head at its base midpoint"""
    p0, p1 = np.array(p0, float), np.array(p1, float); d = p1 - p0; L = np.hypot(*d); u = d / L; nrm = np.array([-u[1], u[0]])
    base = p1 - u * head
    ax.plot([p0[0], base[0]], [p0[1], base[1]], color=color, lw=lw, ls=(0, (4, 3)) if dashed else "-", solid_capstyle="butt",
            dash_capstyle="butt", zorder=zorder)
    ax.add_patch(Polygon([p1, base + nrm * width, base - nrm * width], closed=True, fc=color, ec="none", zorder=zorder))


def box(ax, x, y, w, h, text, fc="#FFFFFF", ec=NAVY, fs=9.5, color=NAVY, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006,rounding_size=0.012", fc=fc, ec=ec, lw=1.1, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color, zorder=4, fontweight="600" if bold else "normal")


# ---- Figure 1: plant, signals, twin ------------------------------------------------------------------------------------
def fig1():
    fig = plt.figure(figsize=(10.6, 4.6)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1.0); ax.set_ylim(0, 0.44); ax.axis("off")
    # vessel section (left)
    x0, y0, W, H = 0.05, 0.06, 0.20, 0.24
    ax.add_patch(Rectangle((x0 - 0.012, y0 - 0.012), W + 0.024, H + 0.012, fc="#BFE0F3", ec=BLUE, lw=0.9))
    ax.add_patch(Rectangle((x0, y0), W, H, fc="#FBEADB", ec="none"))
    ax.add_patch(Rectangle((x0, y0 + 0.80 * H), W, 0.20 * H, fc="#F2B38A", ec="none"))        # warm surface layer
    for s in (0, 1):
        xa = x0 + W / 2 + (1 if s else -1) * 0.41 * W
        ax.add_patch(Rectangle((xa - 0.04 * W * (0 if s else 1), y0 + 0.05 * H), 0.04 * W, 0.95 * H, fc=ANCH, ec="none"))
    ax.add_patch(Rectangle((x0 + 0.05 * W, y0 + 0.05 * H), 0.90 * W, 0.08 * H, fc=ANCH, ec="none"))
    ax.add_patch(Rectangle((x0 + W / 2 - 0.006, y0 + 0.05 * H), 0.012, H + 0.06, fc=ANCH, ec="none"))
    ax.plot([x0, x0 + W], [y0 + H, y0 + H], color=BLUE, lw=0.9, ls=(0, (4, 3)))
    xf = x0 + W / 2 + 0.30 * W
    arrow(ax, (xf, y0 + H + 0.06), (xf, y0 + H - 0.004), color=ORANGE)
    ax.text(xf + 0.006, y0 + H + 0.062, "KMnO₄ feed F", color=ORANGE, fontsize=9, va="bottom")
    xp = x0 + W / 2 - 0.25 * W
    ax.plot([xp, xp], [y0 + 0.5 * H, y0 + H + 0.05], color=GREEN_D, lw=2.4, solid_capstyle="butt")
    ax.add_patch(plt.Circle((xp, y0 + 0.5 * H), 0.006, fc=GREEN_D, ec="none", zorder=5))
    ax.text(xp - 0.006, y0 + H + 0.052, "thermocouple", color=GREEN_D, fontsize=9, ha="right", va="bottom")
    from matplotlib.patches import Ellipse
    for cx in (x0 + 0.27 * W, x0 + 0.73 * W):                                                  # faint circulation loops
        ax.add_patch(Ellipse((cx, y0 + 0.52 * H), 0.30 * W, 0.62 * H, fc="none", ec=BLUE, lw=0.7, ls=(0, (2, 2)), alpha=0.45))
    ax.text(x0 + 0.70 * W, y0 + 0.90 * H, "hidden\nhot spot", color=RED, fontsize=8.5, ha="center", va="center")
    ax.text(x0 + W + 0.016, y0 + 0.02, "jacket\nTin, Tout", color=BLUE, fontsize=8.5, va="bottom")
    ax.text(x0 + W / 2, y0 - 0.03, "Virtual plant: CFD on the frozen anchor flow\n(3D, 53,760 cells; the truth)", ha="center", va="top", fontsize=9.5, color=NAVY)
    # signals
    sx = 0.34
    sig = ["thermocouple T (one point)", "jacket inlet and outlet T", "feed rate (from feed mass)", "stirrer speed"]
    for i, t in enumerate(sig):
        yy = 0.30 - i * 0.052
        box(ax, sx, yy - 0.018, 0.20, 0.036, t, fs=8.8)
        arrow(ax, (0.275, yy), (sx - 0.006, yy), color=GREY)
        ye = 0.1855 - i * 0.0135                                   # evenly over the middle of the EKF box's left edge
        ax.plot([sx + 0.206, 0.566], [yy, ye], color=GREY, lw=1.4, ls=(0, (4, 3)), dash_capstyle="butt", zorder=3)
        arrow(ax, (0.566, ye), (0.594, ye), color=GREY, dashed=True, head=0.013, width=0.0055)
    ax.text(sx + 0.10, 0.345, "Measured signals", ha="center", fontsize=9.5, color=NAVY, fontweight="600")
    # twin
    box(ax, 0.60, 0.235, 0.17, 0.07, "Ring model from the CFD\n(280 rings, r–z)", fc="#EAF3FA", fs=9)
    box(ax, 0.60, 0.13, 0.17, 0.07, "Extended Kalman filter\n(heat, UA, coolant)", fc="#EAF3FA", fs=9)
    arrow(ax, (0.685, 0.229), (0.685, 0.206), color=NAVY)
    ax.text(0.685, 0.33, "Digital twin", ha="center", fontsize=10, color=NAVY, fontweight="600")
    outs = ["hottest-zone temperature\n± 95% band", "where the hot\nregion is", "heat, UA and\ncoolant factors"]
    for i, t in enumerate(outs):
        yy = 0.26 - i * 0.075
        box(ax, 0.82, yy - 0.028, 0.17, 0.056, t, fs=8.6, fc="#F4F7FB")
        arrow(ax, (0.776, 0.165), (0.814, yy), color=NAVY)
    ax.text(0.80, 0.045, "Scored against the CFD truth at cells the filter never sees.\nResearch estimator, not a safety basis.",
            ha="center", fontsize=8.8, color=GREY, va="center")
    save(fig, SLUG, "fig1-concept")


# ---- Figure 2: what the virtual plant does -------------------------------------------------------------------------------
def fig2():
    M = RES["main"]; order = PAPER.MAIN
    fig, axs = plt.subplots(2, 5, figsize=(12.4, 5.6), sharex=False, sharey=True)
    for ax, n in zip(axs.ravel(), order):
        m = M[n]; s = m["series"]; t = np.array(s["t"]) / 60
        ax.plot(t, s["cell"], color=RED, lw=1.6, label="hottest cell")
        ax.plot(np.array(s["at"]) / 60, s["zone_hot"], color=ORANGE, lw=1.6, label="hottest of 24 zones")
        ax.plot(t, s["mean"], color=NAVY, lw=1.4, label="volume mean")
        ax.plot(t, s["probe"], color=GREEN_D, lw=1.1, label="thermocouple")
        ax.axhline(55, color=GREY, lw=0.9, ls=(0, (4, 3)))
        ax.set_title(f"{n}: {NAMES[n]}", fontsize=9.3, loc="left")
        ax.set_ylim(0, 105)
        if m["t_event"]: ax.axvline(m["t_event"] / 60, color=RED, lw=0.8, ls=(0, (2, 2)))
    for ax in axs[1]: ax.set_xlabel("time (min)")
    for ax in axs[:, 0]: ax.set_ylabel("temperature (°C)")
    axs[0, 0].legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    save(fig, SLUG, "fig2-truth")


# ---- Figure 3: model construction --------------------------------------------------------------------------------------
def fig3():
    D = RES["dev"]; d2 = F("dev_D2")
    fig = plt.figure(figsize=(12.0, 4.6))
    ax = fig.add_axes([0.06, 0.16, 0.42, 0.74])
    rows = D["rows"]; labs = [r["label"] for r in rows]
    x = np.arange(len(rows)); w = 0.26
    for j, (b, c) in enumerate((("D1", BLUE), ("D2", ORANGE), ("D3", GREEN_D))):
        ax.bar(x + (j - 1) * w, [r["per_batch"].get(b, {}).get("rms_hot", np.nan) for r in rows], w, color=c, label=PAPER.DEV_NAMES[b])
    ax.set_xticks(x); ax.set_xticklabels([PAPER.CONS_SHORT[l] for l in labs], rotation=40, ha="right", fontsize=8.3)
    ax.set_ylabel("RMS error of the hottest zone (K)"); ax.legend(fontsize=8, loc="upper right")
    ax.set_title("(a) Open loop with the true heat: error against the CFD", loc="left", fontsize=10.5)
    if d2:
        T = np.array(d2["truth_z24"]); Z = np.array(d2["zones24_z24"]); Rr = np.array(d2["rings280_z24"])
        vmin, vmax = float(min(T.min(), Z.min(), Rr.min())), float(max(T.max(), Z.max(), Rr.max()))
        for j, (arr, ttl) in enumerate(((T, "CFD truth"), (Z, "24 zones, tracer"), (Rr, "280 rings"))):
            a2 = fig.add_axes([0.54 + j * 0.15, 0.16, 0.13, 0.66])
            grid = arr.reshape(3, 2, 4).mean(axis=2)                       # (z third, r bin)
            im = a2.imshow(grid, origin="lower", cmap=HOT, vmin=vmin, vmax=vmax, aspect="auto", extent=(0, 0.5, 0, 1))
            for zz in range(3):
                for rr in range(2):
                    dark = (grid[zz, rr] - vmin) / (vmax - vmin) > 0.6
                    a2.text(0.125 + rr * 0.25, (zz + 0.5) / 3, f"{grid[zz, rr]:.0f}", ha="center", va="center", fontsize=9, color="#FFFFFF" if dark else NAVY)
            a2.set_title(ttl, fontsize=9.5); a2.set_xticks([0, 0.37, 0.5]); a2.set_xticklabels(["0", "0.37", "0.5"], fontsize=8)
            a2.set_yticks([0, 1 / 3, 2 / 3, 1]); a2.set_yticklabels(["0", "H/3", "2H/3", "H"] if j == 0 else [], fontsize=8); a2.grid(False)
            a2.set_xlabel("r / T", fontsize=8.5)
        fig.text(0.54, 0.92, f"(b) 100 L, 20 rpm, 200 cP (D2) at the end of the feed: zone means (°C)", fontsize=10.5, color=NAVY, fontweight="600")
    save(fig, SLUG, "fig3-construction")


# ---- Figure 4: estimates against the truth -----------------------------------------------------------------------------
def fig4():
    M = RES["main"]; pick = PAPER.FIG4
    fig, axs = plt.subplots(2, 3, figsize=(12.4, 6.4), sharey=False)
    for ax, n in zip(axs.ravel(), pick):
        m = M[n]; s = m["series"]; t = np.array(s["t"]) / 60
        e, sd = np.array(s["ekf"]), np.array(s["ekf_sd"])
        ax.fill_between(t, e - 1.96 * sd, e + 1.96 * sd, color=BRIGHT, alpha=0.22, lw=0, label="twin 95% band")
        ax.plot(np.array(s["at"]) / 60, s["zone_hot"], color=ORANGE, lw=2.2, label="true hottest zone")
        ax.plot(t, e, color=BLUE, lw=1.6, label="twin estimate")
        ax.plot(t, s["probe"], color=GREEN_D, lw=1.1, label="thermocouple")
        ax.plot(t, s["bulk"], color=GREY, lw=1.1, ls=(0, (4, 2)), label="batch balance")
        ax.plot(t, s["lumped"], color=NAVY, lw=1.0, ls=(0, (1, 1.5)), label="well-mixed filter")
        ax.set_title(f"{n}: {NAMES[n]}", fontsize=9.5, loc="left"); ax.set_xlabel("time (min)")
    for ax in axs[:, 0]: ax.set_ylabel("temperature (°C)")
    axs[0, 0].legend(fontsize=7.8, loc="upper left")
    fig.tight_layout(); save(fig, SLUG, "fig4-estimates")


# ---- Figure 6: alarms --------------------------------------------------------------------------------------------------
def fig6():
    M = RES["main"]; ev = [n for n in PAPER.MAIN if M[n]["t_event"] is not None]
    meth = [("ekf", "twin estimate > 55 °C", BLUE), ("ekf_upper", "twin upper bound > 55 °C", BRIGHT), ("probe", "thermocouple > 55 °C", GREEN_D),
            ("bulk", "batch balance > 55 °C", GREY), ("lumped_ekf", "well-mixed filter > 55 °C", NAVY), ("chen_local_minus_bulk", "two probes, difference > 2 K", ORANGE)]
    fig, ax = plt.subplots(figsize=(10.6, 1.0 + 0.75 * max(1, len(ev))))
    for i, n in enumerate(ev):
        y = len(ev) - 1 - i; te = M[n]["t_event"] / 60
        ax.plot([0, M[n]["spec"]["tend"] / 60], [y, y], color=LIGHT, lw=6, solid_capstyle="butt")
        ax.plot([te, te], [y - 0.32, y + 0.32], color=RED, lw=2.2)
        for j, (k, lab, c) in enumerate(meth):
            ta = M[n]["alarms"].get(k)
            if ta is None: continue
            ax.plot(ta / 60, y + (j - 2.5) * 0.09, "o", color=c, ms=6, label=lab if i == 0 else None)
    ax.plot([], [], color=RED, lw=2.2, label="hottest cell passes 55 °C (truth)")
    ax.set_yticks(range(len(ev))); ax.set_yticklabels([f"{n}: {NAMES[n]}" for n in ev[::-1]], fontsize=8.8)
    ax.set_xlabel("time (min)"); ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=3); ax.grid(axis="y", visible=False)
    save(fig, SLUG, "fig6-alarms")


# ---- Figure 7: what the filter concludes about the fault ----------------------------------------------------------------
def fig7():
    M = RES["main"]; pick = PAPER.FIG7
    fig, axs = plt.subplots(1, 3, figsize=(12.2, 3.8), sharex=True)
    lab = ("heat multiplier m", "UA multiplier u", "coolant multiplier κ")
    cols = dict(zip(pick, [BLUE, ORANGE, GREEN_D, NAVY, RED, GREY]))
    for j, key in enumerate(("m", "u", "c")):
        ax = axs[j]
        for n in pick:
            p = M[n]["params_at"]; t = np.array(p["t"]) / 60; v = np.array(p[key]); sd = np.array(p[key + "_sd"])
            ax.fill_between(t, v - 1.96 * sd, v + 1.96 * sd, color=cols[n], alpha=0.12, lw=0)
            ax.plot(t, v, color=cols[n], lw=1.5, label=f"{n}: {NAMES[n]}")
        ax.set_title(lab[j], loc="left", fontsize=10); ax.set_xlabel("time (min)")
    axs[0].legend(fontsize=7.6, loc="upper left"); fig.tight_layout(); save(fig, SLUG, "fig7-faults")


# ---- Figure 9: where the thermocouple goes ------------------------------------------------------------------------------
def fig9():
    L = RES.get("layout")
    if not L: return
    bs = [b for b in PAPER.LAYOUT_BATCHES if b in L]
    probes = [tuple(p) for p in RES["setup"]["probes"]]
    fig, axs = plt.subplots(1, len(bs), figsize=(3.6 * len(bs) + 0.8, 3.9), squeeze=False)
    for ax, b in zip(axs[0], bs):
        one = L[b]["one"]
        for th, mk, c in ((0, "o", ORANGE), (90, "s", BLUE), (180, "D", GREEN_D), (270, "^", NAVY)):
            xs, ys, vs = [], [], []
            for p in probes:
                if p[2] != th: continue
                key = str((p[0], p[1], int(p[2])))
                xs.append(p[0] + (th / 90 - 1.5) * 0.012); ys.append(p[1]); vs.append(one[key]["rms"] if key in one else np.nan)
            ax.scatter(xs, ys, s=[18 + 14 * min(v, 12) for v in vs], marker=mk, c=c, alpha=0.8, label=f"{th}° from the feed")
            if th == 180:
                for x_, y_, v_ in zip(xs, ys, vs): ax.text(x_ + 0.016, y_, f"{v_:.1f}", fontsize=7.5, va="center", color=NAVY)
        mp = RES["setup"]["main_probe"]; ax.scatter([mp[0] + 0.006], [mp[1]], s=160, facecolors="none", edgecolors=RED, lw=1.4, label="main position")
        ax.set_xlim(0.1, 0.4); ax.set_ylim(0.1, 1.0); ax.set_xlabel("probe radius r / T"); ax.set_title(f"{b}: {NAMES[b]}", fontsize=9.5, loc="left")
    axs[0, 0].set_ylabel("probe depth z / H")
    h, l = axs[0, 0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=5, fontsize=8.5, bbox_to_anchor=(0.5, -0.06))
    fig.tight_layout(); save(fig, SLUG, "fig9-layout")


# ---- Figure 8: robustness and sensor trouble ----------------------------------------------------------------------------------------------
def fig8():
    M = RES["main"]; S = RES.get("sensor") or {}
    order = PAPER.MAIN
    var = [("ekf", "twin (as set)", BLUE), ("ekf_noQ", "no model-error noise", BRIGHT), ("ekf_wrongtau", "wrong dissolution time", ORANGE),
           ("ekf_wrongtau_noQ", "wrong time, no model noise", RED), ("probe", "thermocouple", GREEN_D), ("lumped_ekf", "well-mixed filter", NAVY)]
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13.0, 4.0), gridspec_kw=dict(width_ratios=[2.3, 1])); x = np.arange(len(order)); w = 0.13
    for j, (k, lab, c) in enumerate(var):
        ax.bar(x + (j - 2.5) * w, [M[n]["scores"][k]["rms"] for n in order], w, color=c, label=lab)
    ax.set_xticks(x); ax.set_xticklabels(order); ax.set_ylabel("RMS error of the hottest zone (K)"); ax.set_yscale("log")
    ax.legend(fontsize=7.6, ncol=2, loc="upper left"); ax.set_title("(a) model-error noise and kinetics", fontsize=9.5, loc="left")
    sb = [n for n, d in S.items() if isinstance(d, dict) and "ok" in d]
    sv = [("ok", "as set", BLUE), ("drift", "drift 1 K/h", ORANGE), ("loss900", "lost at 15 min", RED), ("noswitch", "ignores speed change", GREY)]
    xb = np.arange(len(sb)); wb = 0.2
    for j, (k, lab, c) in enumerate(sv):
        use = [n for n in sb if k in S[n] and (k != "noswitch" or n == "S1")]
        xs_ = [xi + (j - 1.5) * wb for xi, n in zip(xb, sb) if n in use]; ys_ = [S[n][k]["rms"] for n in sb if n in use]
        if xs_: bx.bar(xs_, ys_, wb, color=c, label=lab)
    bx.set_xticks(xb); bx.set_xticklabels(sb); bx.set_ylabel("twin RMS error (K)"); bx.legend(fontsize=7.6, loc="upper left")
    bx.set_title("(b) sensor trouble", fontsize=9.5, loc="left")
    fig.tight_layout(); save(fig, SLUG, "fig8-robustness")


# ---- Figure 5 (live) print version and data -----------------------------------------------------------------------------
def fig5():
    pick = PAPER.LIVE_BATCHES; data = {"order": pick + ["all"], "batches": {}}
    flows = {k: F("flow_" + k) for k in ("v100_40rpm_50cP", "v100_20rpm_200cP", "v100_40rpm_200cP")}
    for n in pick:
        d = F(n)
        if not d: continue
        segs = d["spec"]["segments"]
        data["batches"][n] = dict(title=f"{n}: {NAMES[n]}", tend=d["spec"]["tend"], tf=d["spec"]["tf"],
                                  t_truth=d["t_truth"], truth=d["truth"], t_twin=d["t_twin"], twin=d["twin"], series=d["series"],
                                  zone=d["zone_hot"], flows=[[s["t0"], s["flow"]] for s in segs], r_edges=d["r_edges"], z_edges=d["z_edges"],
                                  event=RES["main"][n]["t_event"], note=PAPER.LIVE_NOTE[n])
    data["flows"] = {k: dict(rc=v["rc"][::1], zc=v["zc"], ur=v["ur"], uz=v["uz"], rpm=v["rpm"]) for k, v in flows.items() if v}
    data["probe"] = list(RES["setup"]["main_probe"])
    js = json.dumps(data, separators=(",", ":"))
    html = open(os.path.join(HERE, "..", "live", "gtw.html")).read()
    import re
    html = re.sub(r'(<script type="application/json" id="gtw-data">).*?(</script>)', lambda m_: m_.group(1) + js + m_.group(2), html, flags=re.S)
    open(os.path.join(HERE, "..", "live", "gtw.html"), "w").write(html)
    # print version: truth vs twin sections at three times for the first batch, and its chart
    n = pick[0]; d = F(n)
    fig = plt.figure(figsize=(11.6, 4.4))
    times = [d["spec"]["tf"] * 0.33, d["spec"]["tf"], d["spec"]["tend"]]
    vmin = min(min(map(min, d["truth"][0])), 0); allv = [v for fr in d["truth"] for row in fr for v in row] + [v for fr in d["twin"] for row in fr for v in row]
    vmin, vmax = min(allv), max(allv)
    re_, ze_ = d["r_edges"], d["z_edges"]
    for j, tt in enumerate(times):
        kt = int(np.argmin([abs(t - tt) for t in d["t_truth"]])); kw = int(np.argmin([abs(t - tt) for t in d["t_twin"]]))
        ax = fig.add_axes([0.03 + j * 0.15, 0.14, 0.13, 0.72])
        A = np.array(d["truth"][kt]); B = np.array(d["twin"][kw])
        ax.pcolormesh(-np.array(re_[::-1]), ze_, A[:, ::-1], cmap=HOT, vmin=vmin, vmax=vmax, shading="flat", edgecolors="none", antialiased=False, rasterized=False, linewidth=0)
        ax.pcolormesh(re_, ze_, B, cmap=HOT, vmin=vmin, vmax=vmax, shading="flat", edgecolors="none", antialiased=False, linewidth=0)
        ax.axvline(0, color=NAVY, lw=1); ax.set_xlim(-0.5, 0.5); ax.set_ylim(0, 1); ax.set_xticks([-0.25, 0.25]); ax.set_xticklabels(["truth", "twin"], fontsize=8.5)
        ax.set_yticks([]); ax.grid(False); ax.set_title(f"{tt / 60:.0f} min", fontsize=9.5)
        pr = RES["setup"]["main_probe"]; ax.plot([pr[0]], [pr[1]], "o", color=GREEN_D, ms=5)
    ax2 = fig.add_axes([0.54, 0.14, 0.44, 0.72]); s = d["series"]; t = np.array(s["t"]) / 60
    e, sd = np.array(s["ekf"]), np.array(s["ekf_sd"])
    ax2.fill_between(t, e - 1.96 * sd, e + 1.96 * sd, color=BRIGHT, alpha=0.22, lw=0, label="twin 95% band")
    ax2.plot(np.array(d["zone_hot"]["t"]) / 60, d["zone_hot"]["v"], color=ORANGE, lw=2.2, label="true hottest zone")
    ax2.plot(t, e, color=BLUE, lw=1.6, label="twin estimate"); ax2.plot(t, s["cell"], color=RED, lw=1.2, label="true hottest cell")
    ax2.plot(t, s["probe"], color=GREEN_D, lw=1.1, label="thermocouple"); ax2.axhline(55, color=GREY, lw=0.9, ls=(0, (4, 3)))
    ax2.set_xlabel("time (min)"); ax2.set_ylabel("temperature (°C)"); ax2.legend(fontsize=8, loc="upper left"); ax2.set_title(f"{n}: {NAMES[n]}", loc="left", fontsize=10)
    save(fig, SLUG, "fig5-live")


FIGS = dict(fig1=fig1, fig2=fig2, fig3=fig3, fig4=fig4, fig5=fig5, fig6=fig6, fig7=fig7, fig8=fig8, fig9=fig9)
if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        FIGS[k](); print("ok", k)
