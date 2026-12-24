"""Figures for Chmltech Online Journal, Vol. 106 (issue set at integration): How Fast Can You Add Permanganate? CFD of
Hot Spots in Graphene Oxide Oxidation, from Glassware to Pilot Reactor.
Data: content/journal/proc/models/gocfd/results.json (summarise.py), le2023_trace.json (digitized from Le et al. 2023,
Figure 3A; the figure itself is not reproduced), the lumped model (lumped.py), the study files results_*.json and the
resampled fields in models/gocfd/fields/*.json (fields.py). Writes SVGs to content/journal/figures/<slug>/ and the live
Figure 5 (content/journal/live/gox.html; script assets/js/gox.js).
Usage: python3 -I content/journal/figure-scripts/gocfd_figs.py [fig ids]"""
import json, math, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Wedge, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from style import save, NAVY, BLUE, BRIGHT, GREEN, GREEN_D, ORANGE, GREY, LIGHT

ROOT = os.path.join(HERE, "..", "..", "..")
MOD = os.path.join(HERE, "..", "proc", "models", "gocfd")
sys.path.insert(0, MOD)
os.chdir(MOD)
import geom, lumped as LM, studies as S, props as P
SLUG = "how-fast-can-you-add-permanganate-cfd-of-hot-spots-in-graphene-oxide-oxidation-from-glassware-to-pilot-reactor"
RES = json.load(open(os.path.join(MOD, "results.json")))
J = lambda p: json.load(open(os.path.join(MOD, p))) if os.path.exists(os.path.join(MOD, p)) else None
WALL, WALL_E, ANCH = "#C9D2DE", "#4A5568", "#2D3748"
SPEED = LinearSegmentedColormap.from_list("spd", ["#F4F7FB", "#C9DDEE", "#7FB2D9", "#2F7FBF", "#0B4F8A", "#0B2A5A"])
HOT = LinearSegmentedColormap.from_list("hot", ["#F4F7FB", "#FCE3C9", "#F7B27A", "#E9794A", "#C2412D", "#7A1F1F"])
VNAME = {"lab": "1.2 L lab reactor (255 mL)", "v05": "0.5 L stand-in for Le's beaker", "v10": "10 L", "v100": "100 L", "v1000": "1,000 L"}


