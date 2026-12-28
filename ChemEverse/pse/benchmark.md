# PSE20 independent challenge · Can a better fit justify changing flow?

**Recommendation for this synthetic case** — Keep the twin advisory. The fitted twin improves on the nominal forecast, and the chosen flow meets the sampled quality screen. Its largest underprediction on the final test is more than three times the chosen allowance. A successful single run cannot establish reliable constraint protection.

## Reproduce the investigation

Run `python benchmark.py` in a writable directory using Python 3.9 or newer. The script uses the standard library and replaces `benchmark.csv` in that directory. Run it with assertions enabled. All records, disturbances, prices and criteria are invented. No external data or control connection is needed.

The main lesson generates data with the same structural model used for prediction. **This challenge uses a distinct synthetic plant.** It keeps the nominal and calibrated forecasting rules, then confronts them with simultaneous solute balances, a feed–effluent heat exchanger, temperature-dependent kinetics and an unseen disturbance. The challenge is independent of the browser code and does not validate a real plant.

## Protocol

| Minutes, inclusive | Permitted use | Held out |
|---|---|---|
| 0–39 | Calculate the predictions first, then update the rate from the historian. | True concentration and all subsequent observations |
| 40–59 | Keep the fitted rate fixed. Estimate a detector threshold from these healthy residuals. | Generator truth for fitting, future observations |
| 60–100 | Compare alarms on paired healthy and biased records with the same underlying process and noise. | Both records from all model and threshold updates |
| 101–160 | Choose one constant flow using only the frozen twin and known feed schedule. Run the challenger afterwards. | True initial plant state, changed thermal conditions, challenge results |

Use the nominal and fitted columns for open-loop forecasts. Ground truth is available for retrospective scoring. The archived CSV includes answers. For an honest exercise, write down your detector and flow choice before examining any observation beyond its permitted block. Once a test informs a redesign, create another test for the redesigned model.

## Physical challenge plant

A stream of constant volumetric flow F enters the cold side of a recuperator, then a mixed reactor, the hot side of the same exchanger, and a separator with a mixed upstream holdup. A solute disappears by a first-order reaction in the reactor only. The separator recovers 80% of the exiting solute mass. Its measured quantity z is recovered mass flow divided by total feed flow. Computing the concentration in the collected product stream would also require the product volumetric flow.

| Quantity | Value and unit |
|---|---|
| Time, flow | 1 min reporting interval, 1 L/min through minute 100 |
| Reactor, hot side, separator volumes | 5 L, 10/3 L, 4 L |
| Initial solute concentrations | 1, 1, 0.375 g/L respectively |
| Initial reactor and hot-side temperatures | 25, 23 °C |
| Volumetric heat capacity C | 4.2 kJ/(L K) |
| Reactor heater duty H | 16.8 kJ/min |
| Conductance UA | 4.2 kJ/(min K) through minute 100, then 2.8 |
| Reference loss constant | 0.105/min at 25 °C, used only in the generator |

At integer minute k, the schedule applies over the preceding interval (k−1, k]. Sample 0 records the initial state. The feed solute concentration is 1.8 + 0.3 sin(0.17k) g/L. Raw feed temperature T₀ is 19 + 3 cos(0.14k) °C. After minute 100 an additional 1 K decrease accompanies the conductance loss. Arguments of trigonometric functions are in radians. Assume constant liquid properties, negligible heat of reaction and negligible cold-side holdup. Reaction and wall heat losses outside the reactor are neglected.

With W = FC, energy conservation in the mixed cold side gives W(Tcold − T₀) = UA(TE − Tcold). Eliminating Tcold gives the internal heat flux Q. Reactor and hot-side energy inventories evolve together.

```text
Q = W UA (TE − T₀) / (W + UA)
C VR dTR/dt = W (T₀ − TR) + Q + H
C VE dTE/dt = W (TR − TE) − Q
```

The internal transfer Q cancels when the two energy balances are added. The thermal response determines activity A = exp[0.04 (TR − 25)], with 0.04 in inverse kelvins. This empirical factor only describes the hypothetical challenge.

```text
VR dCR/dt = F (Cfeed − CR) − VR (0.105/min) A CR
VE dCE/dt = F (CR − CE)
VS dCS/dt = F (CE − CS)
z = 0.8 CS
```

The exchanger conserves species while delaying the outlet response. The rejected fraction accounts for the remaining 20% of solute outflow. The plant uses a fourth-order Runge–Kutta integration with 0.1 min steps, holding the external schedule fixed within each reporting interval.

## Reduced twin and forecast checks

The reduced twin retains the lesson’s ordered one-minute updates, using the newest upstream concentration at each downstream stage. It prescribes activity as 1 + 0.2 cos(0.14k). It has no access to the challenge thermal states. For a different flow the discrete transfer fractions are FΔt/V. The nominal rate is 0.08/min. The fitted version starts there, then adds 0.015 times predicted minus measured recovery through sample 39 and clips the result to [0.01, 0.20]/min. The gain has units L/(g min). This heuristic gives **0.1082063/min**. It absorbs model error, timing error and noise and need not recover the generator constant.

