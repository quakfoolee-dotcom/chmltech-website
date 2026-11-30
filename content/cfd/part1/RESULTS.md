# CFD series Part 1: results and where each number comes from

Article source: `content/articles/cfd_part1_article.py` (reads the `run_*.json` files below; no number is typed in).
Engine: `assets/js/cfd-lbm.js` (D2Q9, TRT collision with magic parameter 1/4, halfway bounce-back with
momentum-exchange force, Zou–He velocity inlet, zero-gradient outlet with a viscous sponge in the last 12% of the
channel, free-slip top and bottom). Figure: `assets/js/cfd1.js`, markup `content/articles/fig3d/cfd1.html`,
styles `assets/css/cfd1.css`.

## Validation runs (Node, same engine file as the browser)

`node strouhal.js D H/D L/D Re` with `TEND=200 TAVG=100` (run length 200 d/U, statistics over the second half).
Inlet speed 0.06 lattice units, cylinder centre at 5 d from the inlet, 0.3 node off the channel centreline.
Shedding frequency = peak of the Hann-windowed spectrum of the lift force for 0.05 < St < 0.5, zero-padded 16 times
with log-parabolic peak interpolation (`spectrum.js`, used by `strouhal.js` and by `postproc.js`, which re-reads the
saved lift histories); a least-squares sine fit agrees to 0.0002. (Red team M1: the first version interpolated linear
power on bins 0.01 wide and read St about 0.001 low: 0.1814 / 0.1814 / 0.1718.) Zero-crossing values are saved too (`StZeroCross`); in the 16 d channel they are wrong (0.247)
because transverse acoustic waves between the free-slip walls add extra crossings, which is why the spectral
peak is used.

| File | d (nodes) | H/d | Blockage | Re | tau | St (spectral) | St zero-cross | Cd | Cl amplitude | CPU s |
|---|---|---|---|---|---|---|---|---|---|---|
| run_D12_H8.json | 12 | 8 | 12.5% | 100 | 0.5216 | 0.1824 | 0.1824 | 1.538 | 0.367 | 69 |
| run_D20_H8.json | 20 | 8 | 12.5% | 100 | 0.5360 | 0.1825 | 0.1826 | 1.568 | 0.430 | 495 |
| run_D12_H16.json | 12 | 16 | 6.25% | 100 | 0.5216 | 0.1729 | 0.2469 (contaminated) | 1.476 | 0.684 | 170 |
| run_D12_H8_Re40.json | 12 | 8 | 12.5% | 40 | 0.5540 | none (steady) | – | 1.877 | 0.001 | 102 |

Lift histories: `lift_D*_H*_Re*.json` (lift coefficient every 10 steps).

## Numbers quoted in the article

| Quoted | Value | Source |
|---|---|---|
| Experimental St at Re 100 | 0.164 (0.1643) | Williamson (1988) fit, St = −3.3265/Re + 0.1816 + 1.6×10⁻⁴ Re, valid 49 < Re < 178; computed by `st_will()` |
| Onset of shedding | about 47 | Provansal, Mathis & Boyer (1987); Williamson (1996) |
| 3D wake transition | about 190 | Williamson (1996), mode A |
| Solver St as measured (12.5% blockage) | 0.182 | run_D20_H8 0.1825 (run_D12_H8 0.1824) |
| Gap-speed corrected St | 0.160 (−2.8% on d 20, −2.9% on d 12) | St × (1 − blockage); `gapc()`; over-corrects slightly |
| 6.25% blockage | 0.173 measured, 0.162 corrected (−1.4%) | run_D12_H16 |
| St extrapolated to zero blockage | 0.163 (0.1634, −0.6%) | linear in blockage from run_D12_H8 and run_D12_H16; `extrap()` |
| Cd extrapolated to zero blockage | about 1.41 | same extrapolation of Cd |
| Open-flow Cd at Re 100 | 1.33 | Posdziech & Grundmann (2007), 2D computation |
| Drag change between grids | 2% (1.538 → 1.568) | run_D12_H8, run_D20_H8; St unchanged |
| Re 40 steady | Cl amplitude 0.001 vs 0.37 at Re 100 (same grid) | run_D12_H8_Re40, run_D12_H8 |
| Drag coefficients 1.54 / 1.57 / 1.48 | | runs above; compared in the article with the open-flow 1.33 (Posdziech & Grundmann 2007) and the solver's zero-blockage extrapolation, about 1.41 |
| Thermowell example Re ≈ 50,000 | 2 m/s × 0.025 m / 1.0×10⁻⁶ m²/s | water at about 20 °C |
| Figure 2 "water past a 10 mm rod" | Re × 1.0×10⁻⁶ / 0.010 m | 10 mm/s at Re 100 |

