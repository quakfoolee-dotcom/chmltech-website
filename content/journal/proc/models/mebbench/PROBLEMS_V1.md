# Mass balance problems M1 to M7

All flows are molar, in kmol/h, at steady state. Each problem describes a flowsheet with numbered streams. "Converted" and "conversion" refer to the reactor feed of the named component on a single pass, unless stated otherwise. Separations are stated as fractions of a component in the stream entering the separator.

## M1. Isomerization with recycle

Components: A, B. Reaction: A → B.

Fresh feed S1 is 100 kmol/h of pure A. Mixer M-101 combines S1 with the recycle S5 to give the reactor feed S2. In reactor R-101, 30% of the A in S2 is converted to B. The reactor outlet S3 goes to separator V-101. The product stream S4 contains all of the B in S3 and 3% of the A in S3. The rest of the A in S3 is returned to the mixer as the recycle S5.

Report these results:
- `S2_total`: total flow of the reactor feed S2
- `S5_total`: total flow of the recycle S5
- `S4_xB`: mole fraction of B in the product S4
- `overall_conversion_A`: (A in S1 − A in S4) / A in S1

## M2. Reaction loop with an inert and a purge

Components: A, B, I. Reaction: A → B. I is inert.

Fresh feed S1 is 98 kmol/h of A and 2 kmol/h of I. Mixer M-101 combines S1 with the recycle S7 to give the reactor feed S2. In reactor R-101, 25% of the A in S2 is converted to B. The reactor outlet S3 goes to separator V-101, where all of the B leaves as the liquid product S4 and all of the A and I leave as the gas S5. Splitter X-101 divides S5 into the purge S6 and the recycle S7; both have the composition of S5. The purge fraction (S6 / S5) is set so that I is 10.0 mol% of the reactor feed S2.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction, not a percentage)
- `S2_total`: total flow of the reactor feed S2
- `S6_total`: total flow of the purge S6
- `S4_total`: total flow of the product S4
- `overall_conversion_A`: (A in S1 − A in S6) / A in S1

## M3. Series reaction with two recycles

Components: A, B, C. Reactions: A → B, then B → C.

Fresh feed S1 is 100 kmol/h of pure A. Mixer M-101 combines S1 with recycles S6 and S9 to give the reactor feed S2. In reactor R-101, 40% of the A in S2 is converted to B. Of the B present after this first reaction (the B in S2 plus the B formed), 10% then reacts to C. The reactor outlet S3 goes to column C-101. The overhead S6 contains 99% of the A and 1% of the B in S3 and is recycled to the mixer. The bottoms S4 contains the rest of S3 and goes to column C-102. The distillate S5 is the product: it contains all of the A in S4 and 97% of the B in S4, and no C. The bottoms S7 contains the rest of the B and all of the C. Splitter X-101 sends 40% of S7 back to the mixer as the recycle S9 and 60% to waste as S8; S8 and S9 have the composition of S7.

Report these results:
- `S2_total`: total flow of the reactor feed S2
- `S6_total`: total flow of the recycle S6
- `S9_total`: total flow of the recycle S9
- `S5_B`: flow of B in the product S5
- `S5_xB`: mole fraction of B in the product S5
- `yield_B`: B in S5 / A in S1

## M4. Isothermal flash

Components: propane (C3), n-butane (nC4), n-pentane (nC5). No reaction.

Feed S1 is 100 kmol/h with mole fractions C3 0.30, nC4 0.45, nC5 0.25. It is flashed in drum V-101 at a temperature and pressure where the equilibrium ratios K = y/x are C3 3.0, nC4 1.0 and nC5 0.35, taken as constant. The vapour leaves as S2 and the liquid as S3.

Report these results:
- `V_over_F`: S2 total / S1 total
- `S2_total`: total flow of the vapour S2
- `S2_y_C3`: mole fraction of propane in S2
- `S3_x_nC5`: mole fraction of n-pentane in S3

## M5. Ammonia synthesis loop

Components: H2, N2, NH3, Ar, CH4. Reaction: N2 + 3 H2 → 2 NH3. Ar and CH4 are inert.

Fresh synthesis gas S1 is 1000 kmol/h with mole fractions H2 0.7425, N2 0.2475, Ar 0.003, CH4 0.007 and no NH3. Mixer M-101 combines S1 with the recycle S7 to give the converter feed S2. In converter R-101, 18% of the N2 in S2 reacts. The converter outlet S3 is cooled and goes to separator V-101. The liquid S4 is pure NH3 and is the product. The vapour S5 contains all of the H2, N2, Ar and CH4 in S3, and NH3 at 2.0 mol% of S5. Splitter X-101 divides S5 into the purge S6 and the recycle S7; both have the composition of S5. The purge fraction (S6 / S5) is set so that Ar plus CH4 together are 12.0 mol% of the converter feed S2.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction)
- `S2_total`: total flow of the converter feed S2
- `S7_total`: total flow of the recycle S7
- `S4_NH3`: flow of liquid NH3 product S4
- `S6_total`: total flow of the purge S6
- `overall_conversion_N2`: (N2 in S1 − N2 in S6) / N2 in S1

## M6. Methanol synthesis loop

Components: H2, CO, CO2, CH3OH, H2O, CH4. Reactions: CO + 2 H2 → CH3OH, and CO2 + 3 H2 → CH3OH + H2O. CH4 is inert.

Fresh synthesis gas S1 is 1000 kmol/h with mole fractions H2 0.70, CO 0.20, CO2 0.07, CH4 0.03, and no CH3OH or H2O. Mixer M-101 combines S1 with the recycle S7 to give the converter feed S2. In converter R-101, 30% of the CO in S2 and 15% of the CO2 in S2 are converted by the two reactions. The converter outlet S3 is cooled and goes to separator V-101. All of the CH3OH and H2O leave as the liquid crude methanol S4; all of the H2, CO, CO2 and CH4 leave as the gas S5. Splitter X-101 sends 4.0% of S5 to the purge S6 and the rest back to the mixer as the recycle S7; both have the composition of S5.

Report these results:
- `S2_total`: total flow of the converter feed S2
- `S7_total`: total flow of the recycle S7
- `S4_CH3OH`: flow of methanol in S4
- `S4_H2O`: flow of water in S4
- `S2_y_CH4`: mole fraction of CH4 in the converter feed S2
- `carbon_efficiency`: CH3OH in S4 / (CO + CO2 in S1)

## M7. Reaction loop with an inert and a purge (second case)

Components: A, B, I. Reaction: A → B. I is inert.

Fresh feed S1 is 95 kmol/h of A and 5 kmol/h of I. Mixer M-101 combines S1 with the recycle S7 to give the reactor feed S2. In reactor R-101, 20% of the A in S2 is converted to B. The reactor outlet S3 goes to separator V-101, where all of the B leaves as the liquid product S4 and all of the A and I leave as the gas S5. Splitter X-101 divides S5 into the purge S6 and the recycle S7; both have the composition of S5. The purge is set so that the loop runs at steady state.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction)
- `S2_total`: total flow of the reactor feed S2
- `S4_total`: total flow of the product S4
- `overall_conversion_A`: (A in S1 − A in S6) / A in S1
