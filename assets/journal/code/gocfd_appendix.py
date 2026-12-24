"""What-if feed-time estimator for permanganate in a jacketed, anchor-stirred graphene oxide oxidation reactor.
Chmltech Online Journal, Vol. 106, Issue 66: "How fast can you add permanganate?" (appendix).

What it does: the batch heat balance of Eq. (2) of the paper (oxidant fed at a steady rate, dissolving first-order with
time constant tau, releasing dH per mole, jacket cooling U A (T - Tj)) plus the hot-spot excess of Eq. (2), which grows in
proportion to the feed rate: T_max = T_mean + c * F. The coefficient c (K per g/min of KMnO4) comes from the CFD runs in
the paper, interpolated in vessel volume and viscosity. The script finds the largest feed rate for which the model keeps
T_max below the limit (55 C by default) and the feed time that gives. It is NOT A SAFETY BASIS: reaction calorimetry of
the actual recipe (RC1, ARC or ARSST), an accumulation and MTSR assessment and a formal hazard review come first.

Read the limits before you use a number from it:
 * c was computed for an unbaffled vessel with a two-arm anchor at the tip speed of a 0.09 m anchor at 200 rpm
   (0.94 m/s), a single feed point near the surface, and a single-phase slurry of constant viscosity. Other impellers,
   feed points or speeds give other values.
 * The heat inputs are the paper's: they matched the measured dissolution rise in Le et al. (2023) but NOT the
   Mn(VII)-graphite step or the water quench. The estimator is a what-if tool for comparing options, not an
   operating limit. Calorimetry on your own recipe comes first.
 * Checked against whole feeds solved in CFD at the published coefficients: v10 3x from 30 C, 8.1 min feed: CFD 53.7 C vs Eq. (2) 55.0 C; v100 1x from 10 C, 0.7 min feed: CFD 24.5 C vs Eq. (2) 55.0 C; v1000 3x from 30 C, 18.7 min feed: CFD 55.0 C vs Eq. (2) 55.0 C. Keep a margin of a few kelvin; Eq. (2) is far too cautious for feeds of a minute or so.
 * c is a fitted, extrapolated value (1.0-1.8 times the solved window-end excess for these runs) and did not converge
   with the mesh: it is low by an unknown factor of at least two.
 * Tested range: 10 to 1,000 L working volume, 50 to 200 cP, tau 10 to 60 s. Outside it the script warns.
 * The undissolved and unreacted oxidant that builds up is not limited here; a cooling failure in the hold can take the
   batch past 55 C whatever the feed rate (paper, Table 5).
Standard library only. Usage: python3 gocfd_appendix.py --volume 100 --loading 35.3 --mu 50 --tau 60
"""
import argparse, math

M_KMNO4 = 158.034           # g/mol
RHO, CP = 1835.0, 1458.7    # kg/m3, J/kg K (96 % H2SO4; Craig and Vinal 1940)
K_ACID = 0.35              # W/m K (assumed, +/- 30 %)
TIP = 0.9425               # m/s, anchor tip speed held on scale-up
R_WALL = 1.972e-03          # m2K/W: glass lining + steel + jacket-side film (scale-up vessels)

# Hot-spot coefficient c in K per (g/min), from the CFD runs (tau = 60 s; vessel volume in L, viscosity in cP)
EXCESS_TABLE = {(10, 50): 0.02791, (10, 200): 0.14917, (100, 50): 0.00705, (100, 200): 0.01581, (1000, 50): 0.00146, (1000, 200): 0.00243}
TAU_FACTOR = {10.0: 1.735, 60.0: 1.0}       # c(tau) / c(60 s), from the runs at tau = 10 and 60 s (and 300 s in the lab vessel)


def interp(x, xs, ys):
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i]); return ys[i] + t * (ys[i + 1] - ys[i])


def excess_coefficient(volume_L, mu_cP, tau):
    """Log-log interpolation in volume, log interpolation in viscosity and tau; clamped at the table edges."""
    mus = sorted({m for (_, m) in EXCESS_TABLE})
    vols = sorted({v for (v, _) in EXCESS_TABLE})
    def at_mu(m):
        xs = [math.log(v) for v in vols]; ys = [math.log(EXCESS_TABLE[(v, m)]) for v in vols]
        return interp(math.log(volume_L), xs, ys)
    lm = [math.log(m) for m in mus]; c60 = math.exp(interp(math.log(mu_cP), lm, [at_mu(m) for m in mus]))
    ts = sorted(TAU_FACTOR); return c60 * interp(math.log(tau), [math.log(t) for t in ts], [TAU_FACTOR[t] for t in ts])


def jacket_U(T, mu):
    """Anchor inside coefficient (Uhl and Voznick 1960, as given in Perry's) in series with R_WALL."""
    D = 0.9 * T; N = TIP / (math.pi * D); Re = RHO * N * D ** 2 / mu; Pr = CP * mu / K_ACID
    Nu = (1.0 * Re ** 0.5 if Re < 300 else 0.36 * Re ** (2 / 3)) * Pr ** (1 / 3)
    return 1 / (1 / (Nu * K_ACID / T) + R_WALL)