## Live figure (browser) check

Headless Chromium (Playwright), cylinder, Re 100, grid 260 × 100, d = 12, inlet 0.1: after about 12,000 steps the
live readout settles at St 0.184–0.185 and Cd 1.59 (Node on the same blockage: 0.182 and 1.54; the browser runs at
a higher inlet Mach number, 0.1 against 0.06). Re 40: "Steady wake, no shedding", Cd 1.92 (red team m6: the earlier 2.15 here was a misread; a Node run of the
identical browser configuration also gives 1.920. Node at u = 0.06 and 12.5% blockage: 1.88).
No console errors at 1280 px or 390 px; screenshots in `shots/`.

## Stability limits (set the Figure 2 controls)

`node stability.js D u Re steps [shape]`: d = 12 at inlet 0.1 is stable for all four shapes to Re 160 (tau 0.5225)
and unstable at Re 220 (tau 0.516); d = 7 is unstable at Re 160, d = 10 is stable. Hence the Re slider stops at 160
and the "Compare all" channels use d = 10 (208 × 80). Before the Zou–He inlet and the outlet sponge were added the
solver also went unstable at the inlet at tau 0.52; both fixes are in the engine.

## Known limits (stated in the article)

- 2D and laminar; real plant flows past objects are 3D and turbulent.
- Blockage 12% in the figure (12.5% in the Node runs) raises St and Cd; the correction used is a simple one.
- The browser runs at inlet Mach number 0.17 (0.1 lattice), so its numbers differ slightly from the Node runs.

## Red team fixes to the engine (V5.88, after review)

- Header: TRT with magic parameter 1/4 keeps the wall position independent of viscosity (not exactly halfway; 3/16 is).
- Outlet: `opts.outlet = 'pressure'` adds a Zou–He pressure outlet at density 1. The default zero-gradient outlet has
  no pressure reference; this is now stated in the header. `node poiseuille.js tau outlet` (no-slip walls, 200 × 34,
  60,000 steps): pressure outlet mean density 1.002 at tau 0.52 and 1.019 at tau 0.8, steady; gradient outlet at tau
  0.8 drifts 2.74 → 7.41 → 20.0. Part 1 keeps the default: its walls are free slip and its density stays at 1.000–1.002.
- Square mask is now exactly d × d (12 × 12 nodes in the figure; it was 13 × 12).
- Stability rechecked after the changes: square and cylinder at Re 160 on d 12, square and plate at Re 160 on d 10,
  20,000 steps each: all stable.

## Red team fixes to the figure

- Tour stops last at least 32 s and 15,000 solver steps (`TOUR_STEPS`), so shedding and the St readout appear in
  every stop even on slow computers; after a reader's pick the tour waits 180 s (`IDLE_S`).
- Plate text no longer says "about twice the cylinder's drag" (live values: 2.19 against 1.59 at Re 100).
- Airfoil: the readout label switches to a 30 mm-chord airfoil, and the Compare-all text says its Reynolds number is on
  the chord, so its liquid is three times as viscous.
