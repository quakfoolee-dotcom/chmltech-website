"""Figures for the packed bed paper (Chmltech Online Journal). Usage: python3 packedbed_figs.py"""
import json, os, sys
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch, Ellipse
from style import *
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "proc", "models", "packedbed"); sys.path.insert(0, MOD)
import foamio as F
SLUG = "packed-bed-pressure-drop-and-inlet-maldistribution-when-the-inlet-jet-matters"
R = json.load(open(MOD + "/results.json")); C = R["cases"]
P = lambda n: json.load(open(f"{MOD}/cases/{n}/post.json"))
def arrow(ax, a, b, c=NAVY, lw=1.6): ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=11, color=c, lw=lw, shrinkA=0, shrinkB=0))

def fig1():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.6), gridspec_kw=dict(width_ratios=[1, 1.25])); a = ax[0]; a.set_aspect("equal"); a.axis("off"); a.grid(False)
    a.add_patch(Rectangle((-.5, -.3), 1, 2.6, fc="#F3F6FA", ec=NAVY, lw=1.6)); a.add_patch(Rectangle((-.5, 0), 1, 2, fc="#E9DDC8", ec="#B79E72", lw=1))
    rng = np.random.default_rng(1)
    for _ in range(420): a.add_patch(Ellipse((rng.uniform(-.47, .47), rng.uniform(.03, 1.97)), .035, .035, fc="#D9C49C", ec="#B79E72", lw=.4))
    for y0, y1 in ((-.62, -.3), (2.3, 2.62)): a.add_patch(Rectangle((-.05, y0), .1, y1 - y0, fc="#F3F6FA", ec=NAVY, lw=1.6))
    a.add_patch(Rectangle((-.048, -.32), .096, .04, fc="#F3F6FA", ec="none")); a.add_patch(Rectangle((-.048, 2.28), .096, .04, fc="#F3F6FA", ec="none"))
    arrow(a, (0, -.82), (0, -.06), ORANGE, 2.2); arrow(a, (0, 2.45), (0, 2.85), ORANGE, 2.2)
    b = R["base"]
    for y, t in ((-.45, "inlet nozzle, 100 mm\njet at 30 m/s"), (-.12, "head space, 300 mm"), (1, "bed: 1.0 m across, 2.0 m deep\n3 mm spheres, voidage 0.38"), (2.45, "outlet nozzle")): a.text(.6, y, t, va="center", fontsize=9.5, color="#2D3748")
    a.set_xlim(-.6, 1.75); a.set_ylim(2.9, -.9); a.set_title("(a) The vessel as modelled", loc="left")
    a = ax[1]; o = P("base"); x = np.array(o["x"]); c = np.array(o["cov"]); a.semilogy(x, 100 * c, color=BLUE, label="CFD: 100 mm nozzle"); o3 = P("dn20"); a.semilogy(o3["x"], 100 * np.array(o3["cov"]), color=GREEN_D, label="CFD: 200 mm nozzle")
    for oo in (o, o3):
        xx, cc = np.array(oo["x"]), np.array(oo["cov"]); i = np.argmin(abs(xx - .3)); s = np.linspace(.02, .62, 50); a.semilogy(s, 100 * cc[i] * np.exp(-oo["lam_theory"] * (s - xx[i])), "--", color=ORANGE, lw=1.5, label="Theory, Eq. (3): slope only" if oo is o else None)
    a.axhline(1, color=GREY, lw=1, ls=":"); a.text(.69, 1.12, "1%", color="#4A5568", ha="right"); a.set_xlim(0, .7); a.set_ylim(.003, 100); a.set_xlabel("Depth below the bed top (m)"); a.set_ylabel("Velocity unevenness, CoV (%)"); a.legend(); a.set_title("(b) Unevenness dies out within the top of the bed", loc="left")
    fig.tight_layout(); save(fig, SLUG, "fig1-vessel")

