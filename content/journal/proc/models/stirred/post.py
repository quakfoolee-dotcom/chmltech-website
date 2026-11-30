"""Post-processing of one solved case: torque on the impeller (pressure + wall shear) and the reaction torque on the
stationary walls, power and power number, pumping number, volume-integrated dissipation, y+ on the blades, residuals and
convergence monitors from the logs. Usage: python3 post.py cases/<name> [time]  -> prints JSON."""
import glob, gzip, json, math, os, re, sys
import numpy as np
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
import reactor as R
import foamio

ROT = ("impeller", "impeller_slave", "shaft")
STAT = ("outerWall", "bottom", "baffles", "baffles_slave")


def latest(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"\d+(\.\d+)?", d) and d != "0"]
    return max(ts, key=float)


def imp_of(case): return os.path.basename(os.path.normpath(case)).split("_")[0]


def torques(m, U, p, nut, nu=R.NU, rho=R.RHO):
    """z-torque (N m) exerted by the liquid on each wall patch, for the sector; pressure and viscous parts."""
    out = {}
    w = np.array([0.0, 0.0, R.OMEGA])
    for name in ROT + STAT:
        if name not in m.boundary: continue
        f = m.patch(name); c = m.owner[f]
        Sf, Cf = m.Sf[f], m.Cf[f]
        Fp = rho * p[c][:, None] * Sf                                         # Sf points out of the liquid, into the wall
        n = Sf / np.linalg.norm(Sf, axis=1)[:, None]
        Uw = np.cross(w, Cf) if name in ROT else np.zeros_like(Cf)
        dU = U[c] - Uw; dU_t = dU - np.einsum("ij,ij->i", dU, n)[:, None] * n
        yn = np.abs(np.einsum("ij,ij->i", m.C[c] - Cf, n))
        nutw = nut.get(name, np.zeros(len(f)))
        tau = rho * (nu + nutw)[:, None] * dU_t / yn[:, None]                 # shear the liquid exerts on the wall
        Fv = tau * m.magSf[f][:, None]
        tp = np.cross(Cf, Fp)[:, 2].sum(); tv = np.cross(Cf, Fv)[:, 2].sum()
        out[name] = dict(pressure=float(tp), viscous=float(tv), total=float(tp + tv))
    return out


def yplus(m, U, k, names=("impeller", "impeller_slave")):
    """Wall-function y+ from k (Cmu^0.25 k^0.5 y / nu) in the cells next to the blades: median and range."""
    vals = []
    for name in names:
        f = m.patch(name); c = m.owner[f]
        n = m.Sf[f] / m.magSf[f][:, None]
        yn = np.abs(np.einsum("ij,ij->i", m.C[c] - m.Cf[f], n))
        vals.append(0.09 ** 0.25 * np.sqrt(np.maximum(k[c], 0)) * yn / R.NU)
    v = np.concatenate(vals)
    return dict(median=float(np.median(v)), p10=float(np.percentile(v, 10)), p90=float(np.percentile(v, 90)))


def interp(m, U, lo, hi, sector=None):
    """Linear interpolator of U over the cells inside a cylindrical-coordinate box (r, theta deg, z).
    With sector (deg), the cells are also copied rotated by +/- sector (positions and vectors), so points near the
    cyclic faces lie inside the data; any point still outside takes the nearest cell's value (no gaps counted as zero)."""
    r = np.hypot(m.C[:, 0], m.C[:, 1]); z = m.C[:, 2]
    sel = (r >= lo[0]) & (r <= hi[0]) & (z >= lo[2]) & (z <= hi[2])
    C, V = m.C[sel], U[sel]
    if sector:
        Cs, Vs = [C], [V]
        for a in (math.radians(sector), -math.radians(sector)):
            Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
            Cs.append(C @ Rz.T); Vs.append(V @ Rz.T)
        C, V = np.vstack(Cs), np.vstack(Vs)
    lin = LinearNDInterpolator(C, V); near = NearestNDInterpolator(C, V)

    def f(P):
        out = lin(P); bad = np.isnan(out).any(axis=1)
        if bad.any(): out[bad] = near(P[bad])
        f.nan = int(bad.sum())
        return out
    return f


