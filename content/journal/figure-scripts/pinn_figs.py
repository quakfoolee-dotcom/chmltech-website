"""Figures of the Chmltech Online Journal PINN paper (Vol. 106): a physics-informed neural network against a conventional
solver. Reads content/journal/proc/models/pinn/ (results.json from summarise.py, runs/*.json, runs/cav_*.npz and
cases/re100_n128/field.npz). Writes SVGs to content/journal/figures/<slug>/ and the live figure
(content/journal/live/pinn.html; script assets/js/pinn.js, styles assets/css/pinn.css)."""
import glob, json, math, os, sys
import numpy as np
from style import plt, save, NAVY, BLUE, BRIGHT, GREEN, GREEN_D, ORANGE, GREY, LIGHT

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "..", "proc", "models", "pinn")
sys.path.insert(0, MOD)
SLUG = "can-a-physics-informed-neural-network-replace-a-cfd-solver-three-tests-against-a-conventional-solver"
R = json.load(open(os.path.join(MOD, "results.json")))
RED, PURPLE = "#C0392B", "#8E44AD"
SEEDC = [RED, ORANGE, PURPLE]
XT = np.linspace(0, 1, 2001)


def exact(x, pe): return np.expm1(pe * x) / np.expm1(pe)
def run(tag): return json.load(open(os.path.join(MOD, "runs", tag + ".json")))
def fd161(pe):
    import pinn1d
    return pinn1d.fd_solve(pe, 161, "central")


def fig1_layer():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.5))
    for ax, pe, lo in zip(axs, (10, 50, 200), (0.0, 0.7, 0.85)):
        x = np.linspace(lo, 1, 600)
        ax.plot(x, exact(x, pe), color=NAVY, lw=2.2, label="Exact", zorder=3)
        xf = np.linspace(0, 1, 161); c = fd161(pe); m = xf >= lo
        ax.plot(xf[m], c[m], "o", ms=3.2, color=BLUE, label="Central differences, 161 nodes", zorder=4)
        xp = XT[::20]
        for s in range(3):
            r = run(f"f_pe{pe}_s{s}"); p = np.array(r["profile"]); mm = xp >= lo - 1e-9
            ax.plot(xp[mm], p[mm], "--", color=SEEDC[s], lw=1.6, label=f"PINN, seed {s}" if pe == 10 else None, zorder=5)
        if pe == 200:
            for s in range(3):
                r = run(f"x_pe200n2001_s{s}"); p = np.array(r["profile"]); mm = xp >= lo - 1e-9
                ax.plot(xp[mm], p[mm], ":", color=SEEDC[s], lw=1.6, marker=".", ms=4, zorder=5)
        ax.set_xlim(lo, 1); ax.set_ylim(-0.05, 1.05); ax.set_xlabel("x"); ax.set_title(f"Pe = {pe}")
    axs[0].set_ylabel("c")
    axs[2].text(0.86, 0.62, "dotted: PINN with\n2,001 points", fontsize=8.6, color=GREY)
    axs[0].legend(loc="upper left", fontsize=8.4)
    fig.tight_layout()
    save(fig, SLUG, "fig1-layer")


def fig3_cost():
    fd = R["fd1d"]
    fig, axs = plt.subplots(1, 4, figsize=(11.2, 3.5), sharey=True)
    for ax, pe in zip(axs, (1, 10, 50, 200)):
        for sch, col, lab in (("central", BLUE, "Central differences"), ("upwind", GREY, "Upwind differences")):
            rs = sorted([r for r in fd if r["Pe"] == pe and r["scheme"] == sch], key=lambda r: r["n"])
            ax.plot([r["cpu_s"] for r in rs], [r["max_abs"] for r in rs], "-o", ms=3.5, color=col, lw=1.6, label=lab)
        for s, r in enumerate(R["fwd1d"][str(pe)]["runs"]):
            ax.plot(r["cpu_s"], r["max_abs"], "o", ms=8, mfc="none", mec=SEEDC[s], mew=2, label=f"PINN, seed {s}" if pe == 1 else None)
        if pe == 200:
            for s, r in enumerate(R["fwd1d"]["200_n2001"]["runs"]):
                ax.plot(r["cpu_s"], r["max_abs"], "s", ms=7, mfc="none", mec=SEEDC[s], mew=2)
            ax.text(60, 2e-6, "squares: PINN,\n2,001 points", fontsize=8.4, color=GREY, ha="center")
        ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(5e-5, 400); ax.set_ylim(3e-9, 3)
        ax.set_title(f"Pe = {pe}"); ax.set_xlabel("CPU time, s")
    axs[0].set_ylabel("Maximum error")
    h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=5, fontsize=8.6, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save(fig, SLUG, "fig3-cost")


