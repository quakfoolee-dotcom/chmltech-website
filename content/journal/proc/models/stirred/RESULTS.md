# Results traced: CFD of a Stirred Reactor (Chmltech Online Journal, Vol. 106, Issue 24)

Every number in the paper's text is filled from `results.json` (written by `summarise.py` from the solved cases) through named placeholders in `content/journal/proc/paper_v106_i24.py`. This table lists each one.

| Placeholder | Value in the paper | Source |
|---|---|---|
| `B` | 195 | reactor.B = T/12, mm |
| `C` | 0.78 | reactor.C = T/3 |
| `D` | 0.88 | reactor.D (sizing_agitator_article.D_I) |
| `DT` | 0.377 | D/T |
| `Re` | 1.08 | rho N D^2 / mu (millions) |
| `T` | 2.34 | reactor.T (from sizing_agitator_article.T_D) |
| `ax_nomax` | 81 | results.json |
| `bal_max` | 0.2% | results.json |
| `bal_other_hi` | 1.4% | results.json |
| `bal_other_lo` | 0.5% | results.json |
| `bj_hi` | 6.5 | results.json |
| `bj_lo` | 5.7 | results.json |
| `bot_ax` | 8% | results.json |
| `cells_hi` | 426,298 | results.json |
| `cells_lo` | 194,879 | results.json |
| `corner` | 4–11% | results.json |
| `cpu_hi` | 46 | results.json |
| `cpu_lo` | 29 | results.json |
| `eps_hi` | 68% | max eps_ratio |
| `eps_lo` | 62% | min eps_ratio over impellers |
| `eye_r` | 0.7 | results.json |
| `eye_z` | 1.3–1.6 | results.json |
| `fields_file` | chmltech-stirred-reactor-solved-fields.zip | results.json |
| `hf_tip` | 20 | reactor.HF tip_angle |
| `hyd_bal` | 0.06% | |runs.hydrofoil.torque_balance| |
| `hyd_bl84` | 39 | duty.hydrofoil.blend84_s |
| `hyd_cells` | 194,879 | runs.hydrofoil.cells (sector) |
| `hyd_cpu` | 38 | runs.hydrofoil.solver.cpu_s / 60 |
| `hyd_eps` | 64% | comparison.hydrofoil.eps_ratio |
| `hyd_it` | 3,250 | runs.hydrofoil.solver.iterations |
| `hyd_nonorth` | 302 | results.json |
| `hyd_np` | 0.29 | comparison.hydrofoil.Np_torque |
| `hyd_npe` | 0.19 | comparison.hydrofoil.Np_eps = eps_ratio x Np (impeller and shaft) |
| `hyd_nppost` | 0.30 | agitator post IMP |
| `hyd_npref_g` | 0.3 | results.json |
| `hyd_npw` | 0.29 | comparison.hydrofoil.Np_walls |
| `hyd_nq` | 0.55 | comparison.hydrofoil.Nq_cfd |
| `hyd_nqalt` | 0.56 | comparison.hydrofoil.Nq_cfd_alt |
| `hyd_nqpost` | 0.56 | agitator post IMP |
| `hyd_nqsurf` | +1% | results.json |
| `hyd_nqvs` | −1% | comparison.hydrofoil.Nq_vs_post |
| `hyd_q` | 0.86 | duty.hydrofoil.Q_equal_power |
| `hyd_qpost` | 0.86 | duty.hydrofoil.Q_equal_power_post |
| `hyd_res` | 2 × 10⁻⁵ | max final initial residual |
| `hyd_rpm` | 137 | duty.hydrofoil.rpm_equal_power |
| `hyd_rpmpost` | 136 | duty.hydrofoil.rpm_equal_power_post |
| `hyd_skew` | 196 | runs.hydrofoil.mesh.skew_faces |
| `hyd_skmax` | 9.6 | runs.hydrofoil.mesh.max_skew |
| `hyd_turn` | 11.7 | duty.hydrofoil.turnover_equal_power_s |
| `hyd_vsref` | −2% | comparison.hydrofoil.Np_vs_ref |
| `hyd_yp` | 323 | runs.hydrofoil.yplus_blades.median |
| `motor` | 3.0 | smallest standard motor >= P84(pbt)/0.85 x 1.2 |
| `mrf_r` | 0.71 | reactor.MRF_R |
| `ms_c_bal` | 0.8% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_c_cells` | 72,891 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_c_eps` | 60% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_c_np` | 1.14 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_c_nq` | 0.83 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_bal` | 0.5% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_cells` | 503,510 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_drift` | 0.16% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_eps` | 76% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_np` | 1.20 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_npw` | 1.20 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_f_nq` | 0.84 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_m_cells` | 198,197 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_m_eps` | 68% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_m_np` | 1.18 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_m_nq` | 0.83 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_ext` | 1.28 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_fm` | +2.3% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_gci` | 8.0% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_mc` | +3.4% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_mono` | monotonic | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_np_p` | 1.0 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_nq_fm` | +1.2% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_nq_mc` | +0.7% | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_ratio` | 2.7 | mesh_study (runs, gci per Celik et al. 2008) |
| `ms_ratio2` | 2.5 | mesh_study (runs, gci per Celik et al. 2008) |
| `pbt_bal` | 0.20% | |runs.pbt.torque_balance| |
| `pbt_bl84` | 25 | duty.pbt.blend84_s |
| `pbt_cells` | 198,197 | runs.pbt.cells (sector) |
| `pbt_cells_tank` | 792,788 | runs.pbt.cells_whole_tank |
| `pbt_cpu` | 29 | runs.pbt.solver.cpu_s / 60 |
| `pbt_eps` | 68% | comparison.pbt.eps_ratio |
| `pbt_it` | 2,750 | runs.pbt.solver.iterations |
| `pbt_nonorth` | 277 | results.json |
| `pbt_np` | 1.18 | comparison.pbt.Np_torque |
| `pbt_npe` | 0.81 | comparison.pbt.Np_eps = eps_ratio x Np (impeller and shaft) |
| `pbt_nppost` | 1.27 | agitator post IMP |
| `pbt_npref` | 1.29 | summarise.REF (published value; cited in the paper) |
| `pbt_npw` | 1.18 | comparison.pbt.Np_walls |
| `pbt_nq` | 0.83 | comparison.pbt.Nq_cfd |
| `pbt_nqalt` | 0.84 | comparison.pbt.Nq_cfd_alt |
| `pbt_nqpost` | 0.79 | agitator post IMP |
| `pbt_nqsurf` | +1% | results.json |
| `pbt_nqvs` | +6% | comparison.pbt.Nq_vs_post |
| `pbt_p84` | 1.71 | duty.pbt.P84_kW |
| `pbt_p84post` | 1.84 | duty.pbt.P84_post_kW |
| `pbt_ppress` | 99.3% | runs.pbt.torque.impeller_pressure_share |
| `pbt_q` | 0.82 | duty.pbt.Q_equal_power |
| `pbt_qpost` | 0.75 | duty.pbt.Q_equal_power_post |
| `pbt_res` | 3 × 10⁻⁵ | max final initial residual |
| `pbt_rk_bal` | 1.4% | second_model.pbt (realizable k-epsilon) |
| `pbt_rk_dnp` | +2.2% | second_model.pbt (realizable k-epsilon) |
| `pbt_rk_dnq` | +6.2% | second_model.pbt (realizable k-epsilon) |
| `pbt_rk_eps` | 67% | second_model.pbt (realizable k-epsilon) |
| `pbt_rpm` | 86 | duty.pbt.rpm_equal_power |
| `pbt_rpmpost` | 84 | duty.pbt.rpm_equal_power_post |
| `pbt_skew` | 4 | runs.pbt.mesh.skew_faces |
| `pbt_skmax` | 4.5 | runs.pbt.mesh.max_skew |
| `pbt_turn` | 12.3 | duty.pbt.turnover_equal_power_s |
| `pbt_vsref` | −9% | comparison.pbt.Np_vs_ref |
| `pbt_vsref_abs` | 9% | |comparison.pbt.Np_vs_ref| |
| `pbt_yp` | 372 | runs.pbt.yplus_blades.median |
| `pbt_yp10` | 133 | yplus p10 |
| `pbt_yp90` | 785 | yplus p90 |
| `plane_avg` | 10–19% | results.json |
| `post_blend` | 24 | agitator post BASE blend time (s) |
| `post_p` | 1.84 | agitator post BASE power (kW) |
| `rus_bal` | 0.01% | |runs.rushton.torque_balance| |
| `rus_bl84` | 15 | duty.rushton.blend84_s |
| `rus_cells` | 426,298 | runs.rushton.cells (sector) |
| `rus_cells_tank` | 852,596 | runs.rushton.cells_whole_tank |
| `rus_cpu` | 46 | runs.rushton.solver.cpu_s / 60 |
| `rus_eps` | 62% | comparison.rushton.eps_ratio |
| `rus_faces` | 1,330,589 | runs.rushton.mesh.faces |
| `rus_it` | 2,000 | runs.rushton.solver.iterations |
| `rus_nomax` | 65 | results.json |
| `rus_np` | 5.07 | comparison.rushton.Np_torque |
| `rus_npe` | 3.13 | comparison.rushton.Np_eps = eps_ratio x Np (impeller and shaft) |
| `rus_nppost` | 5.00 | agitator post IMP |
| `rus_npref_g` | 5 | results.json |
| `rus_npw` | 5.07 | comparison.rushton.Np_walls |
| `rus_nq` | 0.78 | comparison.rushton.Nq_cfd |
| `rus_nqalt` | 0.87 | comparison.rushton.Nq_cfd_alt |
| `rus_nqpost` | 0.72 | agitator post IMP |
| `rus_nqsurf_abs` | 11% | results.json |
| `rus_nqvs` | +9% | comparison.rushton.Nq_vs_post |
| `rus_ppress` | 99.9% | runs.rushton.torque.impeller_pressure_share |
| `rus_q` | 0.47 | duty.rushton.Q_equal_power |
| `rus_qpost` | 0.44 | duty.rushton.Q_equal_power_post |
| `rus_res` | 2 × 10⁻⁴ | max final initial residual |
| `rus_rk_dnp` | +0.3% | second_model.rushton (realizable k-epsilon) |
| `rus_rk_dnq` | −2.4% | second_model.rushton (realizable k-epsilon) |
| `rus_rk_eps` | 66% | second_model.rushton (realizable k-epsilon) |
| `rus_rpm` | 53 | duty.rushton.rpm_equal_power |
| `rus_rpmpost` | 53 | duty.rushton.rpm_equal_power_post |
| `rus_skew` | 106 | runs.rushton.mesh.skew_faces |
| `rus_skmax` | 19.9 | runs.rushton.mesh.max_skew |
| `rus_turn` | 21.2 | duty.rushton.turnover_equal_power_s |
| `rus_vsref` | +1% | comparison.rushton.Np_vs_ref |
| `rus_yp` | 620 | runs.rushton.yplus_blades.median |
| `rus_zone` | 47% | dissipation.impeller_zone_share |
| `rus_zonev` | 8% | dissipation.zone_volume_share |
| `shaft` | 90 | 2 x reactor.R_SHAFT, mm |
| `shaft_top` | 4–15% | results.json |
| `short_fine` | 24% | results.json |
| `short_hi` | 38% | results.json |
| `short_lo` | 32% | results.json |
| `tip` | 3.87 | pi D N |

