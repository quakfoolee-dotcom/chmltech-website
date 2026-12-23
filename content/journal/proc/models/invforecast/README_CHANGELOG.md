# From forecast to inventory cost (V2, paper B2 of the series "AI for smart manufacturing")

Companion to *What Is a Better Forecast Worth?*, Chmltech Online Journal, Vol. 106, Issue 51.

`inventory_V2.py` runs a year of weekly orders for 3,000 products under each forecast and writes `results_V2.json`. It reads the forecast files made by the scripts of Issue 50
(package `chmltech-demand-forecast-model.zip`); set the environment variable `B1` to their folder. Python 3 with numpy and numba, about three minutes.
Costs are at the top of the file (`COST`, `HOLD`, `LOST`). `L` in `main()` is the lead time in weeks.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after an independent review: every forecast under every safety stock rule, the spread of past sales as a third rule, a charge for order lines, slow smoothing, cover by class, savings by store and half year.