HLAB = [("baseline", "Baseline\n201 points, 32 wide,\nlr 10⁻³, Adam + L-BFGS"), ("n51", "51 points"), ("n801", "801 points"), ("w16", "16 wide"),
        ("w64", "64 wide"), ("lr1e-2", "lr 10⁻²"), ("lr1e-4", "lr 10⁻⁴"), ("adamonly", "Adam only,\n20,000 steps")]


def fig4_hyper():
    fig, ax = plt.subplots(figsize=(10.4, 3.6))
    for k, (key, lab) in enumerate(HLAB):
        s = R["hyper1d"][key]
        for j, r in enumerate(s["runs"]):
            ax.plot(k + (j - 1) * 0.12, r["max_abs"], "o", ms=7, color=SEEDC[j], label=f"Seed {j}" if k == 0 else None)
    ax.set_yscale("log"); ax.set_xticks(range(len(HLAB))); ax.set_xticklabels([l for _, l in HLAB], fontsize=8.6)
    ax.set_ylabel("Maximum error, Pe = 50"); ax.set_xlim(-0.5, len(HLAB) - 0.5)
    fd = [r for r in R["fd1d"] if r["Pe"] == 50 and r["scheme"] == "central"]
    for n, ls in ((641, "--"), (2561, ":")):
        e = next(r["max_abs"] for r in fd if r["n"] == n)
        ax.axhline(e, color=BLUE, ls=ls, lw=1.3); ax.text(len(HLAB) - 0.55, e * 1.15, f"central differences, {n:,} nodes", color=BLUE, fontsize=8.4, ha="right")
    ax.legend(loc="upper left", fontsize=8.6)
    fig.tight_layout()
    save(fig, SLUG, "fig4-hyper")


def cav_field(tag):
    z = np.load(os.path.join(MOD, "runs", tag + ".npz")); return z["u"], z["v"]


def foam51():
    import cav_foam as cf
    g = np.linspace(0, 1, 51); GX, GY = np.meshgrid(g, g)
    u, v = cf.interp("re100_n128", GX.ravel(), GY.ravel())
    return u.reshape(51, 51), v.reshape(51, 51)


