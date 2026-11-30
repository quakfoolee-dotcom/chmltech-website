# Red team: CFD series Part 1, "What CFD Is, and When It Is Worth Paying For"

Slug `what-cfd-is-and-when-it-is-worth-paying-for`. Reviewed 2026-11-30 against RED_TEAM.md / BRIEF.md (V5.88).

## What was checked

- **Engine code** (`assets/js/cfd-lbm.js`), line by line. D2Q9 weights and equilibrium are correct. TRT is correct: the symmetric and antisymmetric equilibria are split correctly, the rest population relaxes with ω+, and τ− = ½ + ¼/(τ+ − ½) gives Λ = ¼. Halfway bounce-back is correct for a still wall. The momentum-exchange force Σ 2 e_i f_i* uses post-collision populations on the wall links, which is correct. The Zou–He left inlet is correct: ρ = (f0+f2+f4+2(f3+f6+f7))/(1−u), f1 = f3 + ⅔ρu, f5 = f7 − ½(f2−f4) + ρu/6, f8 = f6 + ½(f2−f4) + ρu/6. The free-slip mirror map MIRY is correct. ν = c_s²(τ − ½) with c_s² = ⅓ is correct. Re = U d/ν uses the inlet speed and d, which is the size across the flow, or the chord for the airfoil.
- **Node tests (my own scripts in /tmp/rt)**
  - Developed Poiseuille flow with no-slip walls: the profile matches the halfway-wall parabola to 0.2–0.3%. The viscosity from dp/dx is 0.0064 against 0.0067 set (τ 0.52), 0.0325 against 0.0333 (τ 0.6) and 0.1015 against 0.100 (τ 0.8). The wall force from momentum exchange matches the global momentum balance to 0.3–0.6%. The engine physics is right.
  - `strouhal.js` rerun for d = 12, H/d = 8 (TEND 200, TAVG 100): St 0.1814, zero-cross 0.1824, Cd 1.538, Cl 0.367. This is identical to `run_D12_H8.json`.
  - Moving the inlet from 5 d to 10 d upstream changes St by 0.4% and Cd by 1.2%. Inlet distance is not a significant error.
  - The browser configurations were run in Node for 40–60k steps: main 260×100 grid for cylinder Re 10/40/100, square Re 160 and plate Re 100/160; Compare-all 208×80 grid for all four shapes at Re 160 (τ 0.519, the hardest case). All stayed stable. Mean ρ stayed at 1.000–1.002 and the maximum speed was 0.13–0.18. There was no NaN.
