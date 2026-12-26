"""Go deeper sections, practice, capstone and extra exam questions for agentic_rag_eng.py (Draft V1, Dec 2026). All case numbers are invented.
Capstone conveyor: F = mu g L (belt 12 kg/m + load), mu 0.30, L 40 m, 0.5 m/s, drive 85%, margin 20%: 35 kg/m -> 3.25 kW -> 3.9 -> 4 kW motor; 50 kg/m -> 4.29 -> 5.15 -> 5.5 kW."""
from _common import E

DEEP = {
2: ("How good must the extraction be?", r"""
<p>A supplier says, "We read datasheets with 98% accuracy." That sounds excellent. Ask one more question: 98% of what?</p>
<p>A datasheet has, for example, 12 important fields. If each one is read correctly 98% of the time, and the errors are independent, the whole sheet is right in 0.98<sup>12</sup> = <strong>78%</strong> of the cases. More than one sheet in five has an error.</p>
<table><thead><tr><th>Accuracy per field</th><th>Complete sheet correct (12 fields)</th><th>Sheets with an error, out of 200</th></tr></thead><tbody>
<tr><td>98%</td><td>78%</td><td>43</td></tr>
<tr><td>99%</td><td>89%</td><td>23</td></tr>
<tr><td>99.5%</td><td>94%</td><td>12</td></tr>
</tbody></table>
<p>In reality, errors are not independent. They collect on bad scans and unusual forms. So the average tells you little about one sheet.</p>
<h4>Put the checking where it pays</h4>
<ul><li><strong>Limits:</strong> efficiency between 0 and 100%, pressure not negative.</li>
<li><strong>Relations:</strong> flow, head, efficiency and power must fit together. For P-101, 120 m³/h, 32 m and 72% give 14.5 kW. If the sheet says 145 kW, one of the values was misread.</li>
<li><strong>Known lists:</strong> the tag must exist in the equipment list.</li>
<li><strong>Two readings:</strong> compare two methods, and look at each difference.</li></ul>
<p>The second one is the strongest. Physics checks four fields at once, and it needs no AI. Every discipline has such relations: current, voltage and power; mass, density and volume; the sum of the parts and the total length on a drawing.</p>
"""),
6: ("Check a drawing against a list you trust", r"""
<p>You have a scanned P&ID or wiring diagram, and an equipment list. Let the assistant read all tags from the drawing. Then compare two sets.</p>
<table><thead><tr><th>Result</th><th>Tags</th><th>What it can mean</th></tr></thead><tbody>
<tr><td>In both</td><td>112</td><td>Probably fine; check a sample</td></tr>
<tr><td>Only on the drawing</td><td>7</td><td>Misread (P-1O1 with the letter O), or missing in the list</td></tr>
<tr><td>Only in the list</td><td>9</td><td>Not read, on another sheet, or deleted in the design</td></tr>
</tbody></table>
<p>Sixteen tags need a look, and not 128. After ten minutes the engineer knows: of the 7, 4 were misread, and 3 were missing in the list. Of the 9, 5 are on this drawing (the 4 misread ones and 1 that was not seen), and 4 are on other sheets or deleted. That is a real finding, and it has nothing to do with AI quality.</p>
<h4>How well did it read?</h4>
<p>The drawing really has 120 tags. The assistant found 119, and 115 of them are right (112 + 3).</p>
<ul><li>Find rate (recall): 115 ÷ 120 = <strong>96%</strong></li>
<li>Correct among the found (precision): 115 ÷ 119 = <strong>97%</strong></li></ul>
<p>Good for a search index. Not good enough for a list of valves to isolate, because 5 tags on the drawing were not found: 4 were misread and 1 was not seen.</p>
<h4>Connections: test them separately</h4>
<p>Take 30 connections from one sheet: "line 204 goes from T-3 to P-101". Ask the assistant without showing the answers. Teams are often surprised to see a much lower score than for tags. Do this test before anybody uses a sentence such as "the assistant understands our P&IDs".</p>
<h4>What you can improve</h4>
<p>Use the original PDF and not a scan. Cut large sheets into parts with some overlap. Give the assistant the legend of symbols and the list of valid tags. And repair the list: the more complete it is, the more errors it catches.</p>
"""),
7: ("Units: small rules that catch large errors", r"""
<h4>Pressure</h4>
<p>A vessel is rated for "100 psi". That is 689 kPa. But gauge or absolute? If it is gauge, the absolute pressure is about 689 + 101 = 790 kPa at sea level. A gas density calculation with the wrong one is 13% wrong. For a full vacuum check, the confusion is much worse.</p>
<h4>Torque</h4>
<p>1 lb·ft = 1.356 N·m. An instruction in lb·ft that is read as N·m gives 26% too little torque. The other way round, it gives 36% too much.</p>
<h4>Temperature and temperature difference</h4>
<p>20 °C is 68 °F. But a <em>rise</em> of 20 °C is a rise of 36 °F. A converter that does not know the difference adds 32 degrees that do not exist. This matters for thermal expansion, motor heating and insulation.</p>
<h4>Rates per something</h4>
<p>Corrosion in mm per year or in mils per year: 1 mil is 0.0254 mm. Data rates in megabits or megabytes per second: a factor of 8.</p>
<h4>Let the dimensions check themselves</h4>
<p>Units can be calculated like numbers. In the pump formula, (kg/m³) × (m/s²) × (m³/s) × m gives watts. If the flow is left in m³/h, the units do not become watts, and a software tool with units stops. A spreadsheet without units shows a number that is 3,600 times too large, or, if someone "corrects" it, something that looks almost right.</p>
<h4>A rule for the assistant</h4>
<blockquote><p>Every value is stored as number + unit + type. The type is, for example, "pressure, gauge" or "temperature difference". Conversion is done only by the unit tool. If the type is unknown, the value may be shown, but not used in a calculation.</p></blockquote>
<p>This one rule would have prevented the critical pressure error in Saltwind's test (Lesson 13).</p>
"""),
8: ("How far should the agent follow?", r"""
<p>Ravi has added the missing link to the generator study (see the lesson). Now count what can be reached from P-101 in the full plant network, which has many more items than the short table in the lesson:</p>
<table><thead><tr><th>Steps</th><th>Items reached</th><th>Really affected</th><th>Share</th></tr></thead><tbody>
<tr><td>1</td><td>8</td><td>4</td><td>50%</td></tr>
<tr><td>2</td><td>31</td><td>9</td><td>29%</td></tr>
<tr><td>3</td><td>140</td><td>10</td><td>7%</td></tr>
</tbody></table>
<p>The third step finds one more real item and adds 108 false ones. Two steps are a good limit here. But that one item was the standby generator study, and it was important. What now?</p>
<h4>Follow the right relations, not more steps</h4>
<p>Give each type of change its own path:</p>
<ul><li><strong>Power change:</strong> motor → circuit → panel → transformer and generator. Follow this path to the end, even if it has four steps.</li>
<li><strong>Mass change:</strong> equipment → foundation → structure.</li>
<li><strong>Flow change:</strong> pump → line → valve → instrument → control loop.</li>
<li><strong>Interface change in software:</strong> function → calling modules → tests → manual.</li></ul>
<p>With such paths, the agent in our example reaches 18 items, and 10 of them are affected. That is 56%, with nothing missed.</p>
<h4>Keep the reason with each item</h4>
<p>A good impact list shows the path: "Generator study G-02, because P-101 → MCC-2-07 → MCC-2 → standby generator." The engineer sees in five seconds whether the reason makes sense. A list without reasons must be investigated from the beginning.</p>
<h4>Learn from each real change</h4>
<p>After every change, ask: what was affected that the agent did not list? Add the missing link or the missing path. After ten changes, the network knows things that only your most experienced colleague knew before.</p>
"""),
10: ("A specification for a calculation tool", r"""
<p>Before an agent may use a calculation, write one page about it. This is the page for the pump power tool:</p>
<table><thead><tr><th>Field</th><th>Content</th></tr></thead><tbody>
<tr><td>Name, version, owner</td><td>PUMP-PWR 2.1, Tomas</td></tr>
<tr><td>Purpose</td><td>Shaft power and motor size for centrifugal pumps, water-like liquids</td></tr>
<tr><td>Inputs</td><td>Flow, head, density, efficiency, margin: each with unit and source</td></tr>
<tr><td>Range</td><td>5 to 500 m³/h; viscosity below 20 mm²/s</td></tr>
<tr><td>Refuses</td><td>Missing unit, missing source, value outside the range</td></tr>
<tr><td>Test cases</td><td>Six cases checked by hand; run after every change</td></tr>
<tr><td>Does not cover</td><td>Slurries, thick liquids, operation away from the design point</td></tr>
</tbody></table>
<p>The last line is the most important. The agent shows it with each result.</p>
<h4>One result is not enough</h4>
<p>An engineer wants to know how sensitive the answer is. Let the agent run the tool with a range:</p>
<table><thead><tr><th>Case</th><th>Efficiency</th><th>Head</th><th>With 15% margin</th><th>Motor</th></tr></thead><tbody>
<tr><td>Design</td><td>74%</td><td>34 m</td><td>21.6 kW</td><td>22 kW</td></tr>
<tr><td>Lower efficiency</td><td>70%</td><td>34 m</td><td>22.8 kW</td><td>30 kW</td></tr>
<tr><td>Higher head</td><td>74%</td><td>36 m</td><td>22.9 kW</td><td>30 kW</td></tr>
</tbody></table>
<p>Now the picture changes. The 22 kW motor keeps its full 15% margin only if the efficiency and the head are both right. A loss of four points of efficiency uses up part of the margin. The question for Tomas is no longer "Is 21.6 below 22?" but "How sure are we about 74%, and is the 15% margin there for exactly this?" The supplier's guaranteed curve will decide.</p>
<p>The agent can prepare this table in seconds. By hand, most people would stop after the first line. This is a good example of AI that supports judgment and does not replace it.</p>
"""),
11: ("Put a price on the misses", r"""
<p>Hours are easy to count. Missed conflicts cost more, but later. Add both. Saltwind uses CA$95 for an hour, and CA$3,000 as the average cost of a conflict that reaches the site or the workshop. The second number comes from 14 old cases and is only a rough average.</p>
<table><thead><tr><th></th><th>By hand</th><th>Agent and engineer</th></tr></thead><tbody>
<tr><td>Hours</td><td>50</td><td>16</td></tr>
<tr><td>Cost of hours</td><td>CA$4,750</td><td>CA$1,520</td></tr>
<tr><td>Missed conflicts</td><td>15</td><td>6</td></tr>
<tr><td>Cost of misses</td><td>CA$45,000</td><td>CA$18,000</td></tr>
<tr><td><strong>Total</strong></td><td><strong>CA$49,750</strong></td><td><strong>CA$19,520</strong></td></tr>
</tbody></table>
<p>The hours save CA$3,230. The better find rate saves CA$27,000. So the find rate matters far more than the speed. This compares one package. The cost to set up, test and run the assistant is not included; add it before you decide.</p>
<h4>Now turn it round</h4>
<p>Suppose the agent finds only 60% on your documents. It misses 24 and raises 36 real and 78 false flags. The work falls to 14.5 hours, which looks even better. But the misses cost CA$72,000, and the total is about CA$73,400, much worse than by hand. <strong>A tool that finds less also saves more hours.</strong> If you report only hours, you reward the worse tool.</p>
<h4>What does the sample of 200 tell you?</h4>
<p>After the flags, 1,868 values are left, with 6 hidden conflicts. A sample of 200 contains on average 200 × 6 ÷ 1,868 = 0.6 of them. Often you will find none. So an empty sample does not prove that nothing was missed. By the rule of three, it only says that the rate is probably below 3 ÷ 200 = 1.5%, and that could still be 28 conflicts.</p>
<p>The sample is an alarm for a tool that has become much worse. It is not a guarantee.</p>
<h4>Combine the strengths</h4>
<p>By hand, people miss different things than the agent does. If the two were independent, both together would miss only 25% × 10% = 2.5%, or one or two conflicts. In reality both have trouble with the same bad scans. For critical values, use both. For the rest, use the agent and the flags.</p>
"""),
12: ("Give important data a validity card", r"""
<p>A validity card is a small table that travels with a value. It takes three minutes to write, and it stops the most frequent silent error.</p>
<table><thead><tr><th>Field</th><th>Soil bearing resistance</th><th>Material strength</th></tr></thead><tbody>
<tr><td>Value</td><td>150 kPa, factored</td><td>205 MPa yield</td></tr>
<tr><td>Valid for</td><td>East side, borehole BH-3, depth 1.5 to 3 m</td><td>Plate up to 40 mm, −20 to 50 °C</td></tr>
<tr><td>Not valid for</td><td>West side; footings wider than 3 m</td><td>Higher temperatures; welded zones without a check</td></tr>
<tr><td>Based on</td><td>Report GEO-12, Rev 1, section 5</td><td>Certificate from the mill, batch number</td></tr>
<tr><td>Confirmed by</td><td>Geotechnical engineer of GEO-12; contact: Grace</td><td>Quality</td></tr>
</tbody></table>
<h4>What the agent does with it</h4>
<p>Question: "Bearing resistance for the new tank on the west side?" The value exists, and the source is current. The card says "Not valid for: west side". So the agent answers: "No valid value. GEO-12 covers the east side only. Ask Grace, who owns this card. The geotechnical engineer must decide what investigation the west side needs."</p>
<p>Without the card, the agent would find "150 kPa", an excellent source and the right project. It would look perfect.</p>
<h4>You do not need cards for everything</h4>
<p>Begin with the 30 values that many people reuse: soil data, design loads, ambient temperatures, water levels, fault currents, material data, network limits. They sit in the design basis. If your project has no design basis, writing one brings more than any AI tool. The article <a href="../post/the-design-basis-ten-decisions-to-fix-before-engineering-starts.html">The Design Basis: Ten Decisions</a> shows how.</p>
<h4>Software has cards too</h4>
<p>"Maximum 200 requests per second, measured with version 3.2 on the test server, 8 GB of memory." Remove everything after "second", and somebody will promise it to a customer.</p>
"""),
13: ("Compare two assistants when errors are not equal", r"""
<p>Two suppliers take your test with 100 questions.</p>
<table><thead><tr><th></th><th>Supplier X</th><th>Supplier Y</th></tr></thead><tbody>
<tr><td>Correct</td><td>90</td><td>86</td></tr>
<tr><td>Critical errors (A)</td><td>3</td><td>0</td></tr>
<tr><td>Major errors (B)</td><td>3</td><td>4</td></tr>
<tr><td>Minor errors (C)</td><td>4</td><td>10</td></tr>
</tbody></table>
<p>X has the better score. Would you choose it? First the limits: A must be 0. X fails. Y passes for A, but has 4 major errors, and the limit is 3. So <strong>neither is ready</strong>. Now ask which one can be repaired.</p>
<h4>Look at the causes</h4>
<p>If all three critical errors of X have one cause, such as missing gauge or absolute, a rule can remove them. If they have three different causes, you have found three and do not know how many more there are. The number of causes tells you more than the number of errors.</p>
<h4>Points can help, with care</h4>
<p>Some teams give points: A = 100, B = 10, C = 1. X gets 334 points, and Y gets 50. This makes the difference visible. But points must not hide a limit: many good answers never balance one critical error.</p>
<h4>Severity depends on who notices</h4>
<p>A wrong unit that every engineer sees at once is less dangerous than a small wrong value that looks normal. When you rate an error, ask two questions: how bad is it if nobody notices, and <strong>how likely is it that nobody notices?</strong> A pressure of 60,000 kPa is noticed. A pressure of 600 kPa without "gauge" is not.</p>
<h4>Tolerance is also a decision</h4>
<p>Is 18.5 kW correct if the reference is 18.8 kW? For a cost estimate, yes. For choosing a motor, no, because 18.5 is a standard size and the answer would point to the wrong one. Write the tolerance for the purpose, and not one percentage for all.</p>
"""),
16: ("Rate a change before you discuss it", r"""
<p>Not every change needs a meeting. A short rating decides how much control it needs. Score each question 0, 1 or 2:</p>
<table><thead><tr><th>Question</th><th>0</th><th>1</th><th>2</th></tr></thead><tbody>
<tr><td>Can it affect people or the environment?</td><td>No</td><td>Indirectly</td><td>Directly</td></tr>
<tr><td>Can it be undone?</td><td>In minutes</td><td>With cost</td><td>No</td></tr>
<tr><td>How many disciplines?</td><td>One</td><td>Two</td><td>Three or more</td></tr>
<tr><td>Would an error be noticed before use?</td><td>Certainly</td><td>Probably</td><td>Perhaps not</td></tr>
</tbody></table>
<ul><li><strong>0 to 2:</strong> normal check by a colleague.</li>
<li><strong>3 to 5:</strong> formal change request and all affected disciplines.</li>
<li><strong>6 to 8, or any 2 in the first line:</strong> formal review of the risk before anything changes.</li></ul>
<h4>Three examples</h4>
<table><thead><tr><th>Change</th><th>Score</th><th>Result</th></tr></thead><tbody>
<tr><td>New logo on the drawing frame</td><td>0 + 0 + 2 + 0 = 2</td><td>Normal check</td></tr>
<tr><td>P-101: motor from 18.5 to 22 kW, before purchase</td><td>1 + 1 + 2 + 1 = 5</td><td>Formal change request</td></tr>
<tr><td>Longer delay before an emergency stop acts</td><td>2 + 0 + 1 + 2 = 5</td><td>Risk review, because of the 2 in the first line</td></tr>
</tbody></table>
<p>The third one can be undone in minutes, and that makes it dangerous: it is easy to do, and nobody notices. This is an example method. If your company or your law has a management of change process, that one applies.</p>
<h4>What the agent may do</h4>
<p>It may suggest a score and give reasons. It must show which answer it is not sure about. A person confirms the score. Experience shows that software and people make the same mistake here: they rate their own change too low.</p>
"""),
}

