# Results traced: Heat Transfer in Plain, Dimple and Half-Pipe Jackets (Chmltech Online Journal, Vol. 106, Issue 26)

Every number in the paper's text is filled from `results.json` (written by `summarise.py` from the solved cases, `validate.py` and the jacket post's values) through named placeholders in `content/journal/proc/paper_v106_i26.py`. This table lists each one.

| Placeholder | Value in the paper | Source |
|---|---|---|
| `A` | 17.1 | post.A_J |
| `D` | 2.34 | post_values.D_R (sizing_jacket_article.D_R) |
| `ax_res` | 3 × 10⁻¹¹ | results.json |
| `cpw` | 4,179 | water.cp |
| `dm_L` | 120 | results.json |
| `dm_W` | 104 | results.json |
| `dm_cells` | 122,808 | duty.dimple.cells |
| `dm_cov` | 94.3% | geometry.dimple.covered |
| `dm_cpu` | 13.5 | cases.<finest>.cpu_s / 60 |
| `dm_dh` | 16.0 | geometry.dimple.Dh (mm) |
| `dm_dp` | 1,874 | duty.dimple.dp_per_m (Pa/m) |
| `dm_drift` | 0.05% | cases.<finest>.drift_last_1000.Nu |
| `dm_eff` | 99.6% | duty.dimple.area.effective |
| `dm_eta` | 94% | duty.dimple.area.fin_efficiency |
| `dm_ext` | — | gci.Nu.extrapolated |
| `dm_f` | 0.0744 | duty.dimple.f_cfd (from the driving pressure gradient) |
| `dm_fm` | +4.9% | gci.Nu.change_fine_medium |
| `dm_fx` | 2.8 | results.json |
| `dm_gap` | 8 | geometry.dimple.gap |
| `dm_gci` | not defined (two meshes, +4.9% apart) | gci.Nu.gci_fine |
| `dm_h` | 5,823 | duty.dimple.h_cfd (finest mesh) |
| `dm_hdb` | 4,392 | correlations.dimple.h_db |
| `dm_hgn` | 4,673 | correlations.dimple.h_gnielinski |
| `dm_hpost` | 2,500 | duty.dimple.h_post |
| `dm_it` | 1,500 | cases.<finest>.iterations |
| `dm_ms_c` | did not settle | mesh_study.dimple.levels[0].Nu |
| `dm_ms_cc` | 14,400 | levels[0].cells |
| `dm_ms_f` | 151.7 | mesh_study.dimple.levels[2].Nu |
| `dm_ms_fc` | 122,808 | levels[2].cells |
| `dm_ms_m` | 144.6 | mesh_study.dimple.levels[1].Nu |
| `dm_ms_mc` | 44,928 | levels[1].cells |
| `dm_nposts` | four | results.json |
| `dm_nu` | 151.7 | duty.dimple.Nu |
| `dm_p` | — | gci.Nu.p (Celik et al. 2008) |
| `dm_pitch` | 60 | geometry.dimple.pitch |
| `dm_post` | 15 | geometry.dimple.post_d |
| `dm_q` | 195 | duty.dimple.q_cfd |
| `dm_qpost` | 182 | duty.dimple.q_post |
| `dm_r21` | 1.40 | mesh_study.dimple.gci.Nu.r21 |
| `dm_ratio` | 2.33 | h_cfd / h_post |
| `dm_re` | 17,892 | geometry.dimple.Re |
| `dm_res` | 2 × 10⁻¹ | max final initial residual, last segment |
| `dm_t` | 2.14 | duty.dimple.t_add_cfd |
| `dm_tpost` | 2.29 | duty.dimple.t_add_post |
| `dm_u` | 398 | duty.dimple.u_cfd |
| `dm_ubdiff` | 0.6% | results.json |
| `dm_ubulk` | 0.895 | results.json |
| `dm_umax` | 1.7 | results.json |
| `dm_upost` | 366 | duty.dimple.u_post |
| `dm_uvs` | +9% | u_cfd / u_post - 1 |
| `dm_v` | 0.90 | geometry.dimple.v |
| `dm_vpost` | 0.9 | post.rows[dimple].vel |
| `dm_vsdb` | +33% | h_cfd / h_db - 1 |
| `dm_vsgn` | +25% | h_cfd / h_gnielinski - 1 |
| `dm_yp` | 0.43 | max first-cell y+ over the walls of the finest case |
| `dm_zone` | 0.54 | geometry.dimple.zone_w |
| `dmf_cross` | 0.17 | results.json |
| `dmf_dphi` | 1,891 | results.json |
| `dmf_dplo` | 1,874 | results.json |
| `dmf_nuband` | ±0.03% | results.json |
| `dmm_cross` | 4 × 10⁻⁴ | results.json |
| `fields_file` | chmltech-reactor-jacket-solved-fields.zip | download name |
| `flow` | 14.0 | post.W_FLOW (m3/h) |
| `gn_max` | 3% | max |h_cfd/h_gnielinski - 1| over plain and half-pipe |
| `hi` | 800 | post.H_I |
| `hj_list` | 1,000, 2,500 and 5,000 | results.json |
| `hp_L` | 20 | results.json |
| `hp_cells` | 64,000 | duty.halfpipe.cells |
| `hp_cov` | 83.7% | geometry.halfpipe.covered |
| `hp_cpu` | 6.9 | cases.<finest>.cpu_s / 60 |
| `hp_curvpc` | 8% | correlations.halfpipe.curv - 1 |
| `hp_dc` | 2.36 | geometry.halfpipe.Dc |
| `hp_dh` | 50.6 | geometry.halfpipe.Dh (mm) |
| `hp_dp` | 364 | duty.halfpipe.dp_per_m (Pa/m) |
| `hp_dptot` | 63.7 | duty.halfpipe.dp_total / 1000 (kPa) |
| `hp_drift` | 0.02% | cases.<finest>.drift_last_1000.Nu |
| `hp_eff` | 98.8% | duty.halfpipe.area.effective |
| `hp_effloss` | 1.2% | results.json |
| `hp_eta` | 93% | duty.halfpipe.area.fin_efficiency |
| `hp_ext` | 501.2 | gci.Nu.extrapolated |
| `hp_extvs` | +2% | results.json |
| `hp_f` | 0.0178 | duty.halfpipe.f_cfd (from the driving pressure gradient) |
| `hp_fvs` | −3.3% | f_cfd / f_petukhov - 1 |
| `hp_gci` | 6.1% | gci.Nu.gci_fine |
| `hp_h` | 5,801 | duty.halfpipe.h_cfd (finest mesh) |
| `hp_hdb` | 5,087 | correlations.halfpipe.h_db |
| `hp_hgn` | 5,986 | correlations.halfpipe.h_gnielinski |
| `hp_hgnc` | 6,435 | correlations.halfpipe.h_gnielinski_curved |
| `hp_hmin` | 26% | cases.<finest>.h_local_min / h |
| `hp_hpost` | 5,000 | duty.halfpipe.h_post |
| `hp_id` | 82.8 | geometry.halfpipe.ID |
| `hp_it` | 1,500 | cases.<finest>.iterations |
| `hp_len` | 175 | geometry.halfpipe.length |
| `hp_ms_c` | 462.0 | mesh_study.halfpipe.levels[0].Nu |
| `hp_ms_cc` | 16,000 | levels[0].cells |
| `hp_ms_f` | 477.9 | mesh_study.halfpipe.levels[2].Nu |
| `hp_ms_fc` | 64,000 | levels[2].cells |
| `hp_ms_m` | 471.0 | mesh_study.halfpipe.levels[1].Nu |
| `hp_ms_mc` | 31,944 | levels[1].cells |
| `hp_nu` | 477.9 | duty.halfpipe.Nu |
| `hp_p` | 0.7 | gci.Nu.p (Celik et al. 2008) |
| `hp_path` | 175 | duty.halfpipe.path_length |
| `hp_pitch` | 98.9 | geometry.halfpipe.pitch |
| `hp_pitch_gap` | 10 | pitch - ID - 2 x wall (mm) |
| `hp_q` | 193 | duty.halfpipe.q_cfd |
| `hp_qpost` | 194 | duty.halfpipe.q_post |
| `hp_ratio` | 1.16 | h_cfd / h_post |
| `hp_re` | 90,645 | geometry.halfpipe.Re |
| `hp_res` | 2 × 10⁻² | max final initial residual, last segment |
| `hp_t` | 2.15 | duty.halfpipe.t_add_cfd |
| `hp_tpost` | 2.15 | duty.halfpipe.t_add_post |
| `hp_turns` | 23.6 | geometry.halfpipe.turns |
| `hp_u` | 394 | duty.halfpipe.u_cfd |
| `hp_upost` | 395 | duty.halfpipe.u_post |
| `hp_uvs` | −0.1% | u_cfd / u_post - 1 |
| `hp_v` | 1.44 | geometry.halfpipe.v |
| `hp_vpost` | 1.6 | post.rows[halfpipe].vel |
| `hp_vsdb` | +14% | h_cfd / h_db - 1 |
| `hp_vsdb_abs` | 12% | |1 - h_db / h_cfd| |
| `hp_vsgn` | −3% | h_cfd / h_gnielinski - 1 |
| `hp_weld` | 10 | results.json |
| `hp_yp` | 0.16 | max first-cell y+ over the walls of the finest case |
| `inlet_mm` | 52.5 | results.json |
| `kw` | 0.614 | water.k |
| `lam_max` | 0.2% | results.json |
| `lam_one` | −0.05% | validation.laminar.plates_one[-1].error |
| `lam_pipe` | +0.08% | validation.laminar.pipe[-1].error (validate.py) |
| `lam_two` | −0.24% | validation.laminar.plates_two[-1].error |
| `lh` | 762 | unbaffled.h (Lehrer 1970, ht implementation) |
| `lq` | 143 | unbaffled.q |
| `ls_df` | −0.7% | second_model.df |
| `ls_dnu` | −8.2% | second_model.dNu (LaunderSharmaKE vs k-omega SST, half-pipe medium) |
| `lt` | 2.92 | unbaffled.t_add |
| `lu` | 274 | unbaffled.u |
| `ms_text` | In the plain jacket the Nusselt number changed by +2.5% from the coarse to the medium m... | sentence built from mesh_study.<j>.gci.Nu |
| `mu` | 0.801 | water.mu x 1e3 |
| `pl_L` | 20 | results.json |
| `pl_baf` | 6 | jacket.PJ_BAFFLE_T |
| `pl_cells` | 36,864 | duty.plain.cells |
| `pl_cov` | 97.7% | geometry.plain.covered |
| `pl_cpu` | 5.4 | cases.<finest>.cpu_s / 60 |
| `pl_curvpc` | 12% | correlations.plain.curv - 1 |
| `pl_dh` | 83.8 | geometry.plain.Dh (mm) |
| `pl_dp` | 12.5 | duty.plain.dp_per_m (Pa/m) |
| `pl_drift` | 0.01% | cases.<finest>.drift_last_1000.Nu |
| `pl_eff` | 100.0% | duty.plain.area.effective |
| `pl_eta` | 99% | duty.plain.area.fin_efficiency |
| `pl_ext` | 213.7 | gci.Nu.extrapolated |
| `pl_extvs` | +8% | results.json |
| `pl_f` | 0.0235 | duty.plain.f_cfd (from the driving pressure gradient) |
| `pl_fvs` | +0.4% | f_cfd / f_petukhov - 1 |
| `pl_gap` | 50 | geometry.plain.gap |
| `pl_gci` | 6.5% | gci.Nu.gci_fine |
| `pl_h` | 1,488 | duty.plain.h_cfd (finest mesh) |
| `pl_hdb` | 1,309 | correlations.plain.h_db |
| `pl_hgn` | 1,447 | correlations.plain.h_gnielinski |
| `pl_hgnc` | 1,624 | correlations.plain.h_gnielinski_curved |
| `pl_hmax` | 107% | cases.<finest>.h_local_max / h |
| `pl_hmin` | 31% | cases.<finest>.h_local_min / h |
| `pl_hpost` | 1,000 | duty.plain.h_post |
| `pl_it` | 1,500 | cases.<finest>.iterations |
| `pl_ms_c` | 194.7 | mesh_study.plain.levels[0].Nu |
| `pl_ms_cc` | 9,216 | levels[0].cells |
| `pl_ms_f` | 203.1 | mesh_study.plain.levels[2].Nu |
| `pl_ms_fc` | 36,864 | levels[2].cells |
| `pl_ms_m` | 199.6 | mesh_study.plain.levels[1].Nu |
| `pl_ms_mc` | 18,496 | levels[1].cells |
| `pl_nu` | 203.1 | duty.plain.Nu |
| `pl_p` | 0.8 | gci.Nu.p (Celik et al. 2008) |
| `pl_pitch` | 259 | geometry.plain.width (round(Q/(0.3 x gap), 3)) |
| `pl_q` | 168 | duty.plain.q_cfd |
| `pl_qpost` | 154 | duty.plain.q_post |
| `pl_r21` | 1.41 | gci.Nu.r21 |
| `pl_ratio` | 1.49 | h_cfd / h_post |
| `pl_re` | 31,221 | geometry.plain.Re |
| `pl_res` | 3 × 10⁻² | max final initial residual, last segment |
| `pl_t` | 2.48 | duty.plain.t_add_cfd |
| `pl_tpost` | 2.70 | duty.plain.t_add_post |
| `pl_u` | 333 | duty.plain.u_cfd |
| `pl_upost` | 300 | duty.plain.u_post |
| `pl_uvs` | +11% | u_cfd / u_post - 1 |
| `pl_v` | 0.30 | geometry.plain.v |
| `pl_vpost` | 0.3 | post.rows[plain].vel |
| `pl_vsdb` | +14% | h_cfd / h_db - 1 |
| `pl_vsdb_abs` | 12% | |1 - h_db / h_cfd| |
| `pl_vsgn` | +3% | h_cfd / h_gnielinski - 1 |
| `pl_yp` | 0.11 | max first-cell y+ over the walls of the finest case |
| `pr` | 5.45 | water.Pr |
| `q_max` | 9% | results.json |
| `qrxn` | 1.5 | post.Q_RXN (GJ) |
| `rfoul` | 3.33 | post.R_FOUL x 1e4 |
| `rho` | 995.8 | water.rho (IAPWS-95) |
| `rwall` | 7.50 | post.R_WALL x 1e4 |
| `tb` | 60 | post.T_B |
| `tin` | 25 | post.T_IN |
| `u_max` | 11% | results.json |
| `val_bal` | −2.0% | results.json |
| `val_db` | 622 | validation.Nu_db |
| `val_df` | −0.2% | validation.df |
| `val_dnu` | +5.1% | validation.dNu_gn |
| `val_f` | 0.0165 | validation.f_cfd |
| `val_fpet` | 0.0166 | validation.f_petukhov |
| `val_gn` | 752 | validation.Nu_gnielinski |
| `val_it` | 19,750 | cases.pipe_medium.iterations |
| `val_nu` | 791 | validation.Nu_cfd |
| `val_re` | 148,351 | validation.Re (pipe_medium) |
| `wt` | 29.8 | water.T (mean of T_IN and T_OUT) |

