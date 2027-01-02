ChemEverse | Graduate WPN01–WPN20 | Version 8.2 · Interactive simulations
Advanced Industrial Water Networks, Resource Recovery & Zero Liquid Discharge

Start with WPN01. Work through the lessons in order so you can use the earlier water balances in the final design.
Study time is approximately 50 hours, including eight hours for WPN20.

01–04   Water accounting and pinch analysis
05–08   Reuse networks and utilities
09–12   Selective resource recovery
13–16   Brine management and ZLD
17–20   Optimization and plant design

The lessons and workbook use simulated plant data. Before applying a result at your plant, check the measurements, equipment limits and discharge requirements. Never copy a teaching limit as a design, alarm, trip or relief setting. Always check with a qualified process safety engineer.
Python 3.9+ runs the worked calculations with the standard library. Extract first, then run a script, e.g. python WPN04_1.py. Compare your output to WPN04_1_output.txt.
Each worksheet WPNnn_1, _2 or _3 corresponds to Case A, B or C. The blue cells are editable. Numeric percentages use a 0–100 scale. Fractions are dimensionless. Stay within the indicated study limits. Use the TSV grids in a blank Excel sheet from A1 if preferred. Do not paste a grid over the formatted workbook.

Using the simulation

Choose a plot and a case. The blue bars mark inputs that the selected response uses. The double arrow marks the horizontal input. The black point follows the current settings. Moving an unrelated input opens a relevant graph. When a limit prevents a change, the graph may switch to show the flat region. Reset restores the first plot and Case A.
Open the curve inspector to move a separate guide. Export the selected plot to capture every series. Filter Operating point to 1 for the exact current row, or Guide to 1 for the rows under the guide. The simulation keeps full precision for comparisons and shows additional digits near a decision limit.

Using the data offline

WPN_plot_guide.csv lists the 119 plots, axes, units, inputs and interpretations. Use each Plot ID to find its rows in WPN_plot_data.csv. Filter by Plot ID and Case, then draw an XY scatter plot with lines using X and Y. Draw one line per Series. The series value gives the comparison input shown in the guide. A blank value indicates a single curve. Use the row marked 1 under Operating point to check the calculation. Sampling between slider stops gives a smooth curve. The file also includes the precise case setting when it falls between regular samples.
For example, select WPN01-05 to examine withdrawal per tonne. At 380 m³/d and 43 t/d, dividing intake by accepted product gives 8.837 m³/t. Use the interactive controls to reproduce these custom settings. The offline table contains only Cases A, B and C.
Each WPNnn_sweep.csv preserves 101 regular points for the original three-curve plot with Case A settings. See the corresponding Python example for the fixed inputs.

Each WPNnn_flow.svg traces a plant route or a process mechanism. Read the arrow key and assumptions in the corresponding Concept section.
SVG files A through G show equipment, operating responses, mathematical dependencies, response maps, changes from A to B, sensitivity and the Case C comparison. Open in a browser to zoom.
Carry WPN_streams.csv through the five modules. The stream register identifies site quantities and the sampling questions for the final design. Unit exercises use independent scales. Transfer qualified yields or limits, never add a unit example directly to the plant totals. Reconstruct F01 + R01 + R02 + R03 + R04 = H01 and F01 = E01 + L01 + L02 at steady state.
Run python WPN_concept_checks.py to reproduce the additional model tests in the Concept sections. Each calculation uses its own stated assumptions.
Run python WPN_network.py for the WPN04 two-user allocation and the WPN17 joint treatment extension. The four-digit availability vector switches R1 to wash, R1 to scrubber, R2 to wash and R2 to scrubber in that order. Compare optimal totals when distinct routings tie. The capstone uses the single wash limit from WPN04 and a fixed group of other users.
The capstone brief is in WPN20. Run WPN20_template.py beside WPN20_routes.csv. Complete WPN20_submission.md and include your own extension for the upset scenarios. Submit a separate workbook check and a two-page recommendation.
Course assessment weights are 15% quizzes, 25% calculations, 25% modelling laboratories and 35% capstone.
