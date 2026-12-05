# RESULTS: Chmltech Online Journal, Vol. 106, Issue 27

Every number in the paper comes from `results.json`, written by `summarise.py` from the run outputs in `out/`.
The paper source fills its text through named placeholders; this table lists each one used, its value and its source.

| Placeholder | Value | Source |
|---|---|---|
| `app14_32` | 4.46 × 10⁻⁴ | poiseuille.appendix (node lbm_appendix.js H magic; app_o = log4 of the H = 8 / H = 32 error ratio)14_32 |
| `app14_8` | 7.13 × 10⁻³ | poiseuille.appendix (node lbm_appendix.js H magic; app_o = log4 of the H = 8 / H = 32 error ratio)14_8 |
| `app316` | 9 × 10⁻¹³ | poiseuille.appendix (node lbm_appendix.js H magic; app_o = log4 of the H = 8 / H = 32 error ratio)316 |
| `app_o` | 2.00 | poiseuille.appendix (node lbm_appendix.js H magic; app_o = log4 of the H = 8 / H = 32 error ratio)_o |
| `bp_umin` | -0.3886 | reference.botella1000umin |
| `bp_vmax` | 0.3769 | reference.botella1000vmax |
| `bp_vmin` | -0.5271 | reference.botella1000vmin |
| `c1_e128` | −1.41% | cavity.100.runs[N=128] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c1_e32` | +0.20% | cavity.100.runs[N=32] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c1_e64` | −1.16% | cavity.100.runs[N=64] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c1_gci` | 0.07% | cavity.<Re>.richardson_umin.gci_fine |
| `c1_rerra` | 1.5% | cavity.<Re>.richardson_umin (Celik et al. 2008)erra |
| `c1_rext` | -0.2140 | cavity.<Re>.richardson_umin (Celik et al. 2008)ext |
| `c1_rp` | 2.5 | cavity.<Re>.richardson_umin (Celik et al. 2008)p |
| `c1_u128` | -0.2139 | cavity.100.runs[N=128] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c1_u32` | -0.2105 | cavity.100.runs[N=32] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c1_u64` | -0.2133 | cavity.100.runs[N=64] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s) |
| `c2N` | 128 | grid sizes of the cavity runs |
| `c2N0` | 64 | grid sizes of the cavity runs |
| `c2_cpu128` | 4.2 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_cpu64` | 0.5 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_cpu96` | 1.5 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_eu128` | +0.51% | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_eu64` | +3.15% | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_eu96` | +1.11% | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_eua128` | 0.51% | derived in paper_v106_i27.py |
| `c2_eua64` | 3.15% | derived in paper_v106_i27.py |
| `c2_evn128` | +0.65% | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_evn64` | +3.85% | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_evn96` | +1.33% | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_evx128` | −0.58% | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_evx64` | −3.46% | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_evx96` | −1.25% | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_gci` | 0.71% | cavity.<Re>.richardson_umin.gci_fine |
| `c2_ord` | 2.6 and 2.7 | cavity.<Re>.orders[].umin |
| `c2_rerr` | −0.05% | cavity.<Re>.richardson_umin (Celik et al. 2008)err |
| `c2_rerra` | 0.05% | cavity.<Re>.richardson_umin (Celik et al. 2008)erra |
| `c2_rext` | -0.3888 | cavity.<Re>.richardson_umin (Celik et al. 2008)ext |
| `c2_rp` | 2.5 | cavity.<Re>.richardson_umin (Celik et al. 2008)p |
| `c2_t128` | 150 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_t64` | 150 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_t96` | 150 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_tau128` | 0.5384 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_tau64` | 0.5192 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_tau96` | 0.5288 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_u128` | -0.3866 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_u64` | -0.3763 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_u96` | -0.3843 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_vn128` | -0.5236 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_vn64` | -0.5068 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_vn96` | -0.5201 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `c2_vx128` | 0.3748 | cavity.1000.runs[N=128] (errors vs Botella & Peyret; cpu in min) |
| `c2_vx64` | 0.3639 | cavity.1000.runs[N=64] (errors vs Botella & Peyret; cpu in min) |
| `c2_vx96` | 0.3722 | cavity.1000.runs[N=96] (errors vs Botella & Peyret; cpu in min) |
| `cav_chg` | 3 × 10⁻⁶ | derived in paper_v106_i27.py |
| `cpu_total` | 1.8 | cpu_total_s / 3600, runs_total |
| `d6_pass` | 200 | derived in paper_v106_i27.py |
| `dc_cd` | 1.522 | reference.dc40 (Dennis & Chang 1970)cd |
| `dc_lw` | 2.345 | reference.dc40 (Dennis & Chang 1970)lw |
| `eoi64` | 1.7 | derived in paper_v106_i27.py |
| `fit_n` | 16 | poiseuille.offset_fit (least-squares line of offset x H against the magic parameter)n |
| `fit_slope` | 1.341 | poiseuille.offset_fit (least-squares line of offset x H against the magic parameter)slope |
| `fit_zero` | 0.1870 | poiseuille.offset_fit (least-squares line of offset x H against the magic parameter)zero |
| `gbl_cd` | 1.493 | derived in paper_v106_i27.py |
| `gbl_lw` | 2.236 | derived in paper_v106_i27.py |
| `ghia_cubic` | -0.2110 | derived in paper_v106_i27.py |
| `ghia_umin` | -0.2109 | reference.ghia100_umin |
| `h16_a0` | 0.40 | derived in paper_v106_i27.py |
| `h16_a1` | 0.52 | derived in paper_v106_i27.py |
| `h16_ac` | 0.30 | derived in paper_v106_i27.py |
| `h16_st_hi` | 0.173 | derived in paper_v106_i27.py |
| `h16_st_lo` | 0.170 | derived in paper_v106_i27.py |
| `h16l_aend` | 2.0 | derived in paper_v106_i27.py |
| `h16l_from` | 180 | derived in paper_v106_i27.py |
| `h16l_st2` | 0.29 | derived in paper_v106_i27.py |
| `halfu` | 0.12% | derived in paper_v106_i27.py |
| `l160_pass` | 670 | live_long (Re 160, 1,000-pass run) |
| `live160_tau_next` | 0.5150 | derived in paper_v106_i27.py |
| `live_n` | 12 | derived in paper_v106_i27.py |
| `live_tau150` | 0.5200 | 3 x 0.1 x 10 / 150 + 0.5 |
| `m_ma02` | 0.346 | mach (fit u_min = a + b U^2 on four lid speeds; m_k = b / 3 / |a|; m_d* = dev_from_limit)ma02 |
| `m_maxdev` | 0.02% | mach (fit u_min = a + b U^2 on four lid speeds; m_k = b / 3 / |a|; m_d* = dev_from_limit)maxdev |
| `m_rho02` | 76.9% | mach (fit u_min = a + b U^2 on four lid speeds; m_k = b / 3 / |a|; m_d* = dev_from_limit)rho02 |
| `of_errs` | 17.88%, 4.46%, 1.27%, 0.34% | cavity.openfoam_part3 (content/cfd/part3/results.json meshes)errs |
| `of_list` | 20 × 20, 40 × 40, 80 × 80, 160 × 160 | cavity.openfoam_part3 (content/cfd/part3/results.json meshes)list |
| `of_ord` | 2.0, 1.8, 1.9 | cavity.openfoam_part3 (content/cfd/part3/results.json meshes)ord |
| `ofi128` | 0.52% | derived in paper_v106_i27.py |
| `ofi64` | 1.9% | derived in paper_v106_i27.py |
| `ol_e128` | +4.05% | derived in paper_v106_i27.py |
| `ol_e64` | +9.90% | derived in paper_v106_i27.py |
| `ol_e96` | +5.77% | derived in paper_v106_i27.py |
| `ol_ord` | 1.3 and 1.2 | derived in paper_v106_i27.py |
| `p16_off` | 0.0053 | mean poiseuille.m14.offset_times_H / 16 |
| `p16_w` | 0.07% | 2 x mean offset_times_H / 16 / 16 |
| `p_ratio3232` | 73 | poiseuille.m14.runs[H=32].l2 / poiseuille.m316.runs[H=32].l2 |
| `p_ratio816` | 67 | poiseuille.m14.runs[H=8].l2 / poiseuille.m316.runs[H=8].l2 |
| `pbgk_e16` | 1.2 × 10⁻³ | poiseuille.bgk.runs[H=16].l2 (RMS profile error over RMS exact speed) |
| `pbgk_e32` | 2.5 × 10⁻⁴ | poiseuille.bgk.runs[H=32].l2 (RMS profile error over RMS exact speed) |
| `pbgk_e8` | 4.8 × 10⁻³ | poiseuille.bgk.runs[H=8].l2 (RMS profile error over RMS exact speed) |
| `pg_cd` | 1.33 | reference.pg07_Cd100 (Posdziech & Grundmann 2007) |
| `pm14_e16` | 7.9 × 10⁻⁴ | poiseuille.m14.runs[H=16].l2 (RMS profile error over RMS exact speed) |
| `pm14_e32` | 2.0 × 10⁻⁴ | poiseuille.m14.runs[H=32].l2 (RMS profile error over RMS exact speed) |
| `pm14_e8` | 3.1 × 10⁻³ | poiseuille.m14.runs[H=8].l2 (RMS profile error over RMS exact speed) |
| `pm14_o` | 1.95 and 1.98 | poiseuille.m14.order_l2 (log2 of successive error ratios) |
| `pm14_off` | 0.0840 | mean of poiseuille.m14.offset_times_H (fitted parabola width minus H, halved, times H) |
| `pm316_e16` | 8.1 × 10⁻⁶ | poiseuille.m316.runs[H=16].l2 (RMS profile error over RMS exact speed) |
| `pm316_e32` | 2.7 × 10⁻⁶ | poiseuille.m316.runs[H=32].l2 (RMS profile error over RMS exact speed) |
| `pm316_e8` | 4.5 × 10⁻⁵ | poiseuille.m316.runs[H=8].l2 (RMS profile error over RMS exact speed) |
| `pm316_rho` | 5.87% | max poiseuille.m316.runs.rho_dev_max |
| `pois_chg` | 3 × 10⁻⁵ | derived in paper_v106_i27.py |
| `runs_total` | 94 | cpu_total_s / 3600, runs_total |
| `st_Ds` | 6, 8, 10, 12, 16 | stability (400 passes, unstable if |u| > 0.6 or not finite)Ds |
| `st_Res` | 50, 100, 150, 160, 200, 300, 400 | stability (400 passes, unstable if |u| > 0.6 or not finite)Res |
| `st_bad` | 17 | stability (400 passes, unstable if |u| > 0.6 or not finite)bad |
| `st_badlist` | D = 6 from Re 100; D = 8 from Re 150; D = 10 and 12 from Re 200; D = 16 from Re 300 | stability (400 passes, unstable if |u| > 0.6 or not finite)badlist |
| `st_d10_ok` | 50, 100, 150, 160 | stability (400 passes, unstable if |u| > 0.6 or not finite)d10_ok |
| `st_n` | 31 | stability (400 passes, unstable if |u| > 0.6 or not finite)n |
| `st_taumax_bad` | 0.5180 | stability (400 passes, unstable if |u| > 0.6 or not finite)taumax_bad |
| `st_taumin_ok` | 0.5188 | stability (400 passes, unstable if |u| > 0.6 or not finite)taumin_ok |
| `tb0` | 9.3 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d) |
| `tb0_flow` | 14.0 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_flow |
| `tb0_grid` | 120 × 48 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_grid |
| `tb0_ms` | 0.62 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_ms |
| `tb0_spf` | 14 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_spf |
| `tb1` | 7.3 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d) |
| `tb1_flow` | 2.4 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_flow |
| `tb1_grid` | 200 × 80 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_grid |
| `tb1_ms` | 2.19 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_ms |
| `tb1_spf` | 4 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_spf |
| `tb2` | 7.9 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d) |
| `tb2_flow` | 0.3 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_flow |
| `tb2_grid` | 400 × 160 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_grid |
| `tb2_ms` | 8.15 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_ms |
| `tb2_spf` | 1 | throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)_spf |
| `tn0` | 8.4 | throughput_node.runs (node cases.js throughput) |
| `tn0_grid` | 120 × 48 | throughput_node.runs (node cases.js throughput)_grid |
| `tn1` | 7.2 | throughput_node.runs (node cases.js throughput) |
| `tn1_grid` | 200 × 80 | throughput_node.runs (node cases.js throughput)_grid |
| `tn2` | 7.6 | throughput_node.runs (node cases.js throughput) |
| `tn2_grid` | 400 × 160 | throughput_node.runs (node cases.js throughput)_grid |
| `ts14_hi` | 0.0953 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)hi |
| `ts14_lo` | 0.0830 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)lo |
| `ts_taus` | 0.55, 0.6, 0.8, 1, 1.5 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5) |
| `tsbg_hi` | 1.088 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)hi |
| `tsbg_lo` | -0.256 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)lo |
| `tsbg_maxpc` | 0.8% | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)maxpc |
| `tsbg_maxtau` | 1.5 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)maxtau |
| `tsbg_maxwidth` | 0.136 | poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)maxwidth |
| `w_st` | 0.1643 | reference.w88_St100 (Williamson 1988 fit) |
| `y100_cd_d12_h16` | 1.476 | cylinder.100.runs[cyl_Re100_d12_h16] (cpu in min) |
| `y100_cd_d12_h8` | 1.538 | cylinder.100.runs[cyl_Re100_d12_h8] (cpu in min) |
| `y100_cd_d16_h8` | 1.602 | cylinder.100.runs[cyl_Re100_d16_h8] (cpu in min) |
| `y100_cdsd` | 0.017 | cylinder.100.runs[cyl_Re100_D12_H8].Cd_sd / ClAmp |
| `y100_cl` | 0.37 | cylinder.100.runs[cyl_Re100_D12_H8].Cd_sd / ClAmp |
| `y100_gcd` | +4.1% | cylinder.100.grid_change_D12_to_D16cd |
| `y100_gst` | −0.5% | cylinder.100.grid_change_D12_to_D16st |
| `y100_rcd` | 1.47 | derived in paper_v106_i27.py |
| `y100_rcd_vs` | +11% | derived in paper_v106_i27.py |
| `y100_st_d12_h16` | 0.1730 | cylinder.100.runs[cyl_Re100_d12_h16] (cpu in min) |
| `y100_st_d12_h8` | 0.1824 | cylinder.100.runs[cyl_Re100_d12_h8] (cpu in min) |
| `y100_st_d16_h8` | 0.1815 | cylinder.100.runs[cyl_Re100_d16_h8] (cpu in min) |
| `y100_zcd` | 1.413 | cylinder.100.zero_blockage (2 v(B=1/16) - v(B=1/8))cd |
| `y100_zcd_vs` | +6.2% | cylinder.100.zero_blockage (2 v(B=1/16) - v(B=1/8))cd_vs |
| `y100_zst` | 0.1635 | cylinder.100.zero_blockage (2 v(B=1/16) - v(B=1/8))st |
| `y100_zst_vs` | −0.5% | cylinder.100.zero_blockage (2 v(B=1/16) - v(B=1/8))st_vs |
| `y40_cd_d12_h16` | 1.731 | cylinder.40.runs[cyl_Re40_d12_h16] (cpu in min) |
| `y40_cd_d12_h8` | 1.877 | cylinder.40.runs[cyl_Re40_d12_h8] (cpu in min) |
| `y40_cd_d16_h8` | 1.914 | cylinder.40.runs[cyl_Re40_d16_h8] (cpu in min) |
| `y40_gcd` | +1.9% | cylinder.40.grid_change_D12_to_D16cd |
| `y40_glw` | +7.2% | cylinder.40.grid_change_D12_to_D16lw |
| `y40_lw_d12_h16` | 2.30 | cylinder.40.runs[cyl_Re40_d12_h16] (cpu in min) |
| `y40_lw_d12_h8` | 2.08 | cylinder.40.runs[cyl_Re40_d12_h8] (cpu in min) |
| `y40_lw_d16_h8` | 2.22 | cylinder.40.runs[cyl_Re40_d16_h8] (cpu in min) |
| `y40_rcd` | 1.62 | derived in paper_v106_i27.py |
| `y40_rlw` | 2.71 | derived in paper_v106_i27.py |
| `y40_zcd` | 1.586 | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))cd |
| `y40_zcd_vs` | +4.2% | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))cd_vs |
| `y40_zcd_vsg` | +6.2% | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))cd_vsg |
| `y40_zlw` | 2.530 | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))lw |
| `y40_zlw_vs` | +7.9% | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))lw_vs |
| `y40_zlw_vsg` | +13.2% | cylinder.40.zero_blockage (2 v(B=1/16) - v(B=1/8))lw_vsg |

