# Graphene oxide oxidation: CFD of hot spots from glassware to pilot reactor

Model package of the Chmltech Online Journal paper "How Fast Can You Add Permanganate? CFD of Hot Spots in Graphene
Oxide Oxidation, from Glassware to Pilot Reactor" (Vol. 106). No plant or batch-log data were used.

**Read this first.** The heat inputs (Lakhe et al. 2020) reproduced only the dissolution step of the one published
temperature trace (Le et al. 2023, Figure 3A, digitized in `le2023_trace.json`). They failed the Mn(VII)–graphite step
and, narrowly, the water quench, against a rule set beforehand. Every scale-up number here is a what-if
on the published heats, not a safe operating limit. The hot-spot excess did not converge with the mesh.

## Check the numbers (no OpenFOAM needed)

    python3 -I summarise.py        # rebuilds results.json and RESULTS.md from the shipped study files
    python3 -I verify_numbers.py   # recomputes printed numbers from the raw time series and the property tables
    python3 -I gocfd_appendix.py --volume 100 --mu 50   # the what-if feed-time estimator (not a safety basis)

On the machine that built it, `summarise.py` reproduces `results.json` byte for byte; elsewhere only the "machine" entry differs.

## Rerun from scratch (Linux, OpenFOAM v1912, Python 3 with numpy and scipy, gcc)

1. `gcc -O3 -march=native -o src/energy src/energy.c -lm`
2. Flows: `python3 flowqueue.py lab:200:0.2:laminar:medium ...` (specs as in STATUS.md; each case meshes, runs
   SRFSimpleFoam and, if that does not settle, SRFPimpleFoam with a time average). Resumable.
3. `python3 validate.py` (checks of the temperature solver), `python3 lumped.py` (calibration).
4. `python3 studies.py lab`, `scale`, `quench`, `check` (results cached in studies/), then `python3 summarise.py`.

Compute used: two cores, about six hours in all. Files: `props.py` (properties and sources), `geom.py` (vessels),
`case.py`/`mesh.py`/`run.py`/`pimple.py` (flow cases), `energy.py` + `src/energy.c` (temperature on the frozen flow),
`heat.py` (jacket coefficient and batch balance), `studies.py`, `summarise.py`, `fields.py` (figure fields).
Le et al. (2023) is CC BY-NC-ND: only digitized values are shipped, not the figure.
