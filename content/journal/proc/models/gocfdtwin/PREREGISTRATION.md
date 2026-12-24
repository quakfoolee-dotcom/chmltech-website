# Design and pass rule, as written beforehand, with the deviations

This file is a cleaned copy of the design and pass rule written into the build notes on 23 December 2026, before the
first truth (virtual-plant) run was scored. It is **not an audited pre-registration**: the notes were kept in a working
file, the clock times in them are not reliable against the file times, and nothing here can prove the order in which
things were done. What can be checked is that the rule below is the rule coded in `summarise.py` and applied in the paper,
and that every deviation known to the authors is listed.

## Design (as written)

- Virtual plant: the explicit finite-volume solver of the companion GO paper on frozen flows, with a jacket state
  (coolant flow and hold-up), restart segments, lab-fixed probes and lab-frame aggregates every 5 s (`src/plant.c`).
- 100 L anchor vessel; flows 40 rpm 50 cP (A), 40 rpm 200 cP (B), 20 rpm 200 cP laminar (S, a new OpenFOAM run). A 10 L
  check at 86 rpm 50 cP. Feed at 15° in the lab frame.
- Scored batches: N0, H1 (heat × 3.78), H2 (× 6.16), H3 (× 11.11), F1 (× 3.78, 15-min feed), F2 (× 6.16, 15-min feed),
  HS (× 1 → × 6.16 at 600 s), C1 (× 3.78, coolant lost at 600 s), M1 (× 6.16, 50 → 200 cP at 600 s), S1 (× 6.16, 200 cP,
  40 → 20 rpm at 600 s); 10 L: N0_10, F2_10.
- Twin inputs: one thermocouple, jacket inlet and outlet temperatures, feed rate, stirrer speed (selects the flow model).
  The viscosity is unknown to the twin. Measurement noise: thermocouple 0.1 K plus 0.5 K representativeness, jacket
  outlet 0.1 K, thermocouple lag 10 s.
- Main thermocouple: r = 0.25 T, z = 0.5 H, 180° from the feed.
- Event: true hottest cell above 55 °C (a scoring line from the companion paper, not an alarm setting or limit).

## Pass rule (as written)

Target: the hottest of 24 lab-frame zones. Scoring from t = 120 s. All ten 100 L batches are test batches.

- **P1 accuracy**: twin RMS error ≤ 0.5 × the best of {thermocouple, batch heat balance, uncorrected model} in ≥ 8 of 10 batches.
- **P2 coverage**: the 95 % band contains the truth in ≥ 80 % of pooled samples.
- **P3 location**: same 90° sector and same axial third as the true hottest zone in ≥ 70 % of samples where the true
  hottest-zone excess over the volume mean is > 1 K.
- **P4 events**: in each event batch the twin alarm (estimate > 55 °C) no later than both the thermocouple and the batch-balance
  alarms; on non-event batches, over 20 noise seeds, at most one false alarm in total. Coded reading: a twin that never
  alarms in an event batch fails.
- **P5 robustness**: with the wrong dissolution time (10 s assumed, 60 s true) P1 holds in ≥ 6 of 10.
- The headline claim holds only if P1–P4 pass. Results without model-error noise are reported, with no pass or fail.

## Deviations and things written after

1. The written design specified a 24-zone compartment twin built from gross face flows. A structural check on scored
   batch S1, with the true parameters, showed it over-mixing the surface layer. The twin's construction was then chosen
   on three separate development batches (D1–D3, never scored), giving the 280-ring model. Scored runs had already begun,
   and D1 was scored after the first scored results were seen.
2. The model-error (process) noise levels (0.05 K/√s on rings; 0.01, 0.002 and 0.01 per √s on the heat, UA and coolant
   multipliers) were set in code and were not in the written design.
3. `twin.py` was edited after the truth runs started (the ring construction above).
4. The second-thermocouple alarm (difference > 2 K) and the well-mixed filter were added as reported extras before the
   alarm results; they are not in the rule's baselines.
5. N0_10 was dropped for cost; only one 10 L batch (F2_10) was run.
6. The initial heat-multiplier value and its variance were chosen knowing the fault sizes.
