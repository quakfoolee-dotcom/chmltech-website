# ChemEverse STA • Worked calculations

The workbook index identifies each example by its lesson number and A or B suffix. The matching Python file runs independently. Each notebook contains both cases with saved outputs. Use a Python environment with the packages in requirements.txt and a Python 3 kernel. All example measurements are synthetic.

## Reproduce one result

Open STA20_A. Keep one independent paired difference per feed lot. The original inputs give a mean of 4.00 L/(m²·h), a standard error of 0.640 and a one-sided 95% lower bound of 2.85 L/(m²·h). Cell C26 displays the critical t value as 1.796. A lower bound below 3.00 warrants a hold under this rule. Compare the script output with Expected_outputs.txt. In Excel, recalculate all formulas before changing inputs. The original workbook stores calculated values for previews.

## Editable inputs and limits

Change the input cells while keeping the supplied count, pairing and order of observations. Use whole counts, feasible physical values and probabilities in their stated domains. The sheet checks completeness and selected domain conditions. The analyst must verify independence, instrument quality and trial design. To change the number of observations or the sampling design, revise the formula ranges and the model together. The interpretations accompanying the worked cases refer to the original conditions.

STA03_A allows zero sensitivity or zero false alarms when an alarm can still occur. If the overall alarm probability is zero, the conditional probability is undefined. STA10 flags predictors whose absolute correlation is within 10⁻¹² of one because the adjusted slopes are numerically unstable. STA14_B requires four distinct whole-number positions from 1 through 8 in each schedule. In STA19_B, enter a nonnegative recovery loss in percentage points and a nonnegative fractional increase in energy.

STA08_B integrates the one-sided power numerically. Let R be sample SD divided by population SD, and let ν = n − 1. Rows 24 through 183 use midpoints spaced 0.025 apart from 0 to 4. Each weight is proportional to R^(ν−1) exp(−νR²/2). Each rejection probability conditional on R is the cumulative standard normal probability evaluated at the noncentrality minus the critical t times R. Normalize the weighted sum by the total weight. Columns C and D evaluate one fewer pair. E and F evaluate the proposed sample size. Use 8–40 complete pairs and check changes against SciPy, especially at extreme probabilities.

STA17_B uses a fixed design geometry. The rank count applies only to the specified unique points. The companion script directly checks matrix rank. STA18 uses nine equally weighted cell means from the balanced three-lot exploration grid. The order within each pressure is low, middle, high velocity. The polynomial describes the average lot. It does not support extrapolation to the fitted stationary point.

## Calculation check record

- Executed all 40 scripts and the 40 saved code cells from 20 notebooks in Python. Outputs agreed. Each script rejected a nonfinite input or a malformed observation array.
- Evaluated the 1,080 saved workbook expressions with a separate Python implementation of the Excel functions used here. Compared the results with the saved caches and 190 published outputs. No differences exceeded 0.0000001 relative or 0.00000001 absolute tolerance. Text decisions matched exactly.
- Recomputed the balanced polynomial from all 27 records by least squares with explicit lot terms. Checked the one-way ANOVA and paired test against SciPy, and compared the numerical power integral with the noncentral t survival function.
- Checked changed inputs on a copy of STA20_B and its linked index result. The original case returned Hold. Reducing the gain threshold to 2 returned Advance. Clearing the required recovery returned Check inputs. Setting recovery to zero returned Hold.
- Reconstructed the 12 paired gains and the worst candidate recovery and energy values from the public confirmation CSV. Numerical integration of the t density gave a critical value of 1.796, a lower bound of 2.85 and a one-sided p-value of 0.073.
- Compared 102 power calculations with SciPy at 7–40 pairs, one-sided risk 0.05 and standardized effects 0.1, 0.8 and 1.5. The largest absolute difference was below 1.4 × 10⁻¹¹. Seven pairs occur only as the comparison for eight proposed pairs.
- Version 8.5 passed an independent LibreOffice recalculation after clearing cached formula results in a test copy. All 1,080 results agreed within the comparison tolerances. All 190 displayed results matched Python. Native Microsoft Excel recalculation and appearance remain unverified.

## Reporting results

Keep full precision through the calculation. Compare the unrounded result with the decision limit, then round for reporting. Counts are exact. Match the decimal place of an estimate to its uncertainty when reporting them together. Report p-values to three decimals, using p < 0.001 for smaller values. Report power to one decimal percent and budgets to the nearest dollar. All dollar amounts ($) are in Canadian dollars (CAD). In STA08 the worked example costs $240 per run, or $480 per pair. The simulation starts at $600 per pair. These prices change the budget only.
