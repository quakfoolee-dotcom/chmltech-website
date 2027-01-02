
(()=>{
const creTasks={"25": [{"title": "Establish the batch boundary", "steps": ["Open Schematic. Follow the feed and sample lines to XV-801 and SV-801.", "Press Step twice. Record the two times and A readings.", "Trace the signal from AI-801 to the recorder. Compare it with the liquid path."], "expect": "Both valves stay shut. The first interval reduces A from 1.00 to about 0.975 mol/L.", "why": "Reaction consumes A within a fixed charge. The analyser signal carries information without removing liquid.", "preset": 0, "dt": 0.25, "target": 0.25, "minutes": 6, "objective": "Separate the batch inventory from the analyser signal.", "evidence": "Which paths carry liquid during reaction, and why does A fall?", "observe": ["Check each valve position.", "The first sample captures the charge at time zero.", "Look for a concentration change while the material boundary stays closed."]}, {"title": "Identify the rate law", "steps": ["At 300 K, predict A after 10 min for each order using the displayed numerical k.", "Choose Run to target. Follow the reading markers in Live history.", "In Analysis, rank the three orders by concentration RMSE. Calculate conversion from the final reading."], "expect": "First order should fit best. Expect about 0.368 mol/L and 63.2% conversion at 10 min.", "why": "The decay rate scales with the remaining A. Compare errors on the same concentration scale because the transformed slopes have different units.", "preset": 0, "dt": 0.25, "target": 10, "minutes": 8, "objective": "Use concentration errors to identify the rate law.", "evidence": "Which order fits best, and what RMSE and conversion support your choice?", "observe": ["The units of k depend on the order.", "Check which curve stays closest as A falls.", "The fit table gives separate slopes and errors for each order."]}, {"title": "Locate zero-order depletion", "steps": ["Divide Initial A by the zero-order coefficient to predict depletion time.", "Choose Run to target. Scrub the trace around 28–30 min.", "Compare the later readings with the flat model trace. Select Latest."], "expect": "The model reaches zero at 28.6 min. Readings may scatter on both sides of zero.", "why": "The constant rate applies only while reactant remains. Noise near depletion does not imply negative inventory.", "preset": 1, "dt": 1, "target": 40, "minutes": 7, "objective": "Distinguish depletion from a negative analyser reading.", "evidence": "When is A exhausted, and what explains any negative readings?", "observe": ["Check that the quotient has units of minutes.", "Find the last positive model value and the first zero.", "Check for measured points above or below zero."]}, {"title": "Test the reciprocal law", "steps": ["Choose Run to target. Export CSV from Live history.", "Calculate 1/C at 0, 5 and 10 min. Divide the total reciprocal change by 10 min.", "Open Analysis. Compare your slope with Apparent k for order 2."], "expect": "Reciprocal concentrations approach 1.0, 1.5 and 2.0 L/mol. The slope is about 0.100 L/(mol·min).", "why": "The reciprocal transformation linearizes second-order decay. It also magnifies errors at low concentration.", "preset": 2, "dt": 0.25, "target": 10, "minutes": 8, "objective": "Estimate a second-order coefficient from the reciprocal slope.", "evidence": "How close are the two estimates, and what are their units?", "observe": ["Find time_min and A_mol_L.", "Compare the two five-minute increments.", "The fit uses more samples than your endpoint estimate."]}, {"title": "Double the initial charge", "steps": ["With Initial A at 1.00 mol/L, choose Run to target. Record the final A and select Save baseline.", "Set Initial A to 2.00 mol/L. Choose Reset run, then Run to target.", "Select Compare runs. For each run calculate conversion as one minus final A divided by its initial value."], "expect": "The final readings approach 0.368 and 0.736 mol/L. Both conversions approach 63.2%.", "why": "With first-order kinetics, the fraction remaining depends on time and temperature alone.", "preset": 0, "dt": 0.25, "target": 10, "minutes": 7, "objective": "Test whether starting concentration affects first-order conversion.", "evidence": "Does doubling the charge double the conversion? Give both fractions.", "observe": ["Check that the baseline spans 10 min.", "The second charge starts at twice the concentration.", "Compare the concentration ratio and the two converted fractions."]}, {"title": "Measure a concentration-dependent half-life", "steps": ["Choose Run to target. Find when the curve crosses 0.50 mol/L and select Save baseline.", "Set Initial A to 2.00 mol/L. Select Reset run, then Run to target.", "Select Compare runs. Read both half-lives at their respective thresholds."], "expect": "The first half-life is about 10 min. Doubling the initial charge shortens it to 5 min.", "why": "A second-order rate rises with the square of concentration. Doubling the charge halves the time required to consume half of it.", "preset": 2, "dt": 0.5, "target": 20, "minutes": 8, "objective": "Determine how second-order half-life depends on the charge.", "evidence": "What is the ratio of the two half-lives?", "observe": ["Use the model line to avoid noise near the crossing.", "The new halfway concentration is 1.00 mol/L.", "Compare the times at equal fractional conversion."]}, {"title": "Estimate the activation energy", "steps": ["At 315 K, choose Run to target and Save baseline. Record the order 1 fit in Analysis.", "Return to the rig. Select Reference in Scenario. Verify 300 K and choose Run to target.", "Select Compare runs. Record the new order 1 fit. Calculate E using 0.008314 × ln(k₃₁₅/k₃₀₀) ÷ (1/300 − 1/315)."], "expect": "Expect coefficients near 0.215 and 0.100 min⁻¹, giving about 40 kJ/mol.", "why": "The ratio removes the common prefactor. Small slope errors can shift a two-temperature estimate.", "preset": 3, "dt": 0.25, "target": 10, "minutes": 10, "objective": "Infer activation energy from two constant-temperature rates.", "evidence": "What activation energy did you obtain in kJ/mol, and why use kelvin?", "observe": ["Check that the fitted coefficient is in min⁻¹.", "Keep the same charge, order and model step.", "Check your result against the two-temperature estimate in Analysis."]}, {"title": "Apply a temperature step", "steps": ["Choose Advance 10 min at 300 K. Record A at 10 min.", "Set Temperature to 315 K without resetting. Choose Run to target.", "Multiply the 10 min concentration by exp(−10k₃₁₅), using the Arrhenius rate at 315 K. Compare at 20 min."], "expect": "A falls to about 0.368 mol/L at 10 min and 0.043 mol/L at 20 min.", "why": "Temperature changes the rate immediately. The second interval begins with the remaining inventory from the first.", "preset": 0, "dt": 0.25, "target": 20, "minutes": 8, "objective": "Predict the remaining charge after a temperature change.", "evidence": "What concentration remains, and why would a single fixed-temperature fit mislead?", "observe": ["This value is the starting inventory for the second interval.", "Look for the slope change in Live history after 10 min.", "Use the integrated schedule for this changing-temperature run."]}, {"title": "Isolate analyser lag", "steps": ["Expand Sensor settings. Set AI response to 1 min and AI σ to 0. Select Reset run.", "Choose Run to target and Save baseline. Inspect Residual in Analysis.", "Set AI response to 0. Select Reset run and Run to target. Compare runs and inspect the new residuals."], "expect": "Lag produces positive early residuals during decay. They disappear when the response time and noise are zero.", "why": "The instrument retains part of the previous higher reading. A delayed signal can mimic slower kinetics.", "preset": 0, "dt": 0.25, "target": 10, "minutes": 7, "objective": "Identify the sign and duration of detector lag.", "evidence": "Why does the slow detector read high or low during decay?", "observe": ["A zero noise setting isolates the response delay.", "Check the sign of reading minus model during the decline.", "Check whether the trace now follows the model immediately."]}, {"title": "Separate zero error from lag", "steps": ["Choose Run to target and Save baseline. Open Analysis and inspect the residual shape.", "Under Sensor settings, keep AI zero at 0.020 mol/L. Set AI response and AI σ to 0. Select Reset run, then Run to target.", "Select Compare runs. Subtract 0.020 mol/L from the latest reading and compare it with the model at 10 min."], "expect": "The second run reads about 0.388 mol/L at 10 min. The corrected result approaches 0.368 mol/L.", "why": "An additive offset persists even at constant concentration. Lag depends on how rapidly the underlying signal changes.", "preset": 4, "dt": 0.25, "target": 10, "minutes": 8, "objective": "Separate a fixed analyser offset from signal delay.", "evidence": "What is the corrected concentration, and which error changed with time?", "observe": ["Note both the early deviation and the final offset.", "Only the offset remains active.", "Check whether the residual is now constant."]}, {"title": "Quantify replicate scatter", "steps": ["Set Seed to 301 and AI σ in Sensor settings to 0.010 mol/L. Select Reset run, then Run to target.", "Record the order 1 coefficient and the model residual RMSE in Analysis.", "Repeat with Seed 302 and then 303. Confirm each seed, reset and run to 10 min before recording the results."], "expect": "Coefficients should cluster near 0.100 min⁻¹. Residual RMSE should be of order 0.010 mol/L.", "why": "A new seed changes the simulated noise realization while preserving the kinetic model. Three trials give only a preliminary estimate of precision.", "preset": 0, "dt": 0.25, "target": 10, "minutes": 9, "objective": "Estimate repeatability from three independent noise sequences.", "evidence": "What range of fitted k and residual RMSE do the three trials give?", "observe": ["Keep the physical conditions fixed.", "Distinguish the fit table from the residual summary.", "Compare the range of coefficients across all three trials."]}, {"title": "Validate a prediction at a new temperature", "steps": ["At 300 K choose Run to target. Record the order 1 fit in Analysis and select Save baseline on the rig.", "Multiply the fit by exp[(40/0.008314) × (1/300 − 1/310)]. Predict A at 10 min and set a tolerance before testing.", "Set Temperature to 310 K. Choose Reset run, Run to target and Compare runs."], "expect": "The Arrhenius prediction gives k near 0.168 min⁻¹ and A near 0.187 mol/L.", "why": "A separate temperature tests the model beyond the calibration condition. Agreement in this simulation does not establish a reaction mechanism.", "preset": 0, "dt": 0.25, "target": 10, "minutes": 10, "objective": "Check an Arrhenius prediction at a new temperature.", "evidence": "What prediction error did you obtain, and was it within your tolerance?", "observe": ["This run supplies the calibration coefficient.", "Use the first-order decay law with the new coefficient.", "Subtract the prediction from the new 10 min reading."]}], "26": [{"title": "Establish a single-tank baseline", "steps": ["Check Tanks = 1, Total volume = 10 L and Flow = 1 L/min. Calculate volume divided by flow.", "Choose Run to target. Compare the last five readings in Live history or the CSV.", "In Analysis compare the outlet with the single-tank prediction. Calculate conversion from feed and outlet A."], "expect": "The outlet approaches 0.500 mol/L, or 50% conversion.", "why": "The mixed outlet has the same concentration as the reacting liquid. Use settled data for a steady balance.", "preset": 1, "dt": 1, "target": 40, "minutes": 6, "objective": "Test the steady balance on one mixed tank.", "evidence": "What concentration and conversion did you obtain after 40 min?", "observe": ["The residence time sets the scale for settling.", "Look for a plateau within the analyser scatter.", "Use settled readings for the steady balance."]}, {"title": "Follow the three-stage cascade", "steps": ["Open Schematic. Trace feed through tanks A, B and C to the blend.", "Choose Run to target. Inspect Local readings in Live history.", "In Analysis divide each steady stage outlet by its own inlet. Use Feed A for the first inlet."], "expect": "Steady readings approach 0.750, 0.563 and 0.422 mol/L. Each ratio is about 0.75.", "why": "Every equal stage removes the same fraction of the A it receives. The absolute decreases become smaller down the train.", "preset": 0, "dt": 1, "target": 40, "minutes": 7, "objective": "Track how each series stage reduces the incoming concentration.", "evidence": "Are the successive fractional reductions equal? Report all three ratios.", "observe": ["The previous outlet feeds the next tank.", "Compare the stage traces and the blend as they settle.", "Compare the three ratios with the absolute concentration drops."]}, {"title": "Approach the plug-flow limit", "steps": ["With four tanks in Series, choose Run to target. Record steady outlet A in Analysis.", "Repeat for Tanks = 3, 2 and 1. Select Reset run and Run to target each time. Keep Flow at 1 L/min.", "Calculate conversion for each case. Compare each increase with the gap to the ideal PFR limit."], "expect": "For one through four tanks, conversion rises from 50.0% to 55.6%, 57.8% and 59.0%. The plug-flow limit is 63.2%.", "why": "More stages reduce backmixing across the train. Additional stages provide smaller gains at fixed total volume.", "preset": 2, "dt": 1, "target": 40, "minutes": 9, "objective": "Measure the gain from adding stages at fixed volume.", "evidence": "How much conversion does the fourth stage add in percentage points?", "observe": ["Check that combined active volume stays at 10 L.", "Track the change in individual stage size.", "Use the same total residence time in every case."]}, {"title": "Verify equal parallel splitting", "steps": ["In Schematic trace the two parallel paths to MX-802. Divide the total flow equally.", "Choose Run to target. Record active volumes and tank readings in Analysis.", "Divide each tank volume by its own flow. Compare with total volume divided by total flow."], "expect": "Each 5 L tank receives 0.5 L/min. Both outlets and the blend approach 0.500 mol/L.", "why": "Equal splitting preserves the original 10 min residence time in each branch. Parallel capacity alone does not improve conversion.", "preset": 3, "dt": 1, "target": 40, "minutes": 7, "objective": "Calculate residence time using branch flows.", "evidence": "What are the branch residence times and blended concentration?", "observe": ["Both tanks receive fresh feed.", "Compare each local reading with the mixed outlet.", "Check whether the split changes the time available for reaction."]}, {"title": "Unbalance the parallel volumes", "steps": ["Keep the Parallel pair configuration. Set First tank weight to 3 and select Reset run.", "Choose Run to target. In Analysis record active volumes and steady outlet concentrations.", "Average the two steady concentrations using equal flow weights. Compare with AI-802."], "expect": "The 7.5 and 2.5 L tanks deliver about 0.400 and 0.667 mol/L. The blend reaches 0.533 mol/L.", "why": "The smaller tank receives half the flow despite holding only a quarter of the liquid. Weight the outlet concentrations by flow.", "preset": 3, "dt": 1, "target": 40, "minutes": 8, "objective": "Predict the mixed outlet for parallel tanks of unequal size.", "evidence": "What blend do you predict, and why would volume weighting give a different answer?", "observe": ["The weight changes tank volumes while flow remains equally split.", "Check which tank has the shorter residence time.", "Use the blend reading downstream of the mixer."]}, {"title": "Redistribute volume in series", "steps": ["Choose Run to target and Save baseline. Record the first stage and blend predictions in Analysis.", "Set First tank weight to 2. Select Reset run, then Run to target.", "Select Compare runs. Record the new first-stage and blend predictions."], "expect": "Volumes change to 5, 2.5 and 2.5 L. The first outlet falls to 0.667 mol/L but the blend rises from 0.422 to 0.427 mol/L.", "why": "A larger first tank helps that stage but leaves less volume for the others. Compare steady model values because the overall change is small.", "preset": 0, "dt": 1, "target": 40, "minutes": 8, "objective": "Evaluate the tradeoff between first-stage and total conversion.", "evidence": "Did improving the first stage improve total conversion? Give both blend values.", "observe": ["Check the three equal active volumes.", "Total volume stays fixed as the first tank grows.", "Use steady predictions to resolve small changes near the noise level."]}, {"title": "Close the bypass balance", "steps": ["Locate FV-802B and MX-802 in Schematic. Check the split at Bypass fraction 0.20.", "Choose Run to target. Record tank C and the downstream analyser reading.", "Multiply tank C concentration by 0.8 and add 0.2 times Feed A. Compare with AI-802."], "expect": "At steady state, tank C reaches 0.352 mol/L while the mixed outlet reaches 0.481 mol/L.", "why": "The lower bank flow increases residence time in the tanks. Untreated feed rejoins downstream, reducing overall conversion.", "preset": 4, "dt": 1, "target": 40, "minutes": 7, "objective": "Close a species balance around the bypass mixer.", "evidence": "What is the difference between your calculated blend and AI-802?", "observe": ["Identify the untreated stream and the tank outlet.", "Check the gap between the two local traces.", "Allow for noise in both channels."]}, {"title": "Open a bypass during operation", "steps": ["With No bypass, choose Advance 40 min and record tank C and AI-802.", "Under Experiment controls set Bypass fraction to 0.20 without resetting. Press Step once.", "Choose Run to target to finish at 80 min. Inspect Local readings before and after the switch."], "expect": "The blend jumps upward before settling near 0.481 mol/L. The final tank concentration decreases.", "why": "Mixing responds to the new split immediately. Liquid inventories respond over time, producing a second, slower change.", "preset": 5, "dt": 1, "target": 80, "minutes": 8, "objective": "Separate an immediate mixing change from the tank transient.", "evidence": "Which signal changes most at first, and where does the blend settle?", "observe": ["Check whether both traces have settled together.", "Compare the first change in the blend with the change in tank C.", "Follow the slower adjustment of the tank inventory."]}, {"title": "Identify inactive volume", "steps": ["Verify zero bypass. Set Inactive fraction to 0.25 and select Reset run.", "Choose Run to target. In Analysis sum the active volumes and calculate each stage outlet divided by its inlet.", "Compare the predicted blend with the fully active value of 0.422 mol/L."], "expect": "The active volume falls to 7.5 L. The stage ratio becomes 0.80 and the outlet reaches 0.512 mol/L.", "why": "Inactive volume shortens all three effective residence times. No unreacted stream joins at the mixer.", "preset": 0, "dt": 1, "target": 40, "minutes": 7, "objective": "Relate lost active volume to the stage concentration ratio.", "evidence": "How much active volume remains, and how has conversion changed?", "observe": ["Total geometric volume remains 10 L.", "Check whether the three ratios agree.", "Check whether tank C and the blend still agree."]}, {"title": "Double the throughput", "steps": ["Choose Advance 40 min at 1 L/min. Record the settled blend and conversion.", "Set Flow to 2 L/min without resetting. Choose Run to target.", "For each plateau multiply flow by the difference between Feed A and blend A."], "expect": "Conversion falls from 57.8% to 37.0%. Consumption rises from about 0.578 to 0.741 mol/min.", "why": "A shorter residence time reduces fractional conversion. Increased throughput can still raise total reactant consumption.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Compare fractional conversion with molar consumption.", "evidence": "Which flow gives higher conversion and which consumes more A per minute?", "observe": ["Check the plateau before disturbing the flow.", "Inspect how A propagates from tank A to tank C.", "Compare mol/min with the converted fraction."]}, {"title": "Raise the bank temperature", "steps": ["At 300 K choose Run to target and Save baseline. Record the blend in Analysis.", "Set Temperature to 315 K. Select Reset run, then Run to target.", "Choose Compare runs and inspect the stage predictions in Analysis."], "expect": "The outlet falls from about 0.422 to 0.198 mol/L. Total flow and active volume stay fixed.", "why": "Increasing temperature raises the reaction rate in every stage without changing hydraulic residence time.", "preset": 0, "dt": 1, "target": 40, "minutes": 7, "objective": "Isolate temperature effects at constant residence time.", "evidence": "How did the outlet change while residence time stayed fixed?", "observe": ["Note flow and total active volume.", "Keep the same number of stages and routing.", "Compare the two settled blend concentrations."]}, {"title": "Distinguish two causes of lost conversion", "steps": ["Run the Short circuit scenario with Run to target. Record tank C and blend A. Select Save baseline.", "Choose No bypass. Set Inactive fraction to 0.25. Select Reset run, then Run to target.", "Select Compare runs. Compute blend minus tank C for both cases."], "expect": "Bypass gives a gap near 0.130 mol/L. Inactive volume gives nearly zero gap despite poorer conversion.", "why": "A downstream concentration alone cannot identify the fault. A measurement on each side of the mixer tests whether untreated feed entered there.", "preset": 4, "dt": 1, "target": 40, "minutes": 9, "objective": "Use local readings to distinguish bypass from inactive volume.", "evidence": "Which case shows an untreated stream entering the mixer, and what is the evidence?", "observe": ["Note the gap downstream of the last tank.", "Check that all feed now passes through the bank.", "Compare the gaps with the analyser scatter."]}], "27": [{"title": "Trace a single continuous tube", "steps": ["Trace all five passes in Schematic. Check Length = 10 m, Bore = 40 mm and Flow = 1 L/min.", "Convert the bore to metres. Multiply the circular area by length and convert m³ to L.", "Choose Run to target. In Analysis compare the stated volume and mean time with volume divided by flow."], "expect": "The tube holds about 12.57 L and has a space time of 12.57 min.", "why": "The stated length covers all passes together. Multiplying by five again would overstate residence time.", "preset": 1, "dt": 1, "target": 1, "minutes": 6, "objective": "Calculate tube volume and space time from geometry.", "evidence": "How long would a fluid element take to travel the ideal tube?", "observe": ["The length applies to the whole tube.", "Use the internal diameter to calculate area.", "One minute of startup is enough to check geometry, even before the outlet settles."]}, {"title": "Check the plug-flow profile", "steps": ["With Ideal PFR selected, choose Run to target. Inspect Local readings.", "In Analysis record the instrument values at 25%, 50%, 75% and the exit.", "For each fraction z calculate Feed A × exp(−kτz) using the displayed space time τ. Compare with the station table."], "expect": "The continuous model gives about 0.730, 0.533, 0.390 and 0.285 mol/L.", "why": "First-order reaction consumes the same fraction over each equal length. The numerical readings can differ slightly from the continuous solution.", "preset": 1, "dt": 1, "target": 40, "minutes": 8, "objective": "Test exponential decay along the tube.", "evidence": "Which station has the largest measured deviation from ideal flow?", "observe": ["Check that all stations have reached plateaus.", "Read the horizontal axis as position along the tube.", "Look for a consistent ratio between successive predictions."]}, {"title": "Observe startup at each port", "steps": ["Press Step once. Check the initial station readings against Feed A.", "Choose Run to target. Compare the four station traces over 20 min.", "Use the replay slider around 3, 6, 9 and 13 min. Select Latest when finished."], "expect": "All stations initially lose A. The first port settles earlier than the exit, near one quarter of the nominal space time.", "why": "The initial inventory reacts everywhere. Fresh feed reaches successive stations after different travel times, and the numerical grid smooths the transition.", "preset": 1, "dt": 0.5, "target": 20, "minutes": 7, "objective": "Compare startup times at successive stations.", "evidence": "Why do all stations start changing before fresh feed reaches the exit?", "observe": ["All stations begin with the same model concentration.", "Look for the order in which the curves level off.", "Compare each plateau time with its fraction of the space time."]}, {"title": "Move the virtual analyser", "steps": ["Choose Run to target and record the settled outlet.", "Set Virtual probe to 35% and press Step. Record the probe reading and nearby fixed taps in Analysis.", "Move Virtual probe to 85%, press Step and repeat the comparison."], "expect": "The upstream reading is roughly 0.65 mol/L and the downstream reading roughly 0.35 mol/L. The settled exit changes little.", "why": "Repositioning an ideal sensor samples a different location without changing flow or reaction.", "preset": 0, "dt": 1, "target": 40, "minutes": 7, "objective": "Separate a probe move from an actual process change.", "evidence": "How much did the probe reading change compared with the exit?", "observe": ["Keep all hydraulic and kinetic settings fixed.", "Locate the probe between 25% and 50%.", "Check the probe against the 75% tap and exit."]}, {"title": "Detect axial mixing", "steps": ["With Strong dispersion choose Run to target. Record the configured steady exit in Analysis and select Save baseline.", "In Scenario select Ideal plug flow. Choose Run to target.", "Select Compare runs. Compare the outlet traces and both predicted conversions."], "expect": "The dispersed prediction is about 0.320 mol/L. Ideal plug flow gives 0.285 mol/L.", "why": "Axial mixing redistributes exposure time. For this first-order example, the dispersed tube converts less A at fixed volume and flow.", "preset": 2, "dt": 1, "target": 40, "minutes": 8, "objective": "Quantify the effect of axial mixing on conversion.", "evidence": "Which model yields higher conversion, and by how many percentage points?", "observe": ["Compare the ideal and dispersed profiles.", "Check that flow, length and bore match the baseline.", "Use settled readings to check the direction of the change."]}, {"title": "Inspect the entrance boundary", "steps": ["With Strong dispersion choose Run to target. Open Analysis.", "Compare Configured steady at 0% with Feed A. Calculate their difference.", "Set Virtual probe to 5%, press Step and reopen Analysis."], "expect": "The calculated entrance concentration is about 0.898 mol/L despite a 1.00 mol/L feed. The 5% probe sits farther downstream.", "why": "The inlet condition balances convective and dispersive fluxes. The internal entrance value need not equal the external feed concentration.", "preset": 2, "dt": 1, "target": 40, "minutes": 7, "objective": "Distinguish the feed concentration from the internal entrance value.", "evidence": "What does each value represent at the feed, entrance and 5% station?", "observe": ["Find the zero-length row of the station table.", "The entrance is a calculated boundary value.", "Locate the reading downstream of the model boundary."]}, {"title": "Change flow at fixed geometry", "steps": ["Choose Advance 40 min at 1 L/min. Record mean time and predicted outlet in Analysis.", "Change Flow to 2 L/min without resetting. Press Step once.", "Choose Run to target. Compare both outlet plateaus and the new mean time."], "expect": "Space time halves to 6.28 min. The steady outlet rises from about 0.285 to 0.534 mol/L.", "why": "The new steady prediction changes immediately. The actual tube inventory must redistribute before it reaches that target.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Compare a new steady prediction with the transient response.", "evidence": "Why does the prediction change before the measured outlet settles?", "observe": ["Check the original outlet plateau.", "Compare the updated target with the current exit reading.", "Watch the local readings approach the new profile."]}, {"title": "Test a longer tube", "steps": ["With Long tube selected, verify Length = 16 m. Choose Run to target and Save baseline.", "Select Reference in Scenario. Verify Length = 10 m and repeat with Run to target.", "Select Compare runs. Compare the outlet traces and the ratio of space times."], "expect": "The longer tube provides 20.11 min instead of 12.57 min. The longer-tube prediction is about 0.134 mol/L.", "why": "At fixed bore and flow, space time scales directly with length. More residence time increases conversion.", "preset": 3, "dt": 1, "target": 40, "minutes": 7, "objective": "Test how tube length changes space time.", "evidence": "How much extra residence time does the longer tube provide?", "observe": ["Note volume and mean time in Analysis.", "Keep bore and flow unchanged.", "Check the ratio against the length ratio."]}, {"title": "Test the bore dependence", "steps": ["At 40 mm bore choose Run to target. Record mean time and steady exit in Analysis. Select Save baseline.", "Set Bore to 60 mm. Select Reset run and Run to target.", "Select Compare runs. Divide the new mean time by the original and compare with (60/40)²."], "expect": "Space time rises by a factor of 2.25 to 28.27 min. The steady outlet approaches 0.0605 mol/L.", "why": "Cross-sectional area scales with diameter squared. The velocity falls as area grows at constant volumetric flow.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Measure the effect of bore on residence time.", "evidence": "How did the area ratio affect space time and conversion?", "observe": ["Check that the 10 m tube has reached a plateau.", "Allow the larger inventory to settle over 80 min.", "Examine the difference between the outlet concentrations."]}, {"title": "Interpret the Péclet number", "steps": ["Choose Run to target with Strong dispersion. Record Pe, Da and the steady exit in Analysis.", "Set Dispersion to 0.40 m²/min. Select Reset run, then Run to target.", "Record the new Pe and Da. Compare profile separations at the outlet."], "expect": "Pe rises from about 9.95 to 19.9 while Da remains near 1.26. The profiles move closer together.", "why": "The dispersion coefficient changes axial mixing independently of the reaction time scale in this model.", "preset": 2, "dt": 1, "target": 40, "minutes": 8, "objective": "Distinguish dispersion from reaction exposure.", "evidence": "Why does reducing dispersion change Pe while leaving Da unchanged?", "observe": ["Note the separation between the ideal and configured profiles.", "Keep velocity, length and temperature fixed.", "Check which dimensionless number responds to the change."]}, {"title": "Separate numerical error from noise", "steps": ["Check Ideal PFR. In Sensor settings set AI σ to 0 and select Reset run.", "Choose Advance 40 min. Compare the outlet reading with exp(−0.1 × 12.5664) mol/L.", "Choose Run to target. Repeat the difference at 80 min."], "expect": "The simulated outlet settles near 0.2860 mol/L. The continuous solution is about 0.2846 mol/L.", "why": "A finite grid introduces numerical spreading even at zero physical dispersion. A persistent difference alone cannot establish a mixing fault.", "preset": 1, "dt": 1, "target": 80, "minutes": 8, "objective": "Detect numerical spreading with noise and dispersion removed.", "evidence": "What discrepancy remains, and why can a finite grid produce it?", "observe": ["Check that AI zero and AI response are also zero.", "Retain at least four decimal places.", "Look for a persistent offset after settling."]}, {"title": "Test a hotter tube", "steps": ["At 300 K choose Run to target and Save baseline. Record mean time, Pe and Da in Analysis.", "Set Temperature to 315 K. Select Reset run, then Run to target.", "Select Compare runs and record the new Pe, Da and steady exit."], "expect": "The predicted exit falls from about 0.285 to 0.068 mol/L. Pe remains unchanged.", "why": "Temperature accelerates the reaction in this model. The residence time and dispersion coefficient stay fixed.", "preset": 0, "dt": 1, "target": 40, "minutes": 7, "objective": "Distinguish a kinetic change from a mixing change.", "evidence": "Which dimensionless group explains the change in outlet concentration?", "observe": ["Note the configured outlet prediction.", "Check that the geometric and flow settings remain fixed.", "Compare the reaction exposure with the mixing measure."]}], "28": [{"title": "Check the initial heating rate", "steps": ["Press Step once to capture the charge at 300 K. Press Step again.", "Use Export CSV in Live history. Subtract the first temp_K value from the second and divide by 0.05 min.", "In Analysis subtract Initial net removal from Initial generation and divide by 40 kJ/K."], "expect": "Generation starts at 80 kJ/min and net removal at 10 kJ/min. The initial rise is 1.75 K/min, about 0.087 K over the first step.", "why": "The difference between generation and removal changes stored energy. Use unrounded temperatures to avoid magnifying rounding error.", "preset": 0, "dt": 0.05, "target": 0.05, "minutes": 7, "objective": "Check the initial heating rate against the energy balance.", "evidence": "How close are the two heating rates in K/min?", "observe": ["Check that model time advances from 0 to 0.05 min.", "Use unrounded temperatures for the slope.", "Compare the instantaneous prediction with the first interval average."]}, {"title": "Reconcile material and energy balances", "steps": ["Choose Run to target. Follow concentration and liquid temperature over 80 min.", "In Analysis compare final A and temperature with the steady root. Check that flow times the concentration loss equals k(T) × 10 × C.", "Multiply the consumption rate by 80 kJ/mol. Compare with Latest generation and net removal."], "expect": "The reference state approaches 306.05 K and 0.421 mol/L. Both heat rates approach 46.3 kJ/min.", "why": "At steady state both inventories stop changing. A temperature plateau alone cannot confirm the species balance.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Verify both steady balances using the same final sample.", "evidence": "What material and energy balance errors remain at 80 min?", "observe": ["Check that both traces level off.", "C is the outlet concentration in mol/L.", "Allow for analyser noise when using the measured C."]}, {"title": "Warm the jacket utility", "steps": ["Choose Advance 40 min with Utility at 295 K. Record liquid temperature and A.", "Raise Utility to 305 K without resetting. Press Step once.", "Choose Run to target. In Analysis inspect Dynamic energy terms and the final root."], "expect": "The liquid warms from about 306 to 310 K. A falls toward 0.373 mol/L.", "why": "The warmer utility first reduces heat removal. Faster reaction then changes both the heat source and the remaining reactant.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Track the response to a warmer jacket.", "evidence": "Which heat rate changes first, and how does the outlet respond?", "observe": ["Locate the original plateau.", "Compare the immediate removal change with the liquid temperature change.", "Compare both plateaus and the response between them."]}, {"title": "Increase the cooling drive", "steps": ["Choose Advance 40 min. Record A and liquid temperature.", "Lower Utility to 285 K without resetting. Press Step.", "Choose Run to target. Compare Dynamic energy terms in Analysis with the new steady root."], "expect": "Temperature falls toward 302.02 K and the outlet rises toward 0.473 mol/L.", "why": "A colder utility draws out more heat at the original liquid temperature. Cooling slows the reaction and lowers conversion.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Explain how a colder utility shifts the operating point.", "evidence": "Why does a lower liquid temperature leave more A unreacted?", "observe": ["Check the original utility temperature of 295 K.", "Find the first reading after the change.", "Locate the change in net removal and the later temperature plateau."]}, {"title": "Find the temperature maximum", "steps": ["With More cooling loaded, check Utility = 290 K and UA = 6 kJ/(min K). Choose Run to target.", "Scrub through the first 10 min. Record the time and value of the highest sampled temperature.", "Choose Latest. Compare the turning interval with the crossing of Dynamic energy terms in Analysis."], "expect": "The temperature rises briefly above 300 K before falling toward 297.76 K.", "why": "The initial charge contains more A than the steady liquid. Consumption weakens heat generation until removal exceeds it.", "preset": 3, "dt": 1, "target": 40, "minutes": 7, "objective": "Find a transient peak using the sign of the heat imbalance.", "evidence": "When did temperature peak, and why did it subsequently fall?", "observe": ["Look for a small early peak in Bulk temperature.", "The peak may lie between sample times.", "Look for a change in the sign of generation minus removal."]}, {"title": "Remove jacket conductance in the model", "steps": ["Choose Advance 40 min. Note the liquid temperature and steady heat rate.", "Set UA to 0 without resetting. Choose Run to target to collect 80 additional minutes.", "In Analysis compare Latest removal with 4 × Flow × (liquid temperature − Feed T)."], "expect": "Temperature approaches 313.27 K and A approaches 0.336 mol/L. Net removal remains positive.", "why": "With zero jacket transfer the inlet and outlet still transport enthalpy. Net removal includes both effects.", "preset": 0, "dt": 1, "target": 120, "minutes": 8, "objective": "Separate jacket cooling from energy transport by flow.", "evidence": "What transports heat out of the reactor when UA is zero?", "observe": ["Both flow and jacket contribute to net removal.", "Inspect whether net removal remains positive.", "Check the remaining term in kJ/min."]}, {"title": "Disturb feed temperature", "steps": ["Choose Advance 40 min with Feed T at 300 K. Note the liquid temperature.", "Increase Feed T to 310 K without resetting. Keep Initial liquid and Utility unchanged.", "Choose Run to target. Compare the final liquid temperature and A with the new root in Analysis."], "expect": "The liquid approaches 313.95 K and the outlet concentration approaches 0.329 mol/L.", "why": "Feed temperature changes the continuing enthalpy input. It does not instantaneously replace the reactor inventory.", "preset": 0, "dt": 1, "target": 80, "minutes": 7, "objective": "Distinguish an inlet disturbance from a new initial charge.", "evidence": "Why does changing Feed T produce a continuous temperature response?", "observe": ["Identify Feed T and Initial liquid as separate controls.", "Check that model time and inventory are preserved.", "Follow both trajectories toward the new operating point."]}, {"title": "Separate residence time and heat transport", "steps": ["At Flow = 1 L/min choose Advance 40 min. Record A and liquid temperature.", "Double Flow to 2 L/min without resetting. Choose Run to target.", "Open Analysis. Compare the final generation rate and removal with their original plateau values."], "expect": "The outlet rises to about 0.601 mol/L while temperature falls only to about 305.38 K.", "why": "Higher flow shortens residence time and changes sensible heat transport. A small temperature change can accompany a large conversion change.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Explain how flow changes both residence time and heat transfer.", "evidence": "Why can conversion change substantially while temperature changes little?", "observe": ["Calculate residence time from total volume and flow.", "Compare the shifts in concentration and temperature.", "Consider the effect of flow on sensible heat transport."]}, {"title": "Test the heat of reaction", "steps": ["At Heat release = 80 kJ/mol choose Run to target. Record the root in Analysis and select Save baseline.", "Set Heat release to 120 kJ/mol. Select Reset run, then Run to target.", "Select Compare runs. Compare the temperature traces, outlet concentrations and steady intersections."], "expect": "The higher heat release gives about 311.12 K and 0.360 mol/L at steady state.", "why": "Energy released per mole shifts the generation curve. The temperature response feeds back into the reaction rate.", "preset": 0, "dt": 1, "target": 80, "minutes": 8, "objective": "Trace the feedback between heat release and reaction rate.", "evidence": "How did more energy per mole affect temperature and conversion?", "observe": ["Identify the heat-generation and removal curves.", "Keep the initial liquid, feed and utility temperatures unchanged.", "Check which steady heat curve moved."]}, {"title": "Locate three steady states", "steps": ["Check Cold start and Initial liquid = 290 K. Choose Run to target.", "In Analysis record all three temperatures where generation equals removal.", "Compare the final temperature with each root and calculate its distance to the nearest root."], "expect": "The roots are near 296.91, 308.59 and 345.67 K. The cold trajectory reaches about 296.89 K at 120 min.", "why": "A steady balance admits several solutions here. The initial state helps determine which one the trajectory approaches.", "preset": 1, "dt": 1, "target": 120, "minutes": 8, "objective": "Distinguish a steady solution from a trajectory reached in time.", "evidence": "Which root does the cold charge approach, and what is the remaining difference?", "observe": ["Follow the trajectory over 120 min.", "Use the root table for more precision than the graph.", "A finite run may end slightly away from equilibrium."]}, {"title": "Compare cold and hot starts", "steps": ["Verify Hot start at 330 K. Predict which branch each starting temperature will reach.", "Choose Compare hot and cold to generate both 120 min traces.", "In Analysis compare the temperature traces and record both final concentrations."], "expect": "The hot start reaches about 345.67 K and 0.172 mol/L. The cold start remains near 296.89 K and 1.75 mol/L.", "why": "Identical feed and heat-transfer settings can sustain two stable outcomes. The initial liquid temperature selects different trajectories.", "preset": 2, "dt": 1, "target": 120, "minutes": 9, "objective": "Test whether identical operating conditions can sustain two outcomes.", "evidence": "What evidence shows that the starting temperature changes the final state?", "observe": ["Check that feed and utility temperatures differ from the initial liquid.", "Check the two starting temperatures and equal time spans.", "Match each endpoint with a steady root."]}, {"title": "Classify local stability", "steps": ["Press Step and open Analysis. Record trace and determinant for each root.", "Identify roots with negative trace and positive determinant. Flag any negative determinant.", "Return to the rig and choose Run to target. Match the 120 min cold-start endpoint to a root."], "expect": "The two outer roots pass the local stability test. The middle root has a negative determinant and is a saddle.", "why": "The two-state Jacobian describes small perturbations near each equilibrium. One trajectory cannot establish global stability or a physical operating limit.", "preset": 1, "dt": 1, "target": 120, "minutes": 9, "objective": "Classify the three steady states from the local linear test.", "evidence": "Which roots are locally stable, and what can a single trajectory establish?", "observe": ["Check the signs in both columns.", "Compare your classification with the Linear test column.", "The run explores only one initial condition."]}]}
const n=+document.body.dataset.lab,$=id=>document.getElementById(id),tag='LAB'+n,key='cre-v3-'+n
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const fmt=(x,d=3)=>Number.isFinite(x)?(Math.abs(x)<.0005&&x!==0?x.toExponential(2):x.toFixed(d)):'—'
const fields={C:[n===25?'Initial A · mol/L':'Feed A · mol/L',.2,2,.05],T:[n===28?'Feed T · K':'Temperature · K',290,320,1],order:['Reaction order',0,2,1],k:['k at 300 K',.01,.3,.005],E:['Activation · kJ/mol',20,75,1],Q:['Flow · L/min',.5,3,.05],V:['Total volume · L',5,30,.5],N:['Tanks',1,4,1],ratio:['First tank weight',.5,3,.1],bypass:['Bypass fraction',0,.4,.01],dead:['Inactive fraction',0,.5,.01],L:['Length · m',4,16,.5],D:['Bore · mm',25,60,1],disp:['Dispersion · m²/min',0,1,.01],Tc:['Utility · K',280,320,1],UA:['UA · kJ/(min K)',0,10,.1],heat:['Heat release · kJ/mol',40,160,5],bias:['AI zero · mol/L',-.1,.1,.001],noise:['AI σ · mol/L',0,.04,.001],lag:['AI response · min',0,3,.1],position:['Virtual probe · % L',5,95,1],startT:['Initial liquid · K',285,360,1]}
const names=[['order','C','T','k','E'],['N','Q','V','C','ratio','bypass','dead','T','k','E'],['Q','L','D','disp','position','C','T','k','E'],['T','Tc','UA','C','Q','V','heat','k','E','startT']][n-25].concat('bias','noise','lag')
const presets=[['Reference',{}],...[
 [['Zero order',{order:0,k:.035}],['Second order',{order:2}],['Warm batch',{T:315}]],
 [['One tank',{N:1}],['Four in series',{N:4}],['Parallel pair',{N:2,route:'Parallel'}],['Short circuit',{bypass:.2}],['No bypass',{bypass:0}]],
 [['Ideal plug flow',{disp:0}],['Strong dispersion',{disp:.8}],['Long tube',{L:16}]],
 [['Three roots · cold start',{C:2,T:290,Tc:285,E:75,heat:155,UA:1,k:.02,startT:290}],['Three roots · hot start',{C:2,T:290,Tc:285,E:75,heat:155,UA:1,k:.02,startT:330}],['More cooling',{UA:6,Tc:290}]]
][n-25],['Sensor bias + lag',{bias:.02,lag:.8,noise:.006}]]
if(n===26)presets.push(['Three in parallel',{route:'Parallel'}])
const make=()=>({...CRE.defaults(n),bias:0,noise:.002,lag:0,position:60,startT:300})
const options=(list,i=0)=>list.map((x,j)=>`<option value="${j}" ${i===j?'selected':''}>${esc(x)}</option>`).join('')
const panes=['3D lab','Process Flow','P&ID','Schematic','Equipment','Experiments','Analysis','Notebook','Report','Verification']
const buttons=(items,attr)=>items.map(([id,title])=>`<button data-${attr}="${id}">${title}</button>`).join('')
const navigation=['concept','equations','simulation','examples','plant','check','next']
const palette=['#1f49c4','#b64317','#087663','#7832ad','#9d294c','#50677b','#917002','#025e90']
let p=make(),state,rig,register,selected=0,running=false,timer,active=0,rows=[],saved=[],base=null,last=null,auto=true,runId=Date.now(),revision=0,view=0,replay=null,playTimer=null,blind=false,configPending=false,storageOK=true,priorText='',imported=[],refRows=[]
let committedSeed=301,reportDraft=[],lastBench=0
const read=()=>{try{return localStorage.getItem(key)||''}catch{storageOK=false;return ''}}
priorText=read()
try{const a=JSON.parse(priorText||'{}');if(a.saved&&!Array.isArray(a.saved))throw Error();saved=a.saved||[];if(saved.some(r=>!r||!r.p||!Array.isArray(r.ports)||![r.run,r.t,r.y].every(Number.isFinite))){saved=[];throw Error()}reportDraft=Array.isArray(a.report)?a.report:[];$('notes').value=String(a.notes||'')}catch{storageOK=false}
function persist(){
 if(!storageOK||read()!==priorText||!storageOK){storageOK=false;warning('Storage conflict or unavailable. Export this session before leaving.');return}
 try{let data=JSON.stringify({saved,report:legacyDraft,notes:$('notes').value});localStorage.setItem(key,data);priorText=data}catch{storageOK=false;warning('Browser storage full. Export before leaving.')}
}
function warning(msg){$('warn').textContent=msg}
function resetState(){
 state=CRE.initial(n,p);if(n===28)state.temp=p.startT
 last=null;revision=0;configPending=false
}
function noise(i,j){
 const u=a=>{let f=Math.sin(a*17.3+i*38.21+j*7.17+committedSeed*.136)*17382.723;return f-Math.floor(f)}
 return Math.sqrt(-2*Math.log(Math.max(1e-12,u(1))))*Math.cos(2*Math.PI*u(2))
}
function datum(){
 let ref=CRE.predict(n===28?26:n,p,state.t)
 let z=state.c,t=state.t,ports=state.stages.slice()
 if(n===27)ports.push(state.cells?.[Math.round(1.6*p.position)-1]??p.C)
 const a=p.lag&&last?Math.exp(-(t-last.t)/p.lag):0
 const sense=(x,i)=>x*(1-a)+(last?.ideal[i]??x)*a
 const ideal=[z,...ports].map(sense)
 let sig=ideal.map((x,j)=>x+p.bias+p.noise*noise(rows.length,j))
 if(n===27)sig[4]=sig[0]
 let theory=n===28?z:n===25?z:ref.c
 let record={run:runId,hiddenTrial:blind,t,y:sig[0],trueC:z,temp:n===28?state.temp:p.T,x:1-sig[0]/p.C,ideal,ports:sig.slice(1),theory,rev:revision,p:{...p},seed:committedSeed,mark:false}
 if(n===26||n===27){
  let tau=(n===26?p.V:CRE.volume(p))/p.Q,da=CRE.rate(p)*tau
  Object.assign(record,{plug:p.C*Math.exp(-da),mixed:p.C/(1+da),target:ref.stages})
 }
 if(n===25){record.models=[0,1,2].map(order=>CRE.batch({...p,order},t))}
 if(n===28){record.gen=p.heat*p.V*z*CRE.rate(p,state.temp);record.rem=CRE.duties(p,state.temp).rem}
 Object.defineProperty(record,'snapshot',{value:{...state,stages:state.stages.slice(),cells:state.cells?.slice()}})
 return record
}
function push(mark=false){
 let row=datum();row.mark=mark;last=row;rows.push(row)
 if(auto||mark){saved.push(row);persist()}
}
function tick(){
 try{
 if(!rows.length)push()
 else {state=CRE.advance(n,p,state,Number($('stepSize').value));push()}
 configPending=false;refresh()
 }catch(e){pause();warning(e.message)}
}
function clock(){clearInterval(timer);if(running)timer=setInterval(tick,Number($('interval').value))}
function pause(){running=false;clock();status();updateRig()}
function start(){if(replay!==null)endReplay();running=true;clock();tick()}
function reset(keep=false){
 endReplay();rows=[];runId=Math.max(runId+1,Date.now());resetState();if(storageOK)warning('')
 if(!keep){running=false;clock()}if(running)push();refresh()
}
function syncScenario(prefer){
 const matches=([title,values])=>{
  const candidate={...make(),...values}
  return Object.keys(candidate).every(key=>candidate[key]===p[key])
 }
 const index=blind?-1:presets[prefer]&&matches(presets[prefer])?prefer:presets.findIndex(matches)
 $('scenario').value=index<0?'custom':String(index)
}
function adjust(k,v,prefer){
 if(p[k]===v){if(prefer!==undefined)syncScenario(prefer);return}
 p[k]=v;syncScenario(prefer);revision++;configPending=!!rows.length
 if(k==='N'||k==='route'||(n===25&&['C','order'].includes(k))||(n===28&&k==='startT')){
  reset(true);if((k==='N'||k==='route')&&rig)mount()
 }else if(!rows.length){resetState();refresh()}
 else {status();if(active===0||active===3)bench31(current(),rows)}
}
function controls(){
 showTask()
 for(const id of ['liveCSV','export','oneCSV','saveReport'])$(id).disabled=blind
 if(blind)$('scenario').value='custom'
 $('knobs').innerHTML=(n===26?`<label>Flow arrangement<select id="route"><option>Series</option><option>Parallel</option></select></label>`:'')+names.filter(k=>!blind||!['k','E','order','bias','disp','dead','heat'].includes(k)).map(k=>{
 const [name,min,max,step]=fields[k]
 return `<div class="adjust"><label for="v${k}">${name}</label><input type="number" id="v${k}" min="${min}" max="${max}" step="${step}" value="${p[k]}"><input aria-label="${name}" id="s${k}" type="range" min="${min}" max="${max}" step="${step}" value="${p[k]}"></div>`
 }).join('')
 const sensors=document.createElement('details')
 sensors.className='sensorSettings'
 sensors.innerHTML='<summary>Sensor settings</summary>'
 for(const k of ['bias','noise','lag'])if($('v'+k))sensors.append($('v'+k).parentElement)
 $('knobs').append(sensors)
 if(n===26){$('route').value=p.route;$('route').onchange=e=>adjust('route',e.target.value)}
 for(const k of names){
  if(!$('s'+k))continue
  $('s'+k).oninput=e=>{$('v'+k).value=e.target.value;adjust(k,+e.target.value)}
  $('v'+k).onchange=e=>{let b=e.target;if(!b.value||!b.validity.valid){b.value=p[k];warning('Enter a value within the displayed slider limits and increment.');return}$('s'+k).value=b.value;adjust(k,+b.value)}
 }
}
function equipment(q){return parts(n,q).map(([t,h,d])=>[t,h,blind?d.replace(/Active volume [0-9.]+ L[.] /,''):d])}
function mount(){
 rig?.destroy();register=equipment(p);selected=Math.min(selected,register.length-1)
 $('stage').innerHTML=rigHTML
 const r=last||datum()
 rig=mountBench($('stage'),n,register,inspect,sceneInfo(n,p,state,r,running))
 for(const name of ['tags','structure'])document.querySelector('[data-cam='+name+']').setAttribute('aria-pressed','true')
 $('engine').textContent=rig.renderer
 $('pick').innerHTML=options(register.map(x=>x[0]+' · '+x[1]),selected);inspect(selected)
}
function inspect(i){
 selected=i;$('pick').value=i;rig.inspect(i)
 $('inspectText').textContent=register[i][2];$('inspectAsk').textContent=question31(register[i][0])
}
function current(){return replay===null?(last||datum()):rows[replay]}
function updateRig(){
 if(!rig)return
 const r=current(),params=r.p
 register=equipment(params)
 if(register[selected])$('inspectText').textContent=register[selected][2]
 rig.update(sceneInfo(n,params,r.snapshot||state,r,running))
}
function status(){
 $('run').textContent=running?'Pause':'Start'
 $('recState').textContent=replay!==null?'Replay':!running?'Paused':auto?'Recording':'Running · manual'
 $('recState').className=running&&auto?'recording':''
 $('counts').textContent=`${rows.length} live · ${saved.length} ${storageOK?'saved':'in memory'} · ${saved.filter(x=>x.mark).length} marked`
 $('pending').textContent=configPending?'Settings apply on the next reading.':''
 $('step').disabled=running||replay!==null;$('mark').disabled=replay!==null
 $('knobs').disabled=replay!==null;state32()
}
function plot(title,values,keys,axis='Model time (min)',x='t',roots=[]){
 const points=values.flatMap(r=>keys.map(([k])=>r[k])).filter(Number.isFinite)
 if(!points.length)return ''
 let low=Math.min(...points),high=Math.max(...points),left=Math.min(...values.map(v=>v[x])),right=Math.max(...values.map(v=>v[x]))
 let pad=Math.max(.00001,(high-low)*.07,Math.abs(high)*.01)
 low-=pad;high+=pad;if(left===right)right+=1
 const X=v=>52+426*(v-left)/(right-left),Y=v=>12+164*(high-v)/(high-low)
 const lab=v=>Math.abs(v)<1e-8?'0':Number(v.toPrecision(3))
 let svg=''
 for(let i=0;i<=4;i++){let y=12+41*i
 svg+=`<path d="M52 ${y}H478" stroke="#dbe3ec"/><text x="47" y="${y+4}" text-anchor="end">${lab(high-i*(high-low)/4)}</text><text x="${52+i*106.5}" y="195" text-anchor="middle">${x==="i"?"":lab(left+i*(right-left)/4)}</text>`}
 for(let i=1;i<values.length;i++)if(values[i].rev!==values[i-1].rev)svg+=`<path d="M${X(values[i][x])} 12v164" stroke="#018678" stroke-dasharray="2 3"/>`
 if(x==='i')for(let j=1;j<=4;j++)svg+='<text x="'+X(j)+'" y="195" text-anchor="middle">'+j+'</text>'
 const legend=keys.map(([key,name,style],i)=>{
 const data=values.filter(r=>Number.isFinite(r[key])),color=key==='probe'?'#ac4608':key==='actual'?'#7832ad':key==='removed'?'#087663':palette[i%8]
 if(!data.length)return ''
 const xy=data.map(r=>[+X(r[x]).toFixed(1),+Y(r[key]).toFixed(1)])
 if(style!=='dot')svg+=`<polyline fill="none" stroke-width="2.3" stroke="${color}" stroke-dasharray="${style==='dash'?'6 4':'none'}" points="${xy.join(' ')}"/>`
 const mark=style==='dot'?xy:[xy.at(-1)]
 if(key==='probe'||key==='actual'){
  const [px,py]=mark[0]
  svg+='<path d="M'+px+' 12V176" stroke="'+color+'" stroke-dasharray="3 3"/>'
 }
 if(['probe','actual','removed','bank'].includes(key)){
  const [px,py]=mark[0]
  svg+='<circle cx="'+px+'" cy="'+py+'" r="'+(key==='removed'?5:8)+'" fill="none" stroke="white" stroke-width="4"/><circle cx="'+px+'" cy="'+py+'" r="'+(key==='removed'?5:8)+'" fill="none" stroke="'+color+'" stroke-width="2.4"/>'
  if(key==='probe')return '<span style="color:'+color+'">◯ '+name+' · '+data[0][x]+'%</span>'
 }
 svg+=mark.map(([u,v])=>`<circle cx="${u}" cy="${v}" r="${style==='dot'?2.45:3}" stroke="white" stroke-width=".6" fill="${color}"/>`).join('')
 return `<span style="color:${color}">${style==='dot'?'●':style==='dash'?'┄':'━'} ${name}</span>`
 }).join('')
 if(roots.length){
  roots.forEach((root,j)=>{
   const px=X(root.temp),py=Y(root.gen),cx=52+426*(j+.5)/roots.length
   const colour=root.stable?'#066250':'#9a3816'
   svg+='<path d="M'+cx+' -3 L'+px+' '+py+'" stroke="'+colour+'" stroke-width="1.4" stroke-dasharray="4 3"/><circle cx="'+px+'" cy="'+py+'" r="5" stroke="#fff" stroke-width="1.4" fill="'+colour+'"/><text x="'+cx+'" y="-7" font-weight="bold" font-size="14" text-anchor="middle" fill="'+colour+'">'+(root.stable?'Stable':root.det<0?'Saddle':root.trace>0?'Unstable':'Marginal')+' '+fmt(root.temp,1)+' K</text>'
  })
 }
 return `<div class="creplot"><b>${title}</b><svg role="img" aria-label="${title}" viewBox="${roots.length?'0 -23 500 247':'0 0 500 224'}" fill="#394f66"  font-size="13">${svg}<text x="265" y="219" text-anchor="middle">${axis}</text></svg><div class="legend">${legend}</div></div>`
}
function sample(a,max=420){return a.length<=max?a:Array.from({length:max},(_,j)=>a[Math.round(j*(a.length-1)/(max-1))])}
function history(a){
 if(!a.length)return '<p class="info">Start or step to collect a time series.</p>'
 const data=sample(a).map(r=>({...r,...r.ports.map((v,i)=>v),m0:r.models?.[0],m1:r.models?.[1],m2:r.models?.[2]}))
 let keys=blind?[]:n===25?[['m0','Order 0','dash'],['m1','Order 1'],['m2','Order 2','dash']]:n===28?[['trueC','Balance']]:[['plug','Ideal PFR','dash'],['mixed','Single CSTR','dash'],['theory','Configured steady']]
 if(n===25&&!blind&&a.some(v=>v.rev>0))keys=[['trueC','Integrated schedule']]
 let h=plot('Reactant A · mol/L',data,[...keys,['y','Simulated reading','dot']])
 if(n===25)h+=plot('Conversion · %',data.map(r=>({...r,conv:100*r.x})),[['conv','From analyser']])
 if(n===26||n===27)h+=plot('Local readings · mol/L',data,[...Array.from({length:n===26?4:5},(_,i)=>[i,n===26?'Tank '+'ABCD'[i]:['25%','50%','75%','Exit','Probe'][i]]),...(n===26?[['y','Blend','dot']]:[])])
 if(n===28)h+=plot('Bulk temperature · K',data,[['temp','TT-804']])
 return '<div class="creplots">'+h+'</div><p class="info">Vertical rules mark changes. '+(n===25?'Candidate orders use the same numerical rate coefficient in their own units.':n===28?'Temperature is an ideal model channel.':'Steady references follow the current settings. Startup readings include inventory changes.')+' Long traces show up to 420 points. The CSV retains all saved samples.</p>'
}


function grid(headers,body){return '<div class="xscroll"><table><thead><tr>'+headers.map(x=>'<th>'+esc(x)+'</th>').join('')+'</tr></thead><tbody>'+body.map(r=>'<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'}
function fit(data){
 if(data.length<4)return 'Collect four or more distinct readings at fixed temperature.'
 const clean=data.filter(r=>r.y-r.p.bias>0)
 if(clean.length<4)return 'Too few positive, zero-corrected samples.'
 const fits=[0,1,2].map(order=>{
  const f=c=>order===0?-c:order===1?-Math.log(c):1/c
  const mean=x=>clean.reduce((v,r)=>v+x(r),0)/clean.length
  const t=mean(r=>r.t),z=mean(r=>f(r.y-r.p.bias))
  const k=mean(r=>(r.t-t)*(f(r.y-r.p.bias)-z))/mean(r=>(r.t-t)**2)
  const rmse=Math.sqrt(mean(r=>(r.y-r.p.bias-CRE.batch({...r.p,order,T:300,k},r.t))**2))
  return {order,k,rmse,f,offset:z-k*t}
 })
 const ranked=fits.filter(v=>v.k>0&&Number.isFinite(v.rmse)).sort((a,b)=>a.rmse-b.rmse)
 const best=ranked[0],tie=best&&ranked[1]&&ranked[1].rmse-best.rmse<1e-7
 const intro=best?(tie?'The lowest errors are tied at this precision. Extend the trace.':'Lowest concentration RMSE among positive slopes · order '+best.order+' ('+fmt(best.rmse,5)+' mol/L).'):'No positive slope supports a decaying concentration. Check the signal and time range.'
 return '<p class="solution">'+intro+'</p>'+grid(['Order','Apparent k','Units','RMSE · mol/L'],fits.map(({order,k,rmse})=>[order,fmt(k,5),['mol/(L min)','min⁻¹','L/(mol min)'][order],Number.isFinite(rmse)?fmt(rmse,5):'—']))+
 '<p>Use the straightest trend as a clue. Compare errors in concentration units using the initial charge and each slope. Lag, noise and short runs can change the ranking. Using '+clean.length+' of '+data.length+' positive, bias-corrected observations.</p>'+
 '<div class="creplots">'+fits.map(({order,k,f,offset})=>plot(['Order 0 · −C (mol/L)','Order 1 · −ln(C / 1 mol L⁻¹)','Order 2 · 1/C (L/mol)'][order],sample(clean).map(r=>({t:r.t,line:offset+k*r.t,observed:f(r.y-r.p.bias)})),[['line','Linear fit'],['observed','Corrected data','dot']])).join('')+'</div>'
}
function thermal32(q,r,recorded){
 const roots=CRE.steady(q)
 const lo=Math.floor(Math.min(q.T,q.Tc,r.temp,...roots.map(x=>x.temp))-5)
 const hi=Math.ceil(Math.max(q.T,q.Tc,r.temp,...roots.map(x=>x.temp))+10)
 const curve=Array.from({length:161},(_,i)=>CRE.duties(q,lo+(hi-lo)*i/160)).concat(roots)
 if(recorded)curve.push({temp:r.temp,actual:r.gen,removed:r.rem})
 const status=recorded?'<p>At '+fmt(r.temp,2)+' K · generation '+fmt(r.gen,2)+' · net removal '+fmt(r.rem,2)+' kJ/min · '+(Math.abs(r.gen-r.rem)<.005?'near thermal balance':r.gen>r.rem?'warming':'cooling')+'.</p>':'<p>Prediction only. Collect a sample to locate the current state.</p>'
 return plot('Heat balance · kJ/min',curve.sort((a,b)=>a.temp-b.temp),[['gen','Steady generation'],['rem','Net removal','dash'],['actual','Current generation','dot'],['removed','Current removal','dot']],'Liquid temperature (K)','temp',roots)+status
}
function stages32(q,r,a){
 const series=q.route==='Series',through=q.Q*(1-q.bypass)/(series?1:q.N)
 const volumes=CRE.sizes(q),last=a.slice(-5)
 const settled=last.length===5&&last.every(v=>v.rev===r.rev&&v.snapshot?.stages?.every((c,j)=>Math.abs(c-r.target[j])<=.005*q.C))
 return '<div class="legend">'+volumes.map((vol,i)=>'<span style="color:'+palette[i]+'">● Tank '+'ABCD'[i]+' · '+fmt(vol,2)+' L</span>').join('')+'</div><p>'+fmt(through)+' L/min per tank · '+fmt(q.Q*q.bypass)+' L/min bypass. '+(settled?'Near steady state':'Still settling or fewer than five readings')+' · check all model stages against their steady targets within 0.5% of feed concentration for five consecutive samples at fixed settings.</p>'
}
function analyse(a){
 const r=a.at(-1)||datum(),q=r.p
 let d=a.filter(x=>x.rev===r.rev),m=d.length
 let out=`<h3>${blind?'Blind trial':'Model comparison'}</h3>`
 if(blind)return out+'<p>Estimate the hidden parameters first. Reveal the settings in Experiments to compare predictions.</p>'+history(a)
 if(m){
  let avg=d.reduce((v,z)=>v+(z.y-z.theory),0)/m,rmse=Math.sqrt(d.reduce((v,z)=>v+(z.y-z.theory)**2,0)/m)
  out+=`<p>Latest settings · ${m} observations. Mean residual ${fmt(avg,5)} mol/L · RMSE ${fmt(rmse,5)} mol/L. Residual = simulated reading − ${[26,27].includes(n)?'steady reference. Allow startup to settle before judging agreement.':'transient prediction.'}</p>`
  out+=plot('Residual · mol/L',sample(d).map(x=>({...x,res:x.y-x.theory})),[['res','Reading − reference']])
 }
 if(n===25)out+=r.rev?'<p>Reset at constant settings for a batch fit.</p>':fit(d)
 if(n===26)out+=stages32(q,r,a)+grid(['Stage','Active L','Reading · mol/L','Steady · mol/L'],CRE.sizes(q).map((v,i)=>['ABCD'[i],fmt(v),a.length?fmt(r.ports[i]):'—',fmt(r.target[i])]))+`<p>At steady state the final blend reaches ${fmt(r.theory,5)} mol/L. Compare equal-volume, no-bypass limits at this total volume and feed flow. Single tank ${fmt(r.mixed)} mol/L · ideal tubular ${fmt(r.plug)} mol/L.</p>`
 if(n===27){
  let tau=CRE.volume(q)/q.Q
  let curve=Array.from({length:101},(_,i)=>({z:i,c:CRE.profile(q,i/100),ideal:CRE.profile({...q,disp:0},i/100)}))
  if(a.length){[25,50,75,100].forEach((z,i)=>curve[z].y=r.ports[i]);curve[q.position].probe=r.ports[4]}
  out+=`<p>Volume ${fmt(tau*q.Q)} L · mean ${fmt(tau)} min · Pe ${q.disp?fmt(q.L*q.L/tau/q.disp,2):'∞'} · Da ${fmt(CRE.rate(q)*tau)}. Probe at ${q.position}% · ${a.length?fmt(r.ports[4],4)+' mol/L':'awaiting sample'}.</p>`+plot('Axial concentration · mol/L',curve,[['ideal','Plug flow'],['c','Dispersed steady','dash'],['y','Fixed AI','dot'],['probe','Movable probe','dot']],'Length (%)','z')
  out+=grid(['Station','Ideal · mol/L','Configured steady · mol/L','Instrument · mol/L'],[0,25,50,75,100,q.position].map((z,i)=>[(i===5?'Probe · ':'')+z+'%',fmt(curve[z].ideal,5),fmt(curve[z].c,5),i&&a.length?fmt(r.ports[i-1],5):'—']))+'<p>The entrance value is a model prediction. Only the four fixed stations and the probe supply readings.</p>'
 }
 if(n===28){
  out+=thermal32(q,r,a.length)+grid(['Root · K','A · mol/L','Trace · min⁻¹','Det · min⁻²','Linear test'],CRE.steady(q).map(s=>[fmt(s.temp),fmt(s.c),fmt(s.trace,5),fmt(s.det,5),s.stable?'Stable':s.det<0?'Saddle':s.trace>0?'Unstable':'Marginal']))+'<p>Heat curves use the steady material balance. Current generation uses the changing inventory. Net removal follows the same line for a fixed feed and utility. A sign-change scan can miss roots at exact tangencies.</p>'
  if(a.length)out+=grid(['Sample','Time · min','Generated · kJ/min','Net removal · kJ/min','Temperature · K'],[a[0],...(a.length>1?[r]:[])].map((v,i)=>[i?'Latest':'Initial',fmt(v.t,3),fmt(v.gen,4),fmt(v.rem,4),fmt(v.temp,5)]))
  out+=plot('Dynamic energy terms · kJ/min',sample(a),[['gen','Generated'],['rem','Net removal']])
 }
 return out
}
function compare(data){
 let ref=imported.length?imported:refRows
 if(!ref.length)return '<p>Select Save baseline after the first run. Change conditions, repeat and choose Compare runs.</p>'
 let temps=n===28&&!imported.length?plot('Temperature comparison · K',sample(data).map(r=>({t:r.t,a:r.temp})).concat(sample(ref).map(r=>({t:r.t,b:r.temp}))).sort((a,b)=>a.t-b.t),[['a','Current'],['b','Baseline','dash']]):''
 let pts=sample(data).map(r=>({t:r.t,a:r.y})).concat(sample(ref).map(r=>({t:r.t,b:r.y}))).sort((a,b)=>a.t-b.t)
 return temps+plot('Comparison · mol/L',sample(pts,840),[['a','Current','dot'],['b',imported.length?'Imported':'Baseline','dash']])
}
function drawSchematic(row){
 const p=row.p,id=n+776,closed=n===25,B='#19538c',T='#007363',G='#718192',V='#7843a5',ink='#173553',tag=t=>t+'-'+id,units=equipment(p)
 let title,description,paths='',objects='',channels=[]
 const path=(d,c=B,arrow=false,dash=false)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${c===V?2:3}" ${dash?'stroke-dasharray="6 5"':''} ${arrow?'marker-end="url(#arr'+c.slice(1)+')"':''}/>`
 const label=(x,y,t,c=ink,size=16)=>`<text x="${x}" y="${y}" fill="${c}" font-size="${size}" text-anchor="middle" font-weight="600">${esc(t)}</text>`
 const box=(x,y,w,h,fill='#eef6fd',c=B)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="9" fill="${fill}" stroke="${c}" stroke-width="2"/>`
 const disk=(x,y,r=21,c=B)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="white" stroke="${c}" stroke-width="2.5"/>`
 const add=(k,s)=>{objects+=`<g data-unit="${k}"><title>${k}</title>${s}</g>`}
 const pipe=(d,c=B,a=true,dash=false)=>{paths+=path(d,c,a,dash)}
 const valve=(x,y,c)=>path(`M${x-17} ${y-11}l34 22v-22l-34 22Z`,c)
 const stir=(x,y,w,h)=>box(x-w/2,y-h/2,w,h,'#e3f7f4',T)+path(`M${x} ${y-h/2-9}v${h/2-1}m-13 0h26`,T)+box(x-10,y-h/2-15,20,10,'#fff',T)
 const C=v=>fmt(v,4)+' mol/L',flow=v=>fmt(v,3)+' L/min',feed=closed?G:B
 add(tag('TK'),box(18,178,82,110)+label(59,211,tag('TK'))+label(59,247,closed?'Charge':'Feed')+label(59,314,C(p.C)))
 pipe('M100 232H132',feed,!closed,closed)
 add(tag('P'),disk(154,232,21,feed)+path('M142 216L171 232L142 248Z',feed)+label(154,192,tag('P'))+label(154,277,closed?'Off':'Pump',feed))
 pipe('M175 232H218',feed,!closed,closed)
 if(closed){
  add('XV-801',valve(236,232,G)+label(236,197,'XV-801')+label(236,274,'Closed',G))
  pipe('M253 232H408',G,false,true)
 }else{
  add(tag('FT'),disk(240,232)+label(240,238,'FT')+label(197,162,tag('FT'))+label(240,277,flow(p.Q)))
  pipe('M240 211V37H790',V,true,true)
 }
 add(tag('DAQ'),box(792,12,144,64,'#f5effb',V)+label(864,37,tag('DAQ'),V)+label(864,60,fmt(row.t,2)+' min'))
 if(n===26){
  const series=p.route==='Series',b=p.bypass,q=p.Q*(1-b),N=p.N
  title=N===1?'Single stirred tank':series?'Stirred tanks in series':'Stirred tanks in parallel'
  description=(N===1?'The bank contains one tank.':series?'The same stream passes through each tank in turn.':'Each parallel tank receives '+flow(q/N)+'.')+' MX-802 blends the bank outlet with any bypass before AI-802 measures the combined stream.'
  pipe('M261 232H306',B,false)
  pipe('M306 232V76H394',b?B:G,!!b,!b)
  add('FV-802B',valve(413,76,b?B:G)+label(413,59,'FV-802B · '+(b?flow(p.Q*b):'Closed'),b?B:G))
  pipe('M430 76H761V209',b?B:G,!!b,!b)
  if(!series&&N>1){
   const h=(N-1)*36
   pipe(`M306 232H367M367 ${232-h}V${232+h}M663 ${232-h}V${232+h}`,B,false)
   pipe('M663 232H737')
  }
  let lastX=306
  for(let j=0;j<N;j++){
   let x=series?Math.round(313+(j+.5)*410/N):515,y=series?232:232+(j-(N-1)/2)*72,w=series?78:126,k='R-802'+'ABCD'[j]
   pipe(`M${series||N===1?lastX:367} ${y}H${x-w/2-1}`)
   add(k,stir(x,y,w,series?78:48)+label(x,y+16,k,ink,15))
   lastX=x+w/2
   if(!series&&N>1)pipe(`M${lastX} ${y}H663`)
   channels.push(['AI-802'+'ABCD'[j],C(row.ports[j])])
  }
  if(series||N===1)pipe(`M${lastX} 232H737`)
  add('MX-802',disk(761,232,22)+path('M747 218L775 246M747 246L775 218')+label(761,283,'MX-802'))
  pipe('M783 232H934')
  objects+=label(508,403,'Bank '+flow(q)+'   ·   Bypass '+fmt(100*b,0)+'%')
 }else if(n===27){
  title='Five passes through one tube'
  description='Follow the first pass from left to right. The three fixed taps and the movable probe measure A without withdrawing fluid. The orange ring marks the probe position along the tube.'
  pipe('M261 232H301V108H342')
  const segments=['M342 108H720','M720 108Q751 108 751 139T720 170H342','M342 170Q311 170 311 201T342 232H720','M720 232Q751 232 751 263T720 294H342','M342 294Q311 294 311 325T342 356H720']
  add('R-803',`<path d="${segments.join(' ')}" stroke="#ceebe9" fill="none" stroke-width="19"/>`+segments.map(d=>path(d,B,true)).join('')+label(524,72,'R-803 · '+p.L+' m tube  /  '+p.D+' mm bore'))
  pipe('M720 356H790V232H932')
  function pos(percent){let z=percent/20,i=Math.floor(z);if(z===i&&i>0)return [i%2?751:311,77+i*62];return [342+378*(i%2?1-(z-i):z-i),108+i*62]}
  for(let j=0;j<3;j++){
   const pct=25*(j+1),[x,y]=pos(pct),k='AI-803'+'ABC'[j]
   add(k,disk(x,y,6)+label(x,y-17,k+' · '+pct+'%',B,15))
   channels.push([k,C(row.ports[j])])
  }
  let [x,y]=pos(p.position)
  objects+=`<circle cx="${x}" cy="${y}" r="11" fill="none" stroke="#b9480c" stroke-width="4"/>`+label(520,403,'Probe at '+p.position+'% of tube length','#a3380a')
  channels.push(['Probe '+p.position+'%',C(row.ports[4])])
 }else{
  title=closed?'Closed batch during reaction':'Continuous reactor and jacket'
  description=closed?'The pump stops and XV-801 isolates the charge. SV-801 stays closed. The in-situ analyser measures A without draining the batch. The jacket holds the prescribed temperature.':'Feed and product flow continuously. The jacket utility stays separate from the process. It removes heat when the liquid is warmer than the utility and UA is positive.'
  paths=box(386,134,246,196,'#d8f2f1',T)+paths
  if(!closed)pipe('M261 232H406')
  add(tag('R'),stir(509,229,202,148)+label(509,251,tag('R'))+label(509,278,closed?'Fixed charge':'Mixed liquid'))
  const utility=closed||p.UA>0, uc=utility?T:G
  pipe('M295 357H333',uc,utility,!utility)
  add(tag('TV'),valve(352,357,uc)+label(352,394,tag('TV')))
  pipe('M369 357H398V316',uc,utility,!utility)
  pipe('M620 315V357H734',uc,utility,!utility)
  objects+=label(511,390,closed?'Jacket utility':utility?'Utility · '+p.Tc+' K':'UA = 0 · no heat transfer',uc)
  add(tag('TT'),disk(656,112,21,V)+label(656,118,'TT',V)+label(714,117,tag('TT')))
  pipe('M555 155V112H635',V,false,true)
  pipe('M656 91V55H790',V,true,true)
  channels.push([tag('TT'),fmt(row.temp,2)+' K'])
  if(closed){
   pipe('M610 265H695M729 265H767',G,false,true)
   add('SV-801',valve(712,265,G)+label(712,305,'SV-801 · Closed',G))
   pipe('M610 191H845V161',V,false,true)
  }else pipe('M610 232H934')
 }
 if(!closed)pipe('M845 232V161',V,false,true)
 add(tag('AI'),disk(845,139,22,V)+label(845,145,'AI',V)+label(902,145,tag('AI')))
 pipe('M845 117V78',V,true,true)
 channels.push([tag('AI'),C(row.y)])
 const defs=[B,T,V].map(c=>`<marker id="arr${c.slice(1)}" markerWidth="6" markerHeight="6" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="${c}"/></marker>`).join('')
 $('schemeTitle').textContent=title
 $('schemeNote').textContent=description
 $('schemeArt').innerHTML=`<svg viewBox="0 0 960 424" role="img" aria-label="${esc(title+'. '+description)}"><defs>${defs}</defs>${paths}${objects}</svg>`
 $('schemeData').innerHTML=channels.map(([k,v])=>`<div>${k}<strong>${v}</strong></div>`).join('')
 $('schemeStatus').textContent=(replay!==null?'Replay':rows.length?'Sample '+rows.length:'Preview')+' · '+fmt(row.t,2)+' min'
 const keys=units.map(a=>a[0]).join()
 if($('schemePick').dataset.keys!==keys){
  $('schemePick').dataset.keys=keys
  $('schemePick').innerHTML=options(units.map(a=>a[0]+' · '+a[1]))
 }
 const u=units[+$('schemePick').value]||units[0]
 $('schemeDetail').textContent=u[2];$('schemeAsk').textContent=question31(u[0])
 $('schemeArt').querySelector('[data-unit="'+u[0]+'"]')?.classList.add('chosen')
}
$('schemePick').onchange=()=>drawSchematic(current())
$('schemeArt').onpointerdown=e=>{
 const target=e.target.closest('[data-unit]')
 if(!target)return
 $('schemePick').value=equipment(current().p).findIndex(a=>a[0]===target.dataset.unit)
 drawSchematic(current())
}
$('schemeZoom').onclick=()=>{
 const open=$('schemeArt').classList.toggle('wide')
 $('schemeZoom').textContent=open?'Fit diagram':'Enlarge'
 $('schemeZoom').setAttribute('aria-pressed',open)
}
$('schemeRig').onclick=()=>{
 const i=+$('schemePick').value
 pane(0);inspect(i);$('stage').scrollIntoView({block:'center'})
}


function refresh(){
 status()
 const r=current(),a=replay===null?rows:rows.slice(0,replay+1)
 $('time').textContent=fmt(r.t,2);$('reading').textContent=fmt(r.y,4);$('third').textContent=n===28?fmt(r.temp,2):fmt(100*r.x,2)
 $('indexRead').textContent='Sample '+a.length+' · '+(r.mark?'Marked':rows.length?'Simulated':'Preview')
 $('live').innerHTML=history($('recent').checked?a.slice(-60):a)
 $('scrub').max=Math.max(0,rows.length-1);$('scrub').value=Math.max(0,a.length-1)
 $('scrub').disabled=!rows.length;$('play').disabled=!rows.length
 $('modeNote').textContent=blind?'Blind trial · prediction hidden':n===25?'k units · '+['mol/(L min)','min⁻¹','L/(mol min)'][p.order]:n===26?`${p.route} · ${p.N} tanks · ${fmt(p.Q*(1-p.bypass),2)} L/min to bank`:n===27?`Tube ${fmt(CRE.volume(p))} L · ${fmt(CRE.volume(p)/p.Q)} min`:'Positive removal carries heat away'
 if(!active&&view===2)updateRig()
 if(view===2&&(active===0||active===3))bench31(r,a)
 if(active===9)diagnose31(r,a)
 if(active===4)parts31(r)
 if(active===3)drawSchematic(r)
 if(active===4)$('register').innerHTML=grid(['Tag','Equipment','Function'],equipment(r.p))
 if(active===6){
 $('analysis32').innerHTML=compareHead32(a)
 $('analysis').innerHTML=(blind?'':compare(a))+analyse(a)+(!blind?arrhenius31(a):'')
 }
 $('signal32').textContent=blind?'Challenge · model settings concealed':a.length?'Simulated measurements and model predictions · '+a.length+' samples':'Preview · no experimental readings yet. Step captures time zero. Start collects continuously.'
 $('selection32').textContent=blind?'':$('scenario').value==='custom'?'Custom settings':''

 if(active===7){
  let ids=[...new Set(saved.map(r=>r.run))].reverse()
  if($('prior').options.length!==ids.length)$('prior').innerHTML=ids.map((x,i)=>`<option value="${x}">Run ${ids.length-i} · ${new Date(x).toLocaleTimeString()}</option>`).join('')
  $('ledger').innerHTML=`<p>${saved.length} saved readings · ${ids.length} runs. Showing the latest 40, newest first.</p>`+grid(['Run','min','A · mol/L','K','Local AI · mol/L','Flag'],saved.slice(-40).reverse().map(x=>[ids.length-ids.indexOf(x.run),fmt(x.t,2),fmt(x.y,4),fmt(x.temp,2),x.ports.map(v=>fmt(v)).join(' / '),x.mark?'★':'']))
 }
 if(active===8){$('summary').innerHTML=summary();$('findings32').innerHTML=findings32()}
}
function summary(){
 if(blind)return '<p>Reveal the trial settings in Experiments before exporting.</p>'
 const data=saved.filter(z=>z.run===runId)
 return !data.length?'<p>Record a reading in this run first.</p>':`<p>${tag} · ${data.length} recorded · ${data.filter(x=>x.mark).length} marked · last A ${fmt(data.at(-1).y,5)} mol/L at ${fmt(data.at(-1).t)} min.</p>`+history(data)+analyse(data)+compare(data)+arrhenius31(data)+`<h3>Final settings</h3><ul>${names.map(k=>'<li>'+esc(fields[k][0])+' · '+esc(data.at(-1).p[k])+'</li>').join('')}${n===26?'<li>Routing · '+esc(data.at(-1).p.route)+'</li>':''}</ul>`
}
function download(name,s,mime='text/csv'){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:mime}));a.download=tag+'_'+name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
function csv(data){
 const portNames=n===26?['A','B','C','D']:n===27?['25pct','50pct','75pct','exit','probe']:[]
 const fields=['time_min','A_mol_L','run','temp_K','apparent_X','true_A','reference_A','marked','segment','seed',...portNames.map(x=>'AI_'+x),...names,...(n===26?['route']:[])]
 const lines=data.map(r=>[r.t,r.y,r.run,r.temp,r.x,r.hiddenTrial?'':r.trueC,r.hiddenTrial?'':r.theory,+r.mark,r.rev,r.seed,...portNames.map((_,i)=>r.ports[i]??''),...names.map(k=>r.hiddenTrial&&['k','E','order','bias','disp','dead','heat'].includes(k)?'':r.p[k]),...(n===26?[r.p.route]:[])])
 return [fields,...lines].map(v=>v.join(',')).join('\r\n')
}
function endReplay(){clearInterval(playTimer);replay=null;playTimer=null}
function pane(i){
 const bench=i===0||i===3
 if(bench)lastBench=i
 $('scheme31').hidden=i!==3;$('rigSlot').hidden=i===3
 $('back31').hidden=bench;$('config31').hidden=!bench
 $('desk').querySelector('.inspect:not(.scheme .inspect)').hidden=i===3
 if(view===2&&location.hash&&window.history?.replaceState){
  const h=['simulation','pfd','pid','schematic','equipment','experiments','analysis','notebook','report','verification'][i]
  if(location.hash!=='#'+h)window.history.replaceState(null,'','#'+h)
 }
 $(bench?"rigRun":"otherRun").append(document.querySelector(".logger"))
 active=i;document.querySelectorAll('[data-pane]').forEach((b,j)=>{b.classList.toggle('active',i===j);b.setAttribute('aria-pressed',String(i===j))})
 document.querySelectorAll('[data-screen]').forEach((e,j)=>e.hidden=j!==(bench?0:i))
 if(i===0&&!rig)mount()
 if(i===0&&rig)updateRig()
 refresh()
}
function route(){
 let id=location.hash.slice(1),i=navigation.indexOf(id)
 const subpage=['simulation','pfd','pid','schematic','equipment','experiments','analysis','notebook','report','verification'].indexOf(id);if(subpage>=0)i=2
 view=Math.max(i,0)
 document.querySelectorAll('.tabs a').forEach((a,j)=>a.classList.toggle('active',j===view))
 document.querySelectorAll('[data-section]').forEach((e,j)=>e.hidden=j!==view)
 if(view===2)pane(subpage<0?0:subpage)
 $('paging').innerHTML=`<a href="../cre.html">CRE course</a>${view<6?'<a class="btn" href="#'+navigation[view+1]+'">'+document.querySelectorAll('.tabs a')[view+1].textContent+' →</a>':''}`
 if(location.hash)document.querySelector('.tabs').scrollIntoView({block:'start'})
}
$('subtabs').innerHTML=buttons(panes.map((v,i)=>[i,v]),'pane')
$('tools').innerHTML=buttons([['reset','Fit rig'],['front','Front'],['top','Top'],['left','Rotate left'],['right','Rotate right'],['less','−'],['more','+'],['pan','Pan'],['tags','Tags'],['structure','Frame'],['light','Night'],['cut','Cutaway'],['explode','Explode'],['expand','Expand']],'cam')
document.querySelectorAll('[data-pane]').forEach(b=>b.onclick=()=>pane(+b.dataset.pane))
document.querySelectorAll('[data-cam]').forEach(b=>b.onclick=()=>{
 const k=b.dataset.cam
 if(k==='expand'){const open=$('desk').classList.toggle('expanded');b.setAttribute('aria-pressed',open);b.textContent=open?'Collapse':'Expand';return}
 let flags=rig.action(k)
 for(let name in flags)document.querySelector('[data-cam="'+name+'"]')?.setAttribute('aria-pressed',flags[name])
})
document.querySelector('[data-cam=less]').setAttribute('aria-label','Zoom out')
document.querySelector('[data-cam=more]').setAttribute('aria-label','Zoom in')
$('pick').onchange=e=>inspect(+e.target.value)
$('scenario').innerHTML=options(presets.map(x=>x[0]))+'<option value="custom" disabled>Custom settings</option>'
function loadProfile(obj){
 if(rig){rig.destroy();rig=null}
 p={...make(),...obj};controls();reset(true);if(!active)mount()
}
$('scenario').onchange=()=>{blind=false;if($('mode').value==='Challenge')$('mode').value='Independent';loadProfile(presets[+$('scenario').value][1])}
$('run').onclick=()=>running?pause():start()
$('step').onclick=tick
$('reset').onclick=()=>reset()
$('autoRecord').onchange=e=>{auto=e.target.checked;status()}
$('interval').onchange=clock
$('recent').onchange=refresh
for(const id of ['entire','tail'])$(id).onclick=()=>{
 $('recent').checked=id==='tail'
 for(const key of ['entire','tail'])$(key).setAttribute('aria-pressed',String(id===key))
 refresh()
}
$('goEquipment').onclick=()=>pane(4)
$('defaults').onclick=()=>{$('scenario').value='0';$('scenario').onchange()}
const tasks=creTasks[n],configs=[
 [['Zero order',{order:0}],['First order',{order:1}],['Second order',{order:2}]],
 [['Series',{route:'Series'}],['Parallel',{route:'Parallel'}],['No bypass',{bypass:0}],['20% bypass',{bypass:.2}]],
 [['Ideal PFR',{disp:0}],['Dispersed PFR',{disp:.01}],['Strong dispersion',{disp:.8}]],
 [['Reference',{}],['Cold start',presets[1][1]],['Hot start',presets[2][1]],['More cooling',presets[3][1]]]
][n-25]
let taskIndex=0
const prompts=[
 ['Investigator and date','Include your initials and the run date.'],
 ['Prediction','What should change, in which direction and why?'],
 ['Apparatus and method','Identify tags, fixed controls, time step, seed and comparison runs.'],
 ['Operating limits','Document assumptions, holds and deviations from your plan.'],
 ['Evidence and uncertainty','Cite readings with units, replicates and the main source of uncertainty.'],
 ['Model comparison',['Compare fitted orders and rate constants at two temperatures.','Close the balance at the outlet mixer and compare the individual tank readings.','Compare local readings with the ideal and dispersed profiles.','Check both balances and explain the observed thermal branch.'][n-25]],
 ['Decision and follow-up','Give your recommendation, one alternative explanation and a test that could overturn it.']
]
function report31(){
 return prompts.map(([title],i)=>`<h2>${title}</h2><pre>${esc(reportDraft[i]||'No entry')}</pre>`).join('')
}
const progressKey='cre32-guide-'+n
let log32={},local32=true,opened32=-1
try{const v=JSON.parse(localStorage.getItem(progressKey)||'{}');if(v&&typeof v==='object'&&!Array.isArray(v))log32=v}catch{local32=false}
const legacyDraft=reportDraft
let draftSlot=''
function switchDraft(){
 const slot=guided()?'task'+taskIndex:'free'
 if(draftSlot===slot)return
 draftSlot=slot
 reportDraft=Array.isArray(log32[slot])?log32[slot]:slot==='free'?legacyDraft.slice():[]
 $('reportFields').querySelectorAll('textarea').forEach((el,i)=>el.value=reportDraft[i]||'')
}
function entry32(){
 const t=tasks[taskIndex],a=log32[taskIndex]
 if(!a||!Array.isArray(a.ticks)||a.ticks.length!==t.steps.length||typeof a.note!=='string')log32[taskIndex]={ticks:t.steps.map(()=>false),note:'',done:false}
 return log32[taskIndex]
}
function save32(){
 try{localStorage.setItem(progressKey,JSON.stringify(log32))}catch{local32=false}
 state32()
}
const guided=()=>$('mode').value==='Guided'&&!blind
function state32(){
 if(!$('goal32'))return
 const t=tasks[taskIndex],a=entry32(),dt=+$('stepSize').value,here=state.t
 const ok=Object.entries({...make(),...presets[t.preset][1]}).every(([k,v])=>p[k]===v)&&dt===t.dt
 const count=tasks.filter((_,i)=>log32[i]?.done).length
 const str=(id,s)=>{if($(id).textContent!==s)$(id).textContent=s}
 str('setup32',ok?'Starting conditions matched':'Settings changed')
 $('setup32').classList.toggle('changed32',!ok)
 str('total32',count+' of 12 complete')
 str('advance','Advance '+(40*dt)+' min')
 $('advance').disabled=replay!==null
 $('goal32').hidden=!guided()
 $('goal32').disabled=here>=t.target-1e-8||replay!==null
 str('goal32',here>=t.target-1e-8?'Target reached':'Run to target · '+t.target+' min')
 $('track32').value=Math.min(here,t.target);$('track32').max=t.target
 str('time32',here.toFixed(2)+' / '+t.target+' min')
 $('trackWrap32').hidden=!guided()
 $('pair32').hidden=n!==28||!guided()||taskIndex!==10
 $('baseline32').disabled=blind||!rows.length||replay!==null
 $('compareRuns32').disabled=blind||!(refRows.length||imported.length)||!rows.length
 $('clear32').hidden=blind||!(refRows.length||imported.length)
 const sample=refRows.at(-1)
 str('ref32',blind?'':imported.length?'External comparison · '+imported.length+' points':sample?'Baseline · '+refRows.length+' readings · '+fmt(sample.t,2)+' min · '+(n===28?sample.p.startT+' K start':sample.p.T+' K'):'No baseline selected')
 str('disk32','Run '+(new Set(saved.map(x=>x.run)).size+(saved.some(x=>x.run===runId)?0:1))+' · '+(storageOK&&local32?'Browser storage':'Storage limited · export before leaving'))
 for(let b of document.querySelectorAll('[data-task]'))b.textContent=log32[+b.dataset.task]?.done?'✓ Revisit':+b.dataset.task===taskIndex?'Restart task':'Load task'
 const check=a.ticks.filter(Boolean).length
 str('progress32',check+' / '+t.steps.length+' steps'+(a.done?' · Complete':''))
 $('finish32').disabled=a.done||!a.note.trim()||check!==t.steps.length||here<t.target-1e-8||replay!==null
 str('finish32',a.done?'Completed':'Finish investigation')
 str('need32',a.done?'Saved with your findings.':check<t.steps.length?'Check each step as you complete it.':!a.note.trim()?'Enter your findings.':here<t.target-1e-8?'Reach '+t.target+' model min to finish.':replay!==null?'Return to Latest.':'Ready to finish.')
 $('answer32').hidden=!a.done&&(here<t.target-1e-8||!a.note.trim())
}
function detail31(t){return '<p>'+esc(t.objective)+'</p><small>'+esc(presets[t.preset][0])+' · '+t.dt+' min per step · target '+t.target+' min · about '+t.minutes+' min of work</small>'}
function showTask(){
 switchDraft()
 const t=tasks[taskIndex],a=entry32()
 $('guided31').hidden=!guided()
 if(opened32!==taskIndex){
  opened32=taskIndex
  $('guided31').innerHTML=`<div class="gline"><strong id="guideTitle"></strong><button id="allTasks">All investigations</button></div>
  <div id="objective32"></div><div class="gline gmeta"><b id="setup32"></b><span id="recipe32"></span><button id="loadTask">Restore setup</button></div>
  <div id="step32"></div>
  <details id="worksheet32"><summary>Procedure &amp; findings · <span id="progress32"></span></summary>
  <div id="steps32"></div><label for="evidence32">${esc(t.evidence)}</label><textarea id="evidence32" rows="2" placeholder="Include a reading, units and your interpretation."></textarea>
  <div class="gline"><button id="finish32">Finish investigation</button><small id="need32"></small></div>
  <details id="answer32" hidden><summary>Check your prediction</summary><p>${esc(t.expect)}</p><p>${esc(t.why)}</p></details></details>
  <div class="gline gfoot"><button id="prevTask">← Previous</button><span id="total32"></span><button id="nextTask">Next investigation →</button></div>
  <div id="switch32" hidden role="alert"></div>`
  $('guideTitle').textContent=(taskIndex+1)+' / 12 · '+t.title
  $('objective32').textContent=t.objective
  $('recipe32').textContent=presets[t.preset][0]+' · '+t.dt+' min/step · target '+t.target+' min · ~'+t.minutes+' min work'
  $('loadTask').onclick=()=>choose31(taskIndex)
  $('prevTask').disabled=!taskIndex;$('nextTask').disabled=taskIndex===tasks.length-1
  $('prevTask').onclick=()=>choose31(taskIndex-1)
  $('nextTask').onclick=()=>choose31(taskIndex+1)
  $('allTasks').onclick=()=>{pane(5);$('taskList').scrollIntoView({block:'start'})}
  $('evidence32').value=a.note
  $('evidence32').oninput=e=>{a.note=e.target.value;if(active===8)$('findings32').innerHTML=findings32();if(!a.note.trim())a.done=false;save32()}
  $('finish32').onclick=()=>{a.done=true;save32();$('answer32').open=true;drawSteps()}
  function drawSteps(){
   const j=a.ticks.findIndex(x=>!x)
   $('step32').innerHTML=j<0?'<button id="open32">Review findings</button> '+(a.done?'Investigation complete.':'Record your evidence below.'):`<button id="tick32">Step ${j+1} done</button><b>Step ${j+1} of ${t.steps.length}</b> · ${esc(t.steps[j])}<small>Observe · ${esc(t.observe[j])}</small>`
   $('steps32').innerHTML=t.steps.map((s,i)=>`<label><input type="checkbox" ${a.ticks[i]?'checked':''}><span>${i+1}. ${esc(s)}<small>${esc(t.observe[i])}</small></span></label>`).join('')
   function toggle(i,v){a.ticks[i]=v;a.done=false;drawSteps();save32();if(a.ticks.every(Boolean))$('worksheet32').open=true}
   if($('tick32'))$('tick32').onclick=()=>toggle(j,true)
   if($('open32'))$('open32').onclick=()=>$('worksheet32').open=true
   $('steps32').querySelectorAll('input').forEach((b,i)=>b.onchange=()=>toggle(i,b.checked))
  }
  drawSteps()
 }
 state32()


 $('solo31').hidden=!$('guided31').hidden
 $('solo31').innerHTML=blind?'<h3>Challenge</h3><p>Predict the hidden '+['order and rate constant','inactive volume fraction','axial dispersion coefficient','heat release'][n-25]+'. Record your reasoning before revealing. Unrevealed runs omit hidden fields from later CSV exports.</p><button id="answer31">Reveal settings</button>':'<h3>Independent investigation</h3><p>State a hypothesis, choose a response and define an acceptance limit. Repeat with three seeds. Pin a run in Notebook to compare it in Analysis.</p><button id="matrix31">Plan a two-factor test</button>'
 if($('answer31'))$('answer31').onclick=()=>$('reveal').click()
 if($('matrix31'))$('matrix31').onclick=()=>pane(5)
}
function choose31(i,confirmed=false){
 if(!confirmed&&rows.length){
  pause()
  $('guided31').hidden=false
  const box=$('switch32')
  box.hidden=false
  box.innerHTML='<strong>Load '+esc(tasks[i].title)+'?</strong> This pauses the experiment and clears the live trace. '+(storageOK?'Saved Notebook readings stay available.':'Storage is limited. Export your data before leaving.')+'<div class="gline"><button id="yes32">Load setup</button><button id="csv32">Export live CSV</button><button id="no32">Keep current run</button></div>'
  $('yes32').onclick=()=>choose31(i,true)
  $('csv32').disabled=blind
  $('csv32').onclick=()=>$('liveCSV').click()
  $('no32').onclick=()=>{box.hidden=true;showTask()}
  box.scrollIntoView({block:'center'});$('yes32').focus({preventScroll:true})
  return
 }
 if($('switch32'))$('switch32').hidden=true
 const t=tasks[i]
 if(taskIndex!==i){refRows=[];imported=[];$('importStatus').textContent=''}
 taskIndex=i;pause();blind=false;$('mode').value='Guided';$('stepSize').value=String(t.dt)
 $('scenario').value=String(t.preset)
 loadProfile(presets[t.preset][1]);pane(lastBench);showTask()
 $('guided31').scrollIntoView({block:'start'})
}
function fast32(target){
 pause();endReplay()
 const dt=+$('stepSize').value
 try{
  if(!rows.length)push()
  for(let i=0;i<5000&&target-state.t>1e-8;i++){
   state=CRE.advance(n,p,state,Math.min(dt,target-state.t))
   last=datum();rows.push(last);if(auto)saved.push(last)
  }
  configPending=false
 }catch(e){warning(e.message)}
 if(auto)persist();refresh()
}
function baseline32(){
 if(blind||!rows.length)return
 imported=[];refRows=rows.slice();$('importStatus').textContent=refRows.length+' baseline samples. Open Analysis to compare.'
 refresh()
}
function setup32(){
 $('config31').before($('guided31'))
 const more=document.createElement('details')
 more.id='camera32';more.innerHTML='<summary>More views</summary><div class="gline"></div>'
 for(const k of ['pan','tags','structure','light','cut','explode'])more.lastChild.append(document.querySelector('[data-cam="'+k+'"]'))
 $('tools').append(more)
 $('advance').insertAdjacentHTML('afterend','<button id="goal32">Run to target</button>')
 $('counts').insertAdjacentHTML('afterend','<span id="disk32"></span>')
 $('warn').insertAdjacentHTML('beforebegin','<div id="trackWrap32"><progress id="track32" aria-label="Time to target"></progress><span id="time32"></span></div><div class="gline" id="compareBar32"><button id="baseline32">Save baseline</button><button id="compareRuns32">Compare runs</button><button id="pair32" hidden>Compare hot and cold</button><button id="clear32" hidden>Clear baseline</button><small id="ref32"></small></div>')
 $('goal32').onclick=()=>fast32(tasks[taskIndex].target)
 $('baseline32').onclick=baseline32
 $('compareRuns32').onclick=()=>{pane(6);$('compareHead32')?.scrollIntoView({block:'start'})}
 $('clear32').onclick=()=>{refRows=[];imported=[];$('importStatus').textContent='';refresh()}
 $('pair32').onclick=()=>{
  if(!confirm('Replace the live trace and baseline with two 120 min simulations? Saved Notebook runs remain available.'))return
  pause();$('stepSize').value='1'
  for(const id of [2,1]){$('scenario').value=String(id);loadProfile(presets[id][1]);fast32(120);if(id===2)baseline32()}
  $('compareRuns32').click()
 }
 $('stepSize').onchange=state32
 $('analysis').insertAdjacentHTML('beforebegin','<div id="analysis32"></div>')
 $('reportFields').insertAdjacentHTML('beforebegin','<div id="findings32"></div>')
 $('compare31').insertAdjacentHTML('beforebegin','<div id="signal32" class="info"></div>')
 $('analysis').insertAdjacentHTML('afterend','<button id="report32">Continue to Report →</button>')
 $('report32').onclick=()=>{pane(8);$('findings32').scrollIntoView()}
 $('choices31').insertAdjacentHTML('afterend','<span id="selection32" class="info"></span>')
 if(n===26)$('choices31').children[3].insertAdjacentHTML('beforebegin','<b>Bypass</b>')
}
function findings32(){
 if(!guided())return ''
 const a=entry32(),t=tasks[taskIndex]
 return '<h3>'+esc(t.title)+'</h3><p>'+esc(t.evidence)+'</p><p>'+esc(a.note||'Add your observation under Procedure & findings.')+'</p>'
}
function compareHead32(a){
 const ref=imported.length?imported:refRows
 if(blind||!ref.length)return ''
 const tail=ref.at(-1),v=a.at(-1)
 return '<h3 id="compareHead32">Run comparison</h3>'+grid(['Trace','Time · min','A · mol/L','Liquid · K'],[[imported.length?'Imported':'Baseline',fmt(tail.t,2),fmt(tail.y,5),n===28&&Number.isFinite(tail.temp)?fmt(tail.temp,2):'—'],['Current',v?fmt(v.t,2):'—',v?fmt(v.y,5):'—',n===28&&v?fmt(v.temp,2):'—']])+(v&&Math.abs(tail.t-v.t)>1e-6?'<p>End times differ. Compare at the same model time.</p>':'')
}


function question31(k){
 const q={TK:'Which concentration sets the conversion basis?',P:n===25?'Why stop the pump before the batch starts?':'What happens to residence time if the flow doubles?',XV:'Does a closed inlet also prevent sample loss?',SV:'How would repeated withdrawals affect inventory?',FT:'Does this transmitter read total flow or one branch?',FV:'Where does diverted A rejoin the process?',MX:'Which flow weights belong in the outlet balance?',AI:'How would a positive offset affect apparent conversion?',TV:'When can the utility supply heat to the liquid?',TT:'How could a slow thermometer change the apparent peak?',DAQ:'What information would a longer sampling interval lose?',R:['Which assumption makes the sample representative?','Which stream feeds this tank in the selected arrangement?','What sets the delay between adjacent taps?','Which heat terms compete as the reactor warms?'][n-25]}
 return q[k.split('-')[0]]||'Which balance uses this measurement?'
}
function parts31(r){
 const items=equipment(r.p),key=JSON.stringify(items)
 if($('partList').dataset.key===key)return
 $('partList').dataset.key=key
 $('partList').innerHTML=items.map(([k,title,desc],j)=>`<article><button data-find="${j}">${k}</button><div><h4>${title}</h4><p>${esc(desc)}</p><p class="prompt31">${question31(k)}</p></div></article>`).join('')
 $('partList').querySelectorAll('button').forEach(b=>b.onclick=()=>{pane(0);inspect(+b.dataset.find);$('stage').scrollIntoView({block:'center'})})
}
function arrhenius31(a){
 if(n!==25)return ''
 const fitK=data=>{
  if(data.length<4||data.some(v=>v.rev!==0||v.p.order!==1))return null
  const pts=data.filter(v=>v.y>v.p.bias).map(v=>[v.t,-Math.log(v.y-v.p.bias)])
  if(pts.length<4)return null
  const t=pts.reduce((s,v)=>s+v[0],0)/pts.length
  return pts.reduce((s,v)=>s+(v[0]-t)*v[1],0)/pts.reduce((s,v)=>s+(v[0]-t)**2,0)
 }
 const a1=fitK(refRows),a2=fitK(a),T1=refRows[0]?.p.T,T2=a[0]?.p.T
 return '<h3>Two-temperature Arrhenius estimate</h3>'+(!(a1>0&&a2>0&&T1!==T2)||imported.length?'<p>Pin a first-order run in Notebook. Repeat at a different temperature. Use at least four positive corrected readings in each run. Keep settings fixed during each run.</p>':`<p>Pinned at ${T1} K · ${fmt(a1,5)} min⁻¹ &nbsp; Current at ${T2} K · ${fmt(a2,5)} min⁻¹</p><div class="solution">Apparent activation energy · ${fmt(.008314*Math.log(a2/a1)/(1/T1-1/T2),2)} kJ/mol</div><p>Use the same chemistry and analyser settings. Small temperature differences amplify slope errors. Verify with a third temperature.</p>`)
}

function bench31(r,a){
 const q=r.p
 $('choices31').hidden=blind
 $('choices31').querySelectorAll('button').forEach((b,i)=>{
  const selected=n===28?$('scenario').value===String(i):Object.entries(configs[i][1]).every(([k,v])=>p[k]===v)
  b.setAttribute('aria-pressed',String(selected))
  b.disabled=replay!==null
 })
 $('context31').textContent=blind?'Challenge · predictions hidden. Record a prediction before revealing.':[
 'Order buttons start a fresh batch with the preset rate constant. Change k in Experiment controls for a custom comparison.',
 'Changing routing starts a new run. The bypass rejoins at MX-802. Set tank count in Experiment controls.',
 'Select a model or adjust dispersion. Move the probe to measure A along the five passes.',
 'Thermal presets start a fresh run. Adjust the jacket utility during a run to apply a disturbance.'][n-25]
 if(blind){$('compare31').innerHTML='';return}
 let h='',note=''
 if(n===25){
  const data=Array.from({length:81},(_,i)=>{let t=Math.max(10,r.t)*i/80;return {t,a:CRE.batch({...q,order:0},t),b:CRE.batch({...q,order:1},t),c:CRE.batch({...q,order:2},t)}})
  const pts=r.rev?[]:sample(a).map(v=>({t:v.t,y:v.y}))
  h=plot('Batch concentration · mol/L',data.concat(pts).sort((a,b)=>a.t-b.t),[['a','Zero'],['b','First'],['c','Second','dash'],['y','Reading','dot']])
  note='Constant settings, same numerical k in order-specific units. '+(r.rev?'After a change use Live history for the integrated schedule.':'Use Analysis to compare fits and estimate activation energy.')
 }else if(n===26){
  let tau=q.V/q.Q,k=CRE.rate(q),mixed=1/(1+k*tau),plug=Math.exp(-k*tau)
  const points=Array.from({length:4},(_,j)=>({i:j+1,series:100*(1-(1+k*tau/(j+1))**(-j-1)),cstr:100*(1-mixed),ideal:100*(1-plug)}))
  points[q.N-1].bank=100*CRE.bank(q).x
  if(a.length)points[q.N-1].obs=100*r.x
  h=plot('Outlet conversion · %',points,[['ideal','PFR limit','dash'],['series','Equal series'],['cstr','Single CSTR'],['bank','Configured steady','dot'],['obs','Reading','dot']],'Number of tanks','i')
  h+=stages32(q,r,a)
  note='Ideal references use the full volume and no bypass. The configured point includes routing and inactive volume. Wait for the outlet to settle.'
 }else if(n===27){
  const points=Array.from({length:101},(_,i)=>({z:i,ideal:CRE.profile({...q,disp:0},i/100),model:CRE.profile(q,i/100),live:a.length?(i===0?q.C:(r.snapshot?.cells?.[Math.round(i*1.6)-1]??q.C)):undefined}))
  if(a.length){[25,50,75,100].forEach((z,i)=>points[z].meas=r.ports[i]);points[q.position].probe=r.ports[4]}
  h=plot('Axial profile · mol/L',points,[['ideal','Ideal PFR'],['model','Configured steady','dash'],['live','Current model'],['meas','Fixed taps','dot'],['probe','Probe','dot']],'Tube length (%)','z')
  note='Orange ring · probe at '+q.position+'% of length'+(a.length?' · '+fmt(r.ports[4],4)+' mol/L':' · awaiting sample')+'. The profile updates with each reading. The first point of the live profile is the feed. At zero dispersion the steady curves coincide. The finite grid adds numerical spreading.'
 }else{
  h=thermal32(q,r,a.length)
  note='Intersections are steady states. Current generation uses the changing inventory. Open Analysis for the Jacobian test. Extreme combinations can stop the model outside 270–420 K.'
 }
 $('compare31').innerHTML='<h3>'+(a.length?'Model and observations':'Model prediction')+'</h3>'+h+'<p class="info">'+note+'</p>'
}
function verify31(){
 let q=CRE.defaults(n),tests=[]
 const check=(name,x,y,tol=1e-7)=>tests.push([name,fmt(x,6),fmt(y,6),Math.abs(x-y)<=tol?'Pass':'Review'])
 if(n===25){
  check('Zero order at depletion · mol/L',CRE.batch({...q,order:0},10),0)
  check('Second order at 10 min · mol/L',CRE.batch({...q,order:2},10),.5)
  check('First-order half-life · mol/L',CRE.batch(q,Math.log(2)/.1),.5)
 }else if(n===26){
  check('Single tank · mol/L',CRE.bank({...q,N:1}).c,.5)
  check('Parallel pair · mol/L',CRE.bank({...q,N:2,route:'Parallel'}).c,.5)
  check('20% bypass · mol/L',CRE.bank({...q,bypass:.2}).c,.2+.8/(1+1.25/3)**3)
 }else if(n===27){
  check('Tube volume · L',CRE.volume(q),4*Math.PI)
  check('Ideal exit · mol/L',CRE.profile({...q,disp:0},1),Math.exp(-.4*Math.PI))
  check('Ideal midpoint · mol/L',CRE.profile({...q,disp:0},.5),Math.exp(-.2*Math.PI))
 }else{
  const trial={...q,...presets[1][1]}
  check('Steady states · cold preset',CRE.steady(trial).length,3)
  check('Cold start after 120 min · K',CRE.predict(n,trial,120).temp,296.892,.002)
  check('Hot start after 120 min · K',CRE.predict(n,{...trial,startT:330},120).temp,345.666,.002)
 }
 $('tests31').innerHTML='<h3>Reference checks</h3>'+grid(['Test','Computed','Expected','Status'],tests)+'<p class="info">Checks use fixed, noise-free test cases. Absolute tolerance is 10⁻⁷ except for rounded thermal endpoints (0.002 K).</p>'
}
function diagnose31(r,a){
 let d=a.filter(x=>x.rev===r.rev)
 const drift=d.length>=5?Math.abs(d.at(-1).y-d.at(-5).y):null
 $('readiness').innerHTML='<h3>Current run</h3>'+grid(['Check','Observation'],[
 ['Time sequence',a.length<2?'Collect two readings':a.every((v,i)=>!i||v.t>a[i-1].t)?'Increasing':'Review sample times'],
 ['Saved in this run',saved.filter(v=>v.run===runId).length+' readings · '+(storageOK?'Local storage':'Memory only')],
 ['Current settings',d.length+' readings · '+(configPending?'Change pending':'Applied')],
 ['Absolute change over five readings',drift===null?'Collect five readings':fmt(drift,5)+' mol/L'],
 ['Instrument range',d.some(v=>v.y<0||v.y>v.p.C)?'Check bias, noise or a feed change':d.length?'Within 0 to feed concentration':'No readings yet']
 ])+'<p>Compare the change with analyser noise. A small change alone cannot establish steady state. Validate a second interval independently.</p>'
}
function init31(){
 $('schemeSlot').append($('scheme31'))
 $('backBench').onclick=()=>pane(lastBench)
 $('choices31').innerHTML='<b>'+['Reaction order','Bank routing','Axial mixing','Thermal test'][n-25]+'</b>'+buttons(configs.map(([title],i)=>[i,title]),'setup')
 $('choices31').querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{
  if(n===28){$('scenario').value=String(i);$('scenario').onchange();return}
  const [k,v]=Object.entries(configs[i][1])[0]
  if(n===25&&p.order!==v)p.k=v===0 ? presets[1][1].k : make().k
  adjust(k,v,n===26&&i===2?5:undefined);controls();refresh()
 })
 $('taskList').innerHTML=tasks.map((t,i)=>`<article><div class="row"><h4>${i+1} · ${esc(t.title)}</h4><button data-task="${i}">Load task</button></div>${detail31(t)}</article>`).join('')
 $('taskList').querySelectorAll('button').forEach((b,i)=>b.onclick=()=>choose31(i))
 setup32()
 $('mode').onchange=()=>{
  if($('mode').value==='Challenge'){pause();$('blind').click()}
  else if(blind){const mode=$('mode').value;$('reveal').click();$('mode').value=mode}
  showTask();refresh()
 }
 $('reportFields').innerHTML=prompts.map(([name,h],i)=>`<label>${name}<textarea rows="3" placeholder="${esc(h)}">${esc(reportDraft[i]||'')}</textarea></label>`).join('')
 $('reportFields').querySelectorAll('textarea').forEach((el,i)=>el.oninput=()=>{reportDraft[i]=el.value;log32[draftSlot]=reportDraft;save32()})
 showTask()
}


$('mark').onclick=()=>{
 if(!last)push(true)
 else{last.mark=true;if(!saved.includes(last))saved.push(last);persist()}
 refresh()
}
$('advance').onclick=()=>fast32(state.t+40*(+$('stepSize').value))
$('scrub').oninput=e=>{pause();endReplay();replay=+e.target.value;refresh()}
$('play').onclick=()=>{pause();endReplay();replay=0;refresh();playTimer=setInterval(()=>{if(replay>=rows.length-1){clearInterval(playTimer);return}replay++;refresh()},130)}
$('resume').onclick=()=>{endReplay();refresh()}
$('notes').oninput=persist
$('pin').onclick=()=>{
 imported=[];refRows=saved.filter(r=>r.run===Number($('prior').value));$('importStatus').textContent=refRows.length+' pinned samples. Open Analysis to compare.';state32()
}
$('oneCSV').onclick=()=>{let a=saved.filter(r=>r.run===+$('prior').value);if(a.length)download('selected.csv',csv(a));else warning('Select a saved run first.')}
$('export').onclick=()=>{if(saved.length)download('notebook.csv',csv(saved));else warning('No saved rows yet.')}
$('liveCSV').onclick=()=>{if(rows.length)download('live.csv',csv(rows));else warning('No live rows yet.')}
$('file').onchange=async e=>{
 try{
  let f=e.target.files[0];if(!f||f.size>2000000)throw Error()
  const a=(await f.text()).trim().split(/\r?\n/);if(a.shift().split(',').slice(0,2).map(v=>v.trim()).join(',')!=='time_min,A_mol_L')throw Error()
  let parsed=a.map(x=>{let [t,y]=x.split(',');if(!t?.trim()||!y?.trim())throw Error();return {t:+t,y:+y}})
  if(!parsed.length||parsed.some((r,i)=>!Number.isFinite(r.t)||!Number.isFinite(r.y)||r.t<0||i&&r.t<=parsed[i-1].t))throw Error()
  imported=parsed;$('importStatus').textContent=parsed.length+' external points. Open Analysis to compare.';state32()
 }catch{imported=[];$('importStatus').textContent='Use a single run with strictly increasing time and finite values, up to 2 MB.'}
}
$('saveReport').onclick=()=>{
 if(!saved.some(r=>r.run===runId)){warning('Record data for this run before exporting.');return}
 download('report.html','<!doctype html><meta charset="utf-8"><title>'+tag+' report</title><style>body{max-width:840px;margin:3em auto;font:17px/1.55 sans-serif;color:#153451}svg{display:block;max-width:590px;width:100%}td,th{padding:6px;border:1px solid #abc}p,pre{overflow-wrap:anywhere;white-space:pre-wrap}</style><h1>'+esc(document.title)+'</h1><p>Virtual observations · constant density A → B · simulated data</p>'+findings32()+report31()+summary()+'<h2>Observations</h2><pre>'+esc($('notes').value)+'</pre>','text/html')
}
$('blind').onclick=()=>{
 blind=true;$('mode').value='Challenge';$('scenario').value='custom'
 let r=Math.random(),v=n===25?{order:Math.floor(r*3),k:.03+.005*Math.floor(Math.random()*20)}:n===26?{dead:Math.round(40*r)/100}:n===27?{disp:Math.round(100*r)/100}:{heat:40+5*Math.floor(24*r)}
 loadProfile(v);pane(0)
}
$('reveal').onclick=()=>{for(const r of rows)r.hiddenTrial=false;persist();blind=false;$('mode').value='Independent';controls();pane(lastBench)}
$('instructor').onclick=()=>{blind=true;$('mode').value='Challenge';controls();reset(true);pane(0)}
$('seed').onchange=e=>{if(!e.target.value||!e.target.validity.valid)e.target.value=301;committedSeed=+e.target.value;reset(true)}
$('grade').onclick=()=>{
 let score=0;document.querySelectorAll('[data-correct]').forEach(q=>{
  const hit=q.querySelector('input:checked')?.value===q.dataset.correct
  score+=+hit;const ans=q.querySelector('aside');ans.hidden=false;ans.firstChild.textContent=hit?'Correct. ':'Review. '
 })
 $('gradeResult').textContent=score+' / 6 correct'
 try{localStorage.setItem('cre-score-'+n,String(score))}catch{}
}
document.querySelectorAll('[data-zoom]').forEach(el=>el.onclick=()=>{$('drawing').src=el.querySelector('img').src;$('drawing').alt=el.querySelector('img').alt;$('zoomDialog').showModal()})
$('closeZoom').onclick=()=>$('zoomDialog').close()
$('zoomIn').onclick=()=>$('drawing').classList.toggle('wide')
window.addEventListener('hashchange',route)
window.addEventListener('pagehide',e=>{if(!e.persisted){clearInterval(timer);endReplay();rig?.destroy()}})

const designs=[['T',[295,310],'C',[.5,1.5]],['N',[1,4],'Q',[.75,1.5]],['disp',[0,.8],'Q',[.75,1.5]],['UA',[1,5],'Tc',[290,300]]][n-25]
function showPlan(){
 const [k,levels,j,other]=designs
 const trials=levels.flatMap(a=>other.map(b=>({[k]:a,[j]:b})))
 $('design').innerHTML=`<h3>Two-factor design</h3><p>Each button starts a fresh case from reference settings. Repeat with independent seeds. Compare the mean high-level response with the mean low-level response. Does one effect depend on the other factor?</p><div class="tools">${trials.map((v,i)=>`<button data-trial="${i}">${fields[k][0]} ${v[k]} · ${fields[j][0]} ${v[j]}</button>`).join('')}</div>`
 document.querySelectorAll('[data-trial]').forEach(b=>b.onclick=()=>{blind=false;$('mode').value='Independent';$('scenario').value='custom';loadProfile(trials[+b.dataset.trial]);pane(0)})
}
function verify(){
 const v=CRE.defaults(n),ref=CRE.predict(n,v,10)
 const target=[.367879441171,.421875,.285172396843,.478690163411][n-25]
 const passed=Math.abs(ref.c-target)<1e-7
 $('verify').innerHTML=`<div class="solution"><b>${passed?'Reference matched':'Check required'}</b><p>${[25,28].includes(n)?'After 10 model minutes':'At steady state'} · computed ${fmt(ref.c,8)} mol/L · independent value ${fmt(target,8)} mol/L.</p></div><p>${['Use a charge of 1 mol/L at 300 K with first-order k = 0.1 min⁻¹. Compare a reading at t = 10 min.','Use three equal series stages without bypass. Allow time for initial inventory to leave the train.','This check uses the analytical dispersed solution. The virtual 160-cell solver introduces spatial smearing. With reference settings expect about 0.0014 mol/L of numerical difference at steady state.','Check the 10-minute temperature of 307.113 K separately from the steady root near 306.048 K.'][n-25]}</p>`
}
showPlan();verify();verify31()


$('scenario').value=String(tasks[0].preset);$('stepSize').value=String(tasks[0].dt)
p={...make(),...presets[tasks[0].preset][1]}
resetState();init31();controls();route();if(!storageOK)warning('Storage unavailable. Export readings before leaving.')
})()