def best_seed():
    runs = R["cav_pinn"]["base"]["runs"]
    med = sorted(runs, key=lambda r: r["l2_vs_foam128"])[len(runs) // 2]   # the median seed, not the best
    return med["seed"]


def fig5_cavity():
    import cav_foam as cf
    s = best_seed()
    fu, fv = foam51(); pu, pv = cav_field(f"cav_base_s{s}")
    g = np.linspace(0, 1, 51)
    fig = plt.figure(figsize=(11.4, 3.7))
    gs = fig.add_gridspec(1, 5, width_ratios=[1, 1, 1, 0.05, 1.25], wspace=0.28)
    sp = lambda u, v: np.sqrt(u ** 2 + v ** 2)
    for k, (u, v, t) in enumerate(((fu, fv, "(a) OpenFOAM, 128 × 128"), (pu, pv, f"(b) PINN, seed {s}"))):
        ax = fig.add_subplot(gs[k]); im = ax.imshow(sp(u, v), origin="lower", extent=(0, 1, 0, 1), cmap="Blues", vmin=0, vmax=1)
        ax.streamplot(g, g, u, v, color="white", density=0.9, linewidth=0.6, arrowsize=0.6)
        ax.set_title(t, fontsize=10); ax.set_xticks([0, 1]); ax.set_yticks([0, 1]); ax.grid(False); ax.set_aspect("equal")
    ax = fig.add_subplot(gs[2]); e = sp(pu - fu, pv - fv)
    im2 = ax.imshow(e, origin="lower", extent=(0, 1, 0, 1), cmap="YlOrRd", vmin=0, vmax=max(0.05, float(np.percentile(e, 99.5))))
    ax.set_title("(c) |difference|", fontsize=10); ax.set_xticks([0, 1]); ax.set_yticks([0, 1]); ax.grid(False); ax.set_aspect("equal")
    cax = fig.add_subplot(gs[3]); fig.colorbar(im2, cax=cax)
    pos = cax.get_position(); cax.set_position([pos.x0 - 0.012, pos.y0 + pos.height * 0.12, pos.width, pos.height * 0.76])
    ax = fig.add_subplot(gs[4]); p4 = ax.get_position(); ax.set_position([p4.x0 + 0.035, p4.y0, p4.width - 0.035, p4.height])
    ys = np.linspace(0, 1, 201)
    for n, col, ls in ((32, GREY, ":"), (128, BLUE, "-")):
        ax.plot(cf.centreline_u(f"re100_n{n}", ys), ys, ls, color=col, lw=1.8, label=f"OpenFOAM {n} × {n}")
    gy = np.array([q[0] for q in cf.GHIA100_U]); gu = np.array([q[1] for q in cf.GHIA100_U])
    for j, r in enumerate(R["cav_pinn"]["base"]["runs"]):
        rr = run(f"cav_base_s{r['seed']}")
        ax.plot(rr["u_ghia_pts"], gy, "--", color=SEEDC[j], lw=1.3, label=f"PINN, seed {r['seed']}")
    ax.plot(gu, gy, "s", mfc="none", mec=NAVY, ms=5, label="Ghia et al. (1982)")
    ax.set_xlabel("u / U at x = 0.5"); ax.set_ylabel("y / L"); ax.set_title("(d) Vertical centreline", fontsize=10)
    ax.legend(fontsize=7.6, loc="lower right")
    save(fig, SLUG, "fig5-cavity")


def fig6_loss():
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.4))
    for ax, cfg, t in zip(axs, ("base", "bc10"), ("(a) Wall weight 1", "(b) Wall weight 10")):
        for j, r in enumerate(R["cav_pinn"][cfg]["runs"]):
            h = np.array(run(f"cav_{cfg}_s{r['seed']}")["history"])
            ax.plot(h[:, 0], h[:, 2], color=SEEDC[j], lw=1.3, label=f"equations, seed {r['seed']}")
            ax.plot(h[:, 0], h[:, 3], ":", color=SEEDC[j], lw=1.3, label=f"walls, seed {r['seed']}")
        ax.axvline(15000, color=GREY, lw=1, ls="--"); ax.text(15150, 0.95, "L-BFGS →", fontsize=8.4, color=GREY, va="top", transform=ax.get_xaxis_transform())
        ax.set_yscale("log"); ax.set_xlabel("Training step (Adam, then L-BFGS iterations)"); ax.set_title(t, fontsize=10)
    axs[0].set_ylabel("Mean squared residual"); axs[0].legend(fontsize=7.4, ncol=2)
    fig.tight_layout()
    save(fig, SLUG, "fig6-loss")


