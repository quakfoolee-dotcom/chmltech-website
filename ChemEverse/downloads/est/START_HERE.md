# ChemEverse • Energy Storage & Transmission

EST01–EST20 • Graduate • 35 guided hours plus the report

Start with Energy System Fundamentals or equivalent energy balances, heat transfer, basic calculus and spreadsheet skills. The examples use synthetic teaching inputs. They do not establish equipment guarantees or field operating limits.

| Module | Lessons | Time | Milestone |
|---|---|---:|---|
| Storage services and electrochemical systems | 01–05 | 8 h | Translate a load profile into a storage duty and challenge the power rating |
| Thermal, mechanical and chemical storage | 06–10 | 9 h | Compare useful delivery, losses and service temperature |
| Electrical and thermal transmission | 11–15 | 9 h | Check voltage, current, pumping and remote delivery |
| Integration, resilience and investment | 16–20 | 9 h | Defend a design against winter, outages and lifetime cost |

## Working through a lesson

1. Extract the ZIP before opening files. Read EST_Study_Guide.md in a Markdown viewer supporting LaTeX. All figures are local vector files. Use EST_Solutions.md after attempting the problems.
2. State the service and predict which limit will bind. Solve A, then B. Copy the Excel workbook and edit the yellow inputs within the listed ranges. Column C holds A and D holds B. Negative values in parentheses use accounting notation. The matching TSV files paste into cell A1 of an empty sheet.
3. Run each Python example with Python 3.10 or later. For notebooks install the dependencies in requirements.txt and launch JupyterLab in this folder. Restart the kernel and run all cells. The two examples, calculation function, check values and sensitivity chart are included. Keep EST20_dispatch.py beside the last notebook.
4. Each sweep CSV changes the first map input. The map CSV varies two inputs with all other values at case A. A passes_test value of 1 means that point clears the stated classroom criterion only. The .mjs files export the same model for use in JavaScript. Inspect labels and units in the guide.
5. Submit the lesson analysis and document one assumption that could reverse your conclusion. Finish with EST20_Design_brief.md. Keep the winter data separate until the design is frozen.

## Assessment

Quizzes contribute 10% and practice 10%, computational labs 30%, technical analysis 20% and the capstone 30%. For each module submit one calculation record comparing both cases and one engineering memo identifying the governing constraint, evidence and uncertainty. Include your model changes, units, assumptions and checks. The capstone has its own 100-point rubric.

Attempt all eight quiz questions and one draw from each practice pool per lesson. Use the other draws for revision. Choose one independent research extension per module for the memo. The notebook provides the starting model. Mark new assumptions and distinguish your code from the supplied calculations.


## Course index

- [EST01 · Power, energy and service duration](EST01.ipynb)
- [EST02 · State of charge and usable capacity](EST02.ipynb)
- [EST03 · Battery packs and power conversion](EST03.ipynb)
- [EST04 · Degradation and replacement](EST04.ipynb)
- [EST05 · Flow batteries and hybrid storage](EST05.ipynb)
- [EST06 · Sensible heat and stratified tanks](EST06.ipynb)
- [EST07 · Latent heat and phase change](EST07.ipynb)
- [EST08 · Thermochemical storage](EST08.ipynb)
- [EST09 · Pumped hydro and compressed air](EST09.ipynb)
- [EST10 · Hydrogen and fuel-cell pathways](EST10.ipynb)
- [EST11 · Three-phase power and transformers](EST11.ipynb)
- [EST12 · Feeder losses and voltage regulation](EST12.ipynb)
- [EST13 · AC and high-voltage DC transmission](EST13.ipynb)
- [EST14 · Distribution and distributed generation](EST14.ipynb)
- [EST15 · District heating and cooling networks](EST15.ipynb)
- [EST16 · Storage location and network congestion](EST16.ipynb)
- [EST17 · Microgrids and outage resilience](EST17.ipynb)
- [EST18 · Reliability and failure scenarios](EST18.ipynb)
- [EST19 · Lifetime cost and alternatives](EST19.ipynb)
- [EST20 · Capstone · Constrained energy supply](EST20.ipynb)
