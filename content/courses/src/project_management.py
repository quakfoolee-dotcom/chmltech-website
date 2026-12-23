"""Source for content/courses/project-management.json (run: python3 content/courses/src/project_management.py).

Project Management Fundamentals (beginner). V5.170 (Dec 2026).
Case numbers: work budget 220,000; contingency 22,000; management reserve 8,000; approved 250,000; plan 21 weeks.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

PMI_NOTE = ('<p class="muted" style="font-size:14px">PMI, PMP and PMBOK are marks of the Project Management Institute, Inc. '
            'This course is not affiliated with or endorsed by PMI.</p>')

M1 = [
step("What a project is, and what it is not", 6, r"""
<p>Many people become project managers by accident. Someone says "can you look after the new finishing room?" and a project begins. This lesson gives you the words to see what you have been handed.</p>
<h3>Projects are temporary</h3>
<p>A <strong>project</strong> is temporary work that produces something new: a room, a system, an event, a product. It has a start, an end and a result you can point to. <strong>Operations</strong> are the repeating work that keeps a business running: quoting, spraying cabinet doors, paying suppliers, shipping orders.</p>
<p>The difference matters because they are managed differently. Operations aim to do the same thing well every day. A project does something for the first time, so it carries more uncertainty and needs its own plan, budget and team. When a project is run like daily work, it gets whatever time is left over, and it drifts.</p>
<h3>What project management does</h3>
<p><strong>Project management</strong> is the work of agreeing what will be delivered, planning how, coordinating the people who do it, and steering when reality differs from the plan. You will balance six things: scope (what is delivered), time, cost, quality, risk and people's capacity. Change one and at least one other usually moves.</p>
<h3>Three quick tests</h3>
<ul><li><strong>Does it end?</strong> If there is no finish line, it is operations.</li>
<li><strong>Is it new for us?</strong> If you have done it fifty times, a checklist may be enough.</li>
<li><strong>Do several people have to coordinate?</strong> If one person can finish it in two days, just do it.</li></ul>
<h3>The example used in this course</h3>
<p>We follow <strong>Coast Range Millwork</strong>, a fictional 45-person custom millwork shop in Vancouver. It builds reception desks, cabinets and wall panels. Its small spray area is overloaded, so it pays outside shops to finish the overflow. Helen, the owner, has asked Nadia, the operations manager, to lead a project to open a new finishing room. Nadia has never had project training.</p>
<h3>About this course</h3>
<p>It is a short, practical introduction. It is not exam preparation, and it is far shorter than the 35 hours of project management training that PMI asks for before the PMP exam, so it does not meet that requirement by itself.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Project Management Institute, <a href="https://www.pmi.org/about/what-is-a-project" rel="noopener">What is a project?</a></li>
<li>Project Management Institute, <a href="https://www.pmi.org/certifications/project-management-pmp/new-exam" rel="noopener">Updated PMP exam</a> (training hours and July 2026 changes)</li>
</ul>
""" + PMI_NOTE,
 ["A project is temporary and produces something new; operations repeat.",
  "Scope, time, cost, quality, risk and capacity are linked: move one and another usually moves.",
  "Projects run like daily work get leftover time, so give them their own plan and hours."],
 "List five things on your desk this month. Mark each as project, operations or simple task, using the three tests.",
 "Which of these is a project rather than operations?",
 ["Moving the office to a new building", "Processing the payroll every two weeks", "Answering customer calls about late orders", "Restocking the hardware shelves on Fridays"], 0,
 "The move is temporary, new and ends with a result. The other three repeat."),

step("Roles, sponsor and stakeholders", 6, r"""
<p>Projects rarely stall because nobody worked. They stall because nobody knew who could decide. Settle the roles before you plan the work.</p>
<h3>Three roles you always need</h3>
<table><thead><tr><th>Role</th><th>Question they answer</th><th>At Coast Range</th></tr></thead><tbody>
<tr><td>Sponsor</td><td>Is this worth doing, and is there money for it?</td><td>Helen, owner</td></tr>
<tr><td>Project manager</td><td>What happens next, and are we on track?</td><td>Nadia, operations manager</td></tr>
<tr><td>Team members</td><td>How do we do this part well?</td><td>Marco (finishing lead), Tom (controller), contractors</td></tr>
</tbody></table>
<p>The <strong>sponsor</strong> owns the reason for the project. This person approves the budget, settles conflicts between departments and has the power to stop the project. A sponsor who signs and disappears leaves the project manager with responsibility and no authority.</p>
<p>In a small business one person may hold two roles. That is fine if everyone knows which hat is on. If the owner is both sponsor and project manager, ask another senior person to challenge the plan.</p>
<h3>Agree who decides what</h3>
<p>Write down limits, called <strong>tolerances</strong>, so small problems do not wait for the owner. Helen and Nadia agree:</p>
<ul><li>Nadia decides alone if the effect is under CA$2,500 and does not move the opening date.</li>
<li>Helen decides on anything larger, any change to what is being built, and any use of the management reserve (Lesson 8).</li>
<li>Safety concerns are different: anyone can stop the work, right away.</li></ul>
<h3>Find your stakeholders</h3>
<p>A <strong>stakeholder</strong> is anyone who affects the project or is affected by it. Walk through the life of the result and ask who touches it. For the finishing room, Nadia lists the sprayers, the installers waiting for finished parts, the landlord, the City permit office, the booth supplier, the insurer, neighbours in the building and the outside shops that will lose work.</p>
<p>For each one, write what they need from you and what you need from them. The landlord was nearly missed. Without written consent, no wall could be moved. Missing a stakeholder early is cheap to fix; finding one in week ten is not.</p>
<p>The course "Stakeholders, Communication and Resistance" shows how to map influence and plan engagement in more depth.</p>
""",
 ["Every project needs a sponsor, a project manager and a team, even if people hold two roles.",
  "Agree in writing which decisions the project manager can make alone.",
  "List everyone who affects the result or is affected by it, including people outside the business."],
 "For a current project, write the sponsor's name, the project manager's name and one decision limit in dollars and one in days.",
 "A supplier's price is CA$6,000 over plan. Under the Coast Range limits, what should Nadia do?",
 ["Take options to Helen, who decides", "Approve it, because she manages the project", "Ask the team to vote on it at the next meeting", "Absorb it quietly and mention it in the final report"], 0,
 "It is above Nadia's CA$2,500 limit, so the sponsor decides, with options in front of her."),

step("Charter, business case and success measures", 8, r"""
<p>A project should start with a short written agreement. If you cannot fit the reason and the finish line on one page, the project is not clear yet.</p>
<h3>The business case: why spend the money?</h3>
<p>A <strong>business case</strong> compares the cost of the project with what it brings. Coast Range pays outside shops about CA$9,000 a month, or CA$108,000 a year. The new room should bring 75% of that work back in house.</p>
<ul><li>Outside spending avoided: 75% of CA$108,000 = CA$81,000 a year.</li>
<li>Extra running cost (filters, power, maintenance, waste): CA$18,500 a year.</li>
<li>Net benefit: CA$62,500 a year.</li></ul>
<p>With an approved budget of CA$250,000, the simple payback is:</p>
\[ \text{Payback} = \frac{\$250{,}000}{\$62{,}500 \text{ per year}} = 4.0 \text{ years} \]
<p>Simple payback leaves out taxes, financing and the hours of existing staff, so have your accountant check a real case. Also ask what happens if the benefit is half as large. At CA$31,250 a year, payback becomes 8 years. Would the sponsor still say yes?</p>
<h3>The charter: what are we agreeing to?</h3>
<p>A <strong>project charter</strong> is one or two pages that authorize the project and name its manager. Include the purpose, the main deliverables, what is not included, the budget, the target date, the sponsor and project manager, the biggest risks and the success measures. The sponsor signs it.</p>
<h3>Success measures: how will we know?</h3>
<p>Finishing on time and on budget is only half the answer. A room that opens on time but stays empty is a failure. Measure delivery and benefit separately:</p>
<table><thead><tr><th>Measure</th><th>Today</th><th>Target</th></tr></thead><tbody>
<tr><td>Room in service</td><td>Not built</td><td>By 9 July 2027</td></tr>
<tr><td>Total spend</td><td>CA$0</td><td>CA$250,000 or less</td></tr>
<tr><td>Outside finishing</td><td>CA$9,000 a month</td><td>CA$2,250 a month, three months after opening</td></tr>
<tr><td>Finishing turnaround</td><td>10 working days</td><td>5 working days</td></tr>
</tbody></table>
<p>Record today's numbers before work begins. Later, nobody will remember them the same way.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Project Management Institute (2025), <a href="https://www.pmi.org/standards/pmbok" rel="noopener">PMBOK Guide, Eighth Edition</a> (the current edition; its principles include a focus on value)</li>
</ul>
""",
 ["The business case compares the cost with the benefit, and tests what happens if the benefit is smaller.",
  "The charter is a signed page that sets purpose, limits, money, date and authority.",
  "Measure delivery (time, cost) and benefit (what improves) separately, starting from today's numbers."],
 "Write a six-line charter for your project: purpose, deliverables, not included, budget, date, and one benefit measure with today's number.",
 "A project costs CA$60,000 and brings a net benefit of CA$20,000 a year. What is the simple payback?",
 ["3 years", "4 years", "20 months", "12 years"], 0,
 "60,000 ÷ 20,000 = 3 years."),

step("Choosing predictive, agile or hybrid", 7, r"""
<p>There is no single best way to run a project. Choose the approach that fits how much you know at the start and how expensive it is to change your mind.</p>
<h3>Predictive: plan first, then build</h3>
<p>In a <strong>predictive</strong> approach (also called waterfall), you define the scope, plan the work, then carry it out in order. It suits work where the result is clear, changes are costly and approvals are needed at set points. Construction is the classic example. You do not want to redesign a wall after it has passed inspection.</p>
<h3>Agile: learn in short cycles</h3>
<p>In an <strong>agile</strong> approach, you deliver small usable pieces, get feedback and adjust. It suits work where users cannot say exactly what they want until they see something, and where changing a piece is cheap. Software, forms, training material and marketing are common examples. The Agile Manifesto, written by 17 software developers in 2001, favours working results and responding to change over heavy documents and rigid plans.</p>
<p>Agile does not mean having no plan. Agile teams plan often, in smaller steps.</p>
<h3>Hybrid: use both on purpose</h3>
<p>Many real projects have both kinds of work. A <strong>hybrid</strong> approach uses predictive planning for some parts and short cycles for others. At Coast Range:</p>
<ul><li>The walls, ventilation, permits and booth follow a predictive plan.</li>
<li>The colour sample library, spray work instructions and job-tracking board are built in two-week cycles, tested with Marco's crew each time.</li></ul>
<h3>Four questions to choose</h3>
<table><thead><tr><th>Question</th><th>Leans predictive</th><th>Leans agile</th></tr></thead><tbody>
<tr><td>How clear is the result?</td><td>Clear and agreed</td><td>Will become clear with use</td></tr>
<tr><td>What does a late change cost?</td><td>A lot</td><td>Little</td></tr>
<tr><td>Can we deliver in usable pieces?</td><td>No, only as a whole</td><td>Yes</td></tr>
<tr><td>Are users available often?</td><td>At set reviews</td><td>Every week or two</td></tr>
</tbody></table>
<p>If the answers are mixed, split the project and choose for each part. The lab after this lesson lets you practise. For repeating work, choose none of them: improve the process instead.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Beck, K. and others (2001), <a href="https://agilemanifesto.org/" rel="noopener">Manifesto for Agile Software Development</a></li>
<li>Government of British Columbia, <a href="https://digital.gov.bc.ca/design/agile/" rel="noopener">A beginner's guide to agile in the B.C. government</a></li>
</ul>
""",
 ["Predictive suits clear results, costly changes and fixed approvals.",
  "Agile suits unclear needs, cheap changes and users who can give feedback often.",
  "Hybrid means choosing an approach for each part of the project on purpose."],
 "Take one project and split it into three or four parts. Answer the four questions for each part and choose an approach.",
 "A clinic wants a new patient intake form. Staff cannot agree what it should contain, and changing it costs almost nothing. Which approach fits best?",
 ["Agile, with a trial form improved every week", "Predictive, with a full specification signed first", "No approach, because a form is daily operations", "Predictive, so that staff cannot change it later"], 0,
 "Unclear needs and cheap changes favour short cycles with feedback."),
]

M2 = [
step("Scope and the work breakdown structure", 7, r"""
<p>You cannot estimate, schedule or control work you have not listed. Scope comes first; every number in this module is built on it.</p>
<h3>Write the scope statement</h3>
<p><strong>Scope</strong> is everything the project will deliver, and the work to deliver it. A good scope statement has four short parts:</p>
<ul><li><strong>Included:</strong> one finishing room of 80 m², one spray booth with ventilation and fire protection, permits, procedures, crew training.</li>
<li><strong>Not included:</strong> a second booth, new job-costing software, repainting the main shop.</li>
<li><strong>Acceptance:</strong> what must be true for the sponsor to accept it. For example: final inspections passed, measured airflow meets the design, and five trial jobs meet the colour and finish standard.</li>
<li><strong>Assumptions:</strong> things you are counting on, such as the landlord's written consent and enough electrical capacity in the building.</li></ul>
<p>The "not included" list prevents more arguments than any other line in the plan.</p>
<h3>Break the work down</h3>
<p>A <strong>work breakdown structure (WBS)</strong> divides the project into deliverables, then into smaller pieces called <strong>work packages</strong>. Each work package has one responsible person and can be estimated and checked. Name packages as results ("sealed drawings"), not as effort ("work on drawings").</p>
<table><thead><tr><th>Deliverable</th><th>Work packages</th><th>Estimate</th></tr></thead><tbody>
<tr><td>1. Design and permits</td><td>Sealed drawings, hazardous materials survey, all permits</td><td>CA$26,000</td></tr>
<tr><td>2. Room</td><td>Walls and doors, electrical, sprinklers, lighting</td><td>CA$70,000</td></tr>
<tr><td>3. Booth and ventilation</td><td>Equipment delivered, equipment installed</td><td>CA$108,000</td></tr>
<tr><td>4. Commissioning</td><td>Airflow tests, inspections, corrections</td><td>CA$8,000</td></tr>
<tr><td>5. People and procedures</td><td>Work instructions, crew training, trial jobs</td><td>CA$8,000</td></tr>
<tr><td><strong>Total</strong></td><td></td><td><strong>CA$220,000</strong></td></tr>
</tbody></table>
<h3>Check it with the 100% rule</h3>
<p>The WBS should contain all of the work in scope and nothing else. The pieces under each deliverable must add up to that whole deliverable. Ask the people who will do the work: "What is missing?" At Coast Range, Marco noticed that nobody had listed safe storage for coatings and waste. It went into the room package before it became a surprise.</p>
<p>Stop breaking down when a package is small enough to assign and to judge as done or not done. For a project this size, one or two weeks of work is a useful limit.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Project Management Institute (2026), <a href="https://www.pmi.org/blog/work-breakdown-structure" rel="noopener">Work breakdown structure</a></li>
<li>Project Management Institute (2019), <a href="https://www.pmi.org/standards/work-breakdown-structures-third-edition" rel="noopener">Practice Standard for Work Breakdown Structures, Third Edition</a></li>
</ul>
""",
 ["State what is included, what is not, how the result will be accepted and what you assume.",
  "A WBS breaks deliverables into work packages with one owner and a clear finish.",
  "The 100% rule: all of the work in scope, and nothing outside it."],
 "Build a WBS for your project with four to six deliverables and two to four work packages under each. Ask one team member what is missing.",
 "Which work package is written best?",
 ["Sealed ventilation drawings", "Work on the ventilation", "Ventilation (ongoing)", "Help the engineer as needed"], 0,
 "It names a result that is clearly done or not done."),

step("Estimating with ranges, not wishes", 8, r"""
<p>An estimate is a prediction, not a promise. Your job is to make it honest, to show how uncertain it is and to update it as you learn.</p>
<h3>Four ways to estimate</h3>
<ul><li><strong>By comparison:</strong> use the actual cost or time of a similar past project. Fast, and only as good as the match.</li>
<li><strong>By rate:</strong> multiply a quantity by a unit rate. Nadia's contractor uses about CA$875 per m² for the room, so 80 m² × CA$875 = CA$70,000. (The rate is an example, not a market price.)</li>
<li><strong>Bottom-up:</strong> estimate every work package and add them. The most work and usually the most detailed, but it can still miss work nobody listed.</li>
<li><strong>Three-point:</strong> use a best, likely and worst case for uncertain items.</li></ul>
<h3>The three-point estimate</h3>
<p>Nadia asks a permit consultant how long the building permit will take. "Five weeks, usually" is a single number that hides the risk. She asks for three:</p>
<ul><li>Optimistic (O): 4 weeks</li><li>Most likely (M): 5 weeks</li><li>Pessimistic (P): 12 weeks, if drawings are sent back</li></ul>
<p>The common weighted formula, often called PERT, is:</p>
\[ E = \frac{O + 4M + P}{6} = \frac{4 + 4(5) + 12}{6} = \frac{36}{6} = 6 \text{ weeks} \]
<p>A rough measure of the spread is:</p>
\[ SD = \frac{P - O}{6} = \frac{12 - 4}{6} \approx 1.3 \text{ weeks} \]
<p>The plan uses 6 weeks, not 5, because bad outcomes stretch further than good ones. The formula cannot fix poor inputs. Ask what would cause the pessimistic case; the answer is a risk to manage. (These permit times are invented for the example. Ask your own municipality for current ones.)</p>
<h3>Effort is not duration</h3>
<p><strong>Effort</strong> is hours of work. <strong>Duration</strong> is calendar time. Writing the spray procedures takes Marco 24 hours of effort. He can give 12 hours a week, so the duration is 2 weeks.</p>
<h3>Why estimates run low</h3>
<p>People picture their own project going smoothly and forget how similar ones went. Researchers call this the <strong>planning fallacy</strong>. Bent Flyvbjerg's advice is to take an outside view: look at how a group of similar projects turned out, then place yours among them. In a small business, that can mean asking two other shops what their finishing rooms really cost and how long they took.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Flyvbjerg, B. (2006), <a href="https://www.pmi.org/learning/library/nobel-project-management-reference-class-forecasting-8068" rel="noopener">From Nobel Prize to project management: getting risks right</a></li>
<li>ProjectManagement.com, <a href="https://www.projectmanagement.com/wikis/368763/3-Points-Estimating" rel="noopener">3-points estimating</a></li>
</ul>
""",
 ["Use comparison, rates, bottom-up or three-point estimates, and say which one you used.",
  "Three-point estimate: (O + 4M + P) ÷ 6. Ask what would cause the pessimistic case.",
  "Effort is hours of work; duration is calendar time, set by how available people really are."],
 "Pick your most uncertain work package. Ask the person who will do it for three numbers and calculate the weighted estimate.",
 "A task needs 30 hours of effort. The person can give it 10 hours a week. What is the duration?",
 ["3 weeks", "30 hours", "10 days", "4 working days"], 0,
 "30 ÷ 10 = 3 weeks. Effort and duration differ when people are part-time on the project."),

step("Schedule, dependencies and the critical path", 9, r"""
<p>A schedule is not a list of dates. It is a set of links: what must finish before something else can start. The links tell you which delays matter.</p>
<h3>Link the tasks</h3>
<p>A <strong>dependency</strong> is a link between two tasks. Most are finish-to-start: the booth cannot be installed until the room is built. For each task ask, "What must be finished before this can begin?"</p>
<table><thead><tr><th>Task</th><th>Weeks</th><th>Needs</th><th>Start to finish (end of week)</th><th>Float</th></tr></thead><tbody>
<tr><td>A. Design and sealed drawings</td><td>4</td><td>None</td><td>0 to 4</td><td>0</td></tr>
<tr><td>B. Building permit</td><td>6</td><td>A</td><td>4 to 10</td><td>0</td></tr>
<tr><td>C. Order and receive booth</td><td>10</td><td>A</td><td>4 to 14</td><td>1</td></tr>
<tr><td>D. Build the room</td><td>5</td><td>B</td><td>10 to 15</td><td>0</td></tr>
<tr><td>E. Install booth and ventilation</td><td>3</td><td>C, D</td><td>15 to 18</td><td>0</td></tr>
<tr><td>F. Write procedures</td><td>2</td><td>A</td><td>4 to 6</td><td>14</td></tr>
<tr><td>G. Commission and inspect</td><td>2</td><td>E</td><td>18 to 20</td><td>0</td></tr>
<tr><td>H. Train crew, trial jobs</td><td>1</td><td>F, G</td><td>20 to 21</td><td>0</td></tr>
</tbody></table>
<h3>Find the longest path</h3>
<p>Add up each chain of linked tasks from start to end:</p>
<ul><li>A, B, D, E, G, H: 4 + 6 + 5 + 3 + 2 + 1 = <strong>21 weeks</strong></li>
<li>A, C, E, G, H: 4 + 10 + 3 + 2 + 1 = 20 weeks</li>
<li>A, F, H: 4 + 2 + 1 = 7 weeks</li></ul>
<p>The longest chain is the <strong>critical path</strong>. It sets the shortest possible project length. A one-week delay on any task in it moves the end date by one week. <strong>Float</strong> (or slack) is how far a task can slip before it moves the end date.</p>
<h3>Use it to decide</h3>
<ul><li>Watch the critical tasks first. The permit needs more of Nadia's attention than the procedures.</li>
<li>Watch near-critical tasks too. The booth has one week of float. If it arrives three weeks late, the finish moves two weeks and the booth becomes the critical task.</li>
<li>To shorten the project, shorten a critical task. You can pay for more resources, or overlap tasks and accept more risk of rework.</li></ul>
<h3>Turn weeks into a promise</h3>
<p>Work starts on Monday 1 February 2027, so 21 weeks ends on Friday 25 June. (This simple count ignores statutory holidays; mark them in your own plan.) Nadia shows a two-week buffer openly and commits to 9 July. A visible buffer at the end is better than hidden padding in every task, because everyone can see how much is left.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Jones, E. F. (2009), <a href="https://www.pmi.org/learning/library/schedule-101-basic-best-practices-6701" rel="noopener">Scheduling 101: the basic of best practices</a></li>
<li>Mosaic Projects, <a href="https://mosaicprojects.com.au/PMKI-ZSY-030.php" rel="noopener">The origins of CPM, PDM and PERT schedules</a></li>
</ul>
""",
 ["Build the schedule from dependencies: what must finish before this can start?",
  "The critical path is the longest chain; a delay on it moves the end date.",
  "Float shows how far other tasks can slip. Watch near-critical tasks as well."],
 "List eight tasks for your project with durations and dependencies. Add up every path and mark the longest one.",
 "The procedures (task F, 14 weeks of float) are going to finish two weeks late. What happens to the end date?",
 ["Nothing, because the task has enough float", "It moves by two weeks, like any other delay", "It moves by one week, because work can overlap", "It moves by twelve weeks, which is the unused float"], 0,
 "Two weeks is well inside the 14 weeks of float, so the end date holds."),

step("Budget, contingency and a baseline you can track", 9, r"""
<p>A budget is more than a total. It needs room for known risks, and it needs a time plan so that you can tell in week 12 whether you are in trouble.</p>
<h3>Three layers of money</h3>
<ul><li><strong>Work budget:</strong> the sum of the work packages. Here, CA$220,000.</li>
<li><strong>Contingency:</strong> money for risks you have identified. The project manager uses it for those risks, within the agreed decision limit, and reports each use. At Coast Range, Helen approves any single use of CA$2,500 or more.</li>
<li><strong>Management reserve:</strong> money for surprises nobody listed. The sponsor controls it. Here, CA$8,000.</li></ul>
<h3>Base contingency on real risks</h3>
<p>One simple method multiplies the chance of each risk by its cost:</p>
<table><thead><tr><th>Risk</th><th>Chance</th><th>Cost if it happens</th><th>Expected cost</th></tr></thead><tbody>
<tr><td>Fire protection redesign after plan review</td><td>30%</td><td>CA$30,000</td><td>CA$9,000</td></tr>
<tr><td>Electrical service upgrade</td><td>20%</td><td>CA$40,000</td><td>CA$8,000</td></tr>
<tr><td>Booth freight and exchange rate</td><td>50%</td><td>CA$6,000</td><td>CA$3,000</td></tr>
<tr><td>Extra outside finishing if late</td><td>25%</td><td>CA$8,000</td><td>CA$2,000</td></tr>
<tr><td><strong>Contingency</strong></td><td></td><td></td><td><strong>CA$22,000</strong></td></tr>
</tbody></table>
<p>This is an average, not the worst case. The fire protection redesign or the electrical upgrade would each cost more than the whole contingency. If the risks are independent, there is a 44% chance that at least one of the two happens. With only a few large risks, ask an expert to check them early and agree now where extra money would come from. Helen needs to know that before she signs. In total she approves 220,000 + 22,000 + 8,000 = CA$250,000.</p>
<h3>Spread the budget over time</h3>
<p>A <strong>baseline</strong> is the approved plan you compare against. Nadia spreads the work budget over the weeks when each task is planned. Three numbers then show the status on any date:</p>
<ul><li><strong>Planned value (PV):</strong> budget for the work that should be done by now.</li>
<li><strong>Earned value (EV):</strong> budget for the work that is really done.</li>
<li><strong>Actual cost (AC):</strong> what that work has cost.</li></ul>
<p>At the end of week 12, PV = CA$85,000, EV = CA$69,000 and AC = CA$75,000. Cost efficiency (CPI) and the forecast total (EAC) follow:</p>
\[ CPI = \frac{EV}{AC} = \frac{69{,}000}{75{,}000} = 0.92 \]
\[ EAC = \frac{\text{Work budget}}{CPI} = \frac{\$220{,}000}{0.92} \approx \$239{,}130 \]
<p>The forecast is about CA$19,130 over the work budget, or 87% of the contingency. Try it in the calculator that follows. Lesson 11 shows how to collect the numbers and act on them. PMI's usual model includes contingency in the cost baseline and keeps only the management reserve outside it. In this course we keep contingency separate, so that you can see how much is left.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Murray, J. W. and Ramsaur, W. F. (1983), <a href="https://www.pmi.org/learning/library/project-reserves-managing-cost-risks-5726" rel="noopener">Project reserves: a key to managing cost risks</a>, <em>Project Management Quarterly</em>, 14(3)</li>
</ul>
""",
 ["Separate the work budget, the contingency for known risks and the sponsor's reserve for surprises.",
  "Chance × cost gives an average contingency; it does not cover the worst case.",
  "A baseline spread over time lets you compare planned value, earned value and actual cost."],
 "List your four biggest cost risks with a chance and a cost. Add up the expected costs and compare the total with the contingency you have today.",
 "A risk has a 40% chance of happening and would cost CA$10,000. What does it add to an expected-cost contingency?",
 ["CA$4,000", "CA$10,000", "CA$6,000", "CA$14,000"], 0,
 "0.40 × 10,000 = CA$4,000."),
]

M3 = [
step("Risks and issues", 7, r"""
<p>A <strong>risk</strong> is something that may happen. An <strong>issue</strong> is something that has happened. You manage a risk so that it does not become an issue, or so that it hurts less when it does.</p>
<h3>Find risks with a premortem</h3>
<p>Psychologist Gary Klein described the <strong>premortem</strong> in 2007. Before work starts, tell the team: "The project has failed. Write down why." People who would not criticize the plan openly will often explain an imagined failure. At Coast Range, ten quiet minutes produced 14 reasons. Three of them were new to Nadia, including "we sprayed customer jobs before the crew was trained".</p>
<h3>Write risks so you can act on them</h3>
<p>"Permit" is not a risk; it is a topic. Use this form: <em>because of (cause), (event) may happen, which would lead to (effect)</em>. For example: "Because the sprinkler layout is unusual, the City may ask for revised drawings, which would delay the room by up to six weeks."</p>
<table><thead><tr><th>Risk</th><th>Likelihood (1 to 5)</th><th>Impact (1 to 5)</th><th>Score</th><th>Response and owner</th></tr></thead><tbody>
<tr><td>Permit drawings sent back</td><td>3</td><td>5</td><td>15</td><td>Reduce: engineer reviews with the City before filing (Nadia)</td></tr>
<tr><td>Booth delivered late</td><td>3</td><td>4</td><td>12</td><td>Reduce: weekly supplier check, delivery date in contract (Tom)</td></tr>
<tr><td>Marco away in week 20</td><td>2</td><td>3</td><td>6</td><td>Reduce: train a second lead (Marco)</td></tr>
</tbody></table>
<h3>Choose a response</h3>
<ul><li><strong>Avoid:</strong> change the plan so it cannot happen.</li>
<li><strong>Reduce:</strong> make it less likely or less harmful.</li>
<li><strong>Transfer:</strong> let a contract or insurance carry part of the cost.</li>
<li><strong>Accept:</strong> decide to live with it, with money or time set aside.</li></ul>
<h3>Keep an issue log</h3>
<p>When a risk happens, move it to the issue log: what happened, the effect, one owner, the next action and a date. Look at the top five risks and all open issues every week. An issue without a date is only a complaint.</p>
<h3>Safety is not a score to trade</h3>
<p>Spray finishing brings fire, explosion and breathing hazards. A risk register like this one does not replace a hazard assessment. Design, permits and commissioning need qualified professionals, and the work must meet WorkSafeBC rules, the building, electrical and fire rules and your own safety procedures. Before work starts in BC, settle three points. Who is the prime contractor, the party that coordinates safety when several employers share a site? Without a written agreement, it is the owner. Has a qualified person checked the area for hazardous materials such as asbestos? Which permits apply? A spray room may need building, trade, fire and occupancy permits, and approval for air emissions.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Klein, G. (2007), <a href="https://hbr.org/2007/09/performing-a-project-premortem" rel="noopener">Performing a project premortem</a>, <em>Harvard Business Review</em></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-12-tools-machinery-and-equipment" rel="noopener">OHS Regulation, Part 12</a> (includes spray coating)</li>
</ul>
""",
 ["Risks may happen; issues have happened. Keep a short list of each, with owners.",
  "Write risks as cause, event and effect, then avoid, reduce, transfer or accept.",
  "A project risk register never replaces a proper safety hazard assessment."],
 "Run a ten-minute premortem with your team. Turn the best three answers into cause, event and effect statements, each with an owner.",
 "Which risk statement is most useful?",
 ["Because the booth ships by sea, it may arrive late and delay installation", "The booth supplier is a very big risk for our project this year", "The booth arrived three weeks late and installation is now stopped", "Booth delivery: high risk, red, and everyone should be careful about it"], 0,
 "It states a cause, an event and an effect. The third option is already an issue."),

step("Team, meetings and communication", 7, r"""
<p>In a small company the project team also has a day job. Your main tools are clear requests, protected time and short, regular contact.</p>
<h3>Agree real availability</h3>
<p>Before the plan is final, ask each person's manager for a number of hours a week, and write it down. "Marco will help" is a hope. "Marco has 12 hours a week from March to June, and a second sprayer covers Tuesday and Thursday mornings" is a plan. If the hours are not there, change the date or the scope now, not in week ten.</p>
<h3>Hand over work clearly</h3>
<p>For each assignment say what result is needed, by when, what "done" looks like and how much freedom the person has. Then ask them to tell you how they plan to do it. Their answer shows you quickly what was not clear.</p>
<h3>Why small teams are easier</h3>
<p>The number of one-to-one links in a group of \( n \) people is:</p>
\[ \frac{n(n-1)}{2} \]
<p>Six people have 15 links. Ten people have 45. Keep the core team small and bring in others when their part begins.</p>
<h3>A simple communication plan</h3>
<table><thead><tr><th>Who</th><th>What they need</th><th>How and when</th></tr></thead><tbody>
<tr><td>Core team</td><td>Done, next, blocked</td><td>20-minute check-in, Tuesday 8:00</td></tr>
<tr><td>Helen (sponsor)</td><td>Status, money, decisions needed</td><td>One-page report every second Friday</td></tr>
<tr><td>Shop staff</td><td>What changes for them, noise, access</td><td>Monday huddle</td></tr>
<tr><td>Landlord and contractors</td><td>Access dates, shutdowns</td><td>Email, two weeks ahead</td></tr>
</tbody></table>
<h3>Status colours that mean something</h3>
<p>Red, amber and green are useful only when defined before trouble starts. Coast Range agrees:</p>
<ul><li><strong>Green:</strong> the promised date and the approved money are safe.</li>
<li><strong>Amber:</strong> the date or the money is at risk, and there is a plan to recover.</li>
<li><strong>Red:</strong> the date or the money will be missed unless Helen decides now.</li></ul>
<p>Thank people for reporting amber early. If the first person to bring bad news is blamed, the next one will wait.</p>
<h3>When the team disagrees</h3>
<p>Bring the talk back to the goal and the facts. Let each person explain the concern behind their position, not only the position itself. If agreement does not come, the person who owns the decision decides, explains why and records it.</p>
""",
 ["Get each person's weekly hours agreed in writing with their manager.",
  "Keep the core team small and give each audience only what it needs, on a fixed rhythm.",
  "Define red, amber and green before trouble starts, and thank people for early warnings."],
 "Write a four-row communication plan for your project: who, what they need, how and when.",
 "Two people join a core team of six. How many one-to-one links does the group of eight have?",
 ["28", "56", "17", "16"], 0,
 "8 × 7 ÷ 2 = 28, compared with 15 for six people."),

step("Tracking progress with simple earned value", 9, r"""
<p>"We have spent 34% of the budget, so we are 34% done" is a common and dangerous mistake. Spending is not progress. Earned value separates the two.</p>
<h3>Measure progress with fixed rules</h3>
<p>Percent complete is easy to exaggerate. Set the rule before the work starts. Nadia uses:</p>
<ul><li>Short tasks: 0% before the start, 50% once started, 100% only when finished and checked.</li>
<li>The booth: 30% when the order is placed, 100% when it is delivered complete.</li>
<li>The room: one fifth for each of five inspected stages.</li></ul>
<h3>Week 12 at Coast Range</h3>
<table><thead><tr><th>Task</th><th>Budget</th><th>PV</th><th>EV</th><th>AC</th></tr></thead><tbody>
<tr><td>A. Design</td><td>20,000</td><td>20,000</td><td>20,000</td><td>22,000</td></tr>
<tr><td>B. Permit</td><td>6,000</td><td>6,000</td><td>6,000</td><td>7,000</td></tr>
<tr><td>C. Booth</td><td>90,000</td><td>27,000</td><td>27,000</td><td>27,000</td></tr>
<tr><td>D. Room</td><td>70,000</td><td>28,000</td><td>14,000</td><td>17,000</td></tr>
<tr><td>F. Procedures</td><td>4,000</td><td>4,000</td><td>2,000</td><td>2,000</td></tr>
<tr><td><strong>Total to date (CA$)</strong></td><td></td><td><strong>85,000</strong></td><td><strong>69,000</strong></td><td><strong>75,000</strong></td></tr>
</tbody></table>
<h3>Read the numbers</h3>
<ul><li>Schedule variance: EV − PV = 69,000 − 85,000 = −CA$16,000. Less work is done than planned.</li>
<li>Cost variance: EV − AC = 69,000 − 75,000 = −CA$6,000. The work cost more than its budget.</li>
<li>SPI = EV ÷ PV = 0.81 and CPI = EV ÷ AC = 0.92. Below 1.00 is unfavourable.</li></ul>
<h3>Then look behind them</h3>
<p>An SPI of 0.81 does not mean the project will be 19% late. The permit took 7 weeks, not 6, so the room started one week late. The room is on the critical path: the finish moves from week 21 to week 22, still inside the two-week buffer. The late procedures have float and do not matter yet.</p>
<p>For cost, ask whether the cause will continue. If it does, the forecast is 220,000 ÷ 0.92 = CA$239,130. If the overrun was a one-time event, it is 75,000 + (220,000 − 69,000) = CA$226,000. Report the range and say which you believe. Then check what is left for risks. The higher forecast would leave only CA$2,870 of contingency, while the three risks still open have an expected cost of CA$13,000. Contingency is meant for risks, not for work that keeps costing more than planned, so Helen needs to hear this now.</p>
<h3>Act</h3>
<p>Nadia marks the project amber. She asks the contractor why stage one of the room cost CA$3,000 extra, books the inspector early and tells Helen the forecast. If your project is too small for this, compare finished milestones with the plan and spending with the budget. The habit matters more than the formula.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Project Management Institute (2019), <a href="https://webstore.ansi.org/Standards/PMI/ANSIPMI190062019" rel="noopener">The Standard for Earned Value Management</a>, ANSI/PMI 19-006-2019</li>
</ul>
""",
 ["Spending is not progress; set fixed rules for percent complete before work starts.",
  "SPI and CPI below 1.00 are unfavourable, and they tell you where to look, not why.",
  "Check the critical path for the date, and give a cost forecast with your reason."],
 "Choose a rule for measuring progress on each of your work packages, then calculate PV, EV and AC for today.",
 "A project has EV of CA$40,000 and AC of CA$50,000. What does this tell you?",
 ["The finished work cost more than its budget", "The project is ahead of its planned schedule", "The project is exactly 80% complete today", "There is CA$10,000 of the budget left to spend"], 0,
 "EV is below AC, so CPI is 0.80 and the work done so far is over budget."),

step("Change control and scope creep", 7, r"""
<p>Change is normal. Uncontrolled change is what hurts. <strong>Scope creep</strong> is scope that grows without anyone deciding what it does to time and cost.</p>
<h3>How it happens</h3>
<p>It rarely arrives as one big request. It comes as "while you are at it". Suppose a project accepts 12 small extras at CA$900 each. That is CA$10,800, almost half of the CA$22,000 contingency, and nobody ever looked at the total. Common causes include a vague scope, no agreed way to handle requests, and sponsors or users who are not involved.</p>
<p>A close relative is <strong>gold plating</strong>: the team adds something nobody asked for because it would be nice. It uses the same money and time.</p>
<h3>A light process that works</h3>
<ol><li><strong>Capture:</strong> write the request in one line, with who asked and why.</li>
<li><strong>Assess:</strong> what does it do to cost, dates, quality and risk?</li>
<li><strong>Decide:</strong> the person with the authority says yes, no, later or swap.</li>
<li><strong>Update:</strong> change the scope, budget, schedule and drawings.</li>
<li><strong>Tell:</strong> everyone affected hears the decision, including the person who asked.</li></ol>
<p>For a small project this is one line in a shared table and a ten-minute talk. Its purpose is not to refuse. It is to make the trade visible.</p>
<h3>The second spray station</h3>
<p>In week 13, Owen from sales asks for a second spray station. "The walls are open anyway." Nadia does not say yes or no. She returns two days later with this:</p>
<table><thead><tr><th>Option</th><th>Cost</th><th>Time</th></tr></thead><tbody>
<tr><td>Add it now</td><td>+ CA$35,000</td><td>+ 4 weeks, with revised drawings</td></tr>
<tr><td>Run empty electrical conduit now, station later</td><td>+ CA$3,000</td><td>None, if approved this week</td></tr>
<tr><td>Keep the original scope</td><td>None</td><td>None</td></tr>
</tbody></table>
<p>Helen chooses the conduit. She adds CA$3,000 of new money. She does not use contingency or the reserve, because this is new scope, not a risk or a surprise inside the agreed work. The work budget becomes CA$223,000 and the approved total becomes CA$253,000. The electrical contractor confirms what the permit allows before starting. The second station goes on a "phase two" list.</p>
<h3>Useful words</h3>
<p>"That is a good idea. Let me check what it does to the date and the budget, and Helen can choose." This keeps the relationship and protects the plan.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Larson, R. and Larson, E. (2009), <a href="https://www.pmi.org/learning/library/top-five-causes-scope-creep-6675" rel="noopener">Top five causes of scope creep and what to do about them</a></li>
</ul>
""",
 ["Scope creep is growth that nobody decided on; many small extras add up.",
  "Capture, assess, decide, update and tell, even if it takes only ten minutes.",
  "New scope needs new money or a swap; contingency is for identified risks."],
 "Start a change log with five columns: request, who asked, effect on cost and time, decision, date. Add every request you received this month.",
 "A manager asks you to add a small feature. What is the best first response?",
 ["Write it down and check its effect on time and cost", "Say yes, because it is small and keeps people happy", "Say no, because the scope was already signed off", "Add it and pay for it from the contingency"], 0,
 "Capture and assess first. Then the person with the authority can decide with facts."),
]

M4 = [
step("Agile basics for small teams", 8, r"""
<p>You do not need software or certified staff to use agile ideas. A wall, some cards and a weekly habit are enough for many small teams.</p>
<h3>The backlog</h3>
<p>A <strong>backlog</strong> is one ordered list of everything the team might do, with the most valuable item at the top. One person owns the order. Items near the top are small and clear; items lower down can stay vague. At Coast Range, Marco owns the backlog for the spray work instructions, colour samples and job board.</p>
<h3>Kanban: limit work in progress</h3>
<p>A <strong>Kanban</strong> board shows each item moving from "To do" through "Doing" and "Checking" to "Done". The real power is the <strong>work-in-progress (WIP) limit</strong>: for example, no more than three items in "Doing". When the limit is reached, people help finish something before starting something new.</p>
<p>The arithmetic explains why. When work flows steadily:</p>
\[ \text{Average cycle time} = \frac{\text{Average work in progress}}{\text{Items finished per week}} \]
<p>With 12 items open and 4 finished each week, an item takes about 3 weeks. Cut the open items to 6 at the same pace and it takes about 1.5 weeks. This relationship is known as Little's law.</p>
<h3>Scrum: a fixed rhythm</h3>
<p><strong>Scrum</strong> suits a team that builds one product together. Work happens in <strong>Sprints</strong> of one month or less. The team plans a goal, meets for 15 minutes each day, shows the result at a review and then improves its own way of working in a retrospective. There are three roles (the guide calls them accountabilities): a Product Owner who orders the backlog, a Scrum Master who helps the team use Scrum well, and the Developers who do the work. The Scrum Guide says a team is typically 10 or fewer people.</p>
<h3>Which one?</h3>
<table><thead><tr><th>Use</th><th>When</th></tr></thead><tbody>
<tr><td>Kanban</td><td>Requests arrive any day and priorities move, such as maintenance or design support</td></tr>
<tr><td>Scrum</td><td>One team has a shared goal and can protect a few weeks at a time</td></tr>
<tr><td>Just a board and a weekly review</td><td>The team is two to four people, part-time</td></tr>
</tbody></table>
<p>Nadia chooses the last one. Every second Thursday the crew tries the newest work instruction on a real panel in the old spray area and says what to fix. The first drafts take two weeks; the later rounds use the task's float. After three rounds, the instructions are shorter and the crew trusts them.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Schwaber, K. and Sutherland, J. (2020), <a href="https://scrumguides.org/scrum-guide.html" rel="noopener">The Scrum Guide</a></li>
<li><a href="https://kanbanguides.org/english/" rel="noopener">The Kanban Guide</a>, version 2025.5</li>
</ul>
""",
 ["Keep one ordered backlog with one owner.",
  "Limit work in progress: fewer open items means each one finishes sooner.",
  "Scrum gives a fixed rhythm for one team; Kanban suits work that arrives at any time."],
 "Put your team's open work on a board with To do, Doing and Done. Count the items in Doing, then set a limit below that number for two weeks.",
 "A team has 20 items in progress and finishes 5 a week. About how long does an average item take?",
 ["4 weeks", "5 weeks", "20 weeks", "1 week"], 0,
 "20 ÷ 5 = 4 weeks. Fewer open items at the same pace would shorten this."),

step("Closing the project and learning from it", 7, r"""
<p>Many projects never finish. They fade, with small jobs open and nobody sure who owns the result. Closing is a planned step, not a feeling.</p>
<h3>Accept the result</h3>
<p>Go back to the acceptance list in the scope statement and check each item with the sponsor and the user. At Coast Range the room is accepted only when the final inspections are passed, the occupancy permit is issued if one is required, measured airflow meets the design, five trial jobs meet the standard and every sprayer has been trained and signed off. Remaining small defects go on a <strong>punch list</strong> with an owner and a date.</p>
<p>Do not trade safety or legal items for an opening date. Without the approvals and training, the room does not open, whatever the calendar says.</p>
<h3>Hand over to operations</h3>
<ul><li><strong>Owner:</strong> Marco takes responsibility for the room from an agreed date.</li>
<li><strong>Documents:</strong> as-built drawings, manuals, permits, test reports, warranties, procedures.</li>
<li><strong>Upkeep:</strong> filter changes, inspections and spare parts are in the maintenance schedule and the operating budget.</li>
<li><strong>Support:</strong> who to call in the first month.</li></ul>
<h3>Close the money and the contracts</h3>
<p>Collect final invoices, compare the final cost with the baseline and return unused reserve. For construction work in BC, plan for the Builders Lien Act before you sign, not at the end. It generally requires a 10% holdback from the first payment on each contract where a lien is possible. Contracts of CA$100,000 or more generally also need a separate holdback account. When this course was written, in December 2026, the holdback period was 55 days after completion. The rules are being updated, so ask a construction lawyer before you sign and before you release the money.</p>
<h3>Hold a lessons-learned session</h3>
<p>Meet for an hour while memories are fresh, and also at major milestones, not only at the end. Ask four questions:</p>
<ol><li>What did we expect?</li><li>What happened?</li><li>Why was there a difference?</li><li>What will we do next time, and who will change it?</li></ol>
<p>Talk about the process, not about who is to blame. A lesson that stays in a file changes nothing. Nadia's lesson was "book the City review meeting before the drawings are finished, not after". It became a line in the company's project checklist.</p>
<h3>Check the benefit later</h3>
<p>Opening the room is not the goal. Three months after opening, Tom compares outside finishing costs with the target of CA$2,250 a month. Put that date in the calendar now, and name who will do it.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Rowe, S. F. (2007), <a href="https://www.pmi.org/learning/library/lessons-learned-taking-next-level-7387" rel="noopener">Lessons learned: taking it to the next level</a></li>
<li>Province of British Columbia, <a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/97045_01" rel="noopener"><em>Builders Lien Act</em></a></li>
</ul>
""",
 ["Close against the agreed acceptance list, with a dated punch list for small defects.",
  "Hand over an owner, documents, upkeep and support, not just a finished room.",
  "Turn each lesson into a changed checklist, and check the benefit months later."],
 "Write the acceptance list for your project today, even if it is only half done. Share it with the sponsor and ask what is missing.",
 "When should a team hold lessons-learned sessions?",
 ["At major milestones and at the end", "Only if the project has gone badly", "One year later, when emotions are calm", "Only after the final invoice is paid"], 0,
 "Milestone sessions catch lessons while people remember and while they can still help this project."),

step("Why projects fail, and early warning signs", 7, r"""
<p>Project failures are rarely mysteries. The same few causes appear again and again, and most show early signs that somebody noticed and did not say.</p>
<h3>Seven common causes</h3>
<table><thead><tr><th>Cause</th><th>Early sign</th><th>What to do</th></tr></thead><tbody>
<tr><td>Unclear goal or scope</td><td>Two people describe the result differently</td><td>Stop and rewrite the charter together</td></tr>
<tr><td>Absent sponsor</td><td>Decisions wait more than a week</td><td>Book a fixed 20 minutes every second week</td></tr>
<tr><td>Date set before the plan</td><td>"It has to be June" with no task list</td><td>Show the critical path and offer choices</td></tr>
<tr><td>Not enough people hours</td><td>The same tasks slip every week</td><td>Agree hours again, or cut scope</td></tr>
<tr><td>Uncontrolled change</td><td>Work nobody can find in the plan</td><td>Restart the change log</td></tr>
<tr><td>Bad news hidden</td><td>Green reports, then suddenly red</td><td>Fixed rules for progress; thank early warnings</td></tr>
<tr><td>Users forgotten</td><td>Users first see the result at the end</td><td>Bring them into trials now</td></tr>
</tbody></table>
<p>Requirements deserve special care. In a PMI survey of more than 2,000 practitioners reported in 2014, nearly half of unsuccessful projects missed their goals mainly because of poor requirements management. In plain words: people did not agree clearly on what was needed.</p>
<h3>The sunk cost trap</h3>
<p>"We have already spent CA$75,000, so we must continue" is not a reason. That money is gone in either case. Ask only: from today, is the remaining cost worth the benefit we still expect? For Coast Range, suppose the remaining cost is about CA$164,000 and the net benefit is still CA$62,500 a year. Payback on the remaining money is about 2.6 years, so continuing makes sense. If the main customer left and the benefit fell to CA$10,000 a year, the answer would change.</p>
<h3>Stopping can be good management</h3>
<p>Agree at the start on two or three <strong>checkpoints</strong> where the sponsor chooses to continue, change or stop. Coast Range has one at the end of week 4, after design and before the booth is ordered. The booth order comes before the permit, so it needs clear change and cancellation terms. A project stopped at the right moment is a good decision, not a failure.</p>
<h3>Recovering a project in trouble</h3>
<ol><li>Find the true status with the people doing the work.</li>
<li>Protect safety and legal requirements first.</li>
<li>Replan only the remaining work, using real availability.</li>
<li>Give the sponsor two or three options, each with cost and date.</li>
<li>Reset the baseline once, openly, and keep the old one for learning.</li></ol>
<h3>Sources</h3>
<ul class="sources">
<li>PM Network (October 2014), <a href="https://www.pmi.org/learning/library/requirements-management-survey-13449" rel="noopener">Requirements management: required for success</a></li>
</ul>
""",
 ["Most failures come from unclear goals, absent sponsors, missing hours, hidden news and loose change.",
  "Ignore sunk cost: compare the remaining cost with the benefit still expected.",
  "Plan checkpoints where stopping is a normal, respectable choice."],
 "Check your project against the seven early signs. Pick the one that worries you most and do the matching action this week.",
 "A project has spent CA$50,000. Finishing costs CA$40,000 more, and the expected total benefit has fallen to CA$15,000. What should the sponsor consider?",
 ["Stopping, since the remaining cost is more than the benefit", "Continuing, since more than half the money is already spent", "Continuing, so that the first CA$50,000 is not wasted", "Adding contingency, so that the benefit can recover"], 0,
 "Only future cost and future benefit matter: CA$40,000 more would buy CA$15,000."),

step("Your one-page project plan", 10, r"""
<p>You now have every part of a sound plan. This last lesson puts them on one page that a busy sponsor will read and sign.</p>
<h3>Fill in the page</h3>
<p>Copy this table and complete the right-hand column for your project. The middle column shows how Coast Range answered.</p>
<table><thead><tr><th>Section</th><th>Coast Range example</th><th style="width:36%">Your project</th></tr></thead><tbody>
<tr><td>1. Purpose and benefit</td><td>Bring 75% of outside finishing in house; net CA$62,500 a year</td><td></td></tr>
<tr><td>2. Sponsor, manager, limits</td><td>Helen; Nadia, up to CA$2,500 with no change of date</td><td></td></tr>
<tr><td>3. Included and not included</td><td>One room, one booth, training; no second booth</td><td></td></tr>
<tr><td>4. Done when</td><td>Inspections passed, airflow tested, five trial jobs good, crew signed off</td><td></td></tr>
<tr><td>5. Approach</td><td>Hybrid: predictive build, two-week cycles for procedures</td><td></td></tr>
<tr><td>6. Milestones and end date</td><td>Permit week 10, booth week 14, room week 15, ready week 21; promise 9 July</td><td></td></tr>
<tr><td>7. Money</td><td>220,000 work + 22,000 contingency + 8,000 reserve = CA$250,000</td><td></td></tr>
<tr><td>8. Top three risks</td><td>Permit sent back; booth late; electrical upgrade</td><td></td></tr>
<tr><td>9. Team and hours</td><td>Marco 12 h a week; Tom 4 h; Nadia 16 h</td><td></td></tr>
<tr><td>10. Tracking and changes</td><td>Tuesday check-in; report every second Friday; change log</td><td></td></tr>
<tr><td>11. Close and benefit check</td><td>Marco owns the room; Tom checks savings three months after opening</td><td></td></tr>
</tbody></table>
<h3>Test it before you share it</h3>
<ul><li>Could someone outside the project explain the goal after reading it once?</li>
<li>Does every milestone have a clear "done"?</li>
<li>Have the people named agreed to the hours?</li>
<li>Does the date come from the critical path, with a visible buffer?</li></ul>
<p>Then sit with the sponsor for 20 minutes. Ask, "What would make you say no?" Fix that first, and get a signature.</p>
<h3>Your first week</h3>
<ol><li>Day 1: write sections 1 to 4.</li>
<li>Day 2: build the work breakdown with the team.</li>
<li>Day 3: estimate and link the tasks.</li>
<li>Day 4: run a premortem and set the contingency.</li>
<li>Day 5: review with the sponsor.</li></ol>
<p>These are short working sessions, not full days. A larger project needs more time for quotes and expert advice.</p>
<h3>Where to go next</h3>
<ul><li><strong>Project Leadership for Operational Excellence:</strong> lead improvement projects from assessment to lasting results. It repeats some planning tools from this course and adds team leadership, change and sustaining results.</li>
<li><strong>Change Management Foundations:</strong> help people take up what your project delivers.</li>
<li><strong>Stakeholders, Communication and Resistance:</strong> plan engagement and handle difficult conversations.</li></ul>
<p>If you plan to write the PMP exam, check PMI's current rules for education and experience. Keep in mind that this short course does not satisfy the training-hours requirement by itself.</p>
""" + PMI_NOTE,
 ["One page is enough to agree on purpose, scope, money, dates, risks, people and tracking.",
  "Test the plan with an outsider and the sponsor before work starts.",
  "Keep the page current: update it when an approved change alters the plan."],
 "Complete the right-hand column for a real project this week and book 20 minutes with your sponsor to review it.",
 "What is the best source for the end date on a one-page plan?",
 ["The critical path plus a visible buffer", "The date the sponsor first mentioned", "The sum of all task durations in the plan", "The date the last similar project finished"], 0,
 "The longest linked chain sets the shortest length. A visible buffer turns it into a promise."),
]

SCEN = dict(
 start="date",
 curve_title="Project control outlook, next 12 weeks", curve_from_start=True, curve_start="now",
 curve_you="Your project", curve_ref="A well-run project", outcome_label="Outcome · after the finishing room opens",
 meters=[dict(key="adoption", label="Project control", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=45)],
 nodes={
  "date": dict(week="Week 0", title="The owner wants a date",
   text="Helen, the owner, has a big customer visiting. She asks you to promise that the new finishing room will open in April. You have a scope list, but no schedule yet.",
   choices=[
    dict(label="Promise April. A firm deadline will keep everyone focused.", next="permit", fx=dict(adoption=-10, trust=-6),
         why="The date came before the plan. The team knows it is not realistic, and every later report will look late."),
    dict(label="Say it is impossible to give any date until the drawings are finished.", next="permit", fx=dict(adoption=-3, trust=-2),
         why="Honest, but not helpful. The sponsor will fill the gap with her own guess."),
    dict(label="Give a rough range now, explain what it depends on, and promise a firm date once the tasks are linked.", next="permit", fx=dict(adoption=10, trust=8),
         why="A range with reasons is useful at once. The firm date will come from the critical path."),
   ]),
  "permit": dict(week="Week 9", title="The City has comments",
   text="The permit reviewer asks for a change to the fire protection drawings. The permit is on the critical path. The room contractor has a crew free on Monday and offers to start before the permit is issued.",
   choices=[
    dict(label="Get the engineer to answer the comments this week, log the issue with an owner and date, and tell Helen about a possible one-week slip.", next="report", fx=dict(adoption=11, trust=8),
         why="The critical task gets attention, the sponsor hears early, and nobody builds without approval."),
    dict(label="Let the crew start on Monday so that the schedule holds.", next="report", fx=dict(adoption=-12, trust=-8),
         why="Work without the permit can be stopped or torn out, and it puts people and the business at legal and safety risk."),
    dict(label="Wait for the engineer's next regular visit in two weeks.", next="report", fx=dict(adoption=-7, trust=-3),
         why="Two idle weeks on the critical path move the opening date by about two weeks."),
   ]),
  "report": dict(week="Week 12", title="The status report",
   text="Earned value shows SPI 0.81 and CPI 0.92. The forecast uses most of the contingency. Helen reads your report tomorrow.",
   choices=[
    dict(label="Report green. The gap is small and you expect to catch up.", next="change", fx=dict(adoption=-9, trust=-7),
         why="Hidden bad news removes the sponsor's time to help. The team also learns that problems should be hidden."),
    dict(label="Report amber, show the one-week slip and the cost range, and bring two recovery options.", next="change", fx=dict(adoption=10, trust=9),
         why="Facts, causes and options let Helen decide while there is still time."),
    dict(label="Send the full earned value table without comment.", next="change", fx=dict(adoption=-2, trust=-2),
         why="The numbers are correct, but she still does not know what they mean or what you need from her."),
   ]),
  "change": dict(week="Week 13", title="While the walls are open",
   text="Owen from sales asks for a second spray station. The contractor says it is easy to add now. Adding it means about CA$35,000 and four more weeks.",
   choices=[
    dict(label="Assess it, then give Helen three options: add it now, run empty conduit for later, or keep the scope.", next="open", fx=dict(adoption=10, trust=7),
         why="The trade is visible and the right person decides. The idea is kept for phase two."),
    dict(label="Refuse. The scope is signed and nothing changes.", next="open", fx=dict(adoption=-1, trust=-6),
         why="The date is safe, but a cheap step for the future is lost and people stop bringing ideas."),
    dict(label="Agree and take the money from contingency.", next="open", fx=dict(adoption=-12, trust=-3),
         why="The cost is more than the whole contingency, and known risks now have no cover."),
   ]),
  "open": dict(week="Week 21", title="Ready, almost",
   text="The room looks finished. The final inspection is on Thursday and two sprayers still need training. A customer job is waiting, and the outside shop is full until Friday.",
   choices=[
    dict(label="Spray the customer job tonight with the trained staff, and do the rest later.", next=None, fx=dict(adoption=-14, trust=-10),
         why="Using the room before approval and training risks a fire, an injury and an order to stop work."),
    dict(label="Open after the inspection and declare the project finished.", next=None, fx=dict(adoption=-3, trust=-3),
         why="Passing the inspection is not enough. Employers must train workers before they do this work, and two sprayers are not trained. Handover and the benefit check are missing too."),
    dict(label="Call the customer about a short delay, finish the inspection, training and trial jobs, then hand over to Marco with a dated punch list.", next=None, fx=dict(adoption=11, trust=9),
         why="The acceptance list is met, operations own the room, and one honest call protects the customer relationship."),
   ]),
 },
 endings=[
  dict(min=80, title="Opened, accepted and useful", text="The room opens inside the promised window. The crew is trained, the costs are explained, and outside finishing starts to fall. Three months later, the benefit check confirms it."),
  dict(min=50, title="Open, with loose ends", text="The room works, but some decisions cost time, money or goodwill. The punch list is long, and it is not clear who owns it. Look again at the steps where control dropped."),
  dict(min=0, title="Built, but out of control", text="The date moved without warning, the money is gone and the team is tired. The room exists, but nobody is sure it is ready. Try again and ask who should decide, and with what facts."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in small projects, not measured values. Real spray rooms need qualified designers, permits and the employer's safety procedures.",
)

course = dict(
 id="project-management-fundamentals",
 title="Project Management Fundamentals",
 tagline="Handed a project without training? Learn to plan it, run it, handle change and close it with confidence.",
 summary=("Learn to plan, schedule, budget, track and close a project, even without formal training. Free course with a worked example and a one-page plan. "
          "You will choose between predictive, agile and hybrid approaches, build a work breakdown structure, make three-point estimates, "
          "find the critical path, set contingency, track progress with simple earned value and control changes. A fictional Vancouver "
          "millwork shop opening a new finishing room runs through every module. The course is not affiliated with PMI and does not by itself "
          "meet the training-hours requirement for the PMP exam."),
 audience=["People handed a project without formal training",
           "Office managers and coordinators who run projects beside their daily work",
           "Supervisors, engineers and technical staff leading their first project",
           "Owners who sponsor projects and want fewer surprises"],
 outcomes=["Tell projects from operations, and set clear roles and decision limits",
           "Write a charter with a business case and success measures",
           "Choose a predictive, agile or hybrid approach for each part of a project",
           "Build a work breakdown, an estimate, a critical path and a budget with contingency",
           "Manage risks, track progress with earned value and control scope changes",
           "Close a project properly and write a one-page project plan"],
 modules=[
  dict(title="Project Foundations", summary="What a project is, who does what, why it is worth doing and which approach fits.", steps=M1),
  dict(title="Planning with Numbers", summary="Scope and work breakdown, estimates, the critical path, budget and contingency.", steps=M2),
  dict(title="Delivering the Project", summary="Risks and issues, team and communication, earned value and change control.", steps=M3),
  dict(title="Agile, Closing and Your Plan", summary="Agile basics for small teams, closing and learning, why projects fail, and a one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="pmf-approach", type="classify", title="Which approach fits?", after_step=4,
       intro="Nine pieces of work at Coast Range Millwork, the course's fictional case company. Choose the best fit for each one, then check your answers. Pick 'Operations' if it is not a project at all.",
       config=dict(categories=["Predictive", "Agile", "Hybrid", "Operations"], items=[
        dict(text="Replace the shop's main electrical panel during a planned weekend shutdown, following approved drawings.", answer=0, why="The result is fixed, approvals are needed and late changes are costly."),
        dict(text="Create a new design-idea page on the website, with customers reacting to a draft every week.", answer=1, why="Needs are unclear, changes are cheap and feedback is frequent."),
        dict(text="Spray and pack the cabinet doors for this week's orders.", answer=3, why="It repeats every week. Improve it as a process."),
        dict(text="Open the new finishing room: a permitted build with fixed drawings, plus work instructions tested with the crew in short cycles.", answer=2, why="Two kinds of work, each with its own approach."),
        dict(text="Pay supplier invoices on the 15th and 30th of each month.", answer=3, why="A repeating routine with no end date."),
        dict(text="Build a small quoting tool. The estimators are not sure what they need, but they can test it every Friday.", answer=1, why="Users learn what they need by trying it, and they are available often."),
        dict(text="Install a used panel saw on an engineered base, with one delivery date and one crane booking.", answer=0, why="Clear result, fixed sequence and an expensive mistake if the base is wrong."),
        dict(text="Move to a new showroom: a fixed lease date and construction, while the display concept is tested with visitors in stages.", answer=2, why="Predictive for the lease and build, short cycles for the displays."),
        dict(text="Inspect and replace the spray filters every month.", answer=3, why="Scheduled upkeep repeats with no finish line."),
       ])),
  dict(id="pmf-evm", type="calc", title="Earned value status check", after_step=8,
       intro="The starting numbers are Coast Range Millwork at the end of week 12. Enter your own project's planned value, earned value, actual cost and work budget to see where you stand and where the cost is heading.",
       config=dict(calc="evm_status", note="Planned value and earned value can never be more than the work budget. If yours are, check your entries. Planned value is the budget for work that should be done by now; earned value is the budget for work really done. The forecast assumes that cost efficiency stays the same. Indices are less reliable in the first weeks of a project, and SPI does not give you a finish date: check the critical path for that.")),
  dict(id="pmf-sim", type="scenario", title="Run the finishing room project", after_step=14,
       intro="You are the project manager at Coast Range Millwork, a fictional Vancouver shop. Make five decisions between the first conversation and opening day, and watch their effect on project control and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Two kinds of work", title="Project or operations?", caption="Switch between the two. Both matter; they need different management.",
       config=dict(neutral=True,
                   left=dict(title="Project", points=["Has a start and an end", "Makes something new for us", "Temporary team and its own budget", "Example: open a new finishing room"]),
                   right=dict(title="Operations", points=["Continues with no end date", "Repeats the same work well", "Permanent team and yearly budget", "Example: spray this week's doors"]))),
  dict(step=7, type="timeline", title="The finishing room schedule", caption="Click each phase of the critical path. The figure shows planned weeks, with the buffer at the end.",
       config=dict(phases=[dict(label="Weeks 1-4", title="Design", items=["Sealed drawings", "Landlord consent in writing", "Booth ordered at the end of week 4"]),
                           dict(label="Weeks 5-10", title="Permit", items=["Critical: any delay moves the end date", "Procedures drafted at the same time", "Booth is being made (1 week of float)"]),
                           dict(label="Weeks 11-15", title="Room", items=["Walls, electrical, sprinklers, lighting", "Booth planned to arrive by the end of week 14"]),
                           dict(label="Weeks 16-20", title="Install and test", items=["Booth and ventilation: 3 weeks", "Commissioning and inspections: 2 weeks"]),
                           dict(label="Week 21", title="Train", items=["Crew training and trial jobs", "Planned finish: 25 June 2027", "Two-week buffer, promise: 9 July 2027"])])),
  dict(step=8, type="stack", title="Three layers of project money", caption="Click each layer to see what it is for and who controls it.",
       config=dict(top_label="Approved funding: CA$250,000", hint="Keep the layers separate so that you can see what is being used.", layers=[
        dict(label="Work budget: CA$220,000", text="The sum of all work packages. The project manager spends it on the planned scope."),
        dict(label="Contingency: CA$22,000", text="For risks on the register. The project manager uses it within her limit; the sponsor approves larger amounts."),
        dict(label="Management reserve: CA$8,000", text="For surprises inside the agreed scope that nobody listed. Only the sponsor releases it.")])),
  dict(step=11, type="bars", title="Week 12: planned, earned, spent", caption="Compare the bars. Earned is shorter than planned, so work is behind. Spent is longer than earned, so the work cost more than its budget.",
       config=dict(unit="thousand CA$", total=False, items=[dict(label="Planned (PV)", value=85), dict(label="Earned (EV)", value=69, highlight=True), dict(label="Spent (AC)", value=75)],
                   note="SPI = 69 ÷ 85 = 0.81. CPI = 69 ÷ 75 = 0.92. Work budget: CA$220,000.")),
  dict(step=12, type="flow", title="A light change process", caption="Click each step to see how the request for a second spray station was handled.",
       config=dict(steps=[dict(label="Capture", text="Owen's request goes into the change log, with the reason."),
                          dict(label="Assess", text="Second station: + CA$35,000 and + 4 weeks. Conduit only: + CA$3,000 and no delay."),
                          dict(label="Decide", text="Helen, the sponsor, chooses the conduit and adds CA$3,000 of new money."),
                          dict(label="Update", text="Scope, drawings and work budget (now CA$223,000) are changed."),
                          dict(label="Tell", text="The contractor, the team and Owen all hear the decision.")])),
  dict(step=13, type="cycle", title="One short agile cycle", caption="Click each stage to see how the crew improved its spray work instructions every two weeks.",
       config=dict(center="2 weeks", stages=[
        dict(label="Pick", text="Take the most valuable item from the top of the backlog."),
        dict(label="Build", text="Draft one short work instruction, not all of them."),
        dict(label="Try", text="The crew uses it on a real panel."),
        dict(label="Review", text="What was unclear? What was missing? Fix it or add it to the backlog."),
        dict(label="Improve", text="Agree one better way of working for the next cycle.")])),
 ],
 exam=[
  E("Which statement best separates a project from operations?", ["A project ends once its result is delivered", "A project always costs more than operations do", "A project is work that only managers may lead", "A project repeats until its quality is good"], 0, "Projects are temporary and create something new; operations continue."),
  E("The owner signed the charter, then stopped answering messages. Two decisions have waited three weeks. What is the main problem?", ["The sponsor role is not being filled", "The project team is too small for the work", "The work breakdown structure is too detailed", "The schedule has too much float in it"], 0, "The sponsor must make decisions and remove barriers. Book fixed time or agree on a delegate."),
  E("A project costs CA$90,000. It saves CA$40,000 a year and adds CA$10,000 a year in running costs. What is the simple payback?", ["3 years", "2.25 years", "9 years", "1.8 years"], 0, "Net benefit is 40,000 − 10,000 = 30,000 a year. 90,000 ÷ 30,000 = 3 years."),
  E("Which success measure shows the benefit of a new booking system, not just its delivery?", ["Missed appointments fall from 12% to 6%", "The system went live on the planned date", "The final cost stayed within the budget", "All of the planned features were installed"], 0, "The other three measure delivery. Fewer missed appointments is the benefit."),
  E("A bridge repair has fixed drawings, legal inspections and very costly changes. Which approach fits best?", ["Predictive", "Agile", "Kanban only", "No plan, because repairs are operations"], 0, "Clear result, fixed approvals and costly changes favour planning first."),
  E("What does the 100% rule say about a work breakdown structure?", ["It holds all the work in scope and nothing more", "Every task has to be 100% complete before pay", "Each team member must be used 100% of the time", "The plan must be 100% certain before approval"], 0, "The pieces add up to the whole scope: nothing missing, nothing extra."),
  E("Estimates for a task are: optimistic 6 days, most likely 9 days, pessimistic 18 days. What is the weighted (PERT) estimate?", ["10 days", "9 days", "11 days", "12 days"], 0, "(6 + 4 × 9 + 18) ÷ 6 = 60 ÷ 6 = 10 days."),
  E("A renovation has two chains of tasks: 5 + 4 + 6 weeks and 5 + 8 + 1 weeks. How long is the critical path?", ["15 weeks", "14 weeks", "29 weeks", "24 weeks"], 0, "The chains are 15 and 14 weeks. The longest one is the critical path."),
  E("You need to finish earlier. Where should you spend extra money first?", ["On a task that is on the critical path", "On the task with the most float left", "On the cheapest task, wherever it is", "On every task equally, to be fair"], 0, "Only shortening critical tasks moves the end date. Then check whether another path has become critical."),
  E("A task with 2 weeks of float is going to be 5 weeks late. What is the likely effect on the end date?", ["It moves about 3 weeks", "It moves about 5 weeks", "It does not move at all", "It moves about 7 weeks"], 0, "The first 2 weeks use up the float. The other 3 weeks move the end date."),
  E("Who normally controls the management reserve?", ["The sponsor", "The contractor", "Any team member", "The project manager alone"], 0, "It covers surprises that nobody listed, so the sponsor releases it."),
  E("A supplier has gone bankrupt and your order will not arrive. How should you record this?", ["As an issue, with an owner and a date", "As a risk with a likelihood score of 5", "As a lesson learned, for the final report", "As a change request from the supplier"], 0, "It has already happened, so it is an issue that needs action now."),
  E("You buy insurance against damage to a machine during shipping. Which risk response is this?", ["Transfer", "Avoid", "Accept", "Ignore"], 0, "Insurance moves part of the financial effect to another party."),
  E("A team member reports early that her task will slip by a week. What is the best reaction?", ["Thank her, then look at the options together", "Tell her to find a way and keep it on time", "Leave it out of the report until it is certain", "Give the task to somebody else straight away"], 0, "Early warnings give you time to act. Blame teaches people to hide them."),
  E("At the end of month 2, PV is CA$50,000, EV is CA$45,000 and AC is CA$40,000. What is the status?", ["Behind schedule and under cost", "Ahead of schedule and over cost", "Behind schedule and over cost", "Ahead of schedule and under cost"], 0, "EV is below PV (less done than planned) and above AC (the work cost less than its budget)."),
  E("The work budget is CA$100,000 and CPI is 0.80. If cost efficiency stays the same, what is the forecast total?", ["CA$125,000", "CA$120,000", "CA$80,000", "CA$180,000"], 0, "EAC = 100,000 ÷ 0.80 = CA$125,000."),
  E("Your IT contractor adds an extra report that nobody asked for, 'as a bonus', and uses two project days. What is this called?", ["Gold plating", "Float", "Fast-tracking", "Risk transfer"], 0, "It is unrequested scope. It uses project time without a decision."),
  E("Everyone on a team is busy, 15 items are open and very little gets finished. What should the team try first?", ["Set a lower limit on open items", "Start the urgent items straight away", "Assign more items to each person", "Hold the daily meeting twice a day"], 0, "Limiting work in progress pushes the team to finish before starting."),
  E("In Scrum, who decides the order of the items in the Product Backlog?", ["The Product Owner", "The Scrum Master", "The newest developer", "A vote of all stakeholders"], 0, "The Product Owner is accountable for the backlog and its order."),
  E("The new warehouse layout is finished. Which action best completes the handover?", ["Name an operations owner and give them the documents", "Send the team a thank-you message and close the files", "Keep the project manager in charge of it permanently", "Wait and see whether anyone reports a problem with it"], 0, "Operations need an owner, documents, upkeep and support before the project closes."),
 ],
)

if __name__ == "__main__":
    write(course, "project-management", __file__, lengths=True, shuffle_seed=1203, links=True)
