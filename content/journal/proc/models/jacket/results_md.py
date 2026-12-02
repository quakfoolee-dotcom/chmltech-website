"""Write RESULTS.md: every number the jacket paper quotes, with its value and where it comes from
(Chmltech Online Journal, Vol. 106, Issue 26).
The paper source (content/journal/proc/paper_v106_i26.py) fills its text from results.json through named placeholders;
this lists each placeholder, its value and the results.json path or formula behind it, then every solver run."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i26.py"))
FAM = {"pl": "plain", "dm": "dimple", "hp": "halfpipe"}
SRC = {  # placeholder (or suffix after the jacket prefix) -> where it comes from
    "D": "post_values.D_R (sizing_jacket_article.D_R)", "A": "post.A_J", "flow": "post.W_FLOW (m3/h)", "tin": "post.T_IN",
    "tb": "post.T_B", "hi": "post.H_I", "rfoul": "post.R_FOUL x 1e4", "rwall": "post.R_WALL x 1e4", "qrxn": "post.Q_RXN (GJ)",
    "wt": "water.T (mean of T_IN and T_OUT)", "rho": "water.rho (IAPWS-95)", "mu": "water.mu x 1e3", "kw": "water.k", "cpw": "water.cp",
    "pr": "water.Pr", "pl_gap": "geometry.plain.gap", "pl_pitch": "geometry.plain.width (round(Q/(0.3 x gap), 3))",
    "pl_baf": "jacket.PJ_BAFFLE_T", "hp_id": "geometry.halfpipe.ID", "hp_pitch": "geometry.halfpipe.pitch", "hp_turns": "geometry.halfpipe.turns",
    "hp_len": "geometry.halfpipe.length", "hp_dc": "geometry.halfpipe.Dc", "hp_pitch_gap": "pitch - ID - 2 x wall (mm)",
    "dm_pitch": "geometry.dimple.pitch", "dm_post": "geometry.dimple.post_d", "dm_gap": "geometry.dimple.gap", "dm_zone": "geometry.dimple.zone_w",
    "_v": "geometry.<j>.v", "_re": "geometry.<j>.Re", "_dh": "geometry.<j>.Dh (mm)", "_cov": "geometry.<j>.covered",
    "_hdb": "correlations.<j>.h_db", "_hgn": "correlations.<j>.h_gnielinski", "_curv": "correlations.<j>.curv (1 + 3.5 Dh/Dc)",
    "_hgnc": "correlations.<j>.h_gnielinski_curved", "_hdbc": "correlations.<j>.h_db_curved", "_vpost": "post.rows[<j>].vel",
    "_h": "duty.<j>.h_cfd (finest mesh)", "_nu": "duty.<j>.Nu", "_hpost": "duty.<j>.h_post", "_vsgn": "h_cfd / h_gnielinski - 1",
    "_vsdb": "h_cfd / h_db - 1", "_vsdb_abs": "|1 - h_db / h_cfd|", "_vspost": "duty.<j>.h_vs_post", "_ratio": "h_cfd / h_post",
    "_f": "duty.<j>.f_cfd (from the driving pressure gradient)", "_fpet": "duty.<j>.f_petukhov", "_fvs": "f_cfd / f_petukhov - 1",
    "_dp": "duty.<j>.dp_per_m (Pa/m)", "_dptot": "duty.<j>.dp_total / 1000 (kPa)", "_path": "duty.<j>.path_length",
    "_cells": "duty.<j>.cells", "_level": "duty.<j>.level", "_eta": "duty.<j>.area.fin_efficiency", "_eff": "duty.<j>.area.effective",
    "_u": "duty.<j>.u_cfd", "_ufull": "duty.<j>.u_cfd_full_area", "_upost": "duty.<j>.u_post", "_uvs": "u_cfd / u_post - 1",
    "_q": "duty.<j>.q_cfd", "_qpost": "duty.<j>.q_post", "_qvs": "q_cfd / q_post - 1", "_t": "duty.<j>.t_add_cfd", "_tpost": "duty.<j>.t_add_post",
    "_hmin": "cases.<finest>.h_local_min / h", "_hmax": "cases.<finest>.h_local_max / h", "_yp": "max first-cell y+ over the walls of the finest case",
    "_it": "cases.<finest>.iterations", "_cpu": "cases.<finest>.cpu_s / 60", "_res": "max final initial residual, last segment",
    "_drift": "cases.<finest>.drift_last_1000.Nu", "_ms_c": "mesh_study.<j>.levels[0].Nu", "_ms_m": "mesh_study.<j>.levels[1].Nu",
    "_ms_f": "mesh_study.<j>.levels[2].Nu", "_ms_cc": "levels[0].cells", "_ms_mc": "levels[1].cells", "_ms_fc": "levels[2].cells",
    "_ms_fc_": "levels[0].f", "_ms_fm_": "levels[1].f", "_ms_ff_": "levels[2].f", "_mc": "gci.Nu.change_medium_coarse",
    "_fm": "gci.Nu.change_fine_medium", "_p": "gci.Nu.p (Celik et al. 2008)", "_ext": "gci.Nu.extrapolated", "_gci": "gci.Nu.gci_fine",
    "_r21": "gci.Nu.r21", "_curvpc": "correlations.<j>.curv - 1", "_unc": "1 - geometry.<j>.covered",
    "ls_dnu": "second_model.dNu (LaunderSharmaKE vs k-omega SST, half-pipe medium)", "ls_df": "second_model.df", "ls_nu": "second_model.Nu",
    "ls_it": "second_model.iterations", "val_re": "validation.Re (pipe_medium)", "val_nu": "validation.Nu_cfd", "val_gn": "validation.Nu_gnielinski",
    "val_db": "validation.Nu_db", "val_dnu": "validation.dNu_gn", "val_f": "validation.f_cfd", "val_fpet": "validation.f_petukhov",
    "val_df": "validation.df", "val_spread": "validation.h_local_spread / 2", "val_it": "cases.pipe_medium.iterations",
    "val_cells": "cases.pipe_medium.cells", "val_cpu": "cases.pipe_medium.cpu_s / 60",
    "lam_pipe": "validation.laminar.pipe[-1].error (validate.py)", "lam_one": "validation.laminar.plates_one[-1].error",
    "lam_two": "validation.laminar.plates_two[-1].error", "lam_pipe_c": "validation.laminar.pipe[0].error", "lam_cells": "laminar pipe[-1].cells",
    "lh": "unbaffled.h (Lehrer 1970, ht implementation)", "lre": "unbaffled.Re", "lu": "unbaffled.u", "lq": "unbaffled.q", "lt": "unbaffled.t_add",
    "gn_max": "max |h_cfd/h_gnielinski - 1| over plain and half-pipe", "dm_r21": "mesh_study.dimple.gci.Nu.r21",
    "ms_text": "sentence built from mesh_study.<j>.gci.Nu", "fields_file": "download name",
}


def where(k):
    if k in SRC: return SRC[k]
    if k[:3] in ("pl_", "dm_", "hp_"):
        suf = k[2:]
        if suf in SRC: return SRC[suf].replace("<j>", FAM[k[:2]])
    return "results.json"


def main():
    sp = importlib.util.spec_from_file_location("p26", PAPER); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    used = sorted(set(re.findall(r"<<(\w+)>>", m.BODY_T + m.ABSTRACT_T)))
    res = json.load(open(os.path.join(HERE, "results.json")))
    L = ["# Results traced: Heat Transfer in Plain, Dimple and Half-Pipe Jackets (Chmltech Online Journal, Vol. 106, Issue 26)", "",
         "Every number in the paper's text is filled from `results.json` (written by `summarise.py` from the solved cases, "
         "`validate.py` and the jacket post's values) through named placeholders in `content/journal/proc/paper_v106_i26.py`. "
         "This table lists each one.", "",
         "| Placeholder | Value in the paper | Source |", "|---|---|---|"]
    for k in used:
        val = m.V[k] if len(m.V[k]) < 90 else m.V[k][:87] + "..."
        L.append(f"| `{k}` | {val} | {where(k)} |")
    L += ["", "## Solver runs", "",
          "| Case | Model | Cells | Iterations | CPU (s) | Converged | Zero-iteration solves | Nu (Dh) | h (W/m2K) | f | dp (Pa/m) | Force balance | Max y+ | Largest final residual |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, c in sorted(res["cases"].items()):
        L.append(f"| {name} | {c['model']} | {c['cells']:,} | {c['iterations']:,} | {c['cpu_s']:.0f} | {c['converged']} | "
                 f"{c['zero_iteration_solves']} | {c['Nu']:.2f} | {c['h']:.1f} | {c['f']:.5f} | {c['dp_per_m']:.2f} | "
                 f"{c['force_balance']:+.4f} | {max(w['yplus_max'] for w in c['walls'].values()):.3f} | "
                 f"{max(c['residuals'].values()):.2e} |")
    L += ["", "Monitors over the last 1,000 iterations of each run (relative change):", ""]
    for name, c in sorted(res["cases"].items()):
        d = c["drift_last_1000"]
        L.append(f"- {name}: Nu {d['Nu']:.2e}, f {d['f']:.2e}, dp {d['dp']:.2e}; thermal eigen-solve {c['thermal_iterations']} iterations, "
                 f"residual {c['thermal_residual']:.1e}; mesh: max non-orthogonality {c['mesh'].get('max_nonortho')}, "
                 f"max aspect ratio {c['mesh'].get('max_aspect')}, failed checks {c['mesh'].get('failed_checks') or 'none'}")
    if res.get("mesh_study"):
        L += ["", "## Mesh studies (Celik et al. 2008)", ""]
        for fam, ms in res["mesh_study"].items():
            L.append(f"- {fam}: " + "; ".join(f"{r['level']} {r['cells']:,} cells Nu {r['Nu']:.3f} f {r['f']:.5f}" for r in ms["levels"]))
            for q, g in ms["gci"].items():
                L.append(f"  - GCI {q}: " + ", ".join(f"{a}={b:.4g}" if isinstance(b, float) else f"{a}={b}" for a, b in g.items()))
    lam = res.get("validation", {}).get("laminar")
    if lam:
        L += ["", "## Laminar check of the temperature solver (validate.py)", ""]
        for k, rows in lam.items():
            for r in rows: L.append(f"- {r['case']}: {r['cells']:,} cells, Nu {r['Nu']:.4f} against {r['exact']} ({r['error'] * 100:+.2f}%)")
    L += ["", "## Notes", "",
          "- CPU time is the sum of simpleFoam's ExecutionTime over the run segments (one core); it does not include the temperature solve.",
          "- Two segments cut short by a workspace restart (halfpipe_fine segment 4, dimple medium segment 3) were rerun from the last written "
          "time; their partial logs are not part of the case folders.",
          "- The dimple cell's levels are one step coarser than the straight channels' (s = sqrt(2)^(level-1)), because the cell is 3D.",
          "- Correlations: Gnielinski (1976) with the Petukhov friction factor; Dittus-Boelter with n = 0.4; curvature factor 1 + 3.5 Dh/Dc "
          "(Kern 1950); Lehrer (1970) as implemented in Bell's ht library, without the viscosity-ratio correction."]
    open(os.path.join(HERE, "RESULTS.md"), "w").write("\n".join(L) + "\n")
    print("RESULTS.md", len(used), "placeholders")


if __name__ == "__main__":
    main()
