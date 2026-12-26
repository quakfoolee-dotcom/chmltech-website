# Product variety model (V3, paper B6 of the series "AI for smart manufacturing")

Companion to *How Many Options Should a Small Manufacturer Offer?*, Chmltech Online Journal, Vol. 106, Issue 53.

`python3 variety_V2.py` runs the cases and the random firms and writes `results_V2.json` (about 25 minutes on two cores); `python3 variety_V2.py test` runs a few. `ckpt.py` keeps finished jobs on disk, so an interrupted run continues where it stopped.
`python3 checks_V3.py` runs the further tests and writes `checks_V3.json` (about 13 minutes).
Python 3 with numpy, scipy and numba. `IN` lists every input with its base value and range.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after a check of the model and text: a sounder use of switching counted from stock-outs, a choice model with one segment, three other kinds of customers, wrong inputs, every input halved and doubled.
- V3 (Dec 26 2026), after a further check of the model and text: `checks_V3.py` added. It tests apart the two changes in the market with judged pairs, adds a choice model with a term for every variant, shows why one switching
  rate cuts too much, and gives the spreadsheet rules a year of sales. The model and its results (V2) are unchanged.
