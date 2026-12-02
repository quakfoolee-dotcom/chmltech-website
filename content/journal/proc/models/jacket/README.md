# Reactor jacket CFD model (Chmltech Online Journal, Vol. 106, Issue 26)

Heat transfer in the three jackets of reactor R-101 (10 m³, 2.34 m inside diameter, 12 mm stainless wall) at the
Insights jacket post's cooling water flow of 13.98 m³/h: a plain jacket with a 50 mm gap and a spiral baffle at
259 mm pitch, a dimple jacket (8 mm gap, 15 mm weld posts on a 60 mm triangular pitch) and a 3 in. Sch 10S half-pipe
coil. One periodic section of each jacket is solved: OpenFOAM v1912 simpleFoam, steady RANS, k–ω SST integrated to the
wall (low-Reynolds-number Launder–Sharma k–ε as a check), cyclic inlet and outlet with a body force holding the mean
velocity, so the flow is fully developed. The temperature field is then solved by `thermal.py` as a periodic fully
developed field with the heated walls at constant temperature (an eigenvalue problem, Patankar, Liu and Sparrow 1977),
which gives the jacket-side heat transfer coefficient.

## Requirements
- OpenFOAM v1912 (the Ubuntu/Debian `openfoam` package; `source /usr/share/openfoam/etc/bashrc`)
- Python 3 with NumPy and SciPy; the `iapws` package is optional (without it the frozen water properties in
  `post_values.json` are used)

## Run
```
python3 validate.py                      # temperature solver against exact laminar results (writes validation.json)
python3 case.py halfpipe medium          # writes cases/halfpipe_medium (families: pipe, halfpipe, plain, dimple;
                                         # levels: coarse, medium, fine; optional 3rd argument LaunderSharmaKE)
python3 run.py cases/halfpipe_medium 1e9 # mesh, then segments of 250 iterations until Nu and f settle (monitor.json)
python3 post.py cases/halfpipe_medium    # h, Nu, f, pressure gradient, local h, y+ (post.json)
python3 runqueue.py plain_coarse plain_medium plain_fine     # several cases in turn, resumable
python3 summarise.py                     # results.json: all cases, correlations, mesh studies, second model, duty
python3 export.py cases/plain_fine plain.json                # compact solved fields
python3 results_md.py                    # RESULTS.md (needs the paper source; skip in the standalone zip)
python3 jacket_appendix.py               # jacket coefficient, U and capacity for your own vessel
```
The cases of the paper: `pipe_medium` (turbulent validation), `plain_*`, `halfpipe_*` and `dimple_*` at the three
levels, and `halfpipe_medium_LaunderSharmaKE`. CPU times per case are listed in RESULTS.md; the straight channels take
2 to 10 minutes of one core, the turbulent pipe about an hour (its force balance settles slowly), the dimple cells up to
about an hour including the temperature solves.

The zip ships every case's set-up (`system`, `constant`, `0.orig`), `case.json`, `monitor.json`, `status.json`,
`post.json` and gzipped logs, but no meshes or solved fields. `python3 summarise.py` in a clean unzip rebuilds
`results.json` from the shipped per-case results; to recompute a case from scratch, delete its `post.json`,
`monitor.json` and `status.json` (or the whole folder) and run it again with `run.py` or `runqueue.py`.

## Files
- `jacket.py` reactor, duty and water properties (imported from the Insights jacket post; `post_values.json` is the
  frozen copy), the jacket hardware chosen for the paper, and the correlations (Gnielinski, Dittus–Boelter, curvature
  factor, Lehrer)
- `meshes.py` blockMesh dictionaries (graded rectangle, four-block half disc, O-grid dimple cell), `case.py` the
  OpenFOAM case, `run.py` the segmented run with its convergence test, `runqueue.py` a resumable list of cases
- `foamio.py` ASCII mesh and field reader; `thermal.py` the periodic temperature solver; `post.py` per-case results
- `summarise.py` results.json; `export.py` compact fields; `validate.py` laminar checks; `make_zip.py` the downloads
- `results.json`, `validation.json`, `RESULTS.md` every number the paper quotes, and where it comes from

## Limits
Straight sections (curvature only through the correlation's factor), no baffle leakage, idealized dimples (uniform gap,
cylindrical posts), no nozzles, turns or entrance lengths, constant water properties. See the paper.

Quak Foo Lee, Chmltech Ltd., Vancouver, BC. Released with the paper for reuse; cite the paper.
