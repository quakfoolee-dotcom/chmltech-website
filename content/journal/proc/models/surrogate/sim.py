"""One CFD case of the surrogate dataset (Chmltech Online Journal, Vol. 106, Issue 25).

Reuses the Issue 24 stirred-reactor model (../stirred/) unchanged: the same reactor R-101, the same case generator, mesher,
solver settings, stopping test and post-processing, at the coarse mesh level. Only the impeller geometry changes:
blade angle (deg from horizontal), D/T and C/T of a four-blade pitched blade turbine (blade width D/5, down-pumping),
with everything that Issue 24 ties to D and C (MRF zone, refinement zone, blade proportions) moved with them. The
background mesh keeps the Issue 24 coarse cell size: the cell counts below and above the impeller block boundary are
scaled with the block heights, so a change in clearance does not change the resolution.

Usage: python3 sim.py <case_id>          (case ids and parameters from design.json; writes cases/<id>/result.json)
"""
import json, math, os, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
STIRRED = os.path.join(HERE, "stirred") if os.path.isdir(os.path.join(HERE, "stirred")) else os.path.normpath(os.path.join(HERE, "..", "stirred"))   # model zip: ./stirred
sys.path.insert(0, STIRRED)
import reactor as R          # noqa: E402  (the Issue 24 module; patched per case below, never written back)
import case as CASE          # noqa: E402
import mesh as MESH          # noqa: E402
import run as RUN            # noqa: E402
import post as POST          # noqa: E402
import export as EXPORT      # noqa: E402

BASE = dict(T=R.T, H=R.H, D=R.D, C=R.C, angle=R.PBT["angle"], r0=R.PBT["r0"])
L0 = dict(CASE.LEVELS["coarse"])                 # Issue 24 coarse level
Z1_0 = BASE["C"] - 0.15                          # Issue 24 block boundary below the impeller
MAX_IT = 5000                                    # a case not settled by then is rejected


def configure(angle, d_t, c_t):
    """Point the Issue 24 module at one geometry (pitched blade turbine, four blades, width D/5)."""
    D = d_t * R.T; C = c_t * R.T
    R.D = D; R.C = C
    R.PBT = dict(nb=4, angle=float(angle), w=D / 5, r0=0.09, r1=D / 2)
    R.MRF_R = 0.5 * (D / 2 + (R.R - R.B))
    R.MRF_Z = (C - 0.26, C + 0.26)
    R.RE = R.RHO * R.N * D ** 2 / R.MU
    z1 = C - 0.15
    L = dict(L0)
    L["nz1"] = max(4, round(L0["nz1"] * z1 / Z1_0))
    L["nz2"] = max(8, round(L0["nz2"] * (R.H - z1) / (R.H - Z1_0)))
    CASE.LEVELS["coarse"] = L
    RUN.MAX_IT = MAX_IT
    return dict(D=D, C=C, Re=R.RE, nz1=L["nz1"], nz2=L["nz2"])


def make_case(cid):
    """Issue 24 case.make, written into this folder under the case id (the id starts with 'pbt_' so post.py treats it
    as a pitched blade turbine)."""
    case = os.path.join(HERE, "cases", cid)
    if os.path.exists(case): shutil.rmtree(case)
    os.makedirs(os.path.join(case, "constant", "triSurface"))
    G = CASE.G
    G.write_stl(G.SURF["pbt"](), os.path.join(case, "constant", "triSurface", "impeller.stl"), "impeller")
    CASE.w(os.path.join(case, "system", "blockMeshDict"), CASE.block_mesh("pbt", CASE.LEVELS["coarse"]))
    CASE.w(os.path.join(case, "system", "snappyHexMeshDict"), CASE.snappy("pbt", CASE.LEVELS["coarse"]))
    CASE.common(case, "pbt", "kEpsilon")
    open(os.path.join(case, "case.foam"), "w").close()
    return case