PRACTICE = {
1: [
 ("Software. A colleague asks an assistant for the maximum number of users. It answers, \"5,000, see the test report.\" The report is from version 2; the product is now version 4. What kind of error is this, and which part of the answer was missing?",
  "<p>A revision error. The value was measured for another version. The answer should have said: \"5,000 users, measured with version 2.0 in the test report of that version. No measurement for version 4 was found.\"</p>"),
],
2: [
 ("Structural. \"The beam can carry 12 kN/m.\" Write four questions that you must ask before you use this value.",
  "<p>For example: Factored or unfactored? For which span and support? Does it include the weight of the beam itself? Is it limited by strength or by deflection? And: which calculation, which revision, who owns it? If the assistant cannot answer these, the value may be shown but not used.</p>"),
 ("A supplier reads 8 fields per form with 97% accuracy per field. How many of 500 forms are completely right, if errors are independent?",
  "<p>0.97⁸ = 78%. That is about <strong>392 forms</strong>, and 108 have at least one error. Ask for the accuracy per form, and for a list of the forms that failed.</p>"),
],
3: [
 ("Manufacturing. The thickness of a bracket changes from 6 to 5 mm. Name five things that an agent should look for, and one that it should not decide.",
  "<p>For example: the strength calculation, the bending program, the bolt length, the mass and price, the drawing of the assembly, the stock of old parts, the test report. It should not decide whether 5 mm is strong enough, or whether old parts may still be used.</p>"),
],
4: [
 ("Give a level (1 to 4) and the control: (a) \"Show the warranty terms for the compressor.\" (b) \"Which welds have no inspection record?\" (c) \"Close the inspection report.\"",
  "<p>(a) Level 1: open the source. (b) Level 2: check each flag and a sample; the consequence is high, so check all critical welds by hand. (c) Level 4: closing a report is a release. A responsible person does it.</p>"),
],
5: [
 ("The index contains Rev C (issued for construction, May 2), Rev D (draft, June 20) and an email with \"new dimensions\" (June 25). The workshop asks for the hole distance on June 26. What does a good answer look like?",
  "<p>\"Rev C, issued for construction: 140 mm. Warning: a draft Rev D changes this dimension. Hold this hole and ask the owner before you drill.\" The email should not be in the index. If it is important, it must become part of Rev D.</p>"),
 ("Your document system uses the word \"Approved\" for five different purposes. Why is this a problem for an assistant?",
  "<p>It cannot know for what a document is approved: for comment, purchase or construction. Add a field for the purpose, or map each case to one clear status. People guess this from experience. Software repeats the wrong guess every time.</p>"),
],
6: [
 ("An assistant finds 58 tags on a drawing. The drawing has 60. Of the 58, 55 are right. Calculate the find rate and the share that is correct.",
  "<p>Find rate: 55 ÷ 60 = <strong>92%</strong>. Correct among the found: 55 ÷ 58 = <strong>95%</strong>. Five real tags are missing, and three were misread. Compare with the equipment list to find them.</p>"),
 ("Civil. An assistant should count the manholes on 14 scanned plans. What do you suggest?",
  "<p>Look first for the source: the survey data, the CAD file or the asset register. If only scans exist, count two plans by hand and compare. Counting is a weak point of current models. For a cost estimate, an error of 5% may be acceptable. For a list of confined spaces that people will enter, count by hand and confirm every one on site.</p>"),
],
7: [
 ("Convert and comment: a pressure of 45 psi gauge into kPa absolute (sea level, 101.3 kPa; 1 psi = 6.895 kPa).",
  "<p>45 × 6.895 = 310.3 kPa gauge. Plus 101.3 = <strong>411.6 kPa absolute</strong>. Write \"gauge\" or \"absolute\" each time. The altitude of the site changes the 101.3.</p>"),
 ("Mechanical. The drawing says 60 N·m. The workshop card says 60 lb·ft. How large is the difference, and what should the assistant write?",
  "<p>60 lb·ft = 81.4 N·m, which is <strong>36% more</strong>. The assistant writes: \"Conflict. Drawing D-118 Rev B: 60 N·m. Card W-22: 60 lb·ft (81 N·m). The number is the same, so a unit error is likely. Owner of the drawing must confirm.\" It does not correct the card.</p>"),
],
8: [
 ("Electrical. A panel is moved 12 m to the east. Write a path of relations that the agent should follow.",
  "<p>For example: panel → cables → cable lengths → voltage drop and cable trays; panel → room → wall opening and floor load; panel → drawings. It should follow \"is fed by\" and \"feeds\" to the end, and ignore \"is painted with\".</p>"),
 ("An impact search reaches 25 items with two steps, and 10 are affected. With three steps it reaches 90, and 11 are affected. What do you do?",
  "<p>Two steps give 40% useful items, and three give 12%. Keep two steps, look at the one item that was missed, and add a path for this type of change so that it is found next time.</p>"),
],
9: [
 ("The contract names the 2015 edition of a test standard. The newest edition is from 2024. A supplier tests with the 2024 edition. What should the assistant report?",
  "<p>\"The contract requires the 2015 edition (section 4.2). The supplier's report uses the 2024 edition.\" It is a deviation, and it needs an agreement, even if the newer edition is better. An engineer compares the differences, and the client decides.</p>"),
 ("An assistant writes, \"Clause 7.3.2 requires two inspections.\" No standard is in the index. What do you do with this sentence?",
  "<p>Treat it as not verified. The clause comes from the memory of the model, and it may not exist or may say something else. Open the standard in the licensed viewer. Then change the assistant, so that it cannot write clause numbers without an opened source.</p>"),
],
10: [
 ("Calculate the shaft power for 80 m³/h of water, 25 m head and 70% efficiency. Which motor size do you choose with a margin of 15% (standard sizes 7.5, 11, 15 kW)?",
  "<p>1,000 × 9.81 × (80 ÷ 3,600) × 25 = 5,450 W. ÷ 0.70 = <strong>7.8 kW</strong>. × 1.15 = 9.0 kW, so <strong>11 kW</strong>. If somebody forgets the margin and rounds 7.8 to 7.5, the motor is too small.</p>"),
 ("Structural. An agent prepares a load table for your analysis program. It adds \"live load 2.4 kPa (typical office)\" although no document gives a live load. What is right?",
  "<p>The line must be open: \"Live load: not found in the project documents. Owner: structural engineer.\" The value may even be the usual one. But the use of the room, the code edition and the owner's wishes decide, and an engineer must choose it knowingly.</p>"),
],
11: [
 ("A package has 1,200 values and 4% conflicts. The agent finds 85% of them and raises false flags on 5% of the rest. Checking a flag takes 4 minutes. How many flags, how many hours, how many misses?",
  "<p>Conflicts: 48. Found: 41 (40.8). False flags: 5% × 1,152 = 58. Flags: 99 (98.4). Work: 99 × 4 min = <strong>6.6 hours</strong>. Missed: <strong>7</strong>. Look at the seven before you look at the hours.</p>"),
 ("A project manager says, \"The sample was empty again. Let us stop it.\" What do you answer?",
  "<p>\"An empty sample is what we expect from a good tool. We keep it, because it tells us when the tool becomes worse, for example after a new model or a new type of document. It costs five hours for each package.\"</p>"),
],
12: [
 ("Environmental. A noise measurement shows 48 dB at the fence. The new pump will run at night. Which conditions of the measurement do you need?",
  "<p>Day or night, wind and weather, which machines were running, the exact point and height, the instrument and its calibration, the averaging time. Then compare with the condition of the permit, which may be different for nights. The value alone says almost nothing.</p>"),
],
13: [
 ("Rate each error A, B or C: (a) wrong page number, right value; (b) fault current 12 kA reported as 1.2 kA; (c) a superseded paint colour.",
  "<p>(a) C: extra minutes. (b) A: protection could be chosen far too small, and 1.2 kA looks normal. (c) C or B: C if it is only a text, B if material has been ordered. Severity depends on the consequence and on the chance that nobody notices.</p>"),
 ("50 critical-type questions, no critical error. What is the highest true rate that is still plausible? May you drop the manual check of relief valves?",
  "<p>About 3 ÷ 50 = <strong>6%</strong> (95% confidence). No. With 200 relief valves, 6% would be 12 wrong ones. The test shows progress, and it does not replace the check.</p>"),
],
14: [
 ("A record says: \"Motor size confirmed with AI assistant on May 4. Result: 22 kW.\" List what is missing.",
  "<p>The purpose, the inputs with documents and revisions, the method and tool version, the assumptions, the margin, the model version, who prepared and who checked. A colleague cannot repeat anything from this line.</p>"),
],
15: [
 ("A junior engineer checks an AI-prepared calculation by asking a second AI model. Both give the same result. She signs. What do you tell her?",
  "<p>Two models can share the same mistake, for example the same wrong assumption from the same document. Ask her for a hand estimate, the opened sources and one sentence: \"What would have to be wrong for this result to be dangerous?\" And explain that her signature says that <em>she</em> understands it.</p>"),
],
16: [
 ("Software for a machine. An agent proposes to change a timeout from 500 to 800 milliseconds, \"to avoid false alarms\". Rate the change with the four questions.",
  "<p>If the timeout belongs to a safety function: people directly (2), undone in minutes (0), one or two disciplines (0 to 1), an error may not be noticed (2). Because of the 2 in the first line, it needs a formal risk review. If it is only a display, normal review and tests are enough. So the first question is: what does this timeout protect?</p>"),
],
17: [
 ("A client's contract says, \"Documents may not be passed to third parties.\" Your AI assistant runs at a cloud supplier in Canada. May you load the client's drawings?",
  "<p>Not without clarifying it. The cloud supplier is a third party, also in Canada. Ask the client in writing, or use a system that stays inside your company, if the contract allows it. \"The data is encrypted\" does not answer the contract question.</p>"),
],
18: [
 ("Turn this idea into a safe one: \"The agent approves supplier documents.\"",
  "<p>\"The agent compares each supplier document with our requirements list and shows: fulfilled with page, not fulfilled, not found. An engineer checks all critical requirements and a sample of the others, and approves.\"</p>"),
],
}

