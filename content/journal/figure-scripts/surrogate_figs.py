"""Figures for the CFD surrogate paper (Chmltech Online Journal, Vol. 106, Issue 25), and the data of the live Figure 1.
Data: content/journal/proc/models/surrogate/results.json (analyse.py), pod.json (pod.py), design.json and the case
results. Writes content/journal/figures/<slug>/fig*.svg and content/journal/live/sur25.html.
Usage: python3 surrogate_figs.py"""
import json, math, os, sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
from style import *
import style

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.normpath(os.path.join(HERE, "..", "proc", "models", "surrogate"))
sys.path.insert(0, MODEL)
import surrogates as S

style.OUT = os.path.join(HERE, "..", "figures")
SLUG = "ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail"
INK2 = "#4A5568"; RED = "#C53030"; GOLD = "#B7791F"
plt.rcParams["axes.axisbelow"] = True
plt.rcParams["text.parse_math"] = False
RES = json.load(open(os.path.join(MODEL, "results.json")))
POD = json.load(open(os.path.join(MODEL, "pod.json"))) if os.path.exists(os.path.join(MODEL, "pod.json")) else None
DES = json.load(open(os.path.join(MODEL, "design.json")))
ROWS = S.load(ok_only=False)
SETCOL = {"train": NAVY, "test": GREEN_D, "anchor": GREEN_D, "extrap": RED, "active": GOLD, "check": BRIGHT}
SETLAB = {"train": "Training (Sobol)", "test": "Held-out test", "anchor": "Issue 24 geometry (anchor)", "extrap": "Extrapolation",
          "active": "Added by active learning", "check": "Optimum check"}
MOD = {"GP": ("Gaussian process", BLUE), "RS": ("Quadratic response surface", ORANGE), "NN": ("Neural network", "#6C43AC"), "BASE": ("Published values", GREY)}


def fig1_design():
    fig, axs = plt.subplots(1, 3, figsize=(9.4, 3.4))
    pairs = [(0, 1, "Blade angle (°)", "D/T"), (0, 2, "Blade angle (°)", "C/T"), (1, 2, "D/T", "C/T")]
    keys = ("angle", "d_t", "c_t")
    for ax, (i, j, xl, yl) in zip(axs, pairs):
        ax.add_patch(plt.Rectangle((S.LO[i], S.LO[j]), S.HI[i] - S.LO[i], S.HI[j] - S.LO[j], fc="#EEF3F8", ec="#9AA8BA", lw=0.8, zorder=0))
        for st in ("train", "test", "anchor", "active", "extrap", "check"):
            pts = [r for r in ROWS if r["set"] == st]
            if not pts: continue
            ok = [r for r in pts if r["ok"]]; bad = [r for r in pts if not r["ok"]]
            mk = {"train": "o", "test": "s", "anchor": "D", "active": "^", "extrap": "X", "check": "P"}[st]
            ax.scatter([r[keys[i]] for r in ok], [r[keys[j]] for r in ok], s=26, marker=mk, color=SETCOL[st], label=SETLAB[st], zorder=3, lw=0)
            if bad:
                ax.scatter([r[keys[i]] for r in bad], [r[keys[j]] for r in bad], s=34, marker=mk, facecolor="none", edgecolor=SETCOL[st], lw=1.2, zorder=3)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(False)
    h, l = axs[0].get_legend_handles_labels()
    from matplotlib.lines import Line2D
    h.append(Line2D([], [], marker="o", ls="", mfc="none", mec=NAVY, mew=1.2)); l.append("Rejected (did not settle)")
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=8.4, bbox_to_anchor=(0.5, -0.12))
    fig.subplots_adjust(wspace=0.42, bottom=0.22)
    style.save(fig, SLUG, "fig1-design")


