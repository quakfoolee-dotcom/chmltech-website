# Cutting the demand charge at a small plant — Chmltech Online Journal, Vol. 106, Issue 47

Model behind the paper "Cutting the Demand Charge at a Small Plant: Load Forecasts, Battery Peak Shaving and Power Factor Correction Compared" (Draft V2, paper A7 of the series "AI for smart manufacturing").

| File | What it is |
|---|---|
| `peakshave_V2.py` | The model: day-ahead load forecasts (same day last week, weekday profile, gradient boosting, 90th-percentile gradient boosting), battery dispatch rules (no forecast with the running monthly peak, last month's peak, forecast threshold, hourly re-planning, perfect foresight) for batteries of 25 to 400 kWh, monthly bills on BC Hydro's Large General Service rate (in force from 1 Apr 2026) with the power factor surcharge computed as the tariff defines it, plus two other conventions, battery economics, and the capacitor bank needed to clear the surcharge. |
| `results_V2.json` | Output as used in the paper. |
| `Steel_industry_data.csv` | The data, unchanged: 15-minute electricity use of a small steel plant in 2018 (DAEWOO Steel Co., Gwangyang, Korea). UCI Machine Learning Repository dataset 851, "Steel Industry Energy Consumption", by Sathishkumar V E, Changsun Shin and Yongyun Cho, licensed CC BY 4.0 (https://doi.org/10.24432/C52G8C). |

## Running it

    pip install numpy pandas scikit-learn numba    # numba is optional; without it the model is much slower
    python3 peakshave_V2.py                        # about two minutes on two cores; writes results_V2.json

## Using it on your own plant

**Your data.** Replace `load_data()` with a reader for your utility's interval meter export: demand in kW for every 15 minutes (or kWh per interval times 4), and reactive energy if your bill has a power factor charge. Change `TEST_FROM` and `HOLIDAYS` to suit.

**Your tariff.** Edit `TARIFF` and `PF_BANDS`. The values here are BC Hydro's Large General Service rate in force from 1 April 2026 (Electric Tariff, BCUC Order G-76-25); check the official tariff before relying on them. Rates whose demand charge uses a ratchet, time-of-use periods or kVA need changes in `bill()`.

**Your battery.** Edit `SIZES`, `C_RATE`, `RTE` and the cost lines (`COST_E`, `COST_P`, `COST_FIX`, `LIFE`, `RATE`, `OM`). The costs here are illustrative.

**What it is not.** One plant and one year; a greedy threshold controller; no battery ageing, incentives or other revenue; a fixed capacitor bank treated in the simplest way; confirm with your utility how your meter counts reactive energy. Have an electrician size any power factor correction on your own measurements.

## Changelog
- V1 (Dec 21 2026): first issue, with Draft V1 of the paper.
- V2 (Dec 22 2026): after the red team and reference check, with Draft V2 of the paper. 2026 tariff; tariff power factor definition with sensitivities; safety-margin bug fixed; running-peak no-forecast rule and four-week maximum forecast; 12-month bills; month-level bootstrap; break-even figures.