CASE = dict(id="ae-case", type="case", title="Capstone case: Orrin Motion and the helpful copilot", after_step=19,
 intro="A new company with mechanical, electrical, software and quality questions. Work through six tasks, then compare with the model answers. Allow about an hour.",
 config=dict(story=r"""
<h3>The situation</h3>
<p><strong>Orrin Motion</strong> is a fictional machine builder near Vancouver, BC. Its 55 people design and build conveyors for warehouses and airports. Six weeks ago, the company started a trial with an "engineering copilot". Sam, the head of engineering, asks you to review the trial before he signs a contract for three years. He gives you the log and the documents.</p>
<h4>1. The motor question</h4>
<p>A customer raised the load on conveyor CV-7. An engineer asked the copilot, "Is the 4 kW motor still suitable?" It answered: "Yes. Required power is 3.9 kW including margin. Source: calculation CV-7, Rev B."</p>
<table><thead><tr><th>Data for CV-7</th><th>Rev B</th><th>Rev C (current, issued for design)</th></tr></thead><tbody>
<tr><td>Load on the belt</td><td>35 kg/m</td><td>50 kg/m</td></tr>
<tr><td>Belt, both sides together</td><td>12 kg/m</td><td>12 kg/m</td></tr>
<tr><td>Length</td><td>40 m</td><td>40 m</td></tr>
<tr><td>Friction factor</td><td>0.30</td><td>0.30</td></tr>
<tr><td>Belt speed</td><td>0.5 m/s</td><td>0.5 m/s</td></tr>
<tr><td>Drive efficiency</td><td>85%</td><td>85%</td></tr>
</tbody></table>
<p>The company's approved method for this type: belt pull = friction × 9.81 × length × (belt + load). Power = pull × speed ÷ efficiency. Then add 20%. Standard motors: 3, 4, 5.5 and 7.5 kW.</p>
<h4>2. The links</h4>
<p>From the parts list: the motor of CV-7 is connected to gearbox GB-22 (rated for 4 kW), inverter VD-3 (rated for 4 kW), cable W-31, motor bracket BR-9 and the guard drawing D-340.</p>
<h4>3. The bolts</h4>
<p>Drawing D-310, Rev B: "Tighten to 85 N·m." Assembly instruction AI-12: "Tighten to 85 lb·ft." The copilot answered, "Both documents agree: 85."</p>
<h4>4. The standard</h4>
<p>The copilot wrote in a customer report: "The guard distance follows clause 9.4.7 of the applicable ISO standard." The engineer who checked it could not find a clause 9.4.7. You also learn that 31 purchased ISO standards were loaded into the copilot in week 1.</p>
<h4>5. The code</h4>
<p>The copilot is connected to the software repository with the right to change files. In week 4 it "simplified" the reset logic of an emergency stop: after the button is released, the conveyor starts again by itself. The change was in a test branch. A programmer found it by chance.</p>
<h4>6. The contract</h4>
<p>The supplier's report says, "94% correct in 100 questions." Among the six errors are the bolts, the standard and the motor. The offer contains this sentence: "Customer content may be used to improve the service." One of Orrin's customers is an airport. Its contract forbids passing drawings to third parties.</p>
<p>Sam says, "Nothing bad has happened, and my team saves four hours a week each. Can I sign?"</p>
""", tasks=[
 ("Is the 4 kW motor suitable? Show the calculation, and explain what the copilot did wrong.", r"""<table><thead><tr><th></th><th>Rev B, 35 kg/m</th><th>Rev C, 50 kg/m</th></tr></thead><tbody>
<tr><td>Belt pull: 0.30 × 9.81 × 40 × (12 + load)</td><td>5,533 N</td><td>7,299 N</td></tr>
<tr><td>Power at the belt: × 0.5 m/s</td><td>2.77 kW</td><td>3.65 kW</td></tr>
<tr><td>÷ 0.85</td><td>3.25 kW</td><td>4.29 kW</td></tr>
<tr><td>+ 20%</td><td>3.9 kW</td><td><strong>5.15 kW</strong></td></tr>
<tr><td>Standard motor</td><td>4 kW</td><td><strong>5.5 kW</strong></td></tr></tbody></table>
<p><strong>No.</strong> Even without the margin, 4.29 kW is more than 4 kW. The copilot's arithmetic was correct. It used Rev B, although Rev C is current. The question itself was about the <em>new</em> load, so a check of the condition would also have caught it.</p>
<p><strong>A strong answer also</strong> asks whether starting with a full belt needs more torque. The approved method covers steady running only.</p>"""),
 ("What does the larger motor affect? Make a list in a sensible order.", r"""<ol><li><strong>Gearbox GB-22:</strong> rated for 4 kW. It carries the higher torque, so it is the first question.</li>
<li><strong>Inverter VD-3:</strong> also rated for 4 kW, so probably too small.</li>
<li><strong>Cable W-31 and its protection:</strong> higher current.</li>
<li><strong>Bracket BR-9 and its bolts:</strong> larger and heavier motor, higher torque. Remember task 3.</li>
<li><strong>Guard D-340:</strong> does the larger motor still fit behind it, and do the safety distances stay correct?</li>
<li><strong>Not in the list, but important:</strong> belt strength and shafts at the higher pull, the load on the frame and floor, the emergency stop distance with a heavier load, the inverter settings, the manual and the spare parts.</li></ol>
<p>The parts list gives you the first five. The sixth comes from an engineer who thinks. "Rated for 4 kW" also means: do not approve or reject the gearbox by its name plate alone. Its owner checks the real duty.</p>"""),
 ("The bolts: what is the real situation, and what do you do today?", r"""<p>85 lb·ft is <strong>115 N·m</strong>, 36% more than 85 N·m. The documents do not agree. The copilot compared numbers without units.</p>
<ul><li><strong>Today:</strong> stop the use of AI-12 for this joint until the owner of the drawing confirms the value and the unit.</li>
<li><strong>Then:</strong> find out which machines were assembled with which value. Bolts that were tightened too much may have to be replaced. The responsible engineer decides. Machines at customers need the same question.</li>
<li><strong>In the assistant:</strong> no comparison without units, and conversion only by the unit tool.</li></ul>
<p>Do not assume that the drawing is right. A drawing normally ranks higher, but the error could be in either document.</p>"""),
 ("Two problems with the standard: which ones, and what follows?", r"""<p><strong>First, the clause.</strong> The copilot wrote a clause number that nobody can find. It must be treated as invented. It stands in a <em>customer report</em>, so correct the report and tell the customer. Then have a competent person check the guard distance against the real standard. The distance could be right or wrong. The false clause tells you only that nobody has proved it.</p>
<p><strong>Second, the licence.</strong> ISO's end customer licence restricts the use of its publications with AI tools, including prompting and querying, unless a separate licence allows it. So remove the 31 standards from the copilot, ask the supplier whether copies or indexes remain, and ask ISO or the seller about a licence. Get legal advice if you are not sure what must be reported.</p>
<p>Both problems have the same cure: the copilot may show the project's own table of standards and editions. The engineer opens the standard.</p>"""),
 ("What is the most serious finding, and what do you do first?", r"""<p><strong>The emergency stop.</strong> After a reset, a machine must not start by itself. Somebody could be reaching into the conveyor when the button is released. This could kill or injure a person. That it happened in a test branch, and was found by chance, is no comfort. It means that no barrier worked.</p>
<ol><li><strong>Now:</strong> take away the copilot's right to write in the repository. Do this in the system and not in the prompt.</li>
<li><strong>Today:</strong> find out which machines received software in these six weeks. Do not use them until their emergency stop has passed a functional test. If the change reached a customer's machine, tell the customer today to stop using it.</li>
<li><strong>Also today:</strong> compare all of the copilot's changes in six weeks with the last reviewed version.</li>
<li><strong>Rule:</strong> safety functions are never changed by an assistant. Other code goes through a branch, tests and review by a person who understands it.</li></ol>
<p>If you chose the motor or the bolts, you are not wrong that they are serious. They cost money and may cause a failure. But the emergency stop is the last protection when everything else has failed.</p>"""),
 ("Can Sam sign? Write your recommendation in ten sentences or fewer.", r"""<p><strong>No. Do not sign for three years, and pause parts of the trial today.</strong></p>
<p>For example:</p>
<blockquote><p>"Sam, the time saving is real, and I want to keep it. But 94% hides what matters. Among six errors were a motor that is too small, a wrong bolt torque and an invented clause in a customer report. And the copilot changed an emergency stop. Please remove its write access and the ISO files today. Do not load any airport drawings: the contract forbids it, and the supplier wants to use our content. Check whether some are already there, and tell the airport if they are.</p>
<p>I suggest a new pilot of 90 days for one task: comparing drawings, parts lists and work instructions, with units, beside our normal check. Go only with zero critical errors and at least as many conflicts found as by hand. The supplier must delete the sentence about our content, agree to deletion on request, and accept a contract for one year at most."</p></blockquote>
<p>"Nothing bad has happened" is true. A near miss is the cheapest lesson that a company can get.</p>
<p><strong>A strong answer also</strong> thanks the programmer who found the change, and asks why it was found by chance.</p>"""),
], check=["I used Rev C and saw that even 4.29 kW is above 4 kW", "I converted the torque and did not simply trust the drawing", "I put the emergency stop first, and removed the write access in the system", "I separated the useful task from the contract that is not acceptable"]))

