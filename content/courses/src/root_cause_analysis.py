"""Source for content/courses/root-cause-analysis.json (run: python3 content/courses/src/root_cause_analysis.py).

Root Cause Analysis and Problem Solving. V5.170 (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("Problems, symptoms and causes", 7, r"""
<p>Some problems at work come back every few weeks, even though someone fixes them each time. This course shows you how to find out why they come back, and how to stop them.</p>
<h3>Four words to keep apart</h3>
<ul><li><strong>Problem:</strong> a gap between what should happen and what does happen. "Caps should not leak. Some do."</li>
<li><strong>Symptom:</strong> what you see because of the problem. A sticky carton is a symptom.</li>
<li><strong>Cause:</strong> something that produces the problem. Remove it, and the problem stops or gets smaller.</li>
<li><strong>Contributing cause:</strong> something that makes the problem more likely, or worse, but is not enough to explain it.</li></ul>
<p>A <strong>root cause</strong> is a cause deep enough that fixing it prevents the problem from returning, and still close enough that your organization can act on it. "Gravity pulls sauce out of the bottle" is true, but you cannot act on it. <strong>Root cause analysis</strong> (RCA) is the work of finding such causes and proving them with evidence.</p>
<h3>There is rarely only one</h3>
<p>The name suggests a single root at the bottom of every problem. Real problems usually need several things to go wrong together. The Canadian Centre for Occupational Health and Safety (CCOHS) makes the same point about workplace incidents: a single cause is very unusual. So look for the few causes that matter most, not for one villain.</p>
<h3>Our example: Saltspray Foods</h3>
<p>We follow <strong>Saltspray Foods</strong>, a fictional Vancouver maker of bottled sauces with 60 staff. Line 2 fills 350 mL plastic bottles and has two recurring problems: some bottles are <strong>underfilled</strong>, and some have <strong>leaking caps</strong>. For weeks, people wiped bottles, topped them up and sent credits to customers. Everyone was busy, and nothing changed.</p>
<table><thead><tr><th>Level</th><th>Leaking caps at Saltspray</th></tr></thead><tbody>
<tr><td>Symptom</td><td>Sticky cartons and customer complaints</td></tr>
<tr><td>Problem</td><td>Some Line 2 bottles leak at the cap</td></tr>
<tr><td>Direct cause</td><td>Some caps are not tight enough</td></tr>
<tr><td>Deeper causes</td><td>Still unknown. This is the work ahead</td></tr>
</tbody></table>
<h3>When is RCA worth the time?</h3>
<p>You do not need a team for every small slip. Use RCA when a problem <strong>repeats</strong>, <strong>costs a lot</strong>, or <strong>could hurt someone</strong>, even if it happened only once. For a one-time, low-cost slip, fix it, write it down and move on.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Canadian Centre for Occupational Health and Safety, <a href="https://www.ccohs.ca/oshanswers/hsprograms/investig.html" rel="noopener">Incident Investigation</a></li>
</ul>
""", ["A symptom is what you see; a cause is what produces the problem.",
      "A root cause is deep enough to prevent a return and close enough for you to act on.",
      "Most problems have several causes, so look for the few that matter most."],
 "List three problems that came back in your area this year. For each, write the symptom, the usual quick fix, and how many times it has returned.",
 "A pump stops every week. A mechanic finds the filter blocked each time and replaces it. In this course's terms, what is the blocked filter?",
 ["A direct cause that has deeper causes behind it", "The root cause, because replacing it restarts the pump", "Only a symptom, because it can be seen by the mechanic", "Not part of the problem, since filters always block"], 0,
 "The blocked filter does stop the pump, but something makes it block every week. That deeper cause is still unknown."),

step("Containment, correction and corrective action", 7, r"""
<p>When something goes wrong, three different jobs need doing. Teams get into trouble when they do the first two and believe they have done the third.</p>
<h3>Three kinds of action</h3>
<table><thead><tr><th>Action</th><th>Question it answers</th><th>Leaking caps example</th></tr></thead><tbody>
<tr><td><strong>Containment</strong></td><td>How do we protect people and customers right now?</td><td>Hold the Line 2 stock and check every bottle before shipping</td></tr>
<tr><td><strong>Correction</strong></td><td>How do we put right what is already wrong?</td><td>Scrap the leaking bottles; replace the customer's order</td></tr>
<tr><td><strong>Corrective action</strong></td><td>How do we stop it from happening again?</td><td>Remove the cause of the loose caps</td></tr>
</tbody></table>
<p>All three are needed. Containment buys time. It is not a cure, because extra checking costs money every day and still misses some defects.</p>
<h3>Set limits on containment</h3>
<p>A containment action should state <strong>what</strong> is covered, <strong>who</strong> does it, <strong>how</strong> it is checked and <strong>when it ends</strong>. Ask where else the problem could be: in the warehouse, on a truck, at the customer. At Saltspray, the first hold covered only the finished-goods area. Two pallets already at a distributor were nearly forgotten.</p>
<p>Give containment an end condition, such as "until the fix is proven for four weeks". Without one, a temporary check becomes permanent, and nobody remembers why it is there.</p>
<h3>When safety is involved</h3>
<p>If people could be hurt, make the area safe before you investigate. In British Columbia, call WorkSafeBC immediately about a death, a serious injury or another major incident on its reporting list. Do not disturb the scene, except to help people, prevent further injury or protect property in danger. Employers must investigate those incidents, any injury that needs medical treatment, and any event that could have caused a serious injury. The preliminary report must be finished within 48 hours and given to WorkSafeBC if it asks. The full report must be sent to WorkSafeBC within 30 days, unless it extends that time. Food businesses have duties too. A leaking cap can let contamination in, so Saltspray's quality lead first assessed whether the sauce was safe, including bottles already sold. If you suspect that a food is a risk to health, investigate at once. If the risk is confirmed, notify the Canadian Food Inspection Agency (CFIA) immediately and follow your recall procedure. This course is an introduction. It does not replace those procedures or qualified people.</p>
<h3>The link to ISO 9001</h3>
<p>ISO 9001, the international standard for quality management, treats correction and corrective action as separate things. In the current edition, ISO 9001:2026, corrective action sits in clause 10.2. If your company is certified, a good RCA record gives you much of the evidence an auditor asks for.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://worksafebc.com/en/health-safety/create-manage/incident-investigations/conducting-employer-investigation" rel="noopener">Conducting an employer investigation</a></li>
<li>Canadian Food Inspection Agency, <a href="https://inspection.canada.ca/en/food-safety-industry/investigations-and-recalls" rel="noopener">Food safety investigations and recalls</a></li>
<li>International Organization for Standardization, <a href="https://www.iso.org/quality-management/iso-9001-2026" rel="noopener">ISO 9001:2026: What businesses need to know</a></li>
<li>WorkSafeBC, <a href="https://worksafebc.com/en/health-safety/create-manage/incident-investigations/reporting-incidents-worksafebc" rel="noopener">Reporting incidents to WorkSafeBC</a></li>
<li>Advisera, <a href="https://advisera.com/articles/iso-9001-2015-vs-9001-2026-main-differences/" rel="noopener">ISO 9001:2015 vs. ISO 9001:2026: Main differences</a> (clause numbers)</li>
</ul>
""", ["Containment protects now, correction repairs what is wrong, corrective action stops a return.",
      "Containment needs a scope, an owner, a method and an end condition.",
      "Make people safe first, and know your legal duties to investigate and report."],
 "Take one recent problem. Write down what was done under each of the three headings. Is the corrective action column empty?",
 "A clinic finds that 12 invoices went to the wrong address and sends them again. What kind of action is this?",
 ["Correction, because it repairs what already went wrong", "Corrective action, because the invoices are now right", "Containment, because it protects all future invoices", "Prevention, because patients now have their invoices"], 0,
 "Sending the 12 invoices again repairs this case. Nothing has been done yet about why the addresses were wrong."),

step("Write a clear problem statement", 8, r"""
<p>A team that starts with a vague problem will argue about solutions. A clear problem statement keeps everyone looking at the same facts.</p>
<h3>What a good statement contains</h3>
<p>Say <strong>what</strong> is wrong, <strong>where</strong>, <strong>since when</strong>, <strong>how much</strong>, and compared with <strong>what standard</strong>. Leave out causes, blame and solutions.</p>
<ul><li><strong>Weak:</strong> "Operators are not tightening caps properly on Line 2."</li>
<li><strong>Better:</strong> "From 5 March to 1 April, 600 of 120,000 bottles packed on Line 2 (0.5%) leaked at the cap. Before 5 March the rate was below 0.2%. Line 1 did not change."</li></ul>
<p>The weak version blames people and hides the size of the problem. The better version could be checked by anyone.</p>
<h3>Is and is-not</h3>
<p>An <strong>is/is-not table</strong> compares where the problem occurs with where it <em>could</em> occur but does not. The method is linked to Charles Kepner and Benjamin Tregoe, and is also called the Kepner-Tregoe matrix. The last column, the <strong>distinction</strong>, is where the clues are.</p>
<table><thead><tr><th></th><th>Is</th><th>Is not</th><th>Distinction</th></tr></thead><tbody>
<tr><td>What</td><td>Leak at the cap</td><td>Cracked bottle, split seam</td><td>The capping step</td></tr>
<tr><td>Where</td><td>Line 2</td><td>Line 1, same caps and sauces</td><td>Different capping machine</td></tr>
<tr><td>When</td><td>From Thursday 5 March</td><td>Before 5 March</td><td>Repair work on 4 March</td></tr>
<tr><td>How much</td><td>About 1 bottle in 200</td><td>Every bottle</td><td>Something that affects only some bottles</td></tr>
</tbody></table>
<h3>Reading the table</h3>
<p>The table does not name the cause. It tells you which ideas do not fit. If "a bad batch of caps" were the only cause, Line 1 should leak as well, because it uses caps from the same batch. It does not. A true cause must explain both columns: why the problem is here, and why it is not there.</p>
<p>If you cannot fill a cell, you have found your next question. Saltspray could not say at first which bottles in the sequence leaked. That gap led to the most useful test of the whole investigation.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Agency for Healthcare Research and Quality, <a href="https://digital.ahrq.gov/health-it-tools-and-resources/evaluation-resources/workflow-assessment-health-it-toolkit/all-workflow-tools/kepner-tregoe-matrix" rel="noopener">Kepner-Tregoe Matrix</a></li>
</ul>
<p class="muted" style="font-size:14px">This course explains the is/is-not idea for education only and is not affiliated with Kepner-Tregoe, Inc.</p>
""", ["State what, where, since when, how much and against which standard.",
      "Keep causes, blame and solutions out of the problem statement.",
      "A true cause explains both where the problem is and where it is not."],
 "Rewrite one current problem in two sentences using the five parts. Then fill in an is/is-not table and mark the cells you cannot answer.",
 "Which is the best problem statement?",
 ["In May, 38 of 950 orders shipped a day late, against a target of 10", "Orders ship late because the warehouse team is short of staff", "We need a new scheduling system so that orders ship on time", "Customers are very unhappy about how slow our shipping has been"], 0,
 "It gives the size, period and standard. The others contain a cause, a solution or only a feeling."),

step("Collect evidence before it disappears", 7, r"""
<p>Evidence has a short life. Floors are cleaned, settings are changed, and people honestly remember events differently after a few days. Collect facts first and discuss ideas later.</p>
<h3>Four places to look</h3>
<ul><li><strong>Parts:</strong> the failed item itself, and a good one to compare it with. Keep both, labelled with date, time and location.</li>
<li><strong>Place:</strong> photos of the area, positions, settings and readings, before anything is moved.</li>
<li><strong>Paper:</strong> logs, check sheets, work orders, training records, emails and system data.</li>
<li><strong>People:</strong> those who were there, spoken to separately and soon.</li></ul>
<p>Start with what changes fastest: positions, settings and live screens. Paper records can usually wait an hour.</p>
<h3>Agree what you are counting</h3>
<p>Two people can look at the same bottle and disagree. An <strong>operational definition</strong> is a rule so clear that different people reach the same answer. Saltspray wrote two:</p>
<ul><li><strong>Leaking:</strong> any liquid at the cap or neck when the packer tips the bottle.</li>
<li><strong>Underfilled:</strong> below 345 mL on the checked scale method. This is the company's own limit. It is tighter than the tolerance in federal rules, which is 3% for foods labelled over 300 and up to 500 mL, or 10.5 mL here. Inspectors judge a whole lot from a sample: the average must not be below the labelled amount, and only a limited number of bottles may fall short by more than the tolerance.</li></ul>
<h3>Split the data</h3>
<p>Record more than the total. Add time, machine, product, batch and shift, so you can later <strong>stratify</strong>, which means split the data into groups and compare them. On a simple tally by hour, 756 of 1,080 underfilled bottles (70%) came from the first hour of production. The first hour makes only about one eighth of the bottles. That pattern was invisible in the weekly total.</p>
<h3>Separate facts from opinions</h3>
<p>Mark each note as <strong>seen</strong>, <strong>measured</strong>, <strong>recorded</strong> or <strong>assumed</strong>. "The torque was checked" is an assumption until you see the check sheet, and even then you should ask how it was checked.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of Canada, <a href="https://laws-lois.justice.gc.ca/eng/regulations/SOR-2018-108/page-27.html" rel="noopener">Safe Food for Canadians Regulations, Schedule 4</a> (net quantity tolerances)</li>
<li>Canadian Food Inspection Agency, <a href="https://inspection.canada.ca/en/food-labels/labelling/industry/net-quantity" rel="noopener">Net quantity</a></li>
</ul>
""", ["Collect parts, place, paper and people, starting with what changes fastest.",
      "Write a definition so clear that different people count the same way.",
      "Record time, machine, product and shift so you can compare groups later."],
 "Choose one defect or error you count today. Write a one-sentence definition, then ask two colleagues to judge the same five examples with it.",
 "Why should a team record the machine, hour and batch for each defect, and not only the daily total?",
 ["So groups can be compared and patterns can show", "So the team has more pages of data for the report", "So the person at fault can be found more quickly", "So the daily total becomes larger and gets attention"], 0,
 "Splitting the data into groups shows where the problem gathers. A total hides that."),
]

M2 = [
step("5 Whys done well, and its limits", 7, r"""
<p><strong>5 Whys</strong> means asking why a problem happened, then asking why about the answer, until you reach a cause you can act on. It is quick and needs only paper. It is also easy to do badly.</p>
<h3>A chain with evidence</h3>
<p>Saltspray used it on the underfilled bottles from the first hour of production.</p>
<table><thead><tr><th>Why?</th><th>Answer</th><th>Evidence</th></tr></thead><tbody>
<tr><td>1. Why are bottles underfilled?</td><td>The filler gives less than the set volume in the first hour</td><td>Fill weights by time</td></tr>
<tr><td>2. Why less?</td><td>The filler opens for a fixed time, and the sauce flows more slowly</td><td>Flow test on two samples</td></tr>
<tr><td>3. Why slower?</td><td>The sauce is cold: 14 °C at start-up, 22 °C later</td><td>Tank temperature log</td></tr>
<tr><td>4. Why start with cold sauce?</td><td>The start-up checklist does not ask for the temperature</td><td>The checklist</td></tr>
<tr><td>5. Why not?</td><td>It was copied from Line 1, which has a different filler. Nobody reviews checklists when equipment is new</td><td>Document history, interview</td></tr>
</tbody></table>
<p>Saltspray's food safety plan allows this sauce to be held cool overnight, so the only problem was the fill. The fix is a start-up step that brings the sauce to its filling temperature, within the food safety plan, before the filler can run, and a rule to review checklists when equipment changes. "Tell operators to watch the first bottles" would have dealt with the symptom only.</p>
<h3>Four rules</h3>
<ol><li><strong>Every answer needs evidence.</strong> No evidence means it is a guess to be checked.</li>
<li><strong>Read the chain backwards</strong> with "therefore". The sauce is cold, <em>therefore</em> it flows more slowly. If a step sounds wrong, a link is missing.</li>
<li><strong>Do not stop at a person.</strong> "He forgot" leads to one more why.</li>
<li><strong>Five is not magic.</strong> Stop when you reach a cause you can change that will prevent a return. That may take three steps or seven.</li></ol>
<h3>Where it fails</h3>
<p>In a 2017 article, Alan Card went further and argued that healthcare should give up 5 Whys for root cause analysis. The method follows a single path, although most events have many causes, and different teams can reach different answers. Many workplaces still find it useful, and this course suggests a middle way: use it for simple problems, or for one branch of a larger map. When an answer has two parts, split the chain. For serious or complex events, use the tools in the next lessons.</p>
<h3>Sources</h3>
<ul class="sources">
<li>American Society for Quality, <a href="https://asq.org/quality-resources/five-whys" rel="noopener">Five Whys and Five Hows</a></li>
<li>Card, A. J. (2017), <a href="https://doi.org/10.1136/bmjqs-2016-005849" rel="noopener">The problem with '5 whys'</a>, <em>BMJ Quality &amp; Safety</em>, 26(8), 671–677</li>
</ul>
""", ["Each answer in a 5 Whys chain needs evidence, or it is only a guess.",
      "Read the chain backwards with 'therefore' to find missing links.",
      "One chain follows one path, so use wider tools for complex problems."],
 "Do a 5 Whys on a small recurring problem with one colleague. Add an evidence column, and circle every answer that is still a guess. The free Operations Excellence Toolkit on this site has a 5-Why form.",
 "At the second why, a team finds two different answers and both have evidence. What should they do?",
 ["Split the chain and follow both answers", "Vote for the answer that most people prefer", "Follow only the answer that is cheaper to fix", "Restart with a new problem that has one answer"], 0,
 "Problems often have more than one cause. Splitting the chain keeps both supported causes in view."),

step("Map possible causes: fishbone and cause tree", 8, r"""
<p>When you do not yet know where to look, first go wide. A fishbone diagram collects possible causes. A cause tree shows how causes combine.</p>
<h3>The fishbone diagram</h3>
<p>The <strong>fishbone</strong>, or cause-and-effect diagram, is named after Kaoru Ishikawa. The problem is the head of the fish. The bones are groups of causes: Methods, Machines, Materials, Measurement, People and Environment. The groups are reminders, so rename them if others suit your work. An office might use Policy, Process, People, Systems and Information.</p>
<table><thead><tr><th>Group</th><th>Possible causes of leaking caps</th></tr></thead><tbody>
<tr><td>Machines</td><td>Worn or wrong part in one capping head; conveyor vibration</td></tr>
<tr><td>Materials</td><td>Caps or bottle necks out of size</td></tr>
<tr><td>Methods</td><td>Repair not checked before restart</td></tr>
<tr><td>Measurement</td><td>Torque check misses weak caps</td></tr>
<tr><td>People</td><td>New mechanic, not yet shown this machine</td></tr>
<tr><td>Environment</td><td>Sauce on the bottle neck during hot, humid days</td></tr>
</tbody></table>
<p>Two habits make it better. Let people write ideas silently for five minutes before anyone speaks, so quiet staff are heard. Then compare each idea with your is/is-not table and set aside those that do not fit. Caps out of size alone do not fit, because Line 1 uses the same caps without trouble.</p>
<h3>The cause tree</h3>
<p>A fishbone is only a list. A <strong>cause tree</strong> starts with the event at the top and asks, "What was needed for this to happen?" Each step down uses one of two words:</p>
<ul><li><strong>AND:</strong> all of these were needed together.</li>
<li><strong>OR:</strong> any one of these is enough.</li></ul>
<p>For a leaking bottle to reach a customer, two things were needed: the cap was too loose, <strong>AND</strong> the hourly check did not catch it. The loose cap could come from a wrong part, <strong>OR</strong> a worn part, <strong>OR</strong> sauce on the threads.</p>
<p>AND branches are good news. If you break one, that path to the event is blocked. They also show the second question every team should ask: <strong>why did we not detect it?</strong> This is often called the <strong>escape cause</strong>.</p>
<h3>Sources</h3>
<ul class="sources">
<li>American Society for Quality, <a href="https://asq.org/quality-resources/fishbone" rel="noopener">Fishbone diagram</a></li>
</ul>
""", ["A fishbone collects possible causes in groups; it proves nothing by itself.",
      "A cause tree uses AND and OR to show how causes combine.",
      "Always ask two questions: why did it happen, and why was it not detected?"],
 "Draw a small cause tree for a past problem. Find at least one AND, and write the escape cause: why the problem was not caught earlier.",
 "In a cause tree, a fire needed fuel AND heat AND oxygen. What does this tell the team?",
 ["Removing any one of the three would prevent the fire", "All three must be removed before the fire is prevented", "Only the first item listed can be the real root cause", "The three causes are equal in cost and ease of removal"], 0,
 "With AND, every item is needed, so removing one is enough. Cost and ease still have to be compared."),

step("Pareto: choose what to work on first", 8, r"""
<p>You cannot investigate everything at once. A <strong>Pareto chart</strong> ranks categories from largest to smallest, so your effort goes where it matters most.</p>
<h3>Count first</h3>
<p>Over 20 working days, Line 2 packed 120,000 bottles and recorded 2,400 defects, or 2.0%.</p>
<table><thead><tr><th>Defect</th><th>Bottles</th><th>Share</th><th>Running total</th></tr></thead><tbody>
<tr><td>Underfilled</td><td>1,080</td><td>45%</td><td>45%</td></tr>
<tr><td>Leaking cap</td><td>600</td><td>25%</td><td>70%</td></tr>
<tr><td>Crooked label</td><td>384</td><td>16%</td><td>86%</td></tr>
<tr><td>Dented bottle</td><td>192</td><td>8%</td><td>94%</td></tr>
<tr><td>Other</td><td>144</td><td>6%</td><td>100%</td></tr>
</tbody></table>
<p>By count, underfilled bottles come first. Two categories make up 70% of all defects.</p>
<h3>Then weigh by cost</h3>
<p>Not all defects hurt equally. An underfilled bottle is caught at the scale and refilled under the plant's rework procedure. A leaking bottle often reaches a customer, ruins its neighbours in the carton, and brings a credit and freight. Multiply the count by the cost of each. All amounts in this course are Canadian dollars.</p>
<table><thead><tr><th>Defect</th><th>Bottles × cost each</th><th>Cost (4 weeks)</th><th>Share</th></tr></thead><tbody>
<tr><td>Leaking cap</td><td>600 × $7.00</td><td>$4,200</td><td>66%</td></tr>
<tr><td>Underfilled</td><td>1,080 × $1.50</td><td>$1,620</td><td>25%</td></tr>
<tr><td>Dented bottle</td><td>192 × $1.25</td><td>$240</td><td>4%</td></tr>
<tr><td>Crooked label</td><td>384 × $0.50</td><td>$192</td><td>3%</td></tr>
<tr><td>Other</td><td>144 × $1.00</td><td>$144</td><td>2%</td></tr>
</tbody></table>
<p>The total is $6,396, and the order has changed. Leaking caps are only a quarter of the defects but two thirds of the cost. They became the first investigation.</p>
<h3>Four cautions</h3>
<ul><li><strong>Safety comes before the chart.</strong> One near miss that could have killed someone goes first, whatever its count or cost.</li>
<li><strong>80/20 is a pattern, not a law.</strong> Use your real numbers. If all the bars are about equal, group the data in another way, such as by machine, product or time.</li>
<li><strong>Keep "Other" small.</strong> If it is among the biggest bars, your categories need work.</li>
<li><strong>A Pareto chart shows where, not why.</strong> The tallest bar is a problem to investigate. It is not a cause.</li></ul>
<h3>Sources</h3>
<ul class="sources">
<li>American Society for Quality, <a href="https://asq.org/quality-resources/pareto" rel="noopener">What is a Pareto chart?</a></li>
</ul>
""", ["Rank problems by count, then by cost, because the order can change.",
      "Serious safety risks go first, whatever the chart says.",
      "A Pareto chart shows where to look; it does not show why."],
 "Take one month of defects, errors or complaints. Rank them by count and then by estimated cost. Does the first item change?",
 "Error A happens 200 times and costs $2 each time. Error B happens 30 times and costs $40 each time. Which should go first, by cost?",
 ["Error B, because it costs $1,200 against $400", "Error A, because it happens almost 7 times as often", "Error A, because it costs $4,000 against $1,200", "Neither, because their total costs are about equal"], 0,
 "A costs 200 × $2 = $400. B costs 30 × $40 = $1,200, three times as much."),

step("Verify the cause and value the fix", 9, r"""
<p>So far you have possible causes. A possible cause becomes a <strong>verified cause</strong> only when evidence supports it. Then you can work out what a fix is worth.</p>
<h3>Three tests</h3>
<ol><li><strong>Does it fit the facts?</strong> Compare it with the is/is-not table. It must explain both columns.</li>
<li><strong>Do the groups differ?</strong> If the cause is real, the problem should gather where the cause is present.</li>
<li><strong>Does the problem follow the cause?</strong> Remove it, move it or put it back, and watch the result. Lesson 11 shows how.</li></ol>
<h3>Test 2 at Saltspray</h3>
<p>The Line 2 capper has four heads, and each head closes a quarter of the bottles. For two days the team marked every cap with a dot, one colour per head. They packed 12,000 bottles, or 3,000 per head, and found 60 that leaked.</p>
<table><thead><tr><th>Head</th><th>Leaking</th><th>Rate</th></tr></thead><tbody>
<tr><td>1</td><td>5</td><td>0.17%</td></tr><tr><td>2</td><td>5</td><td>0.17%</td></tr>
<tr><td>3</td><td>45</td><td>1.50%</td></tr><tr><td>4</td><td>5</td><td>0.17%</td></tr>
</tbody></table>
<p>If all heads were equal, each would have about 15 leaks. Head 3 has 45, which is 75% of the total and nine times the rate of the others. Something linked to head 3 needs testing. A gap this large is unlikely to be chance, but small gaps often are. Two things can also rise together because a third thing drives both, so a difference between groups is a strong clue, not proof.</p>
<p>Always compare <strong>rates</strong>, not only counts. A machine that makes half of all products will often make half of all defects, and there is nothing special about that.</p>
<h3>What is the fix worth?</h3>
<p>Leaking caps cost $7 each, at 150 per week, plus 10 hours of sorting and complaint handling at $38 an hour.</p>
\[ \text{Weekly cost} = 150 \times 7 + 10 \times 38 = \$1{,}430 \]
<p>Over 50 production weeks, that is $71,500 a year. Head 3 accounts for 75% of the leaks. About 5 of its 45 would happen anyway, so the team expects its fix to remove 80% of them, not all. That saves 60% of the total cost.</p>
\[ \text{Yearly saving} = 71{,}500 \times 0.75 \times 0.80 = \$42{,}900 \]
<p>The fix needs $1,500 a year to keep working, so the net saving is $41,400, or $3,450 a month. It costs $13,800 once, including the team's time.</p>
\[ \text{Payback} = \frac{13{,}800}{3{,}450} = 4.0 \text{ months} \]
<p>Be careful with the hours. Time saved becomes money only if it cuts overtime or is used for other needed work. The calculator after this lesson uses these same numbers. Replace them with yours.</p>
""", ["A verified cause fits the facts, shows up in the data and can be tested.",
      "Compare rates between groups, not only counts.",
      "Saving = yearly cost × share the cause explains × share the fix removes."],
 "Choose one suspected cause. Write what you would expect to see in the data if it were true, and what you would expect if it were false. Then go and look.",
 "Machine 2 makes 50% of all parts and 51% of all scrap. What does this suggest?",
 ["Machine 2 is about as good as the others, so look elsewhere", "Machine 2 is the main cause and should be repaired first", "Machine 2 is better than the others and should run more", "Machine 2 is the cause because it has the most scrap"], 0,
 "Its share of scrap matches its share of production, so its rate is about the same as the rest."),
]

M3 = [
step("Set up the team and build a timeline", 7, r"""
<p>A bigger problem needs a small team and a shared picture of what happened. The timeline gives you that picture.</p>
<h3>Who should be on the team</h3>
<p>Four to six people are usually enough. Include someone who does the work, someone who maintains the equipment or system, someone who knows the quality data, and a leader who guides the discussion. The leader should not be the person who already has a favourite answer. Name a manager who can approve time and money.</p>
<p>Agree on the basics at the first meeting: the problem statement, the containment now in place, the meeting times and the date for a first result. Saltspray's team of five planned 16 hours each over three weeks.</p>
<h3>Build the timeline</h3>
<p>A <strong>timeline</strong> lists events in order, with the source of each one. Start well before the problem appeared, because the cause usually came first. Put changes on it as well as failures: repairs, new materials, new people, new settings, software updates.</p>
<table><thead><tr><th>When</th><th>Event</th><th>Source</th></tr></thead><tbody>
<tr><td>Wed 4 March, 17:20</td><td>Mechanic replaces the clutch spring in capper head 3 and closes the work order</td><td>Work order</td></tr>
<tr><td>Thu 5 March, 07:00</td><td>Line 2 starts</td><td>Line log</td></tr>
<tr><td>Thu 5 March, 08:00</td><td>Hourly torque check: average 1.4 N·m, marked OK</td><td>Check sheet</td></tr>
<tr><td>Wed 11 March</td><td>First customer complaint, batch of 5 March</td><td>Complaint file</td></tr>
<tr><td>18 and 25 March</td><td>Two more complaints, handled by different people</td><td>Complaint file</td></tr>
<tr><td>Wed 1 April</td><td>Weekly review puts the three complaints beside the packing line's leak counts</td><td>Meeting notes</td></tr>
</tbody></table>
<h3>Read it with three questions</h3>
<ul><li><strong>What changed just before the start?</strong> Here, the repair on 4 March.</li>
<li><strong>Where could we have caught it?</strong> The first torque check, and the first complaint.</li>
<li><strong>What is missing?</strong> The work order does not say which spring was used, or whether the head was tested.</li></ul>
<h3>Timing is a clue, not proof</h3>
<p>The repair came first, but that alone does not make it the cause. Other things also changed that week. A timeline gives you strong suspects. The tests in lessons 8 and 11 decide.</p>
""", ["Use a team of four to six, including someone who does the work.",
      "Start the timeline before the problem and include every change.",
      "Something that came first is a suspect, not a proven cause."],
 "Build a timeline for one recent problem with at least six events. Add a source for each. Mark the two points where it could have been caught.",
 "Late orders began two days after a software update. What should the team conclude?",
 ["The update is a suspect that still needs testing", "The update is the root cause and must be removed", "The update cannot matter, as it came two days before", "The timing is chance, so the update can be ignored"], 0,
 "Coming first makes the update worth testing. It does not prove that the update caused the late orders."),

step("Interviews without blame", 8, r"""
<p>The people closest to the problem know most about it. They will tell you only if it is safe to do so. How you ask decides what you learn.</p>
<h3>Human error is where you start</h3>
<p>People make mistakes, and skilled people do too. Britain's Health and Safety Executive (HSE) advises that an investigation should look for why a person failed, and not end at "operator error". It describes three main types, and each points to a different kind of fix.</p>
<table><thead><tr><th>Type</th><th>What happened</th><th>What usually helps</th></tr></thead><tbody>
<tr><td>Slip or lapse</td><td>Knew what to do, but did or forgot something else</td><td>Better design, clear labels, fewer distractions. Training does not cure slips</td></tr>
<tr><td>Mistake</td><td>Did the wrong thing, believing it was right</td><td>Better instructions, training and information</td></tr>
<tr><td>Violation</td><td>Knowingly did not follow the rule, often to get the job done</td><td>Find out why the rule does not work in practice, then fix that</td></tr>
</tbody></table>
<h3>How to run the interview</h3>
<ul><li>Talk to people one at a time, soon after the event, and near the workplace if it is quiet.</li>
<li>Say the purpose first: "I want to understand the job, not find someone to blame."</li>
<li>Ask open questions: "Take me through what you did." "What normally happens?" "What made it hard?"</li>
<li>Do not lead. "You didn't check the part, did you?" ends the conversation.</li>
<li>Repeat back what you heard, and let the person correct it.</li></ul>
<h3>What Saltspray learned</h3>
<p>Daniel, the mechanic, had been in the job for two weeks. He took the spring from a bin marked CS-141. The right one was CS-114. The bins sat side by side, the springs look alike, and the work order said only "replace spring". Two experienced mechanics said they had mixed them up before, but noticed in time.</p>
<p>That last sentence changes the case. If other capable people could make the same error, the system is the problem. Ask this about any error: <strong>would another trained person, in the same situation, probably have done the same?</strong></p>
<h3>Without blame does not mean without responsibility</h3>
<p>Reckless acts still need a response, through the normal management process and separate from the investigation. When British Columbia law requires an incident investigation, employer and worker representatives must take part if they are reasonably available.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Health and Safety Executive (UK), <a href="https://www.hse.gov.uk/humanfactors/topics/humanfail.htm" rel="noopener">Managing human failures: Overview</a></li>
<li>Canadian Centre for Occupational Health and Safety, <a href="https://www.ccohs.ca/oshanswers/hsprograms/investig.html" rel="noopener">Incident Investigation</a></li>
<li>WorkSafeBC, <a href="https://worksafebc.com/en/health-safety/create-manage/incident-investigations/conducting-employer-investigation" rel="noopener">Conducting an employer investigation</a></li>
</ul>
""", ["Human error is the start of the questions, not the end.",
      "Slips, mistakes and violations need different kinds of fixes.",
      "Ask whether another trained person would probably have done the same."],
 "Write five open questions for your next interview. Remove any question that contains an answer or an accusation.",
 "An experienced nurse picks up the wrong one of two boxes that look the same. She knows the correct one well. Which fix fits this type of error best?",
 ["Make the boxes look different and store them apart", "Send her on a refresher course about the product", "Write a warning letter so she is more careful", "Ask her to read the full procedure again and sign it"], 0,
 "This is a slip: she knew the right action. Changing the design helps more than training or a warning."),

step("Test the cause, then choose strong fixes", 9, r"""
<p>Before you spend money, prove the cause. Then choose fixes that do not depend on people remembering.</p>
<h3>Turn the cause on and off</h3>
<p>The team measured the torque needed to open the caps, always at the same time after capping. Saltspray's limits for this cap are 1.2 to 1.8 N·m (about 11 to 16 in·lb). Heads 1, 2 and 4 gave 1.5, 1.6 and 1.5. Head 3 gave only 0.9.</p>
<p>Next came a <strong>swap test</strong>. A mechanic put the spring from head 3 into head 1, and the spring from head 1 into head 3. The adjusting nuts stayed at the same setting. Head 1 became weak and head 3 became normal. The low torque followed the spring. The team then packed and counted again: the extra leaks had moved to head 1 as well. Both the low torque and the leaks followed the spring, so the spring was a verified cause. With a CS-114 in every head, all four were inside the limits.</p>
<p>Test safely. A qualified person did each change with the machine locked out, under the company's procedure. Bottles from the test were kept off the market.</p>
<h3>Why was it not caught?</h3>
<p>The hourly check opened four bottles, one from each head, and recorded only the <strong>average</strong>: (1.5 + 1.6 + 0.9 + 1.5) ÷ 4 = 1.4 N·m, which is inside the limits. The average hid one bad head for four weeks. That is the escape cause.</p>
<h3>Rank fixes by strength</h3>
<p>Safety professionals use a <strong>hierarchy of controls</strong>. WorkSafeBC puts elimination or substitution first, then engineering controls, administrative controls and, last, protective equipment. Healthcare investigators use a similar action hierarchy. The idea works for quality problems too.</p>
<table><thead><tr><th>Strength</th><th>How it works</th><th>Saltspray example</th></tr></thead><tbody>
<tr><td>Strong</td><td>Removes the cause or makes the error impossible</td><td>Spring holder shaped so that only CS-114 fits</td></tr>
<tr><td>Medium</td><td>Makes errors less likely or easier to see</td><td>Separate colour-coded bins; test every head before restart; record each head, not the average</td></tr>
<tr><td>Weak</td><td>Depends on memory and care</td><td>Email reminder, training alone, "be careful" sign</td></tr>
</tbody></table>
<p>Choose at least one strong or medium fix for every verified cause and for the escape cause. Weak actions can support them, but should not stand alone. Before you decide, ask what new problem the fix could create.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/health-safety/create-manage/managing-risk/controlling-risks" rel="noopener">Controlling risks</a></li>
<li>Institute for Healthcare Improvement, <a href="https://www.ihi.org/library/tools/rca2-improving-root-cause-analyses-and-actions-prevent-harm" rel="noopener">RCA2: Improving Root Cause Analyses and Actions to Prevent Harm</a> (National Patient Safety Foundation, 2015)</li>
</ul>
""", ["If the problem moves when you move the cause, you have strong proof.",
      "An average can hide one bad machine, person or shift, so record each one.",
      "Prefer fixes that remove the cause over fixes that depend on memory."],
 "List the last five corrective actions in your area. Mark each one strong, medium or weak. How many depend only on people remembering?",
 "Customers receive orders with the wrong power cord. Which fix is the strongest?",
 ["Use one cord design that works for every product", "Remind packers at the start of each shift to check", "Add a second person who checks every cord by eye", "Put a large warning sign above the packing table"], 0,
 "One cord for all products removes the chance to choose wrongly. The others depend on attention."),

step("Write it up: A3 and 8D", 7, r"""
<p>A report has two jobs. It helps others check your thinking, and it helps the company remember. One page is often enough.</p>
<h3>The A3 report</h3>
<p>An <strong>A3</strong> is named after the paper size, about 297 × 420 mm (close to 11 × 17 inch). Toyota made the practice well known. The left side usually shows the problem and the analysis. The right side shows the actions, plan and results. An A3 suits internal problems. It works best as a tool for discussion, updated as the team learns, not as a form filled in at the end.</p>
<h3>The 8D report</h3>
<p><strong>8D</strong> means eight disciplines. It is common in the automotive industry, and customers may ask a supplier for one. Some companies add a planning step, D0.</p>
<table><thead><tr><th>Step</th><th>What to write</th><th>Lesson</th></tr></thead><tbody>
<tr><td>D1 Team</td><td>Names and roles</td><td>9</td></tr>
<tr><td>D2 Problem</td><td>Problem statement with numbers</td><td>3</td></tr>
<tr><td>D3 Containment</td><td>What protects the customer now</td><td>2</td></tr>
<tr><td>D4 Causes</td><td>Verified cause and escape cause, with evidence</td><td>5 to 11</td></tr>
<tr><td>D5 Choose actions</td><td>Chosen fixes and the test results that support them</td><td>11</td></tr>
<tr><td>D6 Carry out</td><td>Owners, dates and results</td><td>13</td></tr>
<tr><td>D7 Prevent</td><td>Changes to procedures and systems</td><td>14</td></tr>
<tr><td>D8 Recognize</td><td>Thanks to the team</td><td>14</td></tr>
</tbody></table>
<h3>Write the cause as a sentence</h3>
<p>One-word causes such as "training" or "communication" help nobody. Use this pattern: <strong>because of</strong> [condition], <strong>it was likely that</strong> [error or failure], <strong>which led to</strong> [problem].</p>
<p>Saltspray wrote: "<strong>Because of</strong> look-alike springs in neighbouring bins and a work order without a part number, <strong>it was likely that</strong> the wrong spring would be fitted, <strong>which led to</strong> loose caps from head 3."</p>
<p>Notice that Daniel's name does not appear. The report describes conditions that the company can change.</p>
<h3>Three checks before you send it</h3>
<ul><li>Can a reader follow each step from problem to evidence to cause to action?</li>
<li>Does every action have one owner and a date?</li>
<li>Is it clear what is proven, and what is still assumed?</li></ul>
<h3>Sources</h3>
<ul class="sources">
<li>Lean Enterprise Institute, <a href="https://www.lean.org/lexicon-terms/a3-report/" rel="noopener">A3 Report</a></li>
<li>American Society for Quality, <a href="https://asq.org/quality-resources/eight-disciplines-8d" rel="noopener">Eight Disciplines (8D)</a></li>
</ul>
""", ["Use an A3 for internal discussion, and an 8D when a customer asks for one.",
      "Write causes as: because of a condition, an error was likely, which led to the problem.",
      "Every action needs one owner and one date."],
 "Take an old report that gives 'human error' or 'training' as the cause. Rewrite the cause using the three-part sentence.",
 "Which cause statement is the most useful in a report?",
 ["Two forms look alike, so staff were likely to send the wrong one", "Human error by the person at the front desk on Tuesday", "Poor communication between the departments involved", "Lack of training, awareness and attention among all staff"], 0,
 "It names a condition the company can change and shows how that leads to the error."),
]

M4 = [
step("Check that the fix really worked", 8, r"""
<p>Many reports are closed when the action is done. That is too early. The question is not "Did we do it?" but "Did the problem stop?"</p>
<h3>Decide the test before you start</h3>
<p>An <strong>effectiveness check</strong> compares the problem before and after the fix. Write five things down in advance:</p>
<ul><li>the <strong>measure</strong>, with the same definition as before;</li>
<li>the <strong>starting level</strong>;</li>
<li>the <strong>target</strong>;</li>
<li>the <strong>period</strong>, long enough to include normal ups and downs;</li>
<li>the <strong>person</strong> who will check, ideally not the owner of the fix.</li></ul>
<h3>Saltspray's result</h3>
<table><thead><tr><th></th><th>Before</th><th>Target</th><th>After</th></tr></thead><tbody>
<tr><td>Bottles checked (4 weeks)</td><td>120,000</td><td></td><td>120,000</td></tr>
<tr><td>Leaking</td><td>600</td><td></td><td>216</td></tr>
<tr><td>Rate</td><td>0.50%</td><td>0.20% or less</td><td>0.18%</td></tr>
</tbody></table>
<p>Leaks fell by 64%, and the target was met. The team also looked at each head and found that head 3 was now like the others. This second look matters. It is good evidence that the rate fell for the reason they expected. A slow month or a new product could also lower a number.</p>
<h3>How long is long enough?</h3>
<p>Rare problems need patience. If you check \( n \) items and find no failures, a simple rule of three, used in medical statistics, says the true rate could still be as high as about \( 3/n \) (with 95% confidence). It works for samples above about 30, taken at random across shifts, machines and heads.</p>
\[ \text{Highest likely rate} \approx \frac{3}{n} = \frac{3}{300} = 1\% \]
<p>So 300 perfect bottles prove little here, because the old problem was only 0.5%. To show a rate of 0.2% or less with no failures at all, you need about \( 3 / 0.002 = 1{,}500 \) bottles.</p>
<p>For events that happen a few times a year, do not simply wait. Check that the fix is still in place and in use: are the bins separate, is every head tested after a repair?</p>
<h3>If it did not work</h3>
<p>A failed check is useful information. Either the cause was wrong or incomplete, or the fix was weak or not used. Keep the containment in place, go back to the evidence, and say so openly.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Eypasch, E., Lefering, R., Kum, C. K. and Troidl, H. (1995), <a href="https://doi.org/10.1136/bmj.311.7005.619" rel="noopener">Probability of adverse events that have not yet occurred: a statistical reminder</a>, <em>BMJ</em>, 311, 619–620</li>
</ul>
""", ["Closing an action is not the same as solving the problem.",
      "Set the measure, start level, target, period and checker before the fix starts.",
      "A short run without failures proves little when the problem is rare."],
 "Choose a corrective action closed in the last six months. Find the numbers before and after. Can you show that it worked?",
 "A fault affects 1 item in 100. After a fix, a team checks 50 items, finds no faults and closes the case. What is wrong?",
 ["50 items are too few to show that a 1% fault is gone", "50 items are too many, and a check of 10 is enough", "The team should have checked before making the fix", "Nothing is wrong, because no faults were found at all"], 0,
 "By the rule of three, the true rate could still be about 3 ÷ 50 = 6%, so 50 clean items prove little."),

step("Share the lesson and fix the system", 7, r"""
<p>A good fix on one machine helps one machine. The bigger gain comes when you ask where else the same cause is waiting.</p>
<h3>Look sideways</h3>
<p>Ask three questions after every verified cause:</p>
<ul><li><strong>Same equipment or process:</strong> where else do we use it?</li>
<li><strong>Same cause:</strong> where else do look-alike parts, forms or file names sit side by side?</li>
<li><strong>Same weak check:</strong> where else does an average, a total or a quick look hide a problem?</li></ul>
<p>Saltspray found two more pairs of look-alike parts in the storeroom. It also found that the filler check used averages in the same way as the capper check.</p>
<h3>Look up</h3>
<p>Now compare the two investigations. Cold sauce caused the underfilled bottles, because a checklist was copied and never reviewed. A wrong spring caused the leaks, because a repair was not tested before restart. These are different problems with one cause in common: <strong>nobody checks equipment and its documents after a change</strong>.</p>
<p>Saltspray wrote one rule: no machine goes back into production after a repair or change until a named person has completed a short release check. One rule closed both gaps. Causes at this level are often called <strong>systemic</strong>, because they sit in how the company works and can produce many different problems.</p>
<h3>Make it part of daily work</h3>
<ul><li>Update the procedure, checklist, drawing, training and maintenance plan.</li>
<li>Remove the old versions.</li>
<li>Keep reports in one place, searchable by equipment and cause.</li>
<li>Add the cause to your risk list, if you keep one.</li></ul>
<h3>Tell people what happened</h3>
<p>Share a half-page summary: what happened, why, what changed, and what to look for in your own area. Use a photo. Tell the story without names. Then thank the people who reported the problem and took part, including the person who made the error and spoke about it. The next person will watch how you treat this one before deciding whether to speak up.</p>
<p>The lab after this lesson puts you in charge of a new problem at Saltspray.</p>
""", ["Ask where else the same part, cause or weak check exists.",
      "Compare investigations to find systemic causes that produce many problems.",
      "Update documents, share a short summary, and thank people who speak up."],
 "Take one solved problem. Name two other places in your company where the same cause could be present, and go and check one of them this week.",
 "Three investigations in one year all find that new staff used an old version of an instruction. What should the company do next?",
 ["Fix how old instructions are removed and replaced", "Open a fourth report and treat it as a new case", "Tell the new staff to look carefully at the dates", "Close all three, as each one has its own action"], 0,
 "The same cause in three cases is systemic. Controlling document versions can prevent all of them."),

step("Common traps", 7, r"""
<p>Most failed investigations fail in familiar ways. If you know the traps, you can notice them in the meeting where they happen.</p>
<h3>Traps in the thinking</h3>
<table><thead><tr><th>Trap</th><th>How it sounds</th><th>What to do instead</th></tr></thead><tbody>
<tr><td>Jumping to a solution</td><td>"We just need a new machine."</td><td>Ask which verified cause it removes</td></tr>
<tr><td>Stopping at a person</td><td>"He should have been more careful."</td><td>Ask what made the error easy</td></tr>
<tr><td>Looking for proof of one idea</td><td>"I knew it was the supplier."</td><td>Ask which facts do <em>not</em> fit</td></tr>
<tr><td>Hindsight</td><td>"Anyone could see it was coming."</td><td>Ask what people knew at that moment</td></tr>
<tr><td>One-cause thinking</td><td>"So that is <em>the</em> root cause."</td><td>Ask what else was needed, and why it escaped</td></tr>
</tbody></table>
<p>The third trap has a name: <strong>confirmation bias</strong>, our habit of noticing facts that support what we already believe. A good protection is to give one team member the job of arguing against the favourite answer.</p>
<h3>Traps in the follow-through</h3>
<ul><li><strong>Weak actions only.</strong> The plan is a memo, a toolbox talk and a reminder.</li>
<li><strong>Temporary checks that never end.</strong> People still sort bottles a year later.</li>
<li><strong>Too many investigations.</strong> Twenty open cases and no finished ones. Limit the number and finish them.</li>
<li><strong>Closing on time instead of closing on proof.</strong> The date is met and the problem returns.</li>
<li><strong>Counting reports.</strong> A better measure is how many problems came back within a year.</li></ul>
<p>Researchers have found similar weaknesses in healthcare. In a 2017 article, Peerally and colleagues described how RCA can suffer from a wrong focus on finding a single cause, from poor-quality investigations and from weak follow-up of actions.</p>
<h3>When RCA is not the right tool</h3>
<ul><li>The cause is already known and only needs fixing. Fix it.</li>
<li>You are far from a target, and no single event explains it. Use an improvement project instead.</li>
<li>The event is serious, technical or legal, such as a fire, a pressure failure or a bad injury. Secure the scene and bring in qualified investigators.</li></ul>
<h3>Sources</h3>
<ul class="sources">
<li>Peerally, M. F., Carr, S., Waring, J. and Dixon-Woods, M. (2017), <a href="https://qualitysafety.bmj.com/content/26/5/417.short" rel="noopener">The problem with root cause analysis</a>, <em>BMJ Quality &amp; Safety</em>, 26(5), 417–422</li>
</ul>
""", ["Watch for early solutions, blame, hindsight and favourite answers.",
      "Finish a few investigations well instead of opening many.",
      "Measure how many problems come back, not how many reports are written."],
 "Look at your open investigations or action list. Mark the traps you see. Choose one case to finish properly and one to close or pause.",
 "In the first meeting, the manager says, 'It is the supplier again. Find the proof.' What is the main risk?",
 ["The team notices only facts that support this answer", "The team spends too much time writing the timeline", "The supplier hears about it and raises the prices", "The team collects more data than it is able to use"], 0,
 "This is confirmation bias. The team should also look for facts that do not fit the idea."),

step("Your one-page problem-solving plan", 9, r"""
<p>Choose one real problem that keeps coming back, and use this page to plan your work on it. Pick something small enough to finish in about 90 days.</p>
<h3>The plan</h3>
<table><thead><tr><th>Part</th><th>Saltspray's leaking caps</th><th>Your problem</th></tr></thead><tbody>
<tr><td>Problem (what, where, since when, how much, standard)</td><td>Line 2, since 5 March, 0.5% of bottles leak; normal is below 0.2%</td><td></td></tr>
<tr><td>Yearly cost</td><td>$71,500</td><td></td></tr>
<tr><td>Containment, owner, end condition</td><td>Hold and check Line 2 stock; quality lead; until four good weeks</td><td></td></tr>
<tr><td>Team and leader</td><td>Five people, 16 hours each</td><td></td></tr>
<tr><td>Is / is-not: main clue</td><td>Not on Line 1; began after a repair</td><td></td></tr>
<tr><td>Verified cause and evidence</td><td>Wrong spring in head 3; dot count and swap test</td><td></td></tr>
<tr><td>Escape cause</td><td>Check recorded an average of four heads</td><td></td></tr>
<tr><td>Fixes and strength</td><td>Holder that fits one spring (strong); bins and release check (medium)</td><td></td></tr>
<tr><td>Owners and dates</td><td>One name and one date for each fix</td><td></td></tr>
<tr><td>Effectiveness check</td><td>0.2% or less over 120,000 bottles; checked by someone outside the team</td><td></td></tr>
<tr><td>Where else?</td><td>Other look-alike parts; filler checks</td><td></td></tr>
</tbody></table>
<h3>A simple schedule</h3>
<p>These times are a guide for a medium-sized problem. A safety incident follows its legal deadlines instead.</p>
<ul><li><strong>Days 1 to 3:</strong> contain, collect evidence, write the problem statement.</li>
<li><strong>Weeks 1 to 3:</strong> timeline, interviews, possible causes, tests.</li>
<li><strong>Weeks 4 to 8:</strong> choose, approve and install the fixes.</li>
<li><strong>Weeks 9 to 12:</strong> check the results, share the lesson, end the containment.</li></ul>
<h3>Where to go next</h3>
<p>These free Chmltech courses build on this one:</p>
<ul><li><strong><a href="../challenge-page/lean-six-sigma-foundations">Lean Six Sigma Foundations</a>:</strong> for larger improvement projects with more data.</li>
<li><strong>ISO 9001 and Quality Management Basics:</strong> to place corrective action inside a quality system.</li>
<li><strong>Maintenance and Reliability Basics:</strong> to prevent equipment failures before they happen.</li></ul>
<p>To practise, try the free <a href="../exams/quality-lean/Root_Cause_Analysis_Case_Study_Exam_100Q_V1.html">Root Cause Analysis Case Study Exam</a>.</p>
""", ["Pick one recurring problem that you can finish in about 90 days.",
      "Fill in the escape cause and the effectiveness check, the two parts people skip.",
      "Finish by asking where else the same cause could be."],
 "Fill in the 'Your problem' column today, even if some cells stay empty. Share the page with the people who do the work, and book the first meeting.",
 "Your plan has a verified cause and good fixes, but no effectiveness check. What could go wrong?",
 ["The case is closed while the problem continues", "The containment ends before the team is formed", "The team cannot write a clear problem statement", "The fixes become weaker because of the paperwork"], 0,
 "Without a check, nobody knows whether the fix worked, and the case may be closed too early."),
]

SCEN = dict(
 start="contain",
 curve_title="Projected control of the problem", curve_from_start=True, curve_start="start", curve_you="Your team's projected risk control", curve_ref="A well-run investigation",
 outcome_label="Outcome · 12 weeks after the first report",
 meters=[dict(key="adoption", label="Risk control", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "contain": dict(week="Day 1", title="The first report",
   text="A distributor sends a photo: the date codes on 40 bottles from Line 1 cannot be read. Without a code, Saltspray cannot trace a bottle in a recall. More stock from Line 1 is in the warehouse and on a truck.",
   choices=[
    dict(label="Send the distributor a replacement order today and ask the operators to watch the codes.", next="define", fx=dict(adoption=-7, trust=-2),
         why="This corrects one order. The warehouse and truck stock may have the same fault, and nobody is protecting the next customer."),
    dict(label="Stop Line 1 for the week and start replacing the coding machine.", next="define", fx=dict(adoption=-3, trust=-5),
         why="This is a costly solution before anyone knows the cause. Stock that has already left the line is still not covered."),
    dict(label="Hold Line 1 stock here, on the truck and at the distributor, and set who checks and when it ends.", next="define", fx=dict(adoption=9, trust=6),
         why="This is containment with a full scope, an owner and an end condition. Bottles without a readable code stay on hold, because they could not be traced in a recall."),
   ]),
  "define": dict(week="Day 3", title="Choosing where to look",
   text="The checked stock shows that 2% of bottles have bad codes. The production manager is sure the ink is poor and wants to change supplier.",
   choices=[
    dict(label="Change the ink supplier now and see if the codes improve.", next="interview", fx=dict(adoption=-7, trust=-3),
         why="Changing something before testing the idea costs time. The same ink works well on Line 2, so the idea does not fit the facts."),
    dict(label="Make an is/is-not table and split the bad codes by line, hour and bottle type.", next="interview", fx=dict(adoption=9, trust=6),
         why="The table shows bad codes only on Line 1 and only since the light bottle was introduced. Line 2 uses the same ink, so ink alone cannot be the cause."),
    dict(label="Ask all supervisors to vote on the most likely cause.", next="interview", fx=dict(adoption=-4, trust=1),
         why="A vote collects opinions and people like being asked. It does not test anything, and the loudest idea often wins."),
   ]),
  "interview": dict(week="Week 1", title="Talking to the operator",
   text="The bottles are wet when they reach the coder. An air blower should dry them. You learn that Priya, an operator, turned the blower down two weeks ago.",
   choices=[
    dict(label="Ask Priya to take you through the job and what made it hard to keep the setting.", next="fix", fx=dict(adoption=9, trust=11),
         why="She explains that the light bottles fell over at full air, so she turned it down to keep running. The other shift does the same. Now you know the real conflict."),
    dict(label="Record 'operator changed the setting' as the root cause and give a written warning.", next="fix", fx=dict(adoption=-9, trust=-13),
         why="This stops at a person. You never learn that the light bottles fall over, and other operators will now stay quiet."),
    dict(label="Turn the blower back up and send everyone a reminder not to touch it.", next="fix", fx=dict(adoption=-5, trust=-5),
         why="The light bottles start to fall over again, so someone will soon turn it down again. The reason for the change was not found."),
   ]),
  "fix": dict(week="Week 3", title="Choosing the fix",
   text="A controlled trial confirms it: wet bottles give bad codes and dry bottles give good ones. You have a budget for one main action.",
   choices=[
    dict(label="Retrain all operators on the correct blower setting and record their signatures.", next="verify", fx=dict(adoption=-5, trust=-3),
         why="Training is a weak action here. The operators knew the setting. The setting did not work for the light bottle."),
    dict(label="Add a person at the end of the line to look at every code.", next="verify", fx=dict(adoption=-2, trust=-2),
         why="This catches some bad codes at a cost every day. The cause stays, and tired eyes miss things."),
    dict(label="Fit side guides so light bottles stay up at full air, and fix the blower at that setting.", next="verify", fx=dict(adoption=11, trust=7),
         why="The guides remove the reason for turning the air down, and the fixed setting stops it from drifting. A strong action does not depend on memory."),
   ]),
  "verify": dict(week="Week 5", title="Is it solved?",
   text="The guides are in place. The first 100 bottles all have perfect codes, and the manager wants to close the case today.",
   choices=[
    dict(label="Close it. 100 perfect bottles show that the fix works.", next=None, fx=dict(adoption=-7, trust=-1),
         why="With no failures in 100, the true rate could still be about 3%. The old problem was only 2%, so this proves very little."),
    dict(label="Track the code rate for four weeks, on both shifts, then end the hold and check other lines.", next=None, fx=dict(adoption=9, trust=6),
         why="This tests the result under normal conditions, ends the containment on proof, and looks for the same cause elsewhere."),
    dict(label="Keep the case open and check every bottle by hand for the next year.", next=None, fx=dict(adoption=-2, trust=-6),
         why="Containment without an end wastes effort and tells people that you do not trust the fix. Use a planned check with a target."),
   ]),
 },
 endings=[
  dict(min=73, title="Solved and shared", text="Bad codes have almost disappeared, and four weeks of data prove it. Operators now report setting problems early, and the same check has been added to Line 2."),
  dict(min=50, title="Better, but not proven", text="Some good steps were taken, but a gap remains in the cause, the fix or the check. Expect the problem to return on a busy week."),
  dict(min=0, title="The problem will be back", text="The visible damage was repaired, but the cause is still there and people are less willing to talk. Try again with different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in investigations, not measured values.",
)

course = dict(
 id="root-cause-analysis-and-problem-solving",
 title="Root Cause Analysis and Problem Solving",
 tagline="Find out why problems keep coming back, prove the cause, and choose fixes that last.",
 summary=("Learn to find and fix the real causes of recurring problems, with 5 Whys, fishbone, Pareto and simple tests. Free beginner course for any workplace. "
          "You will write a clear problem statement, collect evidence, map and verify causes, and work out what a problem costs. "
          "You will build a timeline, interview people without blame, rank fixes by strength, write an A3 or 8D report and prove that the fix worked. "
          "A fictional Vancouver sauce maker with leaking caps and underfilled bottles runs through every module."),
 audience=["Supervisors and team leads who deal with the same problems again and again",
           "Operators and technicians who take part in investigations",
           "Quality and maintenance staff who write corrective action reports",
           "Office teams with recurring errors, delays or complaints"],
 outcomes=["Tell symptoms, causes, containment, correction and corrective action apart",
           "Write a problem statement with an is/is-not table and collect good evidence",
           "Use 5 Whys, fishbone, cause trees and Pareto charts, and know their limits",
           "Verify a cause with data and tests, and calculate the payback of a fix",
           "Lead a small investigation with a timeline and interviews without blame",
           "Choose strong fixes, prove that they worked and share the lesson"],
 modules=[
  dict(title="See the Problem Clearly", summary="Symptoms and causes, the three kinds of action, problem statements with is/is-not, and evidence.", steps=M1),
  dict(title="Tools to Find and Prove Causes", summary="5 Whys, fishbone and cause trees, Pareto with numbers, verifying causes and valuing a fix.", steps=M2),
  dict(title="Run the Investigation", summary="Team and timeline, interviews without blame, testing the cause, strong fixes and the report.", steps=M3),
  dict(title="Make It Last", summary="Effectiveness checks, sharing lessons, common traps and your one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="rca-action-type", type="classify", title="Which kind of action is it?", after_step=4,
       intro="Nine actions from Saltspray Foods, the course's fictional case company. Decide what each one does, then check your answers.",
       config=dict(categories=["Containment", "Correction", "Corrective action", "Collecting evidence"], items=[
        dict(text="Hold all Line 2 pallets until every bottle has been checked.", answer=0, why="It protects customers now, while the cause is still unknown."),
        dict(text="Photograph the capper settings before the shift changes them.", answer=3, why="It records facts that would soon disappear."),
        dict(text="Refill 54 underfilled bottles found this morning.", answer=1, why="It repairs bottles that are already wrong. The next batch is not changed."),
        dict(text="Fit a holder that accepts only the correct spring.", answer=2, why="It removes the way the error happened, so it should not return."),
        dict(text="Send a customer new bottles to replace a leaking carton.", answer=1, why="It puts one case right."),
        dict(text="Add an extra check at packing until the fix is proven.", answer=0, why="It is a temporary shield with an end condition."),
        dict(text="Mark caps with a colour for each capper head and count the leaks.", answer=3, why="It gathers data to show where the leaks come from."),
        dict(text="Add a sauce temperature limit to the start-up checklist, so the filler does not start on cold sauce.", answer=2, why="It acts on the cause of the first-hour underfills."),
        dict(text="Ask the distributor to set aside two pallets from the affected dates.", answer=0, why="Containment must also cover product that has already left the building."),
       ])),
  dict(id="rca-cost-calculator", type="calc", title="What does this problem cost, and does the fix pay?", after_step=8,
       intro="Work out the yearly cost of a recurring problem and how fast a fix pays for itself. The starting numbers are Saltspray's leaking caps from lesson 8. Replace them with your own.",
       config=dict(calc="rca_cost", note="Net saving = yearly cost × share the cause explains × share the fix removes, less the yearly cost of the fix. It assumes that handling hours fall in step with the defects. Hours saved are cash only if they cut overtime or go to other needed work. This is an estimate, not a forecast.")),
  dict(id="rca-date-code-sim", type="scenario", title="Lead the date code investigation", after_step=14,
       intro="A new problem at Saltspray Foods, the fictional Vancouver sauce maker: date codes that nobody can read. You lead the investigation. Make five decisions and watch their effect on risk control and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="stack", title="From symptom to root cause", caption="Click each layer. Quick fixes work on the top layer, and lasting fixes work near the bottom.",
       config=dict(top_label="What people see", layers=[
        dict(label="Root cause", text="The condition that lets loose caps happen. Lasting fixes work here."),
        dict(label="Direct cause", text="The cap is not tight enough. Retightening works here."),
        dict(label="Problem", text="Some Line 2 bottles leak at the cap."),
        dict(label="Symptom", text="Sticky cartons and complaints. Cleaning up works here."),
       ])),
  dict(step=3, type="compare", kicker="Two versions", title="Weak and strong problem statements", caption="Toggle between the two versions of the same problem.",
       config=dict(left=dict(title="Weak", points=["Operators do not tighten caps", "Names a group to blame", "Gives no numbers or dates", "Nobody can check it"]),
                   right=dict(title="Strong", points=["600 of 120,000 bottles leak on Line 2", "Since 5 March, up from below 0.2%", "Line 1 has not changed", "Anyone can check it"]))),
  dict(step=7, type="bars", title="The same defects, ranked by cost", caption="Cost of Line 2 defects over four weeks. Leaking caps are 25% of the count but 66% of the cost.",
       config=dict(unit="CA$", items=[dict(label="Leaking cap", value=4200, highlight=True), dict(label="Underfilled", value=1620), dict(label="Dented bottle", value=240), dict(label="Crooked label", value=192), dict(label="Other", value=144)],
                   note="By count the order is different: underfilled bottles come first (1,080 against 600).")),
  dict(step=9, type="timeline", kicker="Timeline", title="How the leaking caps unfolded", caption="Click each point. The cause came a week before the first complaint.",
       config=dict(phases=[
        dict(label="4 March", title="The change", items=["Spring replaced in head 3", "No test before restart"]),
        dict(label="5 March", title="The missed catch", items=["Average torque marked OK", "Leaking bottles are shipped"]),
        dict(label="11–25 March", title="The signals", items=["Three complaints", "Handled by different people"]),
        dict(label="1 April", title="The link", items=["Weekly review sees the pattern", "Containment and team start"])])),
  dict(step=12, type="flow", title="The eight disciplines (8D)", caption="Click each step to see what it adds to the report.",
       config=dict(steps=[
        dict(label="D1 Team", text="A small group that knows the process."),
        dict(label="D2 Problem", text="What, where, since when, how much."),
        dict(label="D3 Contain", text="Protect the customer now."),
        dict(label="D4 Causes", text="Verified cause and escape cause, with evidence."),
        dict(label="D5 Choose", text="Pick fixes and check they should work."),
        dict(label="D6 Do", text="Carry them out and check the results."),
        dict(label="D7 Prevent", text="Change the system so it cannot return."),
        dict(label="D8 Thank", text="Recognize the team."),
       ])),
  dict(step=13, type="cycle", title="The effectiveness loop", caption="Click each stage. If the check fails, go round again with what you learned.",
       config=dict(center="Proof", stages=[
        dict(label="Set target", text="Choose the measure, start level, target, period and checker."),
        dict(label="Apply fix", text="Put the fix in place and keep the containment."),
        dict(label="Measure", text="Count in the same way as before, long enough to be sure."),
        dict(label="Compare", text="Did it reach the target, and for the reason you expected?"),
        dict(label="Decide", text="Yes: end containment and share. No: return to the evidence."),
       ])),
 ],
 exam=[
  E("What makes a cause a root cause in this course?", ["Fixing it prevents a return, and you can act on it", "It is the first cause that the team wrote down", "It is always the fifth answer in a 5 Whys chain", "It is the cause that everyone in the team agrees on"], 0, "It must be deep enough to prevent a return and close enough for the organization to change."),
  E("A bakery sorts out burnt loaves at the end of the line every day and has done so for a year. What is this sorting?", ["Containment that has no end condition", "A corrective action that is working well", "A correction of the oven's root cause", "An effectiveness check of an earlier fix"], 0, "Sorting protects customers but leaves the cause in place. It needed an end condition and a real fix."),
  E("Which item does not belong in a problem statement?", ["The team's idea about the cause", "The date when the problem began", "The size of the gap from the standard", "The place where the problem occurs"], 0, "Keep causes out. The statement should contain only facts that others can check."),
  E("Printers in two offices use the same paper. Only the printer in office A jams. Someone blames the paper. What does an is/is-not view tell you?", ["Paper alone does not explain why office B has no jams", "Paper is proven, because office A uses it every day", "Office B will soon have jams, so paper is the cause", "Nothing, because the two offices cannot be compared"], 0, "A true cause must explain both where the problem is and where it is not."),
  E("After an equipment failure, what should be recorded first?", ["Positions, settings and readings on live screens", "Training records from the personnel files", "The purchase history of the failed machine", "The written procedure in the document system"], 0, "Record first what changes fastest. Files can usually wait."),
  E("What is an operational definition?", ["A rule so clear that different people count the same way", "A description of how the machine operates during the day", "A list of the operators who are trained to do the task", "A target for the number of defects allowed each month"], 0, "It lets different people judge the same item and reach the same answer."),
  E("A 5 Whys chain says: 'The report was late because the data came late, because the clerk is lazy.' What is the best next step?", ["Ask what made the data late, and look for evidence", "Accept it, because the chain has reached a person", "Add two more whys about why the clerk is so lazy", "Replace the clerk, and check if reports are on time"], 0, "'Lazy' is a judgement without evidence. Go back to the last fact and look for conditions."),
  E("What is the main limit of a single 5 Whys chain?", ["It follows one path when there may be several causes", "It needs special software and trained statisticians", "It can be used only for machines, not for office work", "It always takes more time than building a full cause tree"], 0, "Real problems often have several causes. One chain shows only one path."),
  E("A cause tree shows: wrong label shipped = label printed wrong AND final check missed it. What is the escape cause?", ["The reason why the final check missed it", "The reason why the label was printed wrong", "The customer who reported the wrong label", "The truck that carried the wrong label away"], 0, "The escape cause explains why the problem was not detected before it left."),
  E("A shop logs 500 errors: price 210, stock 140, address 90, other 60. What share do the top two make up?", ["70%", "42%", "60%", "88%"], 0, "(210 + 140) ÷ 500 = 350 ÷ 500 = 70%."),
  E("On a Pareto chart, 'Other' is the second-largest bar. What should the team do?", ["Look inside 'Other' and create better categories", "Remove 'Other' so the chart is easier to read", "Start the investigation with 'Other' as one cause", "Add the count of 'Other' to the largest category"], 0, "A large 'Other' hides information. Split it into categories that can be worked on."),
  E("The night shift makes 30% of the parts and 60% of the defects. What is the best conclusion?", ["Something linked to nights deserves a closer look", "Night workers are careless and must be retrained", "Night and day are equal once volume is considered", "Night work must stop until the cause has been found"], 0, "The share of defects is twice the share of parts, so the rate is high. It is a clue about conditions, not proof about people."),
  E("A problem costs $40,000 a year. One cause explains 50% of it, and a fix should remove 90% of that part. What is the yearly saving?", ["$18,000", "$20,000", "$36,000", "$56,000"], 0, "40,000 × 0.50 × 0.90 = $18,000."),
  E("A fix costs $6,000 once and has a net saving of $24,000 a year. What is the payback time?", ["3 months", "4 months", "6 months", "12 months"], 0, "24,000 ÷ 12 = $2,000 a month, and 6,000 ÷ 2,000 = 3 months."),
  E("Why should a timeline start before the problem appeared?", ["The change that caused it probably came earlier", "The report must be long enough for an auditor", "The first complaint always comes before the cause", "The team needs time to choose a suitable leader"], 0, "Causes come before effects, so look at what changed before the first sign."),
  E("Which interview question is best?", ["\"What did you see and do when the alarm started?\"", "\"Why did you not follow the alarm procedure?\"", "\"You heard the alarm and ignored it, is that right?\"", "\"Do you agree that the alarm was the main problem?\""], 0, "It is open and neutral. The others accuse the person or suggest the answer."),
  E("Staff often skip a safety form because it takes 20 minutes for a 5-minute job. What should the investigator do?", ["Find out how the form can be made to fit the job", "Ask all the staff to sign that they will use it", "Record 'careless staff' as the verified cause", "Add a second form to check that the first is done"], 0, "This is a violation caused by a rule that does not fit the work. Fix the rule, and keep the protection it was meant to give."),
  E("A scale check uses the average of six filling nozzles, and the average is fine. Customers still get light bags. What is the best next step?", ["Look at the results of each nozzle separately", "Check the average twice as often as before", "Raise the target so that the average is higher", "Tell customers that the average is in the limits"], 0, "An average can hide one bad nozzle. Separate results show it."),
  E("After a fix, a team checks 600 items and finds no faults. By the rule of three, how high could the true fault rate still be?", ["About 0.5%", "About 5%", "Exactly 0%", "About 0.05%"], 0, "3 ÷ 600 = 0.005, or about 0.5%, with 95% confidence."),
  E("Two different investigations both find that settings were changed and nobody checked afterwards. What is the best response?", ["Create a release check for every change of settings", "Retrain the two people who changed the settings", "Close both, because the two problems are different", "Ban all changes of settings on every machine"], 0, "A shared cause is systemic. One simple rule for changes can prevent many problems. Banning all changes would stop normal work."),
 ],
)

if __name__ == "__main__":
    write(course, "root-cause-analysis", __file__, lengths=True, shuffle_seed=1201, links=True)
