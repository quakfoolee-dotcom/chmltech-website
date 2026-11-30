"""Write RESULTS.md: every number the paper quotes, with its value and where it comes from.
The paper source (content/journal/proc/paper_v106_i24.py) fills its text from results.json through named placeholders;
this lists each placeholder, its value and the results.json path or formula behind it."""
import importlib.util, json, os
import reactor as R

HERE = R.HERE
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i24.py"))
SRC = {  # placeholder prefix or name -> where it comes from
    "T": "reactor.T (from sizing_agitator_article.T_D)", "D": "reactor.D (sizing_agitator_article.D_I)", "C": "reactor.C = T/3",
    "B": "reactor.B = T/12, mm", "DT": "D/T", "Re": "rho N D^2 / mu (millions)", "tip": "pi D N", "mrf_r": "reactor.MRF_R",
    "shaft": "2 x reactor.R_SHAFT, mm", "hf_tip": "reactor.HF tip_angle", "hf_pitch": "reactor.HF pitch",
    "post_p": "agitator post BASE power (kW)", "post_blend": "agitator post BASE blend time (s)",
    "_cells": "runs.<imp>.cells (sector)", "_cells_tank": "runs.<imp>.cells_whole_tank", "_it": "runs.<imp>.solver.iterations",
    "_cpu": "runs.<imp>.solver.cpu_s / 60", "_np": "comparison.<imp>.Np_torque", "_npw": "comparison.<imp>.Np_walls",
    "_npe": "comparison.<imp>.Np_eps = eps_ratio x Np (impeller and shaft)", "_eps": "comparison.<imp>.eps_ratio",
    "_bal": "|runs.<imp>.torque_balance|", "_ppress": "runs.<imp>.torque.impeller_pressure_share",
    "_npref": "summarise.REF (published value; cited in the paper)", "_nppost": "agitator post IMP", "_vsref": "comparison.<imp>.Np_vs_ref",
    "_vsref_abs": "|comparison.<imp>.Np_vs_ref|", "_vspost": "comparison.<imp>.Np_vs_post", "_nq": "comparison.<imp>.Nq_cfd",
    "_nqalt": "comparison.<imp>.Nq_cfd_alt", "_nqpost": "agitator post IMP", "_nqvs": "comparison.<imp>.Nq_vs_post",
    "_yp": "runs.<imp>.yplus_blades.median", "_yp10": "yplus p10", "_yp90": "yplus p90", "_skew": "runs.<imp>.mesh.skew_faces",
    "_skmax": "runs.<imp>.mesh.max_skew", "_faces": "runs.<imp>.mesh.faces", "_zone": "dissipation.impeller_zone_share",
    "_zonev": "dissipation.zone_volume_share", "_p84": "duty.<imp>.P84_kW", "_p84post": "duty.<imp>.P84_post_kW",
    "_rpm": "duty.<imp>.rpm_equal_power", "_rpmpost": "duty.<imp>.rpm_equal_power_post", "_q": "duty.<imp>.Q_equal_power",
    "_qpost": "duty.<imp>.Q_equal_power_post", "_bl": "duty.<imp>.blend_equal_power_s (Eq. 4)", "_bl84": "duty.<imp>.blend84_s",
    "_blpost": "duty.<imp>.blend_post_s", "_turn": "duty.<imp>.turnover_equal_power_s", "_res": "max final initial residual",
    "ms_": "mesh_study (runs, gci per Celik et al. 2008)", "_rk_": "second_model.<imp> (realizable k-epsilon)",
    "eps_lo": "min eps_ratio over impellers", "eps_hi": "max eps_ratio", "motor": "smallest standard motor >= P84(pbt)/0.85 x 1.2",
}


def where(k):
    if k in SRC: return SRC[k]
    for pre in ("ms_",):
        if k.startswith(pre): return SRC[pre]
    if "_rk_" in k: return SRC["_rk_"].replace("<imp>", {"rus": "rushton", "pbt": "pbt", "hyd": "hydrofoil"}[k[:3]])
    for suf in sorted((s for s in SRC if s.startswith("_")), key=len, reverse=True):
        if k.endswith(suf) and k[:3] in ("rus", "pbt", "hyd"):
            return SRC[suf].replace("<imp>", {"rus": "rushton", "pbt": "pbt", "hyd": "hydrofoil"}[k[:3]])
    return "results.json"


def main():
    sp = importlib.util.spec_from_file_location("p24", PAPER); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    import re
    used = sorted(set(re.findall(r"<<(\w+)>>", m.BODY_T + m.ABSTRACT_T)))
    res = json.load(open(os.path.join(HERE, "results.json")))
    L = ["# Results traced: CFD of a Stirred Reactor (Chmltech Online Journal, Vol. 106, Issue 24)", "",
         "Every number in the paper's text is filled from `results.json` (written by `summarise.py` from the solved cases) "
         "through named placeholders in `content/journal/proc/paper_v106_i24.py`. This table lists each one.", "",
         "| Placeholder | Value in the paper | Source |", "|---|---|---|"]
    for k in used: L.append(f"| `{k}` | {m.V[k]} | {where(k)} |")
    L += ["", "## Runs", "", "| Case | Cells (sector) | Iterations | CPU (s) | Np impeller | Np walls | Nq | Dissipation / power | Zero-iteration solves |", "|---|---|---|---|---|---|---|---|---|"]
    for grp in ("runs", "second_model"):
        for imp, a in res[grp].items():
            L.append(f"| {a['case']} | {a['cells']:,} | {a['solver']['iterations']} | {a['solver']['cpu_s']} | {a['Np']['impeller']:.4f} | "
                     f"{a['Np']['stationary']:.4f} | {list(a['pumping'].values())[0]['Nq']:.4f} | {a['dissipation']['ratio_to_shaft_power']:.3f} | "
                     f"{a['solver']['zero_iteration_solves'] or 'none'} |")
    if res.get("mesh_study"):
        L += ["", "## Mesh study (pitched blade turbine)", ""]
        for r in res["mesh_study"]["runs"]:
            L.append(f"- {r['level']}: {r['cells']:,} cells, Np {r['Np']:.4f} (walls {r['Np_walls']:.4f}), Nq {r['Nq']:.4f}, "
                     f"dissipation/power {r['eps_ratio']:.3f}, {r['iterations']} iterations, {r['cpu_s']} s CPU")
        for q, g in res["mesh_study"]["gci"].items():
            L.append(f"- GCI {q}: " + ", ".join(f"{a}={b:.4g}" if isinstance(b, float) else f"{a}={b}" for a, b in g.items()))
    L += ["", "## Notes", "",
          "- CPU time is the sum of the solver's ExecutionTime over the run segments (one core); a workspace restart cut short "
          "some segments, and their partial logs are included, so the CPU time slightly overstates the converged run.",
          "- OpenFOAM function objects do not run in the v1912 build used; torque, flux, volume, dissipation and y+ are computed by `post.py`.",
          "- Published comparison values are in `summarise.REF` and cited in the paper: Rushton 5.0 (Hemrajani and Tatterson, 2004), "
          "pitched blade 1.29 (Fořt and Jirout, 2011), hydrofoil 0.30 for a three-blade A310 (Hemrajani and Tatterson, 2004)."]
    open(os.path.join(HERE, "RESULTS.md"), "w").write("\n".join(L) + "\n")
    print("RESULTS.md", len(used), "placeholders")


if __name__ == "__main__":
    main()
