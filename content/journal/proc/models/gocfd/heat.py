"""Jacket heat transfer and the whole-reactor (lumped) feed balance.
Inside coefficient: anchor-agitated vessel correlations of Uhl and Voznick (1960), as tabulated in Perry's Chemical
Engineers' Handbook:  Nu = 1.0 Re^0.5 Pr^(1/3) (10 < Re < 300);  Nu = 0.36 Re^(2/3) Pr^(1/3) (300 < Re < 40,000);
Nu = h T / k; viscosity-ratio term taken as 1 (wall and bulk within ~10 K). Wall and jacket resistances assumed (stated)."""
import math
import numpy as np
import geom, props as P

# assumed wall + jacket-side resistances (m2 K / W)
R_WALL = {"lab": 0.0045 / 1.1 + 1 / 1000.0,              # 4.5 mm borosilicate + silicone-oil jacket h ~ 1000
          "scale": 0.0015 / 1.2 + 0.010 / 45.0 + 1 / 2000.0}   # glass lining 1.5 mm + 10 mm steel + water jacket h ~ 2000


def h_inside(vname, rpm, mu, k=P.K_ACID, cp=None):
    g = geom.vessel(vname); cp = cp or float(P.cp(0.96))
    Re = geom.reynolds(vname, rpm, mu); Pr = cp * mu / k
    Nu = (1.0 * Re ** 0.5 if Re < 300 else 0.36 * Re ** (2 / 3)) * Pr ** (1 / 3)
    return Nu * k / g["T"], Re, Pr


def U_overall(vname, rpm, mu, **kw):
    hi, Re, Pr = h_inside(vname, rpm, mu, **kw)
    Rw = R_WALL["lab" if vname in ("lab", "v05") else "scale"]
    return 1.0 / (1.0 / hi + Rw), hi, Re, Pr


def lumped_feed(m_cp, UA, n_total, F, dH, tau, T0, Tj, dt=None, npts=600):
    """Mean temperature of a well-mixed batch: oxidant fed at F (mol/s) for n_total/F seconds, dissolving first-order
    with time constant tau, releasing dH per mol. The linear system is solved exactly (closed form in each phase) and
    the result sampled on npts log-spaced points per phase. Returns (t, T_mean, T_peak, t_peak). dt is ignored (kept
    for the old call signature)."""
    th = m_cp / UA; tf = n_total / F
    if abs(th - tau) < 1e-6 * tau: tau *= 1 + 1e-5                       # avoid the degenerate case tau = theta
    a = F * dH / m_cp; B = -a * th * tau / (tau - th); C = T0 - Tj - a * th - B
    t1 = np.unique(np.r_[0.0, np.geomspace(min(tf, tau, th) * 1e-3, tf, npts), tf])
    T1 = Tj + a * th + B * np.exp(-t1 / tau) + C * np.exp(-t1 / th)
    s_f = F * tau * (1 - math.exp(-tf / tau)); Tf = float(Tj + a * th + B * math.exp(-tf / tau) + C * math.exp(-tf / th))
    b = s_f * dH / (tau * m_cp); B2 = b * th * tau / (tau - th); C2 = Tf - Tj - B2
    tp = np.geomspace(min(tau, th) * 1e-3, 6 * tau + 5 * th, npts)
    T2 = Tj + B2 * np.exp(-tp / tau) + C2 * np.exp(-tp / th)
    t = np.r_[t1, tf + tp]; T = np.r_[T1, T2]
    i = int(np.argmax(T)); return t, T, float(T[i]), float(t[i])


def safe_feed_rate(m_cp, UA, n_total, dH, tau, T0, Tj, T_limit, excess_per_F=0.0):
    """Largest F such that peak mean + excess_per_F * F stays below T_limit (bisection on log F)."""
    def peak(F): return lumped_feed(m_cp, UA, n_total, F, dH, tau, T0, Tj)[2] + excess_per_F * F
    lo, hi = 1e-7, 1e3
    if peak(lo) > T_limit: return 0.0
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if peak(mid) > T_limit: hi = mid
        else: lo = mid
    return lo


if __name__ == "__main__":
    for v, rpm in (("lab", 100), ("lab", 150), ("lab", 200), ("v10", None), ("v100", None), ("v1000", None)):
        rpm = rpm or geom.speed_rpm(v)
        for mu in (0.05, 0.2):
            U, hi, Re, Pr = U_overall(v, rpm, mu)
            print(f"{v:6s} {rpm:6.1f} rpm mu {mu*1000:.0f} cP Re {Re:7.0f} Pr {Pr:5.0f} h_i {hi:6.0f} U {U:5.0f} W/m2K")