def plane(case):
    """Solved velocity on the vertical plane midway between baffles, a fixed (r, z) grid in tank coordinates,
    as fractions of the tip speed (for the field surrogate)."""
    import numpy as np
    m = POST.foamio.Mesh(case); t = POST.latest(case)
    U, _ = POST.foamio.read_field(case, t, "U", m); k, _ = POST.foamio.read_field(case, t, "k", m)
    EXPORT.SEC = R.SECTOR["pbt"]
    f = EXPORT.sampler(m, U, k)
    nr, nz = 32, 32
    rs = np.linspace(R.R_SHAFT + 0.01, R.R - 0.01, nr); zs = np.linspace(0.01, R.H - 0.01, nz)
    RR, ZZ = np.meshgrid(rs, zs, indexing="ij")
    ur, ut, uz, _ = f(RR, np.full_like(RR, math.radians(R.BAFFLES["pbt"][0] + 45.0)), ZZ)
    tip = math.pi * R.D * R.N
    return dict(r=rs.tolist(), z=zs.tolist(), tip_speed=tip,
                ur=np.round(ur / tip, 5).tolist(), uz=np.round(uz / tip, 5).tolist(), ut=np.round(ut / tip, 5).tolist())


def main(cid):
    design = json.load(open(os.path.join(HERE, "design.json")))
    p = {c["id"]: c for c in design["cases"]}[cid]
    info = configure(p["angle"], p["d_t"], p["c_t"])
    case = os.path.join(HERE, "cases", cid)
    out = os.path.join(case, "result.json")
    if os.path.exists(out): print(cid, "already done"); return
    t0 = time.time()
    if not os.path.exists(os.path.join(case, "0")):
        make_case(cid)
        cells, ok = MESH.run(case, "pbt")
        json.dump(dict(cells=cells, checkMesh_ok=ok, **info), open(os.path.join(case, "mesh.json"), "w"))
    while True:
        done = RUN.main(case, 3600)
        if done: break
    mon = json.load(open(os.path.join(case, "monitor.json")))
    settled = RUN.converged(mon)
    a = POST.analyse(case)
    pk = a["pumping"]["just below the blades"]
    res = dict(id=cid, set=p["set"], angle=p["angle"], d_t=p["d_t"], c_t=p["c_t"], **info,
               settled=bool(settled), iterations=a["solver"]["iterations"], cpu_s=a["solver"]["cpu_s"],
               zero_iteration_solves=a["solver"]["zero_iteration_solves"],
               final_residuals=a["solver"]["final_initial_residuals"],
               cells=a["cells"], Np=a["Np"]["impeller"], Np_stat=a["Np"]["stationary"], Np_shaft=a["Np"]["impeller_and_shaft"],
               torque_balance=a["torque_balance"], Nq=pk["Nq"], Nq_5cm=a["pumping"]["5 cm lower"]["Nq"],
               eps_ratio=a["dissipation"]["ratio_to_shaft_power"], yplus_median=a["yplus_blades"]["median"],
               power_W=a["power_W"]["impeller"], monitor=mon[-4:], wall_s=round(time.time() - t0, 1))
    res["plane"] = plane(case)
    json.dump(res, open(out, "w"))
    # keep the case light: drop the mesh and solution, keep dictionaries, logs (gzipped) and results
    import gzip, glob
    for d in os.listdir(case):
        if d.isdigit() and d != "0": shutil.rmtree(os.path.join(case, d))
    for fn in glob.glob(os.path.join(case, "log.*")):
        with open(fn, "rb") as fi, gzip.open(fn + ".gz", "wb") as fo: fo.write(fi.read())
        os.remove(fn)
    shutil.rmtree(os.path.join(case, "constant", "polyMesh"), ignore_errors=True)
    shutil.rmtree(os.path.join(case, "0"), ignore_errors=True)
    print(cid, "Np %.4f Nq %.4f settled %s it %d cpu %.0f s" % (res["Np"], res["Nq"], settled, res["iterations"], res["cpu_s"]), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