def field(name):
    p = os.path.join(MOD, "fields", name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


# ---- Figure 1: the vessel, the anchor and the scale-up family ---------------------------------------------------------
def fig1():
    fig = plt.figure(figsize=(10.4, 4.3))
    ax = fig.add_axes([0.02, 0.08, 0.30, 0.86]); ax2 = fig.add_axes([0.33, 0.08, 0.25, 0.86]); ax3 = fig.add_axes([0.62, 0.12, 0.37, 0.80])
    g = geom.vessel("v100"); T, H = g["T"], g["H"]; k = 1 / T
    # (a) r-z section, both halves
    for s in (1, -1):
        ax.add_patch(Rectangle((s * 0.5, 0), s * 0.035, H * k, fc=WALL, ec="none"))
        ax.add_patch(Rectangle((s * 0.5 + s * 0.035, -0.035), s * 0.06, H * k + 0.035, fc="#BFE0F3", ec=BLUE, lw=0.8))
        ax.add_patch(Rectangle((s * g["arm_r0"] * k, g["bar_z0"] * k), s * (g["arm_r1"] - g["arm_r0"]) * k, (g["arm_z1"] - g["bar_z0"]) * k, fc=ANCH, ec="none"))
        ax.add_patch(Rectangle((0, g["bar_z0"] * k), s * g["arm_r1"] * k, (g["bar_z1"] - g["bar_z0"]) * k, fc=ANCH, ec="none"))
    ax.add_patch(Rectangle((-0.5, -0.035), 1.0, 0.035, fc=WALL, ec="none"))
    ax.add_patch(Rectangle((-g["r_shaft"] * k, 0.05), 2 * g["r_shaft"] * k, 1.30, fc=ANCH, ec="none"))
    ax.plot([-0.5, 0.5], [H * k, H * k], color=BLUE, lw=1.0, ls=(0, (4, 3)))
    fz = 0.30; ax.add_patch(Rectangle((fz - 0.05, H * k - 0.10), 0.10, 0.10, fc=ORANGE, ec="none", alpha=0.9))
    ax.annotate("", xy=(fz, H * k - 0.02), xytext=(fz, H * k + 0.22), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6))
    ax.text(fz + 0.03, H * k + 0.24, "KMnO₄ feed\n(or acid pour)", color=ORANGE, fontsize=9, va="bottom")
    ax.text(0.66, 0.55, "jacket", color=BLUE, fontsize=9, rotation=90, va="center")
    ax.text(-0.66, H * k + 0.03, "free surface (slip)", color=BLUE, fontsize=8.5, va="bottom")
    ax.annotate("", xy=(-0.45, -0.12), xytext=(0.45, -0.12), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=0.9))
    ax.text(0, -0.15, "anchor D = 0.9T, arms 0.37T–0.45T", fontsize=8.5, color=NAVY, ha="center", va="top")
    ax.set_xlim(-0.72, 0.78); ax.set_ylim(-0.30, 1.42); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("(a) Section: anchor, jacket, feed zone", loc="left", fontsize=10.5)
    # (b) top view with the rotating frame
    th = np.linspace(0, 2 * np.pi, 200)
    ax2.add_patch(Circle((0, 0), 0.5, fc="#F4F7FB", ec=WALL_E, lw=1.0)); ax2.add_patch(Circle((0, 0), 0.585, fc="none", ec=BLUE, lw=0.8))
    for s in (1, -1):
        ax2.add_patch(Rectangle((s * 0.37, -0.012), s * 0.08, 0.024, fc=ANCH, ec="none"))
        ax2.add_patch(Rectangle((0, -0.012), s * 0.45, 0.024, fc=ANCH, ec="none", alpha=0.45))
    ax2.add_patch(Circle((0, 0), 0.05, fc=ANCH, ec="none"))
    ax2.add_patch(Wedge((0, 0), 0.35, 80, 100, width=0.10, fc=ORANGE, ec="none"))
    a = FancyArrowPatch((0.38, 0.30), (0.30, 0.38), connectionstyle="arc3,rad=0.25", arrowstyle="-|>", mutation_scale=12, color=NAVY, lw=1.2)
    ax2.add_patch(a); ax2.text(0.40, 0.40, "Ω", color=NAVY, fontsize=11)
    ax2.text(0, -0.70, "Solved in the frame turning with the anchor;\nthe feed point turns at −Ω in that frame",
             ha="center", fontsize=8.5, color=NAVY)
    ax2.set_xlim(-0.75, 0.75); ax2.set_ylim(-0.92, 0.72); ax2.set_aspect("equal"); ax2.axis("off")
    ax2.set_title("(b) Top view", loc="left", fontsize=10.5)
    # (c) the vessels to scale
    x = 0.0
    for v in ("lab", "v10", "v100", "v1000"):
        gg = geom.vessel(v)
        ax3.add_patch(Rectangle((x, 0), gg["T"], gg["H"], fc="#E3F1FA", ec=BLUE, lw=1.0))
        ax3.text(x + gg["T"] / 2, gg["H"] + 0.04, {"lab": "lab\n255 mL", "v10": "10 L", "v100": "100 L", "v1000": "1,000 L"}[v],
                 ha="center", va="bottom", fontsize=9, color=NAVY)
        rpm = 200 if v == "lab" else geom.speed_rpm(v)
        ax3.text(x + gg["T"] / 2, -0.06, f"{rpm:.0f} rpm", ha="center", va="top", fontsize=8.5, color=GREY)
        x += gg["T"] + (0.16 if v == "lab" else 0.10)
    ax3.set_xlim(-0.05, x); ax3.set_ylim(-0.2, 1.35); ax3.set_aspect("equal"); ax3.axis("off")
    ax3.set_title("(c) The four reactors to scale (tip speed 0.94 m/s)", loc="left", fontsize=10.5)
    save(fig, SLUG, "fig1-vessels")


# ---- Figure 2: calibration against Le et al. (2023) --------------------------------------------------------------------
def fig2():
    tr = J("le2023_trace.json"); pts = np.array(tr["points_min_C"])
    tm, T = LM.simulate(dict(LM.CENTRAL))
    pB = dict(LM.CENTRAL); pB["f_B"] = RES["calibration"]["back_calculation"]["B_heat_multiple_of_Lakhe_129kJ_at_UA_1.0"]
    tmB, TB = LM.simulate(pB)
    pC = dict(LM.CENTRAL); tmC, TC = tm, T
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.9), gridspec_kw=dict(width_ratios=[1.0, 1.15]))
    for ax, (a, b) in zip(axs, ((-5, 135), (290, 455))):
        s = (tm >= a) & (tm <= b)
        ax.plot(tm[s], T[s], color=BLUE, label="Lumped model, central inputs")
        if a < 200:
            sB = (tmB >= a) & (tmB <= b); ax.plot(tmB[sB], TB[sB], color=GREEN_D, ls="--", lw=1.8, label=f"Reaction heat × {pB['f_B']:.1f} (what the trace implies)")
        sp = (pts[:, 0] >= a) & (pts[:, 0] <= b)
        ax.plot(pts[sp, 0], pts[sp, 1], "o", ms=6.5, mfc="white", mec=ORANGE, mew=1.8, label="Le et al. 2023, Fig. 3A (digitized)")
        ax.set_xlim(a, b); ax.set_xlabel("Time from first KMnO₄ addition (min)")
    q = [r for r in RES.get("quench", []) if r["vessel"] == "v05"]
    if q:
        r = J("results_quench.json"); r = [x for x in r if x["vessel"] == "v05"][0]
        t = np.array(r["series"]["t"]) / 60 + 300; axs[1].plot(t, r["series"]["T_mean"], color=NAVY, lw=1.6, label="CFD stand-in, mean")
        axs[1].plot(t, r["series"]["T_max"], color=NAVY, lw=1.0, ls=":", label="CFD stand-in, hottest cell")
    axs[0].set_ylabel("Temperature (°C)"); axs[0].set_ylim(20, 52); axs[1].set_ylim(20, 125)
    axs[0].set_title("(a) Dissolution (0–30 min) and Mn(VII)–graphite step", loc="left"); axs[1].set_title("(b) Pouring into water at 300 min", loc="left")
    for x, lab in ((0, "KMnO₄"), (60, "graphite")):
        axs[0].axvline(x, color=GREY, lw=0.8, ls=":"); axs[0].text(x + 1, 50.5, lab, fontsize=8.5, color=GREY)
    axs[0].legend(loc="lower right", fontsize=8.5); axs[1].legend(loc="upper right", fontsize=8.5)
    save(fig, SLUG, "fig2-calibration")