## Solver runs

| Case | Model | Cells | Iterations | CPU (s) | Converged | Zero-iteration solves | Nu (Dh) | h (W/m2K) | f | dp (Pa/m) | Force balance | Max y+ | Largest final residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dimple_coarse | kOmegaSST | 14,400 | 7,250 | 474 | False | 0 | 155.10 | 5953.1 | 0.03868 | -23425.85 | -1.0405 | 28.445 | 4.78e-01 |
| dimple_fine | kOmegaSST | 122,808 | 1,500 | 811 | True | 0 | 151.70 | 5822.6 | 0.03872 | 1874.50 | -0.4794 | 14.555 | 1.72e-01 |
| dimple_medium | kOmegaSST | 44,928 | 1,750 | 253 | True | 0 | 144.55 | 5548.3 | 0.03646 | 1860.76 | -0.5062 | 17.644 | 3.65e-04 |
| halfpipe_coarse | kOmegaSST | 16,000 | 1,250 | 66 | True | 0 | 462.02 | 5608.4 | 0.01741 | 356.33 | +0.0000 | 0.310 | 1.24e-01 |
| halfpipe_fine | kOmegaSST | 64,000 | 1,500 | 412 | True | 0 | 477.88 | 5800.8 | 0.01777 | 363.76 | +0.0000 | 0.157 | 1.65e-02 |
| halfpipe_medium | kOmegaSST | 31,944 | 1,250 | 146 | True | 0 | 470.95 | 5716.8 | 0.01762 | 360.60 | +0.0000 | 0.221 | 5.32e-02 |
| halfpipe_medium_LaunderSharmaKE | LaunderSharmaKE | 31,944 | 1,500 | 191 | True | 0 | 432.20 | 5246.3 | 0.01750 | 358.14 | +0.0000 | 0.222 | 6.03e-02 |
| pipe_medium | kOmegaSST | 31,944 | 19,750 | 1983 | True | 0 | 790.68 | 5864.4 | 0.01654 | 211.05 | -0.0199 | 0.172 | 2.47e-02 |
| plain_coarse | kOmegaSST | 9,216 | 1,250 | 49 | True | 0 | 194.74 | 1426.8 | 0.02283 | 12.19 | +0.0000 | 0.216 | 1.32e-01 |
| plain_fine | kOmegaSST | 36,864 | 1,500 | 321 | True | 0 | 203.13 | 1488.3 | 0.02350 | 12.55 | +0.0000 | 0.110 | 2.80e-02 |
| plain_medium | kOmegaSST | 18,496 | 1,250 | 112 | True | 0 | 199.56 | 1462.2 | 0.02323 | 12.40 | +0.0000 | 0.154 | 4.83e-02 |