def fig3_parity():
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 5.0))
    for ax, t, lab in ((axs[0], "Np", "Power number Np"), (axs[1], "Nq", "Pumping number Nq")):
        T = RES["scalar"][t]
        byid = {r["id"]: r for r in ROWS}
        held = [byid[i] for i in T["held_ids"]]            # same order as analyse.py's predictions (paired by case id)
        y = np.array([r[t] for r in held])
        assert np.allclose(y, T["held_cfd"]), "held-out CFD values do not match analyse.py's order"
        for k in MOD:                                       # a mispairing would change the RMS error: check it against results.json
            rel = (np.array(T[k]["held_pred"]) - y) / y
            assert abs(100 * np.sqrt(np.mean(rel ** 2)) - T[k]["held"]["rmse_pct"]) < 1e-9, f"parity pairing broken for {k}"
        lo, hi = min(y.min(), min(min(T[k]["held_pred"]) for k in MOD)), max(y.max(), max(max(T[k]["held_pred"]) for k in MOD))
        pad = 0.06 * (hi - lo); lo -= pad; hi += pad
        ax.plot([lo, hi], [lo, hi], color=GREY, lw=1)
        ax.fill_between([lo, hi], [lo * 0.95, hi * 0.95], [lo * 1.05, hi * 1.05], color="#EEF3F8", lw=0, zorder=0)
        for k, mk in (("BASE", "x"), ("RS", "s"), ("NN", "^"), ("GP", "o")):
            ax.scatter(y, T[k]["held_pred"], s=30, marker=mk, color=MOD[k][1], label=f"{MOD[k][0]} ({T[k]['held']['rmse_pct']:.1f}%)", zorder=3)
        ax.set_xlim(lo, hi); ax.set_ylim(lo, hi); ax.set_aspect("equal")
        ax.set_xlabel(f"CFD {lab}"); ax.set_ylabel(f"Predicted {lab}")
        ax.legend(fontsize=7.8, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, title=f"{t}: RMS error on the held-out cases", title_fontsize=8, frameon=False)
        ax.text(hi - 0.02 * (hi - lo), lo + 0.02 * (hi - lo), "shaded: ±5%", ha="right", va="bottom", fontsize=8, color=INK2)
    fig.subplots_adjust(wspace=0.35, bottom=0.30)
    style.save(fig, SLUG, "fig3-parity")


def fig5_learning():
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.6))
    for ax, t, lab in ((axs[0], "Np", "Np"), (axs[1], "Nq", "Nq")):
        lc = RES["scalar"][t]["learning_curve"]
        for k in ("GP", "RS", "NN"):
            pts = [(r["n"], r[k]) for r in lc if k in r]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], "o-", color=MOD[k][1], label=MOD[k][0], lw=1.8, ms=4.5)
        base = RES["scalar"][t]["BASE"]["held"]["rmse_pct"]
        ax.axhline(base, color=GREY, lw=1.2, ls=(0, (4, 3)))
        ax.text(lc[-1]["n"], base, "published values", ha="right", va="bottom", fontsize=8.2, color=INK2)
        ax.set_xlabel("Settled training cases, in Sobol order"); ax.set_ylabel(f"RMS error in {lab}, held-out cases (%)")
        ax.set_ylim(0, None); ax.xaxis.set_major_locator(FixedLocator([r["n"] for r in lc]))
    axs[0].legend(fontsize=8.2, loc="upper right")
    fig.subplots_adjust(wspace=0.32)
    style.save(fig, SLUG, "fig5-learning-curve")


