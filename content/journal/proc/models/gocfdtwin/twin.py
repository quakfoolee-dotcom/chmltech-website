"""The digital twin: a lab-frame compartment model derived automatically from one CFD flow field, and an extended
Kalman filter that corrects it with plant signals (one thermocouple, jacket inlet and outlet temperatures, feed rate,
stirrer speed).

Compartment model. The anchor-frame CFD flow turns with the anchor, so a lab-fixed zone sees every anchor-frame
column for an equal share of each revolution. The revolution-averaged gross flow across a zone boundary is therefore
w * sum_j max(F_j, 0) forward and w * sum_j max(-F_j, 0) backward (w = the zone's share of the circumference), and,
across a lab-fixed radial plane, the mean over columns of max(Ft_j + Omega r A, 0) and its negative part. Turbulent
and molecular diffusion conductances add as equal flows both ways. Nothing is fitted to temperatures.
Usage (library): build(flow_key, zoning) -> model; ekf(model, data, ...) -> estimates."""
import numpy as np
from scipy import sparse
from scipy.linalg import expm
import plant as PL

ZONINGS = {   # radial edges (r/T), axial edges (z/H), lab sector groups (of the 12 aggregate sectors; 0 is the feed)
    "z1": ((0.0, 0.5), (0, 1.0), (tuple(range(12)),)),
    "z12": ((0.0, 0.5), (0, 1/3, 2/3, 1.0), ((11, 0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))),
    "z24": ((0.0, 0.37, 0.5), (0, 1/3, 2/3, 1.0), ((11, 0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))),
    "z48": ((0.0, 0.2, 0.37, 0.5), (0, 0.25, 0.5, 0.75, 1.0), ((11, 0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))),
    "z72": ((0.0, 0.37, 0.5), (0, 1/3, 2/3, 1.0), tuple((s,) for s in range(12))),
}
TAU_PROBE = 10.0          # s, thermowell first-order lag (assumed, used by plant sensor model and twin alike)


def zone_index(F, zoning):
    """zone id for each (k, i, sector12) of the aggregate grid; and the (r-bin, z-bin, group) of each zone."""
    re, ze, groups = ZONINGS[zoning]; g = F["g"]
    rb = np.clip(np.searchsorted(np.array(re[1:-1]) * g["T"], F["rc"], side="right"), 0, len(re) - 2)
    zb = np.clip(np.searchsorted(np.array(ze[1:-1]) * g["H"], F["zc"], side="right"), 0, len(ze) - 2)
    grp = np.zeros(12, int)
    for q, gs in enumerate(groups):
        for s in gs: grp[s] = q
    nr, nz, ng = len(re) - 1, len(ze) - 1, len(groups)
    zid = np.zeros((F["NZ"], F["NR"], 12), int)
    for k in range(F["NZ"]):
        for i in range(F["NR"]):
            for s in range(12): zid[k, i, s] = (zb[k] * nr + rb[i]) * ng + grp[s]
    info = [(r, z, q) for z in range(nz) for r in range(nr) for q in range(ng)]
    return zid, rb, zb, grp, info, (nr, nz, ng)


EXCHANGE = "gross"         # how the anchor-frame flux pattern becomes zone exchange (see build)


TRANSPORT = "tracer"       # 'tracer' (Markov-state transfer matrix from CFD tracer runs) or 'flux' (face-flux rule)


