# Predictive maintenance when failures are rare — Chmltech Online Journal, Vol. 106, Issue 42

Companion files for *Predictive Maintenance When Failures Are Rare: Condition Alarms, Remaining-Life Models and Fixed Intervals Compared on Cost*, paper A2 of the series "AI for smart manufacturing".

| File | What it is |
|---|---|
| `pdm_V2.py` | The model: five maintenance policies (run to failure, fixed interval, health alarm without failures, health alarm tuned on failures, remaining-life model), cost scoring, the main comparison, the learning curve over recorded failures, the cost-ratio and lead-time sweeps, and a check on the official FD001 test set. |
| `results_V2.json` | Output as used in the paper (seed 20261214), including paired bootstrap 95% intervals for the savings. |
| `train_FD001.txt`, `train_FD003.txt`, `test_FD001.txt`, `RUL_FD001.txt`, `readme.txt` | NASA C-MAPSS turbofan engine degradation simulation data (Saxena & Goebel, 2008), NASA Prognostics Data Repository, NASA Ames Research Center; public NASA data, included unchanged for convenience. |

Needs Python 3 with numpy, pandas and scikit-learn.

**Run it**

    python3 pdm_V2.py .            # full run from this folder (about 30-60 minutes on two cores), writes results_V2.json
    python3 pdm_V2.py . --quick    # main comparison only (under a minute)

**Change the assumptions.** At the top of `pdm_V2.py`: `RATIO0` (cost of a failure / cost of a planned job, default 5), `LEAD` (cycles from alarm to maintenance, default 5), `HEALTHY` (cycles treated as each machine's healthy baseline, default 30), `PERSIST` (cycles a signal must stay past its threshold, default 3).

**Your own machines.** Put your history in the same layout: one row per machine per operating period, machine number in column 1, period in column 2, and sensor readings after that, each machine's rows ending at a failure. The functions `features`, `policies` and `cost_of` then apply unchanged; edit `SENS` to list your sensor columns.

**What it is not.** The data are simulated and degrade smoothly along one or two fault paths, so the savings are best cases. Each failure in the learning curve is a full run-to-failure history with condition data; a plant that runs a fixed interval records mostly overhauls before failure, which this model does not use. Monitoring costs are not included. Real machines have more failure modes, sudden failures and partial repairs.

## Changelog
- V1 (Dec 14 2026): first issue with Draft V1 of the paper.
- V2 (Dec 14 2026): with Draft V2 of the paper, after the red team. The label-free alarm level is set on healthy scores its baseline did not use, from every available machine; paired bootstrap intervals for the savings; age-only benchmark baseline. V1 files are kept for reference in the repository but not in the download.
