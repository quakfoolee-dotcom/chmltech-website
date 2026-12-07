"""Post-processing for the valve cases (OpenFOAM function objects fail in this v1912 build, so everything is done here).

For a case and time: flow through the outlet, section-averaged and wall pressure along the pipe, the pressures at the
IEC 60534-2-3 taps (2 D upstream of the restriction, 6 D downstream of it) and at the ISO 5167-2 taps, the minimum
pressure in the flow (with and without the turbulent pressure allowance 0.39 rho k of Singhal et al. 2002) and where it
is, and for cavitating runs the vapour volume and the vapour fraction field.
"""
import json, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import foamio as F, valve as Vv

_MESH = {}


def latest(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"[\d.eE+-]+", d) and d != "0" and os.path.isdir(os.path.join(case, d))]
    return max(ts, key=float) if ts else None


def mesh(case):
    if case not in _MESH:
        m = F.Mesh(case)
        m.x = m.C[:, 0]; m.r = np.hypot(m.C[:, 1], m.C[:, 2])
        xr = np.round(m.x, 9); m.cols, m.col_of = np.unique(xr, return_inverse=True)
        w = m.boundary["walls"]; wf = np.arange(w["startFace"], w["startFace"] + w["nFaces"])
        m.wall_faces = wf; m.wall_cells = m.owner[wf]
        m.wall_r = np.hypot(m.Cf[wf, 1], m.Cf[wf, 2]) / np.cos(np.radians(2.5)); m.wall_x = m.Cf[wf, 0]
        m.wall_nx = m.Sf[wf, 0] / m.magSf[wf]
        _MESH[case] = m
    return _MESH[case]


def section(m, f, x):
    """Volume-weighted (area-weighted in the axisymmetric section) mean of cell field f over the column nearest x."""
    c = int(np.argmin(abs(m.cols - x))); sel = m.col_of == c
    return float(np.sum(f[sel] * m.V[sel]) / np.sum(m.V[sel]))


def pipe_wall(m, f, x):
    """f in the cell next to the pipe wall (r = R) at the column nearest x."""
    sel = (abs(m.wall_r - Vv.R) < 1e-7) & (abs(m.wall_nx) < 0.5)
    xs, cells = m.wall_x[sel], m.wall_cells[sel]
    return float(f[cells[np.argmin(abs(xs - x))]])


def flow(case, time, meta):
    m = mesh(case)
    U, Ub = F.read_field(case, time, "U", m)
    cav = meta["solver"] == "cav"
    if cav:
        p, _ = F.read_field(case, time, "p_rgh", m)              # absolute static pressure, Pa (g = 0)
        a, _ = F.read_field(case, time, "alpha.water", m)
        k, _ = F.read_field(case, time, "k", m)
        rho = a * Vv.RHO + (1 - a) * meta["rho_v"]
        pk = p                                               # already Pa
        kk = k
    else:
        p, _ = F.read_field(case, time, "p", m); k, _ = F.read_field(case, time, "k", m)
        rho = np.full(m.ncells, Vv.RHO); pk = p * Vv.RHO; kk = k
    of = m.patch("outlet"); inf = m.patch("inlet")
    phi_out = float(np.sum(np.einsum("ij,ij->i", Ub["outlet"], m.Sf[of]))) if "outlet" in Ub else float("nan")
    wedge = np.pi / (np.sin(np.radians(2.5)) * np.cos(np.radians(2.5)))   # full circle over the 5 degree wedge (flat-faced)
    Uin = Ub.get("inlet")
    q_in = float(-np.sum(np.einsum("ij,ij->i", Uin, m.Sf[inf]))) * wedge if Uin is not None else float("nan")
    q_out = phi_out * wedge
    x_in, x_out = meta["valve_in"], meta["valve_out"]
    D = Vv.D
    r = dict(time=float(time), q_in=q_in, q_out=q_out)
    r["p1"] = section(m, pk, x_in - 2 * D); r["p2"] = section(m, pk, x_out + 6 * D)
    r["p1_wall"] = pipe_wall(m, pk, x_in - 2 * D); r["p2_wall"] = pipe_wall(m, pk, x_out + 6 * D)
    r["dp"] = r["p1"] - r["p2"]
    i = int(np.argmin(pk)); r["p_min"] = float(pk[i]); r["x_min"] = float(m.x[i]); r["r_min"] = float(m.r[i])
    pt = pk - 0.39 * rho * kk
    j = int(np.argmin(pt)); r["p_min_turb"] = float(pt[j]); r["x_min_turb"] = float(m.x[j]); r["r_min_turb"] = float(m.r[j])
    # section-averaged pressure profile and wall pressure along the pipe
    sec = np.array([np.sum(pk[m.col_of == c] * m.V[m.col_of == c]) / np.sum(m.V[m.col_of == c]) for c in range(len(m.cols))])
    r["profile"] = dict(x=[round(float(v), 6) for v in m.cols], p_sec=[round(float(v), 3) for v in sec])
    sel = (abs(m.wall_r - Vv.R) < 1e-7) & (abs(m.wall_nx) < 0.5)
    o = np.argsort(m.wall_x[sel])
    r["profile"].update(x_wall=[round(float(v), 6) for v in m.wall_x[sel][o]],
                        p_wall=[round(float(v), 3) for v in pk[m.wall_cells[sel][o]]])
    if meta["kind"] == "orifice":
        e = Vv.E_PLATE
        r["p_corner_up"] = pipe_wall(m, pk, -1e-5); r["p_corner_dn"] = pipe_wall(m, pk, e + 1e-5)
        r["p_D"] = pipe_wall(m, pk, -D); r["p_D2"] = pipe_wall(m, pk, 0.5 * D)
        dn = m.cols > e
        r["p_vc_sec"] = float(sec[dn].min()); r["x_vc_sec"] = float(m.cols[dn][np.argmin(sec[dn])])
    if cav:
        vap = (1 - a) * m.V * wedge
        r["vapour_volume_mm3"] = float(vap.sum() * 1e9)
        r["alpha_min"] = float(a.min())
    return r


def main(case, time=None):
    meta = json.load(open(os.path.join(case, "case.json")))
    t = time or latest(case)
    return flow(case, t, meta)


if __name__ == "__main__":
    r = main(sys.argv[1]); r.pop("profile"); print(json.dumps(r, indent=1))
