# Valve cavitation CFD model (Chmltech Online Journal, Vol. 106, Issue 34)

Cavitation in a Globe Valve: CFD Against the Recovery-Factor Method. Quak Foo Lee, Chmltech Ltd., Vancouver, BC.

Water at 20 °C in a 2 in. Schedule 40 line (inside diameter 52.5 mm) through two axisymmetric restrictions, solved with
OpenFOAM v1912 on a 5° wedge:

- `orifice`: a square-edged orifice plate, β = 0.5, 1 mm thick, the check case against ISO 5167-2;
- `orificedev`: the same orifice plate with a fully developed inlet profile mapped from a periodic pipe run (`pipe_c/m/f`);
- `trim`: the trim of a single-seated globe valve with a flat disc plug, flow under the plug, at full, half and quarter
  lift (lift 0.25, 0.125 and 0.0625 seat diameters). The S-shaped body passages of a real globe valve are left out.

## Files

| File | What it does |
|---|---|
| `valve.py` | Geometry, water properties, ISO 5167-2 and IEC 60534-2-1 hand methods |
| `meshes.py` | Axisymmetric block meshes (blockMeshDict) at three levels |
| `case.py` | Writes a single-phase (simpleFoam) or cavitating (interPhaseChangeFoam) case |
| `run.py`, `runqueue.py` | Run single-phase cases in segments of 500 iterations to convergence (resumable) |
| `run_cav.py`, `cavqueue.py` | Run cavitating cases in segments of 0.01 s to 0.06 s of flow time (resumable) |
| `post.py`, `foamio.py` | Post-processing in Python (function objects fail in this OpenFOAM build) |
| `summarise.py` | Collects everything into `results.json` |
| `export.py` | Resamples solved fields for the figures into `fields/` (not shipped; needs the solved cases) |
| `results_md.py` | Writes `RESULTS.md`: every number in the paper with its source |
| `valve_appendix.py` | The appendix script: flow, choked pressure drop and cavitation regime by IEC 60534 |
| `reach.py` | How far the vapour reaches downstream at the end of each cavitating run (`reach.json`; needs the fields) |
| `make_zip.py` | Builds this download |

`cases/<name>/` holds each case's set-up (`system/`, `constant/`, `0.orig/` for single-phase cases), `case.json`,
`status.json`, `monitor.json` (single-phase) or `history.json` (cavitating), `post.json` (the post-processed final time) and
gzipped logs. Meshes and solutions are not shipped.

## Reproduce the numbers

    python3 -I summarise.py --from-zip     # rebuilds results.json from the shipped post.json, status.json and history.json
    python3 -I results_md.py               # needs the paper source; skip outside the website repository

## Rerun from scratch (OpenFOAM v1912; about 12 CPU-hours on one core, plus meshing)

    source /usr/share/openfoam/etc/bashrc
    python3 runqueue.py orifice_c orifice_m orifice_f trim_full_c trim_full_m trim_full_f trim_half_m trim_quarter_m
    MAXIT=8000 python3 run.py cases/trim_full_m 1e9; MAXIT=8000 python3 run.py cases/trim_full_f 1e9   # continue to convergence
    python3 run.py cases/pipe_c 1e9; python3 run.py cases/pipe_m 1e9; python3 run.py cases/pipe_f 1e9  # developed-inlet precursors
    for l in c m f; do python3 run.py cases/orificedev_$l 1e9; done
    MAXIT=6000 python3 run.py cases/trim_full_c_upw 1e9        # steady trim with the first cavitating sweep's schemes
    python3 cavqueue.py orifice c 500 350,250,200,150,100,60,30,10
    python3 cavqueue.py trim c 500 350,250,200,150,100,60,30,10 full
    python3 cavqueue.py trim c 500 350,250,60,30 full cavll    # matched (limitedLinear) schemes
    python3 summarise.py

Case set-ups are written by `case.py` (see its usage line); the shipped `cases/` folders already hold them.

The cavitating cases start from the single-phase solution on the same mesh, so run the single-phase cases first.
Every solver dictionary sets `minIter 1`: in this OpenFOAM build a field's solve can otherwise be skipped silently.
