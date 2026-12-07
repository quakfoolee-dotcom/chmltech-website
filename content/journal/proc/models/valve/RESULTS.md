# Results of the valve cavitation study (Vol. 106, Issue 34)

Every number the paper quotes, as filled into its text from `results.json` (written by `summarise.py`).

| Placeholder | Value | Source |
|---|---|---|
| `D` | 52.5 | derived in paper_v106_i34.py from results.json |
| `Db` | 84 | derived in paper_v106_i34.py from results.json |
| `Dp` | 46 | derived in paper_v106_i34.py from results.json |
| `Ds` | 38 | derived in paper_v106_i34.py from results.json |
| `Dstem` | 12 | derived in paper_v106_i34.py from results.json |
| `FF` | 0.957 | derived in paper_v106_i34.py from results.json |
| `FL_band` | 2.3% | derived in paper_v106_i34.py from results.json |
| `FL_hi` | 0.91 | derived in paper_v106_i34.py from results.json |
| `FL_lo` | 0.87 | derived in paper_v106_i34.py from results.json |
| `FL_mesh` | 1.9% | derived in paper_v106_i34.py from results.json |
| `FL_rl` | 1.2% | derived in paper_v106_i34.py from results.json |
| `FL_scheme` | 0.9% | derived in paper_v106_i34.py from results.json |
| `Lc` | 40 | derived in paper_v106_i34.py from results.json |
| `Lt` | 10 | derived in paper_v106_i34.py from results.json |
| `Q` | 14.9 | derived in paper_v106_i34.py from results.json |
| `R1d` | 74 | derived in paper_v106_i34.py from results.json |
| `R2d` | 64 | derived in paper_v106_i34.py from results.json |
| `U` | 1.91 | derived in paper_v106_i34.py from results.json |
| `beta` | 0.5 | derived in paper_v106_i34.py from results.json |
| `callout` | CFD can give a first estimate of a special trim's F_L and choked flow, to be confirmed by test: a single-phase run from the lowest section pressure, and cavitating runs at falling p_2 the way a flow rig measures it. Here the two differed by about <<tr_flsp_vs_abs>> for the trim, and the trim's F_L moved by <<FL_scheme>> with the numerical scheme alone. Do not use steady CFD to say where cavitation starts; use the maker's x_Fz or σ data at the operating travel. | derived in paper_v106_i34.py from results.json |
| `cav_drift` | 0.4% | derived in paper_v106_i34.py from results.json |
| `choke_drift` | 1.2% | derived in paper_v106_i34.py from results.json |
| `conclusions` | - On an ISO 5167-2 orifice plate with a fully developed inlet, steady single-phase CFD gave a discharge coefficient <<od_cvs>> from the standard (<<od_c_bw>> value), <<od_inout>> its uncertainty of about ±<<iso_unc>>; the pressure loss was within <<od_lossvs>>. With a uniform inlet the bias was larger.
- For the orifice, F_L from the cavitating runs (<<oc_FL>>) and from the single-phase vena contracta pressure (<<od_flsp>>) agreed within about 1%, a consistency check between two calculations with the same model; no measured F_L was available.
- For a square-edged globe valve trim at full lift, the cavitating runs gave F_L = <<ll_FL2>> ± <<FL_band>> against a typical 0.90 for a contoured single-port plug; most of that uncertainty is the mesh, as the cavitating runs were coarse only. The discretisation of the turbulence equations moved F_L by <<FL_scheme>> but the trim's K_v by about <<sc_kvvs_abs>> and its σ_i by about <<sc_sigvs_abs>>, so it must be fixed and reported.
- Steady CFD does not predict the onset of cavitation. At full lift it put the lowest mean pressure at the vapour pressure at x = <<xfz_full>>, <<on_lo>> to <<on_hi>> times the 0.2 to 0.35 one maker gives for globe valves at 75% travel; no measured onset data for these geometries were used, and real valves have higher x_Fz at lower travel.
- For sizing, the check that matters for a cold liquid at a moderate pressure drop is the onset of cavitation, from the maker's x_Fz or σ at the operating travel. CFD of this kind is worth running for a first estimate of a special trim's F_L and choked flow, with the numerical scheme and mesh checked and the result confirmed by test. | derived in paper_v106_i34.py from results.json |
| `d` | 26.25 | derived in paper_v106_i34.py from results.json |
| `dp09_500` | 403 | derived in paper_v106_i34.py from results.json |
| `dpch_09` | 404 | derived in paper_v106_i34.py from results.json |
| `dpch_cfd` | 388 | derived in paper_v106_i34.py from results.json |
| `dpch_ll` | 395 | derived in paper_v106_i34.py from results.json |
| `e` | 1 | derived in paper_v106_i34.py from results.json |
| `fric_or` | 0.5% | derived in paper_v106_i34.py from results.json |
| `fric_tr` | 1.5% | derived in paper_v106_i34.py from results.json |
| `full_K` | 9.8 | derived in paper_v106_i34.py from results.json |
| `full_cells` | 48,508 | derived in paper_v106_i34.py from results.json |
| `full_cpmin` | 39% | derived in paper_v106_i34.py from results.json |
| `full_cpu` | 33 | derived in paper_v106_i34.py from results.json |
| `full_it` | 6,000 | derived in paper_v106_i34.py from results.json |
| `full_kv` | 35.2 | derived in paper_v106_i34.py from results.json |
| `full_rmin` | 28.2 | derived in paper_v106_i34.py from results.json |
| `full_sig` | 1.39 | derived in paper_v106_i34.py from results.json |
| `full_sigt` | 1.41 | derived in paper_v106_i34.py from results.json |
| `full_where` | in the core of the large eddy that fills the body chamber behind the disc | derived in paper_v106_i34.py from results.json |
| `full_xfz` | 0.72 | derived in paper_v106_i34.py from results.json |
| `full_xfz_c` | 0.73 | derived in paper_v106_i34.py from results.json |
| `full_xfz_f` | 0.70 | derived in paper_v106_i34.py from results.json |
| `full_xmin` | 44.0 | derived in paper_v106_i34.py from results.json |
| `fv_p1m` | 571 | derived in paper_v106_i34.py from results.json |
| `fv_pminm` | 165 | derived in paper_v106_i34.py from results.json |
| `fv_pminq` | 146 | derived in paper_v106_i34.py from results.json |
| `fv_xm` | 0.51 | derived in paper_v106_i34.py from results.json |
| `fv_xr` | 0.26 | derived in paper_v106_i34.py from results.json |
| `gci_od_sig` | 2.7% | derived in paper_v106_i34.py from results.json |
| `gci_or_kv` | 0.20% | derived in paper_v106_i34.py from results.json |
| `gci_or_sig` | 2.7% | derived in paper_v106_i34.py from results.json |
| `gci_rows` | | Orifice, developed inlet: C, corner taps | 0.6066 | 0.6052 | 0.6043 | 1.6 | 0.6032 | 0.2% |
| Orifice, uniform inlet: C, corner taps | 0.6062 | 0.6045 | 0.6036 | 1.7 | 0.6024 | 0.2% |
| Orifice, developed inlet: pressure loss / corner-tap Δp | 0.728 | 0.727 | 0.727 | settled | — | < 0.1% |
| Orifice, developed inlet: F_L from the vena contracta pressure | 0.850 | 0.850 | 0.850 | settled | — | < 0.1% |
| Orifice, developed inlet: K_v (m³/h) | 20.25 | 20.20 | 20.17 | 1.8 | 20.14 | 0.2% |
| Orifice, developed inlet: σ_i | 1.464 | 1.467 | 1.454 | oscillating | — | 2.7% |
| Trim, full lift: K_v (m³/h) | 34.92 | 35.24 | 35.51 | not converging | — | 2.3% |
| Trim, full lift: σ_i | 1.371 | 1.395 | 1.423 | not converging | — | 5.9% | | derived in paper_v106_i34.py from results.json |
| `gci_tr_kv` | 2.3% | derived in paper_v106_i34.py from results.json |
| `gci_tr_sig` | 5.9% | derived in paper_v106_i34.py from results.json |
| `h_full` | 9.5 | derived in paper_v106_i34.py from results.json |
| `h_half` | 4.75 | derived in paper_v106_i34.py from results.json |
| `h_quarter` | 2.38 | derived in paper_v106_i34.py from results.json |
| `half_K` | 38.8 | derived in paper_v106_i34.py from results.json |
| `half_cells` | 47,212 | derived in paper_v106_i34.py from results.json |
| `half_cpu` | 24 | derived in paper_v106_i34.py from results.json |
| `half_it` | 4,000 | derived in paper_v106_i34.py from results.json |
| `half_kv` | 17.7 | derived in paper_v106_i34.py from results.json |
| `half_rmin` | 23.1 | derived in paper_v106_i34.py from results.json |
| `half_rng` | 0.5% | derived in paper_v106_i34.py from results.json |
| `half_sig` | 1.21 | derived in paper_v106_i34.py from results.json |
| `half_sigt` | 1.22 | derived in paper_v106_i34.py from results.json |
| `half_xfz` | 0.83 | derived in paper_v106_i34.py from results.json |
| `half_xmin` | 10.9 | derived in paper_v106_i34.py from results.json |
| `iec_o_side` | above | derived in paper_v106_i34.py from results.json |
| `iec_o_where` | on the square-root branch | derived in paper_v106_i34.py from results.json |
| `iec_o_x` | 0.70 | derived in paper_v106_i34.py from results.json |
| `iec_t_drift` | 1.8% | derived in paper_v106_i34.py from results.json |
| `iec_t_where` | just past the corner, on the flat branch | derived in paper_v106_i34.py from results.json |
| `iec_t_x` | 0.78 | derived in paper_v106_i34.py from results.json |
| `inc_text` | In the orifice runs there was no vapour at x = <<oc_inc_lo>> and a little at x = <<oc_inc_hi>>, and the single-phase index on the same mesh puts the lowest mean pressure at the vapour pressure at x = 1/σ_i = <<or_xfz_c>>; in the trim the first vapour appeared between x = <<tc_inc_lo>> and <<tc_inc_hi>>, against 1/σ_i = <<full_xfz_c>>. That is a consistency check between two calculations with the same mean-flow model, not evidence that CFD of this kind predicts the onset of cavitation. Cavitation starts in the cores of eddies shed from the sharp edges, where the pressure dips below its mean, and measured onset depends on the size of the restriction [@tullis73]. The 0.39 ρk turbulent fluctuation term changed σ_i by at most <<turb_max>>. No measured onset data were used; the nearest published figure is a valve maker's x_Fz of 0.2 to 0.35 for globe valves larger than 2 in. at about 75% travel [@samson], and only the full-lift trim can be set against it: its mean-flow point, x = <<xfz_full>> on the finest mesh, is <<on_lo>> to <<on_hi>> times those values. The same source notes that x_Fz rises as travel falls, so the half- and quarter-lift values here (x = <<xfz_half>> and <<xfz_quarter>>) have no comparable figure, and a square-edged flat disc without a valve body is not the contoured plug in a real body that the range describes. With those reservations, the mean-flow point read as x_Fz would put the onset of cavitation later than valves of this kind show it. | derived in paper_v106_i34.py from results.json |
| `iso_c` | 0.6089 | derived in paper_v106_i34.py from results.json |
| `iso_d` | 0.6082 | derived in paper_v106_i34.py from results.json |
| `iso_loss` | 0.731 | derived in paper_v106_i34.py from results.json |
| `iso_small` | 0.16% | derived in paper_v106_i34.py from results.json |
| `iso_unc` | 0.7% | derived in paper_v106_i34.py from results.json |
| `it_f` | 8,000 | derived in paper_v106_i34.py from results.json |
| `it_m` | 6,000 | derived in paper_v106_i34.py from results.json |
| `lift_text` | At half lift the lowest mean pressure is at the upstream edge of the disc, where the water turns round it into the body (σ_i = <<half_sig>>), and at quarter lift at the downstream edge of the seat bore, where the water turns outward into the gap (σ_i = <<quarter_sig>>). So the lowest mean pressure moves with the lift and is not always at a wall. | derived in paper_v106_i34.py from results.json |
| `limits_text` | The trim is axisymmetric, on a 5° wedge. A real globe valve body turns the water through an S-shaped passage around the seat, so the flow is not symmetric and the body adds losses and low-pressure corners of its own. The wedge also holds the eddy behind the disc as a steady ring that cannot break up or precess, so the full-lift eddy-core minimum, and the ring where the first vapour forms, may be artefacts of the model. The K_v and F_L found here belong to the trim in a straight pipe, not to a catalogue valve, and only the flat disc plug with flow to open was solved. Steady k–ω SST with wall functions resolves the mean flow, not the shear-layer eddies where real cavitation starts, and the trim's results move by a few per cent with the discretisation (Section 7). The cavitating runs use a homogeneous Schnerr–Sauer mixture with its usual coefficients, with no gas, thermal effects, damage or noise, on the coarse mesh only, at one inlet pressure (500 kPa(a)) and for 0.06 s each, two to five settling time constants, so the flows were still rising slightly and the cavities growing when the runs ended. There is no measurement for either restriction: the orifice plate checks the single-phase method against ISO 5167-2 and found a bias outside the standard's uncertainty, and the trim's F_L is compared only with typical published values for a different plug. The study is for cold water; hot water, hydrocarbons near their boiling point and flashing service (p_2 below p_v) were not modelled. | derived in paper_v106_i34.py from results.json |
| `ll_FL` | 0.889 | derived in paper_v106_i34.py from results.json |
| `ll_FL2` | 0.89 | derived in paper_v106_i34.py from results.json |
| `ll_kv` | 34.9 | derived in paper_v106_i34.py from results.json |
| `ll_kvvs` | −0.1% | derived in paper_v106_i34.py from results.json |
| `ll_p2s` | 350, 250, 60, 30 | derived in paper_v106_i34.py from results.json |
| `ll_qch` | 69.4 | derived in paper_v106_i34.py from results.json |
| `ll_vs09` | −1% | derived in paper_v106_i34.py from results.json |
| `ll_xch` | 0.79 | derived in paper_v106_i34.py from results.json |
| `max_rng` | 0.5% | derived in paper_v106_i34.py from results.json |
| `mesh_text` | Table 3 and Figure 6 give the single-phase mesh study. With the developed inlet, the orifice's discharge coefficient goes <<od_c_c>>, <<od_c_m>> and <<od_c_f>> from the coarse to the fine mesh, converging at order 1.6 to <<od_c_best>> (Section 5). The orifice's minimum-pressure index sits in a few cells at the sharp edge of the bore and does not converge monotonically (GCI <<gci_od_sig>>). For the trim at full lift (medium run converged; fine run's remaining drift extrapolated, a step of <<tail_f>> of the pressure drop; Section 4.3), K_v rose by +0.9% and +0.8% at the two refinements, with no sign of an asymptotic range, so no order can be given; with Roache's safety factor of 3 on the last change its uncertainty is <<gci_tr_kv>>. Its σ_i changed by +1.7% and +2.0%, by about the same amount each time, so it too has no order and an uncertainty of about <<gci_tr_sig>> on the fine mesh. The cavitating runs were made on the coarse mesh, whose K_v is <<tr_kv_cf>> below the fine mesh's. | derived in paper_v106_i34.py from results.json |
| `model_text` | A larger effect than the mesh is the discretisation of the turbulence equations. The single-phase runs convect k and ω with a bounded second-order scheme (limitedLinear) and limit the velocity gradient; the first cavitating sweep used first-order upwind convection for k and ω and an unlimited gradient. Restarted with the cavitating runs' schemes, the steady coarse trim settles at K_v = <<sc_kv>> m³/h (<<sc_kvvs>>) and σ_i = <<sc_sig>> (<<sc_sigvs>>), and its single-phase F_L estimate becomes <<sc_flsp>>: the whole of the gap between the two kinds of run seen in Section 6.2, which is therefore numerical, not physical unsteadiness. Repeating <<n_ll>> cavitating runs with the single-phase schemes brought K_v back to <<ll_kv>> m³/h and gave F_L = <<ll_FL>>, against <<up_FL>> from the first sweep. The trim's F_L therefore carries three uncertainties: the scheme (<<FL_scheme>> between the two sweeps), the mesh (the single-phase F_L estimate changes by <<FL_mesh>> from the coarse to the fine mesh, and the cavitating runs were coarse only) and the run length (the choked flow was still rising at the end, its steps shrinking by a factor of only about <<rl_ratio>>; extrapolated, about <<FL_rl>> higher). Combined, F_L = <<ll_FL2>> ± <<FL_band>>, about <<FL_lo>> to <<FL_hi>>; the biases are one-sided and opposite: run length pushes F_L up, the coarse mesh pulls it down. The single-phase estimate from the lowest section-averaged pressure past the seat is <<tr_flsp_c>> on the coarse mesh and <<tr_flsp_f>> on the fine, <<tr_flsp_vs>> from the cavitating value, about three times the orifice's gap. The Schnerr–Sauer coefficients were not varied; they govern how far the cavity reaches more than the choked flow, which is set at the throttle. | derived in paper_v106_i34.py from results.json |
| `mu` | 1.0016 | derived in paper_v106_i34.py from results.json |
| `n_ll` | 4 | derived in paper_v106_i34.py from results.json |
| `oc_FL` | 0.858 | derived in paper_v106_i34.py from results.json |
| `oc_FL_vs_dev` | +0.9% | derived in paper_v106_i34.py from results.json |
| `oc_flsp_c` | 0.850 | derived in paper_v106_i34.py from results.json |
| `oc_flvs` | +0.9% | derived in paper_v106_i34.py from results.json |
| `oc_flvs_abs` | 0.9% | derived in paper_v106_i34.py from results.json |
| `oc_iecmax` | 0.2% | derived in paper_v106_i34.py from results.json |
| `oc_inc_hi` | 0.70 | derived in paper_v106_i34.py from results.json |
| `oc_inc_lo` | 0.60 | derived in paper_v106_i34.py from results.json |
| `oc_kv` | 20.3 | derived in paper_v106_i34.py from results.json |
| `oc_kvvs` | 0.6% | derived in paper_v106_i34.py from results.json |
| `oc_qch` | 39.0 | derived in paper_v106_i34.py from results.json |
| `oc_vap1` | 0.70 | derived in paper_v106_i34.py from results.json |
| `oc_xch` | 0.74 | derived in paper_v106_i34.py from results.json |
| `oc_xfree` | 0.60 | derived in paper_v106_i34.py from results.json |
| `od_c_best` | 0.6032 | derived in paper_v106_i34.py from results.json |
| `od_c_bw` | extrapolated | derived in paper_v106_i34.py from results.json |
| `od_c_c` | 0.6066 | derived in paper_v106_i34.py from results.json |
| `od_c_f` | 0.6043 | derived in paper_v106_i34.py from results.json |
| `od_c_m` | 0.6052 | derived in paper_v106_i34.py from results.json |
| `od_cvs` | −0.9% | derived in paper_v106_i34.py from results.json |
| `od_cvs_f` | −0.8% | derived in paper_v106_i34.py from results.json |
| `od_dvs` | −0.6% | derived in paper_v106_i34.py from results.json |
| `od_flsp` | 0.850 | derived in paper_v106_i34.py from results.json |
| `od_inout` | outside | derived in paper_v106_i34.py from results.json |
| `od_kv` | 20.2 | derived in paper_v106_i34.py from results.json |
| `od_loss` | 0.727 | derived in paper_v106_i34.py from results.json |
| `od_lossvs` | −0.5% | derived in paper_v106_i34.py from results.json |
| `od_shift` | 0.1% | derived in paper_v106_i34.py from results.json |
| `od_sig` | 1.45 | derived in paper_v106_i34.py from results.json |
| `od_uax` | 1.15 | derived in paper_v106_i34.py from results.json |
| `on_hi` | 3.5 | derived in paper_v106_i34.py from results.json |
| `on_lo` | 2.0 | derived in paper_v106_i34.py from results.json |
| `or_K` | 29.9 | derived in paper_v106_i34.py from results.json |
| `or_c` | 0.6045 | derived in paper_v106_i34.py from results.json |
| `or_c_f` | 0.6036 | derived in paper_v106_i34.py from results.json |
| `or_cfine` | −0.9% | derived in paper_v106_i34.py from results.json |
| `or_cvs` | −0.7% | derived in paper_v106_i34.py from results.json |
| `or_cvs_f` | −0.9% | derived in paper_v106_i34.py from results.json |
| `or_d` | 0.6047 | derived in paper_v106_i34.py from results.json |
| `or_dvs` | −0.6% | derived in paper_v106_i34.py from results.json |
| `or_flsp` | 0.850 | derived in paper_v106_i34.py from results.json |
| `or_kv` | 20.2 | derived in paper_v106_i34.py from results.json |
| `or_loss` | 0.728 | derived in paper_v106_i34.py from results.json |
| `or_lossvs` | −0.5% | derived in paper_v106_i34.py from results.json |
| `or_mesh_text` | Between the medium and fine meshes C changed by −0.16% and the loss ratio by −0.03%, so the mesh is not what limits the agreement. | derived in paper_v106_i34.py from results.json |
| `or_past` | 30 and 10 | derived in paper_v106_i34.py from results.json |
| `or_sig` | 1.47 | derived in paper_v106_i34.py from results.json |
| `or_sigt` | 1.47 | derived in paper_v106_i34.py from results.json |
| `or_xfz` | 0.68 | derived in paper_v106_i34.py from results.json |
| `or_xfz_c` | 0.68 | derived in paper_v106_i34.py from results.json |
| `or_xvc` | 0.83 | derived in paper_v106_i34.py from results.json |
| `pc` | 22.064 | derived in paper_v106_i34.py from results.json |
| `pv` | 2.34 | derived in paper_v106_i34.py from results.json |
| `qch_09` | 72.7 | derived in paper_v106_i34.py from results.json |
| `quarter_K` | 110.4 | derived in paper_v106_i34.py from results.json |
| `quarter_cells` | 47,284 | derived in paper_v106_i34.py from results.json |
| `quarter_cpu` | 28 | derived in paper_v106_i34.py from results.json |
| `quarter_it` | 3,000 | derived in paper_v106_i34.py from results.json |
| `quarter_kv` | 10.5 | derived in paper_v106_i34.py from results.json |
| `quarter_rmin` | 19.1 | derived in paper_v106_i34.py from results.json |
| `quarter_sig` | 1.46 | derived in paper_v106_i34.py from results.json |
| `quarter_sigt` | 1.46 | derived in paper_v106_i34.py from results.json |
| `quarter_xfz` | 0.68 | derived in paper_v106_i34.py from results.json |
| `quarter_xmin` | 6.1 | derived in paper_v106_i34.py from results.json |
| `ratio_hi` | 4.1 | derived in paper_v106_i34.py from results.json |
| `ratio_lo` | 2.0 | derived in paper_v106_i34.py from results.json |
| `re` | 100,000 | derived in paper_v106_i34.py from results.json |
| `res_max` | 9 × 10⁻⁴ | derived in paper_v106_i34.py from results.json |
| `rho` | 998.2 | derived in paper_v106_i34.py from results.json |
| `rl_ratio` | 0.89 | derived in paper_v106_i34.py from results.json |
| `run_rows` | | Orifice plate, uniform inlet | 14,788 | 29,334 | 59,300 | 3,000 | 8 |
| Orifice plate, developed inlet | 14,788 | 29,334 | 59,300 | 3,000 | 8 |
| Trim, full lift | 24,036 | 48,508 | 98,667 | 6,000 | 33 |
| Trim, half lift | — | 47,212 | — | 4,000 (oscillating; mean) | 24 |
| Trim, quarter lift | — | 47,284 | — | 3,000 | 28 | | derived in paper_v106_i34.py from results.json |
| `sc_flsp` | 0.822 | derived in paper_v106_i34.py from results.json |
| `sc_kv` | 36.1 | derived in paper_v106_i34.py from results.json |
| `sc_kvvs` | +3.5% | derived in paper_v106_i34.py from results.json |
| `sc_kvvs_abs` | 3.5% | derived in paper_v106_i34.py from results.json |
| `sc_sig` | 1.53 | derived in paper_v106_i34.py from results.json |
| `sc_sigvs` | +12% | derived in paper_v106_i34.py from results.json |
| `sc_sigvs_abs` | 12% | derived in paper_v106_i34.py from results.json |
| `settle_f` | extrapolated | derived in paper_v106_i34.py from results.json |
| `sizing_text` | Part 4 of the equipment sizing series sized a 1½-inch globe valve, FV-104, for a cold liquid feed (850 kg/m³) and checked it for cavitation in the usual way [@cvpost]: the lowest pressure in the valve was taken as p_1 − Δp/F_L² with F_L = 0.90, and compared with the vapour pressure. At rated flow (p_1 = 473 kPa(a), Δp = 120 kPa) that gives a pressure drop ratio x = <<fv_xr>>; at minimum flow (Δp = 291 kPa, p_1 = <<fv_p1m>> kPa(a) from the post's own lowest pressure of 212 kPa(a)) x = <<fv_xm>>. The post concluded that the valve is nowhere near choking, and this study agrees: choking needs x near F_L², 0.81 with the typical value and <<ll_xch>> for the trim solved here. The onset of cavitation is less settled. The rated point, x = <<fv_xr>>, falls inside the 0.2 to 0.35 one maker quotes for globe valves larger than 2 in. at 75% travel [@samson], a range that does not strictly cover a 1½-inch valve. At minimum flow FV-104 runs at a C_v of 1.87 out of 25, close to its seat, where x_Fz values are higher, so whether it cavitates at x = <<fv_xm>> depends on its maker's x_Fz at that travel. A steady CFD run does not settle it: the quarter-lift result puts the lowest mean pressure at about <<fv_pminq>> kPa(a) at minimum flow, far above the feed's vapour pressure of 2.9 kPa, but a mean value says nothing about the eddy cores where cavitation starts. As the post noted [@cvpost], this final check needs the maker's x_Fz (or σ) at the operating travel, not a number derived from F_L. | derived in paper_v106_i34.py from results.json |
| `tail_f` | 0.3% | derived in paper_v106_i34.py from results.json |
| `tap_reach` | 4.3 | derived in paper_v106_i34.py from results.json |
| `tap_read` | 74, 48, 33 | derived in paper_v106_i34.py from results.json |
| `tap_set` | 60, 30, 10 | derived in paper_v106_i34.py from results.json |
| `tap_short` | 1.7 | derived in paper_v106_i34.py from results.json |
| `tau_hi` | 108 | derived in paper_v106_i34.py from results.json |
| `tau_hi2` | 31 | derived in paper_v106_i34.py from results.json |
| `tau_lo` | 12 | derived in paper_v106_i34.py from results.json |
| `tc_FL` | 0.88 | derived in paper_v106_i34.py from results.json |
| `tc_FL3` | 0.882 | derived in paper_v106_i34.py from results.json |
| `tc_iecmax` | 2.0% | derived in paper_v106_i34.py from results.json |
| `tc_inc_hi` | 0.69 | derived in paper_v106_i34.py from results.json |
| `tc_inc_lo` | 0.59 | derived in paper_v106_i34.py from results.json |
| `tc_kv` | 36.1 | derived in paper_v106_i34.py from results.json |
| `tc_kvsp` | 34.9 | derived in paper_v106_i34.py from results.json |
| `tc_kvvs` | 3.5% | derived in paper_v106_i34.py from results.json |
| `tc_p1` | 501 | derived in paper_v106_i34.py from results.json |
| `tc_qch` | 71.2 | derived in paper_v106_i34.py from results.json |
| `tc_text1` | Up to x = <<tc_xfree>> the trim formed no vapour and its flow followed Eq. (1) with K_v = <<tc_kv>> m³/h, <<tc_kvvs>> above the steady single-phase value on the same mesh (<<tc_kvsp>> m³/h; Section 7 traces this to the discretisation of the turbulence equations). The first vapour appeared at x = <<tc_vap1>>, in the core of the eddy behind the disc, where the single-phase pressure is lowest; once the flow levelled off it stayed within 1% of <<tc_qch>> m³/h however far p_2 was lowered, so the trim was choked, at F_L = <<up_FL>> by Eq. (3). Repeating <<n_ll>> runs with the single-phase runs' discretisation (p_2 = <<ll_p2s>> kPa(a)) gave K_v = <<ll_kv>> m³/h, within <<ll_kvvs>> of the steady value, a choked flow of <<ll_qch>> m³/h and F_L = <<ll_FL>>, <<FL_scheme>> from the first sweep. Taking the matched runs, F_L = <<ll_FL2>> ± <<FL_band>> (Section 7). | derived in paper_v106_i34.py from results.json |
| `tc_text2` | That is <<ll_vs09>> from the typical F_L of 0.90 that IEC 60534-2-1 gives for a single-port globe valve with a contoured plug and flow to open; the trim here has a flat, square-edged disc, so 0.90 is only a reference point. With 0.90 the IEC method would put the onset of choking at a pressure drop of <<dpch_09>> kPa at p_1 = <<tc_p1>> kPa(a), against <<dpch_ll>> kPa with the matched runs' F_L. | derived in paper_v106_i34.py from results.json |
| `tc_vap1` | 0.69 | derived in paper_v106_i34.py from results.json |
| `tc_vap_text` | Vapour first forms as a ring in the core of the eddy that fills the body chamber behind the disc, not at a wall (a ring because the model is axisymmetric; see the Limits); at the first step with vapour the whole valve held 34 cm³ on average over the last 0.02 s (43 cm³ at the end), with the flow 1.2% below the square-root line. As p_2 falls further the vapour region <<vap_spread_words>>. In every choked run the cavity was still growing at a steady rate when the run ended, to 466 cm³ at the end of the last (387 cm³ on average over its last 0.02 s), and the outflow of mixture exceeded the inflow of water; the inflow was still rising by up to <<choke_drift>> over the last 0.02 s, so the choked flow is slightly low and the cavity size is not a steady result. The growing cavity raises the downstream tap reading: in the choked trim runs it read <<tap_read>> kPa(a) against <<tap_set>> kPa(a) set at the outlet, so their x is a reading in a transient. The trim's cavity reached at most <<tap_reach>> diameters past the trim, at least <<tap_short>> D short of its tap at 6 D; in the orifice runs with <<or_past>> kPa(a) set it had passed the tap, so those readings are near the vapour pressure. The choked flow, set at the throttle, is little affected. | derived in paper_v106_i34.py from results.json |
| `tc_vs09` | −2% | derived in paper_v106_i34.py from results.json |
| `tc_xch` | 0.78 | derived in paper_v106_i34.py from results.json |
| `tc_xfree` | 0.59 | derived in paper_v106_i34.py from results.json |
| `tp` | 10 | derived in paper_v106_i34.py from results.json |
| `tr_c_rng` | 0.06% | derived in paper_v106_i34.py from results.json |
| `tr_flsp_c` | 0.865 | derived in paper_v106_i34.py from results.json |
| `tr_flsp_f` | 0.849 | derived in paper_v106_i34.py from results.json |
| `tr_flsp_m` | 0.858 | derived in paper_v106_i34.py from results.json |
| `tr_flsp_vs` | −3% | derived in paper_v106_i34.py from results.json |
| `tr_flsp_vs_abs` | 3% | derived in paper_v106_i34.py from results.json |
| `tr_kv_cf` | 1.7% | derived in paper_v106_i34.py from results.json |
| `tr_kv_span` | 1.7% | derived in paper_v106_i34.py from results.json |
| `tr_levels` | three meshes | derived in paper_v106_i34.py from results.json |
| `tr_sig_span` | 3.6% | derived in paper_v106_i34.py from results.json |
| `ts` | 6 | derived in paper_v106_i34.py from results.json |
| `turb_max` | 1.2% | derived in paper_v106_i34.py from results.json |
| `unsettled` | half | derived in paper_v106_i34.py from results.json |
| `unsettled_words` | half lift | derived in paper_v106_i34.py from results.json |
| `up_FL` | 0.882 | derived in paper_v106_i34.py from results.json |
| `up_kv` | 36.1 | derived in paper_v106_i34.py from results.json |
| `uz_max` | 0.04 | derived in paper_v106_i34.py from results.json |
| `vap_spread_words` | grows to fill the body chamber behind the disc and, at the lowest outlet pressures, streams several pipe diameters down the outlet pipe around the stem | derived in paper_v106_i34.py from results.json |
| `wt` | 20 | derived in paper_v106_i34.py from results.json |
| `xfz_full` | 0.70 | derived in paper_v106_i34.py from results.json |
| `xfz_half` | 0.83 | derived in paper_v106_i34.py from results.json |
| `xfz_hi` | 174 | derived in paper_v106_i34.py from results.json |
| `xfz_lo` | 100 | derived in paper_v106_i34.py from results.json |
| `xfz_max` | 0.83 | derived in paper_v106_i34.py from results.json |
| `xfz_min` | 0.68 | derived in paper_v106_i34.py from results.json |
| `xfz_quarter` | 0.68 | derived in paper_v106_i34.py from results.json |

## Solver runs

| Run | Cells | Converged / finished | Iterations or flow time | CPU (min) | Skipped solves |
|---|---|---|---|---|---|
| orifice_c | 14,788 | yes | 2,000 | 1.8 | 0 |
| orifice_m | 29,334 | yes | 3,000 | 7.6 | 0 |
| orifice_f | 59,300 | yes | 4,000 | 25.3 | 0 |
| orificedev_c | 14,788 | yes | 2,000 | 2.3 | 0 |
| orificedev_m | 29,334 | yes | 3,000 | 8.1 | 0 |
| orificedev_f | 59,300 | yes | 4,000 | 24.3 | 0 |
| trim_full_c | 24,036 | no (mean of the last 2,000 iterations) | 4,000 | 9.1 | 0 |
| trim_full_m | 48,508 | yes | 6,000 | 33.2 | 0 |
| trim_full_f | 98,667 | no (still drifting at 8,000; drift extrapolated) | 8,000 | 140.2 | 0 |
| trim_half_m | 47,212 | no (mean of the last 2,000 iterations) | 4,000 | 23.8 | 0 |
| trim_quarter_m | 47,284 | yes | 3,000 | 27.6 | 0 |
| trim_full_c_upw (cavitating runs' schemes) | 24,036 | no (mean of the last 2,000 iterations) | 6,000 | 13.3 | 0 |
| cav_orifice_c_500_350 | 14,788 (coarse) | yes | 0.06 s | 8.0 | 0 |
| cav_orifice_c_500_250 | 14,788 (coarse) | yes | 0.06 s | 9.5 | 0 |
| cav_orifice_c_500_200 | 14,788 (coarse) | yes | 0.06 s | 11.2 | 0 |
| cav_orifice_c_500_150 | 14,788 (coarse) | yes | 0.06 s | 10.2 | 0 |
| cav_orifice_c_500_100 | 14,788 (coarse) | yes | 0.06 s | 10.7 | 0 |
| cav_orifice_c_500_60 | 14,788 (coarse) | yes | 0.06 s | 10.5 | 0 |
| cav_orifice_c_500_30 | 14,788 (coarse) | yes | 0.06 s | 10.7 | 0 |
| cav_orifice_c_500_10 | 14,788 (coarse) | yes | 0.06 s | 10.6 | 0 |
| cav_trim_full_c_500_350 | 24,036 (coarse) | yes | 0.06 s | 15.2 | 0 |
| cav_trim_full_c_500_250 | 24,036 (coarse) | yes | 0.06 s | 20.3 | 0 |
| cav_trim_full_c_500_200 | 24,036 (coarse) | yes | 0.06 s | 20.9 | 0 |
| cav_trim_full_c_500_150 | 24,036 (coarse) | yes | 0.06 s | 22.0 | 0 |
| cav_trim_full_c_500_100 | 24,036 (coarse) | yes | 0.06 s | 18.8 | 0 |
| cav_trim_full_c_500_60 | 24,036 (coarse) | yes | 0.06 s | 19.7 | 0 |
| cav_trim_full_c_500_30 | 24,036 (coarse) | yes | 0.06 s | 20.1 | 0 |
| cav_trim_full_c_500_10 | 24,036 (coarse) | yes | 0.06 s | 19.7 | 0 |
| cavll_trim_full_c_500_350 | 24,036 (coarse) | yes | 0.06 s | 13.6 | 0 |
| cavll_trim_full_c_500_250 | 24,036 (coarse) | yes | 0.06 s | 18.7 | 0 |
| cavll_trim_full_c_500_60 | 24,036 (coarse) | yes | 0.06 s | 20.3 | 0 |
| cavll_trim_full_c_500_30 | 24,036 (coarse) | yes | 0.06 s | 19.2 | 0 |
