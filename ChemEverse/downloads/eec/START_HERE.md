# ChemEverse · Energy Efficiency & Conservation

20 graduate lessons · 40 guided hours plus 10–15 hours for the independent project.

Start with the EEC_Study_Guide.md in a Markdown reader with LaTeX math enabled. Keep the files together so drawings remain linked. The illustrated reference PDF contains the numerical comparisons, equipment views and response maps. The technical illustrations archive is also available separately from the review site.

## One lesson at a time

1. Study the mechanism, read both cases and make a prediction before checking the map. Record which meter would falsify your expectation.
2. Rework the arithmetic using the lesson sheet in EEC_Worked_Examples.xlsx. The two preset columns have editable inputs. The adjacent range tells you which values are supported. The tab-separated A and B calculation sheets can also be pasted at cell A1 in a blank sheet.
3. Open the matching notebook or run the two Python scripts with Python 3.10 or later. The scripts use the standard library. For notebooks and the capstone use a clean environment, install with `python -m pip install -r requirements.txt`, then start `jupyter lab`. The .mjs files are the browser calculation modules for reproducibility.
4. Compare the sensitivity CSV and the two-input map. Keep all other settings at A. Map values of 1 indicate the stated test was reached. Some tests flag an investigation. A pass is only meaningful in the stated model and duty range.
5. Complete the field investigation and solve the two practice sets. Try the quiz before opening EEC_Solutions.md. Feedback and full numerical work appear in the key.
6. Read EEC20_Design_Brief.md before opening either capstone year. The programme is based on synthetic examples. No data represent operating instructions, vendor guarantees or actual utility rates.

## Assessment

Quizzes and practice 20% · computational labs 30% · technical analysis 20% · capstone 30%. Retain the original values, units, code and output for your analysis. Report any failure to preserve service. A colour or trend alone cannot establish savings.

To verify the archive, use `sha256sum -c MANIFEST.sha256` in the extracted folder.

## Meter laboratory · EEC02

Reconstruct a synthetic 30-day bill from EEC02_intervals.csv. These readings are separate from the two online cases. Expect 2,880 distinct 15-minute blocks. Reject conflicting duplicates, check register continuity and recover missing kWh from consecutive register readings. Calculate average kW for each block and compare the peak with a 1,100 kW billing floor. Use CAD 18 per billed kW, CAD 0.09 per kWh and CAD 500 fixed. Explain which missing reading matters most to the demand charge. Then run `python EEC02_reconcile.py` to check your work.

## Capstone self-assessment

Open EEC20_Review_Key.md after submitting your own engineering recommendation. Keep the proposed investment screen independent of the historical guarantee test.


## Course index

- [EEC01 · Energy audits and service boundaries](EEC01.ipynb)
- [EEC02 · Interval data and utility tariffs](EEC02.ipynb)
- [EEC03 · Energy performance indicators](EEC03.ipynb)
- [EEC04 · Baselines and weather normalization](EEC04.ipynb)
- [EEC05 · Monitoring and fault detection](EEC05.ipynb)
- [EEC06 · Motors and variable-speed drives](EEC06.ipynb)
- [EEC07 · Pump and fan systems](EEC07.ipynb)
- [EEC08 · Compressed air and demand losses](EEC08.ipynb)
- [EEC09 · Steam and condensate recovery](EEC09.ipynb)
- [EEC10 · Process heating and dryer recovery](EEC10.ipynb)
- [EEC11 · Envelopes and heating loads](EEC11.ipynb)
- [EEC12 · Ventilation and heat recovery](EEC12.ipynb)
- [EEC13 · Chillers and heat-pump controls](EEC13.ipynb)
- [EEC14 · Lighting, occupancy and behaviour](EEC14.ipynb)
- [EEC15 · Demand response and load shifting](EEC15.ipynb)
- [EEC16 · Measurement and verification design](EEC16.ipynb)
- [EEC17 · Uncertainty and detectable savings](EEC17.ipynb)
- [EEC18 · Retrofit interactions and sequencing](EEC18.ipynb)
- [EEC19 · Investment and implementation](EEC19.ipynb)
- [EEC20 · Capstone · Defend a retrofit claim](EEC20.ipynb)
