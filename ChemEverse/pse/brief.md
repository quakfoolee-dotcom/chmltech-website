# PSE20 · A flow decision under uncertain recovery

Your role is to recommend a constant feed rate for the next hour or to withhold the recommendation. All data and prices are synthetic. Nothing connects to equipment.

1. Use historian.csv. The historian reports time, flow, feed concentration and a noisy recovery reading. The simulated plant has five hidden states. The reduced twin propagates three quantities. Solve the reduced twin in the lesson using its prescribed multiplier. Start at 0.08/min. Use the measured reading only after making each prediction. Fit on minutes 0–39, then freeze.
2. Use 40–59 for a healthy comparison. Compute the residual as reading minus forecast. Set the upper limit to its mean plus the larger of three sample standard deviations and 0.045 g/L. Require three successive exceedances. Clear on the next nonexceedance. Apply only to minutes 60–100. Record your first alarm and a possible alternative explanation.
3. Inspect candidates.csv. Predicted peaks are minute-end samples. Keep only flows with forecast peak plus 0.04 g/L at most 1.20 g/L. Select the highest predicted contribution among retained flows or abstain if none pass. Record your choice before opening the solution.
4. Check the economics independently if desired. The feed concentration in g/L follows 1.8 + 0.3 sin(0.17k) at minute k. Simulate minutes 101–160. Use turnover rates F/5, F/(10/3) and F/4 per minute for flow F in L/min. Revenue is USD 0.22 per gram recovered. Feed costs USD 0.07 per gram of feed solute. Subtract USD 0.035 times cubed numerical flow and USD 0.0004 per kJ of heater duty at 16.8 kJ/min. Settle recovery using each minute-end sample as the rate for that minute. Sum the sixty one-minute contributions without terminal credit.
5. Open validation.csv for all 14 flows and the benchmark.csv and benchmark.md files from the audit bundle only after recording the choice. Compare sampled peak against specification, and the largest pointwise underprediction against the reserve. Count false alarms on the matched healthy stream. State what evidence would change your recommendation.

Submit the time split, balance check, detector result, ranked choices and decision in a two-page memo. Include your runnable notebook.

## Reduced twin for the forecast

Initialise reactor concentration R and hot-side concentration E at 1 g/L and recovery z at 0.3 g/L of feed. Use a one-minute step. Let a = F/5, b = F/(10/3), d = F/4 denote the numerical turnover fractions for that step. Start with the minute 0 reading and no state advance. For k ≥ 1 use these updates in order.

    R_new = (1 − a − r (1 + 0.2 cos(0.14 k))) R + a Cfeed
    E_new = (1 − b) E + b R_new
    z_new = (1 − d) z + 0.8 d E_new

Here r is the numerical loss constant in min⁻¹. At each training minute including zero, record the forecast first. Then add 0.015 times (forecast − reading) to r, limiting the result to [0.01, 0.20]. The gain has units L/(g min). Keep the forecast states, freeze r after minute 39 and continue through minute 100. Start each candidate from the same minute 100 state. Use the reduced model alone for selection. Use the physical model below only for the subsequent challenge.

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

