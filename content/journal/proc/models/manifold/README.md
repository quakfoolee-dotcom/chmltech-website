# Manifold flow distribution model (Chmltech Online Journal, manifold paper)
Needs Python 3 with numpy and scipy; the CFD also needs OpenFOAM v1912 and the Python packages trimesh, manifold3d and shapely. The figures need matplotlib.
- `hand.py` holds the hand model: `import hand; hand.solve(d=10, D=20, n=5, L1=60, L2=12.5, U=20.05)` returns the port shares. `hand.quick(AR)` is the one-line rule. This is the textbook version. `hand.solve(..., **hand.CFD_FIT)` is the corrected version, with the port loss and pressure recovery taken from the CFD (Eq. 4 of the paper). No CFD needed.
- `python3 fit.py` repeats that fit from `results.json`. It rests on sharp-edged ports 1.25 to 3 bores long, in turbulent flow.
- `python3 case.py <name> [option=value ...]` meshes and solves one case (about ten minutes on one core); options are listed at the top of the file.
- To continue a case, set `startFrom latestTime` and a larger `endTime` in its `system/controlDict` and start `simpleFoam` again; `case.py` always starts afresh. `runs.txt` gives the iteration count that each case reached.
- `runs.txt` lists the cases of the paper. `python3 post.py <name> ...` takes the port shares from the solved cases.
- `python3 summarise.py` writes `results.json`, the source of the numbers in the paper. It also holds the measured shares.
- `figures.py` draws the figures; Figure 2 needs three solved cases (b26, d5, taper).
