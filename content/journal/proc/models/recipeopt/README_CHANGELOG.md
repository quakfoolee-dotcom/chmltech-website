# Recipe tuning with few trials and a runaway limit — Chmltech Online Journal, Vol. 106, Issue 46

Companion files for *Bayesian Optimization or Designed Experiments? Tuning a Batch Recipe with Few Trials and a Runaway Limit*, paper A5 of the series "AI for smart manufacturing".

| File | What it is |
|---|---|
| `recipeopt_V3.py` | The model: an exothermic batch reactor (A → B → C) with limited cooling, a high-temperature interlock and a thermal safety check for adoption; search methods (one factor at a time, random search, central composite designs over the full ranges and in a cautious box, sequential designed experiments with and without a straight-line cooling model, Bayesian optimization ignoring the cooling readings, obeying the 90% rule, or modelling cooling use, from two starts); scoring with paired bootstrap intervals. The decision to keep the current recipe uses only each method's own estimate against the current recipe's known average. |
| `results_V3.json` | Output as used in the paper (seed 20261219, 40 simulated plants, 3 campaigns each). |

Needs Python 3 with numpy, scipy and scikit-learn.

**Run**

    python3 recipeopt_V3.py            # about 20 minutes on two cores
    python3 recipeopt_V3.py --quick    # 6 plants, one campaign

**Change the problem** at the top of the file: the ranges `LO`/`HI`, the current recipe `CURRENT`, the trial budget, the interlock `TRIP_DT`, the cooling limit `COOL_FRAC`, the cost of a tripped batch, the kinetics and cooling (`K1`, `K2`, `E1`, `E2`, `DH1`, `DH2`, `UA`), and the prices in the profit.

**Your own trials.** Replace `run_batch()` with a function that returns your measured result, the batch's peak cooling use (or another measured safety margin) and whether it tripped (or that asks you to run the batch and type them in); `m_bo(..., safe=True)` then proposes each next batch. Replace `passes_check()` with your own thermal safety assessment.

**What it is not.** The reactor is a textbook series reaction with a simple cooling limit, the thermal check is perfect and the interlock always works, each method is implemented one way, and the $1,000 trip cost and prices are illustrative. No search method is a protection layer; keep independent interlocks, and confirm any recipe found near a safety limit with replicate batches and a thermal safety assessment before use.

## Changelog
- V1 (Dec 19 2026): first issue.
- V2 (Dec 19 2026): after the red team, with Draft V2 of the paper. Interlock instead of simulated runaway; adoption rule with a thermal check and a fallback to the current recipe; cooling use measured on every batch; three campaigns per plant and paired bootstrap; randomized OFAT order; near-current and full-range starts for the Bayesian methods; sequential designed experiments; fractional factorial dropped.
- V3 (Dec 19 2026): after the second red team, with Draft V3 of the paper. No oracle in the keep-current decision; Bayesian optimization with the 90% rule and sequential designs with a cooling model added (the latter written by the red team); full-range plain Bayesian optimization dropped; cooling reading capped at 100%; the safe method's expected-improvement baseline ignores batches over the limit; share of campaigns with any trip and below the current recipe reported.
