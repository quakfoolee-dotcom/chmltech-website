"""Collect every number the paper quotes into results.json: the main runs (medium mesh, k-epsilon), the mesh study
(pitched blade turbine, three meshes, GCI after Celik et al. 2008), the second turbulence model, the comparison with
published values and with the agitator post, power at 84 rpm and at equal power, and blend times.
Usage: python3 summarise.py"""
import json, math, os, re
import reactor as R
import post

HERE = R.HERE
CASES = os.path.join(HERE, "cases")
# Published values used for comparison (the paper cites each; see REFS in paper_v106_i24.py)
REF = {
    "rushton": dict(Np=5.0, Np_src="hemrajani", Nq=0.72, Nq_src="post"),
    "pbt": dict(Np=1.29, Np_src="fort", Nq=0.79, Nq_src="post"),
    "hydrofoil": dict(Np=0.30, Np_src="hemrajani", Nq=0.56, Nq_src="post"),
}
POSTKEY = {"rushton": "Rushton turbine", "pbt": "Pitched blade turbine", "hydrofoil": "Hydrofoil"}


def mesh_info(case):
    t = open(os.path.join(case, "log.checkMesh")).read()
    g = lambda pat: re.search(pat, t)
    return dict(cells=int(g(r"cells:\s+(\d+)").group(1)),
                max_skew=float(g(r"Max skewness = ([0-9.e+-]+)").group(1)),
                skew_faces=int(g(r"(\d+) highly skew faces").group(1)) if g(r"(\d+) highly skew faces") else 0,
                max_nonortho=float(g(r"Mesh non-orthogonality Max: ([0-9.e+-]+)").group(1)),
                severe_nonortho=int(g(r"severely non-orthogonal \(> 70 degrees\) faces: (\d+)").group(1)) if g(r"severely non-orthogonal \(> 70 degrees\) faces: (\d+)") else 0,
                faces=int(g(r"faces:\s+(\d+)").group(1)))


def one(name):
    c = os.path.join(CASES, name)
    if not os.path.exists(os.path.join(c, "monitor.json")): return None
    a = post.analyse(c)
    a["monitor"] = json.load(open(os.path.join(c, "monitor.json")))
    a["mesh"] = mesh_info(c)
    return a


def gci(f1, f2, f3, N1, N2, N3):
    """Celik et al. (2008) procedure; 1 = fine. Returns order, extrapolated value and GCI_fine (fraction)."""
    r21 = (N1 / N2) ** (1 / 3); r32 = (N2 / N3) ** (1 / 3)
    e21, e32 = f2 - f1, f3 - f2
    out = dict(r21=r21, r32=r32, change_fine_medium=e21 / f1 * -1, change_medium_coarse=e32 / f2 * -1)
    if e21 == 0 or e32 / e21 <= 0:
        out.update(monotonic=False, converging=False, p=None, extrapolated=None, gci_fine=None); return out
    if abs(e32) <= abs(e21):   # monotonic but the change grows with refinement: not in the asymptotic range
        out.update(monotonic=True, converging=False, p=None, extrapolated=None, gci_fine=None); return out
    out["converging"] = True
    s = math.copysign(1, e32 / e21); p = 2.0
    for _ in range(200):
        q = math.log((r21 ** p - s) / (r32 ** p - s)); p = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
    ext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    ea = abs((f1 - f2) / f1)
    out.update(monotonic=True, p=p, extrapolated=ext, gci_fine=1.25 * ea / (r21 ** p - 1))
    return out


def main():
    res = dict(reactor=R.summary(), runs={}, second_model={}, mesh_study={}, comparison={}, duty={})
    for imp in ("rushton", "pbt", "hydrofoil"):
        a = one(f"{imp}_medium")
        if a: res["runs"][imp] = a
        b = one(f"{imp}_medium_realizableKE")
        if b: res["second_model"][imp] = b
    runs = [one(f"pbt_{l}") for l in ("coarse", "medium", "fine")]
    if all(runs):
        M = dict(runs=[dict(level=l, cells=r["cells"], Np=r["Np"]["impeller"], Np_walls=r["Np"]["stationary"],
                            Nq=list(r["pumping"].values())[0]["Nq"], eps_ratio=r["dissipation"]["ratio_to_shaft_power"],
                            iterations=r["solver"]["iterations"], cpu_s=r["solver"]["cpu_s"])
                       for l, r in zip(("Coarse", "Medium", "Fine"), runs)])
        f = M["runs"]
        M["gci"] = {q: gci(f[2][q], f[1][q], f[0][q], f[2]["cells"], f[1]["cells"], f[0]["cells"]) for q in ("Np", "Nq", "eps_ratio")}
        res["mesh_study"] = M
    den = R.RHO * R.D ** 5
    for imp, a in res["runs"].items():
        pk = list(a["pumping"].values())
        post_np, post_nq = R.POST_IMP[POSTKEY[imp]]
        C = dict(Np_torque=a["Np"]["impeller"], Np_with_shaft=a["Np"]["impeller_and_shaft"], Np_walls=a["Np"]["stationary"],
                 Np_eps=a["dissipation"]["ratio_to_shaft_power"] * a["Np"]["impeller_and_shaft"],
                 eps_ratio=a["dissipation"]["ratio_to_shaft_power"],
                 Np_ref=REF[imp]["Np"], Np_post=post_np, Nq_cfd=pk[0]["Nq"], Nq_cfd_alt=pk[1]["Nq"], Nq_post=post_nq,
                 Np_vs_ref=a["Np"]["impeller"] / REF[imp]["Np"] - 1, Np_vs_post=a["Np"]["impeller"] / post_np - 1,
                 Nq_vs_post=pk[0]["Nq"] / post_nq - 1, Nq_surface=a["pumping"]["surface"])
        res["comparison"][imp] = C
        npc, nqc = C["Np_torque"], C["Nq_cfd"]
        P84 = npc * R.RHO * R.N ** 3 * R.D ** 5
        n_eq = (R.POST_BASE["p"] * 1000 / (npc * den)) ** (1 / 3)              # speed for the post's 1.84 kW
        blend = lambda n: 5.2 / npc ** (1 / 3) * (R.T / R.D) ** 2 / n
        post_row = next(r for r in R.POST_ROWS if r["name"] == POSTKEY[imp])
        res["duty"][imp] = dict(P84_kW=P84 / 1000, P84_post_kW=post_np * R.RHO * R.N ** 3 * R.D ** 5 / 1000,
                                Q84=nqc * R.N * R.D ** 3, Q84_post=post_nq * R.N * R.D ** 3,
                                rpm_equal_power=n_eq * 60, rpm_equal_power_post=post_row["rpm"],
                                Q_equal_power=nqc * n_eq * R.D ** 3, Q_equal_power_post=post_row["q"],
                                blend84_s=blend(R.N), blend_equal_power_s=blend(n_eq), blend_post_s=post_row["blend"],
                                turnover_equal_power_s=R.V_BATCH / (nqc * n_eq * R.D ** 3))
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
    print("results.json written:", list(res["runs"]), "mesh study" if res["mesh_study"] else "no mesh study",
          list(res["second_model"]))


if __name__ == "__main__":
    main()