Monitors over the last 1,000 iterations of each run (relative change):

- dimple_coarse: Nu 4.14e-03, f 3.00e-02, dp 1.31e-01; thermal eigen-solve 8 iterations, residual 2.8e-10; mesh: max non-orthogonality 50.50017466, max aspect ratio 627.4510356, failed checks none
- dimple_fine: Nu 4.65e-04, f 5.68e-05, dp 4.06e-04; thermal eigen-solve 8 iterations, residual 5.3e-10; mesh: max non-orthogonality 55.37364661, max aspect ratio 806.9576505, failed checks none
- dimple_medium: Nu 3.66e-04, f 5.20e-04, dp 6.06e-04; thermal eigen-solve 8 iterations, residual 7.7e-10; mesh: max non-orthogonality 53.7471164, max aspect ratio 689.1280256, failed checks none
- halfpipe_coarse: Nu 1.12e-04, f 1.07e-04, dp 5.21e-05; thermal eigen-solve 9 iterations, residual 6.6e-12; mesh: max non-orthogonality 31.8575358, max aspect ratio 1429.350269, failed checks ['High aspect ratio cells found']
- halfpipe_fine: Nu 2.35e-04, f 1.34e-04, dp 9.08e-05; thermal eigen-solve 9 iterations, residual 1.3e-11; mesh: max non-orthogonality 41.48445506, max aspect ratio 2894.538314, failed checks ['High aspect ratio cells found']
- halfpipe_medium: Nu 4.98e-05, f 4.87e-05, dp 1.02e-04; thermal eigen-solve 9 iterations, residual 8.5e-12; mesh: max non-orthogonality 37.25107236, max aspect ratio 2035.442235, failed checks ['High aspect ratio cells found']
- halfpipe_medium_LaunderSharmaKE: Nu 1.84e-04, f 9.68e-05, dp 1.10e-04; thermal eigen-solve 9 iterations, residual 9.3e-12; mesh: max non-orthogonality 37.25107236, max aspect ratio 2035.442235, failed checks ['High aspect ratio cells found']
- pipe_medium: Nu 1.88e-04, f 9.74e-05, dp 3.81e-03; thermal eigen-solve 8 iterations, residual 1.3e-10; mesh: max non-orthogonality 37.25107236, max aspect ratio 2035.442235, failed checks ['High aspect ratio cells found']
- plain_coarse: Nu 4.82e-06, f 6.63e-06, dp 4.83e-06; thermal eigen-solve 13 iterations, residual 1.6e-11; mesh: max non-orthogonality 0.0, max aspect ratio 869.1910196, failed checks none
- plain_fine: Nu 1.06e-04, f 8.12e-05, dp 3.18e-04; thermal eigen-solve 13 iterations, residual 2.0e-11; mesh: max non-orthogonality 0.0, max aspect ratio 1000.001, failed checks ['High aspect ratio cells found']
- plain_medium: Nu 1.79e-05, f 4.92e-04, dp 3.72e-04; thermal eigen-solve 13 iterations, residual 1.8e-11; mesh: max non-orthogonality 0.0, max aspect ratio 882.5447634, failed checks none