## Runs

| Case | Cells (sector) | Iterations | CPU (s) | Np impeller | Np walls | Nq | Dissipation / power | Zero-iteration solves |
|---|---|---|---|---|---|---|---|---|
| rushton_medium | 426,298 | 2000 | 2755.4 | 5.0734 | 5.0741 | 0.7849 | 0.616 | none |
| pbt_medium | 198,197 | 2750 | 1726.1 | 1.1774 | 1.1799 | 0.8337 | 0.684 | none |
| hydrofoil_medium | 194,879 | 3250 | 2309.3 | 0.2941 | 0.2944 | 0.5522 | 0.642 | none |
| rushton_medium_realizableKE | 426,298 | 2500 | 4681.1 | 5.0875 | 5.0945 | 0.7661 | 0.659 | none |
| pbt_medium_realizableKE | 198,197 | 4250 | 2737.6 | 1.2031 | 1.2200 | 0.8852 | 0.672 | none |

## Mesh study (pitched blade turbine)

- Coarse: 72,891 cells, Np 1.1369 (walls 1.1456), Nq 0.8282, dissipation/power 0.596, 2500 iterations, 457.1 s CPU
- Medium: 198,197 cells, Np 1.1774 (walls 1.1799), Nq 0.8337, dissipation/power 0.684, 2750 iterations, 1726.1 s CPU
- Fine: 503,510 cells, Np 1.2049 (walls 1.1991), Nq 0.8442, dissipation/power 0.762, 4750 iterations, 8908.3 s CPU
- GCI Np: r21=1.364, r32=1.396, change_fine_medium=0.0228, change_medium_coarse=0.03438, converging=True, monotonic=True, p=0.9839, extrapolated=1.282, gci_fine=0.07968
- GCI Nq: r21=1.364, r32=1.396, change_fine_medium=0.01241, change_medium_coarse=0.006588, monotonic=True, converging=False, p=None, extrapolated=None, gci_fine=None
- GCI eps_ratio: r21=1.364, r32=1.396, change_fine_medium=0.1032, change_medium_coarse=0.1279, converging=True, monotonic=True, p=0.1084, extrapolated=3.059, gci_fine=3.766

## Notes

- CPU time is the sum of the solver's ExecutionTime over the run segments (one core); a workspace restart cut short some segments, and their partial logs are included, so the CPU time slightly overstates the converged run.
- OpenFOAM function objects do not run in the v1912 build used; torque, flux, volume, dissipation and y+ are computed by `post.py`.
- Published comparison values are in `summarise.REF` and cited in the paper: Rushton 5.0 (Hemrajani and Tatterson, 2004), pitched blade 1.29 (Fořt and Jirout, 2011), hydrofoil 0.30 for a three-blade A310 (Hemrajani and Tatterson, 2004).
