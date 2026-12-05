# Browser lattice Boltzmann engine: test harness

Chmltech Online Journal, Vol. 106, Issue 27: *A Flow Solver in the Browser: The Lattice Boltzmann Method Behind the
Live CFD Figures*. Quak Foo Lee, Chmltech Ltd., Vancouver, BC.

This folder reproduces every number in the paper. The engine, `cfd-lbm.js`, is the file that runs the live flow figures
on www.chmltech.com (D2Q9 lattice, two-relaxation-time collision, halfway bounce-back, Zou–He inlet and outlet,
momentum-exchange force). It runs unchanged in a browser and in Node.

## Requirements

- Node 16 or later (no packages).
- Python 3.8 or later (standard library only) for `run.py`, `summarise.py` and `results_md.py`.
- For the browser speed test only: `pip install playwright` and `playwright install chromium`.

## Reproduce the numbers

From a clean unzip, the shipped run outputs in `out/` already give every result:

    python3 summarise.py        # writes results.json from out/*.json (and runs lbm_appendix.js six times)

To rerun the cases themselves (about 106 CPU-minutes in total on a shared server, the sum of the per-run CPU times in results.json, cpu_total_s; one core per case; the longest single case takes about 5 CPU-minutes):

    node cases.js --list        # every case name
    node cases.js cav_Re1000_N64   # one case: writes out/cav_Re1000_N64.json
    python3 run.py              # all cases one after another, skipping those already in out/ (delete out/*.json first to rerun all)
    node cases.js throughput    # Node speed
    python3 browser_perf.py     # speed in headless Chromium
    python3 summarise.py

Timings depend on the machine; every other number is deterministic and should match `results.json` to the printed digits.

## Files

| File | What it does |
|---|---|
| `cfd-lbm.js` | The engine (copy of `assets/js/cfd-lbm.js` on the site) |
| `lbm.js` | Loads the engine (from this folder, or from the site tree) |
| `spectrum.js` | Strouhal number from the lift history (zero-padded Hann spectrum, checked by a sine fit) |
| `cases.js` | Every case: channel flow (`pois_`), cavity (`cav_`), Mach number (`mach_`), cylinder (`cyl_`), stability map over 400 passes (`stab_`), the live figure's own settings over 400 passes (`live_`), CFD series Part 1's live figure at Re 160 (`p1live_`), the cavity with the first version of the lid, before its corner rule, for comparison (`cavold_`, run with the patched engine that `lbm.js` builds when the case name starts with `cavold_`), `throughput` |
| `run.py` | Runs cases one after another; `python3 run.py cav_ cyl_` runs those groups only |
| `browser_perf.py` | Engine speed in headless Chromium on the live figure's grids |
| `summarise.py` | Reference data (Ghia et al. 1982, Botella & Peyret 1998, Dennis & Chang 1970, Gautier, Biau & Lamballais 2013, Williamson 1988, Posdziech & Grundmann 2007; OpenFOAM results of CFD series Part 3), errors, orders of convergence, Richardson extrapolation, zero-blockage extrapolation; writes `results.json` |
| `results_md.py` | Writes `RESULTS.md` (needs the paper source; it is shipped already written) |
| `lbm_appendix.js` | The paper's appendix: the collide-and-stream step in a force-driven channel. `node lbm_appendix.js 32 0.25` |
| `out/` | One JSON file per run |
| `results.json`, `RESULTS.md` | Results, and the source of every number quoted in the paper |

## Units

Everything is in lattice units: node spacing 1, time step 1, density about 1. Viscosity ν = (τ⁺ − ½)/3; Reynolds number
Re = u N / ν with N the cylinder diameter, cavity side or channel height in nodes; Mach number Ma = √3 u.

## Note on the shipped outputs

The outputs `out/cavold_Re1000_N96.json` and `out/cavold_Re1000_N128.json` were written by an earlier revision of `cases.js` (as cases `cav_Re1000_N96` and `N128`, before the lid's corner rule) that did not yet record the `precision` and `minT` keys; `cavold_Re1000_N64` was rerun with the current harness and reproduced every field of the earlier output. All other outputs come from the current harness.