# ---- Figure 3: solved flows ---------------------------------------------------------------------------------------------
def half_section(ax, F, title, arrows=True, vmax=0.8):
    re_, ze = np.array(F["redges"]) / F["T"], np.array(F["zedges"]) / F["T"]
    spd = np.array(F["rz"]["speed"]); m = ax.pcolormesh(re_, ze, spd, cmap=SPEED, vmin=0, vmax=vmax, shading="flat")
    if arrows:
        rc, zc = np.array(F["rc"]) / F["T"], np.array(F["zc"]) / F["T"]
        ur, uz = np.array(F["rz"]["ur"]), np.array(F["rz"]["uz"])
        sk = max(1, len(zc) // 12)
        RR, ZZ = np.meshgrid(rc, zc)
        ax.quiver(RR[::sk, ::1], ZZ[::sk, ::1], ur[::sk, ::1], uz[::sk, ::1], color="#E07A3A", scale=0.9, width=0.004, headwidth=4, headlength=4)
    a0, a1 = np.array(F["arm"]) / F["T"]; b0, b1 = np.array(F["bar"]) / F["T"]; H = F["H"] / F["T"]
    ax.add_patch(Rectangle((a0, b0), a1 - a0, H * 0.97 - b0, fc="none", ec=ANCH, lw=1.0, ls="--"))
    ax.add_patch(Rectangle((F["r_shaft"] / F["T"], b0), a1 - F["r_shaft"] / F["T"], b1 - b0, fc="none", ec=ANCH, lw=1.0, ls="--"))
    ax.set_xlim(0, 0.5); ax.set_ylim(0, H); ax.set_aspect("equal"); ax.set_title(title, loc="left", fontsize=10)
    ax.set_xlabel("r / T"); ax.grid(False)
    return m


def fig3():
    cases = [("lab_200rpm_50cP_laminar_medium", "(a) Lab, 200 rpm, 50 cP"), ("lab_200rpm_200cP_laminar_medium", "(b) Lab, 200 rpm, 200 cP"),
             ("v100_40rpm_50cP_sst_medium", "(c) 100 L, 40 rpm, 50 cP"), ("v1000_18rpm_200cP_sst_medium", "(d) 1,000 L, 18 rpm, 200 cP")]
    fig = plt.figure(figsize=(10.4, 6.6))
    pos = [[0.06, 0.70, 0.40, 0.25], [0.53, 0.70, 0.40, 0.25], [0.06, 0.07, 0.40, 0.52], [0.53, 0.07, 0.40, 0.52]]
    m = None
    for (c, t), p in zip(cases, pos):
        F = field(c)
        if not F: continue
        ax = fig.add_axes(p); m = half_section(ax, F, t); ax.set_aspect("auto"); ax.set_ylabel("z / T")
    cax = fig.add_axes([0.955, 0.07, 0.012, 0.88]); cb = fig.colorbar(m, cax=cax); cb.set_label("Mean speed / tip speed (absolute frame)")
    save(fig, SLUG, "fig3-flow")


# ---- Figure 4: the lab reactor -----------------------------------------------------------------------------------------
def fig4():
    runs = [r for r in RES["lab"]["runs"] if r.get("level", "medium") == "medium" and r["mu"] < 1]
    lab = J("results_lab.json")
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.9))
    for mu, ls in ((0.05, "-"), (0.2, "--")):
        for tau, c in ((10.0, ORANGE), (60.0, BLUE), (300.0, GREEN_D)):
            rr = sorted([r for r in runs if r["mu"] == mu and r["tau"] == tau], key=lambda r: r["rpm"])
            if rr: axs[0].plot([r["rpm"] for r in rr], [r["excess_peak"] for r in rr], ls=ls, marker="o", color=c,
                               label=f"τ = {tau:.0f} s, {mu * 1000:.0f} cP")
    axs[0].set_xlabel("Anchor speed (rpm)"); axs[0].set_ylabel("Peak of hottest cell − mean (K)"); axs[0].set_xticks([100, 150, 200])
    axs[0].set_title("(a) Hot-spot excess after one 1 g addition", loc="left"); axs[0].legend(fontsize=8, ncol=2)
    axs[0].set_ylim(0, None)
    for rpm, c in ((100, ORANGE), (200, BLUE)):
        r = next((x for x in lab if x["rpm"] == rpm and x["mu"] == 0.2 and x["tau"] == 10.0 and x.get("level", "medium") == "medium"), None)
        if not r: continue
        t = np.array(r["series"]["t"]); axs[1].plot(t, r["series"]["T_max"], color=c, label=f"{rpm} rpm, hottest cell")
        axs[1].plot(t, r["series"]["T_mean"], color=c, ls=":", label=f"{rpm} rpm, mean")
    axs[1].set_xlabel("Time after the addition starts (s)"); axs[1].set_ylabel("Temperature (°C)")
    axs[1].set_title("(b) 200 cP, τ = 10 s", loc="left"); axs[1].legend(fontsize=8.5)
    save(fig, SLUG, "fig4-lab")


