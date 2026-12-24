# From CFD to a digital twin: one thermocouple and the hidden hot spot in a graphene oxide reactor

Model package of the Chmltech Online Journal paper "From CFD to a Digital Twin: Can One Thermocouple Find the Hidden Hot
Spot in a Graphene Oxide Reactor?" (Vol. 106). No plant or batch-log data were used: the "plant" is a CFD simulation.

**Read this first.** The twin is a research estimator tested against a simulated plant that shares its flows, jacket
correlation and dissolution model. It is not a safety basis, an alarm setting or a protection function, and it is
built for the paper's 100 L anchor vessel only. Against the rule set before the runs (PREREGISTRATION.md, paper Section 2.6) the
headline claim did not hold; see RESULTS.md.

## Run the twin on signals (Python 3 with numpy)

    python3 gocfdtwin_appendix.py demo_signals_F2.csv out.csv

`demo_signals_*.csv` are the virtual plant's thermocouple and jacket signals (with the paper's sensor noise) for two
batches. Columns: t_s, probe_C, jacket_in_C, jacket_out_C, feed_mol_per_s, rpm. The model is `twin_models.npz`
(280 rings of the 100 L vessel at 40 and 20 rpm, made by `export_twin.py`).

## Check the numbers

    python3 -I verify_numbers.py

recomputes the printed peaks, event times and thermocouple errors from `truth_compact/*.npz`, and the twin's error in
two batches with the appendix script, a separate implementation of the filter.

## Rerun from scratch (Linux, OpenFOAM v1912 for the flows, Python 3 with numpy and scipy, gcc)

1. Flows: the 50 and 200 cP flows at 40 rpm come from the companion paper's model package (cases
   v100_40rpm_50cP_sst_medium and v100_40rpm_200cP_sst_medium; also v10_86rpm_50cP_sst_medium); link them as
   `cases_go/`. The new flow: `python3 flowqueue.py v100:20:0.2:laminar:medium` (set-up in cases/).
2. `gcc -O3 -march=native -o src/plant src/plant.c -lm`
3. `python3 batches.py` (the virtual plant; about 3 hours on two cores; writes truth/, not shipped: 20 MB a batch)
4. `python3 devstudy.py` (model development), `python3 studies.py main`, `alarms`, `layout`, `sensor`, `tenl`, `runtime`
5. `python3 summarise.py`, `python3 compact.py`, `python3 export_twin.py`, `python3 fields.py ...`

Files: `plant.py` + `src/plant.c` (virtual plant: the companion paper's temperature solver with a jacket state,
segments, lab-fixed probes and lab-frame aggregates), `batches.py`, `twin.py` (compartment and ring models, tracer
transfer matrices, the extended Kalman filter), `evaluate.py` (sensors, baselines, scoring), `studies.py`,
`structcheck.py` and `devstudy.py` (model development), `summarise.py` (results.json and the pass rule).
