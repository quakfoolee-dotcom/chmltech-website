"""Flow and heat transfer results of one jacket case (Chmltech Online Journal, Vol. 106, Issue 26).

Usage: python3 post.py cases/<name> [time]
Friction factor from the axial pressure gradient of the recycled (fully developed) flow, wall shear and y+ from the
wall-adjacent cells (first cell inside the viscous sublayer, y+ < 1, so tau_w = mu u_P / d), the heat transfer
coefficient from thermal.py (periodic fully developed temperature, heated walls at constant temperature) and the mean
heat flux on the heated wall. Writes post.json in the case and prints it.
"""
import json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import foamio as F, thermal as TH, jacket as J


def latest(case):
    ts = [d for d in os.listdir(case) if d.replace(".", "", 1).isdigit() and d != "0"]
    return max(ts, key=float) if ts else None


def flow(case, time, meta, mesh=None):
    mesh = mesh or F.Mesh(case)
    U, _ = F.read_field(case, time, "U", mesh)
    logs = sorted(f for f in os.listdir(case) if f.startswith("log.seg"))
    g = re.findall(r"pressure gradient = ([-\d.eE+]+)", open(os.path.join(case, logs[-1])).read()) if logs else []
    dpdz = float(g[-1]) if g else float("nan")                 # kinematic; the meanVelocityForce driving gradient
    ub = meta["ub"]; dh = meta["dh"]
    fi = mesh.patch("inlet")
    walls = {}
    for pname in meta["heated"] + meta["adiabatic"]:
        fw = mesh.patch(pname); Pw = mesh.owner[fw]
        nhat = mesh.Sf[fw] / mesh.magSf[fw, None]
        d = np.abs(np.einsum("ij,ij->i", mesh.Cf[fw] - mesh.C[Pw], nhat))
        ut = U[Pw] - np.einsum("ij,ij->i", U[Pw], nhat)[:, None] * nhat
        tau = J.NU * np.linalg.norm(ut, axis=1) / d               # kinematic wall shear
        utau = np.sqrt(tau)
        yp = d * utau / J.NU
        a = mesh.magSf[fw]
        walls[pname] = dict(area=float(a.sum()), tau_mean=float((tau * a).sum() / a.sum()),
                            yplus_max=float(yp.max()), yplus_mean=float((yp * a).sum() / a.sum()),
                            yplus_p95=float(np.percentile(yp, 95)))
    # friction factor from the wall shear (all walls, area-weighted) and the force balance against the driving gradient
    area_flow = float(mesh.magSf[fi].sum())
    wall_area = sum(w_["area"] for w_ in walls.values())
    tau_all = sum(w_["tau_mean"] * w_["area"] for w_ in walls.values()) / wall_area
    perim_all = wall_area / meta["L"]
    f = 8 * tau_all / ub ** 2 * (perim_all * dh / (4 * area_flow))   # = 2 Dh (tau P / A) / U^2, exact for any shape
    balance = (tau_all * perim_all) / (dpdz * area_flow) - 1
    q_out = float(TH.read_surface(case, time, "phi", mesh)[1]["outlet"].sum())
    f_dp = 2 * dh * dpdz / ub ** 2                                    # from the driving pressure gradient
    return dict(dpdz=dpdz, dp_per_m_Pa=dpdz * J.RHO, f=f, f_dp=f_dp, walls=walls, force_balance=balance, Q=q_out,
                ub_check=q_out / area_flow, area_flow=float(area_flow))


def heat(case, time, meta, mesh_reuse=None):
    cyc = [tuple(c) for c in meta.get("cyclic_pairs", [])]
    r = TH.solve(case, time, J.NU, J.PR, J.PRT, meta["heated"], cyclic_pairs=cyc)
    h = J.RHO * J.CPW * r["h_over_rhocp"]
    nu_dh = h * meta["dh"] / J.KW
    # distribution of the local coefficient on the heated wall (local flux over the outlet-section bulk theta)
    qloc = np.concatenate([v for v in r["q_wall"].values()])
    aloc = np.concatenate([r["mesh"].magSf[wi[0]] for wi in r["wall_info"].values()])
    hloc = J.RHO * J.CPW * qloc / r["theta_bulk_outlet"]
    return dict(lam=r["lam"], h=h, Nu_dh=nu_dh, iterations=r["iterations"], residual=r["residual"],
                h_local_min=float(hloc.min()), h_local_max=float(hloc.max()),
                h_local_areamean=float((hloc * aloc).sum() / aloc.sum()), period=r["period"], ncells=r["ncells"],
                heated_perimeter=r["perimeter"]), r


def main(case, time=None):
    meta = json.load(open(os.path.join(case, "case.json")))
    time = time or latest(case)
    fl = flow(case, time, meta)
    ht, _ = heat(case, time, meta)
    res = dict(case=os.path.basename(case), time=float(time), family=meta["family"], level=meta["level"],
               model=meta["model"], Re=J.RHO * meta["ub"] * meta["dh"] / J.MU, ub=meta["ub"], dh=meta["dh"], **fl, **ht)
    json.dump(res, open(os.path.join(case, "post.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    r = main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps({k: v for k, v in r.items() if k != "walls"}, indent=1)); print(json.dumps(r["walls"], indent=1))