FIGS = dict(fig1=fig1, fig2=fig2, fig3=fig3, fig4=fig4)


# ---- Figure 5 (live): data for assets/js/gox.js, markup content/journal/live/gox.html, and the print version --------------
import heat as HT, fields as FX
SLOW = 6
REF = {"lab": ("lab_200rpm_200cP_laminar_medium", "lc_lab_200rpm_200cP_laminar_medium", None),
       "v10": ("v10_86rpm_200cP_laminar_medium", "sc_v10_86rpm_200cP_laminar_medium_60", 60.0),
       "v100": ("v100_40rpm_50cP_sst_medium", "sc_v100_40rpm_50cP_sst_medium_60", 60.0),
       "v1000": ("v1000_18rpm_50cP_sst_medium", "sc_v1000_18rpm_50cP_sst_medium_60", 60.0)}
TITLES = {"lab": "Lab reactor, 255 mL, 200 rpm, 200 cP", "v10": "10 L, 86 rpm, 200 cP (laminar)", "v100": "100 L, 40 rpm, 50 cP (SST)", "v1000": "1,000 L, 18 rpm, 50 cP (SST)"}
SHORT = {"lab": "Lab", "v10": "10 L", "v100": "100 L", "v1000": "1,000 L"}


def scale_row(v, case):
    for r in RES["scale"]:
        if r["case"].endswith(case) and r["tau"] == 60.0: return r
    return None