def peak_mean(m_cp, UA, n_total, F, dH, tau, T0, Tj, npts=600):
    """Peak of the batch mean temperature: Eq. (2) of the paper solved exactly in each phase (feeding, then after the feed)."""
    th = m_cp / UA; tf = n_total / F
    if abs(th - tau) < 1e-6 * tau: tau *= 1 + 1e-5
    a = F * dH / m_cp; B = -a * th * tau / (tau - th); C = T0 - Tj - a * th - B
    pts = lambda t_end: [t_end * (1e-4) ** (1 - i / (npts - 1)) for i in range(npts)] + [t_end]
    T1 = [Tj + a * th + B * math.exp(-t / tau) + C * math.exp(-t / th) for t in pts(tf)]
    s_f = F * tau * (1 - math.exp(-tf / tau)); Tf = T1[-1]
    b = s_f * dH / (tau * m_cp); B2 = b * th * tau / (tau - th); C2 = Tf - Tj - B2
    T2 = [Tj + B2 * math.exp(-t / tau) + C2 * math.exp(-t / th) for t in pts(6 * tau + 5 * th)]
    return max(max(T1), max(T2), T0)


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--volume", type=float, default=100.0, help="working volume, L (H/T = 1)")
    a.add_argument("--loading", type=float, default=35.3, help="KMnO4 charge, g per L of slurry (Lakhe 2020 recipe: 35.3)")
    a.add_argument("--mu", type=float, default=50.0, help="slurry viscosity, cP")
    a.add_argument("--tau", type=float, default=60.0, help="dissolution time constant, s")
    a.add_argument("--dH", type=float, default=125.3, help="heat released per mol KMnO4 during the feed, kJ/mol")
    a.add_argument("--T0", type=float, default=10.0, help="start temperature, C")
    a.add_argument("--Tj", type=float, default=5.0, help="jacket coolant temperature, C")
    a.add_argument("--limit", type=float, default=55.0, help="temperature that no cell may exceed, C")
    a.add_argument("--U", type=float, default=None, help="overall U, W/m2K (default: correlation)")
    o = a.parse_args()
    warn = []
    if not 10 <= o.volume <= 1000: warn.append(f"volume {o.volume:g} L is outside the tested 10-1,000 L: c is taken from the nearest edge")
    if not 50 <= o.mu <= 200: warn.append(f"viscosity {o.mu:g} cP is outside the tested 50-200 cP")
    if not 10 <= o.tau <= 60: warn.append(f"tau {o.tau:g} s is outside the tested 10-60 s")
    for w in warn: print("WARNING:", w)
    print("What-if estimate on published heats; NOT a safety basis (calorimetry and a hazard review come first).")
    V = o.volume / 1000; T = (4 * V / math.pi) ** (1 / 3); A = math.pi * T * T + math.pi * T * T / 4
    U = o.U or jacket_U(T, o.mu / 1000); m_cp = RHO * CP * V; n = o.loading * o.volume / M_KMNO4; dH = o.dH * 1e3
    c = excess_coefficient(o.volume, o.mu, o.tau) * M_KMNO4 * 60     # K per (mol/s)
    def tmax(F): return peak_mean(m_cp, U * A, n, F, dH, o.tau, o.T0, o.Tj) + c * F
    print(f"Vessel {o.volume:g} L: T = H = {T:.3f} m, jacket area {A:.3f} m2, U {U:.0f} W/m2K, charge {n * M_KMNO4 / 1000:.3f} kg KMnO4")
    print(f"Adiabatic rise of the whole charge: {n * dH / m_cp:.1f} K;  hot-spot coefficient {c / (M_KMNO4 * 60):.4f} K per g/min")
    lo, hi = 1e-7, 1e3
    if tmax(lo) > o.limit: print("Even the slowest feed exceeds the limit: the jacket cannot hold this batch."); return
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if tmax(mid) > o.limit: hi = mid
        else: lo = mid
    if lo > 999: print("No feed rate reaches the limit within the model: the batch balance cannot get there; the limit is set elsewhere."); return
    print(f"What-if largest feed rate: {lo * M_KMNO4 * 60:.1f} g/min KMnO4  ->  feed time {n / lo / 60:.1f} min")
    if n / lo / 60 < 3: print("WARNING: feeds shorter than a few minutes are outside the range where Eq. (2) held in the CFD checks.")
    print(f"  at that rate: peak mean {peak_mean(m_cp, U * A, n, lo, dH, o.tau, o.T0, o.Tj):.1f} C, hot-spot excess {c * lo:.1f} K")
    lo2, hi2 = 1e-7, 1e3
    for _ in range(60):
        mid = math.sqrt(lo2 * hi2)
        if peak_mean(m_cp, U * A, n, mid, dH, o.tau, o.T0, o.Tj) > o.limit: hi2 = mid
        else: lo2 = mid
    if lo2 >= 999: print("Batch balance alone: no feed rate reaches the limit.")
    if lo2 < 999: print(f"Batch balance alone would allow {lo2 * M_KMNO4 * 60:.1f} g/min ({n / lo2 / 60:.1f} min): {lo2 / lo:.2f} times faster.")
    print("What-if only: see the limits in the header and in the paper.")


if __name__ == "__main__":
    main()
