# Delivery routing comparison (V2, paper B3 of the series "AI for smart manufacturing")

Companion to *Vehicle Routing for a Small Delivery Fleet*, Chmltech Online Journal, Vol. 106, Issue 52.

`python3 routing_V2.py` plans and drives 72 days and writes `results_V2.json` (about 50 minutes on two cores); `python3 routing_V2.py test` runs four days. `extra_V2.py` then follows trucks through the day, tests how many days of records are needed, and lets stop times depend more on the size of the order. `ckpt.py` keeps finished jobs on disk, so an interrupted run continues where it stopped.
Python 3 with numpy, scipy, numba, scikit-learn, pyvrp and ortools. Costs, trucks and customer types are at the top of the file. The solver stops after a fixed number of rounds, so results repeat; only the OR-Tools check has a time limit.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after an independent review: trucks leave when their plan says, a dispatcher who parks a truck on light days, margins for the dispatcher, harder days, a right-sized flat time.