def build(flow_key, zoning="z24", exchange=None, transport=None, lag=None):
    """exchange: 'gross' = revolution-averaged gross flows (every crossing counts as full exchange);
    'net' = revolution-averaged net flow per ring column (meridional circulation only) + diffusion;
    'phys' = net + the fluctuating part scaled by beta = excursion / (size / 2), capped at 1: the parcel excursion over one
    anchor passage (excursion = sqrt(2) u'_rms P / (2 pi), P = pi/Omega for a two-arm anchor) compared with half the
    distance between ring centres, hence beta = 2 sqrt(2) u'_rms P / (2 pi) / size."""
    exchange = exchange or EXCHANGE; transport = transport or TRANSPORT
    F = PL.load_flow(flow_key); g = F["g"]
    zid, rb, zb, grp, info, (nr, nz, ng) = zone_index(F, zoning)
    n = nr * nz * ng; NT = F["NT"]; om = F["omega"]
    groups = ZONINGS[zoning][2]; w = np.array([len(gs) / 12 for gs in groups])
    Vcol = F["V"].sum(axis=1)                                         # (NZ, NR): volume of a full ring
    def zid_rz(k, i, q): return (zb[k] * nr + rb[i]) * ng + q
    V = np.zeros(n); UAw = np.zeros(n)
    Awcol = F["Aw"].sum(axis=1)
    for k in range(F["NZ"]):
        for i in range(F["NR"]):
            for q in range(ng):
                V[zid_rz(k, i, q)] += w[q] * Vcol[k, i]; UAw[zid_rz(k, i, q)] += w[q] * Awcol[k, i]
    Q = np.zeros((n, n))                                              # Q[a, b] = flow a -> b (m3/s)
    re_, ze_ = ZONINGS[zoning][0], ZONINGS[zoning][1]
    dr_bin = lambda b: (re_[b + 1] - re_[b]) * g["T"]; dz_bin = lambda b: (ze_[b + 1] - ze_[b]) * g["H"]
    dth_ = 2 * np.pi / NT
    def face_area_r(k, i):                                            # area of one radial face (r_face * dtheta * dz)
        r_f = 0.5 * (F["rc"][i] + F["rc"][i - 1]); hz = dz_cell[k]; return r_f * dth_ * hz
    zf = np.r_[0.0, 0.5 * (F["zc"][1:] + F["zc"][:-1]), g["H"]]; dz_cell = np.diff(zf)
    def face_area_z(i):                                               # area of one axial face (r dtheta dr)
        return F["V"][0, 0, i] / dz_cell[0]
    P_pass = np.pi / om                                               # anchor passage period (two arms)
    def split(Fc, area, size, mean=False):
        agg = (lambda x: x.mean()) if mean else (lambda x: x.sum())
        if exchange == "gross": return agg(np.maximum(Fc, 0)), agg(np.maximum(-Fc, 0))
        net = Fc.mean(); fwd_n, bwd_n = max(net, 0.0), max(-net, 0.0)
        mult = 1.0 if mean else len(Fc)
        if exchange == "net": return fwd_n * mult, bwd_n * mult
        fl = Fc - net; urms = np.sqrt((fl ** 2).mean()) / area
        beta = min(1.0, 2 * np.sqrt(2) * urms * P_pass / (2 * np.pi) / size)
        ex = 0.5 * np.abs(fl).mean() * beta * mult                     # fluctuating exchange, each way
        return fwd_n * mult + ex, bwd_n * mult + ex
    def add(a, b, fwd, bwd, d):
        if a == b: return
        Q[a, b] += fwd + d; Q[b, a] += bwd + d
    for k in range(F["NZ"]):                                          # radial faces
        for i in range(1, F["NR"]):
            if rb[i] == rb[i - 1]: continue
            Fc = F["Fr"][k, :, i]; Dc = F["Dr"][k, :, i]
            fwd, bwd = split(Fc, area=face_area_r(k, i), size=(dr_bin(rb[i - 1]) + dr_bin(rb[i])) / 2)
            for q in range(ng):
                add(zid_rz(k, i - 1, q), zid_rz(k, i, q), w[q] * fwd, w[q] * bwd, w[q] * Dc.sum())
    for k in range(1, F["NZ"]):                                       # axial faces
        if zb[k] == zb[k - 1]: continue
        for i in range(F["NR"]):
            Fc = F["Fz"][k, :, i]; Dc = F["Dz"][k, :, i]
            fwd, bwd = split(Fc, area=face_area_z(i), size=(dz_bin(zb[k - 1]) + dz_bin(zb[k])) / 2)
            for q in range(ng):
                add(zid_rz(k - 1, i, q), zid_rz(k, i, q), w[q] * fwd, w[q] * bwd, w[q] * Dc.sum())
    dth = 2 * np.pi / NT                                              # lab-fixed sector boundaries
    for k in range(F["NZ"]):
        for i in range(F["NR"]):
            A = F["V"][k, 0, i] / (F["rc"][i] * dth)                  # dr * dz of the theta face
            lab = F["Ft"][k, :, i] + om * F["rc"][i] * A
            fwd, bwd = split(lab, area=A, size=2 * np.pi * F["rc"][i] / ng, mean=True)
            d = F["Dt"][k, :, i].mean()
            if ng > 1:
                for q in range(ng):
                    add(zid_rz(k, i, q), zid_rz(k, i, (q + 1) % ng), fwd, bwd, d)
    # feed: lab-fixed zone r 0.25-0.35 T, top 0.1 T, inside sector 0 (group of sector 0)
    fz = np.zeros(n); q0 = grp[0]
    for k in range(F["NZ"]):
        for i in range(F["NR"]):
            if abs(F["rc"][i] - 0.30 * g["T"]) <= 0.05 * g["T"] and F["zc"][k] >= g["H"] - 0.10 * g["T"]:
                fz[zid_rz(k, i, q0)] += Vcol[k, i]
    fz /= fz.sum()
    L = (Q.T - np.diag(Q.sum(axis=1))) / V[:, None]                   # dT/dt = L T  (in minus out)
    with np.errstate(invalid="ignore", divide="ignore"):
        imbalance = np.abs(Q.sum(axis=0) - Q.sum(axis=1)) / Q.sum(axis=1)
    Mj, mccp = PL.jacket(F["vessel"])
    M = dict(key=flow_key, zoning=zoning, exchange=exchange, n=n, V=V, Q=Q, L=L, UAw=UAw, U=PL.U_of(F), fz=fz, zid=zid, info=info,
                shape=(nr, nz, ng), Mj=Mj, mccp=mccp, rho=PL.RHO, cp=PL.CP, dH=PL.DH, vessel=F["vessel"], g=g,
                rpm=F["rpm"], imbalance=float(np.nanmax(imbalance)) if n > 1 else 0.0, flow=F, transport=transport)
    if transport == "tracer" and n > 1:
        Pm, tl = coarse_transport(M, flow_key, lag)
        M.update(Ptr=Pm, tau_lag=tl, At=Pm * (1.0 / V)[:, None] * V[None, :], L=np.zeros((n, n)))
    else:
        M["tau_lag"] = 1.0 if n > 1 else (lag_time(F, lag) if transport == "tracer" else 1.0)
    return M