- **Browser** (Playwright, headless Chromium, file:// preview, 1280 and 390 px). There were no console errors and no horizontal overflow. The animation ran at 58–60 fps on one channel and 38 fps in Compare all. I drove it through every shape and Re 10, 40, 100 and 160 for about 7.5 minutes in total. There was no NaN or blow-up.
  - Cylinder, Re 100: St 0.184–0.185, Cd 1.59 (agrees with RESULTS.md).
  - Cylinder, Re 40: "Steady wake / no shedding", Cd 1.92.
  - Plate, Re 160: St 0.228, Cd 1.99.
  - Compare all, Re 160: cylinder Cd 1.41 and St 0.207, square 1.48, plate 1.73, airfoil 0.40.
  - The "water past a 10 mm rod" readout is correct: U = Re·ν/d = Re × 1.0×10⁻⁶ / 0.010 m, which gives 10 mm/s at Re 100 and 16 mm/s at Re 160.
- **Literature** (web)
  - Williamson (1988) fit −3.3265/Re + 0.1816 + 1.6×10⁻⁴ Re gives 0.1643 at Re 100. This agrees with the commonly quoted 0.164.
  - Unconfined Re 100: Posdziech & Grundmann (2007) give Cd 1.33 and St 0.164; Braza et al. (1986) give Cd about 1.4 and St 0.16. Source: the tables in arXiv 2605.02185.
  - ASME PTC 19.3 TW-2016 is the current edition: the ASME notice says it will be revised when a new edition is approved, and none is named. Provansal 1987, Williamson 1996 and Krüger 2017 exist as cited.
- **Other checks.** `cfd_part1_article.py` regenerates the JSON exactly. Canadian spelling is OK. There is no "Drawn by" line. The arrowheads in Figure 1 meet the lines at the midpoint of their bases. The colour sense of the vorticity view is correct: blue is clockwise, which is the upper shear layer.

## Findings

| ID | Severity | Location | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| M1 | major | `strouhal.js` spectral peak → article table, Fig. 3, text, Key points | The parabolic interpolation on the *linear* Hann-window power biases St low by about 0.001. The bin width is ΔSt = 0.01, because every record is exactly 100 d/U long. The true peaks are 0.1824 (d12, H8), 0.1825 (d20, H8) and 0.1730 (d12, H16). The quoted values are 0.1814, 0.1814 and 0.1718. So the article's 0.181 → 0.182, corrected 0.159 → 0.160, "−3.4%" → "−2.9%", H16 corrected 0.161 → 0.162 and "−2.0%" → "−1.3%". | 64× zero-padded FFT and a least-squares sine fit of `lift_*.json` agree to 0.0002. The zero-crossing value for H8 (0.1824) also agrees. | Zero-pad the DFT (e.g. evaluate k in steps of 1/16), or interpolate on log power (Gaussian peak), or fit a sinusoid. Rerun or re-post-process all three runs and regenerate the article. |
| M2 | major | `cfd1.js` tour and idle logic (TOUR_S 32, IDLE_S 60) | The figure does not show shedding while it tours on its own. In the test browser it ran about 200 solver steps/s, because the adaptive `per` sits near its floor of 3. A 32 s tour stop is therefore about 6,400 steps. That is short of the ~11–12k steps the cylinder or plate need before the state turns "Shedding" and St appears (RESULTS.md says so too). Every tour stop shows "Settling / wake forming" and no St. When a reader picks a shape, the tour takes over again after 60 s idle. Shedding only appears at ~55–60 s, so the reader gets ~30 s of the settled readout before the shape changes. Compare all is kicked back to the cylinder the same way. | At 1280 px, after picking the cylinder at Re 100: +30 s "Settling", +60 s St 0.185, then at ~92 s the chip switched to "Square bar". Every tour stop seen was "wake forming". | Advance the tour on solver steps, not seconds: next shape when `sim.time > 15000` and ≥ 32 s. Do not resume the tour after a user pick, or set IDLE_S ≥ 180 s. Optionally start each restart from a stored developed field. |
| M3 | major | `cfd1.js` SAY.plate | "Its drag coefficient is about twice the cylinder's" is contradicted by the readout beside it. | Plate against cylinder on the same grid: 2.19 vs 1.59 at Re 100 (×1.38) and 1.99–2.11 vs about 1.5 at Re 160. Compare all: 1.73 vs 1.41 (×1.2). | Say "Its drag coefficient is well above the cylinder's, because the flow cannot follow a sharp edge round" (no factor). Or quote a sourced open-flow pair and say this channel's values differ. |
| m1 | minor | Article: blockage paragraph and table | The gap-speed correction over-corrects here: free-slip walls, uniform inlet. The corrected values fall *below* experiment and rise as blockage falls. A more honest number is available from the builder's own two channels: extrapolating the raw St linearly to zero blockage gives 0.1824 → 0.1730 → **0.164**, within 0.5% of Williamson. | The values computed in M1. | Keep the correction but add one sentence: "Extrapolating the two channel heights to zero blockage gives 0.164; the simple gap-speed correction slightly over-corrects." |
| m2 | minor | Article: "The drag coefficients in the table are higher than for a cylinder in open flow, for the same reason." | No open-flow value is given, and blockage is not the only cause. Extrapolating Cd to zero blockage gives about 1.41 on the 12-point grid. The 20-point grid is 2% *higher* (1.568 vs 1.538), so Cd is not grid-independent. The open-flow value is 1.33 (Posdziech & Grundmann 2007), or about 1.35–1.4 in other studies. Also, "so the answer no longer depends on the grid" is true for St only. | The run JSONs and the literature above. | "…higher than the 1.33 computed for open flow (Posdziech & Grundmann, 2007), mostly because of the blockage; the drag also still changes by 2% between the two grids, while the frequency does not." Add the reference. |
| m3 | minor | `cfd1.js` SAY.all, and `setShape` comment | "Same inlet, same liquid: the shape alone changes the wake" is false for the airfoil. Its Re is based on the chord (3 d), so its viscosity is 3× higher. The comment "chord 3 d; Re still on d" contradicts `restart()`, which uses 3 d. The "10 mm rod" readout does not apply to the airfoil. | Code: `restart()` sets ν = U·3d/Re for the airfoil. | Say "Same inlet and Reynolds number"; fix the comment; label the readout "10 mm rod (30 mm chord for the airfoil)" or hide it for the airfoil. |
| m4 | minor | Article: thermowell sentence | "…a Reynolds number of about 50,000, fully turbulent". At Re 5×10⁴ a cylinder is subcritical: the boundary layer is laminar and the wake is turbulent. The arithmetic (2 × 0.025 / 1.0×10⁻⁶) is right. | Standard cylinder flow regimes. | "…about 50,000, with a turbulent wake". |
| m5 | minor | Article: "Averaged over many steps, their behaviour obeys the same mass and momentum balances." | This is imprecise. The density and velocity are sums (moments) of the packets at each point and each step, not time averages. LBM recovers the Navier–Stokes equations only at low Mach number. | Krüger et al. (2017), ch. 4. | "Summed at each point, the packets give the density and velocity, and at low speeds these obey the same mass and momentum balances." |
| m6 | minor | RESULTS.md, live-figure check | It says that in the browser at Re 40 the Cd is 2.15. My browser run and a Node run of the identical configuration both give **1.92**. It is not quoted in the article. | Playwright readout 1.92; Node `brow.js` 260×100, d 12, Re 40: 1.920. | Correct to 1.92 and drop the explanation built on 2.15. |
| m7 | minor | `cfd-lbm.js` header | "TRT … places the bounce-back wall halfway between nodes for every viscosity". With Λ = ¼ the wall position is *independent of viscosity* but not exactly halfway; Λ = 3/16 gives exactly halfway for Poiseuille flow. | Ginzburg et al.; Krüger et al. (2017) §10. | "…keeps the bounce-back wall position independent of the viscosity". |
| m8 | minor | `cfd-lbm.js`: zero-gradient outlet (latent, shared engine) | The outlet has no pressure reference. With no-slip walls (Poiseuille test) the mean density grows exponentially: ρ 1.0 → 1.43 in 60k steps at τ 0.52, and → 27 at τ 0.8. Part 1 is unaffected because its walls are free slip (ρ stays 1.001), but any later use with walls would break. | `/tmp/rt/pois2.js` output. | State the limit in the header, or anchor the outlet density, e.g. by scaling outlet populations to ρ = 1 (pressure outlet). |
| m9 | minor | `cfd-lbm.js` `shape('square')` | The "square" is 13 × 12 nodes: \|dx\| ≤ d/2 takes 13 columns, while the 0.3 offset in cy leaves 12 rows. The cylinder is 11 × 12. | Mask count. | Use `dx > -d/2 && dx <= d/2` (and the same for dy) to get d × d. |

The following check out:
- The Williamson value and its use.
- Onset at about 47 and the 3D transition at about 190.
- The thermowell Re arithmetic.
- The PTC 19.3 TW citation.
- The 10 mm-rod readout.
- Re 40 steady (Cl 0.001).
- Stability for every shape over 10–160.
- The article's guidance on where CFD pays, where a hand calculation or a test is better, and the five questions. These are sound and well judged for process engineering. The strongest parts are the "inputs unknown" and "result cannot be checked" points.

## Verdict

**FAIL**: 3 majors (M1 St interpolation bias, which changes the headline −3.4%; M2 the tour and idle timing hide the shedding readout; M3 the "about twice" plate drag contradicts the live readout) and 9 minors. The engine is physically sound and stable. All three majors are quick fixes.

## Confirmation pass (2026-11-30)

**How I checked the fixes**
- **St re-measured independently.** I took the saved `lift_*.json` and measured St with my own 128× zero-padded numpy FFT and a least-squares sine fit. Results: 0.1824 / 0.1825 / 0.1729 (sine fit 0.1824 / 0.1825 / 0.1731). These match the `run_*.json` values written by `spectrum.js` / `postproc.js`.
- **Arithmetic.**
  - Gap-corrected St: 0.1596 (−2.9%) on d 12 and 0.1597 (−2.8%) on d 20.
  - 6.25% channel: 0.1621 (−1.4%).
  - Linear extrapolation to zero blockage: 0.1634, which is −0.57% against 0.1643. The article's "0.163, within 0.6%" is right.
  - Cd at zero blockage: 1.414, so "about 1.41" is right.
  - Drag change between grids: 1.538 → 1.568, which is +2%.
- **Article JSON.** It regenerates exactly from `cfd_part1_article.py`.
- **Engine.**
  - The new Zou–He pressure outlet has the correct formulas: u = −1 + (f0+f2+f4+2(f1+f5+f8)), f3 = f1 − ⅔u, f7 = f5 + ½(f2−f4) − u/6, f6 = f8 − ½(f2−f4) − u/6.
  - The default outlet is unchanged.
  - The square mask is now 12 × 12.
- **My Poiseuille test** (no-slip walls, 240 × 22, 40k steps):

| Outlet | τ | Density | Viscosity check | Other |
|---|---|---|---|---|
| Pressure | 0.52 | steady at 1.005 / 1.000 | ν from dp/dx = 0.0067 against 0.0067 set | profile within 0.3% |
| Pressure | 0.8 | steady at 1.073 / 1.000 | ν 0.0996 against 0.100 set | wall force within 3.5% of the momentum balance |
| Gradient | both | still drifts, as the header now says | – | – |

- **Stability with the new square mask** (Re 160, 40k steps): square on 208×80 gives St 0.192 and Cd 1.55; square on 260×100 gives St 0.190 and Cd 1.57. Density stays at 1.001 and there is no NaN.
- **Browser, cold load, no clicks.** I ran the full tour in headless Chromium: 1280 px for 420 s (four stops, then cylinder and square again) and 390 px for 300 s. There were no console errors, no overflow and no NaN. Each stop lasted 65–70 s, about 14–15k steps.

| Stop | State reached | St | Cd | Notes |
|---|---|---|---|---|
| Cylinder | "Shedding" at about 50 s | 0.184–0.185 | 1.59 | |
| Square bar | "Shedding" | 0.170–0.171 | 1.67 | |
| Flat plate | "Shedding" | 0.202–0.207 | 2.08–2.18 | The text says "well above the cylinder's", which agrees with the readout. |
| Airfoil | "Steady wake / no shedding" | none | 0.50 | No false shedding reading. The label reads "30 mm-chord airfoil" at 3.3 mm/s, which is correct: 100 × 10⁻⁶ / 0.03. |

- **Article text, finding by finding.**
  - M1: the table and text now read 0.182, 0.160 and −2.9/−2.8%.
  - m1: the text says the correction "slightly over-corrects" and gives the 0.163 extrapolation. Figure 3 has a diamond for the extrapolated value and its alt text says so.
  - Key points now say "within 0.6% … once the blockage is accounted for".
  - m2: the text cites 1.33 (Posdziech & Grundmann, 2007, J. Fluids Struct. 23(3), 479–499, listed in References), gives 1.41 extrapolated, and says drag changes 2% between grids while St does not.
  - m4: "with a turbulent wake".
  - m5: "Summed at each grid point … at low speeds".
  - m3: the Compare-all text says the airfoil's Re is on the chord and its liquid is three times as viscous. The code comment is fixed.
  - M2: `TOUR_STEPS` 15000 and `IDLE_S` 180.
  - M3: plate wording.
  - m6: RESULTS gives 1.92.
  - m7: header wording.
  - m8: header limit stated, plus the optional pressure outlet.
  - m9: square is 12 × 12.
  - All are confirmed fixed.

**New findings**

| ID | Severity | Location | What is wrong | Evidence | Fix |
|---|---|---|---|---|---|
| n1 | minor | `cfd-lbm.js`, `outlet: 'pressure'` (optional, not used by Part 1) | With a shedding cylinder the pressure outlet reflects pressure waves. The lift picks up high-frequency ringing, and the zero-crossing St becomes meaningless. | Cylinder on 208×80 at Re 160, 40k steps: lift crossings give St 1.72 and Cl swing 1.37; peak speed 0.164 against 0.145 with the default outlet. Not unstable. The plate case was normal (St 0.230). | Add to the header: "the pressure outlet is reflective; use it for steady internal flows, keep the sponge on, and prefer 'gradient' for unsteady wakes". |
| n2 | minor | `content/cfd/part1/RESULTS.md`, two stale lines | Line 44 still says "no open-flow value quoted", but the article now quotes 1.33. Line 51 still says "Node on the same blockage: 0.181 and 1.54"; it should be 0.182. | grep | Update both lines. |

**Verdict: PASS.** All 3 majors and 9 minors are fixed and confirmed. There are 2 new minors (n1, n2) and no blockers or majors.
