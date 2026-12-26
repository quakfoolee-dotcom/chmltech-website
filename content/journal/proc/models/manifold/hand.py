"""One-dimensional (discrete) model of a dividing manifold and the quick sizing rules built on it.
Between ports: Darcy-Weisbach friction with Blasius. At port i the header static pressure recovers K * rho/2 * (Va^2 - Vb^2), with K = 2 * gamma... see dp().
Port flow: Q = C_i * A * sqrt(2 (p_header) / rho), with 1/C^2 = zeta_exit + zeta_turn(v_header / v_port) + f L2/d."""
import json, math, os
import numpy as np
from scipy.optimize import brentq
RHO, NU = 1.186, 1.55e-5
def blasius(Re): return .3164 / max(Re, 100.) ** .25 if Re > 2300 else 64 / max(Re, 1.)
# Coefficients of the corrected model, fitted to the solved cases by fit.py: port loss zeta = a + b (V_header / v_port)^m on the port velocity head, and recovery factor alpha
CFD_FIT = dict(z0=1.717, b=.860, m=1.154, alpha=.378, beta=0.)
def solve(d=10., D=20., n=5, L1=60., L2=12.5, U=20.05, alpha=.5, beta=.1, z0=1.5, b=0., m=1.33, f=1., detail=False):
    """Textbook version (defaults): recovery factor k = alpha + beta (1 - Vb^2/Va^2) as in Tomor & Kristof (2016), dp = k rho (Va^2 - Vb^2), k = 0.5 being ideal; port loss z0 = 0.5 (sharp inlet) + 1 (exit)
    plus friction in the port, on the port's own velocity head. Corrected version: solve(..., **CFD_FIT), whose port loss grows with the header velocity passing the port and already includes friction in a short port."""
    AH, AP = math.pi * D ** 2 / 4e6, math.pi * d ** 2 / 4e6; Q0 = U * AH
    def march(p1):          # p1 = static gauge pressure just upstream of port 1; returns the flow left after the last port
        Q, p, q = Q0, p1, []
        for i in range(n):
            Va = Q / AH
            def port(x):    # x = port flow; zero when the port uses up the header pressure
                v = max(x / AP, 1e-9); ze = z0 + (b * (Va / v) ** m if b else 0.) + f * blasius(max(v, 1e-6) * d * 1e-3 / NU) * (L2 - (12.5 if b else 0.)) / d; return p - RHO / 2 * ze * v * v
            hi = AP * math.sqrt(2 * max(p, 1e-9) / RHO) * 1.5 + 1e-12; x = brentq(port, 0, hi) if port(1e-15) > 0 else 0.
            if x > Q and i < n - 1: return Q - x, q, p          # pressure guess too high: the header runs dry early
            Vb = max(Q - x, 0) / AH; k = alpha + beta * (1 - (Vb / max(Va, 1e-12)) ** 2); p += k * RHO * (Va * Va - Vb * Vb); Q -= x; q.append(x)
            if i < n - 1: Vb = Q / AH; p -= f * blasius(abs(Vb) * D * 1e-3 / NU) * L1 / D * RHO / 2 * Vb * abs(Vb)
        return Q, q, p
    g = lambda P: march(P)[0]; lo, hi = 1e-3, RHO * U * U * (4 + 60 * (AH / (n * AP)) ** 2); P = brentq(g, lo, hi, xtol=1e-9); q = np.array(march(P)[1]); s = q / Q0
    if detail == 'rise': return (march(P)[2] - P) / (RHO / 2 * U * U)
    return (s, P) if detail else s
def spread(s): return float((s.max() - s.min()) / s.mean())
def quick(AR, z=1.5):
    """First-order rule: the header recovers about one velocity head, the ports need zeta velocity heads of their own: spread = AR^2 / (2 zeta)."""
    return AR ** 2 / (2 * z)
def limit(target, z=1.5): return math.sqrt(2 * z * target)
