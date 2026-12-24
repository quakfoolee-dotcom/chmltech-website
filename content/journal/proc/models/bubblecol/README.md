# Bubble column CFD model (Chmltech Online Journal, bubble column paper)
Needs Python 3 with numpy and scipy; the CFD also needs OpenFOAM v1912.
- `python3 hand.py` evaluates the four correlations and the force balance against the measured holdup. No CFD needed.
- `python3 sweep.py` runs every column case, two at a time (about four to five hours on two cores); a case with a `post.json` is skipped, so delete that file to solve it again.
- `figures.py` draws the paper's figures; Figure 3 needs the 40 s fields of the four n = 4 cases, which must be solved first.
- `python3 summarise.py` writes `results.json`, the source of the numbers in the paper.
The energy equations are frozen on purpose (`maxIter 0`), so "No Iterations 0" lines for `e.air` and `e.water` are expected.

Two cases in `sweep.py` do not finish: `n4_U16_td` (turbulent dispersion, solver failure at 17 s) and `n4_U25_f` (finer mesh at 0.25 m/s, solver failure at 14 s). They are listed for completeness and have no results.