def probe_zone(M, probe):
    """zone of a lab-fixed probe (r/T, z/H, deg from feed)."""
    F = M["flow"]; g = M["g"]
    i = int(np.argmin(np.abs(F["rc"] - probe[0] * g["T"]))); k = int(np.argmin(np.abs(F["zc"] - probe[1] * g["H"])))
    s = int(((probe[2] + PL.TH_FEED) % 360) // 30)
    return int(M["zid"][k, i, s])


def truth_zones(M, amean, amax, Vagg):
    """aggregate fields (nt, NZ, NR, 12) -> zone means and zone maxima (nt, n)."""
    zid = M["zid"].ravel(); n = M["n"]
    am = amean.reshape(len(amean), -1); ax = amax.reshape(len(amax), -1); vw = Vagg.ravel()
    Zm = np.zeros((len(am), n)); Zx = np.full((len(am), n), -1e9)
    W = np.bincount(zid, vw, n)
    for z in range(n):
        sel = zid == z
        Zm[:, z] = (am[:, sel] * vw[sel]).sum(axis=1) / W[z]; Zx[:, z] = ax[:, sel].max(axis=1)
    return Zm, Zx


def agg_volumes(F):
    """volume of each aggregate bin (NZ, NR, 12)."""
    return np.repeat((F["V"].sum(axis=1) / 12)[:, :, None], 12, axis=2)


# ---------------------------------------------------------------- the filter
class Twin:
    """State x = [T (n zones), Tj, Tp, m, u, c]: zone temperatures, jacket temperature, lagged probe temperature,
    heat multiplier, UA multiplier, coolant multiplier. The undissolved oxidant s (n zones) does not depend on any
    unknown (feed, transport and dissolution only), so it is propagated alongside as a known input, not estimated.
    Transport over one step dt is the matrix At (= expm(L dt) or the tracer transfer matrix); sources, wall cooling
    and the jacket are integrated after it (operator splitting)."""

    def __init__(self, models, *, probe, tau=60.0, q_T=0.05, q_m=0.01, q_u=0.002, q_c=0.01, r_probe=(0.1, 0.5),
                 r_jacket=0.1, m0=(1.0, 3.0), u0=(1.0, 0.3), c0=(1.0, 0.3), T0=None, Tj0=None, extra_probes=()):
        if "zid" in models: models = {round(models["rpm"]): models}
        self.models = models; M = models[max(models)]
        self.tau = tau; self.probe = probe; self.q = (q_T, q_m, q_u, q_c)
        self.extra = list(extra_probes)
        n = M["n"]; self.n = n; self.N = n + 5
        self.R = np.diag([r_probe[0] ** 2 + r_probe[1] ** 2] * (1 + len(self.extra)) + [r_jacket ** 2])
        x = np.zeros(self.N); x[:n] = T0; x[n] = Tj0; x[n + 1] = T0; x[n + 2] = m0[0]; x[n + 3] = u0[0]; x[n + 4] = c0[0]
        P = np.zeros(self.N); P[:n] = 0.5 ** 2; P[n] = 0.1 ** 2; P[n + 1] = 0.5 ** 2
        P[n + 2] = m0[1] ** 2; P[n + 3] = u0[1] ** 2; P[n + 4] = c0[1] ** 2
        self.x = x; self.P = np.diag(P); self.s = np.zeros(n); self.M_cur = None; self.set_model(M)

    def set_speed(self, rpm):
        """stirrer speed is measured: use the compartment model built at the nearest computed speed."""
        k = min(self.models, key=lambda r: abs(r - rpm))
        if self.models[k] is not self.M: self.set_model(self.models[k])

    def set_model(self, M):
        old = self.M_cur
        if old is not None and old is not M and (old["n"] != M["n"] or not np.array_equal(old["zid"], M["zid"])):
            W = overlap(M["zid"], M["n"], old["zid"], old["n"], agg_volumes(M["flow"]))
            no, nn = old["n"], M["n"]
            B = np.zeros((nn + 5, no + 5)); B[:nn, :no] = W; B[nn:, no:] = np.eye(5)
            self.x = B @ self.x; self.P = B @ self.P @ B.T + np.diag(np.r_[np.full(nn, 0.25), np.zeros(5)])
            self.s = W @ self.s; self.n, self.N = nn, nn + 5
        self.M_cur = self.M = M
        self.pz = probe_zone(M, self.probe); self.pz_extra = [probe_zone(M, p) for p in self.extra]
        if "At" not in M: M["At"] = expm(M["L"] * 1.0); M["tau_lag"] = 1.0
        rcp = M["rho"] * M["cp"]; self._UA = M["U"] * M["UAw"]; self._k = M["dH"] / (self.tau * rcp)
        self._wall = self._UA / (rcp * M["V"])

    def _sources(self, x, s, Fin, Tin):
        M = self.M; n = self.n
        T, Tj, Tp, m, u, c = x[:n], x[n], x[n + 1], x[n + 2], x[n + 3], x[n + 4]
        f = np.zeros(self.N)
        f[:n] = m * self._k * s - u * self._wall * (T - Tj)
        f[n] = ((u * self._UA * (T - Tj)).sum() + c * M["mccp"] * (Tin - Tj)) / M["Mj"]
        f[n + 1] = (T[self.pz] - Tp) / TAU_PROBE
        ds = -s / self.tau + M["fz"] * Fin / M["V"]
        return f, ds

    def _jac(self, x, s, Tin):
        M = self.M; n = self.n; N = self.N
        T, Tj, m, u, c = x[:n], x[n], x[n + 2], x[n + 3], x[n + 4]
        J = np.zeros((N, N)); idx = np.arange(n)
        J[idx, idx] = -u * self._wall; J[:n, n] = u * self._wall; J[:n, n + 2] = self._k * s; J[:n, n + 3] = -self._wall * (T - Tj)
        J[n, :n] = u * self._UA / M["Mj"]; J[n, n] = -(u * self._UA.sum() + c * M["mccp"]) / M["Mj"]
        J[n, n + 3] = (self._UA * (T - Tj)).sum() / M["Mj"]; J[n, n + 4] = M["mccp"] * (Tin - Tj) / M["Mj"]
        J[n + 1, self.pz] = 1 / TAU_PROBE; J[n + 1, n + 1] = -1 / TAU_PROBE
        return J

    def _step(self, dt, Fin, Tin):
        n = self.n; At = self.M["At"]; x = self.x.copy(); s = self.s.copy()
        x[:n] = At @ x[:n]; s = At @ s
        ns = max(1, int(np.ceil(dt / 2.0))); h = dt / ns
        J = self._jac(x, s, Tin)
        for _ in range(ns):
            f, ds = self._sources(x, s, Fin, Tin); x = x + h * f; s = np.maximum(s + h * ds, 0)
        x[n + 2] = max(x[n + 2], 0.0)
        return x, s, J

    def predict(self, dt, Fin, Tin):
        n = self.n; N = self.N; At = self.M["At"]
        x, s, J = self._step(dt, Fin, Tin)
        P = self.P.copy()                                            # transport part of the transition
        P[:n, :] = At @ P[:n, :]; P[:, :n] = P[:, :n] @ At.T
        E = sparse.csr_matrix(J * dt)                                # sources part (slow: first order is enough)
        GP = P + E @ P; P = GP + (E @ GP.T).T                        # (I + E) P (I + E)^T
        Qd = np.zeros(N); Qd[:n] = self.q[0] ** 2 * dt; Qd[n + 2] = self.q[1] ** 2 * dt; Qd[n + 3] = self.q[2] ** 2 * dt
        Qd[n + 4] = self.q[3] ** 2 * dt
        self.x, self.s, self.P = x, s, P + np.diag(Qd)

    def propagate(self, dt, Fin, Tin):
        self.x, self.s, _ = self._step(dt, Fin, Tin)

    def update(self, y):
        """y = [probe(s) ..., jacket outlet]; NaN entries (lost sensors) are skipped."""
        n = self.n
        H = np.zeros((1 + len(self.extra) + 1, self.N)); H[0, n + 1] = 1
        for e, z in enumerate(self.pz_extra): H[1 + e, z] = 1
        H[-1, n] = 1
        ok = ~np.isnan(y)
        if not ok.any(): return
        H = H[ok]; R = self.R[np.ix_(ok, ok)]; yy = y[ok]
        PH = self.P @ H.T; S = H @ PH + R; K = PH @ np.linalg.inv(S)
        self.x = self.x + K @ (yy - H @ self.x)
        self.P = self.P - K @ (H @ self.P); self.P = 0.5 * (self.P + self.P.T)

    def hottest(self):
        n = self.n; T = self.x[:n]; i = int(np.argmax(T)); return i, float(T[i]), float(np.sqrt(self.P[i, i]))


# ---------------------------------------------------------------- tracer-derived transport (Markov-state compartments)
FINE_R = (0.0, 0.2, 0.37, 0.5)                    # r/T edges of the fine tracer bins (nest every zoning used)
FINE_Z = (0.0, 0.25, 1 / 3, 0.5, 2 / 3, 0.75, 1.0) # z/H edges


LAG = 1.5                                         # s: target transport step (rounded to whole anchor-pattern periods)


def lag_time(F, lag=None):
    """transport step: whole anchor-pattern periods (P = pi/Omega for a two-arm anchor) closest to the target lag"""
    P = np.pi / F["omega"]; return P * max(1, round((lag or LAG) / P))


def fine_bins(F):
    g = F["g"]
    rb = np.clip(np.searchsorted(np.array(FINE_R[1:-1]) * g["T"], F["rc"], side="right"), 0, len(FINE_R) - 2)
    zb = np.clip(np.searchsorted(np.array(FINE_Z[1:-1]) * g["H"], F["zc"], side="right"), 0, len(FINE_Z) - 2)
    return rb, zb, len(FINE_R) - 1, len(FINE_Z) - 1


def tracer_response(flow_key, phases=3, workdir="/tmp/tracer", lag=None):
    """R[(zb, rb, s), (za, ra)]: fraction of a passive tracer released uniformly in fine bin (za, ra) of lab sector 0
    that sits in fine bin (zb, rb) of lab sector s one lag time later, averaged over start phases of the anchor.
    Computed with the virtual-plant solver itself (walls insulated, no heat). Cached in flows/<key>_R.npz."""
    import os
    lag = lag or LAG
    path = os.path.join(PL.FLOWS, f"{flow_key}_R{lag:g}.npz")
    if os.path.exists(path): return dict(np.load(path))
    os.makedirs(workdir, exist_ok=True)
    F = PL.load_flow(flow_key); rb, zb, nr, nz = fine_bins(F); tau = lag_time(F, lag); P = np.pi / F["omega"]
    NZ, NT, NR = F["NZ"], F["NT"], F["NR"]; Vagg = agg_volumes(F)
    Vb = np.zeros((nz, nr, 12))
    for k in range(NZ):
        for i in range(NR): Vb[zb[k], rb[i]] += Vagg[k, i]
    R = np.zeros((nz, nr, 12, nz, nr)); dt = PL.stable_dt(F); nst = max(1, int(np.ceil(tau / dt))); dt = tau / nst
    for ph in range(phases):
        t0 = ph * P / phases
        thl = (F["thc"] + F["omega"] * t0) % (2 * np.pi); sec = (thl // (np.pi / 6)).astype(int) % 12
        for za in range(nz):
            for ra in range(nr):
                T = np.zeros((NZ, NT, NR))
                T[np.ix_(zb == za, sec == 0, rb == ra)] = 1.0
                st = dict(T=T.ravel(), s=np.zeros(T.size), Tj=0.0)
                _, at, amean, _, _, _ = PL.run_segment(F, os.path.join(workdir, "tr"), t0, t0 + tau, feed_rate=0.0, mult=0.0,
                                                       mccp=0.0, Tin=0.0, state=st, ts_dt=tau, agg_dt=tau, probes=[(0.25, 0.5, 0)],
                                                       uw=0.0, dt=dt)
                m = amean[-1] * Vagg                                  # tracer mass per aggregate bin (NZ, NR, 12)
                mb = np.zeros((nz, nr, 12))
                for k in range(NZ):
                    for i in range(NR): mb[zb[k], rb[i]] += m[k, i]
                R[:, :, :, za, ra] += mb / Vb[za, ra, 0] / phases
    np.savez_compressed(path, R=R, tau=tau, Vb=Vb, phases=phases)
    return dict(R=R, tau=tau, Vb=Vb, phases=phases)


def coarse_transport(M, flow_key, lag=None):
    """zone-to-zone transfer matrix over one lag time for the zoning of model M: Pm[b, a] = fraction of the content of
    zone a found in zone b after the lag time (columns sum to 1)."""
    d = tracer_response(flow_key, lag=lag); R = d["R"]; nz, nr = R.shape[0], R.shape[1]
    F = M["flow"]; g = M["g"]; re_, ze_, groups = ZONINGS[M["zoning"]]
    zc = [(FINE_Z[a] + FINE_Z[a + 1]) / 2 for a in range(nz)]; rc = [(FINE_R[a] + FINE_R[a + 1]) / 2 for a in range(nr)]
    zbin = [int(np.searchsorted(ze_[1:-1], z)) for z in zc]; rbin = [int(np.searchsorted(re_[1:-1], r)) for r in rc]
    grp = np.zeros(12, int)
    for q, gs in enumerate(groups):
        for s in gs: grp[s] = q
    nR, nZ, nG = len(re_) - 1, len(ze_) - 1, len(groups)
    zone = lambda z, r, s: (zbin[z] * nR + rbin[r]) * nG + grp[s]
    n = M["n"]; Vb = d["Vb"]; mass = np.zeros((n, n)); Vz = np.zeros(n)
    for za in range(nz):
        for ra in range(nr):
            for sa in range(12):                                     # source fine bin in sector sa: rotate the response
                a = zone(za, ra, sa); Vz[a] += Vb[za, ra, sa]
                resp = np.roll(R[:, :, :, za, ra], sa, axis=2) * Vb[za, ra, sa]
                for zbb in range(nz):
                    for rbb in range(nr):
                        for sb in range(12): mass[zone(zbb, rbb, sb), a] += resp[zbb, rbb, sb]
    Pm = mass / Vz[None, :]
    return Pm, float(d["tau"])


# ---------------------------------------------------------------- response-aligned zoning (chosen on development runs)
BAND_FRACS = (0.02, 0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 1.0)     # cumulative volume fractions, hottest first
DEV_RUN = {"v100_40rpm_50cP": "D1", "v100_40rpm_200cP": "D3", "v100_20rpm_200cP": "D2"}


def response_field(flow_key, dev=None):
    """lab-frame, azimuthally averaged temperature excess over the volume mean during the feed of the development run
    made on this flow field (time mean from 300 s to the end of the feed): where heat collects in this flow."""
    import json, os
    dev = dev or DEV_RUN[flow_key]
    d = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "truth", dev + ".npz"))
    spec = json.loads(str(d["spec"])); F = PL.load_flow(flow_key); Vagg = agg_volumes(F)
    at = d["at"]; am = d["amean"].astype(float); sel = (at >= 300) & (at <= spec["tf"])
    ring = am[sel].mean(axis=3)                                       # (nt, NZ, NR)
    vring = Vagg.sum(axis=2)
    vmean = (ring * vring).sum(axis=(1, 2)) / vring.sum()
    return (ring - vmean[:, None, None]).mean(axis=0), vring


