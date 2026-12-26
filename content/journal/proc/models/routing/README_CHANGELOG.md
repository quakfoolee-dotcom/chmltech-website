# Delivery routing comparison (V3, paper B3 of the series "AI for smart manufacturing")

Companion to *Vehicle Routing for a Small Delivery Fleet*, Chmltech Online Journal, Vol. 106, Issue 52.

`python3 routing_V3.py` plans and drives 72 days and writes `results_V3.json` (about 85 minutes on two cores); `python3 routing_V3.py test` runs four days. `extra_V3.py` then follows trucks through the day, tests how many days of records are needed, and lets stop times depend more on the size of the order. `stats_V3.py` gives the ranges of the main differences. `ckpt.py` keeps finished jobs on disk, so an interrupted run continues where it stopped.
Python 3 with numpy, scipy, numba, scikit-learn, pyvrp and ortools. Costs, trucks and customer types are at the top of the file. The solver stops after a fixed number of rounds, so results repeat; only the OR-Tools check has a time limit.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after a check of the model and text: trucks leave when their plan says, a dispatcher who parks a truck on light days, margins for the dispatcher, harder days, a right-sized flat time.
- V3 (Dec 23 2026), after a further check of the model and text: the same driving times under every plan (the flat times and the rule of thumb had come with slow driving, a hidden margin), the dispatcher judged by the cost of his best departure, dispatchers with four to seven areas, single stops handed over between trucks, a formula with the size of the order, margins on stops or driving only, OR-Tools with the same limits as PyVRP. The results for days of records carry over from V2, whose plans for that test are unchanged.
