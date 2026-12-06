# How fine does the mesh need to be? Model and desktop package (Chmltech Online Journal, Vol. 106, Issue 31)

Accuracy against computing time on three process CFD cases, with OpenFOAM v1912:

- **Lid-driven cavity at Re 1,000** (`meshcost/cavity.py`): three mesh families (uniform second-order, packed toward
  the walls, uniform first-order) from 20 × 20 to 320 × 320 cells, against the spectral benchmark of Botella and
  Peyret (1998).
- **Half-pipe jacket channel** (`meshcost/halfpipe.py`): the Issue 26 jacket model (`jacket/`, unchanged) on a
  refinement ladder one level coarser and one finer than Issue 26, plus a ladder that changes only the first cell at
  the wall.
- **Stirred reactor** (pitched-blade turbine): the three-mesh study of Issue 24, reanalysed (`stirred_mesh_study.json`).

## Requirements
- OpenFOAM v1912 (the Ubuntu/Debian `openfoam` package; `source /usr/share/openfoam/etc/bashrc`)
- Python 3 with NumPy and SciPy (the jacket temperature solver and the reactor post-processing need them; the
  cavity, `gci.py`, `summarise.py` and the appendix script need only the standard library)

## Rebuild the results
```
cd meshcost
python3 summarise.py          # results.json from the shipped per-case files (cases/*/run.json, post.json, ...)
```
The zip ships each case's set-up (`system`, `constant`, initial fields), small result files and the solver logs
(gzipped: `zcat log.simpleFoam.01.gz`), so the CPU times and residuals can be checked, but no meshes or solved fields. To recompute a case from scratch, delete its result files (or the whole folder) and run it again:
```
python3 cavity.py run lu80 && python3 cavity.py post lu80      # names: lu<N>, gw<N>, up<N>
python3 halfpipe.py run hp_L1                                   # names: hp_Lm1, hp_L0 ... hp_L4; hp_W0 ... hp_W4; hp_G0 ... hp_G4
python3 thermal_time.py hp_L1                                   # CPU time of the temperature solve
./queue.sh                                                      # every case of the paper in turn, resumable
```
CPU times in the paper are the solver's own (OpenFOAM's ExecutionTime), on one core of a shared 2.3 GHz cloud Xeon.
Your times will differ; the ratios between meshes are the useful part.

## Run the finest meshes on your own PC (`desktop/`)
The workspace that produced the paper has two shared cores and runs of at most a few hours. `desktop/run_desktop.sh`
runs one level finer than the paper on your own machine: Linux, or Windows with WSL, and OpenFOAM v1912. Ubuntu 20.04
and 22.04 ship it as the `openfoam` package (`sudo apt install openfoam`); later Ubuntu releases ship newer versions,
whose results and CPU times may differ slightly. Plan for the memory in Table 6 of the paper (the jacket's temperature
solve is the largest step for the jacket):
```
cd desktop
./run_desktop.sh cavity     # gw640 and lu640: about 410,000 cells each
./run_desktop.sh jacket     # hp_L4: 256,000 cells; its Python temperature solve needs about 4.3 GB
./run_desktop.sh reactor    # pbt_xfine: an estimated 1.3 million cells; the longest run (see the paper, Table 6)
python3 collect.py          # writes desktop_results.zip (small result files only) to send back
```
Each run restarts where it stopped if interrupted: run the same command again. Table 6 of the paper gives the
estimated CPU time and memory of each, and the value the extrapolation predicts, so you can see how close it came.

## Files
- `meshcost/` — `cavity.py`, `halfpipe.py`, `reactor_xfine.py` (case writers and runners), `gci.py` (Celik et al. 2008
  procedure), `summarise.py`, `thermal_time.py`, `mem_probe.py` and `mem.json` (measured peak memory), `queue.sh`, `meshcost_appendix.py` (the paper's appendix: a mesh study
  calculator), `results.json`, `RESULTS.md` (every number in the paper and where it comes from), `cases/`
- `verify_numbers.py` and `results_md.py` check the paper's numbers and list their sources; they need the site repository
  (the paper source and the Issue 24 and 26 result files), not just this download
- `jacket/`, `stirred/` — the Issue 26 and Issue 24 model scripts that this study reuses, unchanged
- `desktop/` — `run_desktop.sh`, `collect.py`

Chmltech Ltd., Vancouver, Canada. https://www.chmltech.com