def band_zoning(flow_key, fracs=BAND_FRACS, ng=4, dev=None):
    """bands of the response field by volume quantile (hottest first) x ng lab sectors (centred on the feed)."""
    e, vring = response_field(flow_key, dev)
    order = np.argsort(-e.ravel()); cv = np.cumsum(vring.ravel()[order]) / vring.sum()
    band = np.zeros(e.size, int); band[order] = np.searchsorted(np.array(fracs) - 1e-12, cv)
    band = np.minimum(band, len(fracs) - 1).reshape(e.shape)
    groups = {1: (tuple(range(12)),), 4: ((11, 0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))}[ng]
    grp = np.zeros(12, int)
    for q, gs in enumerate(groups):
        for s in gs: grp[s] = q
    zid = band[:, :, None] * ng + grp[None, None, :]
    info = [(b, 0, q) for b in range(len(fracs)) for q in range(ng)]  # (band, -, sector)
    return zid, band, info, e


def build_band(flow_key, fracs=BAND_FRACS, ng=4, lag=None, dev=None, phases=3):
    """compartment model on response-aligned zones, transport from tracer runs (one band at a time, sector 0,
    rotated to the other sectors; averaged over anchor phases)."""
    import os
    F = PL.load_flow(flow_key); g = F["g"]; zid, band, info, e = band_zoning(flow_key, fracs, ng, dev)
    nb = len(fracs); n = nb * ng; Vagg = agg_volumes(F)
    V = np.bincount(zid.ravel(), Vagg.ravel(), n)
    Aw = F["Aw"].sum(axis=1) / 12.0                                    # cooled area per (k, i) and sector
    UAw = np.bincount(zid.ravel(), np.repeat(Aw[:, :, None], 12, axis=2).ravel(), n)
    lag = lag or LAG; tau = lag_time(F, lag)
    tag = f"{flow_key}_B{len(fracs)}x{ng}_{dev or DEV_RUN[flow_key]}_R{lag:g}"
    path = os.path.join(PL.FLOWS, tag + ".npz")
    if os.path.exists(path): Rb = np.load(path)["Rb"]
    else:
        NZ, NT, NR = F["NZ"], F["NT"], F["NR"]; P = np.pi / F["omega"]; dt = PL.stable_dt(F)
        nst = max(1, int(np.ceil(tau / dt))); dt = tau / nst; Rb = np.zeros((nb, NZ, NR, 12))
        for ph in range(phases):
            t0 = ph * P / phases
            sec = (((F["thc"] + F["omega"] * t0) % (2 * np.pi)) // (np.pi / 6)).astype(int) % 12
            for b in range(nb):
                T = np.zeros((NZ, NT, NR)); m0 = (band == b)                      # (NZ, NR)
                T[:, sec == 0, :] = m0[:, None, :]
                st = dict(T=T.ravel(), s=np.zeros(T.size), Tj=0.0)
                _, at, amean, _, _, _ = PL.run_segment(F, "/tmp/trb", t0, t0 + tau, feed_rate=0.0, mult=0.0, mccp=0.0, Tin=0.0,
                                                       state=st, ts_dt=tau, agg_dt=tau, probes=[(0.25, 0.5, 0)], uw=0.0, dt=dt)
                Rb[b] += amean[-1] * Vagg / (Vagg[:, :, 0] * m0).sum() / phases    # mass fraction per bin
        np.savez_compressed(path, Rb=Rb, tau=tau)
    Pm = np.zeros((n, n))
    for b in range(nb):
        for q in range(ng):
            secs = [s for s in range(12) if zid[0, 0, s] % ng == q]; a_ = b * ng + q
            for s in secs: Pm[:, a_] += np.bincount(zid.ravel(), np.roll(Rb[b], s, axis=2).ravel(), n) / len(secs)
    fz = np.zeros(n)                                                               # feed zone fraction by volume
    for k in range(F["NZ"]):
        for i in range(F["NR"]):
            if abs(F["rc"][i] - 0.30 * g["T"]) <= 0.05 * g["T"] and F["zc"][k] >= g["H"] - 0.10 * g["T"]:
                fz[zid[k, i, 0]] += Vagg[k, i, 0]
    fz /= fz.sum()
    Mj, mccp = PL.jacket(F["vessel"])
    M = dict(key=flow_key, zoning=f"band{nb}x{ng}", n=n, V=V, UAw=UAw, U=PL.U_of(F), fz=fz, zid=zid, info=info, band=band,
             response=e, Mj=Mj, mccp=mccp, rho=PL.RHO, cp=PL.CP, dH=PL.DH, vessel=F["vessel"], g=g, rpm=F["rpm"], flow=F,
             transport="tracer", Ptr=Pm, tau_lag=tau, L=np.zeros((n, n)), imbalance=float(np.abs(Pm.sum(axis=0) - 1).max()))
    M["At"] = Pm * (1.0 / V)[:, None] * V[None, :]
    return M


def overlap(zid_to, n_to, zid_from, n_from, Vagg):
    """W[a, b] = share of zone a (target zoning) that lies in zone b (source zoning), by volume: T_to = W @ T_from."""
    W = np.zeros((n_to, n_from)); np.add.at(W, (zid_to.ravel(), zid_from.ravel()), Vagg.ravel())
    return W / W.sum(axis=1, keepdims=True)


def build_native(flow_key, exchange="net", ng=1, step=2.0, cr=1, cz=1):
    """axisymmetric (ng=1) lab-frame model on every native r, z ring of the CFD grid, built with the face-flux rule;
    transport over one step is expm(L * step)."""
    F = PL.load_flow(flow_key); g = F["g"]
    rf = np.r_[0.0, 0.5 * (F["rc"][1:] + F["rc"][:-1]), g["R"]] / g["T"]
    zf = np.r_[0.0, 0.5 * (F["zc"][1:] + F["zc"][:-1]), g["H"]] / g["H"]
    rf = np.r_[rf[:-1][::cr], rf[-1]]; zf = np.r_[zf[:-1][::cz], zf[-1]]
    groups = {1: (tuple(range(12)),), 4: ((11, 0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))}[ng]
    key = f"native_{flow_key}_{ng}_{cr}_{cz}"
    ZONINGS[key] = (tuple(rf), tuple(zf), groups)
    M = build(flow_key, key, exchange=exchange, transport="flux")
    M["At"] = expm(M["L"] * step); M["tau_lag"] = step; M["L"] = np.zeros_like(M["L"]); M["zoning"] = f"ring{cr}x{cz}"
    return M