def pumping(m, U, imp):
    """Discharge flow through the impeller's swept boundary (m3/s, whole tank) and Nq = Q / (N D^3)."""
    th_tot = R.SECTOR[imp]; fac = 360.0 / th_tot
    nt = 180
    th = np.radians(np.linspace(0, th_tot, nt, endpoint=False) + th_tot / nt / 2)
    if imp == "rushton":
        g = R.RT; rs = R.D / 2 + 0.005
        res = {}
        for band, key in ((1.0, "blade height"), (1.5, "1.5 x blade height")):
            nz = 40; zs = R.C + g["w"] / 2 * band * np.linspace(-1, 1, nz + 1); zc = 0.5 * (zs[1:] + zs[:-1]); dz = zs[1] - zs[0]
            f = interp(m, U, (rs - 0.06, 0, zc[0] - 0.06), (rs + 0.06, 360, zc[-1] + 0.06), th_tot)
            TT, ZZ = np.meshgrid(th, zc, indexing="ij")
            P = np.stack([rs * np.cos(TT), rs * np.sin(TT), ZZ], -1).reshape(-1, 3)
            V = f(P); ur = V[:, 0] * np.cos(TT.ravel()) + V[:, 1] * np.sin(TT.ravel())
            dA = rs * math.radians(th_tot / nt) * dz
            q_out = np.nansum(np.maximum(ur, 0)) * dA * fac; q_net = np.nansum(ur) * dA * fac
            res[key] = dict(Q_out=float(q_out), Q_net=float(q_net), Nq=float(q_out / (R.N * R.D ** 3)), nan=int(np.isnan(ur).sum()), filled_nearest=f.nan)
        res["surface"] = f"cylinder r = {rs:.3f} m around the blade tips"
        return res
    zlo = R.C - (R.PBT["w"] / 2 * math.sin(math.radians(R.PBT["angle"])) if imp == "pbt" else 0.0)
    if imp == "hydrofoil":
        zlo = min(R.C - (R.HF["c0"] / 2) * math.sin(math.atan(R.HF["pitch"] / (2 * math.pi * R.HF["r0"]))),
                  R.C - (R.HF["c1"] / 2) * math.sin(math.radians(R.HF["tip_angle"])))
    res = {}
    for off, key in ((0.01, "just below the blades"), (0.05, "5 cm lower")):
        zp = zlo - off; nr = 60
        rs = np.linspace(0, R.D / 2, nr + 1); rc = 0.5 * (rs[1:] + rs[:-1]); dr = rs[1] - rs[0]
        rc = rc[rc > R.R_SHAFT]
        f = interp(m, U, (0, 0, zp - 0.06), (R.D / 2 + 0.06, 360, zp + 0.06), th_tot)
        RR, TT = np.meshgrid(rc, th, indexing="ij")
        P = np.stack([RR * np.cos(TT), RR * np.sin(TT), np.full_like(RR, zp)], -1).reshape(-1, 3)
        V = f(P); uz = V[:, 2]
        dA = (RR * math.radians(th_tot / nt) * dr).ravel()
        q_out = np.nansum(np.maximum(-uz, 0) * dA) * fac; q_net = -np.nansum(uz * dA) * fac
        res[key] = dict(z=float(zp), Q_out=float(q_out), Q_net=float(q_net), Nq=float(q_out / (R.N * R.D ** 3)), nan=int(np.isnan(uz).sum()), filled_nearest=f.nan)
    res["surface"] = "horizontal disc of the impeller diameter below the blades"
    return res