def live_data():
    D = dict(order=[], vessels={}, slow=SLOW)
    tgrid = np.exp(np.linspace(np.log(0.2), np.log(240), 60))
    Tmax_all = max(geom.vessel(v)["T"] for v in REF)
    for v, (case, snap, tau) in REF.items():
        c = os.path.join(MOD, "cases", case); avg = os.path.join(c, "avg") if os.path.exists(os.path.join(c, "avg", "phi_mean.npy")) else None
        row = scale_row(v, case)
        if not row or not os.path.exists(os.path.join(MOD, "studies", snap + "_snap.bin")): continue
        F = json.load(open(FX.export(c, avg, os.path.join(MOD, "studies", snap))))
        g = geom.vessel(v); gm = row["U"]; m_cp = S.RHO * S.CP * g["V"]; UA = row["U"] * g["A_jacket"]
        n1 = row["n_total"]; Tj = S.TJ_LAB if v == "lab" else S.TJ_SCALE; c_ = row["excess_per_F"]
        scen = {}
        for key, L, T0 in (("s1", 1.0, 10.0), ("s3", 3.0, 30.0)):
            n = n1 * L; Tm = []; Tx = []
            for tf in tgrid:
                Fr = n / (tf * 60); pk = HT.lumped_feed(m_cp, UA, n, Fr, S.DH_FEED, 60.0, T0, Tj)[2]
                Tm.append(round(pk, 2)); Tx.append(round(pk + c_ * Fr, 2))
            sl = row["safe_loadings"].get(f"{L:g}x_{int(T0)}C_central", {})
            note = ("Lakhe's recipe (9 g KMnO₄ per 255 mL) from 10 °C, jacket " + ("10" if v == "lab" else "5") + " °C, τ = 60 s." if key == "s1" else
                    "Three times the permanganate, from 30 °C, jacket " + ("10" if v == "lab" else "5") + " °C, τ = 60 s.")
            note += " What-if: the heats failed part of the calibration (Section 4.1)."
            scen[key] = dict(t=[round(float(x), 3) for x in tgrid], Tmean=Tm, Tmax=Tx, charge_g=n * P.M_KMNO4 * 1000,
                             ylo=0, yhi=float(max(60, min(140, max(Tx) + 5))), note=note)
        snapT = np.array(F["snap"]["top"]); snapT[snapT < 0] = 0
        tsafe = row["safe_loadings"].get("3x_30C_central", {}).get("t_feed_hotspot_min") or 30.0
        D["vessels"][v] = dict(title=TITLES[v], short=SHORT[v], rpm=round(F["rpm"]), R=g["R"], arm0=g["arm_r0"], arm1=g["arm_r1"], rshaft=g["r_shaft"],
                               feed_r=0.30 * g["T"], feed_abs=math.pi / 2, omega_draw=F["omega"] / SLOW,
                               rc=[round(x, 5) for x in F["rc"]], nt=F["NT"], ur=np.array(F["top"]["ur"]).T.tolist(), ut=np.array(F["top"]["ut"]).T.tolist(),
                               plume=snapT.T.round(3).tolist(), plume_feed_rot=F["snap"]["feed_theta_rot"], plume_full_K=4.0,
                               t_default=float(min(240, max(0.3, tsafe))), scen=scen, scale_all=float((g["T"] / Tmax_all) ** 0.45))
        D["order"].append(v)
    # quench (10 L, CFD two-minute pour)
    qr = [r for r in J("results_quench.json") or [] if r["vessel"] == "v10" and r["full"]]
    if qr and "v10" in RES["quench_safe"]:
        r = sorted(qr, key=lambda x: x["pour_min"])[0]; qs = RES["quench_safe"]["v10"]
        case = os.path.basename(S.flowcase("v10", "auto", P.MU_QUENCHED, "sst")[0]); pref = os.path.join(MOD, "studies", f"q_{case}_{int(r['pour_min'] * 60)}")
        c = os.path.join(MOD, "cases", case); avg = os.path.join(c, "avg") if os.path.exists(os.path.join(c, "avg", "phi_mean.npy")) else None
        F = json.load(open(FX.export(c, avg)))
        import energy as E
        G = E.build(c, avg_dir=avg); NZ, NT, NR = G["NZ"], G["NT"], G["NR"]; N = NZ * NT * NR
        raw = np.fromfile(pref + "_snap.bin", dtype=np.float64); rec = 1 + 2 * N; ns = raw.size // rec; recs = raw[: ns * rec].reshape(ns, rec)
        k = F["k_feed"]; frames, ft, frot = [], [], []
        for i in range(ns):
            T = recs[i, 1:1 + N].reshape(NZ, NT, NR); frames.append(np.clip((T[k] - 5.0) / 115.0, 0, 1).T.round(3).tolist())
            ft.append(float(recs[i, 0])); frot.append(float((0.0 - G["omega"] * recs[i, 0]) % (2 * np.pi)))
        q = S.quench_conditions("v10"); tg = np.exp(np.linspace(np.log(0.5), np.log(120), 50)); Tm, Tx = [], []
        for tp in tg:
            tt, TT, yy = S.lumped_quench(q["m_water"], q["m_acid"], tp * 60, q["Ta"], q["Tw"], q["Tj"], q["UA"], tp * 60 + 600, dt=1.0)
            Tm.append(round(float(TT.max()), 2)); Tx.append(round(float(TT.max()) + qs["excess_per_kgps"] * q["m_acid"] / (tp * 60), 2))
        g = geom.vessel("v10")
        D["quench"] = dict(title="Pouring the acid mixture into chilled water, 10 L", R=g["R"], arm0=g["arm_r0"], arm1=g["arm_r1"], rshaft=g["r_shaft"],
                           feed_r=0.30 * g["T"], feed_abs=math.pi / 2, omega_draw=F["omega"] / SLOW, rc=[round(x, 5) for x in F["rc"]], nt=F["NT"],
                           ur=np.array(F["top"]["ur"]).T.tolist(), ut=np.array(F["top"]["ut"]).T.tolist(), frames=frames, frame_t=ft, frame_feed_rot=frot, loop_s=10.0,
                           t=[round(float(x), 3) for x in tg], Tmean=Tm, Tmax=Tx, yhi=200.0, m_acid=q["m_acid"],
                           cfd_pour=r["pour_min"], tp_default=float(qs["t_pour_min"] or 10),
                           note="Colour: temperature at the pour depth, 5 °C (white) to 120 °C (dark red), from the CFD of a two-minute pour. "
                                "Chart: batch balance (mean) and mean plus the CFD excess. Mixture 10 °C, water and jacket 5 °C.")
        D["order"].append("quench")
    D["order"].append("all")
    comp = []
    for v in ("v10", "v100", "v1000"):          # the lab vessel is left out: its coefficient is a 4-6-fold extrapolation
        if v not in D["vessels"]: continue
        row = scale_row(v, REF[v][0]); sl = row["safe_loadings"].get("3x_30C_central", {})
        comp.append(dict(name=SHORT[v], feed_b=sl.get("t_feed_balance_min"), feed_h=sl.get("t_feed_hotspot_min"),
                         pour=(RES["quench_safe"].get(v) or {}).get("t_pour_min")))
    D["compare"] = comp
    D["compare_note"] = "3× charge from 30 °C"
    D["compare_text"] = ("What-ifs on the published heats, not operating limits: shortest whole-charge feed for which the model keeps every cell below 55 °C "
                         "(three times Lakhe's permanganate, start 30 °C, jacket 5 °C), and shortest pour into chilled water for which the mean stays at 90 °C "
                         "or less and the hottest cell below 100 °C. Reaction calorimetry and a hazard review come first.")
    return D