def fig7_inverse():
    I = R["inv1d"]; C = R["inv_cav"]
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.6))
    ax = axs[0]
    for d in range(3):
        f = next(x for x in I["fit"] if x["draw"] == d)
        ax.errorbar(d - 0.15, f["Pe_est"], yerr=2 * f["se"], fmt="o", color=BLUE, ms=7, capsize=4, label="Least squares, exact model (±2 SE)" if d == 0 else None)
        for p in [x for x in I["pinn"] if x["draw"] == d]:
            ax.plot(d + 0.1 + 0.07 * p["seed"], p["Pe_est"], "o", mfc="none", mec=SEEDC[p["seed"]], mew=2, ms=7, label=f"PINN, seed {p['seed']}" if d == 0 else None)
    ax.axhline(I["Pe_true"], color=GREEN_D, ls="--", lw=1.4); ax.text(2.45, I["Pe_true"] + 0.03, "true Pe = 8", color=GREEN_D, fontsize=8.6, ha="right", va="bottom")
    ax.set_xticks(range(3)); ax.set_xticklabels([f"Noise draw {d + 1}" for d in range(3)]); ax.set_ylabel("Estimated Pe")
    ax.set_title(f"(a) 1D: Pe from {I['ndata']} noisy readings", fontsize=10); ax.legend(fontsize=7.6, loc="upper center")
    ax = axs[1]
    longp = {q["seed"]: q for q in R.get("inv_cav_long", {}).get("pinn", [])}
    for j, p in enumerate(C["pinn"]):
        tag = f"cav_invlong_s{p['seed']}" if p["seed"] in longp else f"cav_inv_s{p['seed']}"
        h = np.array(run(tag)["nu_hist"])
        ax.plot(h[:, 0], 1 / h[:, 1], color=SEEDC[j], lw=1.6, label=f"PINN, seed {p['seed']}")
        h0 = np.array(run(f"cav_inv_s{p['seed']}")["nu_hist"])
        ax.plot(h0[-1, 0], 1 / h0[-1, 1], "o", mfc="none", mec=SEEDC[j], mew=1.8, ms=7)
    ax.axhline(100, color=GREEN_D, ls="--", lw=1.4); ax.text(ax.get_xlim()[1], 103, "true Re = 100", color=GREEN_D, fontsize=8.6, ha="right", va="bottom")
    ax.axvline(15000, color=GREY, lw=1, ls="--")
    ax.set_xlabel("Adam steps, then L-BFGS loss evaluations"); ax.set_ylabel("Estimated Re")
    fo = C["foam"]
    ax.axhline(fo["Re_est"], color=BLUE, lw=1.6, label=f"OpenFOAM search ({fo['nsolves']} solves, 64 × 64): Re {fo['Re_est']:.1f}")
    ax.set_title(f"(b) Cavity: Re from {C['data']['ndata']} noisy readings", fontsize=10); ax.legend(fontsize=7.6, loc="upper center", bbox_to_anchor=(0.5, -0.27), ncol=2)
    fig.tight_layout()
    save(fig, SLUG, "fig7-inverse")


def fig2_print():
    """print and no-script version of the live figure: Pe = 50 cost chart, the two cavity fields and their difference"""
    s = best_seed(); fu, fv = foam51(); pu, pv = cav_field(f"cav_base_s{s}")
    sp = lambda u, v: np.sqrt(u ** 2 + v ** 2); g = np.linspace(0, 1, 51)
    fig, axs = plt.subplots(1, 4, figsize=(11.4, 3.2))
    ax = axs[0]
    fd = sorted([r for r in R["fd1d"] if r["Pe"] == 50 and r["scheme"] == "central"], key=lambda r: r["n"])
    ax.plot([r["cpu_s"] for r in fd], [r["max_abs"] for r in fd], "-o", ms=3, color=BLUE, label="Central differences")
    for j, r in enumerate(R["fwd1d"]["50"]["runs"]): ax.plot(r["cpu_s"], r["max_abs"], "o", mfc="none", mec=SEEDC[j], mew=2, ms=7, label="PINN, 3 seeds" if j == 0 else None)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("CPU time, s"); ax.set_ylabel("Maximum error"); ax.set_title("Boundary layer, Pe = 50", fontsize=10)
    ax.legend(fontsize=7.6)
    for ax, (u, v, t) in zip(axs[1:3], ((fu, fv, "Cavity: OpenFOAM"), (pu, pv, f"Cavity: PINN, seed {s}"))):
        ax.imshow(sp(u, v), origin="lower", extent=(0, 1, 0, 1), cmap="Blues", vmin=0, vmax=1)
        ax.streamplot(g, g, u, v, color="white", density=0.8, linewidth=0.6, arrowsize=0.6)
        ax.set_title(t, fontsize=10); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False); ax.set_aspect("equal")
    e = sp(pu - fu, pv - fv); ax = axs[3]
    ax.imshow(e, origin="lower", extent=(0, 1, 0, 1), cmap="YlOrRd", vmin=0, vmax=max(0.05, float(np.percentile(e, 99.5))))
    ax.set_title("|PINN − OpenFOAM|", fontsize=10); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False); ax.set_aspect("equal")
    fig.tight_layout()
    save(fig, SLUG, "fig2-explorer")


# ---- live figure --------------------------------------------------------------------------------------------------
def r3(a, d=3): return [round(float(x), d) for x in a]


def pc(x, d=1): return f"{x * 100:.{d}f}%"


def sci(x):
    e = int(math.floor(math.log10(abs(x)))); m = x / 10 ** e
    return f"{m:.1f} × 10{str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}"


def sig2(x):
    """two significant figures, with thousands separators"""
    e = int(math.floor(math.log10(x))); return f"{round(x, 1 - e):,.0f}"