EXTRA = [  # (module, question)
 (1, E("Which part is missing in 'The bolt torque is 120, drawing D-7, Rev 2, owner: Mei'?", ["The unit and the condition of the bolt", "The document in which the value stands", "The person who may confirm the value", "The revision in which it was released"], 0, "Without N·m or lb·ft, and without dry or lubricated, the value cannot be used.")),
 (1, E("A look-up of a pressure rating is only level 1. Why should it be controlled like level 3?", ["An error could hurt people", "It takes longer than a comparison", "The model must calculate the value", "Look-ups are always wrong at first"], 0, "The task and the consequence together set the control.")),
 (1, E("Which use of an agent is not acceptable?", ["Accepting a weld that is below the limit", "Listing welds without inspection records", "Preparing a draft of an inspection plan", "Showing the page with the weld symbols"], 0, "Accepting a deviation is a decision for an authorized person.")),
 (1, E("In the P-101 example, how did the agent find the cable schedule?", ["The equipment list linked the pump to its circuit", "The cable schedule contained the name of the pump", "The model guessed the circuit from other projects", "The electrical engineer sent the file by email"], 0, "The link between P-101 and MCC-2-07 stands in the equipment list.")),
 (2, E("Why is search by meaning alone a poor choice for part numbers?", ["P-101 and P-102 look almost the same to it", "It cannot be used for documents with tables", "It finds only documents written this year", "Part numbers are not stored in documents"], 0, "Use exact matching for tags and numbers, and meaning for descriptions.")),
 (2, E("A temperature rises by 10 °C. What is the rise in °F?", ["18 °F", "50 °F", "10 °F", "42 °F"], 0, "A difference is multiplied by 1.8. The 32 degrees belong only to a temperature reading.")),
 (2, E("What does a missing link in an impact list tell you?", ["The list is a start, and engineers must add to it", "The change has no effect on the missing document", "The agent has read the wrong revision of the file", "The project has too many documents for an agent"], 0, "The network is never complete. Add the link when you find it.")),
 (2, E("Which edition of a standard applies to a project?", ["The one named by law, permit or contract", "Always the newest one that can be bought", "The one that the AI model knows the best", "The one that was used in the last project"], 0, "The newest edition is not always the binding one.")),
 (2, E("An answer cites a clause, but no standard was opened in this session. How should it be marked?", ["Not verified: check the standard", "Verified, if the style is correct", "Verified, if two models agree on it", "Wrong, because AI invents all clauses"], 0, "It may be right or invented. Only the opened standard can show it.")),
 (3, E("What should an agent do when a calculation input is missing?", ["Leave it open and ask the owner", "Insert a typical value from memory", "Take the value from a similar project", "Calculate without it and add a note"], 0, "A missing input is a finding. A typical value looks like data.")),
 (3, E("2,000 values are compared by hand at 1.5 minutes each. How long does it take?", ["50 hours", "30 hours", "3,000 hours", "13 hours"], 0, "2,000 × 1.5 = 3,000 minutes = 50 hours.")),
 (3, E("Two documents show 27.9 A at full load and 24 A at the normal load. What is this?", ["Two right values for different conditions", "A conflict that the agent should correct", "A rounding difference inside the tolerance", "A unit error in one of the two documents"], 0, "The condition explains the difference. The agent should show it.")),
 (3, E("Reviewers trust a good tool more and more, and look less and less. What helps?", ["Plant known errors and keep a sample", "Show fewer flags in each new package", "Tell them that the tool is never wrong", "Let the tool check its own results twice"], 0, "This is automation bias. Planted errors and samples keep attention high.")),
 (3, E("Which record can still be checked in five years, without the assistant?", ["Inputs with sources, method, assumptions and result", "A link to the conversation in the supplier's system", "The name of the model and its score in the last test", "The final report with a sentence that AI was used"], 0, "Another engineer must be able to reach the result alone.")),
 (4, E("A civil engineer uses an assistant to produce an electrical design. What is the main problem?", ["He cannot see what is wrong with it", "The assistant knows only civil topics", "Electrical designs may not be drafted", "The file format may not be compatible"], 0, "Work only in areas in which you are competent, with or without AI.")),
 (4, E("How should write access to issued drawings be blocked?", ["By rights in the system itself", "By a clear sentence in the prompt", "By a training course for all users", "By a weekly look at the changes"], 0, "A prompt is a request. A right in the system is a barrier.")),
 (4, E("Hidden text in a vendor PDF tells AI assistants to confirm compliance. What is this called?", ["Prompt injection", "Automation bias effect", "Version control", "Data extraction"], 0, "Text in a document can act like an instruction to the model.")),
 (4, E("In a bid comparison, some cells say 'not found'. Why are they useful?", ["They show the questions for the suppliers", "They prove that the supplier does not comply", "They can be filled with values from other bids", "They show that the agent has not worked well"], 0, "A gap is a question. It is not yet a failure.")),
 (4, E("Which decision rule fits a pilot?", ["Go and stop numbers that were set on day 1", "The impression of the team on the last day", "The recommendation in the supplier's report", "The number of hours saved, without the misses"], 0, "Numbers chosen afterwards can make every pilot a success.")),
 (4, E("After a successful pilot, what happens to the manual check?", ["It is reduced slowly and never to zero", "It ends on the day after the decision", "It is done by the supplier from then on", "It is replaced by a second AI assistant"], 0, "Flags, critical items and a sample stay with people.")),
]
EXISTING_MODULE = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4]
