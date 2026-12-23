# Product variety model (V2, paper B6 of the series "AI for smart manufacturing")

Companion to *How Many Options Should a Small Manufacturer Offer?*, Chmltech Online Journal, Vol. 106, Issue 53.

`python3 variety_V2.py` runs the cases and the random firms and writes `results_V2.json` (about 25 minutes on two cores); `python3 variety_V2.py test` runs a few. `ckpt.py` keeps finished jobs on disk, so an interrupted run continues where it stopped.
Python 3 with numpy, scipy and numba. `IN` lists every input with its base value and range.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after an independent review: a sounder use of switching counted from stock-outs, a choice model with one segment, three other kinds of customers, wrong inputs, every input halved and doubled.
