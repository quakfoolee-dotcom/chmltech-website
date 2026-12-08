# Mass balance problems M8 to M12

All flows are molar, in kmol/h, at steady state. Each problem describes a flowsheet with numbered streams. "Converted" refers to the reactor feed of the named component on a single pass, unless stated otherwise. Separations are stated as fractions of a component in the stream entering the separator.

## M8. Equilibrium-limited reaction loop

Components: A, B, I. Reaction: 2 A ⇌ B (gas phase). I is inert.

Fresh feed S1 is 97 kmol/h of A and 3 kmol/h of I. Mixer M-101 combines S1 with the recycle S7 to give the reactor feed S2. Reactor R-101 brings the reaction to equilibrium: in the reactor outlet S3, the mole fractions satisfy y_B / (y_A)² = 25, with mole fractions taken over all of S3. The reactor outlet goes to separator V-101, where all of the B leaves as the liquid product S4 and all of the A and I leave as the gas S5. Splitter X-101 divides S5 into the purge S6 and the recycle S7; both have the composition of S5. The purge fraction (S6 / S5) is set so that I is 15.0 mol% of the reactor feed S2. The reactor feed S2 contains no B.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction)
- `S2_total`: total flow of the reactor feed S2
- `S3_y_B`: mole fraction of B in the reactor outlet S3
- `S4_total`: total flow of the product S4
- `overall_conversion_A`: (A in S1 − A in S6) / A in S1

## M9. Flash inside a recycle loop

Components: A, B, I. Reaction: A → B. I is inert.

Fresh feed S1 is 100 kmol/h of A and 2 kmol/h of I. Mixer M-101 combines S1 with the recycle S6 to give the reactor feed S2. In reactor R-101, 50% of the A in S2 is converted to B. The reactor outlet S3 is flashed in drum V-101 at conditions where the equilibrium ratios K = y/x are A 2.5, B 0.2 and I 15, taken as constant. The vapour S4 goes to splitter X-101, which sends 5.0% of S4 to the purge S5 and the rest back to the mixer as the recycle S6; both have the composition of S4. The liquid S7 from the drum is the product.

Report these results:
- `flash_V_over_F`: S4 total / S3 total
- `S2_total`: total flow of the reactor feed S2
- `S6_total`: total flow of the recycle S6
- `S7_B`: flow of B in the product S7
- `S7_A`: flow of A in the product S7
- `S5_total`: total flow of the purge S5

## M10. Competing reactions with three recycles

Components: A, B, C, D. Reactions: A → B, A → C, B → D.

Fresh feed S1 is 100 kmol/h of pure A. Mixer M-101 combines S1 with the recycles S4, S8 and S10 to give the reactor feed S2. In reactor R-101, 50% of the A in S2 reacts: 80% of the A that reacts forms B and 20% forms C. Of the B present after these reactions (the B in S2 plus the B formed), 5% then reacts to D. The reactor outlet S3 goes to column C-101. The overhead S4 contains 98% of the A and 2% of the B in S3, and no C or D; it is recycled to the mixer. The bottoms S5 contains the rest of S3 and goes to column C-102. The distillate S6 is the product: it contains all of the A in S5, 96% of the B in S5 and 5% of the C in S5, and no D. The bottoms S7 contains the rest and goes to column C-103. The overhead S8 contains 90% of the B and 80% of the C in S7, and no A or D; it is recycled to the mixer. The bottoms S9 contains the rest of S7. Splitter X-101 sends 30% of S9 back to the mixer as the recycle S10 and 70% to waste as S11; S10 and S11 have the composition of S9.

Report these results:
- `S2_total`: total flow of the reactor feed S2
- `S4_total`: total flow of the recycle S4
- `S8_total`: total flow of the recycle S8
- `S10_total`: total flow of the recycle S10
- `S6_B`: flow of B in the product S6
- `S6_xB`: mole fraction of B in the product S6
- `yield_B`: B in S6 / A in S1

## M11. Methanol synthesis loop with a purge set by composition

Components: H2, CO, CO2, CH3OH, H2O, CH4. Reactions: CO + 2 H2 → CH3OH, and CO2 + 3 H2 → CH3OH + H2O. CH4 is inert.

Fresh synthesis gas S1 is 1000 kmol/h with mole fractions H2 0.70, CO 0.20, CO2 0.07, CH4 0.03, and no CH3OH or H2O. Mixer M-101 combines S1 with the recycle S7 to give the converter feed S2. In converter R-101, 30% of the CO in S2 and 15% of the CO2 in S2 are converted by the two reactions. The converter outlet S3 is cooled and goes to separator V-101. All of the CH3OH and H2O leave as the liquid crude methanol S4; all of the H2, CO, CO2 and CH4 leave as the gas S5. Splitter X-101 divides S5 into the purge S6 and the recycle S7; both have the composition of S5. The purge fraction (S6 / S5) is set so that CH4 is 15.0 mol% of the converter feed S2.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction)
- `S2_total`: total flow of the converter feed S2
- `S6_total`: total flow of the purge S6
- `S6_H2`: flow of H2 in the purge S6
- `S4_CH3OH`: flow of methanol in S4
- `carbon_efficiency`: CH3OH in S4 / (CO + CO2 in S1)

## M12. Reaction loop with an inert and a purge (third case)

Components: A, B, I. Reaction: A → B. I is inert.

Fresh feed S1 is 98 kmol/h of A and 2 kmol/h of I. Mixer M-101 combines S1 with the recycle S7 to give the reactor feed S2. In reactor R-101, 25% of the A in S2 is converted to B. The reactor outlet S3 goes to separator V-101, where all of the B leaves as the liquid product S4 and all of the A and I leave as the gas S5. Splitter X-101 sends 8.0% of S5 to the purge S6 and the rest back to the mixer as the recycle S7; both have the composition of S5. The loop is operated so that I is 10.0 mol% of the reactor feed S2.

Report these results:
- `purge_fraction`: S6 / S5 (a fraction)
- `S2_total`: total flow of the reactor feed S2
- `S4_total`: total flow of the product S4
- `overall_conversion_A`: (A in S1 − A in S6) / A in S1
