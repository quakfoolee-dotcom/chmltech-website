# Graduate DRY • Version 2 • Student laboratories

Install Python 3.10 or newer and run python -m pip install -r requirements.txt. Run jupyter lab in this directory. Open the numbered notebook and run all cells in order. Each notebook contains its own model and synthetic inputs. The lesson's profile CSV gives 361 reference points on the horizontal axis. Use the practice CSV with the corresponding worked exercise in the notebook. Each exercise uses its own column headings.

Each lesson has a guided comparison. Reproduce both conditions in the notebook and export both curves together from the simulation. In DRY_Worked_Examples.xlsx, rows 17 to 23 on each sheet form a separate three-run sensitivity table. These inputs are independent of the example in rows 1 to 7.

## Reproducibility

1. Keep the initial run and record the input units. Change one variable at a time before testing interactions.
2. Compare one calculated value against a manual balance and one against the profile. Record any difference at full precision.
3. Examine limiting cases. For the transient or spatial models, repeat at finer resolution and explain what is converging.
4. Save your figures, code, assumptions and decisions. Treat every data file as synthetic. These are classroom models, with no validated industrial operating limits.

## Project submission

Use DRY_Studio.xlsx for one, two and four chambers. The 98 kg/h mineral feed and total air supply are split among shells. Test 2%, 4% and 10% feed solids at 10% and 40% K derating. Compare the two moisture and recovery screens before interpreting the monetary results. Use the validation file only after stating your acceptance criteria. Submit the design memo specified in DRY20 with one mass residual and one sensitivity plot. The spreadsheet excludes equipment capital and concentration costs.