def field(case):
    d = f"{MOD}/cases/{case}"; m = F.Mesh(d); t = max((q for q in os.listdir(d) if q.isdigit()), key=int); U, _ = F.read_field(d, t, "U", m); return m.C[:, 0], np.hypot(m.C[:, 1], m.C[:, 2]), U
def fig2():
    from scipy.interpolate import griddata
    fig, ax = plt.subplots(1, 3, figsize=(11.2, 4.0), sharey=True, constrained_layout=True)
    for a, (n, t) in zip(ax, (("base", "(a) 100 mm nozzle"), ("dn30", "(b) 300 mm nozzle"), ("baf20", "(c) 100 mm, with baffle"))):
        x, r, U = field(n); o = C[n]; gx = np.linspace(-.3, .4, 260); gr = np.linspace(0, .5, 160); X, G = np.meshgrid(gx, gr, indexing="ij"); s = (x > -.45) & (x < .65); q = lambda v: griddata((x[s], r[s]), v[s], (X, G), method="nearest")
        ux = griddata((x[s], r[s]), U[s, 0], (X, G), method="nearest") * 1.0; ur = griddata((x[s], r[s]), U[s, 1], (X, G), method="nearest"); L = q(np.where(x < 0, np.nan, U[:, 0]) if False else U[:, 0]) / o["U0"]
        Z = np.where(X >= 0, L, np.nan); im = a.imshow(np.c_[Z[:, ::-1], Z], extent=(-.5, .5, .4, -.3), aspect="equal", cmap="RdYlBu_r", vmin=0, vmax=2, interpolation="bilinear")
        sp = np.hypot(ux, ur) / 30.; hs = np.where(X < 0, sp, np.nan); a.imshow(np.c_[hs[:, ::-1], hs], extent=(-.5, .5, .4, -.3), aspect="equal", cmap="Blues", vmin=0, vmax=1 if o["dn"] < .2 else .15, interpolation="bilinear")
        yy = gx; xx = np.r_[-gr[::-1][:-1], gr]; UU = np.c_[-ur[:, ::-1][:, :-1], ur]; VV = np.c_[ux[:, ::-1][:, :-1], ux]; a.streamplot(np.linspace(-.5, .5, len(xx)), np.linspace(-.3, .4, len(yy)), UU, VV, color="#23395D", density=1.0, linewidth=.55, arrowsize=.7)
        a.plot([-.5, .5], [0, 0], color=NAVY, lw=1.4); a.set_xlim(-.5, .5); a.set_ylim(.4, -.3); a.grid(False); a.set_title(t, loc="left"); a.set_xlabel("Radius (m)")
        a.text(0, .355, f"unevenness at bed top {100*o['cov0']:.0f}%", ha="center", fontsize=9.5, bbox=dict(fc="white", ec="none", alpha=.85, pad=2))
        if o["baffle"]: a.add_patch(Rectangle((-.1, -.25), .2, .012, fc=NAVY, ec=NAVY, zorder=5))
    ax[0].set_ylabel("Depth below the bed top (m)"); cb = fig.colorbar(im, ax=ax, shrink=.95, pad=.01); cb.set_label("Downward velocity in the bed ÷ average"); save(fig, SLUG, "fig2-fields")