## Runs

| Case | CPU s | Key result |
|---|---|---|
| browser_perf | 0 | 120x48: 9.3 Mnups; 200x80: 7.3 Mnups; 400x160: 7.9 Mnups |
| cav_Re1000_N128 | 249 | N 128, U 0.1: u min -0.38657, 150 lid passes |
| cav_Re1000_N64 | 27 | N 64, U 0.1: u min -0.37634, 150 lid passes |
| cav_Re1000_N64_U0.05 | 77 | N 64, U 0.05: u min -0.37590, 150 lid passes |
| cav_Re1000_N96 | 92 | N 96, U 0.1: u min -0.38426, 150 lid passes |
| cav_Re100_N128 | 120 | N 128, U 0.1: u min -0.21387, 82 lid passes |
| cav_Re100_N128_f64 | 156 | N 128, U 0.1: u min -0.21387, 100 lid passes |
| cav_Re100_N128_minT | 219 | N 128, U 0.1: u min -0.21387, 106 lid passes |
| cav_Re100_N32 | 10 | N 32, U 0.1: u min -0.21048, 400 lid passes |
| cav_Re100_N64 | 26 | N 64, U 0.1: u min -0.21335, 141 lid passes |
| cavold_Re1000_N128 | 201 |  |
| cavold_Re1000_N64 | 27 |  |
| cavold_Re1000_N96 | 90 |  |
| cyl_Re100_D12_H16 | 93 | Cd 1.4755, St 0.1730 |
| cyl_Re100_D12_H16_long | 189 | Cd 1.4728, St 0.1728 |
| cyl_Re100_D12_H8 | 47 | Cd 1.5385, St 0.1824 |
| cyl_Re100_D16_H8 | 110 | Cd 1.6020, St 0.1815 |
| cyl_Re40_D12_H16 | 74 | Cd 1.7315, Lw/D 2.302721427847144 |
| cyl_Re40_D12_H8 | 38 | Cd 1.8771, Lw/D 2.0751930833014485 |
| cyl_Re40_D16_H8 | 87 | Cd 1.9136, Lw/D 2.2236249834964408 |
| live_all_cav_N48_Re400 | 44 |  |
| live_all_chan_H14_Re10 | 38 |  |
| live_all_cyl_d8_Re100 | 23 |  |
| live_cav_N64_Re100 | 73 |  |
| live_cav_N64_Re1000 | 71 |  |
| live_cav_N64_Re400 | 104 |  |
| live_chan_H20_Re10 | 158 |  |
| live_chan_H20_Re20 | 79 |  |
| live_chan_H20_Re5 | 316 |  |
| live_cyl_d10_Re100 | 45 |  |
| live_cyl_d10_Re150 | 157 |  |
| live_cyl_d10_Re20 | 45 |  |
| long_cyl_d10_Re160 | 79 |  |
| mach_U0.025 | 287 | N 64, U 0.025: u min -0.21336, 400 lid passes |
| mach_U0.05 | 62 | N 64, U 0.05: u min -0.21336, 170 lid passes |
| mach_U0.1 | 26 | N 64, U 0.1: u min -0.21335, 141 lid passes |
| mach_U0.2 | 26 | N 64, U 0.2: u min -0.21340, 289 lid passes |
| p1live_all_airfoil_Re160 | 65 |  |
| p1live_all_cylinder_Re160 | 66 |  |
| p1live_all_plate_Re160 | 64 |  |
| p1live_all_square_Re160 | 64 |  |
| p1live_main_airfoil_Re160 | 121 |  |
| p1live_main_cylinder_Re160 | 122 |  |
| p1live_main_plate_Re160 | 102 |  |
| p1live_main_square_Re160 | 124 |  |
| pois_H16_bgk | 20 | H 16, magic 0.0900, tau 0.8: L2 1.228e-03, wall offset -0.00810 |
| pois_H16_m14 | 14 | H 16, magic 0.2500, tau 0.8: L2 7.902e-04, wall offset 0.00523 |
| pois_H16_m316 | 2 | H 16, magic 0.1875, tau 0.8: L2 8.143e-06, wall offset 0.00004 |
| pois_H32_bgk | 259 | H 32, magic 0.0900, tau 0.8: L2 2.535e-04, wall offset -0.00332 |
| pois_H32_m14 | 24 | H 32, magic 0.2500, tau 0.8: L2 2.002e-04, wall offset 0.00262 |
| pois_H32_m316 | 27 | H 32, magic 0.1875, tau 0.8: L2 2.735e-06, wall offset 0.00001 |
| pois_H8_bgk | 1 | H 8, magic 0.0900, tau 0.8: L2 4.763e-03, wall offset -0.01616 |
| pois_H8_m14 | 0 | H 8, magic 0.2500, tau 0.8: L2 3.058e-03, wall offset 0.01055 |
| pois_H8_m316 | 1 | H 8, magic 0.1875, tau 0.8: L2 4.541e-05, wall offset 0.00014 |
| pois_tau0.55_bgk | 121 | H 16, magic 0.0025, tau 0.55: L2 2.431e-03, wall offset -0.01599 |
| pois_tau0.55_m14 | 85 | H 16, magic 0.2500, tau 0.55: L2 7.832e-04, wall offset 0.00518 |
| pois_tau0.6_bgk | 61 | H 16, magic 0.0100, tau 0.6: L2 2.242e-03, wall offset -0.01475 |
| pois_tau0.6_m14 | 42 | H 16, magic 0.2500, tau 0.6: L2 7.883e-04, wall offset 0.00522 |
| pois_tau0.8_bgk | 14 | H 16, magic 0.0900, tau 0.8: L2 1.228e-03, wall offset -0.00810 |
| pois_tau0.8_m14 | 14 | H 16, magic 0.2500, tau 0.8: L2 7.902e-04, wall offset 0.00523 |
| pois_tau1.5_bgk | 4 | H 16, magic 1.0000, tau 1.5: L2 1.007e-02, wall offset 0.06799 |
| pois_tau1.5_m14 | 6 | H 16, magic 0.2500, tau 1.5: L2 9.033e-04, wall offset 0.00596 |
| pois_tau1_bgk | 1 | H 16, magic 0.2500, tau 1: L2 8.106e-04, wall offset 0.00537 |
| pois_tau1_m14 | 1 | H 16, magic 0.2500, tau 1: L2 8.106e-04, wall offset 0.00537 |
| stab_D10_Re100 | 41 | tau 0.5300: stable |
| stab_D10_Re150 | 46 | tau 0.5200: stable |
| stab_D10_Re160 | 55 | tau 0.5188: stable |
| stab_D10_Re200 | 3 | tau 0.5150: diverged at step 2650 |
| stab_D10_Re300 | 1 | tau 0.5100: diverged at step 1200 |
| stab_D10_Re400 | 1 | tau 0.5075: diverged at step 700 |
| stab_D10_Re50 | 41 | tau 0.5600: stable |
| stab_D12_Re100 | 111 | tau 0.5360: stable |
| stab_D12_Re150 | 76 | tau 0.5240: stable |
| stab_D12_Re200 | 28 | tau 0.5180: diverged at step 11800 |
| stab_D12_Re300 | 3 | tau 0.5120: diverged at step 1550 |
| stab_D12_Re400 | 3 | tau 0.5090: diverged at step 1100 |
| stab_D12_Re50 | 111 | tau 0.5720: stable |
| stab_D16_Re100 | 172 | tau 0.5480: stable |
| stab_D16_Re150 | 186 | tau 0.5320: stable |
| stab_D16_Re200 | 188 | tau 0.5240: stable |
| stab_D16_Re300 | 14 | tau 0.5160: diverged at step 3550 |
| stab_D16_Re400 | 6 | tau 0.5120: diverged at step 1500 |
| stab_D16_Re50 | 194 | tau 0.5960: stable |
| stab_D6_Re100 | 4 | tau 0.5180: diverged at step 12050 |
| stab_D6_Re150 | 1 | tau 0.5120: diverged at step 1550 |
| stab_D6_Re200 | 1 | tau 0.5090: diverged at step 1050 |
| stab_D6_Re300 | 0 | tau 0.5060: diverged at step 350 |
| stab_D6_Re400 | 0 | tau 0.5045: diverged at step 250 |
| stab_D6_Re50 | 11 | tau 0.5360: stable |
| stab_D8_Re100 | 33 | tau 0.5240: stable |
| stab_D8_Re150 | 3 | tau 0.5160: diverged at step 3500 |
| stab_D8_Re200 | 2 | tau 0.5120: diverged at step 1550 |
| stab_D8_Re300 | 1 | tau 0.5080: diverged at step 1000 |
| stab_D8_Re400 | 1 | tau 0.5060: diverged at step 450 |
| stab_D8_Re50 | 22 | tau 0.5480: stable |
| throughput | 0 | 120x48: 8.4 Mnups; 200x80: 7.2 Mnups; 400x160: 7.6 Mnups |

Total: 94 runs, 1.76 CPU-hours (Node, one core each, shared two-core server).