Forecast error is prediction minus latent recovery. Bias is the mean signed error and RMSE is the square root of the mean squared error. All entries use g/L of feed.

| Block | Model | RMSE | Bias | Largest absolute error |
|---|---|---:|---:|---:|
| 40–59 | Nominal | 0.077921 | 0.077523 | 0.085882 |
| 40–59 | Fitted | 0.027417 | −0.023039 | 0.041896 |
| 60–100 | Nominal | 0.088374 | 0.081887 | 0.127745 |
| 60–100 | Fitted | 0.044030 | −0.012558 | 0.083438 |
| 101–160 | Fitted at chosen flow | 0.067366 | −0.020018 | 0.127893 |

## Bias detection

Each healthy reading adds 0.025[sin(2.3k) + 0.5 cos(0.67k)] g/L to z. The paired faulty instrument gains an extra 0.10 g/L at minute 60. The deterministic noise scale serves only to reproduce a trace.

The detector uses reading minus prediction, the opposite sign to the forecast table. Freeze the validation mean plus the greater of three sample standard deviations and 0.045 g/L. This gives an upper threshold of 0.103914 g/L. Starting at minute 60, flag only after three consecutive exceedances. Clear the flag upon a nonexceedance.

- The healthy control produced 0 flagged samples in 41 observations.
- The biased instrument first triggered at minute 65, five minutes after onset. It flagged 12 of 41 samples, with episodes starting at minutes 65 and 92.
- Intermittent alarms demonstrate limited sensitivity. A residual alone cannot distinguish meter error from process mismatch. This upper-tail detector does not screen for negative shifts. No statistical false-alarm guarantee follows from one deterministic trace.

## Economic decision before revealing the test

The frozen model compares 14 constant flow values from 0.75 to 1.40 L/min in 0.05 L/min increments. Keep only candidates whose largest minute-end prediction plus 0.04 g/L is at most 1.20 g/L. This illustrative upper specification represents a downstream loading limit per litre of feed. The reserve is an engineering assumption with no confidence level. If every candidate fails, withhold the recommendation.

Maximize the sum of 60 one-minute contributions. The recovered solute earns 0.22 USD/g, feed solute costs 0.07 USD/g, pumping costs 0.035 USD/min times the cube of F divided by 1 L/min, and the heater uses 0.0004 USD/kJ. There is no terminal inventory credit, so this is a finite-campaign comparison.

| Result | Frozen forecast | Withheld plant |
|---|---:|---:|
| Chosen flow (L/min) | 1.15 | 1.15 |
| Maximum minute-end recovery (g/L) | 1.144174 | 1.149381 |
| Contribution over 60 min (USD) | 2.27937 | 2.58325 |

The next candidate at 1.20 L/min predicted 1.165520 g/L and failed the reserved screen. After the choice, the challenger evaluated all candidates from the same independently simulated state at minute 100. The best feasible choice in hindsight was 1.25 L/min, earning 2.65683 USD. The selected flow gave up 0.07358 USD over the hour. Neither sampled peaks nor the chosen allowance guarantee continuous compliance.

## CSV guide

The 175 data rows comprise 101 chronological records, 14 decision rows and 60 withheld records at the chosen flow. Use `period` to distinguish them. Blank entries are inapplicable. `reading_g_L` is the injected historian, `healthy_g_L` is the matched control, and `truth_g_L` is latent recovery. Decision rows contain maximum sampled recovery, total contribution, and feasibility flags. `choice` is one for the selected decision and its withheld time series. The selection uses forecast columns only.

## Independent checks

- The script checks a steady equilibrium at three flows, material and energy cancellation, positive concentrations in the historical trajectory and detector persistence. Halving the RK4 step changed sampled recovery by at most 1.87 × 10⁻⁹ g/L, including all 14 challenge runs.
- In a separate audit, the reduced twin replayed 27 combinations of the lesson’s low, centre and high settings. Its 5,454 nominal and calibrated outputs agreed with the lesson within 6.7 × 10⁻¹⁶ g/L.
- A second numerical implementation used solute masses, thermal inventories, an explicit cold-side outlet calculation and SciPy DOP853 integration. It agreed with the reference to within 2.0 × 10⁻⁹ g/L at 940 noninitial sampled times across the history and all choices. SciPy is unnecessary for the downloadable script.

## Student challenge

Propose a two-sided detector, a new validation split and a conservative flow-selection rule. Quantify missed detection, latency, lost contribution and constraint violations on a new disturbance sequence. Explain which additional temperature or assay measurement would most improve diagnosis. State what evidence you would require before extending the operating envelope.