def fig3():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.3), sharey=True); names = [n for n, o in C.items() if not o["baffle"] and o["lev"] == 1 and n not in ("darcy", "prof7")]
    st = dict(L=(ORANGE, "s", "Bed depth 0.5, 1 m"), hs=(GREEN_D, "^", "Head space 150, 600 mm"), oth=(BLUE, "o", "2 m bed, 300 mm head space"))
    for a, k in ((ax[0], "ratio_total"), (ax[1], "M")):
        for key in ("oth", "hs", "L"):
            q = [n for n in names if (C[n]["L"] != 2 and key == "L") or (C[n]["hs"] != .3 and key == "hs") or (C[n]["L"] == 2 and C[n]["hs"] == .3 and key == "oth")]
            a.scatter([C[n][k] for n in q], [100 * C[n]["cov0"] for n in q], color=st[key][0], marker=st[key][1], s=48, zorder=3, label=st[key][2], edgecolor="white", lw=.6)
        a.set_xscale("log"); a.set_yscale("log")
    m = np.logspace(-1.15, 1.6, 40); ax[1].plot(m, 100 * R["fit"]["A"] * m ** R["fit"]["n"], "--", color=NAVY, lw=1.4, label="Fit, Eq. (5)"); ax[0].axvline(.1, color=GREY, ls=":", lw=1.2); ax[0].text(.092, 115, "rule of thumb: bed ΔP\n= 10 velocity heads", fontsize=9, color="#4A5568", ha="right", va="center")
    q = [C[n] for n in ("base", "L1", "L05")]; ax[0].plot([o["ratio_total"] for o in q], [100 * o["cov0"] for o in q], color=ORANGE, lw=1, zorder=2)
    ax[0].set_xlabel("Inlet velocity head ÷ whole-bed pressure drop"); ax[1].set_xlabel("M = inlet velocity head ÷ bed resistance over one decay length"); ax[0].set_ylabel("Unevenness at the bed top, CoV (%)")
    ax[0].set_yticks([3, 10, 30, 100], ["3", "10", "30", "100"]); ax[0].set_title("(a) Against the whole bed", loc="left"); ax[1].set_title("(b) Against the top layer only", loc="left"); ax[1].legend(loc="lower right"); fig.tight_layout(); save(fig, SLUG, "fig3-collapse")

def fig4():
    import fluids.packed_bed as pb, bed as B
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.3)); a = ax[0]; Re = np.logspace(1, 3.6, 60); dp = 3e-3; U = Re * B.MU / B.RHO / dp; e = np.array([B.ergun(u)[2] for u in U])
    for m, c, l in (("Erdim, Akgiray & Demir", BLUE, "Erdim et al. (2015)"), ("Carman", GREEN_D, "Carman (1937)"), ("KTA", ORANGE, "KTA (1981)"), ("Brauer", GREY, "Brauer (1971)")): a.semilogx(Re, [100 * (pb.dP_packed_bed(dp, B.EPS, u, B.RHO, B.MU, L=1, Method=m) / q - 1) for u, q in zip(U, e)], color=c, label=l)
    a.axhline(0, color=NAVY, lw=1.4); a.text(11, .9, "Ergun", color=NAVY); a.axvline(C["base"]["Re_p"], color=GREY, ls=":", lw=1.2); a.text(C["base"]["Re_p"] * .93, -29, "base case", color="#4A5568", ha="right", fontsize=9); a.set_ylim(-31, 21); a.set_xlabel("Particle Reynolds number, ρUd/μ"); a.set_ylabel("Pressure drop relative to Ergun (%)"); a.legend(loc="lower left"); a.set_title("(a) Other correlations, voidage 0.38", loc="left")
    a = ax[1]
    for t, c, l in (("1", BLUE, "Simple cubic, voidage 0.48"), ("2", GREEN_D, "Body-centred, 0.32"), ("4", ORANGE, "Face-centred, 0.26")):
        s = R["lbm"][t]["sweep"]; a.semilogx([q[0] for q in s], [100 * (q[1] / q[2] - 1) for q in s], "o-", color=c, label=l, ms=5)
    a.axhline(0, color=NAVY, lw=1.4); a.text(30, 1.6, "Ergun", color=NAVY); a.set_xlabel("Particle Reynolds number, ρUd/μ"); a.set_ylabel("Pressure drop relative to Ergun (%)"); a.legend(loc="lower left"); a.set_title("(b) Resolved flow through ordered spheres", loc="left"); fig.tight_layout(); save(fig, SLUG, "fig4-ergun")
if __name__ == "__main__":
    for q in (sys.argv[1:] or ["fig1", "fig2", "fig3", "fig4"]): globals()[q](); print(q)