def fig4_extrap():
    """Errors of each model on the four extrapolation cases, with the GP's own 95% band (as % of the CFD value)."""
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.9))
    for ax, t in ((axs[0], "Np"), (axs[1], "Nq")):
        ex = RES["scalar"][t]["extrap"]
        labels = [e["label"] for e in ex] if all("label" in e for e in ex) else [e["id"] for e in ex]
        x = np.arange(len(ex)); w = 0.2
        for j, k in enumerate(("GP", "RS", "NN", "BASE")):
            ax.bar(x + (j - 1.5) * w, [e[k + "_err_pct"] for e in ex], w, color=MOD[k][1], label=MOD[k][0])
        ax.errorbar(x - 1.5 * w, [e["GP_err_pct"] for e in ex], yerr=[200 * e["GP_sd"] / e["truth"] for e in ex], fmt="none", ecolor=NAVY, elinewidth=1.1, capsize=3)
        ax.axhline(0, color=INK2, lw=0.8)
        ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.4)
        ax.set_ylabel(f"Error in {t} against CFD (%)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=8.2, bbox_to_anchor=(0.5, -0.13), frameon=False)
    fig.text(0.5, -0.20, "Black bars: the Gaussian process's own ±2σ band", ha="center", fontsize=8.4, color=NAVY)
    fig.subplots_adjust(wspace=0.3)
    style.save(fig, SLUG, "fig4-extrapolation")


def speed(g):
    a = np.array(g[0]); b = np.array(g[1]); return np.hypot(a, b)


def fig7_fields():
    if not POD: return
    r = np.array(POD["grid"]["r"]); z = np.array(POD["grid"]["z"])
    rows = [k for k in ("test", "extrap") if k in POD["show"]]
    data = []
    for key in rows:
        s = POD["show"][key]
        cfd, pred = speed(s["cfd"]), speed(s["pred"])
        err = np.hypot(np.array(s["pred"][0]) - np.array(s["cfd"][0]), np.array(s["pred"][1]) - np.array(s["cfd"][1]))
        data.append((key, s, cfd, pred, err))
    vmax = max(max(c.max(), p.max()) for _, _, c, p, _ in data)        # one scale for every panel
    fig, axs = plt.subplots(len(rows), 3, figsize=(8.4, 3.9 * len(rows) + 0.9))
    axs = np.atleast_2d(axs)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.93, bottom=0.17, hspace=0.42, wspace=0.12)
    for i, (key, s, cfd, pred, err) in enumerate(data):
        for j, (F, ttl, cmap) in enumerate(((cfd, "CFD", "viridis"), (pred, "POD + Gaussian process", "viridis"), (err, "Difference", "magma"))):
            ax = axs[i, j]
            im = ax.imshow(F.T, origin="lower", extent=[r[0], r[-1], z[0], z[-1]], cmap=cmap, vmin=0, vmax=vmax, aspect="equal", interpolation="bilinear", rasterized=True)
            if j < 2: im_s = im
            else: im_e = im
            ax.set_xticks([0.2, 0.6, 1.0]); ax.set_yticks([0, 1, 2]); ax.grid(False)
            if j == 0: ax.set_ylabel("z (m)")
            else: ax.set_yticklabels([])
            if i == len(rows) - 1: ax.set_xlabel("r (m)")
            ttl2 = ttl if j < 2 else f"{ttl}: {100 * s['err']:.0f}% of the field"
            ax.set_title(ttl2, fontsize=9, loc="left")
        lab = "Held-out case" if key == "test" else "Extrapolation case"
        axs[i, 0].annotate(f"{lab}: {s['angle']:.0f}°, D/T {s['d_t']:.2f}, C/T {s['c_t']:.2f}", xy=(0, 1.13), xycoords="axes fraction",
                           fontsize=9.6, fontweight="bold", color=NAVY, ha="left", va="bottom", annotation_clip=False)
    c1 = fig.colorbar(im_s, cax=fig.add_axes([0.08, 0.07, 0.56, 0.018]), orientation="horizontal"); c1.set_label("In-plane speed / tip speed (CFD and prediction)", fontsize=8.6)
    c2 = fig.colorbar(im_e, cax=fig.add_axes([0.70, 0.07, 0.28, 0.018]), orientation="horizontal"); c2.set_label("Difference / tip speed", fontsize=8.6)
    style.save(fig, SLUG, "fig7-fields")


def fig6_optimum():
    O = RES["optimum"]
    import surrogates as S2
    train = [r for r in S2.load(["train"])]
    gN, gQ = S2.GP().fit(*S2.XY(train, "Np")), S2.GP().fit(*S2.XY(train, "Nq"))
    sys.path.insert(0, os.path.normpath(os.path.join(MODEL, "..", "stirred")))
    import reactor as R
    a = np.linspace(S2.LO[0], S2.HI[0], 91); ct = np.linspace(S2.LO[2], S2.HI[2], 91)
    A, C = np.meshgrid(a, ct, indexing="ij")
    X = np.stack([A.ravel(), np.full(A.size, 0.88 / R.T), C.ravel()], 1)
    npv, nps = gN.predict(X, std=True); nqv, nqs = gQ.predict(X, std=True)
    P = (npv * R.RHO * O["Q_target"] ** 3 / (nqv ** 3 * 0.88 ** 4) / 1000).reshape(A.shape)
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    cs = ax.contourf(A, C, P, levels=14, cmap="YlGnBu_r")
    ax.contour(A, C, P, levels=cs.levels, colors="white", linewidths=0.4)
    cb = fig.colorbar(cs, ax=ax); cb.set_label("Shaft power for the duty flow (kW), GP")
    f = O["fixed_D"]
    lab24 = f"Issue 24 geometry: {O['issue24_geometry']['P_kW']:.2f} kW (GP)"
    if O.get("check"):
        c = O["check"]; a24 = RES["anchor"]
        p24 = c["P_kW_cfd"] * (a24["Np"] / a24["Nq"] ** 3) / (c["Np_cfd"] / c["Nq_cfd"] ** 3)   # same duty, P ∝ Np/Nq³
        lab24 += f", {p24:.2f} kW (CFD)"
        ax.plot(c["angle"], c["c_t"], marker="o", ms=22, mfc="none", mec=BRIGHT, mew=2.2, ls="", label=f"CFD at the optimum: {c['P_kW_cfd']:.2f} kW")
    ax.plot(f["angle"], f["c_t"], marker="*", ms=14, color=ORANGE, mec=NAVY, ls="", label=f"Optimum by GP: {f['P_kW']:.2f} kW")
    ax.plot(45, 1 / 3, marker="D", ms=8, color=GREEN_D, mec="white", ls="", label=lab24)
    ax.set_xlabel("Blade angle (°)"); ax.set_ylabel("C/T"); ax.grid(False)
    from matplotlib.lines import Line2D
    hs, ls_ = ax.get_legend_handles_labels()
    hs = [Line2D([], [], marker="o", ms=11, mfc="none", mec=BRIGHT, mew=2, ls="") if "CFD at the optimum" in l else h for h, l in zip(hs, ls_)]
    ax.legend(hs, ls_, fontsize=8.2, loc="upper right", framealpha=0.9, frameon=True)
    style.save(fig, SLUG, "fig6-optimum")


