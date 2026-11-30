"""Post-process one step case: reattachment length, y+, inlet reference speed, boundary-layer thickness at x=-4H.
Usage: python3 post.py <case> [time]  -> prints JSON."""
import json, sys, numpy as np
from foamread import mesh, field, latest, H

NU = 44.2 * 0.0127 / 36000.0


def wall_data(M, U, nutb, patch):
    s, n = M["patches"][patch]
    fi = np.arange(s, s + n); cells = M["own"][fi]
    xf = M["fc"][fi, 0]; ux = U[cells, 0]
    yc = np.linalg.norm(M["cc"][cells, :2] - M["fc"][fi, :2], axis=1)
    nutw = nutb[patch] if np.ndim(nutb[patch]) and len(nutb[patch]) == n else np.full(n, float(np.atleast_1d(nutb[patch])[0]))
    tau = (NU + nutw) * ux / yc                    # wall shear stress / rho, sign = sign of near-wall Ux
    ut = np.sqrt(np.abs(tau)); yp = yc * ut / NU    # y+ of the wall-adjacent cell centre
    o = np.argsort(xf)
    return xf[o], tau[o], yp[o], ux[o]


def analyse(case, time=None):
    M = mesh(case); t = time or latest(case)
    U, Ub = field(case, "U", t); nut, nutb = field(case, "nut", t)
    x, tau, yp, ux = wall_data(M, U, nutb, "lowerWall")
    xr = None
    for i in range(len(x) - 1, 0, -1):            # downstream-most sign change from - to +
        if tau[i - 1] < 0 <= tau[i]:
            xr = x[i - 1] + (x[i] - x[i - 1]) * (-tau[i - 1]) / (tau[i] - tau[i - 1]); break
    xu, tauu, ypu, _ = wall_data(M, U, nutb, "walls")
    # upstream profile at x = -4H
    cc = M["cc"]; sel = np.abs(cc[:, 0] / H + 4) < 0.6
    xs = cc[sel, 0]; x0 = xs[np.argmin(np.abs(xs / H + 4))]
    col = sel & (np.abs(cc[:, 0] - x0) < 1e-9)
    y = cc[col, 1] / H; u = U[col, 0]; o = np.argsort(y); y, u = y[o], u[o]
    umax = u.max(); ymid = y[np.argmax(u)]
    low = y < 5
    d99 = float(np.interp(0.99 * umax, u[low], y[low]) - 1.0)
    # wall-function check upstream of the step on the lower wall (step top) and downstream
    up = (xu < 0) & (xu / H > -40) & (np.abs(M["fc"][np.arange(*M["patches"]["walls"])[np.argsort(M["fc"][np.arange(M["patches"]["walls"][0], M["patches"]["walls"][0] + M["patches"]["walls"][1]), 0])], 1] / H - 1) < 1e-6) if False else (xu < 0) & (xu / H > -40)
    dn = (x / H > 0.2) & (x / H < 30)
    cf_den = 0.5 * umax ** 2
    return dict(case=case, time=t, ncells=len(cc), xr_H=None if xr is None else round(xr / H, 4),
                Uref=round(float(umax), 3), Re_H=round(float(umax) * H / NU), delta99_H_at_m4=round(d99, 3),
                yplus_up_mean=round(float(np.mean(ypu[up])), 1), yplus_up_max=round(float(np.max(ypu[up])), 1),
                yplus_dn_mean=round(float(np.mean(yp[dn])), 1), yplus_dn_max=round(float(np.max(yp[dn])), 1),
                cf_min=round(float(np.min(tau[dn]) / cf_den), 6), cf_at_20H=round(float(np.interp(20 * H, x, tau) / cf_den), 6))


if __name__ == "__main__":
    print(json.dumps(analyse(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)))
