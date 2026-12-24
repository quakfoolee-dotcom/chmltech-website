# Robot payback model

Chmltech Online Journal, Vol. 106, Issue 62. Python 3 with numpy.

1. `python3 model.py` draws 200,000 cases and writes `results.json` (about half a minute).
2. `python3 whatif.py` adds the lease prices for a better humanoid and the results under other assumptions.

Change the ranges in `P` at the top of `model.py` to fit another job. Canadian dollars of 2026, before tax.

V1, December 23, 2026: first version.
V2, December 23, 2026: resale value for both purchases, conveyor share from walking and lifting, mobile robot's pace and running time as inputs, humanoid returned after a year if it loses money, worth of price quotes.