def live():
    """Model parameters for the browser (assets/js/sur25.js) and the figure markup content/journal/live/sur25.html."""
    sys.path.insert(0, os.path.normpath(os.path.join(MODEL, "..", "stirred")))
    import reactor as R
    train = S.load(["train"])
    models = {}
    for t in S.TARGETS:
        X, y = S.XY(train, t)
        g = S.GP().fit(X, y); k = g.m.kernel_
        Xs = S.scale(X); K = k(Xs)
        models[t] = dict(
            gp=dict(c=float(k.k1.k1.constant_value), l=list(map(float, np.atleast_1d(k.k1.k2.length_scale))), w=float(k.k2.noise_level),
                    X=np.round(Xs, 8).tolist(), alpha=np.round(g.m.alpha_.ravel(), 10).tolist(), Kinv=np.round(np.linalg.inv(K), 8).tolist(),
                    ym=float(g.m._y_train_mean), ys=float(g.m._y_train_std)),
            rs=np.round(S.RS().fit(X, y).c, 10).tolist())
        nn = S.NN().fit(X, y)
        models[t]["nn"] = dict(mu=float(nn.mu), sd=float(nn.sd), nets=[dict(W=[np.round(w, 8).tolist() for w in m.coefs_], b=[np.round(b, 8).tolist() for b in m.intercepts_]) for m in nn.ms])
        # self-check: the exported GP reproduces scikit-learn
        mu, sd = g.predict(np.array([[40, 0.3, 0.3], [70, 0.55, 0.15]]), std=True)
        models[t]["check"] = dict(mu=mu.tolist(), sd=sd.tolist())
    cases = [dict(set=r["set"], angle=r["angle"], d_t=r["d_t"], c_t=r["c_t"], Np=round(r["Np"], 4), Nq=round(r["Nq"], 4)) for r in ROWS if r["ok"]]
    data = dict(lo=S.LO.tolist(), hi=S.HI.tolist(), base=dict(d_t=0.88 / R.T, c_t=1 / 3), T=R.T, rho=R.RHO, N=R.N,
                base_np45=S.BASE.NP45, base_nq=S.BASE.NQ, base_f45=0.5 ** 0.9 * math.sin(math.pi / 4) ** 1.6,
                yrange=dict(Np=[0, 3.0], Nq=[0, 1.2]), yticks=dict(Np=[0, 0.5, 1, 1.5, 2, 2.5, 3], Nq=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2]), ydec=dict(Np=1, Nq=1),
                n_train=sum(1 for r in ROWS if r["ok"] and r["set"] == "train"),
                models=models, cases=cases)
    html = f"""<link rel="stylesheet" href="../assets/css/sur25.css">
<div class="s25" id="s25" hidden>
<div class="s25-tabs" role="group" aria-label="Show the Gaussian process alone, or all four models"><button type="button" class="s25-tab" data-m="gp" aria-pressed="true">Gaussian process with 95% band</button><button type="button" class="s25-tab" data-m="all" aria-pressed="false">Compare all models</button></div>
<div class="s25-ctrl">
<label><span>Blade angle <output id="s25-o-angle"></output></span><input type="range" id="s25-angle" min="20" max="90" step="0.5" value="45" aria-label="Blade angle, degrees"></label>
<label><span>Impeller diameter D/T <output id="s25-o-d_t"></output></span><input type="range" id="s25-d_t" min="0.20" max="0.60" step="0.001" value="0.377" aria-label="Impeller diameter over tank diameter"></label>
<label><span>Clearance C/T <output id="s25-o-c_t"></output></span><input type="range" id="s25-c_t" min="0.10" max="0.55" step="0.001" value="0.333" aria-label="Clearance over tank diameter"></label>
</div>
<div class="s25-charts"><svg id="s25-np" viewBox="0 0 320 220" role="img" aria-label="Power number against blade angle for the chosen D/T and C/T"></svg><svg id="s25-nq" viewBox="0 0 320 220" role="img" aria-label="Pumping number against blade angle for the chosen D/T and C/T"></svg></div>
<div class="s25-read" aria-live="polite"><div><b>Np (±2σ)</b><span id="s25-v-Np"></span></div><div><b>Nq (±2σ)</b><span id="s25-v-Nq"></span></div><div><b>Impeller diameter</b><span id="s25-v-D"></span></div><div><b>Power at 84 rpm</b><span id="s25-v-P"></span></div></div>
<p class="s25-note" id="s25-note"></p>
<ul class="s25-key"><li><i style="border-color:#0B6FA4"></i>Gaussian process</li><li><i class="d" style="background:rgba(11,111,164,.25)"></i>95% band</li><li class="k-m"><i style="border-color:#D97706;border-top-style:dashed"></i>Response surface</li><li class="k-m"><i style="border-color:#6C43AC;border-top-style:dotted"></i>Neural network</li><li class="k-m"><i style="border-color:#4A5568;border-top-style:dashed"></i>Published values</li><li><i class="d" style="background:#1A202C"></i>CFD, training</li><li><i class="d" style="background:#2F855A"></i>CFD, held out</li><li><i class="d" style="background:#C53030"></i>CFD, extrapolation</li><li><i class="d" style="background:#B7791F"></i>CFD, active learning</li><li><i class="d" style="background:#0A9AD8"></i>CFD, optimum check</li></ul>
<script type="application/json" id="s25-data">{json.dumps(data, separators=(",", ":"))}</script>
</div>
<script src="../assets/js/sur25.js" defer></script>
"""
    p = os.path.join(HERE, "..", "live", "sur25.html")
    open(p, "w", encoding="utf-8").write(html)
    return p, len(html)