def live():
    D = live_data()
    tabs = "".join(f'<button type="button" class="gox-tab" data-v="{k}" aria-pressed="{"true" if i == 0 else "false"}">'
                   f'{ {"lab": "Lab 255 mL", "v10": "10 L", "v100": "100 L", "v1000": "1,000 L", "quench": "Pouring into water", "all": "Compare all"}[k] }</button>'
                   for i, k in enumerate(D["order"]))
    html = ('<link rel="stylesheet" href="../assets/css/gox.css">\n<div class="gox" id="gox" hidden>\n'
            f'<div class="gox-tabs" role="group" aria-label="Choose a view">{tabs}</div>\n'
            '<div class="gox-body"><div><canvas id="gox-canvas" class="gox-canvas" width="520" height="440" role="img" aria-label="Top view of the reactor at the feed depth: anchor, tracers moving with the solved flow and the warm plume from the feed point"></canvas>'
            '<div class="gox-kname">Top view at the feed depth. Orange dot: feed point (fixed); streaks: tracers moving with the solved flow; colour: how much warmer than the mean the liquid is (scaled to the largest excess). What-if on the published heats, not an operating limit.</div></div>\n'
            '<div class="gox-side"><h4 id="gox-h"></h4>'
            '<div class="gox-scen" id="gox-scen" role="group" aria-label="Choose a recipe"><button type="button" data-s="s1" aria-pressed="false">Lakhe recipe, 10 °C start</button><button type="button" data-s="s3" aria-pressed="true">3× permanganate, 30 °C start</button></div>'
            '<svg id="gox-chart" class="gox-chart" viewBox="0 0 440 250" role="img" aria-label="Peak temperatures against feed or pour time"></svg>'
            '<div class="gox-ctl" id="gox-ctl"><label for="gox-slider" id="gox-sl-lab">Feed time</label><input type="range" id="gox-slider" min="0" max="1" step="0.01" value="0.5"></div>'
            '<div class="gox-read" id="gox-read" aria-live="polite"></div><p class="gox-note" id="gox-note"></p></div></div>\n'
            '<script type="application/json" id="gox-data">' + json.dumps(D, separators=(",", ":"), ensure_ascii=False) + '</script>\n'
            '</div>\n<script src="../assets/js/gox.js" defer></script>\n')
    p = os.path.join(ROOT, "content", "journal", "live", "gox.html"); open(p, "w").write(html)
    print("live", p, f"{len(html) / 1e3:.0f} kB")
    # print version: the 100 L view
    v = "v100" if "v100" in D["vessels"] else D["order"][0]; Fv = D["vessels"][v]
    fig = plt.figure(figsize=(10.4, 4.4)); ax = fig.add_axes([0.06, 0.12, 0.36, 0.78]); ax2 = fig.add_axes([0.56, 0.14, 0.42, 0.76])
    case, snap, _ = REF[v]
    c = os.path.join(MOD, "cases", case); Ff = json.load(open(os.path.join(MOD, "fields", case + ".json")))
    ex = np.array(Ff["snap"]["rz_at_max"]); re_ = np.array(Ff["redges"]) / Ff["T"]; ze = np.array(Ff["zedges"]) / Ff["T"]
    m = ax.pcolormesh(re_, ze, np.clip(ex, -0.2, 1), cmap=HOT, vmin=0, vmax=1, shading="flat", edgecolors="none", linewidth=0)
    a0, a1 = np.array(Ff["arm"]) / Ff["T"]
    ax.add_patch(Rectangle((a0, Ff["bar"][0] / Ff["T"]), a1 - a0, Ff["H"] / Ff["T"] - Ff["bar"][0] / Ff["T"], fc="none", ec=ANCH, ls="--", lw=1))
    ax.annotate("", xy=(0.30, Ff["H"] / Ff["T"] - 0.01), xytext=(0.30, Ff["H"] / Ff["T"] + 0.08), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6))
    ax.set_xlim(0, 0.5); ax.set_ylim(0, Ff["H"] / Ff["T"] + 0.1); ax.set_aspect("equal"); ax.set_xlabel("r / T"); ax.set_ylabel("z / T")
    cb = fig.colorbar(m, ax=ax, fraction=0.05, pad=0.02); cb.set_label("Excess over the mean / largest excess")
    ax.set_title("(a) 100 L, 50 cP: excess over the mean", loc="left", fontsize=10)
    Sx = Fv["scen"]["s3"]
    ax2.plot(Sx["t"], Sx["Tmax"], color="#C2412D", label="Hottest cell (mean + c·F)"); ax2.plot(Sx["t"], Sx["Tmean"], color=BLUE, ls="--", label="Mean (batch balance)")
    ax2.axhline(55, color="#C2412D", ls=":", lw=1.2); ax2.text(0.22, 56.5, "55 °C", color="#C2412D", fontsize=9)
    ax2.set_ylim(0, 150); ax2.set_xscale("log"); ax2.set_xlabel("Feed time of the whole charge (min)"); ax2.set_ylabel("Peak temperature (°C)")
    ax2.set_title("(b) Three times the permanganate, start 30 °C", loc="left", fontsize=10); ax2.legend(fontsize=8.5)
    save(fig, SLUG, "fig5-explorer")


