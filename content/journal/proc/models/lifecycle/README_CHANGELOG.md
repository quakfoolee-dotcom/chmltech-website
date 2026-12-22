# Keeping plant AI alive — Chmltech Online Journal, Vol. 106, Issue 48

Model behind the paper "Keeping Plant AI Alive: What Upkeep Three Models Need Over Three Years, and What It Costs" (Draft V3, paper A8 of the series "AI for smart manufacturing").

| File | What it is |
|---|---|
| `lifecycle_V3.py` | The model: three plant models over three simulated years, five kinds of fault, all 24 combinations of review, alarms or tool, change control and second person, a policy with no repairs, changed-assumption cases and a joint test of all 51 inputs. |
| `results_V3.json` | Output as used in the paper (seed 20261222). |
| `a3_visual_inspection_results.json` | Results of paper A3, read for the effect of a moved camera and a lighting change. |
| `a4_soft_sensor_results.json` | Results of paper A4, read for the effect of instrument drift with and without the bias update. |

## Running it

    pip install numpy numba
    python3 lifecycle_V3.py        # about two minutes on two cores; rewrites results_V3.json

## Using it for your own plant

Edit `V` (each model's value a year) and `IN`, which lists every input as (base, low, high, log-uniform or not): fault rates, days to notice and repair, hours, prices. `POL` lists the policies.

**What it is not.** Nearly all the rates, delays and hours are assumptions, not plant measurements. The shares of runs reported describe the model and its ranges, not the odds in a real plant.

## Changelog
- V1 (Dec 22 2026): first issue, with Draft V1 of the paper.
- V2 (Dec 22 2026): rewritten after the red team, with Draft V2 of the paper. Bias-update bug fixed and the update given to every policy; every policy notices consequences; drop clock starts when a fault is noticed, with a severity limit and restarts; overlapping faults kept; upkeep stops when a model is dropped; home-made alarm policies added; common random numbers; joint sensitivity.
- V3 (Dec 22 2026): after the second red team, with Draft V3 of the paper. All combinations of the kinds of upkeep and a no-repair policy; every input varied, with ranges centred on the base case; equal alarm hours for home-made alarms and the tool; home-made alarms can lapse; only some announced changes allow a prepared refit; repair hours doubled for every repair while the engineer's post is empty; worst 5% and 1% reported.
