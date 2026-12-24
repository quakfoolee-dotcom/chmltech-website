"""Appendix of the Chmltech Online Journal paper on the CFD-derived digital twin of a graphene oxide oxidation reactor:
the twin itself. It reads plant signals (one thermocouple, jacket inlet and outlet temperatures, feed rate, stirrer
speed) and estimates the temperature of the hottest of 24 zones with a 95% band, the hottest ring of the model, and
three factors: heat (multiplier on 125.3 kJ/mol), jacket UA and coolant flow. Model: twin_models.npz (280 rings from
the CFD of the 100 L anchor reactor at 40 and 20 rpm). Research estimator for the 100 L vessel of the paper only;
not a safety basis and not an alarm setting.
Usage:  python3 gocfdtwin_appendix.py signals.csv [out.csv]
        signals.csv columns: t_s, probe_C, jacket_in_C, jacket_out_C, feed_mol_per_s, rpm (one row per second or so)
Needs Python 3 and numpy."""
import csv, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
Z = np.load(os.path.join(HERE, "twin_models.npz"))
Q_T, Q_M, Q_U, Q_C = 0.05, 0.01, 0.002, 0.01            # process noise (K/sqrt(s) on rings; per sqrt(s) on the factors)
R_PROBE, R_JACKET = 0.1 ** 2 + 0.5 ** 2, 0.1 ** 2        # measurement noise (K^2): probe noise + representativeness; jacket


Z = {k: Z[k] for k in Z.files}                            # read the npz once
_MODELS = {}


def model(rpm):
    """The ring model for the nearest stirrer speed, built once per speed and cached."""
    r = int(min(Z["rpms"], key=lambda x: abs(x - rpm)))
    if r not in _MODELS:
        p = f"r{r}_"; _MODELS[r] = {k: Z[p + k] for k in ("At", "V", "UAw", "U", "fz", "W24", "pz", "dt")}; _MODELS[r]["rpm"] = r
    return _MODELS[r]


class Twin:
    def __init__(self, T0, Tj0, rpm):
        self.M = model(rpm); n = len(self.M["V"]); self.n = n
        self.x = np.r_[np.full(n, T0), Tj0, T0, 1.0, 1.0, 1.0]                    # rings, jacket, probe lag, m, u, c
        self.P = np.diag(np.r_[np.full(n, 0.25), 0.01, 0.25, 9.0, 0.09, 0.09]); self.s = np.zeros(n)

    def step(self, dt, F, Tin):
        M, n = self.M, self.n; rcp = float(Z["rho"] * Z["cp"]); tau = float(Z["tau"])
        UA = float(M["U"]) * M["UAw"]; wall = UA / (rcp * M["V"]); k = float(Z["dH"]) / (tau * rcp); Mj = float(Z["Mj"]); mccp = float(Z["mccp"])
        x = self.x.copy(); x[:n] = M["At"] @ x[:n]; s = M["At"] @ self.s
        P = self.P.copy(); P[:n, :] = M["At"] @ P[:n, :]; P[:, :n] = P[:, :n] @ M["At"].T
        T, Tj, m, u, c = x[:n], x[n], x[n + 2], x[n + 3], x[n + 4]; pz = int(M["pz"])
        J = np.zeros((n + 5, n + 5)); i = np.arange(n)
        J[i, i] = -u * wall; J[:n, n] = u * wall; J[:n, n + 2] = k * s; J[:n, n + 3] = -wall * (T - Tj)
        J[n, :n] = u * UA / Mj; J[n, n] = -(u * UA.sum() + c * mccp) / Mj; J[n, n + 3] = (UA * (T - Tj)).sum() / Mj; J[n, n + 4] = mccp * (Tin - Tj) / Mj
        J[n + 1, pz] = 1 / float(Z["tau_probe"]); J[n + 1, n + 1] = -1 / float(Z["tau_probe"])
        f = np.zeros(n + 5)
        f[:n] = m * k * s - u * wall * (T - Tj); f[n] = ((u * UA * (T - Tj)).sum() + c * mccp * (Tin - Tj)) / Mj
        f[n + 1] = (T[pz] - x[n + 1]) / float(Z["tau_probe"])
        x = x + dt * f; self.s = np.maximum(s + dt * (-s / tau + M["fz"] * F / M["V"]), 0); x[n + 2] = max(x[n + 2], 0.0)
        G = np.eye(n + 5) + J * dt; P = G @ P @ G.T
        P[i, i] += Q_T ** 2 * dt; P[n + 2, n + 2] += Q_M ** 2 * dt; P[n + 3, n + 3] += Q_U ** 2 * dt; P[n + 4, n + 4] += Q_C ** 2 * dt
        self.x, self.P = x, P

    def update(self, probe, tout):
        n = self.n; H = np.zeros((2, n + 5)); H[0, n + 1] = 1; H[1, n] = 1; y = np.array([probe, tout]); ok = ~np.isnan(y)
        if not ok.any(): return
        H = H[ok]; R = np.diag([R_PROBE, R_JACKET])[np.ix_(ok, ok)]
        PH = self.P @ H.T; K = PH @ np.linalg.inv(H @ PH + R)
        self.x = self.x + K @ (y[ok] - H @ self.x); self.P = self.P - K @ H @ self.P; self.P = 0.5 * (self.P + self.P.T)

    def hottest(self):
        n = self.n; W = self.M["W24"]; z = W @ self.x[:n]; i = int(np.argmax(z))
        return float(z[i]), float(1.96 * np.sqrt(W[i] @ self.P[:n, :n] @ W[i])), i, float(self.x[:n].max())


def run(rows):
    t = np.array([float(r["t_s"]) for r in rows]); col = lambda k: np.array([float(r[k]) if r[k] not in ("", "nan") else np.nan for r in rows])
    yp, tin, tout, F, rpm = col("probe_C"), col("jacket_in_C"), col("jacket_out_C"), col("feed_mol_per_s"), col("rpm")
    tw = Twin(yp[0], tout[0], rpm[0]); tc = t[0]; out = []
    while True:
        tw.update(np.interp(tc, t, yp), np.interp(tc, t, tout))
        v, band, zone, ring = tw.hottest(); n = tw.n
        out.append((tc, v, band, zone, ring, *tw.x[n + 2:]))
        k = min(int(np.searchsorted(t, tc)), len(t) - 1)
        new = model(rpm[k])
        if new["rpm"] != tw.M["rpm"]: tw.M = new
        dt = float(tw.M["dt"])
        if tc + dt > t[-1]: break
        tw.step(dt, F[k], tin[k]); tc += dt
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(0)
    rows = list(csv.DictReader(open(sys.argv[1])))
    res = run(rows)
    dst = sys.argv[2] if len(sys.argv) > 2 else None
    lines = ["t_s,hottest_zone_C,band95_K,zone,hottest_ring_C,heat_factor,UA_factor,coolant_factor"]
    lines += [f"{a:.1f},{b:.3f},{c:.3f},{d},{e:.3f},{m:.3f},{u:.3f},{cc:.3f}" for a, b, c, d, e, m, u, cc in res]
    if dst: open(dst, "w").write("\n".join(lines) + "\n")
    else:
        for L in lines[::max(1, len(lines) // 25)]: print(L)