def fig2_static():
    """Print / no-script version of the live Figure 2: Np and Nq against blade angle at the Issue 24 D/T and C/T, GP with band."""
    sys.path.insert(0, os.path.normpath(os.path.join(MODEL, "..", "stirred")))
    import reactor as R
    train = S.load(["train"])
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 4.3))
    a = np.linspace(20, 90, 141)
    for ax, t, lab in ((axs[0], "Np", "Power number Np"), (axs[1], "Nq", "Pumping number Nq")):
        g = S.GP().fit(*S.XY(train, t))
        X = np.stack([a, np.full_like(a, 0.88 / R.T), np.full_like(a, 1 / 3)], 1)
        mu, sd = g.predict(X, std=True)
        ax.axvspan(S.LO[0], S.HI[0], color="#EEF3F8", zorder=0)
        ax.fill_between(a, mu - 2 * sd, mu + 2 * sd, color=BLUE, alpha=0.18, lw=0)
        ax.plot(a, mu, color=BLUE, label="Gaussian process, ±2σ")
        if t == "Np": ax.plot(a, S.BASE("Np").predict(X), color=GREY, ls=(0, (4, 3)), lw=1.4, label="Published values")
        for r in ROWS:
            if r["ok"] and abs(r["d_t"] - 0.88 / R.T) < 0.01 and abs(r["c_t"] - 1 / 3) < 0.01:
                lbl = "CFD, Issue 24 geometry" if r["set"] == "anchor" else ("CFD, 70° extrapolation" if r["set"] == "extrap" else "CFD case")
                ax.plot(r["angle"], r[t], marker="o" if r["set"] != "extrap" else "X", ms=7, color=SETCOL[r["set"]], ls="", label=lbl)
        ax.set_xlabel("Blade angle (°)"); ax.set_ylabel(lab); ax.set_xlim(20, 90)
        ax.text((S.LO[0] + S.HI[0]) / 2, ax.get_ylim()[1], "training range", ha="center", va="top", fontsize=8, color=INK2)
    h, l = axs[0].get_legend_handles_labels()
    seen = {}; [seen.setdefault(lb, hd) for hd, lb in zip(h, l)]
    fig.legend(list(seen.values()), list(seen.keys()), loc="lower center", ncol=len(seen), fontsize=8.2, bbox_to_anchor=(0.5, 0.0), frameon=False)
    fig.subplots_adjust(wspace=0.3, bottom=0.25)
    style.save(fig, SLUG, "fig2-explorer")


if __name__ == "__main__":
    fig1_design(); fig2_static(); fig3_parity(); fig4_extrap(); fig5_learning(); fig6_optimum(); fig7_fields()
    print(live())
    print("figures written")
