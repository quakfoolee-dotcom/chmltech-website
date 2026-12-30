# ChemEverse — Graduate NAN student package
Nanomaterials Synthesis & Manufacturing · Version 2.5.1 · NAN01–NAN20

This package provides original instructional models. All inputs and datasets are synthetic teaching cases; they are not qualified manufacturing recipes or measured experimental data. Respect the bounds and assumptions described in each lesson.

## Contents
- NAN_Graduate_Worked_Models.xlsx: 60 editable worked case sheets (A, B and C for each lesson), plus a Read me sheet. Yellow input cells use the listed units; green cells contain Excel formulas.
- nan-01 through nan-20: independent Python model script, Jupyter notebook, 401-point three-case sweep CSV, 31 × 31 Case C response-map CSV, practice-problem CSV including solution data, two SVG concept illustrations, three editable Python examples and their matching Excel grids. Paste each tab-separated grid at A1 in a blank worksheet.
- Six side-by-side mechanism comparisons are included in NAN02, NAN03, NAN05, NAN10, NAN13 and NAN16.
- Six editable process drawings accompany NAN07, NAN09, NAN11, NAN12, NAN17 and NAN20. Run python process_drawings.py in the extracted folder to regenerate the SVGs with Python 3. Keep the numbered folders beside the script. The drawings illustrate Case A and omit detailed controls, isolation, drains, vents, relief devices, line numbers, tracing, insulation and sizing.

## Run the examples
1. Python 3: from a downloaded lesson directory, run `python nan-01.py` (replace the lesson code as needed). The script uses only the standard math library. The solve function checks the lesson bounds and returns named outputs with units. The model function returns the same values in order for the notebook sweeps.
2. Notebook: install Jupyter, NumPy and Matplotlib in an appropriate virtual environment. Open the matching ipynb, run all cells, compare the Case A, B and C outputs and check the guided sweep against the simulator and inspect the separate Case C map.
3. Excel: open the workbook, inspect the formula chain in any of the three case sheets, then change a yellow input within the stated range. Check the input status in B3 and recalculate if your application uses manual calculation. Invalid or blank cells must be corrected before interpreting results.
4. CSV: load the model sweep. The first column is the varied coordinate (unit shown); the remaining columns give the outputs and units for Cases A, B and C. The practice CSV contains answers for self-study.

## Model index
- NAN01: Nanomaterials and dimensional effects
- NAN02: Surface energy and thermodynamic stability
- NAN03: Nucleation and nanoparticle growth
- NAN04: Population balances and aggregation
- NAN05: Sol–gel processing and network formation
- NAN06: Hydrothermal and solvothermal synthesis
- NAN07: Controlled precipitation and micromixing
- NAN08: Graphene and graphene oxide synthesis
- NAN09: Surface functionalization and ligand coverage
- NAN10: Nanoparticle dispersion and aggregation kinetics
- NAN11: Nanomaterial washing and membrane diafiltration
- NAN12: Drying nanomaterials without losing structure
- NAN13: Electron and probe microscopy
- NAN14: Structural and chemical characterization by diffraction and spectroscopy
- NAN15: Gas adsorption, BET area and pore architecture
- NAN16: Structure–property relationships and composite thermal transport
- NAN17: Reactor modelling and scale-up of nanomaterial production
- NAN18: Nanomaterial process safety, exposure measurement and quality assurance
- NAN19: Digital twins, uncertainty and model-based decisions
- NAN20: Integrated nanomaterial manufacturing design studio
