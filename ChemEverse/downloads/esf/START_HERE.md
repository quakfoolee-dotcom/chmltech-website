# ChemEverse · Energy System Fundamentals
## Graduate student edition V4 • ESF01–ESF20
Start with undergraduate thermodynamics, steady-flow balances and spreadsheet references. Work in four blocks of five lessons. Budget 90 guided minutes per lesson and separate time for the design report. Use the lesson pages for the complete interactive labs. The files below run independently of the website.

## Working locally
Extract the whole ZIP to a writable directory. Open ESF_Workbook.xlsx in a current spreadsheet application. Each lesson tab holds two independent cases. Change the yellow inputs within the printed ranges. The chart follows the first reported metric. All scenarios and financial figures are synthetic teaching inputs. Read the boundary conditions in the corresponding notebook before interpreting the numbers.

For the Python labs, use a virtual environment with Python 3.12, install the packages in requirements.txt and launch JupyterLab in the extracted directory. Run cells from the top of a fresh kernel. The A and B scripts use only the standard library. The notebooks add figures, fluid checks, validation or extension tasks. TSV files paste into A1, with label and formula columns. The CSV sweep files record the default operating curve. The .mjs files export the numerical model used by the site. Each lesson has four scalable SVGs. The operating map uses the accompanying _map.csv grid and holds all other inputs at case A. The white circle identifies A and the diamond is a trial.

Suggested grading for independent study: quizzes and practice 20%, laboratory work 30%, a written engineering analysis 20%, integrated capstone 30%. Before the ESF20 notebook's last cell, read ESF20_Design_brief.md, evaluate the design week and record the forecast. Keep winter records separate until the equipment selection is frozen.

## Scope
All cases are instructional. CoolProp 8.2.0 generated water tables and refrigerant fits. Recheck near-saturation states with direct properties. Do not extrapolate property fits or treat the calibrated scenarios as plant measurements. DWSIM is an optional external installation for the ESF15 comparison. That exercise requires the student to construct and run the flowsheet. No simulated DWSIM observations are supplied.

- ESF01 — System boundaries and useful services. Move the boundary from boiler to plant. Separate purchased energy, internal transfers, losses and useful heat.
- ESF02 — Reconciling plant measurements. Close mass and enthalpy balances by weighted least squares. Perturb a biased steam meter and inspect residuals.
- ESF03 — Real-fluid properties and phase states. Trace a throttling path on pressure–enthalpy axes. Compare steam-table interpolation with a property library.
- ESF04 — Entropy generation and lost work. Change a heat exchanger’s approach temperature at fixed duty. Track entropy generation in both streams.
- ESF05 — Physical and chemical exergy. Vary ambient conditions and fuel reference data. Separate exergy carried out of the plant from exergy destroyed.
- ESF06 — Combustion and heating values. Close elemental balances with excess air and wet fuel. Switch the water product state between liquid and vapour.
- ESF07 — Boiler performance and stack losses. Compare direct and indirect efficiency estimates. Vary oxygen, stack temperature, blowdown and feedwater state.
- ESF08 — Rankine cycles and turbine extraction. Move condenser pressure and extraction fraction on a temperature–entropy plot. Check steam quality and pump work.
- ESF09 — Brayton cycles and part-load operation. Sweep pressure ratio and turbine inlet temperature. Compare the optima for net specific work and efficiency.
- ESF10 — Combined cycles and heat recovery. Match exhaust cooling to feedwater heating, evaporation and superheat. Locate the limiting temperature difference.
- ESF11 — Cogeneration and steam headers. Balance high- and low-pressure steam headers. Compare a backpressure turbine with throttling at matched steam demand.
- ESF12 — Refrigeration and compressor work. Move evaporating and condensing temperatures on a refrigerant diagram. Account for superheat and pressure drops.
- ESF13 — Industrial heat pumps. Couple a waste-heat source to process water. Increase the sink temperature and identify a source-capacity limit.
- ESF14 — Heat integration and utility targets. Shift stream temperatures and run the heat cascade. Identify which hot streams could actually serve the process.
- ESF15 — Flowsheet simulation and convergence. Rebuild the utility train in DWSIM and a Python property model. Change recycle tolerances and property methods.
- ESF16 — Part-load and seasonal performance. Fit efficiency curves at several loads and predict a withheld week. Weight operating bins by service delivered.
- ESF17 — Electrification and emissions. Compare boiler, electric boiler and heat pump at equal delivered heat. Change the electricity emissions factor.
- ESF18 — Economics of useful energy. Discount capital, maintenance, fuel and replacement costs. Sweep annual operating hours and energy prices.
- ESF19 — Uncertainty and model validation. Propagate correlated meter and efficiency errors. Test a forecast on an unseen operating period.
- ESF20 — Capstone · Utility-system selection. Compare three utility configurations against summer and winter duties. Hold product rate and service quality fixed.