FIGS["live"] = live


# ---- Figure 6: scale-up of the feed --------------------------------------------------------------------------------------
def fig6():
    rows = [r for r in RES["scale"] if r.get("level", "medium") == "medium" and r["vessel"] != "lab" and r["mu"] < 1]
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.9))
    Vol = {"v10": 10, "v100": 100, "v1000": 1000}
    for mu, mk in ((0.05, "o"), (0.2, "s")):
        for tau, c in ((10.0, ORANGE), (60.0, BLUE)):
            rr = sorted([r for r in rows if r["mu"] == mu and r["tau"] == tau and r["vessel"] in Vol], key=lambda r: Vol[r["vessel"]])
            if rr:
                axs[0].plot([Vol[r["vessel"]] for r in rr], [r["excess_per_gpm"] for r in rr], marker=mk, color=c, ls="-" if mu == 0.05 else "--",
                            label=f"{mu*1000:.0f} cP, τ = {tau:.0f} s")
                for r in rr:
                    if r["model"] == "laminar": axs[0].plot([Vol[r["vessel"]]], [r["excess_per_gpm"]], marker=mk, mfc="white", mec=c, ms=9, ls="none")
    axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("Working volume (L)"); axs[0].set_ylabel("c, K per g/min of KMnO₄")
    axs[0].set_title("(a) Hot-spot coefficient (medium mesh)", loc="left"); axs[0].legend(fontsize=8.5)
    axs[0].text(0.03, 0.04, "Open markers: laminar; others k–ω SST", transform=axs[0].transAxes, fontsize=8.5, color=NAVY)
    import matplotlib.ticker as mt
    for ax_ in axs:
        ax_.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    axs[1].yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:g}")); axs[1].yaxis.set_minor_formatter(mt.NullFormatter())
    for mu, ls in ((0.05, "-"), (0.2, "--")):
        rr = sorted([r for r in rows if r["mu"] == mu and r["tau"] == 60.0 and r["vessel"] in Vol], key=lambda r: Vol[r["vessel"]])
        x = [Vol[r["vessel"]] for r in rr]
        b = [r["safe_loadings"]["3x_30C_central"]["t_feed_balance_min"] for r in rr]
        b = [x if x is not None and x >= 0.05 else np.nan for x in b]
        h = [r["safe_loadings"]["3x_30C_central"]["t_feed_hotspot_min"] for r in rr]
        if rr:
            mb, mh = ("o", "^") if mu == 0.05 else ("D", "v")            # distinct markers per viscosity (red-team m11)
            fill = {} if mu == 0.05 else dict(mfc="white", mew=1.6)
            axs[1].plot(x, b, color=BLUE, ls=ls, marker=mb, ms=7, label=f"Batch balance, {mu*1000:.0f} cP", **fill)
            axs[1].plot(x, h, color="#C2412D", ls=ls, marker=mh, ms=7, label=f"With hot spot, {mu*1000:.0f} cP", **fill)
    axs[1].set_xscale("log"); axs[1].set_yscale("log"); axs[1].set_xlabel("Working volume (L)"); axs[1].set_ylabel("What-if shortest feed time (min)")
    for ax_ in axs:                                                     # plain tick labels, no 10^n notation (red-team m11);
        ax_.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:,.0f}"))   # after set_xscale, which resets them
        ax_.xaxis.set_minor_formatter(mt.NullFormatter())
    lo, hi = axs[1].get_ylim(); tk = [t for t in (0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100, 200) if lo <= t <= hi]
    axs[1].set_yticks(tk); axs[1].yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{x:g}")); axs[1].yaxis.set_minor_formatter(mt.NullFormatter())
    axs[1].set_title("(b) 3× permanganate from 30 °C, jacket 5 °C", loc="left"); axs[1].legend(fontsize=8.5, loc="lower right", framealpha=0.9)
    axs[1].text(0.03, 0.93, "Batch balance alone: no limit at 10 and 100 L", transform=axs[1].transAxes, fontsize=8.5, color=BLUE)
    save(fig, SLUG, "fig6-scale")


