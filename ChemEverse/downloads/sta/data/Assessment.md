# Assessment and marking guide

The 160 quiz questions contribute 10%. Submit the first four module assignments for 5% each. Two labs contribute 10% each, the midterm 20%, and the pilot decision package 30%.

## Practical A • STA07
Use the split-lot readings from STA07_A. Submit your paired estimate, standard error and 95% interval in Excel and Python. Add five flux units to both readings from the first lot and demonstrate the effect on each result. Explain why sorting each arm separately would be an error. Marks out of 10: design 2, calculations 4, reconciliation 2, interpretation 2.

## Practical B • STA14
At a drift of −1 per run, compare ramp and randomized orders across three lots. In both cases compare pooled and blocked fits. Repeat with a different seed. Explain which part of the discrepancy blocking can remove. Submit the run sheets, a plot and a revised design. Marks out of 10: run order 2, comparison 3, explanation 3, redesign 2.

## Midterm • 60 minutes, individual
A heat-recovery unit is tested on eight independent days. Each day, split feed between two reset trial cells and randomly assign the settings to cells. For the initial analysis, assume matched inlet conditions and approximately normal independent day differences. Estimated recovered heat duty in kW follows.

| Day | Current | Candidate |
|---|---:|---:|
|1|98|101|
|2|111|116|
|3|96|98|
|4|108|114|
|5|106|109|
|6|104|111|
|7|93|94|
|8|101|106|

1. Define the experimental units and error term. Explain why 100 readings in each cell do not create 1,600 independent trials. (4 points)
2. Calculate the paired gain, sample SD, standard error and two-sided 95% interval. Show all steps. (6)
3. The team requires a mean improvement above 2.5 kW. Conduct a prespecified one-sided test at 5%. Interpret the result and explain the distinction from testing against zero. (5)
4. Suppose an audit reveals the candidate always runs second while the feed is cooling. Diagnose the risk and redesign the experiment. Include a missing-run policy. (5)

## STA20 capstone • 100 marks
* Design integrity 20. State unit, grouping, treatment allocation, budget and deviations protocol.
* Data and physics 15. Check identifiers, order, available time records and resets. Reconstruct flux, solids recovery and specific energy. State which conditions cannot be verified from the file.
* Statistical reasoning 25. Justify pairing, inspect differences, report uncertainty and distinguish scientific and practical significance.
* Confirmation 20. Lock the plan before access, report every pair and deviation, and apply the agreed criteria once.
* Reproducibility 10. Provide executable code, workbook and figures. Reconcile browser, Python and Excel on the public nominal case. Analyse the reserved file separately in Python and Excel.
* Defence 10. Explain the next action and the evidence needed to change it.

Only access graded measurements after signing the protocol. The facilitator supplies a separate file. If the data were opened early, disclose that access and request fresh data. An evidence-based hold can receive full marks.
