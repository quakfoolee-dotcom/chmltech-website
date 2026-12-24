# Packed bed CFD model (Chmltech Online Journal, packed bed paper)
Needs OpenFOAM v1912, Python 3 with numpy, scipy and `fluids`, and gcc.
1. `python3 sweep.py` runs every case, two at a time (about one hour on two cores). A case with a `post.json` is skipped, so delete that file to solve it again.
2. `python3 lbm_run.py` compiles `lbm.c` and runs the resolved sphere arrays.
3. `python3 summarise.py` writes `results.json`, the source of every number in the paper.
`bed.py` holds the Ergun equation and the decay theory. `run.py name key=value` runs one case. Each case folder ships its dictionaries, `case.json`, `post.json` and a trimmed log.