## Mesh studies (Celik et al. 2008)

- halfpipe: coarse 16,000 cells Nu 462.023 f 0.01741; medium 31,944 cells Nu 470.953 f 0.01762; fine 64,000 cells Nu 477.879 f 0.01777
  - GCI Nu: r21=1.415, r32=1.413, change_fine_medium=0.01471, change_medium_coarse=0.01933, monotonic=True, converging=True, p=0.7479, extrapolated=501.2, gci_fine=0.06105
  - GCI f: r21=1.415, r32=1.413, change_fine_medium=0.008777, change_medium_coarse=0.01199, monotonic=True, converging=True, p=0.8815, extrapolated=0.01821, gci_fine=0.03035
  - GCI dp_per_m: r21=1.415, r32=1.413, change_fine_medium=0.008777, change_medium_coarse=0.01199, monotonic=True, converging=True, p=0.8815, extrapolated=372.6, gci_fine=0.03035
- plain: coarse 9,216 cells Nu 194.744 f 0.02283; medium 18,496 cells Nu 199.563 f 0.02323; fine 36,864 cells Nu 203.126 f 0.02350
  - GCI Nu: r21=1.412, r32=1.417, change_fine_medium=0.01785, change_medium_coarse=0.02474, monotonic=True, converging=True, p=0.8425, extrapolated=213.7, gci_fine=0.06503
  - GCI f: r21=1.412, r32=1.417, change_fine_medium=0.0117, change_medium_coarse=0.01748, monotonic=True, converging=True, p=1.08, extrapolated=0.0241, gci_fine=0.03202
  - GCI dp_per_m: r21=1.412, r32=1.417, change_fine_medium=0.0117, change_medium_coarse=0.01748, monotonic=True, converging=True, p=1.08, extrapolated=12.87, gci_fine=0.03202
