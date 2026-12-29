# EEC20 · Can the BC plant defend its claim?

You are the owner’s engineer. Submit two separate findings. First, evaluate a completed project against a 20% purchased-energy guarantee. Then return to the original plant and choose a compliant forward investment portfolio. Use the site’s accepted production and service quality as constraints. All data, performance factors and tariffs are synthetic. The annual teaching cases on the lesson page isolate the decision rule and use different numbers from these two investigations.

## A · Measure a completed improvement

Use EEC20_baseline.csv first. Keep EEC20_reporting.csv closed until you freeze the analysis. Each file contains 8,760 consecutive one-hour periods indexed from zero in local standard time. The files represent different years. Outdoor temperature in °C is a daily mean repeated for each hour. Tonnes are accepted product at constant specification. Intensive tonnes are a subset. The main and second electricity registers are disjoint interval kWh. Gas is purchased GJ on a lower heating value basis. One kWh over one hour is a mean kW. Never infer a 15-minute billing peak from that average.

1. Verify the calendar, dimensions, duplicate keys, range and totals. Reconcile the original year to 40,000 t in 6,000 running hours, 6,500 MWh and 42,000 GJ. A temporary check meter at one branch reads 2% high. Explain why that calibration finding does not justify changing either revenue register. Trace any actual change in the metering boundary.
2. Aggregate to daily observations. Predict daily electricity in MWh and gas in GJ separately. Use a constant, accepted tonnes, intensive tonnes and heating degree days at 16 °C. Reserve every fifth seven-day block, starting with days 28–34. Check bias, RMSE, residual runs and the support of the data in each operating mode. Compare one parsimonious alternative. Freeze the model, exceptions, validation thresholds, uncertainty and claim rule.
3. In a fresh working folder run `python EEC20_audit.py freeze`. The reference script uses both models with all four columns and writes frozen_model.json. It refuses to overwrite a prior freeze. Preserve your own dated choice and keep a copy of the original inputs. This separation is instructional, not an access restriction.
4. Open the reporting year with `python EEC20_audit.py reveal`. Check whether product mix, weather and accepted output differ. Compare main-only and total purchased power. Identify a deterioration in electrical savings by plotting the running residual and comparing earlier and later campaigns. Use trend evidence to propose a field test. The files do not identify the cause.
5. For the fixed adjusted reference, use electric MWh plus GJ divided by 3.6. Subtract the complete reporting boundary. The contract exercise stipulates 200 MWh combined standard uncertainty in the annual difference under a normal approximation. Compare the lower endpoint of a two-sided 95% interval against 20% of the adjusted reference. Distinguish a positive improvement from a demonstrated guarantee. Then estimate a separate uncertainty by resampling whole weeks and discuss shared calibration error and any model bias. Do not quietly replace the contractual rule.
6. Hand off audit_daily.csv and residual_for_EST.csv with a definition of every column. Demonstrate what happens if auxiliary demand doubles for the coldest week. Add one non-routine event of your own and explain why its treatment is or is not defensible.

## B · Recommend a future package

Return to the baseline year. Treat historical demand as unconstrained. A prospective 1,100 kW hourly import limit applies to the retrofit design. Flag the first interval above it and count every exceedance. The current profile can exceed the future limit. For this screen a package must fit CAD 2 million and 160 h of non-overlapping shutdowns. Use 15 operating years, 6% real discount rate, constant end-of-year benefits, no salvage and no escalation. Treat the supplied reductions as bidder estimates. Validate against at least two equipment-level calculations and document any missing data.

EEC20_bids.csv gives nine independent offers. Costs and annual maintenance use thousands of CAD. A share is the fraction avoided on the remaining carrier. Multiply the retention factors separately for electricity and gas. A negative gas share means greater heating demand. Add new auxiliary kW once in each operating hour after applying all reductions. There is no payment for undelivered service. A simultaneous staffing plan may invalidate the additive shutdown assumption.

Two further offers bring the candidate count to 2,048 combinations including no changes.

* **Heat pump** — Capital 550 kCAD, annual upkeep 12 kCAD, shutdown 48 h. Replace up to 3 GJ/h of remaining boiler fuel during production. Boiler efficiency is 80%, heating COP is 3.0. Convert displaced useful heat into electricity. Assume a suitable independent source for screening and calculate the missing source evidence. Stress-test COP 2 and one cold-week source interruption.
* **Batch shift** — Capital 45 kCAD, annual upkeep 2 kCAD, shutdown 4 h. Remove 80 kW from each of hours 17 and 18 on each working day. Add 42 kW in each of hours 19–22. Check the recovery energy, production feasibility and coincident peak. The additional 8 kWh per day is a real penalty.

The example tariff is CAD 0.10/kWh and CAD 12/GJ. For screening, charge CAD 15/kW in each of 12 months on the same annual maximum, equivalent to a full annual ratchet. Repeat with actual synthetic monthly maxima and discuss any ranking change. Exclude fixed charges from avoided cost.

Run `python EEC20_portfolio.py` to write portfolio.csv and design_to_EST.csv. Find the highest feasible NPV. Re-rank requiring a prospective point saving of at least 20% of baseline site energy. Compare these choices with the verified historical result. A projected point saving is insufficient evidence of a contractual guarantee. Test a delayed shutdown, rescale heat recovery to 80% of bid and identify a recommendation that changes. Export the new hourly electricity profile and grid headroom. Report the most adverse hour, the peak penalty and how long any remaining deficit persists.

## Submission and grading

Deliver a two-page management recommendation, audit and verification record, calculations, an annotated meter map, a reproducible notebook and a CSV suitable for EST. Include the strongest rejected proposal and the measurement most likely to change your decision. A well-supported refusal to certify earns full credit.

| Criterion | Marks |
|---|---:|
| Physical boundary, service and energy balance | 15 |
| Baseline quality and validation | 15 |
| Equipment calculations | 20 |
| Operational feasibility and interactions | 15 |
| Verification and uncertainty | 15 |
| Economics and sensitivity | 10 |
| Reproducibility and communication | 10 |
