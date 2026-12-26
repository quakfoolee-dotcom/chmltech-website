# Demand forecast comparison (V3, paper B1 of the series "AI for smart manufacturing")

Companion to *Do Machine Learning and Pretrained Models Beat Simple Forecasts?*, Chmltech Online Journal, Vol. 106, Issue 50.

| File | What it does |
|---|---|
| `prep.py`, `pick.py` | Weekly sales, prices and calendar for three stores; the 1,000 products drawn in each |
| `simple.py` | The simple methods |
| `lgbm.py` | Gradient boosting, one model per store, refitted every 13 weeks |
| `run_chronos.py` | Pretrained model Chronos-2, downloaded from Hugging Face |
| `score_V2.py` | Scores all methods on the same 52 origins; writes `score_V2.json` |
| `curve_V2.py` | Gradient boosting with fewer products or fewer years; writes `curve_V2.json` |
| `ablation_V2.py` | Gradient boosting without any seasonal or calendar input |
| `more_V3.py` | Ranges that allow for repeated products and shared weeks, the average of the two newer models, forecasts before the scored year, causes of low forecasts; writes `more_V3.json` |
| `curve_V3.py` | One and two years of history, and lighter settings on small ranges; writes `curve_V3.json` |
| `trim_V3.py` | The pretrained model without zeros from before the first sale; writes `trim_V3.json` |
| `ckpt.py` | Keeps finished jobs on disk, so an interrupted run continues where it stopped |

Data: M5 Forecasting Accuracy dataset, CC BY 4.0, https://doi.org/10.5281/zenodo.12636070. Unzip it to `../m5/`, then run the scripts in the order above.
Python 3 with numpy, pandas, numba, lightgbm and chronos-forecasting. About 1.5 hours on two cores, most of it for the pretrained model and `curve_V2.py`.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after a check of the model and text: department instead of product age as the categorical feature of the gradient boosting model, no future prices, fewer years now really cut from the data, Croston and TSB tuned like smoothing, slow smoothing added.
- V3 (Dec 23 2026), after a further check of the model and text: `more_V3.py`, `curve_V3.py` and `trim_V3.py` added; in `lgbm.py`, with shortened history, three features no longer reach back before the cut. No forecast with the full history changed.