- dimple: medium 44,928 cells Nu 144.553 f 0.03646; fine 122,808 cells Nu 151.699 f 0.03872
  - GCI Nu: r21=1.398, change_fine_medium=0.04943, change_medium_coarse=None, monotonic=None, converging=False, p=None, extrapolated=None, gci_fine=None
  - GCI f: r21=1.398, change_fine_medium=0.06199, change_medium_coarse=None, monotonic=None, converging=False, p=None, extrapolated=None, gci_fine=None
  - GCI dp_per_m: r21=1.398, change_fine_medium=0.007382, change_medium_coarse=None, monotonic=None, converging=False, p=None, extrapolated=None, gci_fine=None

## Laminar check of the temperature solver (validate.py)

- pipe_0: 1,248 cells, Nu 3.6687 against 3.6568 (+0.33%)
- pipe_1: 4,992 cells, Nu 3.6625 against 3.6568 (+0.16%)
- pipe_2: 19,968 cells, Nu 3.6596 against 3.6568 (+0.08%)
- plates_0_one: 64 cells, Nu 4.8213 against 4.8608 (-0.81%)
- plates_1_one: 128 cells, Nu 4.8510 against 4.8608 (-0.20%)
- plates_2_one: 256 cells, Nu 4.8584 against 4.8608 (-0.05%)
- plates_0_both: 64 cells, Nu 7.2579 against 7.5407 (-3.75%)
- plates_1_both: 128 cells, Nu 7.4665 against 7.5407 (-0.98%)
- plates_2_both: 256 cells, Nu 7.5224 against 7.5407 (-0.24%)

## Notes

- CPU time is the sum of simpleFoam's ExecutionTime over the run segments (one core); it does not include the temperature solve.
- Two segments cut short by a workspace restart (halfpipe_fine segment 4, dimple medium segment 3) were rerun from the last written time; their partial logs are not part of the case folders.
- The dimple cell's levels are one step coarser than the straight channels' (s = sqrt(2)^(level-1)), because the cell is 3D.
- Correlations: Gnielinski (1976) with the Petukhov friction factor; Dittus-Boelter with n = 0.4; curvature factor 1 + 3.5 Dh/Dc (Kern 1950); Lehrer (1970) as implemented in Bell's ht library, without the viscosity-ratio correction.