def residuals(case):
    """Initial residuals per field from all simpleFoam logs, iteration count, zero-iteration solves, CPU time."""
    txt = ""
    for fn in sorted(glob.glob(os.path.join(case, "log.simpleFoam.*")), key=lambda s: int(s.rsplit(".", 1)[1].replace("gz", "0") if s.endswith(".gz") else s.rsplit(".", 1)[1])):
        txt += (gzip.open(fn, "rt").read() if fn.endswith(".gz") else open(fn).read())
    last = {}; zero = {}
    for fld, ini, nit in re.findall(r"Solving for (\w+), Initial residual = ([-0-9.e+]+), Final residual = [-0-9.e+]+, No Iterations (\d+)", txt):
        last[fld] = float(ini)
        if int(nit) == 0: zero[fld] = zero.get(fld, 0) + 1
    its = re.findall(r"^Time = (\d+)", txt, flags=re.M)
    cpu = 0.0
    for seg in re.split(r"\n(?=/\*-)", txt):
        e = re.findall(r"ExecutionTime = ([0-9.]+) s", seg)
        if e: cpu += float(e[-1])
    return dict(iterations=int(latest(case)), final_initial_residuals=last, zero_iteration_solves=zero, cpu_s=round(cpu, 1))


def analyse(case, time=None):
    imp = imp_of(case); time = time or latest(case)
    m = foamio.Mesh(case)
    U, Ub = foamio.read_field(case, time, "U", m)
    p, _ = foamio.read_field(case, time, "p", m)
    k, _ = foamio.read_field(case, time, "k", m)
    _, nutb = foamio.read_field(case, time, "nut", m)
    fac = 360.0 / R.SECTOR[imp]
    tq = torques(m, U, p, nutb)
    t_imp = sum(tq[n]["total"] for n in ("impeller", "impeller_slave")) * fac
    t_shaft = tq["shaft"]["total"] * fac
    t_stat = sum(tq[n]["total"] for n in STAT if n in tq) * fac
    P_imp = -t_imp * R.OMEGA; P_all = -(t_imp + t_shaft) * R.OMEGA; P_stat = t_stat * R.OMEGA
    den = R.RHO * R.N ** 3 * R.D ** 5
    out = dict(case=os.path.basename(case), impeller=imp, time=float(time), cells=int(m.ncells),
               cells_whole_tank=int(m.ncells * fac), sector_deg=R.SECTOR[imp], volume=float(m.V.sum() * fac),
               torque=dict(impeller=t_imp, shaft=t_shaft, stationary=t_stat,
                           impeller_pressure_share=float(sum(tq[n]["pressure"] for n in ("impeller", "impeller_slave")) * fac / t_imp)),
               power_W=dict(impeller=P_imp, impeller_and_shaft=P_all, from_stationary_walls=P_stat),
               Np=dict(impeller=P_imp / den, impeller_and_shaft=P_all / den, stationary=P_stat / den),
               torque_balance=float((t_imp + t_shaft + t_stat) / -(t_imp + t_shaft)))
    for fld in ("epsilon", "omega"):
        if os.path.exists(os.path.join(case, str(time), fld)) and fld == "epsilon":
            e, _ = foamio.read_field(case, time, "epsilon", m)
            Pe = float(R.RHO * (e * m.V).sum() * fac)
            zone = np.hypot(m.C[:, 0], m.C[:, 1]) <= R.MRF_R
            zone &= (m.C[:, 2] >= R.MRF_Z[0]) & (m.C[:, 2] <= R.MRF_Z[1])
            out["dissipation"] = dict(total_W=Pe, ratio_to_shaft_power=Pe / P_all,
                                      impeller_zone_share=float((e * m.V)[zone].sum() / (e * m.V).sum()),
                                      zone_volume_share=float(m.V[zone].sum() / m.V.sum()))
    out["pumping"] = pumping(m, U, imp)
    out["yplus_blades"] = yplus(m, U, k)
    out["kinetic"] = dict(mean_k=float((k * m.V).sum() / m.V.sum()), mean_speed=float((np.linalg.norm(U, axis=1) * m.V).sum() / m.V.sum()))
    out["solver"] = residuals(case)
    return out


if __name__ == "__main__":
    print(json.dumps(analyse(os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None), indent=1))