def live_html():
    import cav_foam as cf
    s = best_seed(); fu, fv = foam51(); pu, pv = cav_field(f"cav_base_s{s}")
    err = np.sqrt((pu - fu) ** 2 + (pv - fv) ** 2)
    pes = [1, 10, 50, 200]
    oned = dict(pes=pes, pinn={str(p): r3(run(f"f_pe{p}_s0")["profile"], 4) for p in pes},
                fd161={str(p): r3(fd161(p), 4) for p in pes}, cost={})
    for p in pes:
        fd = sorted([r for r in R["fd1d"] if r["Pe"] == p and r["scheme"] == "central"], key=lambda r: r["n"])
        oned["cost"][str(p)] = dict(fd=[[r["cpu_s"], r["max_abs"]] for r in fd], pinn=[[r["cpu_s"], r["max_abs"]] for r in R["fwd1d"][str(p)]["runs"]])
    ys = np.linspace(0, 1, 101)
    gy = np.array([q[0] for q in cf.GHIA100_U])
    cl = dict(y=r3(gy, 4), foam=r3(cf.centreline_u("re100_n128", gy), 4), pinn=[r3(run(f"cav_base_s{r['seed']}")["u_ghia_pts"], 4) for r in R["cav_pinn"]["base"]["runs"]])
    errbars = []
    for cfg, lab in (("base", "w 1"), ("bc10", "w 10")):
        for r in R["cav_pinn"][cfg]["runs"]: errbars.append(dict(label=f"{lab}, s{r['seed']}", wall=r["abs_wall"], interior=r["abs_interior"]))
    emax = float(np.percentile(err, 99.5))
    cav = dict(n=51, foam=dict(u=[r3(a) for a in fu], v=[r3(a) for a in fv]), pinn=dict(u=[r3(a) for a in pu], v=[r3(a) for a in pv]),
               err=[r3(a) for a in err], err_max=max(0.05, round(emax, 3)), ghia=[[q[0], q[1]] for q in cf.GHIA100_U], cl=cl,
               errbars=errbars, errbar_max=max(0.02, math.ceil(max(max(b["wall"], b["interior"]) for b in errbars) * 50) / 50), pinn_seed=s)
    D = json.load(open(os.path.join(MOD, "runs", "inv_cav_data.json")))
    C = R["inv_cav"]; fo = C["foam"]
    inv_p = []
    _lp = {q["seed"] for q in R.get("inv_cav_long", {}).get("pinn", [])}
    for p in C["pinn"]:
        h = run(f"cav_invlong_s{p['seed']}" if p["seed"] in _lp else f"cav_inv_s{p['seed']}")["nu_hist"]; tot = h[-1][0]
        inv_p.append([[round(a / tot, 4), round(1 / b, 2)] for a, b in h[::2]] + [[1.0, round(1 / h[-1][1], 2)]])
    inv = dict(pts=[[round(x, 3), round(y, 3)] for x, y in zip(D["x"], D["y"])], pinn=inv_p,
               foam=[[round((k + 1) / fo["nsolves"], 3), round(e["Re"], 2)] for k, e in enumerate(fo["evals"])], re_lo=40,
               re_hi=int(max(130, math.ceil(max(q[1] for s_ in inv_p for q in s_) / 10) * 10 + 10)))
    F = R["fwd1d"]; I1 = R["inv1d"]; P = R["cav_pinn"]["base"]; B = R["cav_pinn"]["bc10"]; FO = R["foam"]
    def lay(p):
        f = F[str(p)]; m = R["match1d"][str(p)]
        rows = [["PINN max error (3 seeds)", f"{sci(f['max_abs']['min'])} to {sci(f['max_abs']['max'])}"], ["PINN CPU time", f"{f['cpu_s']['median']:.0f} s"]]
        if f["max_abs"]["median"] < 0.1 and m["fd_n"]:
            rows += [["FD grid as accurate", f"{m['fd_n']:,} nodes"], ["FD CPU time", f"{m['fd_cpu'] * 1000:.2f} ms"]]
        else:
            rows += [["PINN result", "failed: the layer is missed"], ["FD, 641 nodes", sci(next(r['max_abs'] for r in R['fd1d'] if r['Pe'] == p and r['scheme'] == 'central' and r['n'] == 641))]]
        return rows
    cost_all = [dict(test="1D forward, Pe 50", label="the 1D forward test", conv=R["match1d"]["50"]["fd_cpu"], pinn=F["50"]["cpu_s"]["median"]),
                dict(test="Cavity, Re 100", label="the cavity against OpenFOAM 32 × 32, still more accurate", conv=FO["32"]["cpu_s"], pinn=P["cpu_s"]["median"]),
                dict(test="1D inverse", label="the 1D inverse problem", conv=I1["fit_cpu"]["median"], pinn=I1["pinn_cpu"]["median"]),
                dict(test="Cavity inverse", label="the cavity inverse problem", conv=fo["cpu_s"],
                     pinn=sorted(q["cpu_s"] for q in (R.get("inv_cav_long", {}).get("pinn") or C["pinn"]))[1])]
    _lo = min(cost_all, key=lambda c: c["pinn"] / c["conv"]); _hi = max(cost_all, key=lambda c: c["pinn"] / c["conv"])
    _IP = R.get("inv_cav_long", {}).get("pinn") or C["pinn"]
    st_med = lambda a: sorted(a)[len(a) // 2]
    text = dict(
        layer=dict(h="Boundary layer: c′ = c″/Pe, c(0) = 0, c(1) = 1", key="Colour: concentration c from 0 (white) to 1 (dark blue) along the strip; dots: tracers carried by the flow from left to right.",
                   note="As Pe rises, the change in c is squeezed into a layer of thickness about 1/Pe at the right-hand wall. The finite-difference solve takes under 2 ms on every grid. The PINN takes about 20 s and, at Pe = 200, misses the layer altogether in all three seeds.",
                   read={str(p): lay(p) for p in pes}),
        cavity=dict(h="Lid-driven cavity, Re = 100: u on the vertical centreline", key="Colour: speed as a fraction of the lid speed (0 white, 1 dark blue); lines: tracers moving in each solved flow; orange: the moving lid.",
                    note=f"Both flows show the same single vortex. Against Ghia et al., the PINN's centreline velocity is off by {P['ghia_rms']['min']:.3f} to {P['ghia_rms']['max']:.3f} (RMS, fraction of the lid speed), OpenFOAM's by {FO['128']['ghia_rms']:.3f}. OpenFOAM took {FO['128']['cpu_s']:.0f} s on 128 × 128 cells, the PINN {P['cpu_s']['median'] / 60:.0f} min.",
                    read=[["PINN error vs OpenFOAM", f"{pc(P['l2_vs_foam128']['min'])} to {pc(P['l2_vs_foam128']['max'])}"], ["PINN CPU time", f"{P['cpu_s']['median'] / 60:.0f} min"],
                          ["OpenFOAM 64 × 64", f"{FO['64']['cpu_s']:.1f} s"], ["OpenFOAM 128 × 128", f"{FO['128']['cpu_s']:.0f} s"]]),
        error=dict(h="Where the PINN is wrong: mean error near the walls and inside", key="Colour: size of the velocity difference between the PINN and OpenFOAM 128 × 128, as a fraction of the lid speed; the scale is capped at its top value, which the points next to the top corners exceed.",
                   note="The worst single points sit next to the top corners, where the moving lid meets the still walls and the velocity jumps. But the error is spread through the whole cavity: the PINN's vortex is too weak everywhere. " + (f"Weighting the wall conditions ten times more lowered the median error from {pc(P['l2_vs_foam128']['median'])} to {pc(B['l2_vs_foam128']['median'])}." if B['l2_vs_foam128']['median'] < 0.8 * P['l2_vs_foam128']['median'] else "Weighting the wall conditions ten times more moved the error; it did not remove it."),
                   read=[["Near walls, weight 1", f"{P['abs_wall']['median']:.3f}"], ["Interior, weight 1", f"{P['abs_interior']['median']:.3f}"],
                         ["Near walls, weight 10", f"{B['abs_wall']['median']:.3f}"], ["Interior, weight 10", f"{B['abs_interior']['median']:.3f}"]]),
        inverse=dict(h="Inverse problem: recover Re from 25 noisy velocity readings", key="Colour: speed of the OpenFOAM solution (128 × 128) from which the readings were taken, with 1% noise added; dots: reading positions.",
                     note=f"The PINN learns the flow and the viscosity together, starting from Re = 50" + ". At the forward runs' training budget its estimate was still far off and falling; the curves here run on with a higher L-BFGS cap." + f" The conventional route runs OpenFOAM inside a one-variable search: {fo['nsolves']} solves on 64 × 64 cells, {fo['cpu_s']:.0f} s of CPU in all.",
                     read=[["PINN estimate (3 seeds)", f"Re {min(p['Re_est'] for p in _IP):.1f} to {max(p['Re_est'] for p in _IP):.1f}"], ["PINN CPU time", f"{st_med([p['cpu_s'] for p in _IP]) / 60:.0f} min"],
                           ["OpenFOAM search", f"Re {fo['Re_est']:.1f}"], ["OpenFOAM CPU time", f"{fo['cpu_s']:.0f} s"]]),
        all=dict(h="All four tests: CPU time of each method", key="Colour key: speed, for the OpenFOAM and PINN panels. The difference panel uses the error view's scale (0 to 0.10, capped; the corner points reach about 0.3).",
                 note=f"On every test the conventional solver was faster, by a factor of about {sig2(_lo['pinn'] / _lo['conv'])} ({_lo['label']}) up to about {sig2(_hi['pinn'] / _hi['conv'])} ({_hi['label']}), and at least as accurate. " + "The PINN's convenience in inverse problems, where the unknown is just one more trainable number, did not make it the better route here.",
                 canvas="Grids and solvers against a trained network.",
                 read=[["1D, Pe = 50", f"FD {R['match1d']['50']['fd_cpu'] * 1000:.1f} ms vs PINN {F['50']['cpu_s']['median']:.0f} s"], ["Cavity", f"{FO['32']['cpu_s']:.2f} s (32²), {FO['128']['cpu_s']:.0f} s (128²) vs {P['cpu_s']['median'] / 60:.0f} min"],
                       ["1D inverse", f"{I1['fit_cpu']['median'] * 1000:.2f} ms vs {I1['pinn_cpu']['median']:.0f} s"], ["Cavity inverse", f"{fo['cpu_s']:.0f} s vs {st_med([p['cpu_s'] for p in _IP]) / 60:.0f} min"]]))
    out = dict(oned=oned, cav=cav, inv=inv, text=text, cost_all=cost_all)
    tabs = "".join(f'<button type="button" class="pn-tab" data-v="{k}" aria-pressed="{"true" if k == "layer" else "false"}">{t}</button>'
                   for k, t in (("layer", "Boundary layer"), ("cavity", "Cavity flow"), ("error", "Where it is wrong"), ("inverse", "Inverse problem"), ("all", "Compare all")))
    html = ('<link rel="stylesheet" href="../assets/css/pinn.css">\n<div class="pn" id="pn" hidden>\n'
            f'<div class="pn-tabs" role="group" aria-label="Choose a view">{tabs}</div>\n'
            '<div class="pn-body"><div><canvas id="pn-canvas" class="pn-canvas" width="660" height="430" role="img" aria-label="The chosen test solved by the conventional solver and by the PINN"></canvas>'
            '<div class="pn-keyrow"><span id="pn-klo">0</span><span class="pn-key" id="pn-key"></span><span id="pn-khi">1</span></div>'
            '<div class="pn-kname" id="pn-kname"></div></div>\n'
            '<div class="pn-side"><h4 id="pn-h"></h4><svg id="pn-chart" class="pn-chart" viewBox="0 0 440 250" role="img" aria-label="Chart for the chosen view"></svg>\n'
            '<div class="pn-read" id="pn-read" aria-live="polite"></div>\n<p class="pn-note" id="pn-note"></p></div></div>\n'
            # "[ " after every bracket: the page builder links any [digits] it finds as a citation, which would break the JSON
            f'<script type="application/json" id="pn-data">{json.dumps(out, separators=(",", ":"), ensure_ascii=False).replace("[", "[ ")}</script>\n'
            '</div>\n<script src="../assets/js/pinn.js" defer></script>\n')
    p = os.path.join(HERE, "..", "live", "pinn.html")
    open(p, "w", encoding="utf-8").write(html)
    return p


if __name__ == "__main__":
    which = sys.argv[1:] or ["all"]
    if "1d" in which or "all" in which: fig1_layer(); fig3_cost(); fig4_hyper()
    if "cav" in which or "all" in which: fig5_cavity(); fig6_loss(); fig7_inverse(); fig2_print(); live_html()
