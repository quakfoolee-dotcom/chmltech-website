# Hydrogen leak CFD model (Chmltech Online Journal, hydrogen leak paper)
Needs Python 3 with numpy and scipy; the CFD also needs OpenFOAM v1912.
- `python3 hand.py` runs the two-vent formula, as published and measured from the leak, against the digitized measurements. No CFD needed.
- `python3 sweep.py` runs every enclosure case, two at a time in two stages up to iteration 5,500 (about three hours on two cores). Cases solved on your machine are skipped; the package ships results without fields, so a fresh copy solves everything.
- `python3 summarise.py` writes `results.json`, the source of the numbers in the paper.
`case.py name key=value` builds and runs one case; `post.py` reads the fields. Not a safety assessment tool: see the limits in the paper.
