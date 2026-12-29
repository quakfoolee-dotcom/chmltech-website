# EEC20 · Self-assessment key

Check the service boundary before comparing your results. An hourly maximum alone cannot verify a 15-minute demand constraint.

## Historical audit

| Test | Independent result |
|---|---|
| Ordering | Both years cover 365 complete days with aligned hour and day identifiers. Each has 6,000 production hours, 300 days with 20 production hours per day. |
| Original receipts | 40,000 t, 6,500 MWh electric, 42,000 GJ fuel. Unconstrained maximum 1,206.370 kW. 900 hourly averages exceed 1,100 kW. |
| Freeze | Each fifth seven-day block withheld. 295 training days and 70 holdout days. All frozen coefficients agree with independent QR. |
| Holdout | Actual minus predicted bias −0.01621 MWh and +0.05176 GJ per day. RMSE 0.12340 MWh and 1.37562 GJ per day. |
| Reporting totals | 36,000 t, 5,246.625 MWh main electricity, 120.000 MWh separate auxiliary electricity and 30,019.813 GJ fuel. Reconciled electricity 5,366.625 MWh. |
| Adjusted reference | 6,107.817 MWh electricity and 38,481.813 GJ fuel, equivalent to 16,797.210 MWh of site energy at 3.6 GJ/MWh. |
| Decision | 3,091.748 MWh avoided, or 18.4063%. The supplied 200 MWh combined standard uncertainty gives a normal 95% interval of 2,699.748 to 3,483.748 MWh at 1.96. Lower endpoint misses 20% of the fixed adjusted reference by 659.694 MWh. Withhold the guarantee. |
| Load export | Reporting hourly peak including the second service is 1,035.174 kW. No hourly exceedance. Hourly kWh give average kW because each interval lasts exactly one hour. Subhourly peaks remain unknown. |

The 200 MWh standard uncertainty is a supplied teaching assumption. The blocked residuals do not establish its value. Treating the reference as fixed in the comparison is an explicit contract convention. The checkpoint protects against accidental overwriting but the learner must retain the dated file and avoid retrospective tuning. This historical exercise uses separate readings from the annual lesson screen.

## Retrofit screen

The independent enumeration agrees on all 2,048 combinations and identifies 378 feasible packages. Gas and electricity savings apply multiplicatively to their respective original purchases, with coincident auxiliaries added afterward. Up to 3 GJ of remaining fuel per production hour may be displaced using 80% boiler efficiency and a heating COP of three. The full substitution adds 222.222 kW. The flexibility option removes 80 kW in hours 17 and 18 and restores 42 kW in hours 19 through 22 on the same 300 production days. That shifts 48.0 MWh out and adds 50.4 MWh back.

The bid model uses CAD 0.10/kWh, CAD 12/GJ and an annual charge of CAD 180 per kW of yearly peak, equivalent to billing that same peak for all twelve months at CAD 15/kW. This is a stipulated proxy. It differs from computing each calendar month's peak separately. Maintenance is charged annually, capital at year zero, and the 15 equal end-of-year net cash flows are discounted at 6% real.

| Screen | Independent result |
|---|---|
| Capital, outage and import limits | 2,000 kCAD, 160 h and 1,100 kW. Import must remain nonnegative. |
| Highest feasible NPV | Pump control, compressed air, combustion, dryer recovery, chiller and lighting. 1,140 kCAD, 120 h, peak 1,019.157 kW. NPV 696.012 kCAD. |
| Best proposal receipts | 5,499.850 MWh and 34,972.711 GJ, 16.2505% less site energy than the original plant. |
| Runner-up | NPV 686.769 kCAD. The advantage is only 9.243 kCAD, so bid or performance uncertainty could reverse this choice. |
| If at least 20% forecast savings are mandatory | Ten feasible combinations meet that point estimate. The greatest NPV is 564.483 kCAD for motors, pump control, compressed air, condensate, combustion, dryer recovery and chiller. Capital 1,480 kCAD, 157 h, peak 1,023.259 kW, forecast savings 20.2634%. |
| Stronger lower-endpoint criterion | The largest point reduction among all feasible packages is 21.4701%. Applying the historical 200 MWh standard uncertainty to a new design would require 22.1578% against the original reference. No package reaches that hypothetical threshold. A separate prediction uncertainty would have to be justified. |

## Scope and teaching controls

- Interpret the original load as unconstrained historical demand, with 1,100 kW used as a future design screen. A hard historical ceiling would conflict with the supplied baseline.
- The calculations assume all shutdowns fit their separate allowance, first-year commissioning is complete and service persists unchanged for 15 years. They omit downtime losses, performance decay, fuel and electricity escalation, individual equipment limits and cold-weather derating. Confirm product quality, source heat and recovery-period feasibility separately.
- Every reporting driver falls within its individual training bounds when zero-output days are retained. Among operating days alone, 55 are below the smallest positive training tonnage and 35 exceed the training maximum intensive fraction. Flag both for independent checks before contractual reliance.
