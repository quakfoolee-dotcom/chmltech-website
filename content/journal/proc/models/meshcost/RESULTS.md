# Values in the paper (Vol. 106, Issue 31) and their sources

Every `<<name>>` in paper_v106_i31.py is filled from results.json (summarise.py) as below. Rows with long
table text are shortened.

| Name | Value | Source |
|---|---|---|
| `cav_rows` | / 20 / 400 / 17.9%, 0.2 s / 16.9%, 0.2 s / 60.4%, 0.1 s / / 40 / 1,600 / 4.46%, 0.8 s /... | results.json |
| `cost2d` | 3.8 | results.json |
| `cost3d` | 39 | 2^(D·α/p) with D = 3, p = 1 (reactor α); 4^α (uniform cavity α) |
| `cost_rows` | / Cavity, packed toward the walls / 0.3 s / 0.5 s / 1.9 s / / Cavity, uniform / 0.4 s /... | results.json |
| `cov1_gmin` | 634% | results.json |
| `cov1_n` | 9 | results.json |
| `cov1_p0` | three | results.json |
| `cov2_n` | 18 | results.json |
| `cov2_ok` | 17 | results.json |
| `cov_max` | 1.01 | cavity.coverage and cavity.triplets (GCI against the true error) |
| `cov_miss` | 1 | cavity.coverage and cavity.triplets (GCI against the true error) |
| `cov_n` | 27 | cavity.coverage and cavity.triplets (GCI against the true error) |
| `cov_ok` | 26 | cavity.coverage and cavity.triplets (GCI against the true error) |
| `desk_rows` | / Cavity, packed toward the walls, 640 × 640 / 409,600 / 4.6 h / 0.5 / u min −0.38854, ... | desktop_plan |
| `desktop_text` | The jacket's level-4 mesh has 256,000 cells; the reactor's cell count is an estimate, s... | desktop_plan |
| `dk_gw640_c` | 409,600 | desktop_plan |
| `dk_gw640_m` | 0.5 | desktop_plan |
| `dk_gw640_pred` | u min −0.38854, 0.007% from the benchmark | desktop_plan |
| `dk_gw640_t` | 4.6 h | desktop_plan |
| `dk_hp_L4_c` | 256,000 | desktop_plan |
| `dk_hp_L4_m` | 4.3 | desktop_plan |
| `dk_hp_L4_pred` | h about 5,922 W/m²K | desktop_plan |
| `dk_hp_L4_t` | 1.1 h | desktop_plan |
| `dk_lu640_c` | 409,600 | desktop_plan |
| `dk_lu640_m` | 0.5 | desktop_plan |
| `dk_lu640_pred` | u min −0.38850, 0.019% from the benchmark | desktop_plan |
| `dk_lu640_t` | 4.4 h | desktop_plan |
| `dk_pbt_xfine_c` | 1.32 million | desktop_plan |
| `dk_pbt_xfine_m` | 2.3 | desktop_plan |
| `dk_pbt_xfine_pred` | Np about 1.225 | desktop_plan |
| `dk_pbt_xfine_t` | 12.8 h | desktop_plan |
| `ext_a` | 6,349 | results.json |
| `ext_b` | 6,084 | results.json |
| `ext_c` | 6,128 | results.json |
| `g_cells_hi` | 40,672 | results.json |
| `g_cells_lo` | 29,440 | results.json |
| `g_gr` | 1.122 | results.json |
| `g_h0` | 5,635 | results.json |
| `g_h1` | 5,882 | results.json |
| `g_rise` | 4.4% | results.json |
| `gw160_c` | 25,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw160_e` | 0.11% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw160_frac` | an eighteenth | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw160_it` | 2,277 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw160_t` | 61 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw20_c` | 400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw20_e` | 16.9% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw20_it` | 575 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw20_t` | 0.2 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw320_c` | 102,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw320_e` | 0.02% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw320_it` | 6,952 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw320_t` | 17 min | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw40_c` | 1,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw40_e` | 3.03% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw40_it` | 571 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw40_t` | 0.8 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw80_c` | 6,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw80_e` | 0.53% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw80_it` | 544 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw80_t` | 3.1 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `gw_1` | 1.9 s | summary.cost_rows (cavity.cpu_for, or projected) |
| `gw_alpha` | 2.1 | cavity.cost_fit.<family>.slope (CPU ∝ cells^α, meshes of 80² and finer) |
| `gw_ext` | −0.38856 | cavity.triplets, finest triplet of the family (u min) |
| `gw_exterr` | 0.003% | cavity.triplets, finest triplet of the family (u min) |
| `gw_ferr` | 0.024% | cavity.triplets, finest triplet of the family (u min) |
| `gw_fgci` | 0.026% | cavity.triplets, finest triplet of the family (u min) |
| `gw_lu_1` | 6 | summary.cost_rows (cavity.cpu_for, or projected) |
| `gw_phi` | 2.5 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `gw_plo` | 2.2 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `gw_study` | 1.06 | cavity.study_cost |
| `hpL0_c` | 16,000 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_dp` | 356.3 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_f` | 6.0 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_h` | 5,608 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_t` | 63 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_tt` | 1.3 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL0_y` | 0.31 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_c` | 31,944 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_dp` | 360.6 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_f` | 4.2 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_h` | 5,717 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_t` | 2.5 min | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_tt` | 3.6 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL1_y` | 0.22 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_c` | 64,000 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_dp` | 363.8 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_f` | 3.0 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_h` | 5,801 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_t` | 6.5 min | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_tt` | 10 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL2_y` | 0.16 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_c` | 128,776 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_dp` | 365.9 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_f` | 2.1 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_h` | 5,868 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_t` | 21 min | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_tt` | 25 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpL3_y` | 0.11 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_c` | 8,008 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_dp` | 353.2 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_f` | 8.5 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_h` | 5,481 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_t` | 29 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_tt` | 0.5 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hpLm1_y` | 0.43 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_alpha` | 1.5 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_bestnames` | 1, 2, 3 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_c_list` | 8,008, 16,000, 31,944, 64,000, 128,776 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_dpL` | 3.6% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_dpext` | 370.2 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_dpgci` | 1.5% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_dpgci3` | 3.5% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_dpp` | 1.15 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_ext` | 6,128 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_ext_gn` | +2.4% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_fine_gn` | −2.0% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_finec` | 128,776 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_fined` | −4.2% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_fineh` | 5,868 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_finest` | L3 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_finet` | 21 min | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_gci` | 5.5% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_gci3` | 13% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_gn` | 5,986 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_hL` | 7.1% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_i26_same` | the same | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_mon_pct` | 16% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_ncase` | 5 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_ncase_w` | five | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_p` | 0.66 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_plist` | 0.46, 0.75, 0.66 | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_rows` | / −1 / 8,008 / 8.5 / 0.43 / 5,481 / 353.2 / 29 s (6.4 s) / 0.5 s / / 0 (Issue 26 coarse... | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_study_pct` | 43% | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_tt_hi` | 25 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `hp_tt_lo` | 0.5 s | halfpipe.L, halfpipe.triplets, halfpipe.best, halfpipe.correlations, halfpipe.cost_fit |
| `jh1_mid` | 23 days | results.json |
| `jh_1` | 23 days | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `jh_10` | 35 s | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `jh_5` | 9.1 min | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `l3_c` | 128,776 | results.json |
| `l3_h` | 5,868 | results.json |
| `l3_settle` | 13 min | results.json |
| `l3_t` | 21 min | results.json |
| `lu160_c` | 25,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu160_e` | 0.34% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu160_it` | 3,231 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu160_t` | 73 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu20_c` | 400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu20_e` | 17.9% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu20_it` | 606 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu20_t` | 0.2 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu320_c` | 102,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu320_e` | 0.09% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu320_it` | 9,682 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu320_t` | 18 min | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu40_c` | 1,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu40_e` | 4.46% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu40_it` | 653 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu40_t` | 0.8 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu80_c` | 6,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu80_e` | 1.27% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu80_it` | 1,232 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu80_t` | 6.8 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `lu_1` | 11 s | summary.cost_rows (cavity.cpu_for, or projected) |
| `lu_alpha` | 1.8 | cavity.cost_fit.<family>.slope (CPU ∝ cells^α, meshes of 80² and finer) |
| `lu_ext` | −0.38860 | cavity.triplets, finest triplet of the family (u min) |
| `lu_exterr` | 0.007% | cavity.triplets, finest triplet of the family (u min) |
| `lu_ferr` | 0.089% | cavity.triplets, finest triplet of the family (u min) |
| `lu_fgci` | 0.12% | cavity.triplets, finest triplet of the family (u min) |
| `lu_fns` | 80, 160 and 320 | cavity.triplets, finest triplet of the family (u min) |
| `lu_fp` | 1.87 | cavity.triplets, finest triplet of the family (u min) |
| `lu_phi` | 2.0 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `lu_plo` | 1.8 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `lu_step` | 13 | 2^(D·α/p) with D = 3, p = 1 (reactor α); 4^α (uniform cavity α) |
| `lu_study` | 1.07 | cavity.study_cost |
| `lu_study_pct` | 7% | cavity.study_cost |
| `mem_hpL3` | 0.27 | results.json |
| `mem_lu320` | 0.16 | results.json |
| `mem_thL3` | 2.0 | results.json |
| `miss_list` | uniform 20–80, u min: error 1.27% against a GCI of 1.26% | cavity.coverage and cavity.triplets (GCI against the true error) |
| `miss_text` | The one miss was small: uniform 20–80, u min: error 1.27% against a GCI of 1.26%. | cavity.coverage and cavity.triplets (GCI against the true error) |
| `n50_g0` | 6 | results.json |
| `n50_g4` | 14 | results.json |
| `n50_w0` | 6 | results.json |
| `n50_w4` | 12 | results.json |
| `near_gw` | five | results.json |
| `nmax` | 320 | cavity.reference; largest mesh run |
| `pt_cav` | 0.017% | results.json |
| `pt_gw` | 0.012% | results.json |
| `pt_hp` | 0.043% | results.json |
| `pt_hp_act` | 5,868 | results.json |
| `pt_hp_pred` | 5,866 | results.json |
| `pt_lu` | 0.017% | results.json |
| `ref_umin` | −0.3885698 | cavity.reference; largest mesh run |
| `rep160` | 73 s | cavity.families.lu[80, 160].cpu_s against Part 3's 6.29 s and 86.67 s |
| `rep80` | 6.8 s | cavity.families.lu[80, 160].cpu_s against Part 3's 6.29 s and 86.67 s |
| `rep_noise` | 16% | cavity.families.lu[80, 160].cpu_s against Part 3's 6.29 s and 86.67 s |
| `rn_1` | 4 years | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `rn_10` | 12 min | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `rn_5` | 6.5 h | summary.cost_rows (interpolated, or projected beyond the finest mesh) |
| `rx_alpha` | 1.5 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_bg` | 917,280 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_c1` | 72,891 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_c2` | 198,197 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_c3` | 503,510 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_c_ratio` | 2.5 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_e1` | 60% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_e3` | 76% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_eps_p` | 0.11 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_ext` | 1.28 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_gci` | 8.0% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_gci3` | 19% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_it2` | 2,750 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_it3` | 4,750 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_next_c` | 1.3 million | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_next_np` | 1.225 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_next_t` | 12.8 h | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_np1` | 1.137 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_np2` | 1.177 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_np3` | 1.205 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_nq1` | 0.828 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_nq2` | 0.834 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_nq21` | 0.7% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_nq3` | 0.844 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_nq32` | 1.3% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_p` | 0.98 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_ratio` | 1.38 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_rows` | / Coarse / 72,891 / 2,500 / 7.6 min / 1.137 / 0.828 / 60% / / Medium / 198,197 / 2,750 ... | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_study_pct` | 25% | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_t1` | 7.6 min | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_t2` | 29 min | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_t3` | 2.5 h | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `rx_t_ratio` | 5.2 | reactor.runs (Issue 24), reactor.gci, reactor.next, reactor.cost_fit |
| `up160_c` | 25,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up160_e` | 16.9% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up160_it` | 2,288 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up160_t` | 53 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up1_hi` | 6 years | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up1_lo` | 74 days | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up1_mid` | 604 days | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up1_p1` | 74 days | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up20_c` | 400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up20_e` | 60.4% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up20_it` | 178 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up20_t` | 0.1 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up320_c` | 102,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up320_e` | 9.62% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up320_it` | 8,057 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up320_t` | 14 min | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up40_c` | 1,600 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up40_e` | 44.2% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up40_it` | 230 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up40_t` | 0.2 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up80_c` | 6,400 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up80_e` | 28.0% | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up80_it` | 676 | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up80_t` | 3.2 s | cavity.families.<family>[n]: err.umin, cpu_s, iterations, cells |
| `up_1` | 604 days | summary.cost_rows (cavity.cpu_for, or projected) |
| `up_10` | 11 min | summary.cost_rows (cavity.cpu_for, or projected) |
| `up_5` | 5.6 h | summary.cost_rows (cavity.cpu_for, or projected) |
| `up_alpha` | 2.0 | cavity.cost_fit.<family>.slope (CPU ∝ cells^α, meshes of 80² and finer) |
| `up_ferr` | 9.6% | cavity.triplets, finest triplet of the family (u min) |
| `up_fgci` | 19% | cavity.triplets, finest triplet of the family (u min) |
| `up_fp` | 0.62 | cavity.triplets, finest triplet of the family (u min) |
| `up_phi` | 0.81 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `up_plo` | 0.45 | cavity.orders.<family> (observed order from the true error of successive meshes) |
| `w4_h` | 5,874 | results.json |
| `w4_l3_cost` | 10 | results.json |
| `w4_t` | 2.0 min | results.json |
| `w_cells` | 31,944 | halfpipe.W and halfpipe.first_cell_fit |
| `w_first1` | +1.4% | halfpipe.W and halfpipe.first_cell_fit |
| `w_gr0` | 1.114 | halfpipe.W and halfpipe.first_cell_fit |
| `w_gr1` | 1.147 | halfpipe.W and halfpipe.first_cell_fit |
| `w_h0` | 5,639 | halfpipe.W and halfpipe.first_cell_fit |
| `w_h1` | 5,874 | halfpipe.W and halfpipe.first_cell_fit |
| `w_halvings` | two | halfpipe.W and halfpipe.first_cell_fit |
| `w_hi` | 6.0 | halfpipe.W and halfpipe.first_cell_fit |
| `w_lo` | 1.5 | halfpipe.W and halfpipe.first_cell_fit |
| `w_n` | four | halfpipe.W and halfpipe.first_cell_fit |
| `w_per` | 2.1% | halfpipe.W and halfpipe.first_cell_fit |
| `w_plane` | +0.5% | halfpipe.W and halfpipe.first_cell_fit |
| `w_rise` | 4.2% | halfpipe.W and halfpipe.first_cell_fit |
| `w_step01` | +1.9% | halfpipe.W and halfpipe.first_cell_fit |
| `w_steps` | +1.4%, +1.1%, +1.0%, +0.7% | halfpipe.W and halfpipe.first_cell_fit |
| `w_y0` | 0.31 | halfpipe.W and halfpipe.first_cell_fit |
| `w_y1` | 0.08 | halfpipe.W and halfpipe.first_cell_fit |
| `y50` | 5 | results.json |