# ---- Figure 7: whole-feed checks --------------------------------------------------------------------------------------------
def fig7():
    ck = J("results_check.json") or []
    if not ck: return
    fig, axs = plt.subplots(1, len(ck), figsize=(10.4, 3.7), squeeze=False); axs = axs[0]
    import heat as HT
    for ax, r in zip(axs, ck):
        t = np.array(r["series"]["t"]) / 60
        ax.plot(t, r["series"]["T_max"], color="#C2412D", label="CFD, hottest cell"); ax.plot(t, r["series"]["T_mean"], color=BLUE, label="CFD, mean")
        g = geom.vessel(r["vessel"]); tl, Tl, pk, _ = HT.lumped_feed(S.RHO * S.CP * g["V"], r_U(r) * g["A_jacket"], r["n_total"], r["F"], S.DH_FEED, r["tau"], r["T0"], S.TJ_SCALE)
        s_ = tl <= t[-1] * 60; ax.plot(tl[s_] / 60, Tl[s_], color=BLUE, ls=":", label="Batch balance")
        ax.axhline(r["predicted_T_max"], color="#C2412D", ls="--", lw=1.2, label="Predicted peak, Eq. (2)")
        ax.set_xlabel("Time (min)"); ax.set_title(f"{ {'v100': '100 L', 'v1000': '1,000 L', 'v10': '10 L'}[r['vessel']] }, {r['loading']:g}× charge from {r['T0']:.0f} °C", loc="left", fontsize=10)
    axs[0].set_ylabel("Temperature (°C)"); axs[0].legend(fontsize=8.5)
    save(fig, SLUG, "fig7-check")


def r_U(r):
    for x in RES["scale"]:
        if x["vessel"] == r["vessel"] and x["mu"] == r["mu"] and x["tau"] == r["tau"]: return x["U"]


# ---- Figure 8: quench -------------------------------------------------------------------------------------------------------
def fig8():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.6))
    yy = np.linspace(0.005, 0.995, 400); axs[0].plot(yy, P.t_adiabatic_mix(yy, 25.0, 25.0), color=NAVY)
    axs[0].plot([S.Y_FINAL], [P.t_adiabatic_mix(S.Y_FINAL, 25.0, 25.0)], "o", color=ORANGE)
    axs[0].set_xlabel("Mass fraction of 96% acid"); axs[0].set_ylabel("Temperature after mixing (°C)"); axs[0].set_title("(a) Adiabatic, from 25 °C", loc="left", fontsize=10)
    q = [r for r in (J("results_quench.json") or []) if r["vessel"] == "v10" and r["full"]]
    if q:
        r = q[0]; t = np.array(r["series"]["t"])
        axs[1].plot(t, r["series"]["T_max"], color="#C2412D", label="CFD, hottest cell"); axs[1].plot(t, r["series"]["T_mean"], color=BLUE, label="CFD, mean")
        qc = S.quench_conditions("v10"); tl, Tl, _ = S.lumped_quench(qc["m_water"], qc["m_acid"], r["pour_min"] * 60, qc["Ta"], qc["Tw"], qc["Tj"], qc["UA"], t[-1], dt=0.5)
        axs[1].plot(tl, Tl, color=BLUE, ls=":", label="Batch balance"); axs[1].set_xlabel("Time (s)"); axs[1].legend(fontsize=8)
        axs[1].set_title(f"(b) 10 L, {r['pour_min']:g} min pour", loc="left", fontsize=10)
    Vol = {"v10": 10, "v100": 100, "v1000": 1000}; qs = RES["quench_safe"]
    x = [Vol[v] for v in Vol if v in qs and qs[v]["t_pour_min"]]; y = [qs[v]["t_pour_min"] for v in Vol if v in qs and qs[v]["t_pour_min"]]
    axs[2].plot(x, y, "o-", color=ORANGE); axs[2].set_xscale("log"); axs[2].set_xlabel("Working volume (L)"); axs[2].set_ylabel("What-if shortest pour (min)")
    axs[2].set_title("(c) Mean ≤ 90 °C, hottest < 100 °C", loc="left", fontsize=10)
    save(fig, SLUG, "fig8-quench")


# ---- Figure 9: sensitivities ------------------------------------------------------------------------------------------------
def fig9():
    se = RES.get("sensitivity")
    if not se: return
    rows = sorted(se["rows"], key=lambda r: abs(math.log(max(r["ratio"], 1e-6))))
    fig, ax = plt.subplots(figsize=(10.4, 3.6))
    y = np.arange(len(rows)); v = [(r["ratio"] - 1) * 100 for r in rows]
    ax.barh(y, v, color=[BLUE if x >= 0 else ORANGE for x in v]); ax.set_yticks(y); ax.set_yticklabels([r["case"] for r in rows], fontsize=9)
    for yi, vi in zip(y, v): ax.text(vi + (2 if vi >= 0 else -2), yi, f"{vi:+.0f}%", va="center", ha="left" if vi >= 0 else "right", fontsize=9, color=NAVY)
    ax.axvline(0, color=GREY, lw=0.8); ax.set_xlabel("Change in the what-if feed rate (%)")
    lim = max(abs(min(v)), abs(max(v))) * 1.3; ax.set_xlim(-lim, lim); ax.grid(axis="y", visible=False)
    save(fig, SLUG, "fig9-sensitivity")


FIGS.update(fig6=fig6, fig7=fig7, fig8=fig8, fig9=fig9)


if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        FIGS[k](); print("wrote", k)
