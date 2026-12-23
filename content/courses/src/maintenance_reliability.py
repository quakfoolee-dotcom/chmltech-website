"""Source for content/courses/maintenance-reliability.json (run: python3 content/courses/src/maintenance_reliability.py).

Maintenance and Reliability Basics: the next step after the OEE course. V5.170 (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

NASA = '<li>NASA (2008), <a href="https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf" rel="noopener">Reliability-Centered Maintenance Guide for Facilities and Collateral Equipment</a></li>'
PDM = '<a href="../post/predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost">Predictive maintenance when failures are rare</a>'

M1 = [
step("What maintenance is for", 6, r"""
<p>Maintenance exists to keep equipment doing the job the business needs from it. That sounds obvious, but it changes how you plan the work: you protect the <strong>function</strong>, not the machine for its own sake.</p>
<h3>Four words to get right</h3>
<ul><li><strong>Function:</strong> what you need the equipment to do, with a number where possible. Example: "supply dry air at 700 kPa to the whole plant".</li>
<li><strong>Failure:</strong> the equipment can no longer do that. A compressor that still runs but only holds 550 kPa has failed, because the function is lost.</li>
<li><strong>Failure mode:</strong> the way it fails, described so that someone can act on it. "Drive belt slips because it is worn" is a failure mode. "Compressor down" is not.</li>
<li><strong>Effect:</strong> what happens next. Production stops, a customer order is late, or someone could be hurt.</li></ul>
<p>Maintenance tasks act on failure modes. If you cannot name the failure mode that a task prevents or detects, the task may be wasted work.</p>
<h3>Some failures are hidden</h3>
<p>A <strong>hidden failure</strong> is one that nobody notices in normal running. A backup pump, a pressure relief valve or a guard interlock can be broken for months. You find out only when you need it. These items need planned checks, because they give no signal.</p>
<h3>Reliability, maintainability and availability</h3>
<p><strong>Reliability</strong> is how long equipment runs without failing. <strong>Maintainability</strong> is how quickly it can be restored. Together they give <strong>availability</strong>, the share of time it is ready for use. Module 2 puts numbers on all three.</p>
<h3>The company in this course</h3>
<p>We follow <strong>Capilano Packaging</strong>, a fictional Vancouver company with 90 staff that makes corrugated boxes. Its ageing <strong>folder-gluer</strong> (the machine that folds and glues printed sheets into boxes) limits what the plant can ship. Two old air compressors feed every line. Its three technicians spend most of each week on breakdowns. The free <strong>OEE</strong> course (overall equipment effectiveness) helps you find where machine time is lost. This course is the next step: how to stop losing it to failures.</p>
""", ["Maintenance protects the function you need, not the machine for its own sake.",
      "A failure mode says how equipment fails, in enough detail to act on.",
      "Hidden failures give no signal, so they need planned checks."],
 "Pick one important machine. Write its function with a number, then list three failure modes that could stop it doing that job.",
 "A compressor still runs, but it can no longer hold the pressure the plant needs. How should you describe it?",
 ["It has failed, because its required function is lost", "It has not failed, because the motor is still turning", "It has a hidden failure, because it is still running", "It is only a performance issue, not a maintenance one"], 0,
 "Failure is judged against the required function, not against whether the machine turns."),

step("Five maintenance strategies", 7, r"""
<p>There is no single best way to maintain equipment. There are five common strategies, and a good plan uses a mix, chosen one failure mode at a time.</p>
<table><thead><tr><th>Strategy</th><th>How it works</th><th>Fits when</th></tr></thead><tbody>
<tr><td>Run to failure</td><td>Use it until it breaks, then fix or replace it</td><td>Failure is safe, cheap and quick to fix</td></tr>
<tr><td>Time-based</td><td>Service or replace at a fixed interval of time, hours or cycles</td><td>The part clearly wears out with use, or a rule requires it</td></tr>
<tr><td>Condition-based</td><td>Check the condition, act when a limit is reached</td><td>The failure gives a warning you can see or measure</td></tr>
<tr><td>Predictive</td><td>Use the trend in condition data to forecast when to act</td><td>The warning develops steadily and the asset is worth the effort</td></tr>
<tr><td>Proactive</td><td>Remove the cause so that the failure happens less often</td><td>The same failure keeps coming back, or a design is weak</td></tr>
</tbody></table>
<h3>Run to failure is a choice</h3>
<p>Letting an office light burn out is sensible. Letting a compressor bearing seize because nobody looked at it is neglect. The difference is a decision made in advance: you know the consequences, you accept them, and the spare is ready.</p>
<h3>How the words overlap</h3>
<p>People use these terms differently. <strong>Preventive maintenance (PM)</strong> often means only time-based work. Some guides treat predictive maintenance as part of condition-based maintenance. In this course, condition-based means "act at a limit", and predictive means "use the trend to forecast". Agree on your own definitions and write them down.</p>
<h3>At Capilano</h3>
<p>The team uses all five. Warehouse lights run to failure. Compressor oil is changed at the maker's running hours. Glue nozzles are cleaned when the glue line is too thin. Bearing vibration is trended each month. And after three belt failures caused by a misaligned pulley, the pulley was aligned properly, which is proactive work.</p>
<h3>Sources</h3>
<ul class="sources">""" + NASA + r"""</ul>
""", ["Choose the strategy for each failure mode, not one strategy for the whole plant.",
      "Run to failure is valid only as a planned choice with acceptable consequences.",
      "Proactive work removes causes, so the failure happens less often."],
 "List five failure modes from your plant. Write the strategy you use today for each one, and the strategy that would fit best.",
 "A technician cleans the glue nozzles when the measured glue line falls below a set width. Which strategy is this?",
 ["Condition-based", "Time-based", "Planned run to failure", "Proactive redesign"], 0,
 "The measured condition, not the calendar, triggers the work."),

step("Failure patterns: why age is often a poor guide", 8, r"""
<p>Many maintenance plans assume that parts wear out at a known age, so replacing them on a schedule prevents failure. For some parts that is true. For many it is not.</p>
<h3>Three basic patterns</h3>
<ul><li><strong>Early-life failures:</strong> the risk is highest just after installation, then falls. Typical causes are poor fitting, wrong parts or start-up errors.</li>
<li><strong>Random failures:</strong> the risk stays about the same at every age. An old part is no more likely to fail this week than a new one.</li>
<li><strong>Wear-out failures:</strong> the risk climbs after a certain age. Belts, brake pads, cutting blades and filters often behave this way.</li></ul>
<p>Drawn together, they give the well-known "bathtub curve": high, then flat, then rising. Few items follow the whole curve.</p>
<h3>What the studies found</h3>
<p>In 1978 Nowlan and Heap reported on airline equipment for the US Department of Defense. They found no clear wear-out zone in 89% of the item types they studied. NASA's guide compares three studies, including one of US Navy equipment: age-related patterns made up 8% to 23% of items, and the rest showed no useful age limit. In the airline study, the largest group (68%) had its highest risk just after installation.</p>
<p>Do not copy these percentages to your plant. Aircraft and ships are not box plants, and simple parts in contact with product, such as blades and belts, do wear. The lesson is to <strong>ask which pattern fits</strong>, not to assume it.</p>
<h3>Why fixed replacement can hurt</h3>
<p>If the risk does not rise with age, replacing a working part gains nothing: the new part is just as likely to fail. It can even make things worse, because each intrusive job brings back the early-life risk of a fitting error.</p>
<p>At Capilano, the folder-gluer's feed belts wear out, so planned replacement works. Its proximity sensors fail at any age. For those, the team keeps a spare on the shelf and makes the swap fast.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Nowlan, F. S. and Heap, H. F. (1978), <a href="https://apps.dtic.mil/sti/pdfs/ADA066579.pdf" rel="noopener">Reliability-Centered Maintenance</a>, US Department of Defense</li>
""" + NASA + r"""
<li>NIST/SEMATECH, <a href="https://itl.nist.gov/div898/handbook/apr/section1/apr124.htm" rel="noopener">The bathtub curve</a>, e-Handbook of Statistical Methods</li></ul>
""", ["Failure risk can fall, stay flat or rise with age; find out which applies.",
      "Fixed-time replacement helps only when the risk rises with age.",
      "Intrusive work on healthy equipment can create new failures."],
 "Take the three parts you replace most often on a schedule. For each, note any evidence that its failure risk rises with age.",
 "A sensor's failure risk is the same at every age. What does replacing it every six months achieve?",
 ["Nothing useful, as the new one is just as likely to fail", "It halves the failures, since the sensors stay younger", "It removes early-life failures from the machine entirely", "It lengthens the average life of each sensor installed"], 0,
 "With constant risk, age gives no benefit, and each change adds a chance of a fitting error."),

step("Rank equipment by criticality", 7, r"""
<p>No small plant can give every machine the same care. <strong>Criticality ranking</strong> shows which equipment deserves the most attention, before you write a single maintenance task.</p>
<h3>A simple score</h3>
<p>Give each asset two scores from 1 to 5:</p>
<ul><li><strong>Consequence:</strong> how bad is a failure? Look at safety and environment, delivery, and repair cost. Use the <em>highest</em> of the three, so that a serious safety risk is never averaged away.</li>
<li><strong>Likelihood:</strong> how often does it fail? For example, 1 = less than once in five years and 5 = monthly or more.</li></ul>
<p>Multiply them. The result, from 1 to 25, is a rank, not a measurement: 20 is not "twice as critical" as 10.</p>
<h3>Capilano's first list</h3>
<table><thead><tr><th>Asset</th><th>Consequence</th><th>Likelihood</th><th>Score</th></tr></thead><tbody>
<tr><td>Folder-gluer</td><td>4 (delivery)</td><td>5</td><td>20</td></tr>
<tr><td>Air compressors</td><td>5 (whole plant stops)</td><td>3</td><td>15</td></tr>
<tr><td>Dust collector</td><td>5 (fire risk)</td><td>2</td><td>10</td></tr>
<tr><td>Cardboard baler</td><td>3 (repair cost)</td><td>3</td><td>9</td></tr>
<tr><td>Office air conditioning</td><td>1</td><td>2</td><td>2</td></tr>
</tbody></table>
<p>There are two compressors, but one alone cannot carry the full load. That is why their consequence score stays high. If a real standby existed, it would fall.</p>
<h3>Two rules that keep it honest</h3>
<ol><li><strong>Review every safety consequence of 4 or 5</strong>, whatever its total score. The dust collector scores less than the folder-gluer, but it still gets a full review.</li>
<li><strong>Legal duties come first.</strong> A low score never cancels a required inspection. In BC, for example, Technical Safety BC sets permit, inspection and relief-valve requirements for air receivers, the pressure tanks beside many compressors.</li></ol>
<p>Rank with operators, maintenance, production and safety in the same room. One or two hours is usually enough for the first 20 assets. Then use the next lab to match failure modes to strategies.</p>
<h3>Sources</h3>
<ul class="sources"><li>Technical Safety BC (2026), <a href="https://www.technicalsafetybc.ca/regulatory-resources/regulatory-notices/information-bulletin-air-receivers" rel="noopener">Information Bulletin: Air Receivers</a></li></ul>
""", ["Criticality = consequence × likelihood, scored from 1 to 5 each.",
      "Use the highest consequence, so a safety risk is never averaged away.",
      "A low score never cancels a legal inspection."],
 "Score your ten most important assets with an operator and a technician. Mark every asset with a safety consequence of 4 or 5.",
 "An asset scores 5 for safety consequence and 1 for likelihood, a total of 5. What should you do?",
 ["Review it fully, because its safety consequence is 5", "Leave it, because its total score is in the lowest fifth", "Average its scores so it compares fairly with the others", "Raise its likelihood to 5 so it reaches the top of the list"], 0,
 "High safety consequences are reviewed whatever the total score."),
]

M2 = [
step("MTBF, MTTR and availability", 9, r"""
<p>Three numbers tell you most of what you need to know about a machine's failures: how often it fails, how long it takes to fix, and what share of time it is ready.</p>
<h3>The definitions</h3>
<p><strong>MTBF</strong> (mean time between failures) is operating time divided by the number of failures. <strong>MTTR</strong> (mean time to repair) here means active repair time: finding the fault, fixing it and testing. It leaves out waiting. Some companies include waiting in MTTR, so always ask.</p>
<p>\[ \text{MTBF} = \frac{\text{operating hours}}{\text{failures}} \qquad \text{MTTR} = \frac{\text{active repair hours}}{\text{repairs}} \]</p>
<h3>Capilano's folder-gluer</h3>
<p>Last year it was scheduled for 4,000 hours and broke down 40 times. Each breakdown took 5 hours on average: 3 hours waiting for a technician, a decision or a part, and 2 hours of active repair (finding the fault, fixing it and testing). Planned maintenance was done outside scheduled hours, and changeovers count here as ready time.</p>
<ul><li>Downtime: \( 40 \times 5 = 200 \) hours. Operating time: \( 4{,}000 - 200 = 3{,}800 \) hours.</li>
<li>MTBF: \( 3{,}800 \div 40 = 95 \) hours. MTTR: 2 hours.</li></ul>
<h3>Two kinds of availability</h3>
<p><strong>Inherent availability</strong> counts only failures and active repair, as if support were perfect. <strong>Operational availability</strong> counts all maintenance downtime: repairs, planned stops and every wait.</p>
<p>\[ A_{\text{inherent}} = \frac{\text{MTBF}}{\text{MTBF}+\text{MTTR}} = \frac{95}{95+2} = 97.9\% \]</p>
<p>\[ A_{\text{operational}} = \frac{\text{uptime}}{\text{uptime}+\text{all downtime}} = \frac{3{,}800}{4{,}000} = 95.0\% \]</p>
<p>The gap is waiting, and it can often be cut without touching the machine. OEE availability is different again: it also counts changeovers and material shortages as losses.</p>
<h3>MTBF is not a life expectancy</h3>
<p>An MTBF of 95 hours does not mean "it will run 95 hours". It is an average. If failures are random with a constant rate, only about 37% of runs last as long as the MTBF. And with few failures the figure is very uncertain: in a NIST example, 800 hours with 2 failures gives an MTBF of 400 hours, but a 90% confidence range of about 127 to 2,251 hours.</p>
<h3>Sources</h3>
<ul class="sources">
<li>NASA Kennedy Space Center, <a href="https://extapps.ksc.nasa.gov/Reliability/Documents/160727.1_Availability_What_is_it.pdf" rel="noopener">Availability</a> (inherent, achieved and operational)</li>
<li>NIST/SEMATECH, <a href="https://itl.nist.gov/div898/handbook/apr/section4/apr451.htm" rel="noopener">Constant repair rate (HPP/exponential) model</a>, e-Handbook of Statistical Methods</li></ul>
""", ["MTBF is operating time ÷ failures; it is an average, not an expected life.",
      "Inherent availability ignores waiting; operational availability counts all maintenance downtime.",
      "A large gap between the two points to waiting time you can remove."],
 "For one machine, find last year's operating hours, number of breakdowns, repair hours and waiting hours. Calculate MTBF, MTTR and both availabilities.",
 "Repairs take 2 hours, but the machine waits 3 hours for people and parts. Which measure shows the waiting?",
 ["Operational availability", "Inherent availability", "MTTR as active repair time", "Neither type of availability"], 0,
 "Operational availability counts all downtime, including delays."),

step("What downtime costs and what prevention pays", 8, r"""
<p>"Downtime is expensive" does not win a budget. A clear number does. This lesson turns failures into dollars, then tests whether a preventive program pays for itself.</p>
<h3>Cost of one hour</h3>
<p>If the machine limits the plant's output and customers would buy more, a lost hour costs the <strong>contribution margin</strong> of the boxes not made: selling price minus the variable costs you avoid, such as board, glue and energy. Do not use full revenue. If you can make up the lost output later, the cost is the overtime and any late charges instead.</p>
<p>Capilano's folder-gluer averages 6,000 good boxes an hour at CA$0.10 of margin each: \( 6{,}000 \times 0.10 = \) CA$600 an hour. Crew wages are not added. They are paid either way and were not deducted from the margin, so adding them would count them twice.</p>
<h3>Cost of a year</h3>
<p>\( 200 \text{ hours} \times 600 = \) CA$120,000 of lost margin a year, before repair parts.</p>
<h3>Does prevention pay?</h3>
<p>The maintenance lead proposes a program for the folder-gluer:</p>
<ul><li><strong>One-time cost CA$18,000:</strong> a vibration tool, lubrication equipment, first critical spares and training.</li>
<li><strong>Yearly cost CA$12,000:</strong> 4 technician hours a week for 50 weeks at CA$60 an hour.</li>
<li><strong>Expected result:</strong> 30% fewer breakdowns, from 40 to 28.</li></ul>
<table><thead><tr><th>Step</th><th>Calculation</th><th>Result</th></tr></thead><tbody>
<tr><td>Downtime avoided</td><td>12 breakdowns × 5 h</td><td>60 h</td></tr>
<tr><td>Margin recovered</td><td>60 × CA$600</td><td>CA$36,000 a year</td></tr>
<tr><td>Net benefit</td><td>36,000 − 12,000</td><td>CA$24,000 a year</td></tr>
<tr><td>Payback</td><td>18,000 ÷ (24,000 ÷ 12)</td><td>9 months</td></tr>
</tbody></table>
<p>MTBF would rise to \( 3{,}860 \div 28 \approx 138 \) hours, and operational availability to 96.5%.</p>
<h3>Test the weak assumption</h3>
<p>The 30% is an estimate. At 15%, the net benefit falls to CA$6,000 and payback stretches to 36 months. The program covers its yearly cost only if breakdowns fall by at least 10%. Show both cases to whoever signs. The article <a href="../post/oee-project-payback">OEE project payback</a> uses the same approach on a larger project.</p>
""", ["On a bottleneck, an hour lost costs contribution margin, not revenue.",
      "Subtract the program's yearly cost before you calculate payback.",
      "Test the case at half the expected improvement."],
 "Work out the cost of one hour of downtime on your bottleneck. Ask finance to check the margin you used.",
 "A program avoids CA$50,000 of downtime a year, costs CA$20,000 a year to run and CA$15,000 to start. What is the payback?",
 ["6 months", "3.6 months", "9 months", "18 months"], 0,
 "Net benefit is CA$30,000 a year, or CA$2,500 a month: 15,000 ÷ 2,500 = 6 months."),

step("Choosing PM tasks and intervals", 8, r"""
<p>A good PM task names the failure mode it acts on, has a clear pass or fail limit and is done at an interval you can explain. "Check machine monthly" meets none of these.</p>
<h3>Three kinds of task</h3>
<ul><li><strong>Replace or restore</strong> at a set age, for parts that wear out.</li>
<li><strong>Inspect</strong> for a warning sign, for parts that give one. The time from the first detectable sign to the failure is the <strong>P-F interval</strong> (potential failure to functional failure). A common rule is to inspect at half that interval or less. Use a shorter gap when failure could hurt someone or cost a lot, and check that the time left is enough to get the part and plan the job.</li>
<li><strong>Test</strong> a hidden function, such as an alarm or a standby unit.</li></ul>
<h3>When does planned replacement save money?</h3>
<p>Two things must both be true: the failure risk rises with age, and a failure costs more than a planned change. Capilano looked at two parts. Each planned change costs CA$400 and is done outside production hours. Each failure costs CA$3,400: CA$400 plus 5 hours at CA$600. The lives of the last ten of each part averaged 20.4 weeks.</p>
<table><thead><tr><th>Part</th><th>Ten lives (weeks)</th><th>Run to failure</th><th>Replace at 13 weeks</th></tr></thead><tbody>
<tr><td>Feed belt (wears out)</td><td>14, 16, 18, 19, 20, 21, 22, 23, 25, 26</td><td>CA$167 a week</td><td>CA$31 a week</td></tr>
<tr><td>Sensor (random)</td><td>2, 4, 7, 10, 13, 17, 22, 29, 40, 60</td><td>CA$167 a week</td><td>CA$188 a week</td></tr>
</tbody></table>
<p>Run to failure is \( 3{,}400 \div 20.4 = \) CA$167 for both. With replacement at 13 weeks, none of these ten belts would have failed: \( 400 \div 13 = \) CA$31. Expect a little more in practice, because an occasional belt will fail early. For the sensor, five of ten still fail by week 13, and the ten sensors give only 101 weeks of use:</p>
<p>\[ \frac{5 \times 3{,}400 + 5 \times 400}{101} = 188 \text{ dollars a week} \]</p>
<p>Same average life, opposite answer.</p>
<p>Ten lives are a small sample, so treat this as a guide and review it. Our journal article """ + PDM + r""" tests such policies on larger data.</p>
<h3>Start with the manual</h3>
<p>Use the manufacturer's instructions as your first plan. In BC, OHS Regulation section 4.3 requires maintenance to follow the manufacturer's instructions and any applicable standard, or what a professional engineer specifies. So you may add useful checks, but do not cut or stretch required ones on your own judgement.</p>
<h3>Sources</h3>
<ul class="sources">
<li>HBK World, <a href="https://www.hbkworld.com/en/knowledge/resource-center/articles/optimum-preventive-maintenance-replacement-time" rel="noopener">Optimum preventive maintenance replacement time</a></li>
<li>West, G. (2016), <a href="https://reliabilityweb.com/articles/entry/rcm-on-condition-task-interval-determination" rel="noopener">RCM: On-condition task interval determination</a>, Reliabilityweb</li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-04-general-conditions" rel="noopener">OHS Regulation Part 4</a>, section 4.3</li></ul>
""", ["Every PM task needs a named failure mode, a limit and a reason for its interval.",
      "Planned replacement pays only if risk rises with age and failure costs more.",
      "Inspect at half the warning time or less, and start from the manual."],
 "Choose five PM tasks from your list. For each, write the failure mode, the pass or fail limit and the reason for the interval.",
 "A bearing gives about eight weeks of vibration warning before it fails. What is the longest sensible gap between checks?",
 ["Four weeks", "Eight weeks", "Twelve weeks", "Sixteen weeks"], 0,
 "Half the P-F interval gives time to detect the problem and plan the repair."),

step("Plan, schedule and protect hands-on time", 8, r"""
<p>Many maintenance teams work hard all day but spend little of it on the machines. The cure is not to work faster. It is to have the right information, parts and access ready before the job starts.</p>
<h3>The work order</h3>
<p>A <strong>work order</strong> is the record of one job: the asset, the problem, the priority, the plan and what was found. Every job longer than a few minutes should have one, including emergencies, or you will never see the real workload.</p>
<h3>Planning is not scheduling</h3>
<ul><li><strong>Planning</strong> answers what and how: job steps, skills, hours, parts, tools, permits and lockout procedure.</li>
<li><strong>Scheduling</strong> answers when and who: agreed each week with production, using only jobs that are ready to start.</li></ul>
<h3>Wrench time</h3>
<p><strong>Wrench time</strong> is the share of a technician's available time spent hands-on, not walking, waiting or looking for parts. Maintenance planning author Doc Palmer puts it at about 35% in most plants, and says good planning and scheduling can raise it to about 55%. It measures the <em>system</em>, not the person. Never use it to rank technicians.</p>
<p>Capilano has three technicians on 40-hour weeks. After meetings, training and leave, about 100 hours a week are available. At 35%, that is 35 hands-on hours. At 45%, it is 45: 29% more repair work from the same people.</p>
<h3>Backlog</h3>
<p>The <strong>ready backlog</strong> is approved work that is planned and could start now, measured in weeks:</p>
<p>\[ \text{Backlog} = \frac{350 \text{ planned hours}}{100 \text{ hours per week}} = 3.5 \text{ weeks} \]</p>
<p>A few weeks is healthy, because the scheduler has jobs to choose from. Near zero, technicians run out of planned work. If it keeps growing, you need more hours, less work or stricter priorities. Watch the trend rather than one target.</p>
<h3>Two priorities are not enough, ten are too many</h3>
<p>Capilano uses four: emergency (safety or line down), this week, next scheduled stop, and when convenient. A planner and a production supervisor agree them together, so that "urgent" keeps its meaning.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Palmer, D. (2019), <a href="https://www.plantservices.com/planned-maintenance/planning-and-scheduling/article/11295301/understanding-the-math-of-maintenance-planning-and-scheduling" rel="noopener">Understanding the math of maintenance planning and scheduling</a>, Plant Services</li></ul>
""", ["Planning sets what and how; scheduling sets when and who.",
      "Wrench time measures the system, not the technician.",
      "Ready backlog in weeks = planned hours ÷ available hours per week."],
 "Take your next three planned jobs. For each, check that steps, hours, parts, tools and lockout procedure are ready before it goes on the schedule.",
 "Ready work totals 480 hours, and the team has 120 hours available each week. What is the ready backlog?",
 ["4 weeks", "0.25 weeks", "3 weeks", "12 weeks"], 0,
 "480 ÷ 120 = 4 weeks of ready work."),
]

M3 = [
step("Clean, inspect, lubricate: care every day", 7, r"""
<p>Dirt, loose fasteners and poor lubrication cause many failures that look like bad luck. Preventing them costs little, and the people best placed to notice are those who run the machine.</p>
<h3>TPM and operator care</h3>
<p><strong>Total productive maintenance (TPM)</strong> is an approach developed in Japan that makes equipment care everyone's job, not only the maintenance department's. Its best-known part is <strong>autonomous maintenance</strong>: trained operators do simple cleaning, inspection and lubrication, and technicians do the skilled work.</p>
<p>Wiping a machine is an inspection. A clean frame shows a fresh oil leak, a crack or a loose bolt. A dirty one hides them. In BC, cleaning and lubricating count as maintenance (Lesson 12). Never wipe or grease near moving parts: stop and lock out first, unless the written procedure lets you do the task safely from outside the guards.</p>
<h3>Lubrication: five rights</h3>
<p>Right lubricant, right place, right amount, right time, right method. The usual mistakes are:</p>
<ul><li><strong>Too much grease.</strong> An overfilled bearing runs hot and can fail. More is not safer.</li>
<li><strong>Mixed greases.</strong> Different thickeners may be incompatible and turn soft or stiff. Label every gun and fitting.</li>
<li><strong>Dirt pushed in.</strong> Wipe the fitting and the nozzle first.</li></ul>
<h3>Compressed air leaks</h3>
<p>The Compressed Air Challenge, a US industry program, estimates that poorly maintained systems can lose 20% to 30% of their output through leaks, and that well-kept ones should be under 10%. For Capilano, leaks also overload two old compressors. The team tags leaks during weekly rounds, repairs them and checks the repair.</p>
<h3>A good operator round</h3>
<table><thead><tr><th>Check</th><th>Normal</th><th>If not</th></tr></thead><tbody>
<tr><td>Glue pressure gauge</td><td>Needle in the green band</td><td>Call the lead hand</td></tr>
<tr><td>Oil level sight glass</td><td>Between the two lines</td><td>Tag it and tell maintenance</td></tr>
<tr><td>Belt area, from outside the guard</td><td>No squeal, no dust pile</td><td>Raise a work request</td></tr>
</tbody></table>
<p>Keep it under ten minutes, with photos of "normal". Operators must never remove guards or reach into equipment on a round. Any task that needs that is locked out and done by trained people.</p>
<p>Most important: act on what operators report. If tags stay up for months, the reports stop.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Nakajima, S. (1988), <a href="https://books.google.com/books/about/Introduction_to_TPM.html?id=XKc28H3JeUUC" rel="noopener">Introduction to TPM: Total Productive Maintenance</a>, Productivity Press</li>
<li>ExxonMobil (2009), <a href="https://www.mobil.com/lubricants/-/media/Files/global/us/industrial/tech-topics/tt-electric-motor-bearing-lubrication-guide.pdf" rel="noopener">Guide to electric motor bearing lubrication</a></li>
<li>Compressed Air Challenge (2026), <a href="https://www.compressedairchallenge.org/data/sites/1/media/library/factsheets2026/fact-sheet-7-compressed-air-system-leaks_updated2026.pdf" rel="noopener">Fact Sheet 7: Compressed Air System Leaks</a></li></ul>
""", ["Cleaning is inspection: a clean machine shows leaks, cracks and loose parts.",
      "Too much grease, mixed greases and dirt all damage bearings.",
      "Operator rounds last only if reported problems are fixed."],
 "Write a round of five checks for one machine. Add what normal looks like and what to do if it is not normal.",
 "A technician adds extra grease at every visit 'to be safe'. What is the main risk?",
 ["The bearing overheats and fails early", "The bearing turns too freely and wears out", "The grease evaporates and must be replaced", "There is no risk, only a small waste of grease"], 0,
 "Overfilling a bearing raises its temperature and can cause failure."),

step("Condition monitoring: hear it before it breaks", 8, r"""
<p>Many failures announce themselves weeks ahead, in signals people cannot easily sense. <strong>Condition monitoring</strong> means measuring those signals regularly, so that you can plan the repair.</p>
<h3>Four common methods</h3>
<table><thead><tr><th>Method</th><th>Good at finding</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>Vibration</td><td>Imbalance, misalignment, looseness, bearing and gear damage in rotating machines</td><td>Readings vary with speed and load; compare like with like</td></tr>
<tr><td>Temperature (infrared camera or spot reading)</td><td>Hot electrical connections, overloaded motors, blocked flow, friction</td><td>Shiny surfaces mislead the camera; open panels only with qualified electrical workers</td></tr>
<tr><td>Oil analysis</td><td>Wear metals, water, dirt and worn-out oil</td><td>Take samples the same way each time</td></tr>
<tr><td>Ultrasound</td><td>Air and vacuum leaks, some electrical discharge, some bearing and lubrication problems</td><td>Needs a trained ear and a clear line to the source</td></tr>
</tbody></table>
<p>Simple measurements count too: motor current, pressure drop across a filter, cycle time, and what operators see, hear and smell.</p>
<h3>Baseline, trend, limit, action</h3>
<ol><li><strong>Baseline:</strong> measure while the machine is healthy.</li>
<li><strong>Trend:</strong> same point, same load, same method each time.</li>
<li><strong>Limit:</strong> set an alert (look closer), an alarm (plan a repair) and a stop limit (shut down now). Start with the maker's or a published limit, then adjust.</li>
<li><strong>Action:</strong> decide in advance who does what. A reading without an action is a waste.</li></ol>
<h3>At Capilano</h3>
<p>A technician takes vibration readings every four weeks on the compressors. In March one bearing rose above its alert. A second reading a week later confirmed it. The team ordered the bearing, planned the job for a Saturday and lost no production.</p>
<h3>When to go predictive</h3>
<p>Sensors and software can forecast remaining life, but models need failure history, and small plants have little of it. Our journal article """ + PDM + r""" found that the sensible first step is a dated failure log plus the condition signals you already have. Start with handheld tools on critical machines. Add sensors where a failure is costly and develops too fast for monthly rounds.</p>
<h3>Sources</h3>
<ul class="sources">""" + NASA + r"""</ul>
""", ["Vibration, temperature, oil and ultrasound each find different problems.",
      "Compare with a healthy baseline, at the same point and the same load.",
      "Decide the action for each limit before you take the first reading."],
 "Choose one critical rotating machine. Write down where you will measure, at what load, how often, and what happens at the alert and at the alarm.",
 "One vibration reading is well above the trend but below the stop limit, and the machine sounds normal. What is the best next step?",
 ["Repeat it at the same point and load, then plan", "Strip the machine down at once to find the fault", "Ignore it until the machine becomes noisy", "Delete the reading, since it does not fit the trend"], 0,
 "Confirm it promptly. A second like-for-like reading separates a real change from a measuring error. Above the stop limit, shut down first."),

step("Spare parts: what to keep on the shelf", 7, r"""
<p>The wrong part on the shelf ties up cash. The right part missing stops the plant. Because spares sit still for months or years, the usual stock rules do not work well for them.</p>
<h3>Ask four questions</h3>
<ol><li><strong>What stops</strong> if this part fails? The whole plant, one line, or nothing because a standby exists?</li>
<li><strong>How long</strong> to get one, really? Use what suppliers delivered, not what they quoted.</li>
<li><strong>How often</strong> is it likely to fail? Count all the machines that use it.</li>
<li><strong>What does it cost</strong> to buy and hold?</li></ol>
<h3>A quick test</h3>
<p>Compare the yearly cost of holding one spare with the yearly downtime cost it avoids. Capilano's folder-gluer has a servo drive (the electronics that control a motor):</p>
<ul><li>Price CA$6,000. Holding cost at 20% a year (money tied up, space, ageing): CA$1,200 a year.</li>
<li>Likely failures: about one in five years, or 0.2 a year.</li>
<li>Without a spare: 10 working days' wait. The machine is scheduled for 16 hours a day, so 160 hours at CA$600 is CA$96,000.</li>
<li>Expected downtime cost avoided: \( 0.2 \times 96{,}000 = \) CA$19,200 a year.</li></ul>
<p>CA$19,200 against CA$1,200: keep one. The drive uses nothing in most years, so a rule that says "scrap what has not moved in 24 months" would remove exactly the wrong part. The article <a href="../post/stocking-critical-spare-parts-under-uncertainty-when-abc-analysis-and-safety-stock-formulas-fail">Stocking critical spare parts under uncertainty</a> gives the full method.</p>
<h3>Other ways to cover the risk</h3>
<ul><li>A supplier agreement to hold the part for you.</li>
<li>A quick repair service with a written turnaround time.</li>
<li>Sharing an expensive spare with a sister plant.</li></ul>
<h3>Look after the store</h3>
<p>Store bearings flat, dry and in their packaging. Turn the shafts of stored motors as the maker advises. Record each part's machine, shelf location and drawing or model number. Old electronic parts may be discontinued, so check each year whether critical ones can still be bought. For safety-critical parts, set a minimum stock from the safety review, not from cost.</p>
""", ["Decide spares by consequence, lead time and failure rate, not by past usage.",
      "Compare the yearly holding cost with the expected downtime avoided.",
      "Supplier stock, repair agreements and sharing can replace buying a spare."],
 "List the five parts whose absence would stop your bottleneck longest. Check the real lead time and whether each is on the shelf and usable.",
 "A critical drive has not been used for three years. Finance wants to scrap it. What should decide the question?",
 ["The downtime risk compared with its holding cost", "The number of months since it was last issued", "Its rank by yearly usage value in the ABC report", "The purchase price that was paid for it originally"], 0,
 "Slow movement is normal for critical spares. Consequence and lead time decide."),

step("Safe work: lockout and energy isolation in BC", 8, r"""
<p>Maintenance puts hands where machines move. A machine that starts, drops or releases pressure during a job can kill. This lesson is <strong>awareness only</strong>. It does not qualify you to lock out equipment. Use your employer's written procedures, training and qualified people.</p>
<h3>The rules in British Columbia</h3>
<p>Part 10 of the <strong>Occupational Health and Safety Regulation</strong>, enforced by WorkSafeBC, covers de-energization and lockout. The key ideas, in plain words:</p>
<ul><li>If unexpected start-up or release of energy could injure someone, the energy must be isolated and controlled.</li>
<li>Maintenance includes cleaning, lubricating and clearing blockages, not only repair.</li>
<li>Employers provide personal locks and written procedures. Combination locks are not allowed.</li>
<li>Each worker applies their own lock, marked with their name, keeps the key and takes the lock off when their work is done.</li>
<li>Each worker verifies that all energy sources are locked out <strong>before</strong> starting.</li>
<li>Parts that could move must be secured. Special steps apply to group lockout, shift changes and removing an absent worker's lock. The few exceptions are narrow; read section 10.11 before relying on one.</li></ul>
<p><strong>CSA Z460</strong>, <em>Control of hazardous energy: Lockout and other methods</em>, is the Canadian standard behind many company programs. The version we found listed in December 2026 is Z460:20, reaffirmed in 2025. Check for the current edition, and check the regulation online, because both change. Other provinces have their own rules.</p>
<h3>Five basic steps</h3>
<p>WorkSafeBC describes five steps: identify the equipment, shut it down, de-energize every energy source, apply personal locks, then test. The usual test is to try to start it with everyone clear, then return the controls to off. A failed start proves only that the drive is isolated. Also check that air pressure is released, raised parts are blocked, and heat and springs are safe. Before restart, put the guards back, remove tools, check that everyone is clear, and then remove your own lock.</p>
<h3>More than electricity</h3>
<p>On Capilano's folder-gluer, the main switch leaves danger behind: compressed air in cylinders, a raised section held up by pressure, hot glue and springs under tension. A written procedure lists every energy source, its isolation point and how to check it is at zero.</p>
<h3>Stops that are not lockout</h3>
<p>An emergency stop or a stop button does not isolate energy. Nor does a tag alone, or a colleague standing at the panel. Clearing a jam "just for a second" is when people lose fingers. Clearing a jam counts as maintenance, so stop the machine and lock it out, even if it has guards. Opening an interlocked guard door is not lockout either. During normal production, lock out whenever a task could expose someone to movement or energy and the safeguards do not fully protect them.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-10-de-energization-and-lockout" rel="noopener">OHS Regulation Part 10: De-energization and Lockout</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/health-safety/tools-machinery-equipment/lockout" rel="noopener">De-energization and lockout</a> (steps and resources)</li>
<li>CSA Group, <a href="https://www.csagroup.org/store/product/CSA%20Z460%3A20/" rel="noopener">CSA Z460:20 (R2025)</a></li></ul>
""", ["In BC, Part 10 of the OHS Regulation covers lockout, including cleaning and clearing jams.",
      "Each worker uses their own lock and verifies isolation before starting.",
      "An emergency stop is not lockout; check air, gravity, heat and springs too."],
 "Find the written lockout procedure for one machine. Ask the person responsible whether it lists every energy source and how to verify each one.",
 "An operator wants to clear a jam inside a guarded machine after pressing the emergency stop. What is right?",
 ["Stop, and follow the written lockout procedure first", "Go ahead, since an emergency stop isolates the power", "Go ahead if a colleague stands beside the stop button", "Hang a warning tag on the panel, then reach in quickly"], 0,
 "An emergency stop does not isolate energy, and clearing blockages counts as maintenance."),
]

M4 = [
step("CMMS: record what you will use", 7, r"""
<p>A <strong>CMMS</strong> (computerized maintenance management system) stores your equipment list, work orders, PM schedule and spare parts. It makes a good process easier. It does not create one.</p>
<h3>What a CMMS should do for you</h3>
<ul><li>Hold one list of assets, each with a unique number and a criticality rank.</li>
<li>Issue PM work orders on time, by calendar or running hours.</li>
<li>Take work requests from operators, ideally by phone with a photo.</li>
<li>Keep the history of each asset and link spare parts to it.</li></ul>
<p>With few assets, a shared spreadsheet can work for the first months. Move on when you cannot see overdue work, or when two people overwrite each other.</p>
<h3>Record little, record it well</h3>
<p>For every breakdown, capture these fields:</p>
<table><thead><tr><th>Field</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Asset number</td><td>History by machine</td></tr>
<tr><td>Time stopped, repair started, running again</td><td>Separates waiting from repair, and gives MTBF</td></tr>
<tr><td>Part that failed, and how</td><td>The failure mode</td></tr>
<tr><td>Cause, if known, and action taken</td><td>Prevents repeats; "unknown" is an honest answer</td></tr>
<tr><td>Age or hours of the failed part</td><td>Shows whether the pattern is wear-out or random</td></tr>
<tr><td>Hours and parts used</td><td>Cost and planning</td></tr>
</tbody></table>
<h3>Good and bad closing notes</h3>
<p>Here is a note from before the 13-week replacement began. "Fixed gluer" tells the next person nothing. "Feed belt 2 snapped at the splice after 21 weeks. Splice was glued crooked. Replaced belt and checked alignment" gives the mode, the age, the cause and the action in under 20 words.</p>
<h3>Codes people will use</h3>
<p>Keep pick-lists short: about ten failure codes for each type of machine. Agree them with the technicians. If "other" is chosen often, read the notes and improve the list.</p>
<h3>Capilano's start</h3>
<p>The team loaded only its 20 most critical assets first, not all 140. Records for those 20 were nearly complete within two months. The rest followed. When the old spreadsheet was imported, duplicates and scrapped machines were removed first, because poor data in means poor reports out.</p>
<h3>Watch the start-up trap</h3>
<p>Do not switch on hundreds of supplier PM tasks in one day. The overdue list grows at once and people learn to ignore it. Load tasks in stages, starting with legal, safety and critical work. This staging is for the system, not for the duty: keep doing the maintenance that the manufacturer requires on every machine, using your present checklists, until each task is loaded.</p>
""", ["A CMMS supports a good process but does not create one.",
      "Record three times: stopped, repair started, running again.",
      "Start with critical assets and short code lists, then expand."],
 "Read the last ten closed work orders for your bottleneck. In how many can you find the failed part, the failure mode and the waiting time?",
 "Which times should you record to separate waiting from repair?",
 ["Stopped, repair started and running again", "Shift start, lunch break and shift end", "Work order opened and invoice paid", "Only the total length of the stop"], 0,
 "Those three times split the stop into waiting and active repair."),

step("KPIs and a review rhythm", 8, r"""
<p>A few measures, reviewed often, beat a long report nobody reads. Choose some that show results and some that show whether the daily work is being done.</p>
<h3>Leading and lagging</h3>
<p><strong>Lagging</strong> measures show what already happened. <strong>Leading</strong> measures show activity that shapes future results. You need both.</p>
<table><thead><tr><th>Measure</th><th>Type</th><th>How to calculate it</th></tr></thead><tbody>
<tr><td>Downtime from breakdowns</td><td>Lagging</td><td>Hours, by asset and failure mode</td></tr>
<tr><td>MTBF and MTTR</td><td>Lagging</td><td>As in Module 2, one asset at a time</td></tr>
<tr><td>PM compliance</td><td>Leading</td><td>PM tasks done on time ÷ PM tasks due</td></tr>
<tr><td>Planned work</td><td>Leading</td><td>Hours on planned jobs ÷ all maintenance hours</td></tr>
<tr><td>Schedule compliance</td><td>Leading</td><td>Scheduled jobs finished ÷ jobs scheduled for the week</td></tr>
<tr><td>Ready backlog</td><td>Leading</td><td>Ready hours ÷ weekly available hours</td></tr>
</tbody></table>
<h3>One week at Capilano</h3>
<p>PM tasks due 25, done on time 22: compliance is 88%. Maintenance hours 100, planned 60: planned work is 60%. Jobs scheduled 20, finished 15: schedule compliance is 75%. Together they say that most PM is done, but breakdowns still disturb the plan. First check whether any of the three late PM tasks was critical or required by law.</p>
<h3>Do not chase 100%</h3>
<p>Doc Palmer suggests expecting schedule compliance between 40% and 90%. A score above 90% often means that the schedule was not full. Any measure can be gamed: a PM ticked but not done scores the same as a real one. So check a few completed tasks at the machine each month.</p>
<h3>The rhythm</h3>
<ul><li><strong>Daily, 10 minutes:</strong> safety, yesterday's breakdowns, today's jobs. With production.</li>
<li><strong>Weekly, 30 minutes:</strong> agree next week's schedule, backlog and overdue critical PM.</li>
<li><strong>Monthly, 60 minutes:</strong> top five failure modes, MTBF trend, one root cause study.</li>
<li><strong>Yearly:</strong> review criticality, PM tasks, spares and lockout procedures.</li></ul>
<p>Look at MTBF over several months. With only a few failures, one good or bad week means nothing.</p>
<h3>Sources</h3>
<ul class="sources"><li>Palmer, D. (2026), <a href="https://www.plantservices.com/voices/palmers-planning-corner/article/55361071/do-you-know-the-purpose-and-principles-of-maintenance-planning-and-scheduling" rel="noopener">Do you know the purpose and principles of maintenance planning and scheduling?</a>, Plant Services</li></ul>
""", ["Use a few leading and lagging measures together.",
      "Very high schedule compliance can mean the schedule was not full.",
      "Review daily, weekly, monthly and yearly, each with its own purpose."],
 "Choose two lagging and two leading measures. Write who collects each one, and in which meeting it is discussed.",
 "PM compliance is 98%, but breakdowns are not falling. What should you check first?",
 ["Whether the tasks address the failures that happen", "Whether compliance can be pushed from 98% to 100%", "Whether to add more tasks of the same kind to the list", "Whether to stop recording breakdowns for a few months"], 0,
 "Doing the wrong tasks on time does not prevent failures."),

step("Common mistakes and how to avoid them", 7, r"""
<p>Most maintenance programs do not fail because of technology. They fail in predictable ways. Knowing them in advance is cheap.</p>
<h3>Eight mistakes</h3>
<table><thead><tr><th>Mistake</th><th>Do this instead</th></tr></thead><tbody>
<tr><td>Copying every task from every manual on day one</td><td>Load legal, safety and critical work first and the rest in stages; keep required maintenance going meanwhile</td></tr>
<tr><td>"Check" tasks with no limit</td><td>Write what good looks like: a number, a photo, a mark</td></tr>
<tr><td>Replacing healthy parts on a guess</td><td>Ask which failure pattern applies, and inspect first where a warning exists</td></tr>
<tr><td>Skipping PM to meet a rush order, again and again</td><td>Agree a PM window with production, and set a new date the same day if it moves</td></tr>
<tr><td>Fixing the same failure many times</td><td>Study the cause after the second repeat</td></tr>
<tr><td>Buying sensors before the basics</td><td>Get failure records, lubrication and alignment right first</td></tr>
<tr><td>Treating MTBF as a promise</td><td>Use it as a trend, with the number of failures beside it</td></tr>
<tr><td>Keeping knowledge in one person's head</td><td>Write job plans and train a second person</td></tr>
</tbody></table>
<h3>Temporary fixes</h3>
<p>Tape, clamps and bypasses keep a line running, then become permanent. Put each one on a list with an owner and an end date. Never bypass a guard, an interlock or a relief device as a temporary fix. Take the equipment out of service instead.</p>
<h3>More maintenance is not always better</h3>
<p>Each time a machine is opened, dirt can enter, a bolt can be missed or a wire pulled. After a big shutdown, watch for early failures and record them. If a task has never found anything in years, question it: does it act on a real failure mode, and is it required by law, the manufacturer or an insurer? Change it only through the right approval.</p>
<h3>What the evidence says</h3>
<p>A 2020 study by the US agency NIST surveyed manufacturers. The quarter that relied most on reactive maintenance reported 3.3 times as much downtime as the quarter that relied least: 13.0% of planned time against 4.0%. Read it with care. It used 71 responses, and it shows a link, not proof of cause. Still, it points the same way as experience on the floor.</p>
<h3>Sources</h3>
<ul class="sources"><li>Thomas, D. S. and Weiss, B. A. (2020), <a href="https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-34.pdf" rel="noopener">Economics of Manufacturing Machinery Maintenance</a>, NIST AMS 100-34</li></ul>
""", ["Start small on critical assets and keep a pace you can hold.",
      "Give every temporary fix an owner and an end date; never bypass safety devices.",
      "Question tasks that find nothing, but change them only with the right approval."],
 "Mark the three mistakes in the table that are most like your plant today. Choose one to correct this month and name an owner.",
 "The same bearing has failed three times this year, and each repair went well. What is missing?",
 ["A study of why the bearing keeps failing", "A faster repair with a second technician", "A larger stock of the same bearing", "A more detailed purchase order for parts"], 0,
 "Good repairs restore the machine. Only removing the cause stops the repeats."),

step("Your one-page maintenance improvement plan", 8, r"""
<p>Bring the course together on one page. Pick one critical machine and plan the next 90 days. Fill in the right-hand column with your own facts. The middle column shows Capilano's version.</p>
<table><thead><tr><th>Item</th><th>Capilano's example</th><th>Your plan</th></tr></thead><tbody>
<tr><td>Machine and function</td><td>Folder-gluer: 6,000 good boxes an hour, on schedule</td><td></td></tr>
<tr><td>Criticality</td><td>Consequence 4 × likelihood 5 = 20</td><td></td></tr>
<tr><td>Baseline</td><td>40 breakdowns, MTBF 95 h, MTTR 2 h, wait 3 h, operational availability 95.0%</td><td></td></tr>
<tr><td>Cost of downtime</td><td>200 h × CA$600 = CA$120,000 a year</td><td></td></tr>
<tr><td>Top three failure modes</td><td>Feed belt wear, glue nozzle blockage, sensor failure</td><td></td></tr>
<tr><td>Strategy and tasks</td><td>Belts: replace at 13 weeks. Nozzles: clean at a set glue-line width. Sensors: spare and a quick swap</td><td></td></tr>
<tr><td>Spares and condition checks</td><td>One servo drive and two sensors on the shelf; vibration readings every four weeks</td><td></td></tr>
<tr><td>Safety</td><td>Lockout procedure reviewed by a qualified person before work starts</td><td></td></tr>
<tr><td>Measures and reviews</td><td>PM compliance, planned work, MTBF; daily, weekly and monthly reviews</td><td></td></tr>
<tr><td>Target and owner</td><td>30% fewer breakdowns in a year; owner: maintenance lead; first review in 30 days</td><td></td></tr>
</tbody></table>
<h3>A 90-day path</h3>
<ul><li><strong>Days 1 to 30:</strong> rank assets, collect the baseline, start recording the three times for every stop.</li>
<li><strong>Days 31 to 60:</strong> write tasks for the top three failure modes, get spares, train operators for a short round.</li>
<li><strong>Days 61 to 90:</strong> hold the weekly schedule meeting, study one repeat failure, compare with the baseline.</li></ul>
<p>Ninety days will show whether the new habits hold. A reliable change in MTBF usually needs longer.</p>
<h3>Where to go next</h3>
<ul><li><strong>OEE: Measuring and Improving Equipment Effectiveness</strong> to see breakdowns beside changeovers, speed and quality losses.</li>
<li><strong>Root Cause Analysis and Problem Solving</strong> to stop repeat failures at the source.</li>
<li><strong>Workplace Transformation via 5S Mastery</strong> to build the clean, organized workplace that operator care needs.</li></ul>
""", ["Plan one critical machine on one page before you expand.",
      "Take the baseline first, or you cannot show an improvement.",
      "Judge new habits at 90 days, and MTBF over a longer period."],
 "Complete the right-hand column for one machine. Leave a blank where you do not know; each blank is an action for the next 30 days.",
 "Which part of the plan should be done before any improvement starts?",
 ["The baseline of failures, time lost and cost", "The final report on the savings achieved", "The rollout to all the other machines", "The purchase of wireless sensors for each asset"], 0,
 "Without a baseline you cannot tell whether anything improved."),
]

SCEN = dict(
 start="focus",
 curve_title="Projected reliability after the program starts", curve_from_start=True, curve_start="start", curve_you="Your plant's projected reliability outlook", curve_ref="A steady, planned program",
 outcome_label="Outcome · 12 weeks after the start",
 meters=[dict(key="adoption", label="Reliability outlook", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "focus": dict(week="Week 1", title="Where to start",
   text="Capilano has 140 assets, three technicians and 200 hours of folder-gluer breakdowns a year. The plant manager asks you for a starting point.",
   choices=[
    dict(label="Load every task from every manual into the system and start them all on Monday.", next="jam", fx=dict(adoption=-8, trust=-9),
         why="Hundreds of tasks fall overdue in the first week. The team learns to ignore the list."),
    dict(label="Put wireless sensors on as many machines as the budget allows.", next="jam", fx=dict(adoption=-4, trust=-4),
         why="Alerts arrive with no baseline, no limits and no one free to act on them. The basics are still missing."),
    dict(label="Rank the assets with operators and production, then start with the folder-gluer and the compressors.", next="jam", fx=dict(adoption=10, trust=9),
         why="Effort goes where failure hurts most, and the people who run the machines helped to decide."),
   ]),
  "jam": dict(week="Week 3", title="A jam during a rush order",
   text="A sheet is stuck inside the folder-gluer. A truck is waiting. The lead hand has pressed the emergency stop and wants to open the guard and reach in.",
   choices=[
    dict(label="Stop him. Follow the written lockout procedure, verify it, then clear the jam.", next="bearing", fx=dict(adoption=8, trust=10),
         why="The truck waits a little longer and nobody is hurt. You ask why the jam happened, and find a worn feed belt."),
    dict(label="Let him do it with a second person guarding the stop button.", next="bearing", fx=dict(adoption=-9, trust=-10),
         why="An emergency stop does not isolate the air cylinders. One moves while his hand is close. He is not hurt, but it is reported as a near miss."),
    dict(label="Restart the machine to see whether the sheet comes out by itself.", next="bearing", fx=dict(adoption=-8, trust=-7),
         why="The sheet wraps around a shaft and breaks a sensor bracket. A short stop becomes a four-hour repair."),
   ]),
  "bearing": dict(week="Week 5", title="A rising vibration reading",
   text="The monthly reading on compressor 1 is above its alert limit. It sounds normal. Production is busy all week.",
   choices=[
    dict(label="Wait for next month's reading, because one number proves nothing.", next="tasks", fx=dict(adoption=-9, trust=-5),
         why="The bearing fails in 16 days. One compressor cannot carry the full load, so two lines stop."),
    dict(label="Repeat the reading, check the bearing is available, and plan the change for Saturday.", next="tasks", fx=dict(adoption=10, trust=8),
         why="The second reading confirms the fault. The change is planned, locked out and finished before Monday."),
    dict(label="Shut the compressor down now and strip it to look inside.", next="tasks", fx=dict(adoption=-5, trust=-4),
         why="The bearing is worn, but there is no spare. The compressor sits in pieces for three days."),
   ]),
  "tasks": dict(week="Week 8", title="Too many PM hours",
   text="Weekly PM has grown from 4 hours to 14. Technicians say many tasks never find anything, and overdue work is building up.",
   choices=[
    dict(label="Ask technicians to use their judgement and skip what looks unnecessary.", next="pressure", fx=dict(adoption=-7, trust=-3),
         why="Nobody records what was skipped. A legally required check on the air receiver is missed."),
    dict(label="Add weekend overtime until all the tasks are done on time.", next="pressure", fx=dict(adoption=-3, trust=-8),
         why="Compliance looks good, but tired people do tasks that prevent nothing."),
    dict(label="Review each task against a failure mode, keep required ones, and change the rest with proper approval.", next="pressure", fx=dict(adoption=9, trust=8),
         why="Vague and duplicate checks go. Required tasks stay, following the manufacturer or an engineer. PM falls to 6 useful hours."),
   ]),
  "pressure": dict(week="Week 11", title="Early success",
   text="Breakdowns have dropped for a month. The plant manager suggests dropping the weekly schedule meeting so that technicians can help with a big order.",
   choices=[
    dict(label="Agree. The numbers show that the problem is solved.", next=None, fx=dict(adoption=-9, trust=-4),
         why="One month is a short trend. Planned work slides, and breakdowns come back during the big order."),
    dict(label="Keep the 30-minute meeting, protect the critical PM, and move the lower-priority jobs with new dates.", next=None, fx=dict(adoption=10, trust=7),
         why="Production gets help and the critical work still happens. The new routine survives its first real test."),
    dict(label="Refuse any change and start the same program on all 140 assets this week.", next=None, fx=dict(adoption=-5, trust=-7),
         why="Production feels ignored, and three technicians cannot carry seven times the work."),
   ]),
 },
 endings=[
  dict(min=72, title="Planned, not firefighting", text="Breakdowns on the folder-gluer are falling, the critical work is done on time and the team trusts the plan. You are ready to add the next group of assets."),
  dict(min=60, title="Better, but fragile", text="Some failures are now caught early, but one busy month could bring the old habits back. Keep the weekly review, and protect safety and critical work first. If you let someone reach in without lockout, that matters more than any score."),
  dict(min=0, title="Still firefighting", text="There is more activity but not more reliability. Return to the basics: rank assets, act on failure modes, plan the work and never trade safety for speed. Try again with different choices."),
 ],
 note="A teaching simulation. The effects are illustrative, not measured values, and the story does not replace your lockout procedures or training.",
)

course = dict(
 id="maintenance-and-reliability-basics",
 title="Maintenance and Reliability Basics",
 tagline="Move from firefighting to planned work: pick the right strategy, count the cost and keep critical equipment running.",
 summary=("Learn maintenance and reliability basics: choose the right strategy, use MTBF and MTTR, cost downtime, and plan work that "
          "prevents breakdowns. For maintenance leads, supervisors and plant managers in small and mid-sized plants. You will rank "
          "equipment by criticality, set preventive tasks and intervals, use condition monitoring, choose spare parts, understand "
          "lockout rules in BC and review a few useful measures. A fictional Vancouver box maker runs through every module, and you "
          "finish with a one-page maintenance improvement plan."),
 audience=["Maintenance leads and technicians who want fewer breakdowns and more planned work",
           "Production supervisors who share responsibility for equipment",
           "Plant and operations managers who approve maintenance time and budgets",
           "Newcomers to reliability who want plain definitions and worked numbers"],
 outcomes=["Describe functions, failures and failure modes, and rank equipment by criticality",
           "Choose between run to failure, time-based, condition-based, predictive and proactive work",
           "Calculate MTBF, MTTR, and inherent and operational availability, and explain their limits",
           "Estimate the cost of downtime and the payback of a preventive program",
           "Set PM tasks and intervals, plan work, and choose condition checks and critical spares",
           "Write a one-page maintenance improvement plan with measures and a review rhythm"],
 modules=[
  dict(title="What Maintenance Is For", summary="Functions and failure modes, five maintenance strategies, failure patterns and criticality ranking.", steps=M1),
  dict(title="The Numbers Behind Reliability", summary="MTBF, MTTR and availability, the cost of downtime, PM tasks and intervals, planning and backlog.", steps=M2),
  dict(title="Maintenance in Practice", summary="Operator care and lubrication, condition monitoring, spare parts, and lockout awareness for BC.", steps=M3),
  dict(title="Sustain and Improve", summary="CMMS records, measures and reviews, common mistakes and your one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="mrb-strategy", type="classify", title="Which maintenance strategy is this?", after_step=4,
       intro="Ten examples from Capilano Packaging, the course's fictional box maker. For each, choose the strategy it shows, then check your answers.",
       config=dict(categories=["Run to failure", "Time-based", "Condition-based", "Predictive", "Proactive"], items=[
        dict(text="Warehouse light tubes are replaced when they burn out. Spares are on the shelf.", answer=0, why="The failure is safe, cheap and quick to fix, and the choice was made in advance."),
        dict(text="Compressor oil is changed at the running hours given in the maker's manual.", answer=1, why="A fixed number of running hours triggers the work, whatever the oil looks like."),
        dict(text="An air filter is replaced when the pressure drop across it reaches a set limit.", answer=2, why="A measured condition reaching a limit triggers the work."),
        dict(text="A bearing's vibration trend is used to forecast that it will reach its limit in about five weeks, and the job is booked before then.", answer=3, why="The trend is used to forecast a date, not only to react to a limit."),
        dict(text="A pulley is precisely aligned because belts kept failing on that shaft.", answer=4, why="The work removes the cause, so the failure happens less often."),
        dict(text="Folder-gluer feed belts are replaced every 13 weeks because records show they wear out later than that.", answer=1, why="The interval is fixed and rests on a known wear-out pattern."),
        dict(text="Glue nozzles are cleaned when the glue line is narrower than the marked width.", answer=2, why="An inspection finding triggers the work, not the calendar."),
        dict(text="An office printer is used until it stops. A second printer covers the work.", answer=0, why="The consequence is small and a backup exists, so this is a sensible planned choice."),
        dict(text="The hopper cover is redesigned to keep out the dust that was damaging the sensors.", answer=4, why="A design change that removes a cause of failure is proactive."),
        dict(text="Software combines motor current and temperature history to estimate a gearbox's remaining life.", answer=3, why="Estimating remaining life from data is predictive maintenance."),
       ])),
  dict(id="mrb-downtime-payback", type="calc", title="Downtime cost and PM payback calculator", after_step=8,
       intro="Enter one machine's hours, breakdowns and costs to see its MTBF, availability, yearly downtime cost and the payback of a preventive program. The starting numbers are Capilano's folder-gluer.",
       config=dict(calc="maint_value", note="Operational availability here covers scheduled hours and assumes planned maintenance is done outside them. If your PM stops production, add that lost time to the program's yearly cost. Repair parts are left out, which can make real savings higher. Add the parts that your planned work will use to the yearly cost. Always test the payback at half the expected reduction.")),
  dict(id="mrb-first-weeks", type="scenario", title="Lead Capilano's first 12 weeks", after_step=14,
       intro="You are the maintenance lead at Capilano Packaging, a fictional Vancouver box maker. Make five decisions and watch their effect on the reliability outlook and the team's confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=3, type="compare", kicker="Two patterns", title="Wear-out or random?", caption="Switch between the two patterns to see which maintenance fits each one.",
       config=dict(neutral=True, left=dict(title="Wear-out failures", points=["Risk rises after a certain age", "Lives cluster around the average", "Typical: belts, blades, brake pads, filters", "Fits: planned replacement before the rise, or inspection"]),
                   right=dict(title="Random failures", points=["Risk is about the same at any age", "Lives are spread from very short to very long", "Typical: many electronic parts and sensors", "Fits: watch the condition, keep a spare, swap quickly"]))),
  dict(step=5, type="flow", title="One breakdown: 5 hours, only 2 of repair", caption="Follow an average folder-gluer breakdown, then click 'Fix the bottleneck' to see what faster support changes.",
       config=dict(steps=[dict(label="Stop", text="The machine fails and the clock starts."),
                          dict(label="Wait", text="3 hours waiting for a technician, a decision or a part."),
                          dict(label="Repair", text="2 hours of active repair. This is MTTR as used in this course."),
                          dict(label="Test", text="Checks and a trial run, included in the repair time."),
                          dict(label="Run", text="Production restarts and the next run between failures begins.")], bottleneck=1,
                   fix_text="With a spare on the shelf and a job plan ready, waiting falls. Inherent availability stays the same, but operational availability rises.")),
  dict(step=7, type="bars", title="Same average life, opposite answer", caption="Average cost per week in service for the two Capilano parts, for running to failure and for replacing at 13 weeks.",
       config=dict(unit="CA$/week", total=False, items=[dict(label="Belt: run to failure", value=167), dict(label="Belt: 13 weeks", value=31, highlight=True), dict(label="Sensor: run to failure", value=167, highlight=True), dict(label="Sensor: 13 weeks", value=188)],
                   note="The cheaper choice for each part is highlighted. Planned replacement helps only the part that wears out.")),
  dict(step=9, type="stack", title="Layers of equipment care", caption="Click each layer, from the bottom up. The upper layers work only if the lower ones are in place.",
       config=dict(top_label="Reliable equipment", layers=[
        dict(label="Operator care", text="Daily cleaning, looking, listening and simple checks from outside the guards."),
        dict(label="Lubrication and fastening", text="The right lubricant and amount, at the right time, with bolts and belts correctly set."),
        dict(label="Planned maintenance", text="Technicians replace, adjust and test at set intervals."),
        dict(label="Condition monitoring", text="Vibration, temperature, oil and ultrasound find what people cannot sense.")])),
  dict(step=10, type="timeline", title="From first sign to failure", caption="An example for a bearing. The order and the times differ from machine to machine; the point is to act early.",
       config=dict(phases=[dict(label="8 weeks left", title="Vibration rises", items=["Only instruments show it", "Repeat the reading", "Check that a spare is available"]),
                           dict(label="4 weeks left", title="Trend confirmed", items=["Plan the job", "Agree a stop with production"]),
                           dict(label="Days left", title="Heat and noise", items=["Anyone can notice it", "Little time left to plan"]),
                           dict(label="Failure", title="The bearing seizes", items=["Unplanned stop", "Possible damage to other parts"])])),
  dict(step=14, type="cycle", title="The maintenance review loop", caption="Click each stage. The loop turns records into fewer failures.",
       config=dict(center="Review", stages=[
        dict(label="Record", text="Log every stop: three times, the failed part and how it failed."),
        dict(label="Rank", text="Each month, list the top five failure modes by hours lost."),
        dict(label="Decide", text="Choose one failure mode and the strategy that fits it."),
        dict(label="Plan", text="Prepare the job, parts and lockout, and agree the date."),
        dict(label="Check", text="Look at the trend after a few months. Keep, change or drop the task.")])),
 ],
 exam=[
  E("Which statement describes a failure mode?", ["The drive belt slips because it is worn", "The compressor stopped at 10:40 on Tuesday", "The line lost CA$3,000 of margin", "The machine must hold 700 kPa of air pressure"], 0, "A failure mode says how the equipment fails, in enough detail to act on."),
  E("A backup pump has been broken for months, and nobody noticed. What does it need?", ["A planned test, since the failure is hidden", "A higher speed when it is next started", "Run to failure, since nothing was lost", "A longer interval between inspections"], 0, "Hidden failures give no signal, so only a planned check finds them."),
  E("When is run to failure a sound strategy?", ["When failure is safe, cheap and quickly fixed", "When the machine is the plant's bottleneck", "When the team has no time for other work", "When the failure would be a hidden safety risk"], 0, "It must be a planned choice with consequences you accept."),
  E("A plant changes a control board every six months. Records show that boards fail at any age. What is the best advice?", ["Stop the swaps, hold a spare and plan a quick change", "Swap the boards every three months for more protection", "Keep the six-month swaps, since newer parts are safer", "Swap the boards only just after they pass their average life"], 0, "With random failures, replacement at a fixed age gives no benefit."),
  E("An asset scores consequence 4 and likelihood 3. What is its criticality score?", ["12", "7", "3.5", "1.3"], 0, "Criticality = consequence × likelihood = 4 × 3 = 12."),
  E("A machine ran for 1,800 hours and failed 12 times. What is its MTBF?", ["150 hours", "12 hours", "1,788 hours", "21,600 hours"], 0, "MTBF = operating hours ÷ failures = 1,800 ÷ 12 = 150 hours."),
  E("MTBF is 190 hours and active repair averages 10 hours. What is the inherent availability?", ["95%", "90%", "94.7%", "99.5%"], 0, "190 ÷ (190 + 10) = 95%."),
  E("A supplier says a pump has an MTBF of 20,000 hours. What does this tell you?", ["An average rate, not how long your pump will last", "Your pump will run for about 20,000 hours, then fail", "Every pump will reach at least 20,000 hours of running", "Your pump should be replaced shortly before 20,000 hours"], 0, "MTBF is an average for a population under stated conditions, not a life expectancy."),
  E("Inherent availability is 98%, but operational availability is 88%. Where should you look first?", ["Waiting for people and parts, and planned stops", "The rate at which the machine makes scrap", "The original design speed of the machine", "The number of hours in the calendar year"], 0, "The gap comes from downtime that inherent availability leaves out: delays and planned stops."),
  E("A bottleneck loses 80 hours a year. Each hour is worth CA$500 of contribution margin. What is the yearly cost of downtime?", ["CA$40,000", "CA$4,000", "CA$6,250", "CA$400,000"], 0, "80 × 500 = CA$40,000."),
  E("A PM program costs CA$24,000 to start and CA$10,000 a year to run. It avoids CA$34,000 of downtime a year. What is the payback?", ["12 months", "8.5 months", "24 months", "29 months"], 0, "Net benefit = 34,000 − 10,000 = CA$24,000 a year, so payback is 12 months."),
  E("When does planned replacement at a fixed age save money?", ["When risk rises with age and failure costs more", "When risk is constant and failure costs more", "When risk falls with age and parts are cheap", "When the part is expensive and never wears"], 0, "Both conditions are needed: rising risk with age, and a failure that costs more than a planned change."),
  E("A gearbox gives about six weeks of warning in its oil samples. What is the longest sensible gap between samples?", ["Three weeks", "Six weeks", "Nine weeks", "Twelve weeks"], 0, "Half the P-F interval is the common rule: three weeks or less."),
  E("A technician spends half of a job looking for parts and drawings. What would help most?", ["Better job planning before the work starts", "Ranking technicians by their wrench time", "Moving the job to the emergency priority", "Asking the technician to work faster"], 0, "Planning puts steps, parts and drawings in place first. Wrench time reflects the system."),
  E("Operators tag oil leaks on their rounds, but the tags stay up for months. What is the likely result?", ["Operators stop reporting problems", "The leaks seal themselves over time", "The bearings receive too much oil", "The operators repair the leaks alone"], 0, "Reporting fades when nothing happens. Fixing what is reported keeps operator care alive."),
  E("Which method is best suited to finding compressed air leaks in a noisy plant?", ["An ultrasonic detector", "An oil analysis kit", "A vibration sensor", "A motor current meter"], 0, "Leaks give off high-frequency sound that ultrasonic detectors pick up."),
  E("A part costs CA$1,000 a year to hold. It would avoid CA$50,000 of downtime, with a 10% chance of being needed each year. What should you do?", ["Stock it: it avoids CA$5,000 a year on average", "Do not stock it: a 10% chance is too small to matter", "Do not stock it: holding costs more than it avoids", "Stock ten of them, so that the chance reaches 100%"], 0, "0.10 × 50,000 = CA$5,000 a year, against CA$1,000 of holding cost."),
  E("Under Part 10 of BC's OHS Regulation, what must each worker do before starting work on locked-out equipment?", ["Verify that all energy sources are locked out", "Ask a colleague to hold the only key to the lock", "Fit a combination lock and share its code", "Press the emergency stop and hang up a tag"], 0, "Each worker must verify the lockout before starting. Follow your employer's written procedure."),
  E("Which breakdown record helps you most later?", ["Belt 2 snapped at the splice, 21 weeks old", "Gluer broken, fixed it, running again now", "Operator reported a problem with the line", "Four hours of maintenance on the machine"], 0, "It names the part, the way it failed and its age."),
  E("A team reports 100% schedule compliance every week, while the backlog grows. What is the likely explanation?", ["The weekly schedule holds too little work", "The team has more hours than it needs", "The machines have stopped breaking down", "The backlog contains only finished jobs"], 0, "Very high compliance with a growing backlog suggests that the schedule is not fully loaded."),
 ],
)

if __name__ == "__main__":
    write(course, "maintenance-reliability", __file__, lengths=True, shuffle_seed=1207, links=True)
