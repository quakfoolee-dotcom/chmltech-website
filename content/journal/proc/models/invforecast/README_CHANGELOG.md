# From forecast to inventory cost (V3, paper B2 of the series "AI for smart manufacturing")

Companion to *What Is a Better Forecast Worth?*, Chmltech Online Journal, Vol. 106, Issue 51.

`inventory_V3.py` runs a year of weekly orders for 3,000 products under each forecast and writes `results_V3.json`. It reads the forecast files made by the scripts of Issue 50
(package `chmltech-demand-forecast-model.zip`); set the environment variable `B1` to their folder. Python 3 with numpy and numba, about three minutes.
Costs are at the top of the file (`COST`, `HOLD`, `LOST`). `L` in `main()` is the lead time in weeks.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after a check of the model and text: every forecast under every safety stock rule, the spread of past sales as a third rule, a charge for order lines, slow smoothing, cover by class, savings by store and half year.
- V3 (Dec 26 2026), after a further check of the model and text: every forecast, the AI ones included, under every rule at both lead times (V2 ran weeks of cover and the spread of past sales with the simple
  forecasts only, although this file said otherwise); 95% ranges from redrawn products and four-week blocks; the charge for order lines for both rules with each forecast, larger lots, and an economic lot
  size for each product. The costs reported in V2 are unchanged.
