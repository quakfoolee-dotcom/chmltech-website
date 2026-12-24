"""Source for content/courses/owner-to-leader.json (run: python3 content/courses/src/owner_to_leader.py).

From Owner-Operator to Leader. Draft V4, deep version (Dec 2026).
Case company: Harbourfrost Refrigeration (fictional). All case numbers are invented and were recomputed in Python.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write
from owner_to_leader_deep import DEEP, PRACTICE, CASE, EXTRA, EXISTING_MODULE

M1 = [
step("Why the owner becomes the bottleneck", 7, """
<p>Most owners build a business by being good at everything: the work, the customers and the bank. At five people that is a strength. At thirty, the same habit can hold the whole company back.</p>
<h3>What a bottleneck is</h3>
<p>A <strong>bottleneck</strong> is the step that limits everything around it. When every quote, purchase and schedule change needs one person's yes, that person's calendar sets the speed of the company. Hiring more technicians does not help if their questions wait in the same line.</p>
<h3>How the loop feeds itself</h3>
<p>Nobody plans this. An owner answers a question because it is quick. The employee learns that asking is safer than deciding, so next week there are two questions. The owner gets busier, has no time to teach anyone, and concludes that nobody else can decide. The figure shows the loop.</p>
<p>Common signs:</p>
<ul><li>Work stops, or your phone does not, when you take a day off.</li>
<li>Good people say "I'll check with the boss" about small things.</li>
<li>Customers ask for you by name for routine matters.</li>
<li>Important work, such as next year's plan, happens at night or not at all.</li></ul>
<h3>Leading is a different job</h3>
<p>An <strong>owner-operator</strong> owns the business and also does or decides most of its daily work. A <strong>leader</strong> gets results through other people: setting direction, choosing managers, agreeing limits and checking results. You do not stop working. You change what you work on.</p>
<p>Staying small and hands-on is also a fair choice. This course is for owners who want the business to run, grow or be passed on without depending on them every hour.</p>
<h3>The company in this course</h3>
<p>We follow <strong>Harbourfrost Refrigeration</strong>, a fictional company in Vancouver with 30 people and about CA$6.6 million in yearly sales. It installs and repairs walk-in coolers and display cases for grocers and restaurants. The people you will meet are:</p>
<ul><li><strong>Victor Lam</strong>, owner and founder, a refrigeration mechanic by trade;</li>
<li><strong>Priya Nair</strong>, service coordinator, who runs the dispatch desk;</li>
<li><strong>Dale Novak</strong>, lead technician and the best troubleshooter in the company;</li>
<li><strong>Erin Lam</strong>, Victor's daughter, who prepares quotes.</li></ul>
<p>Joanne, the bookkeeper, also appears. In one normal week, Victor counts 42 questions that wait for his answer. He looks at the list on Friday and sees that others could have answered 29 of them, about 69%, if they had known the limits.</p>
<p>This course is general education. It is not legal, tax, financial or human resources (HR) advice. Where a question needs a professional, we say who to ask.</p>
""", ["When every decision needs one person, that person's calendar sets the speed of the company.",
      "Quick answers teach people to ask instead of decide, so the loop feeds itself.",
      "A leader gets results through people, limits and checks, not by making every decision."],
 "For one week, mark every question that waits for you. On Friday, count how many someone else could have answered with a clear limit.",
 "Quotes wait three days for the owner's approval, so the company hires a second estimator. What will probably happen?",
 ["More quotes will wait at the same approval step", "Quotes will go out about twice as fast as now", "The owner will need to approve fewer quotes", "Customers will stop asking to speak to the owner"], 0,
 "The approval is the bottleneck. Adding work before it only makes the line longer."),

step("Where your time really goes", 7, """
<p>Before you change your week, measure it. Memory is a poor record: we remember the long meeting and forget forty short interruptions.</p>
<h3>Run a two-week time audit</h3>
<p>A <strong>time audit</strong> is a simple record of what you did, for how long, and who else could have done it.</p>
<ol><li>Choose two normal weeks, not a holiday week or year end.</li>
<li>Every hour or two, write a few words on your phone or on paper. Do not wait until evening.</li>
<li>Mark each entry with a category and one letter: <strong>M</strong> if only you can do it, <strong>O</strong> if another person could with a clear limit or some training.</li>
<li>Add it up by category and divide by two for a weekly average.</li></ol>
<p>Include evenings and weekends. If you leave them out, you hide the problem.</p>
<h3>Victor's average week</h3>
<table><thead><tr><th>Category</th><th>Hours a week</th><th>Share</th></tr></thead><tbody>
<tr><td>Approving quotes, purchases and schedule changes</td><td>14</td><td>24%</td></tr>
<tr><td>Solving dispatch and technical problems</td><td>13</td><td>22%</td></tr>
<tr><td>Customer calls and complaints</td><td>8</td><td>14%</td></tr>
<tr><td>Paperwork: job sheets, invoices, reports</td><td>8</td><td>14%</td></tr>
<tr><td>Site visits and his own repair jobs</td><td>7</td><td>12%</td></tr>
<tr><td>Owner work: direction, people, cash, risk</td><td>8</td><td>14%</td></tr>
<tr><td><strong>Total</strong></td><td><strong>58</strong></td><td><strong>100%</strong></td></tr>
</tbody></table>
<p>Victor works 58 hours a week and spends 8 of them on the job that only an owner can do. He had guessed "about half".</p>
<h3>Read the result without blame</h3>
<p>Ask three questions. Which category surprised you? Which entries marked O come back every week? What important work did not happen at all? The last one matters most, because work that never happened does not appear in the audit. For Victor, it was visiting his ten largest customers and planning who could run operations.</p>
<p>A time audit has limits. Two weeks may miss seasonal work, and writing things down can change what you do. It is good enough to choose where to start. Keep the sheet: you will compare against it at the end of your 90-day plan.</p>
""", ["Record two normal weeks as you go, including evenings, and mark what another person could do.",
      "Look for repeated tasks marked O, and for important work that never happened.",
      "Keep the result as a baseline for your 90-day review."],
 "Start the audit today: six categories, a letter M or O, and an entry every hour or two. Book 30 minutes in two weeks to add it up.",
 "Which entry in a time audit is the strongest candidate for handing over first?",
 ["A weekly approval that others could give within a limit", "A one-time meeting with the bank about a new loan", "A yearly talk with your lawyer about ownership matters", "A private meeting with a manager about her performance"], 0,
 "It repeats every week and another person can do it with a clear limit, so the time saved returns every week."),

step("The owner's real job", 7, """
<p>If you hand over daily decisions, what is left? Quite a lot. Four areas stay with the owner, even in a company with strong managers.</p>
<h3>Direction, people, cash and risk</h3>
<table><thead><tr><th>Area</th><th>The question you own</th><th>Example at Harbourfrost</th></tr></thead><tbody>
<tr><td>Direction</td><td>Which customers and work do we want, and what will we refuse?</td><td>Grow planned maintenance contracts</td></tr>
<tr><td>People</td><td>Who leads each area, and how do we treat each other?</td><td>Choose and coach an operations manager</td></tr>
<tr><td>Cash</td><td>Can we pay for our plans, and what is the safe minimum?</td><td>Watch the 13-week cash forecast</td></tr>
<tr><td>Risk</td><td>What could seriously hurt people or the company?</td><td>Safety, licences, fraud, reliance on one person</td></tr>
</tbody></table>
<p>The course <a href="../challenge-page/business-basics-for-owners">Business Basics for Owners</a> covers cash forecasts and one-page plans, so we do not repeat them here.</p>
<h3>You can hand over the task, not the final responsibility</h3>
<p>Other people can do the work in all four areas. Joanne prepares the cash forecast. Dale leads safety talks. But if payroll taxes are not sent, "my bookkeeper handles that" is not enough.</p>
<p>Three examples, if your business is a corporation. In BC, directors and officers can be personally liable for up to two months' unpaid wages for each employee, with some exceptions. The Canada Revenue Agency can, under certain conditions, hold directors personally liable for payroll deductions or GST/HST that the company did not send. It says that directors may delegate, but remain responsible, and it lists steps that show care, such as regular reports from finance staff and confirming that payments were made. In BC, every director and officer must also ensure that the corporation follows workplace health and safety law. Ask your lawyer and accountant what applies to you.</p>
<h3>How much time should it take?</h3>
<p>There is no correct percentage. One study recorded a working week for 1,114 chief executives in six countries. Those who spent more time with senior managers and with several functions together tended to run more productive and profitable firms. But that pattern was also more common in larger firms, and the researchers said that there is no single best way to do the job. Take a modest lesson from it: time spent aligning your managers is real work.</p>
<p>Victor sets a target of 20 hours a week on the four areas, up from 8.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-11-section-96" rel="noopener">Employment Standards Act, section 96, guidelines on corporate officers' liability</a></li>
<li>Canada Revenue Agency, <a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/ic89-2/director-s-liability.html" rel="noopener">Information Circular IC89-2, Directors' liability</a></li>
<li>Government of British Columbia, <a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/19001_02" rel="noopener">Workers Compensation Act, Part 2</a>, section 27 (directors and officers)</li>
<li>National Bureau of Economic Research (2023), <a href="https://www.nber.org/reporter/2023number1/ceos-and-firm-performance" rel="noopener">CEOs and firm performance</a>, a summary of the diary study</li>
</ul>
""", ["Four areas stay with the owner: direction, people, cash and risk.",
      "You can delegate the task, but some legal duties stay with directors, so check that key items are done.",
      "Time spent choosing, aligning and coaching managers is part of the real work."],
 "Write one question you should be answering this quarter in each of the four areas. Block two hours this week for the most neglected one.",
 "A bookkeeper sends the payroll deductions each month. What should the owner of a corporation still do?",
 ["Get a regular report and confirm that it was paid", "Nothing, because the duty has been fully handed over", "Take the task back and send the payments personally", "Wait for the accountant to check it after year end"], 0,
 "The task can be delegated. The director remains responsible, and regular reports with proof of payment are a sensible check."),

step("Keep, delegate, automate or stop", 7, """
<p>You have a list of tasks and a clear idea of the owner's job. Now sort the list. Each task gets one of four labels.</p>
<h3>Four labels, in this order</h3>
<ol><li><strong>Stop.</strong> Would anyone notice if this ended? If no customer, employee, law or decision needs it, end it. Ask this first, because it makes no sense to delegate waste.</li>
<li><strong>Automate.</strong> Is it a repeated, rule-based task with clean information? Let software do it, and name a person who checks the result.</li>
<li><strong>Delegate.</strong> Could someone else do it, now or after training, inside a clear limit? Hand it over.</li>
<li><strong>Keep.</strong> Is it about direction, choosing managers, the safe level of cash, or serious risk? Keep it, at least for now.</li></ol>
<p>"I am the best at it" is not on the list. You may be, and it can still be the wrong use of your week. "I enjoy it" is an honest reason to keep one small task, not five.</p>
<h3>What must not be handed over carelessly</h3>
<ul><li><strong>Regulated work.</strong> In BC, contractors that work on refrigeration equipment need a licence from Technical Safety BC. They must name a qualified refrigeration mechanic and a quality control manager. Rules in force since January 2026 also ask for a written quality control program, so check which date applies to you. Work that needs a qualified person goes only to a qualified person.</li>
<li><strong>Money controls.</strong> Do not give one person the power both to add a supplier's bank details and to release the payment. Lesson 6 covers this.</li>
<li><strong>Private matters.</strong> Pay, health and discipline stay with the few people who need to know.</li></ul>
<h3>Victor's sorted week</h3>
<table><thead><tr><th>Label</th><th>Hours a week</th><th>What moves</th></tr></thead><tbody>
<tr><td>Stop</td><td>2</td><td>Retyping job notes into a report nobody opens</td></tr>
<tr><td>Automate</td><td>3</td><td>Appointment reminders; job sheets feed draft invoices</td></tr>
<tr><td>Delegate</td><td>20</td><td>9 of approvals, 8 of daily problems, 3 of routine customer calls</td></tr>
<tr><td>Keep</td><td>33</td><td>Owner work, large quotes, key customers, some site visits</td></tr>
</tbody></table>
<p>The four rows add up to 58 hours. If all goes well, 25 hours leave his list. He plans to put 12 of them into owner work, which rises from 8 to 20 hours. That makes a 45-hour week, not another 58.</p>
<p>Try the lab after this lesson: sort nine of Victor's tasks.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Technical Safety BC, <a href="https://technicalsafetybc.ca/boilers-pressure-vessels-and-refrigeration-contractor-licenses" rel="noopener">Boilers, pressure vessels and refrigeration contractor licences</a></li>
</ul>
""", ["Ask in this order: can we stop it, automate it, delegate it, or must I keep it?",
      "Being the best at a task is not a reason to keep it.",
      "Regulated work, money controls and private matters need care before anything is handed over."],
 "Label every repeated task in your time audit. Total the hours for each label, then choose the largest delegate item as your first handover.",
 "The owner spends two hours a week on a report. Nobody has opened it in months, and no law or customer needs it. What comes first?",
 ["Stop making the report", "Delegate it to the office", "Automate it with software", "Shorten it to one page"], 0,
 "Ask whether to stop before anything else. Delegating or automating waste still costs money."),
]

M2 = [
step("Hand over a task properly", 8, """
<p>"I delegated it and it came back wrong" usually means that a task was handed over, but not the result, the limits or the right to decide. Good delegation is a short, clear agreement.</p>
<h3>Five levels of delegation</h3>
<p><strong>Delegation</strong> means giving someone a task together with the authority to do it, while you remain accountable for the result. How much authority? Say it out loud, using a level:</p>
<table><thead><tr><th>Level</th><th>What you say</th></tr></thead><tbody>
<tr><td>1. Find out</td><td>"Bring me the facts. I will decide."</td></tr>
<tr><td>2. Recommend</td><td>"Bring options and your choice. I will decide."</td></tr>
<tr><td>3. Check first</td><td>"Decide, and tell me before you act."</td></tr>
<tr><td>4. Act and tell</td><td>"Decide and act. Tell me the same day."</td></tr>
<tr><td>5. Own it</td><td>"Decide and act. I will see it in the weekly numbers."</td></tr>
</tbody></table>
<p>The idea is old. Tannenbaum and Schmidt described a range of freedom between manager and team in 1958, and Oncken and Wass described degrees of initiative in 1974. Our five levels are a simple version for small companies. At every level, one rule stays the same: anyone may stop unsafe work, and tells you at once.</p>
<h3>The five-point handover</h3>
<ol><li><strong>Result:</strong> what good looks like, with a number and a date.</li>
<li><strong>Level and limits:</strong> which level, how much money, and what is out of bounds.</li>
<li><strong>Means:</strong> the time, information, tools, training and introductions the person needs.</li>
<li><strong>Checks:</strong> when you will look, and at what.</li>
<li><strong>Playback:</strong> the person tells you the agreement in their own words.</li></ol>
<p>Then tell everyone else who needs to know. If the technicians do not hear that Priya now decides the schedule, they will still call Victor.</p>
<h3>Raise the level step by step</h3>
<p>Match the level to the person's skill in this task and to the cost of a mistake. A careful person who is new to purchasing may start at level 2 and reach level 5 in three months. A person at level 5 on scheduling may be at level 1 on hiring.</p>
<p>Victor hands over the weekly schedule like this: "Result: 92% of jobs start on the day we promised, by the end of June. Level 4 for the first month, then level 5. You may move any job except planned work for our ten largest customers; for that, check with me first. The new dispatcher starts Monday. We look at it together each Tuesday." Priya repeats it, and asks one question he had not thought of: who decides when two emergencies arrive together? They agree that she does.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Tannenbaum, R. and Schmidt, W. H. (1958, reprinted 1973), <a href="https://hbr.org/1973/05/how-to-choose-a-leadership-pattern" rel="noopener">How to choose a leadership pattern</a>, <em>Harvard Business Review</em></li>
<li>Oncken, W. and Wass, D. L. (1974, reprinted 1999), <a href="https://store.hbr.org/product/management-time-who-s-got-the-monkey/99609" rel="noopener">Management time: who's got the monkey?</a>, <em>Harvard Business Review</em></li>
</ul>
""", ["State the level of authority, from finding facts to owning the result.",
      "Cover five points: result, level and limits, means, checks, and playback.",
      "Match the level to the person's skill in that task and to the cost of a mistake."],
 "Pick one task to hand over this week. Write the five points in five lines, then ask the person to play it back to you.",
 "An owner says, \"Choose the new parts supplier, but tell me your choice before you sign.\" Which level is this?",
 ["Level 3, check first", "Level 5, own it", "Level 1, find out", "Level 4, act and tell"], 0,
 "The person decides, but the owner hears about it before any action. At level 4, the owner hears afterwards."),

step("Decision rights and spending limits", 8, """
<p>A clear limit replaces hundreds of questions. <strong>Decision rights</strong> say who may decide what, up to which amount. One page is enough for most companies of this size.</p>
<h3>Harbourfrost's approval table</h3>
<table><thead><tr><th>Decision</th><th>Front line</th><th>Priya, operations manager</th><th>Victor, owner</th></tr></thead><tbody>
<tr><td>Parts and tools for an approved job</td><td>Technicians: up to CA$500</td><td>Up to CA$5,000</td><td>Above CA$5,000</td></tr>
<tr><td>Quotes at the target margin or better</td><td>Erin: up to CA$10,000</td><td>Up to CA$25,000</td><td>Above CA$25,000, or any quote below target margin</td></tr>
<tr><td>Customer credits</td><td>Coordinators: up to CA$250</td><td>Up to CA$2,000</td><td>Above CA$2,000</td></tr>
<tr><td>Overtime</td><td>Ask Priya</td><td>Within the monthly budget and legal limits</td><td>Above the budget</td></tr>
<tr><td>Hiring</td><td>None</td><td>Approved positions, within the pay range</td><td>New positions</td></tr>
<tr><td>Dismissal</td><td>None</td><td>Recommends</td><td>Decides, after HR or legal advice</td></tr>
</tbody></table>
<p>Limits control who may plan overtime. In BC, overtime that the company requires or allows, even indirectly, must still be paid, approved or not, unless the employee is excluded by law.</p>
<p>The amounts are examples. Set yours by asking, "What size of mistake could we absorb without real harm?" The limit is for the whole purchase. Splitting a CA$7,000 order into two orders to stay under CA$5,000 breaks the rule.</p>
<h3>Approving a purchase is not releasing a payment</h3>
<p>More authority must not mean weaker controls. <strong>Separation of duties</strong> means that no single person controls a transaction from start to finish. Harbourfrost keeps five rules:</p>
<ul><li>Joanne prepares payments. She never releases them.</li>
<li>Victor releases payments. If payments to one supplier total more than CA$10,000 within any seven days, they need two releases, his and Priya's. So does any payroll or tax payment above CA$10,000. Two payments for one order count together, whatever the dates. The bank also sets a daily total for each user.</li>
<li>Whoever ordered something never releases the payment for it alone. If Victor ordered it, Priya releases it with him.</li>
<li>For a new supplier or any change of bank details, including an employee's pay account, Joanne calls a number already on file, or one checked independently for a new supplier. She asks the person to state the details, and records the call. Priya checks the number against the file herself, then approves the change. After the first payment, Priya, not Joanne, confirms with the supplier that it arrived.</li>
<li>For purchases, nobody releases a payment without seeing the invoice, the order and proof that the goods or work arrived. An agreed deposit needs the signed order instead.</li></ul>
<p>"Urgent" is not an exception, and neither is "Victor said so". The course <a href="../challenge-page/payment-fraud-and-business-email-compromise">Payment Fraud and Business Email Compromise for SMEs</a> explains the call-back rule in full.</p>
<h3>Make the table work</h3>
<ul><li>Name who acts when an approver is away, before it happens.</li>
<li>Set the same limits in your banking and purchasing software, with a personal login and a second sign-in step for each user. Joanne cannot add bank users or change limits, and any such change sends Victor an alert.</li>
<li>When someone asks about a decision inside their limit, answer, "That one is yours."</li>
<li>Review the table every six months and after any surprise.</li></ul>
<p>Ask your bank which approval settings it offers, and ask your accountant to review the money rules. Your lawyer can say whether a large contract needs the signature of a director or officer.</p>
""", ["A one-page table of decisions, names and amounts replaces hundreds of small questions.",
      "Keep buying, preparing payments, changing bank details and releasing payments in different hands.",
      "Splitting an order, or calling it urgent, does not get around a limit."],
 "Draft your own table with five decisions and three levels. Test it on last week's questions: how many would no longer have reached you?",
 "Priya orders a CA$4,000 compressor for an approved job. Under Harbourfrost's rules, who may release the payment?",
 ["Victor, once Joanne has prepared it", "Priya, since it is within her limit", "Joanne, since she knows the supplier", "Any technician who received the part"], 0,
 "Priya may order it, because it is under CA$5,000. The person who ordered never releases the payment alone, and Joanne only prepares it."),

step("One owner for every result", 7, """
<p>Limits say who may decide. You also need to know who answers for each result. If two people share a result, each can believe that the other has it.</p>
<h3>Draw functions before names</h3>
<p>An <strong>accountability chart</strong> shows the main functions of the business, the results each one must deliver, and one name beside each. It differs from a normal organization chart, which starts from people and titles. Build it in this order:</p>
<ol><li>List the functions the company needs: sales and quoting, operations, technical quality and safety, finance and office, direction.</li>
<li>Write one to three results for each, in words you could measure.</li>
<li>Put one name beside each function. A person may hold several.</li>
<li>Circle every function that has no name, two names, or your name when it should not.</li></ol>
<h3>Harbourfrost's chart</h3>
<table><thead><tr><th>Function</th><th>Results</th><th>One owner</th></tr></thead><tbody>
<tr><td>Direction, key customers, risk</td><td>Yearly plan met; safe level of cash held</td><td>Victor</td></tr>
<tr><td>Operations</td><td>Jobs start on the promised day; overtime within budget</td><td>Priya</td></tr>
<tr><td>Technical quality</td><td>Few repeat visits; technicians trained</td><td>Dale</td></tr>
<tr><td>Quoting</td><td>Quotes out in three working days, at target margin</td><td>Erin</td></tr>
<tr><td>Finance and office</td><td>Invoices out in two working days; payroll and remittances on time</td><td>Joanne</td></tr>
</tbody></table>
<p>Dale, Erin and the dispatch desk report to Priya. Priya and Joanne report to Victor.</p>
<p>The first draft had two names beside operations: Priya and Victor. That was the truth, and it was the problem. Technicians chose whichever answer they liked better.</p>
<h3>Accountable does not mean alone</h3>
<p>Dale owns the repeat-visit result, but he needs parts, training time and honest job notes from others. The owner of a result coordinates the help, watches the number and speaks up early. For shared projects, a RACI chart helps. RACI shows who is responsible, accountable, consulted and informed. The course <a href="../challenge-page/change-management-foundations">Change Management Foundations</a> explains it.</p>
<p>Accountability also needs authority. If Priya answers for overtime but Victor approves it in the hallway, she owns the blame and not the result. Compare the chart with your approval table. Every result on the chart should have matching decisions in the table.</p>
<p>Safety is different in one way. Dale leads technical safety, but the employer, its directors and officers, every supervisor and every worker have legal safety duties in BC. One name on the chart does not remove anyone else's duty.</p>
""", ["List functions and results first, then put one name beside each.",
      "Two owners for one result usually means that nobody owns it.",
      "Give each owner the decisions they need. Safety duties stay with everyone."],
 "Draw your chart on one page. Circle every function with no name, two names or your own name, and fix one circle this month.",
 "Victor and Priya are both named as owner of on-time jobs. What is the best correction?",
 ["Name one of them, and give that person the decisions", "Keep both names, so that one can cover for the other", "Name the whole team, because every job is a team effort", "Remove both names, and measure only the total of jobs"], 0,
 "One result needs one owner with matching authority. Others support that person."),

step("Does a manager pay for itself?", 9, r"""
<p>"I can't afford a manager" may be true. Test it with numbers. The answer depends on the salary, but also on what you do with the freed time.</p>
<h3>What an hour of your time is worth</h3>
<p>Do not use your salary divided by hours. Ask what your <strong>best use of an extra hour</strong> earns. Over ten weeks, Victor logged 50 hours on selling planned maintenance contracts. The contracts he won bring a first-year <strong>contribution</strong>, meaning sales less the variable costs of doing the work, of CA$9,000:</p>
\[ \frac{9{,}000}{50} = \text{CA\$}180 \text{ per hour} \]
<p>This is an estimate from a small sample, and the next hours may earn less. Be careful with it.</p>
<h3>What the help costs</h3>
<p>Victor plans to promote Priya to operations manager, with a raise of CA$18,000, and to hire a dispatcher at CA$62,000. That adds CA$80,000 in pay. He adds 15% for employer contributions and benefits, which gives a <strong>loaded cost</strong> of CA$92,000 a year. The 15% is an example, so ask your accountant or payroll provider for your rate. One-time recruiting and training costs are CA$10,000. Dale's later raise (lesson 9) is not included. Add costs like this to your own figure.</p>
<h3>Three answers</h3>
<p>He will hand over 20 hours a week, for 48 working weeks. He expects to use 60% of the freed time well, or 12 hours. These are the 12 extra hours of owner work from lesson 4, and only some of them are selling. The model values all 12 at CA$180, which is generous: coaching and planning have real value, but nobody can measure it this precisely. The rest is a shorter week.</p>
\[ 20 \times 0.60 \times 180 \times 48 = \text{CA\$}103{,}680 \text{ a year} \]
<ul><li><strong>A full year, once it works:</strong> 103,680 − 92,000 = CA$11,680 ahead.</li>
<li><strong>The first year:</strong> the value builds up evenly over a 4-month <strong>ramp-up</strong>, so two months of value are lost. That leaves 10/12 of 103,680, or CA$86,400. After costs of 92,000 and 10,000, year one is CA$15,600 behind.</li>
<li><strong>Break-even:</strong> he must use at least 92,000 ÷ (20 × 180 × 48) = 53% of the freed time well. Counted in <strong>value</strong>, the plan has paid for itself after about 28 months. The <strong>cash</strong> comes back later, after about 46 months, even if every freed hour brings cash and customers pay two months later. The deeper section shows why.</li></ul>
<h3>What moves the answer</h3>
<p>If Victor uses 75% of the time well, a full year is CA$37,600 ahead and even the first year is CA$6,000 ahead. But the CA$180 is the weakest number. It comes from 50 hours, and the plan needs 576 hours a year at the same value. At CA$160 an hour, the plan only breaks even in a full year. At CA$120, it loses CA$22,880 a year and never pays for itself. More contracts also need technicians with time to do the work. If he drifts back to answering dispatch questions, he pays for a manager and still does the job himself.</p>
<p>The model leaves things out. It gives no value to rest, to lower risk when Victor is away, or to better service. It also ignores a bad hire, the owner's error in estimating CA$180, tax, and cash timing. A first-year gap of CA$15,600 must be paid from cash, so check your 13-week forecast. Then try your numbers in the calculator, and review them with your accountant.</p>
""", ["Value an hour of your time by its best alternative use, not by your salary.",
      "Count the full loaded cost, one-time costs and the ramp-up, then find the break-even share.",
      "The share of freed time that you use well often decides whether a manager pays."],
 "Estimate the five main numbers for your business: hours handed over, value per hour, share used well, yearly loaded cost and ramp-up. Then find your break-even share.",
 "An owner frees 10 hours a week for 50 weeks, uses half of them well, and values that time at CA$200 an hour. What is it worth in a full year?",
 ["CA$50,000", "CA$100,000", "CA$25,000", "CA$10,000"], 0,
 "10 × 0.50 × 200 × 50 = CA$50,000. Forgetting the 50% gives CA$100,000."),
]

M3 = [
step("Choose your first managers", 8, """
<p>Your first manager is one of the biggest decisions you will make. The common mistake is to give the job to the person who does the current work best.</p>
<h3>The best technician may not be the best manager</h3>
<p>A study of sales workers at more than 100 firms found that top sellers were more likely to be promoted. Yet the better a new manager's own past sales, the worse the team tended to perform afterwards. People with experience of working together on sales did better as managers. This was sales work, not refrigeration, but the warning is useful: test for the manager's job, not the old one.</p>
<h3>Promote or hire?</h3>
<table><thead><tr><th></th><th>Promote from inside</th><th>Hire from outside</th></tr></thead><tbody>
<tr><td>Strengths</td><td>Knows customers, people and work</td><td>Has managed before; new ideas</td></tr>
<tr><td>Risks</td><td>Leading former peers; a gap in the old job</td><td>Slower to learn the business; may not fit</td></tr>
<tr><td>Needs from you</td><td>Management training and visible backing</td><td>Careful introduction and early wins</td></tr>
</tbody></table>
<h3>Score the job, not the friendship</h3>
<p>Write the criteria and weights before you think of names. Ask each person the same questions, and score the answers from 1 to 5. This is a <strong>structured interview</strong>. In a large 2022 review of hiring methods, structured interviews were the strongest predictor of job performance on average. Add a work sample, such as planning a difficult week.</p>
<table><thead><tr><th>Criterion</th><th>Weight</th><th>Priya</th><th>Dale</th><th>Outside candidate</th></tr></thead><tbody>
<tr><td>Plans work and follows through</td><td>30%</td><td>4</td><td>2</td><td>4</td></tr>
<tr><td>Coaches people</td><td>25%</td><td>4</td><td>2</td><td>3</td></tr>
<tr><td>Handles conflict calmly</td><td>20%</td><td>4</td><td>2</td><td>3</td></tr>
<tr><td>Uses numbers to decide</td><td>15%</td><td>3</td><td>2</td><td>4</td></tr>
<tr><td>Trade knowledge</td><td>10%</td><td>2</td><td>5</td><td>3</td></tr>
<tr><td><strong>Weighted score</strong></td><td><strong>100%</strong></td><td><strong>3.65</strong></td><td><strong>2.30</strong></td><td><strong>3.45</strong></td></tr>
</tbody></table>
<p>Priya and the outside candidate are close. A small gap in scores is not proof. So Victor gives both the same work sample. Priya plans the difficult week better, and he chooses her. Dale says he never wanted meetings. He gets a technical lead role with its own raise next year, not a consolation prize.</p>
<h3>Put it in writing</h3>
<p>Agree the results, limits, pay, support and review dates. In BC, a job title does not decide whether someone is a "manager" under employment standards. The actual duties do. In short, the person's main work must be supervising or directing people or other resources, or the person must have an executive role. Managers in this sense are excluded from the overtime and statutory holiday pay rules. Others are not, whatever their title or salary. Ask an employment lawyer or HR professional before you assume that a new manager has no right to overtime.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Benson, A., Li, D. and Shue, K. (2019), <a href="https://www.nber.org/papers/w24343" rel="noopener">Promotions and the Peter Principle</a>, <em>Quarterly Journal of Economics</em>, 134(4), 2085–2134 (the link is to the 2018 working paper)</li>
<li>Society for Industrial and Organizational Psychology, <a href="https://www.siop.org/tip-article/is-cognitive-ability-the-best-predictor-of-job-performance" rel="noopener">article discussing Sackett and others (2022)</a>, <em>Journal of Applied Psychology</em>, 107</li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/manager" rel="noopener">Employment standards: manager</a></li>
</ul>
""", ["Test for the manager's job. Skill in the old job is not enough.",
      "Set criteria and weights first, then ask every candidate the same questions.",
      "Offer strong technical people a respected path that does not require managing."],
 "Write five criteria with weights for your next manager. Score two people you know, and note the evidence behind each score.",
 "The best technician asks for the operations manager job. What is the fairest way to decide?",
 ["Score him on the same criteria as the other candidates", "Give it to him, because he has the most trade knowledge", "Refuse him, because technicians rarely become managers", "Let the crew vote, because they will have to follow him"], 0,
 "Use the same job-related criteria and questions for everyone. Neither his skill nor his background decides it alone."),

step("Run a management team", 7, """
<p>Once you have managers, they need a place to work as a team. Without one, each manager talks only with you, and you become the messenger.</p>
<h3>A light rhythm</h3>
<p>Business Basics for Owners describes a full meeting rhythm. For a first management team, start with four meetings:</p>
<table><thead><tr><th>Meeting</th><th>Who</th><th>Length</th><th>Purpose</th></tr></thead><tbody>
<tr><td>Weekly team meeting</td><td>Victor, Priya, Dale, Erin, Joanne</td><td>60 minutes</td><td>Numbers, issues, decisions</td></tr>
<tr><td>Weekly one-to-one</td><td>Victor and Priya; Victor and Joanne</td><td>30 minutes each</td><td>Coaching, problems, limits</td></tr>
<tr><td>Monthly review</td><td>The same team</td><td>2 hours</td><td>Financial results, cash, people, safety</td></tr>
<tr><td>Quarterly planning</td><td>The same team</td><td>Half a day</td><td>Three priorities for the next quarter</td></tr>
</tbody></table>
<h3>A one-page scorecard</h3>
<p>A <strong>scorecard</strong> is a short list of numbers that tells you each week whether the business is healthy. Five to eight are enough. Each has one owner and a goal.</p>
<table><thead><tr><th>Number (weekly)</th><th>Owner</th><th>Now</th><th>Goal</th></tr></thead><tbody>
<tr><td>Jobs started on the promised day</td><td>Priya</td><td>82%</td><td>92%</td></tr>
<tr><td>Repeat visits within 30 days</td><td>Dale</td><td>9%</td><td>6%</td></tr>
<tr><td>Quotes sent within 3 working days</td><td>Erin</td><td>55%</td><td>85%</td></tr>
<tr><td>Invoices sent within 2 working days</td><td>Joanne</td><td>60%</td><td>90%</td></tr>
<tr><td>Lowest bank balance in the 13-week forecast</td><td>Victor</td><td>CA$140,000</td><td>At least CA$100,000</td></tr>
<tr><td>Safety actions past their date</td><td>Priya</td><td>3</td><td>0</td></tr>
<tr><td>Questions sent to Victor that others could answer</td><td>Victor</td><td>29</td><td>10 or fewer</td></tr>
</tbody></table>
<p>The last number measures Victor, not the team.</p>
<h3>Sixty minutes that end in decisions</h3>
<ol><li><strong>Numbers (10 minutes):</strong> each owner says "on track" or "off track". No stories yet.</li>
<li><strong>Actions from last week (5 minutes):</strong> done or not done.</li>
<li><strong>Issues (40 minutes):</strong> take the most important first. State it, find the cause, decide, name one owner and a date.</li>
<li><strong>Close (5 minutes):</strong> read back the decisions, and agree what to tell the teams.</li></ol>
<h3>Speak last</h3>
<p>If the owner gives an opinion first, the discussion is often over. Ask, "Priya, what do you recommend?" and wait. When a decision belongs to someone in the room, say so: "That is inside your limit. What will you do?" When it is yours, listen, decide and explain why. In the fourth week, Victor says nothing for the first 20 minutes. The team solves a van shortage that he had planned to solve on Saturday.</p>
""", ["Start with a weekly team meeting, one-to-ones, a monthly review and a quarterly planning session.",
      "Keep five to eight weekly numbers, each with one owner and a goal.",
      "The owner speaks last and returns decisions to the people who own them."],
 "Write a scorecard with at most eight numbers and one owner for each. Run three weekly meetings with it before you change anything.",
 "In the weekly meeting, on-time jobs are \"off track\" again. What should happen next?",
 ["Discuss the cause under issues, then set an action", "Skip it, because everyone already knows the reason", "Have the owner announce the solution straight away", "Lower the goal so that the number is back on track"], 0,
 "The numbers show where to look. The issues part finds the cause and ends with one owner and a date."),

step("Coach managers, do not solve for them", 7, """
<p>A manager comes to your door: "We have a problem with the Tuesday installation." You know the answer. If you give it, you own the problem again.</p>
<h3>Who has the next move?</h3>
<p>Oncken and Wass used a picture that managers still remember: each problem is a monkey, and "leave it with me" moves it from your employee's back to yours. At the end of any talk, ask yourself, "Who has the next move?" Most of the time it should be the person who came in.</p>
<h3>Five questions for a one-to-one</h3>
<ol><li>What result do you want?</li>
<li>What is happening now, and how do you know?</li>
<li>What have you considered?</li>
<li>What do you recommend, and what could go wrong?</li>
<li>What will you do, by when, and what do you need from me?</li></ol>
<p>It feels slow. It takes ten minutes instead of one. But the same question is less likely to come back next month.</p>
<p>The course <a href="../challenge-page/frontline-supervisor-essentials">Frontline Supervisor Essentials</a> teaches supervisors to give feedback on daily work. Coaching a manager is a little different. You work on judgment: how she chose, whom she asked, and what she will watch.</p>
<h3>When to step in</h3>
<p>Coaching is not always right. Give a direct instruction when:</p>
<ul><li>someone could get hurt;</li>
<li>the law, a licence or a money control is about to be broken;</li>
<li>the damage could be serious and there is no time;</li>
<li>the person has never been shown how to do it. Teach first.</li></ul>
<p>Otherwise, let a small mistake happen if the cost is one that you agreed to accept. That is part of the price of training a manager.</p>
<h3>Does it help performance?</h3>
<p>A 2018 review combined 105 samples on <strong>empowering leadership</strong>, which includes sharing authority and encouraging people to decide for themselves. On average it was linked with better performance and creativity. Trust in the leader was part of the explanation. These are averages and links, not a promise. Sharing authority without support is just leaving people alone.</p>
<h3>Do not go around your manager</h3>
<p>When a technician calls Victor about the schedule, he says, "Priya decides that. Have you spoken with her?" He does not hint at his own opinion. If he thinks that she is wrong, he tells her in private. If someone reports a danger, harassment or a problem with their own manager, he listens and acts, because those talks must always reach him.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Oncken, W. and Wass, D. L. (1974, reprinted 1999), <a href="https://store.hbr.org/product/management-time-who-s-got-the-monkey/99609" rel="noopener">Management time: who's got the monkey?</a>, <em>Harvard Business Review</em></li>
<li>Lee, A., Willis, S. and Tian, A. W. (2018), <a href="https://ore.exeter.ac.uk/repository/handle/10871/29001" rel="noopener">Empowering leadership: a meta-analytic examination of incremental contribution, mediation, and moderation</a>, <em>Journal of Organizational Behavior</em></li>
</ul>
""", ["At the end of each talk, the person who owns the problem should have the next move.",
      "Ask what they recommend before you say what you think.",
      "Step in for danger, legal or control breaches, serious harm, or a skill never taught."],
 "In your next three conversations with a manager, ask \"What do you recommend?\" before giving any view. Note who had the next move at the end.",
 "A manager asks how to settle a clash between two jobs. She has the authority and the skill, and nobody is at risk. What is the best first reply?",
 ["\"What do you recommend, and why?\"", "\"Leave it with me until tomorrow\"", "\"Do the larger job first, of course\"", "\"That is your problem, not mine\""], 0,
 "The question keeps the problem with her and builds judgment. The last reply gives her no support."),

step("When it gets hard: struggling managers and family", 9, """
<p>At some point a manager will struggle, two managers will fight, or a family matter will enter the office. Waiting makes each of these worse.</p>
<h3>A manager who struggles</h3>
<p>Before you judge the person, check your side:</p>
<ul><li><strong>Clear?</strong> Were the results and limits in writing?</li>
<li><strong>Able?</strong> Has she been taught this part of the job?</li>
<li><strong>Equipped?</strong> Does she have the time, people and information?</li>
<li><strong>Backed?</strong> Did you overrule her or go around her?</li></ul>
<p>Then meet in private. Use facts from the scorecard, listen, and agree on two or three results, the help you will give, and dates to review them. If health, a disability, pregnancy, family duties or a leave may be part of the cause, stop and get HR or legal advice first. BC human rights and leave rules protect people, and you may have to adjust the work.</p>
<p>If it still does not work, a different role may suit the person better. But be careful. In BC, if an employer substantially changes someone's conditions on its own, for example with a pay cut or demotion, this may be treated as ending the job. The company may then owe notice or pay. Discuss the change, get advice, and get the person's agreement in writing first.</p>
<p>Dismissal has rules too. After three months of employment, BC law generally requires written notice or pay, unless there is just cause. Poor performance alone is rarely enough. To dismiss without notice or pay, the employer must show clear standards, reasonable time and help to improve, a warning that the job was at risk, and that the person still did not meet the standard. Contracts and court decisions can require more than the legal minimum. Speak with an employment lawyer or HR professional <strong>before</strong> you act.</p>
<h3>Conflict and trust</h3>
<p>Disagreement about work is healthy. Do not carry messages between two managers. Bring them together and ask, "What does the company need here?" If they cannot agree, decide, and explain why.</p>
<p>Bullying and harassment is a different matter. BC employers must take reasonable steps to prevent it. WorkSafeBC says that these include a policy, reporting and investigation procedures, training and a yearly review. The procedures must also say who receives a report when the owner or a supervisor is the person complained about.</p>
<h3>Family in the business</h3>
<p>Family members can bring commitment and trust. Problems start when the rules differ. Four rules help:</p>
<ol><li>Same job description, scorecard and pay method as anyone else in the role.</li>
<li>Where possible, a family member reports to someone outside the family. Erin reports to Priya.</li>
<li>Business is discussed at work, in the right meeting, not decided at dinner.</li>
<li>Talk about future ownership early and separately. Do not promise a job or shares in passing.</li></ol>
<p>Erin sends a quote below the target margin and says, "Dad is fine with it." Priya sends it back: "Below target goes to Victor in writing, from anyone." Victor supports her, in front of Erin.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/termination/quit-fired" rel="noopener">Quitting or getting fired</a></li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-8-section-66" rel="noopener">Employment Standards Act, section 66, guidelines on altered conditions</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-policies/policies-for-the-workers-compensation-act" rel="noopener">Policies for the Workers Compensation Act</a>, item P2-21-2</li>
<li>Government of British Columbia, <a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/00_96210_01" rel="noopener">Human Rights Code</a>, section 13 (employment)</li>
</ul>
""", ["Check whether the manager was clear, able, equipped and backed before you judge.",
      "Get HR or legal advice before a demotion, pay cut or dismissal.",
      "Family members follow the same role, limits, pay method and scorecard as others."],
 "Choose one hard conversation you have delayed. Answer the four checks, write your first sentence using only facts, and set a date this week.",
 "A new manager misses two goals. The owner had reversed three of her decisions in front of the team. What should come first?",
 ["Stop overruling her, and reset the goals together", "Give her a written warning about the missed goals", "Move her back to her old job with her old pay", "Ask her team whether she should remain in the role"], 0,
 "She was not backed, so fix that cause first. A demotion or pay cut also carries legal risk and needs advice."),
]

M4 = [
step("Let go without losing control", 7, """
<p>Some owners hold on because they fear surprises. Others let go completely and find the problem at year end. There is a middle way: fewer approvals, and better information.</p>
<h3>Three layers of control</h3>
<ol><li><strong>Reports:</strong> the weekly scorecard and the monthly financial review. They tell you whether results are normal.</li>
<li><strong>Exceptions:</strong> events that must reach you quickly, agreed in advance. An <strong>exception</strong> is something outside the normal range.</li>
<li><strong>Audits:</strong> small planned checks of real work, to see whether the reports are true.</li></ol>
<p>You need all three. Reports without audits can be wrong. Audits without reports find problems too late.</p>
<h3>Write the exception list</h3>
<table><thead><tr><th>Exception</th><th>How soon Victor hears</th></tr></thead><tbody>
<tr><td>Serious injury, fire, or major refrigerant release</td><td>At once, after emergency help. The person in charge also notifies WorkSafeBC immediately and protects the scene</td></tr>
<tr><td>A report of danger, bullying or harassment</td><td>Same day, in private. The person in charge acts on danger at once</td></tr>
<tr><td>Wages, payroll deductions or GST not paid on time</td><td>Same day</td></tr>
<tr><td>Suspected fraud, or a payment outside the rules</td><td>At once</td></tr>
<tr><td>Cash forecast falls below CA$100,000</td><td>Same day</td></tr>
<tr><td>A top-ten customer threatens to leave</td><td>Same day</td></tr>
<tr><td>A scorecard number is off track three weeks in a row</td><td>In the next weekly meeting, with a plan</td></tr>
</tbody></table>
<p>Routine matters wait for the normal meeting. The person in charge never waits for Victor before meeting a legal duty. BC employers must report a serious injury or death, and some fires and hazardous releases, to WorkSafeBC immediately. If you also want to hear about "anything unusual", you will soon hear about everything.</p>
<h3>Audit a little, on a schedule</h3>
<p>Each month Victor spends about two hours on these checks:</p>
<ul><li>Five finished jobs chosen at random: photos, job notes, parts, invoice.</li>
<li>The log of supplier bank changes: each one needs a call record and a second name.</li>
<li>Three purchases near a limit: were any split?</li>
<li>The bank reconciliation that Joanne prepared, checked against the statement.</li>
<li>Proof that wages, payroll deductions and GST were paid on time, checked against the CRA account and not only a report.</li></ul>
<p>Tell people that the checks exist and why. They protect honest employees from suspicion, and they apply to the owner's own spending too.</p>
<h3>React well, or the reports will lie</h3>
<p>If the first bad number brings anger, the next one will arrive late. Thank the person, ask what they need, and agree on the next step. When a report is wrong, fix the method first. Hiding a problem on purpose is a different matter, and needs a serious talk.</p>
<p>If you find that you are asking for daily updates, look for the real worry. Usually one limit, one number or one skill is missing. Fix that, and the updates can stop.</p>
""", ["Control comes from reports, agreed exceptions and small audits, not from approving everything.",
      "Write down which events must reach you, and how soon.",
      "How you react to bad news decides whether you will hear it next time."],
 "Write an exception list with no more than eight lines. Then put one two-hour audit in your calendar for each of the next three months.",
 "All weekly reports look perfect, but customers complain about poor work. Which layer is missing or weak?",
 ["Audits of real finished jobs", "More approvals by the owner", "Longer weekly team meetings", "A larger number of reports"], 0,
 "Reports can be wrong or incomplete. A small check of real jobs shows whether they are true."),

step("The two-week absence test", 8, """
<p>Could your company run for two weeks without you? Many owners say yes, "if I keep my phone on". That is not the test.</p>
<h3>Find the one-person risks</h3>
<p><strong>Key-person risk</strong> is the harm that would follow if one person were suddenly gone. The owner is usually the largest risk, but rarely the only one. Ask, "What do we have only one of?"</p>
<table><thead><tr><th>Only one person has…</th><th>At Harbourfrost</th><th>Fix</th></tr></thead><tbody>
<tr><td>Bank authority</td><td>Victor, for every payment</td><td>A backup releaser with a personal login, set up and tested before he leaves</td></tr>
<tr><td>Named roles on a licence</td><td>Victor is both the refrigeration mechanic and the quality control manager</td><td>Ask Technical Safety BC what each change requires, before you change anything; see if Dale could qualify</td></tr>
<tr><td>Special skill</td><td>Dale, for rack systems</td><td>Train a second technician</td></tr>
<tr><td>Customer relationship</td><td>Victor, for the largest grocer</td><td>Introduce Priya at the next visit</td></tr>
<tr><td>Passwords and files</td><td>Joanne</td><td>Company password manager with emergency access, but never for bank logins: each person has their own</td></tr>
</tbody></table>
<h3>Build up to two weeks</h3>
<ol><li><strong>One day</strong> without calls. Write down what broke.</li>
<li><strong>One week</strong>, with one agreed emergency contact.</li>
<li><strong>Two weeks</strong>, with the same rule. Then review it together.</li></ol>
<p>Leave one page behind: who decides what, temporary limits with an end date, the emergency list, and professional contacts. Problems that appear are not failures. They are the list of what to fix.</p>
<h3>Keep the money controls when you are away</h3>
<p>Absence is when controls slip, and criminals like it when the boss is travelling. For any absence, starting with the one-week test, the bank sets Erin up as a temporary second releaser. The rules are written down:</p>
<ul><li>Joanne still prepares payments and never releases them.</li>
<li>Priya releases payments up to CA$10,000, but not for anything she ordered or approved, or any supplier whose details she approved. Erin releases those, up to the same amount.</li>
<li>Erin does not release anything that she ordered or approved herself. Priya releases it.</li>
<li>Above CA$10,000, both must release. This covers the total to one supplier within any seven days, and any payroll or tax payment. If one of them ordered or approved it, the other one is the independent check. The bank's daily total for each user stays in place.</li>
<li>A named backup releaser, never Joanne, steps in if Priya or Erin is ill, or if both were involved in a purchase.</li>
<li>A message "from Victor" asking for a payment gets a call back to his own number, every time. If he does not answer, nothing is paid.</li>
<li>Decisions that only Victor may make wait for him, or go to the agreed emergency contact with a written limit.</li></ul>
<p>Erin reports to Priya, so Victor tells both of them in writing that Erin must refuse any payment without an invoice, an order, proof of receipt and, for changed bank details, a call record. She may call him directly, and nobody may hold a refusal against her. Payroll and tax payments due while he is away are prepared and tested before he leaves. He reviews every release when he returns, and the bank then removes Erin's access.</p>
<h3>Prepare for longer absences too</h3>
<p>Illness gives no notice. Ask your lawyer who could legally act for you. A power of attorney over your own affairs may not let someone act as a director, so ask about both. Ask your insurance broker about key-person coverage.</p>
<p>The scenario lab after this lesson lets you guide Victor through twelve weeks of handing over.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Technical Safety BC, <a href="https://technicalsafetybc.ca/boilers-pressure-vessels-and-refrigeration-contractor-licenses" rel="noopener">Boilers, pressure vessels and refrigeration contractor licences</a></li>
</ul>
""", ["List everything that only one person can do, sign or open, and fix the most serious first.",
      "Build up from one day to one week to two weeks, and learn from what breaks.",
      "Set temporary limits and a second releaser before you leave. Never relax money controls."],
 "Book one day this month with no calls. Beforehand, list your one-person risks and name a backup for each.",
 "The owner is away. A CA$3,000 part that Priya ordered has arrived, and the supplier wants payment today. Under Harbourfrost's temporary rules, who releases it?",
 ["Erin, as the temporary second releaser", "Priya, because it is under CA$10,000", "Joanne, because Victor cannot be reached", "Nobody, until Victor is back in the office"], 0,
 "Priya ordered it, so she may not release it. Erin was set up for exactly this case, and Joanne only prepares payments."),

step("Common mistakes and early succession planning", 8, """
<p>Most handovers that fail do so in familiar ways. And the work you are doing now also prepares the business for the day you leave it.</p>
<h3>Seven common mistakes</h3>
<table><thead><tr><th>Mistake</th><th>Do this instead</th></tr></thead><tbody>
<tr><td>Dumping: handing over a task with no result, limit or support</td><td>Use the five-point handover</td></tr>
<tr><td>Taking it back after the first error</td><td>Ask what we learned, then adjust the limit or training</td></tr>
<tr><td>Delegating tasks but not decisions</td><td>State the level, from 1 to 5</td></tr>
<tr><td>Overruling a manager in front of others</td><td>Talk in private; let her announce any change</td></tr>
<tr><td>Handing over everything in one week</td><td>One area at a time, about a month apart</td></tr>
<tr><td>Filling freed time with old work</td><td>Book owner work before the time is free</td></tr>
<tr><td>Weakening controls "because I trust them"</td><td>Keep limits, separate duties and audits for all</td></tr>
</tbody></table>
<h3>Succession starts years before the exit</h3>
<p><strong>Succession planning</strong> means preparing who will lead and who will own the business after you. These are two different questions. In a 2026 survey of 1,731 small business owners, the Canadian Federation of Independent Business found that 63% planned to leave their business within ten years. Only 6% had a formal written plan. Half had no plan at all. The survey noted that owners preparing to leave may have been more likely to answer.</p>
<p>The usual routes are a family member, your managers or employees, an outside buyer, or an orderly closing. In every route except the last, a business that runs without you is easier to pass on. In the same survey, 31% named dependence on the owner as an obstacle.</p>
<h3>Family is an option, not a default</h3>
<p>A study of Danish companies from 1994 to 2002 compared new chief executives from the family with those who were not related to it. The authors estimated that choosing a family member lowered operating profitability by at least four percentage points. Simple comparisons in the same paper gave smaller gaps, and the effect was larger in bigger and faster-growing firms. It does not judge your daughter or son. It does suggest a fair test: outside experience, clear results, and the same standards as any other candidate. Victor and Erin agree that she will spend two years earning results in two roles before either of them decides anything.</p>
<h3>Who to ask, and what about</h3>
<ul><li><strong>Accountant (CPA) or tax adviser:</strong> value, tax and timing. Ask early, because some options may take years to prepare.</li>
<li><strong>Lawyer:</strong> shareholder agreement, wills, power of attorney, sale terms, employment duties.</li>
<li><strong>Business valuator:</strong> an independent opinion of value.</li>
<li><strong>Insurance broker and lender:</strong> key-person coverage and financing.</li></ul>
<p>This lesson gives no tax or legal advice. Your first step is only a conversation and one page of wishes.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Canadian Federation of Independent Business (October 2026), <a href="https://www.cfib-fcei.ca/hubfs/research/reports/2026/succession/2026-10-20-Succession-2026-EN_final.pdf" rel="noopener">Succession report</a> (survey May 21 to June 11, 2026)</li>
<li>Bennedsen, M., Nielsen, K. M., Pérez-González, F. and Wolfenzon, D. (2007), <a href="https://nber.org/papers/w12356" rel="noopener">Inside the family firm: the role of families in succession decisions and performance</a>, <em>Quarterly Journal of Economics</em>, 122(2), 647–691</li>
</ul>
""", ["Hand over one area at a time, and do not take it back after the first error.",
      "Who will lead and who will own are two separate succession questions.",
      "A business that runs without you is easier to pass on. Ask your accountant and lawyer early."],
 "Mark the two mistakes in the table that are most like you. Then write one page: when you might step back, which routes you would consider, and who you will ask first.",
 "After a new manager's first costly error, what should the owner usually do?",
 ["Review it with her, then adjust the training or limit", "Take the decisions back until she has more experience", "Say nothing, so that her confidence is not damaged", "Correct it in front of the team so that all can learn"], 0,
 "Learning from the error and adjusting one thing keeps the handover alive. Silence teaches nothing, and public correction weakens her."),

step("Your one-page 90-day leadership plan", 8, """
<p>This page brings the course together. Fill it in with real names, numbers and dates, then share it with your managers. A plan that nobody else has seen is easy to forget.</p>
<h3>Three phases</h3>
<ul><li><strong>Days 1 to 30, see and sort:</strong> time audit, four labels, approval table, accountability chart.</li>
<li><strong>Days 31 to 60, hand over:</strong> first area handed over, scorecard, weekly meeting, one-to-ones.</li>
<li><strong>Days 61 to 90, step back:</strong> second area handed over, first audits, one week away, review.</li></ul>
<h3>Fill in your plan</h3>
<p>Copy the table. The middle column shows Victor's entries at Harbourfrost Refrigeration, the fictional company in this course.</p>
<table><thead><tr><th>Item</th><th>Victor's example</th><th>My entry (write here)</th></tr></thead><tbody>
<tr><td>My hours now, and hours on owner work</td><td>58 a week, 8 on owner work</td><td></td></tr>
<tr><td>Goal for day 90</td><td>About 49 a week, 14 on owner work; full target (45 and 20) by month 5</td><td></td></tr>
<tr><td>Stop and automate</td><td>Unread report; reminders and draft invoices (5 hours)</td><td></td></tr>
<tr><td>First handover: task, person, level, date</td><td>Schedule to Priya, level 4, day 31; level 5 by day 60</td><td></td></tr>
<tr><td>Second handover</td><td>Purchases up to CA$5,000 to Priya, day 61</td><td></td></tr>
<tr><td>Approval table agreed and shared</td><td>Day 20; bank limits set by day 30</td><td></td></tr>
<tr><td>One owner for each result</td><td>Chart shared on day 25</td><td></td></tr>
<tr><td>Scorecard and weekly meeting</td><td>Seven numbers; Tuesdays at 08:00 from day 31</td><td></td></tr>
<tr><td>What I will do with the freed time</td><td>Visit ten key customers; sell maintenance contracts</td><td></td></tr>
<tr><td>Absence test</td><td>One day on day 45; one week from day 80</td><td></td></tr>
<tr><td>Largest one-person risk, and fix</td><td>Bank authority: backup releaser by day 40</td><td></td></tr>
<tr><td>Advice I need</td><td>Accountant, employment lawyer, insurance broker</td><td></td></tr>
<tr><td>Reviews</td><td>Days 30, 60 and 90, with Priya and Joanne</td><td></td></tr>
</tbody></table>
<h3>Review it honestly</h3>
<p>On day 90, repeat the time audit for one week and compare. Ask your managers three questions: "Which decisions do I still take from you? Where do you need more support? What should I stop doing?" Then plan the two-week absence.</p>
<h3>Where to go next</h3>
<ul><li><strong>Business Basics for Owners: Cash, Costs, Strategy and Sales</strong>: to read your numbers, forecast cash and set priorities.</li>
<li><strong>Business Strategy and Annual Planning for SMEs</strong>: to use your freed time on direction and a yearly plan.</li>
<li><strong>Frontline Supervisor Essentials</strong>: for your new supervisors and lead hands.</li>
<li><strong>Change Management Foundations</strong>: to lead people through a new structure.</li>
<li><strong>Payment Fraud and Business Email Compromise for SMEs</strong>: to set up money controls before you step back.</li></ul>
<p>For practice, the free <a href="../exams/project-agile/Leadership_Scenario_Exam_150.html">Leadership Scenario Exam</a> offers 25 to 120 random questions on workplace cases, from a bank of 150.</p>
""", ["One page with names, numbers and dates turns intention into a plan.",
      "See and sort first, hand over next, then step back and test.",
      "Repeat the time audit at day 90, and ask your managers what you still hold too tightly."],
 "Fill in the last column today, even with rough answers. Then book the day 30, 60 and 90 reviews with the people named in it.",
 "Which entry is strongest in a 90-day leadership plan?",
 ["Schedule to Priya at level 4 from day 31", "Delegate a lot more to the team this year", "Trust people more, and worry a little less", "Improve the leadership culture by day 90"], 0,
 "It names the task, person, level and date, so everyone can see whether it happened."),
]

SCEN = dict(
 start="announce",
 curve_title="Projected results without the owner's daily decisions", curve_from_start=True, curve_start="start",
 curve_you="Your handover", curve_ref="A well-led handover", outcome_label="Outcome · 12 weeks after the handover starts",
 meters=[dict(key="adoption", label="Handover strength", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=45)],
 nodes={
  "announce": dict(week="Week 1", title="Telling the team",
   text="Priya starts as operations manager today. She now decides the schedule, and she may give customer credits up to CA$2,000. Purchasing will follow later. Victor asks how to tell the 30 people at Harbourfrost.",
   choices=[
    dict(label="Let Priya tell people herself as questions come up, so that she builds her own authority.", next="bypass", fx=dict(adoption=-7, trust=-6),
         why="Her authority comes from Victor, so he must be the one to announce it. Now each technician hears a different version."),
    dict(label="Send everyone the new organization chart by email, with a short note of congratulations.", next="bypass", fx=dict(adoption=-3, trust=-2),
         why="It is friendly, but a chart does not say who decides what. People will test it by calling Victor."),
    dict(label="Tell Dale and Erin first, then the whole team: what Priya decides, her limits, and what still comes to Victor.", next="bypass", fx=dict(adoption=9, trust=9),
         why="The people most affected hear it first. Everyone then hears the same decision rights from the owner."),
   ]),
  "bypass": dict(week="Week 3", title="The phone still rings",
   text="A senior technician calls Victor: \"Priya moved my Thursday job. That makes no sense. Can you put it back?\" Victor privately agrees with the technician. Nobody's safety is affected.",
   choices=[
    dict(label="Say, \"Priya decides the schedule. Please talk with her,\" then ask Priya later how she chose.", next="mistake", fx=dict(adoption=10, trust=8),
         why="The decision stays with its owner, and Victor learns her reasons in private. She had moved the job for a grocer with failing coolers."),
    dict(label="Put the job back, and let Priya know so that she is not surprised.", next="mistake", fx=dict(adoption=-10, trust=-8),
         why="By noon every technician knows that Victor will overrule her. The old bottleneck is back."),
    dict(label="Tell the technician that you agree with him, but that it is Priya's decision now.", next="mistake", fx=dict(adoption=-4, trust=-6),
         why="The schedule stands, but her standing does not. Disagreement belongs in private, with her."),
   ]),
  "mistake": dict(week="Week 5", title="A real mistake",
   text="Priya books two installations for the same crew. A restaurant opens a day late, and she gives a CA$1,800 credit, which is inside her CA$2,000 limit. Victor is angry. He would have seen the clash.",
   choices=[
    dict(label="Take the schedule back for a month, until things are calmer and she has learned more.", next="payment", fx=dict(adoption=-11, trust=-9),
         why="One affordable mistake ends the handover. She learns that authority disappears after an error."),
    dict(label="Meet her in private, ask what happened, and agree on one change: a crew check before any installation is confirmed.", next="payment", fx=dict(adoption=10, trust=9),
         why="The credit was within her limit and the cost was one the company had agreed to accept. A single check fixes the cause."),
    dict(label="Say that mistakes happen, and leave it there, so that she keeps her confidence.", next="payment", fx=dict(adoption=-3, trust=2),
         why="It is kind, but the cause remains. The same clash can happen next month."),
   ]),
  "payment": dict(week="Week 8", title="An urgent payment",
   text="Victor is on a plane. A regular supplier emails new bank details and wants CA$8,200 today, or a delivery stops. Erin is set up as the second releaser. Joanne asks what to do.",
   choices=[
    dict(label="Let Priya pay it now. It is under CA$10,000, and she is the manager in charge.", next="absence", fx=dict(adoption=-10, trust=-5),
         why="Changed details with an urgent deadline are a common fraud pattern. A limit never replaces the call-back."),
    dict(label="Freeze every supplier payment until Victor lands and can decide for himself.", next="absence", fx=dict(adoption=-5, trust=-4),
         why="No money is lost, but regular suppliers go unpaid, and the company still cannot act without the owner."),
    dict(label="Joanne calls the supplier on the number already on file. Pay only if the change is confirmed, Priya approves it and Erin releases.", next="absence", fx=dict(adoption=9, trust=7),
         why="The rule works without Victor. The supplier says that it sent no such email, so the details stay the same and nothing goes to the new account. Joanne keeps the email and reports it to the bank, and Victor hears about it."),
   ]),
  "absence": dict(week="Week 11", title="A week away",
   text="Victor plans a week off as an absence test. On-time jobs have risen, but repeat visits have been off track for two weeks. He feels nervous.",
   choices=[
    dict(label="Go, with written limits, one emergency contact, and a review with the team when he returns.", next=None, fx=dict(adoption=9, trust=8),
         why="Two weeks off track is a matter for the weekly meeting, not an emergency. The test will show what still depends on him."),
    dict(label="Go, but ask Priya for a call every evening so that he can guide her.", next=None, fx=dict(adoption=-4, trust=-4),
         why="With a daily call, this is remote control, not an absence. Neither of them learns what is missing."),
    dict(label="Cancel the week, and go when every number on the scorecard is on track.", next=None, fx=dict(adoption=-7, trust=-5),
         why="Some number will always be off track. Waiting for perfection means that the test never happens."),
   ]),
 },
 endings=[
  dict(min=70, title="The company runs without him", text="Priya decides, Dale works on repeat visits, and the controls hold while Victor is away. He comes back to a short list of fixes and spends his time with key customers."),
  dict(min=45, title="Half handed over", text="Many decisions have moved, but people still go to Victor when they dislike an answer. Find the choices that sent work or doubt back to him, and try again."),
  dict(min=0, title="Back to the bottleneck", text="Harbourfrost pays for a manager, and Victor still makes the decisions. Priya is unsure of her role. Restart, and protect her decisions as well as the money controls."),
 ],
 note="A teaching simulation. The effects are illustrative and chosen to show common patterns. They are not measured values. The timeline is separate from the sample plan in lesson 16.",
)

course = dict(
 id="from-owner-operator-to-leader",
 title="From Owner-Operator to Leader",
 tagline="Stop being the bottleneck: hand over decisions with clear limits, build managers and keep control as you step back.",
 summary=("Learn to hand over decisions, choose and coach your first managers, and keep control of money and risk as you step back from daily work. "
          "This practical course is for owners, founders and first-time general managers of small and mid-sized businesses. You will audit your time, set decision rights and "
          "spending limits, test whether a manager pays for itself, run a management team with a small scorecard, and prepare for a two-week absence. "
          "A fictional Vancouver refrigeration company with 30 people runs through every module. You finish with a one-page 90-day plan. "
          "The course is general education, not legal, tax, financial or HR advice."),
 audience=["Owners and founders whose teams wait for their decisions",
           "Family members preparing to take over a business",
           "First-time general managers and operations managers",
           "Partners who want the business to run without daily firefighting"],
 outcomes=["Audit your time and decide what to keep, delegate, automate or stop",
           "Hand over tasks with a clear result, level of authority, limits and checks",
           "Set decision rights and spending limits that keep money controls separate",
           "Calculate whether a manager pays for itself, and what the break-even depends on",
           "Choose, coach and support managers with a simple meeting rhythm and scorecard",
           "Test the business with an absence, and write a 90-day leadership plan"],
 modules=[
  dict(title="From Doing to Leading", summary="Why the owner becomes the bottleneck, where the time goes, and what the owner's job really is.", steps=M1),
  dict(title="Delegate with Method and Numbers", summary="Levels of delegation, spending limits, one owner per result, and the cost and value of a manager.", steps=M2),
  dict(title="Build the Management Team", summary="Choosing managers, running the team, coaching, and handling struggles, conflict and family.", steps=M3),
  dict(title="Step Back and Stay in Control", summary="Reports, exceptions and audits, the absence test, early succession planning and your 90-day plan.", steps=M4),
 ],
 labs=[
  dict(id="ol-sort-tasks", type="classify", title="Keep, delegate, automate or stop?", after_step=4,
       intro="Nine tasks from Victor's week at Harbourfrost Refrigeration, the course's fictional case company. Choose the best label for each one, then check your answers.",
       config=dict(categories=["Keep", "Delegate", "Automate", "Stop"], items=[
        dict(text="Deciding whether the company should enter a new market, such as hospital cold rooms", answer=0, why="This is direction. Others can bring facts and advice, but the choice belongs to the owner."),
        dict(text="Approving each parts order under CA$500 for jobs that are already approved", answer=1, why="A clear limit lets technicians decide. The owner sees totals in the reports."),
        dict(text="Sending each customer the same reminder message the day before a visit", answer=2, why="It is repeated, rule-based and uses information already in the schedule. Someone still checks failed messages."),
        dict(text="Preparing a weekly report that nobody has opened for six months and nobody requires", answer=3, why="No customer, law or decision needs it. Stop it before you think of handing it over."),
        dict(text="Choosing and coaching the operations manager", answer=0, why="Choosing the people who lead each area is one of the owner's four areas."),
        dict(text="Deciding which technician goes to which routine job tomorrow", answer=1, why="It needs daily judgment, but not the owner's. A coordinator or operations manager can own it."),
        dict(text="Copying finished job details from one system into draft invoices, by hand", answer=2, why="Copying data between systems is rule-based work. A person should still review the draft invoices."),
        dict(text="Joining a supplier's monthly sales call that has not led to a decision in two years", answer=3, why="It uses time and changes nothing. Ask for an email if something important changes."),
        dict(text="Setting the lowest bank balance that the company should never plan to go below", answer=0, why="This sets how much risk the company accepts. The bookkeeper can prepare the forecast, but the owner sets the safe level."),
       ])),
  dict(id="ol-time-value", type="calc", title="Owner time and manager value calculator", after_step=8,
       intro="Test whether handing work to a manager or helper pays for itself. The starting numbers are Harbourfrost's: Priya is promoted and a dispatcher is hired. Replace them with your own.",
       config=dict(calc="owner_time_value", note="Value builds up evenly from zero during the ramp-up months, while costs start at once. The payback month counts value, not cash. Cash comes back later. The result is a rough estimate. It leaves out tax, the cost of a bad hire, better service, lower risk and the value of rest. Use your own best estimate for the value of an hour, try a lower one too, and review the plan with your accountant. All amounts are in Canadian dollars.")),
  dict(id="ol-handover-sim", type="scenario", title="Hand over operations to Priya", after_step=14,
       intro="You advise Victor, the owner of Harbourfrost Refrigeration, a fictional Vancouver company, as he hands daily operations to a new manager. Make five decisions over about 12 weeks, and watch handover strength and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="cycle", title="How the bottleneck feeds itself", caption="Click each stage. Break the loop at any point, for example by setting a clear limit.",
       config=dict(center="Owner", stages=[
        dict(label="Ask", text="An employee is unsure and asks the owner."),
        dict(label="Answer", text="The owner gives a quick answer, because it is faster than explaining."),
        dict(label="Learn", text="The employee learns that asking is safer than deciding."),
        dict(label="Pile up", text="More questions arrive, and work waits for the owner."),
        dict(label="No time", text="The owner has no time to teach anyone or to set limits.")])),
  dict(step=2, type="bars", title="Victor's average week: 58 hours", caption="Compare the bars. The highlighted bar is the work that only the owner can do.",
       config=dict(unit="hours", total=False, items=[dict(label="Approvals", value=14), dict(label="Daily problems", value=13), dict(label="Customers", value=8), dict(label="Paperwork", value=8), dict(label="Sites and repairs", value=7), dict(label="Owner work", value=8, highlight=True)],
                   note="Owner work is 8 of 58 hours, or 14%. The company is fictional.")),
  dict(step=5, type="flow", title="Five levels of delegation", caption="Click each level. Authority grows from left to right. Anyone may stop unsafe work at every level.",
       config=dict(steps=[dict(label="Find out", text="\"Bring me the facts. I will decide.\""),
                          dict(label="Recommend", text="\"Bring options and your choice. I will decide.\""),
                          dict(label="Check first", text="\"Decide, and tell me before you act.\""),
                          dict(label="Act and tell", text="\"Decide and act. Tell me the same day.\""),
                          dict(label="Own it", text="\"Decide and act. I will see it in the weekly numbers.\"")])),
  dict(step=9, type="compare", kicker="Two jobs", title="Excellent technician and effective manager", caption="Switch between the two. Both jobs are valuable, and they need different strengths.",
       config=dict(neutral=True, left=dict(title="Excellent technician", points=["Solves the hardest problem personally", "Is judged on own work and quality", "Knows the equipment in depth", "Wants quiet time to focus"]),
                   right=dict(title="Effective manager", points=["Helps others solve problems", "Is judged on the team's results", "Knows people, plans and numbers", "Accepts interruptions and hard talks"]))),
  dict(step=13, type="stack", title="Three layers of control", caption="Click each layer, from the bottom up. Together they replace most approvals.",
       config=dict(top_label="Owner informed, not in the way", layers=[
        dict(label="Reports", text="The weekly scorecard and the monthly financial review show whether results are normal."),
        dict(label="Exceptions", text="A short list of events that must reach the owner quickly, such as suspected fraud or cash below the safe level."),
        dict(label="Audits", text="Small planned checks of real work: five random jobs, the bank-change log and purchases near a limit.")])),
  dict(step=16, type="timeline", title="Your first 90 days", caption="Click each phase to see its main steps.",
       config=dict(phases=[dict(label="Days 1–30", title="See and sort", items=["Audit your time", "Label each task", "Agree limits and owners"]),
                           dict(label="Days 31–60", title="Hand over", items=["Hand over the first area", "Start scorecard and meeting", "Take one day away"]),
                           dict(label="Days 61–90", title="Step back", items=["Hand over the second area", "Run the first audits", "Take one week away, then review"])])),
 ],
 exam=[
  E("In a growing company, what usually makes the owner a bottleneck?", ["Routine decisions all wait for one person", "The company has too many skilled employees", "Customers prefer to deal with large firms", "Managers have too much authority to decide"], 0, "The calendar of the person who must approve everything sets the speed of the company."),
  E("An owner works 60 hours a week. A time audit shows 9 hours on direction, people, cash and risk. What share is that?", ["15%", "9%", "18%", "51%"], 0, "9 ÷ 60 = 0.15, or 15%."),
  E("Why should evenings and weekends be part of a time audit?", ["Leaving them out hides part of the load", "BC law requires owners to record them", "They are always the most productive hours", "They should be paid to the owner as overtime"], 0, "The audit must show the real week, including the work pushed into evenings."),
  E("Which of these tasks belongs with the owner?", ["Setting the lowest level of cash the company accepts", "Choosing the technician for each routine repair visit", "Entering supplier invoices in the accounting software", "Sending appointment reminders to customers every day"], 0, "The safe level of cash is a decision about risk. The other tasks can be delegated or automated."),
  E("In what order should you question a repeated task?", ["Stop, automate, delegate, keep", "Delegate, keep, automate, stop", "Keep, delegate, stop, automate", "Automate, keep, stop, delegate"], 0, "Ask first whether the task is needed at all. Do not automate or delegate waste."),
  E("Victor tells Erin: \"Compare three software packages and tell me which one you would buy. I will decide.\" Which level of delegation is this?", ["Level 2, recommend", "Level 3, check first", "Level 4, act and tell", "Level 1, find out"], 0, "She brings options and a choice, and he decides. At level 1 she would bring only facts."),
  E("What does \"playback\" mean in a handover?", ["The person repeats the agreement in their own words", "The owner records the meeting and shares the file", "The team reviews last month's results as a group", "The task is returned to the owner after one week"], 0, "Playback shows whether both people understood the same result, level and limits."),
  E("A buyer with a CA$5,000 limit needs parts that cost CA$7,400. She places two orders of CA$3,700. What is the right view?", ["It breaks the limit, so it needs approval as one purchase", "It is acceptable, because each order is within her limit", "It is acceptable if both orders are for the same job", "It breaks the limit only if the supplier is a new one"], 0, "The limit applies to the whole purchase. Splitting is a way around the control."),
  E("Which pair of tasks should never be in the hands of one person?", ["Changing a supplier's bank details and releasing the payment", "Planning the weekly schedule and approving routine overtime", "Preparing a customer's quote and calling to follow it up", "Leading the safety talk and ordering first aid supplies"], 0, "One person who can do both could send money to a false account alone."),
  E("The accountability chart shows \"Operations: Priya and Victor.\" Technicians choose the answer they prefer. What is the best fix?", ["Name one owner and match the decision rights to it", "Ask technicians to always send questions to both", "Hold a second weekly meeting about the schedule", "Add a third person to settle any disagreements"], 0, "One result needs one owner. The approval table should give that person the matching decisions."),
  E("A helper costs CA$60,000 a year. The owner frees 15 hours a week for 48 weeks, and values the time at CA$125 an hour. What share must be used well to break even in a full year?", ["About 67%", "About 50%", "About 80%", "About 33%"], 0, "15 × 125 × 48 = CA$90,000 at 100%. Then 60,000 ÷ 90,000 = 0.67."),
  E("A new manager is in place, but the owner still answers dispatch questions all day. What happens to the business case?", ["The company pays the cost and gains little value", "The value doubles, because two people are deciding", "The ramp-up ends sooner, because the owner helps", "Nothing changes, because the salary is the same"], 0, "The value comes from how the owner uses the freed time. If no time is freed, only the cost remains."),
  E("What did the study of sales workers in lesson 9 suggest about promotions?", ["Top sellers do not always make the best managers", "Firms should never promote anyone from inside", "Top sellers always refuse a management position", "Managers need no experience of working in teams"], 0, "Stronger past sales were linked with weaker team results after promotion, so test for the manager's job."),
  E("Two candidates have weighted scores of 3.65 and 3.45 out of 5. What is the best reading?", ["They are close, so look at the evidence again", "The first is clearly better, so stop the process", "The scores show that both of them should be hired", "The method failed, because the scores are not equal"], 0, "Scores organize judgment. They are not precise enough for a gap of 0.2 to settle the choice."),
  E("A company calls a new team lead \"manager\" and stops paying overtime. She only assigns tasks and has little real authority. What is the main problem in BC?", ["Duties, not the title, decide who is a manager", "Nobody may be promoted without a new contract", "All managers in BC must be paid for overtime", "Overtime ends only when a salary is above a set level"], 0, "Employment standards look at the actual duties. Get advice from an employment lawyer or HR professional."),
  E("In a management meeting, why should the owner usually speak last?", ["Others then share their own views and judgment", "It makes the meeting shorter for the managers", "The owner is not responsible for the decisions", "Meeting rules require the most senior to wait"], 0, "Once the owner gives an opinion, many people stop offering theirs."),
  E("A manager tells the owner that a technician is about to work on a live electrical panel without the right procedure. What should the owner do?", ["Make sure the work is stopped at once", "Ask which options she has considered", "Raise it at the next weekly meeting", "Wait to see how the manager handles it"], 0, "Anyone may stop unsafe work, and nobody should wait for the owner. Coaching can come afterwards."),
  E("Which event belongs on an exception list that reaches the owner at once?", ["A payment was released outside the rules", "A routine visit was moved to the next day", "A coordinator gave a credit of CA$100", "A technician bought a part for CA$300"], 0, "A possible fraud or broken money control cannot wait. The others are normal decisions within limits."),
  E("An owner goes away for two weeks, but approves every purchase by phone. What does this absence test show?", ["The business still depends on the owner's approval", "The managers are ready for the owner to retire", "The approval table is working as it was planned", "The company has no remaining key-person risks"], 0, "If the owner still decides from a distance, the test has not tested independence."),
  E("An owner wants to retire in about six years, and hopes that a daughter will take over. What is a sensible first step now?", ["Agree on a fair test of her role, and ask advisers early", "Promise her the shares, and settle the details at retirement", "Keep the plan secret until the last year to avoid conflict", "Give her the top job now, so that she can learn by doing"], 0, "Leadership and ownership are separate questions. Clear results, the same standards and early advice from an accountant and a lawyer help with both."),
 ],
)

# Deep version: second layer of each core lesson, practice problems, capstone case, question bank and workbook.
for _n, _s in enumerate([s for m in course["modules"] for s in m["steps"]], 1):
    if _n in DEEP:
        _s["deeper"] = dict(title=DEEP[_n][0], html=DEEP[_n][1].strip())
    if _n in PRACTICE:
        _s["practice"] = [list(p) for p in PRACTICE[_n]]
for _q, _m in zip(course["exam"], EXISTING_MODULE):
    _q["m"] = _m
for _m, _q in EXTRA:
    _q["m"] = _m
    course["exam"].append(_q)
course["exam_draw"] = 20
course["cert_title"] = "Owner-Operator to Leader"  # the full title would give the certificate code FOOL
course["labs"].append(CASE)
course["time_text"] = "4 to 7 h"
course["workbook"] = dict(href="assets/downloads/Chmltech_Owner_to_Leader_Workbook.xlsx", label="Owner to Leader Workbook")

if __name__ == "__main__":
    write(course, "owner-to-leader", __file__, lengths=True, shuffle_seed=2303, links=True)
