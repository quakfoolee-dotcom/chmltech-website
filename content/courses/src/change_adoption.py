"""Source for content/courses/change-adoption.json (run: python3 content/courses/src/change_adoption.py).

Change Management course 2 of 3 ("Leading change" path). Draft V2 (Dec 2026): all 16 lessons written in full.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write



CASE = "Cedarline Windows &amp; Doors"

M1 = [
step("Go-live is not adoption", 6, f"""
<p>A new ERP, warehouse system or AI tool can be installed on time and on budget and still fail. The software works; people keep using the old spreadsheet, re-key orders into both systems, or use only a fraction of what was bought. The project delivered its <strong>outputs</strong> (a configured system, trained users, a go-live date) but not its <strong>outcomes</strong> (faster quotes, accurate inventory, fewer errors).</p>
<h3>Installed, used, adopted</h3>
<p>It helps to separate three levels:</p>
<ul><li><strong>Installed:</strong> the system is live and people have logins.</li>
<li><strong>Used:</strong> people log in and do some of their work in it, often alongside the old way.</li>
<li><strong>Adopted:</strong> the new way is simply how the work is done. The old tools are switched off, people are proficient, and the business benefits in the business case are showing up.</li></ul>
<p>The benefits in a business case depend on adoption, not installation. If an ERP was justified by cutting month-end close from ten days to four, but half the team still keeps side spreadsheets, the close will not get shorter. Every month of slow adoption is a month of benefits you paid for and did not receive.</p>
<h3>What change management is</h3>
<p><strong>Change management</strong> is the structured work of helping people move from the current way of working to the new one, so that the change is adopted and its benefits are realized. It runs alongside project management. The project team builds and delivers the solution; change management prepares, equips and supports the people who have to work differently.</p>
<h3>The example used in this course</h3>
<p>Throughout the course we follow <strong>{CASE}</strong>, a fictional manufacturer in Vancouver, BC, with 85 staff. It is replacing an accounting package, a scheduling spreadsheet and paper job travellers with a cloud ERP, and adding an AI assistant for quoting. Go-live is six weeks away. The software is configured. The people side has barely started.</p>
<p>The figure below contrasts a project that stops at go-live with one that plans for adoption.</p>
""", ["Installed, used and adopted are different things; only adoption delivers the business case.",
      "Change management helps people move to the new way of working so benefits are realized.",
      "Project management delivers the solution; change management delivers its use."],
 "Pick one system your business already has. Is it installed, used or adopted? List the workarounds (side spreadsheets, re-keying, paper) that show where it stops short.",
 "An ERP went live on schedule, but staff still keep their own spreadsheets. At which level is it?",
 ["Adopted, because it went live on schedule", "Used, but not yet adopted", "Installed only, with no use at all", "Fully realized, since logins exist"], 1,
 "People use it alongside the old way; adoption means the old way is gone and benefits show."),

step("Why technology projects really stall", 7, """
<p>You may have read that "70% of change initiatives fail". It is quoted in proposals and slide decks, but it is not a research finding. Mark Hughes reviewed the published sources for the figure in the <em>Journal of Change Management</em> (2011) and found no valid empirical evidence behind it. Use it with care, or better, not at all.</p>
<p>What practitioner research does show is a strong link between how well the people side is managed and whether a project meets its objectives. In Prosci's <em>Best Practices in Change Management</em> (12th edition, 2023), projects whose change management was rated excellent were about seven times more likely to meet or exceed objectives than those rated poor. That is a survey of practitioners and a correlation, not proof of cause, but the direction matches what most implementers see.</p>
<h3>The usual reasons, in an SME</h3>
<ul><li><strong>No visible sponsor.</strong> The owner approves the budget, then hands the project to IT or the vendor and disappears.</li>
<li><strong>The "why" is never explained.</strong> Staff hear about a new system and a go-live date, not about the problem it solves for them or the customer.</li>
<li><strong>Training comes too early, too late or too generic.</strong> A two-day course three months before go-live, using demo data, is forgotten by launch day.</li>
<li><strong>The process was not redesigned.</strong> The old process is automated as-is, including its workarounds.</li>
<li><strong>Too much at once.</strong> The same five people run the business, test the system, clean the data and train everyone else.</li>
<li><strong>Resistance is treated as obstruction.</strong> Concerns from the floor contain real design problems, but they are dismissed as attitude.</li>
<li><strong>The old way stays open.</strong> Spreadsheets and paper are never switched off, so people fall back to them under pressure.</li></ul>
<h3>AI adds its own concerns</h3>
<p>AI tools raise questions an ERP does not: <em>Will this replace my job? Can I trust its answers? What am I allowed to put into it?</em> Adoption is moving quickly. Statistics Canada reports that 19.2% of Canadian businesses used AI to produce goods or deliver services in the 12 months to the second quarter of 2026, up from 6.1% two years earlier. Among those users, only 32.0% had given AI-related training to existing employees. Module 3 covers these concerns in detail.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Hughes, M. (2011), <a href="https://doi.org/10.1080/14697017.2011.630506" rel="noopener">Do 70 per cent of all organizational change initiatives really fail?</a>, <em>Journal of Change Management</em>, 11(4), 451–464</li>
<li>Prosci, <a href="https://prosci.com/hubfs/Website_English/2.downloads/webinars/EN-EUR%20Webinar/Best-Practices-in-Change-Management-12th-Edition-Executive-Summary.pdf" rel="noopener">Best Practices in Change Management, 12th edition: executive summary</a> (2023)</li>
<li>Statistics Canada, <a href="https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm" rel="noopener">Analysis on artificial intelligence use by businesses in Canada, second quarter of 2026</a> (June 11, 2026)</li>
</ul>
""", ["The widely quoted 70% failure rate has no sound evidence behind it.",
      "Practitioner research links well-managed change with meeting project objectives.",
      "In SMEs, the common causes are an absent sponsor, no 'why', badly timed training, overload and leaving the old way open."],
 "For a past system change in your business, tick which of the seven causes applied. Which one cost you the most time or money?",
 "What does the research say about the claim that 70% of change initiatives fail?",
 ["It comes from a large, peer-reviewed study of ERP projects", "Prosci measured it across 2,600 projects", "It has no valid empirical evidence behind it", "It applies only to large companies"], 2,
 "Hughes (2011) traced the claim and found no valid, reliable evidence for it."),

step("Four change models in plain language", 8, """
<p>You do not need a certification to lead a change well, but a model gives you a checklist so you do not forget a whole side of the work. Four are widely used. Each looks at change from a different angle, so they work well together.</p>
<table><thead><tr><th>Model</th><th>Looks at</th><th>Most useful for</th></tr></thead><tbody>
<tr><td>Lewin: unfreeze, change, refreeze</td><td>The organization as a whole</td><td>Remembering that the old way must be loosened first and the new way locked in afterwards</td></tr>
<tr><td>Kotter: 8 steps</td><td>Leadership actions</td><td>Planning what the owner and managers do: urgency, a guiding team, vision, quick wins, anchoring</td></tr>
<tr><td>ADKAR<sup>®</sup> (Prosci)</td><td>Each individual</td><td>Diagnosing where a person is stuck: Awareness, Desire, Knowledge, Ability, Reinforcement</td></tr>
<tr><td>Bridges: transitions</td><td>The emotional journey</td><td>Respecting what people lose: endings, the neutral zone, new beginnings</td></tr>
</tbody></table>
<h3>Lewin</h3>
<p>Attributed to the psychologist Kurt Lewin: before people will move, the current state has to be "unfrozen" (shown to be no longer good enough); after the change, the new way has to be "refrozen" (made the norm). Many SME projects skip both ends: they never explain why the old way must go, and they never close the old way down.</p>
<h3>Kotter's 8 steps</h3>
<p>John Kotter first set out eight steps in <em>Harvard Business Review</em> in 1995: establish a sense of urgency; form a powerful guiding coalition; create a vision; communicate the vision; empower others to act on the vision; plan for and create short-term wins; consolidate improvements and produce still more change; and institutionalize the new approaches. He later restated them, for example as "anchor the changes in the culture". For an SME the guiding coalition might be four people, but the steps still apply.</p>
<h3>ADKAR</h3>
<p>Developed by Jeff Hiatt, founder of Prosci, ADKAR describes five outcomes each person needs, in order: <strong>Awareness</strong> of why the change is needed, <strong>Desire</strong> to take part, <strong>Knowledge</strong> of how to change, <strong>Ability</strong> to do it in practice, and <strong>Reinforcement</strong> to make it stick. Its strength is diagnosis: training (Knowledge) will not help someone who does not see why the change is needed (Awareness). The lab after this lesson asks you to diagnose eight people at {CASE}.</p>
<h3>Bridges</h3>
<p>William Bridges distinguished <em>change</em> (the external event, such as go-live) from <em>transition</em> (the inner process people go through). Every transition starts with an ending: the loss of a familiar spreadsheet, of being the expert, of control. Then comes a confusing neutral zone, before a new beginning. Acknowledging the loss openly reduces resistance more than repeating the benefits.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Kotter, J. P. (1995), <a href="https://hbr.org/1995/05/leading-change-why-transformation-efforts-fail-2" rel="noopener">Leading change: why transformation efforts fail</a>, <em>Harvard Business Review</em></li>
<li>Prosci, <a href="https://www.prosci.com/methodology/adkar" rel="noopener">The Prosci ADKAR<sup>®</sup> Model</a> (developed by Jeff Hiatt)</li>
<li>Bridges, W. and Bridges, S. (2017), <em>Managing Transitions: Making the Most of Change</em>, 4th edition, Da Capo Lifelong Books</li>
<li>Cummings, S., Bridgman, T. and Brown, K. G. (2016), <a href="https://doi.org/10.1177/0018726715577707" rel="noopener">Unfreezing change as three steps: rethinking Kurt Lewin's legacy for change management</a>, <em>Human Relations</em>, 69(1)</li>
</ul>
<p class="muted" style="font-size:14px">ADKAR<sup>®</sup> is a registered trademark of Prosci, Inc. This course describes the Prosci ADKAR<sup>®</sup> Model and the other models for education only, and is not affiliated with or endorsed by Prosci, John Kotter or his firm.</p>
""".replace("{CASE}", CASE),
 ["Lewin: loosen the old way before the change and lock in the new way after it.",
  "Kotter: eight leadership steps from urgency to anchoring in the culture.",
  "ADKAR diagnoses where an individual is stuck; Bridges reminds you that every change starts with a loss."],
 "Think of one person in your business who is resisting a change. Using ADKAR, write down which of the five elements they are missing and one action that would address it.",
 "A supervisor says, 'I know how the new system works, I just don't see why we need it.' Which ADKAR element is missing?",
 ["Knowledge", "Ability", "Reinforcement", "Awareness"], 3,
 "They have the knowledge but not the awareness of why the change is needed, which comes first."),

step("What is different in a small business", 6, f"""
<p>Most change management guidance is written for large organizations with a change team, a communications department and a budget line for training. An SME with 20 to 200 staff has none of these, but it has advantages a large company would envy.</p>
<h3>What makes it harder</h3>
<ul><li><strong>The same people do everything.</strong> The controller who should test the new finance module also closes the month, pays suppliers and covers reception at lunch.</li>
<li><strong>No change role.</strong> Nobody owns the people side, so it defaults to the vendor, whose job is to configure the software, not to change your culture.</li>
<li><strong>Key-person dependence.</strong> One person's spreadsheet often holds a critical process. If they resist, the whole change stalls.</li>
<li><strong>Thin margins for disruption.</strong> A week of slow shipping after go-live hits cash flow and customers immediately.</li></ul>
<h3>What makes it easier</h3>
<ul><li><strong>The sponsor is in the building.</strong> The owner can stand on the shop floor and explain why. Nothing communicates priority faster.</li>
<li><strong>Short distances.</strong> Everyone knows everyone; feedback reaches decision-makers in a day, not a quarter.</li>
<li><strong>Visible results.</strong> When quotes go out faster or stock counts match, people see it themselves.</li></ul>
<h3>A right-sized approach</h3>
<p>For an SME, change management is not a separate project. It is a handful of deliberate roles and habits added to the implementation plan:</p>
<ul><li>An owner or general manager who acts as a <strong>visible sponsor</strong>, not just an approver.</li>
<li>A part-time <strong>change lead</strong>, often the project manager, with explicit time for the people side.</li>
<li>One <strong>champion or super user</strong> per area, respected by peers and given protected time.</li>
<li>A one-page change plan: who is affected, what changes for them, how and when they will hear, train and get support, and how adoption will be measured.</li></ul>
<p>At {CASE}, the owner had assumed the ERP vendor "handles training". The vendor's statement of work includes two days of administrator training and a user manual. Nothing in it covers the shop floor, the estimators or the people who will lose their spreadsheets. Module 2 builds the plan that fills that gap.</p>
""", ["SMEs lack change teams and spare capacity, and depend on key people.",
      "They gain from a sponsor in the building, short distances and visible results.",
      "Right-sized change management means a visible sponsor, a part-time change lead, champions and a one-page plan."],
 "Write down who would be the sponsor, change lead and champions for your next system change, and how many hours a week each could realistically give it.",
 "In most SME software projects, what does the vendor's statement of work usually cover?",
 ["Configuring the system and training administrators", "Every change role, including the visible sponsor", "Redesigning the company's culture and its leadership habits", "Switching off the old spreadsheets for you"], 0,
 "Vendors configure software and train key users; the people side remains the business's job."),
]

M3_GOLIVE = step("Go-live and hypercare", 7, f"""
<p>Go-live is the riskiest moment for adoption. People are learning under real pressure, small problems feel large, and every delay tempts someone back to the old spreadsheet. <strong>Hypercare</strong> is the period of extra, highly visible support right after go-live, usually two to six weeks, until issues settle and people are confident.</p>
<h3>Before the day</h3>
<ul><li><strong>Go or no-go criteria.</strong> Agree in advance what must be true to go live: data reconciled, key scenarios tested end to end, every user trained on their own tasks, support in place. If a criterion is not met, move the date rather than launch into failure.</li>
<li><strong>A cut-over plan</strong> with named owners and times, including when the old system becomes read-only.</li>
<li><strong>A fall-back plan</strong> agreed with the owner, so that nobody improvises a quiet return to spreadsheets.</li></ul>
<h3>During hypercare</h3>
<ul><li><strong>Floor walkers.</strong> Champions and vendor consultants are physically present where the work happens for the first days, answering questions on the spot.</li>
<li><strong>A daily stand-up</strong> of 15 minutes: what broke, who is stuck, what was fixed, and what to tell everyone today.</li>
<li><strong>One issue log</strong> that sorts problems into system defects, data errors, training gaps and process questions. In practice, many go-live "bugs" turn out to be training gaps or data.</li>
<li><strong>Visible sponsor.</strong> The owner walks the floor, thanks people for patience and makes decisions quickly when a process question needs one.</li>
<li><strong>Short, frequent updates</strong> so rumours do not fill the silence: "Yesterday we fixed the label printer; today, check that your job shows the new routing."</li></ul>
<h3>Exit criteria</h3>
<p>Hypercare ends on evidence, not on a date: issue volumes falling, no critical issues open, key transactions processed in the new system only, and supervisors confirming their teams can work without help. Then support moves to the normal help process and the champions.</p>
<p>The lab after this lesson puts you in charge of the people side at {CASE} for the six weeks around go-live. Your choices change adoption, trust and cost.</p>
""", ["Hypercare is visible, intensive support for the weeks right after go-live.",
      "Agree go/no-go criteria, a cut-over plan and a fall-back plan before the day.",
      "Floor walkers, a daily stand-up, one issue log and a visible sponsor keep people in the new system."],
 "Draft the go/no-go criteria for your next system change: five statements that must be true before you go live.",
 "In practice, many 'bugs' reported during hypercare turn out to be what?",
 ["Defects that the vendor must fix in code", "Training gaps and data errors", "Network and hardware failures", "Reasons to roll back to the old system"], 1,
 "Sorting the issue log usually shows training gaps and data problems outnumber true defects.")

M2 = [
step("Define the change: who is affected and how", 7, f"""
<p>"Everyone is affected" is true and useless. Before you can plan communication or training, you need to know <strong>which groups</strong> change, <strong>what</strong> changes in their day and <strong>how much</strong>. That is a <strong>change impact assessment</strong>. In an SME it fits on one page.</p>
<h3>Seven kinds of impact</h3>
<p>For each group, ask what changes in:</p>
<ul><li><strong>Process:</strong> the steps they follow, the order, who hands off to whom.</li>
<li><strong>Systems and tools:</strong> screens, scanners, reports, the spreadsheet they lose.</li>
<li><strong>Role:</strong> tasks added or removed, decisions they now make or no longer make.</li>
<li><strong>Skills:</strong> what they must learn to do the job well.</li>
<li><strong>Measures:</strong> how their work is tracked and judged, and how visible it becomes.</li>
<li><strong>Reporting and relationships:</strong> who they work with, who they ask for help.</li>
<li><strong>Location and time:</strong> where and when the work happens, such as data entry at the station instead of the office.</li></ul>
<h3>Rate the degree, not just the type</h3>
<p>Score each group from 1 (small) to 5 (large). A change is large when several kinds of impact stack up for the same people, or when it touches something they value: their expertise, their control, their standing.</p>
<table><thead><tr><th>Group at {CASE}</th><th>Main impacts</th><th>Degree</th></tr></thead><tbody>
<tr><td>Shop floor assembly</td><td>Scan jobs at each station; no paper traveller; work-in-progress visible to the office</td><td>5</td></tr>
<tr><td>Scheduler</td><td>Scheduling spreadsheet replaced by the ERP planning board; her personal expertise is now in the system</td><td>5</td></tr>
<tr><td>Estimators</td><td>Quotes built from ERP item and routing data; AI assistant drafts quotes for review</td><td>4</td></tr>
<tr><td>Shipping and receiving</td><td>Packing slips and receipts in the ERP; labels from the system</td><td>4</td></tr>
<tr><td>Finance</td><td>New chart of accounts and month-end steps; fewer manual entries</td><td>3</td></tr>
<tr><td>Sales</td><td>Order status visible in the ERP; fewer calls to the shop</td><td>2</td></tr>
<tr><td>Owner and managers</td><td>New dashboards; must sponsor and decide quickly</td><td>2</td></tr>
</tbody></table>
<h3>Readiness is the other axis</h3>
<p>A large change for a ready group is less risky than a medium change for a group that has been burned before. Combine degree of change with readiness, as in the lab after this lesson, and the groups needing the most support stand out. At Cedarline that is assembly, the scheduler and the estimators.</p>
<p>Notice that the scheduler is one person. In an SME a single person can be a whole "group", and the one whose spreadsheet runs the plant deserves the most attention.</p>
""", ["A change impact assessment lists each group, what changes in its day, and how much.",
      "Check seven kinds of impact: process, systems, role, skills, measures, relationships, location and time.",
      "Combine degree of change with readiness to find the groups that need most support."],
 "List every group affected by your next system change. For each, write the main impacts and a degree score from 1 to 5. Circle the top three.",
 "Why does the scheduler at Cedarline score 5 even though she is one person?",
 ["Several impacts stack up, including loss of her spreadsheet expertise", "Single-person roles always score 5 by definition in an assessment", "She works in the office, which is where most of the change happens", "Her pay is linked to the project finishing on time and on budget"], 0,
 "Her process, tools and the expertise she is valued for all change at once."),

step("Sponsor, change lead and champions", 7, f"""
<p>In a large company, change management is a team. In an SME it is three roles, often held by people with other jobs. Naming them, and giving them time, is the cheapest improvement you can make.</p>
<h3>The sponsor</h3>
<p>The sponsor is the person with authority over the people affected, usually the owner or general manager. Approving the budget is not sponsorship. The sponsor's three jobs are:</p>
<ul><li><strong>Be visible.</strong> Explain the why in person at the start, show up at training and walk the floor at go-live. People watch what the sponsor does more than what they say.</li>
<li><strong>Build a coalition.</strong> Make sure every manager and supervisor supports the change in front of their teams. A supervisor who rolls their eyes undoes a month of messages.</li>
<li><strong>Decide and remove barriers.</strong> Settle process questions quickly, free up people's time, and deal with anyone who blocks the change.</li></ul>
<h3>The change lead</h3>
<p>Someone must own the people side day to day: keep the impact table current, plan communication and training, run the stand-ups and track adoption. In an SME this is often the internal project manager, an operations manager or an outside advisor. The key is that it is written into their job for the duration, with hours, not added on top.</p>
<h3>Champions</h3>
<p>Champions, sometimes called super users, are one person per affected area who learns the system early, tests it with real work, helps colleagues and brings problems back. Choose for respect, not technical skill. The best champion is the person others already ask for help. Give them protected time: about a day a week in the final weeks before go-live is a common planning figure. Without protected time, champions are champions in name only.</p>
<h3>Supervisors</h3>
<p>Front-line supervisors are where most people hear about the change. Brief them before their teams, give them the answers to the obvious questions, and ask them what their people are worried about. Treat them as part of the change team.</p>
<p>At {CASE}, Maria (the owner) sponsors, the operations manager is the change lead for three days a week, and there are five champions: one each for assembly, scheduling, estimating, shipping and finance.</p>
""", ["The sponsor must be visible, build a coalition of managers, and decide and remove barriers.",
      "The change lead owns the people side with time written into their job.",
      "Choose champions for peers' respect and give them protected time; brief supervisors first."],
 "Write a one-paragraph sponsor role description for your owner or GM: three things they will do in person, and when.",
 "What should matter most when choosing a champion for an area?",
 ["Being respected by peers and already asked for help", "Having the most technical skill in the area", "Being the most senior manager in the department concerned", "Having the lightest current workload"], 0,
 "Peers follow people they trust; technical skill can be taught."),

step("Check readiness before you commit to a date", 6, """
<p>A go-live date set before anyone checks readiness becomes a promise the business cannot keep. A short readiness check, done when you plan and again about a month before go-live, shows where the risks are while there is still time to act.</p>
<h3>What to check</h3>
<ul><li><strong>Sponsor:</strong> is the owner actively leading, or only approving?</li>
<li><strong>The why:</strong> can staff explain in one sentence why the change is happening?</li>
<li><strong>Capacity:</strong> do people have real time for testing and training, or is this the busy season?</li>
<li><strong>Champions:</strong> does each area have one, with time?</li>
<li><strong>History:</strong> how did the last big change go? A failed system three years ago is still remembered.</li>
<li><strong>Process:</strong> is the new process defined, or only the software configured?</li>
<li><strong>Data:</strong> is master data (items, customers, routings, prices) clean, and does someone own it?</li>
<li><strong>Support:</strong> is go-live support planned?</li></ul>
<h3>Change saturation</h3>
<p>In an SME the same few people carry every initiative. If the controller is also implementing a new payroll system and the plant manager is commissioning a new line, adding an ERP go-live in the same month invites failure. List every change landing on each group in the next six months. When one group carries three or more, move dates or drop something.</p>
<h3>Signs the date is unrealistic</h3>
<ul><li>Testing has been done only by the vendor, not by the people who will use the system.</li>
<li>Data clean-up has no owner or deadline.</li>
<li>Training has not been scheduled because the system is "not ready yet" a few weeks out.</li>
<li>Champions have not been released from any of their normal work.</li></ul>
<p>Moving a date costs money and some pride. Going live unready usually costs more: lost orders, overtime, unhappy customers and a team that no longer trusts the system. Agree in advance that the readiness check informs the go/no-go decision, so that moving the date is a planned option, not a failure.</p>
<p>The lab after this lesson gives you an eight-factor scorecard to try on your own business.</p>
""", ["Check readiness when you plan and again about a month before go-live.",
      "Look at sponsor, the why, capacity, champions, history, process, data and support.",
      "List every change landing on each group; three or more at once is a warning sign."],
 "Score your business on the eight readiness factors, then list every change each key person is carrying in the next six months.",
 "A month before go-live, only the vendor has tested the system. What does this suggest?",
 ["The go-live date may be unrealistic", "The project is ahead of schedule", "User testing can safely wait until after go-live", "The vendor should run the training too"], 0,
 "Users must test with their own work; vendor testing alone is a warning sign."),

step("Communicate the why before the how", 7, f"""
<p>Most change communication answers the questions the project team has ("When is go-live? Which training session?") instead of the questions people actually have. Those come in a predictable order, and the early ones must be answered before anyone listens to the later ones.</p>
<h3>The questions people ask</h3>
<ol><li><strong>Why are we changing?</strong> What is wrong with the way we do it now?</li>
<li><strong>Why now?</strong> What happens if we do nothing?</li>
<li><strong>What does it mean for me?</strong> My tasks, my hours, my job.</li>
<li><strong>What do I need to do, and when?</strong></li>
<li><strong>Where do I get help?</strong></li></ol>
<p>An announcement that starts with question 4 leaves people to answer questions 1 to 3 themselves, usually with rumours.</p>
<h3>Who says what</h3>
<p>People want to hear about the business reasons from the most senior leader, and about what it means for their own work from their direct supervisor. So the owner explains why and why now; each supervisor explains what changes for their team. The vendor and the IT person explain how, during training.</p>
<h3>Say it more than once, in more than one way</h3>
<p>One email is not communication. Repeat the core message through several channels over the weeks before go-live. In an SME the channels that work are face-to-face: shift huddles, a short talk on the shop floor, a five-minute slot in the weekly meeting. Add a short video or a one-page FAQ for people who miss them, and printed notices where people without email work.</p>
<h3>Make it two-way</h3>
<p>Give people a simple way to ask questions and raise concerns: a box at the huddle, a champion they can ask, a shared question list. Then show what was done with what they raised: "You told us scanning at station 3 would slow the line. We moved the scanner." Nothing builds trust faster than a visible response.</p>
<h3>Be honest about the hard parts</h3>
<p>Say that the first weeks will be slower, that some things will go wrong, and how they will be fixed. People forgive problems they were told about; they resent problems they were promised would not happen.</p>
<p>At {CASE}, Maria's first plan was a single email with the go-live date. The revised plan has two owner huddles, supervisor briefings with an FAQ, a weekly two-minute update at each shift start and a question board in the lunchroom.</p>
""", ["Answer why, why now and what it means for me before what to do and when.",
      "Leaders explain why; supervisors explain what it means for their teams.",
      "Repeat through several channels, make it two-way and be honest about the hard parts."],
 "Draft the five answers (why, why now, what it means for each group, what to do, where to get help) for your next change, in plain words.",
 "Who should usually explain what a change means for a team member's daily work?",
 ["Their direct supervisor", "The software vendor", "The IT administrator", "An external trainer"], 0,
 "People want to hear about the impact on their own work from their direct supervisor."),
]

M3 = [
step("Train at the right time, for the right role", 7, f"""
<p>Training is where knowledge and ability are built, and it is the part of change management most SMEs already do. It is also where they most often waste money: generic sessions, too early, on demo data, with no practice afterwards.</p>
<h3>Timing</h3>
<p>People forget what they do not use. Training two or three months before go-live is largely gone by launch day. Aim for the final one to two weeks, with a short refresher or a job aid on day one. If the system is not stable enough to train on two weeks out, that is a readiness warning, not a reason to skip training.</p>
<h3>Role-based, not module-based</h3>
<p>A vendor's standard course walks through the system module by module. People need the opposite: their own tasks, start to finish, in the order they do them. Build training around scenarios such as "receive tomorrow's steel delivery", "turn this quote into a works order" or "close a job and print the label". Each person learns only the screens they use.</p>
<h3>Practise with your own data</h3>
<p>Use a test copy of the system (a sandbox) loaded with your own items, customers and open orders. Learners practise real work they recognize, which also tests the configuration: the champion who cannot find the right routing in training has just found a defect before go-live.</p>
<h3>Train the trainers</h3>
<p>Champions learn first and deliver or co-deliver training to their colleagues. They know the work, they speak the same language, and they will be the first line of support after go-live.</p>
<h3>Leave something at the workstation</h3>
<p>A one-page job aid with screenshots of the five most common tasks, taped next to the screen, prevents more calls than any manual. Short screen-recorded videos work well for tasks done once a month.</p>
<h3>Check ability, not attendance</h3>
<p>Attendance proves nothing. Before go-live, have each person complete their key scenarios on their own in the sandbox. Those who cannot get extra practice with a champion. At {CASE} this showed that the second-shift assemblers had been scheduled into a session aimed at the office, and their scanning practice was added in time.</p>
""", ["Train in the last one to two weeks before go-live, with job aids for day one.",
      "Build training around each role's real tasks and practise in a sandbox with your own data.",
      "Champions train their peers; check that people can do their tasks, not just that they attended."],
 "List the five tasks each role in your business does most often in the system being introduced. These are your training scenarios.",
 "Why practise in a sandbox loaded with the business's own data?",
 ["Learners recognize the work, and set-up problems surface early", "Most software licences require training on the customer's data", "Demo data is cleaner, so people learn the screens more quickly", "It removes the need for job aids and refreshers at go-live"], 0,
 "Real items and orders make practice meaningful and act as a final test."),

M3_GOLIVE,

step("Resistance is information", 7, f"""
<p>Resistance is normal. People are being asked to give up something that works for them, learn something new while doing their job, and trust promises about benefits they cannot see yet. Treating every objection as attitude wastes the most useful feedback a project gets.</p>
<h3>Where resistance comes from</h3>
<ul><li><strong>Loss of expertise or status:</strong> the person who knew the old system best is a beginner again.</li>
<li><strong>Extra work:</strong> the new way really is slower for some people, at least at first, and sometimes permanently for one group while another saves time.</li>
<li><strong>Fear for jobs:</strong> especially with automation and AI.</li>
<li><strong>Past broken promises:</strong> "We were told the last system would fix everything."</li>
<li><strong>Visibility:</strong> work that was invisible is now measured.</li>
<li><strong>Not understanding why:</strong> the most common reason, and the easiest to fix.</li></ul>
<h3>Diagnose before you respond</h3>
<p>Use ADKAR to find what is missing. An employee without awareness needs the why, not more training. One with knowledge but no ability needs practice or a better workstation, not a lecture. One with no desire because of a past experience needs to see what is different this time, ideally from a peer.</p>
<h3>Listen for the design problem</h3>
<p>Some objections are simply right. When Dave, the lead hand at {CASE}, said scanning at every station would "kill the line", timing it showed the scanner was mounted at the wrong end of the bench and added about 40 seconds a job. Moving it fixed most of the problem. The objection was a free design review.</p>
<h3>What works</h3>
<ul><li>Talk privately first, and ask what specifically worries them.</li>
<li>Involve the loudest critics in testing or in solving the problem they raised.</li>
<li>Acknowledge real losses openly (Bridges' "endings") instead of only repeating benefits.</li>
<li>Show what changed because of feedback.</li>
<li>Escalate to the sponsor when someone with influence keeps blocking after being heard.</li></ul>
<h3>What backfires</h3>
<p>Public blame, forced compliance with no listening, and quiet exceptions ("assembly can keep paper for now") all make things worse. Blame lowers trust across the company, and exceptions become permanent workarounds that break the data for everyone else.</p>
""", ["Resistance usually comes from loss, extra work, fear, past broken promises, visibility or not knowing why.",
      "Diagnose what is missing before responding; some objections reveal real design problems.",
      "Listen privately, involve critics, acknowledge losses and avoid public blame or quiet exceptions."],
 "Think of the strongest objection you have heard to a change in your business. Write down what it might be telling you about the design.",
 "A respected lead hand says a new step will slow the line. What is the best first response?",
 ["Time the step with them to see whether the concern is valid", "Remind them firmly that the decision has already been made", "Exempt their team from the new step until the system settles", "Raise it at the all-staff meeting as an example of resistance"], 0,
 "Checking the concern with them may reveal a real problem and turns a critic into a partner."),

step("Leading AI adoption: jobs, trust and rules", 8, f"""
<p>AI tools change work differently from an ERP. They are cheap to start, people often try them on their own before any plan exists, and they raise questions about jobs, trust and data that a new accounting system does not. The change principles are the same; the emphasis shifts.</p>
<h3>"Will this replace me?"</h3>
<p>This is the first question, whether people ask it aloud or not. Answer it honestly and specifically. Say what the tool is for ("drafting first versions of quotes so estimators spend more time checking and talking to customers"), what it is not for, and what you plan for people's roles. Do not promise that no job will ever change if you cannot keep that promise; a broken promise here destroys trust for every future change. If roles will change, say how you will retrain people.</p>
<h3>Trust: show where it is wrong</h3>
<p>AI tools produce confident answers that are sometimes wrong. Paradoxically, showing people the errors builds adoption: it tells them their judgement still matters. Set rules for <strong>human review</strong> (who checks what before it reaches a customer), run side-by-side checks at the start, and share examples of both good and bad output.</p>
<h3>Rules people can follow</h3>
<p>Staff need a short acceptable-use policy, one page, in plain words:</p>
<ul><li>Which tools are approved, and which accounts to use (business accounts, not personal ones).</li>
<li>What must never be entered: customer personal information, confidential pricing, passwords, anything covered by a non-disclosure agreement, unless the tool is approved for it.</li>
<li>What must be reviewed by a person before it is sent or used.</li>
<li>Who to ask when unsure.</li></ul>
<p>Privacy law still applies when personal information goes into an AI tool: the federal PIPEDA, or a provincial law such as British Columbia's Personal Information Protection Act (PIPA) for a BC business. Involve whoever handles privacy in your business.</p>
<h3>Start with volunteers and visible wins</h3>
<p>Begin with people who are curious. Give them approved tools, a few clear use cases and time to experiment. Ask them to share prompts, time saved and mistakes caught. Peer examples persuade the hesitant far better than a vendor demo.</p>
<h3>Train the skill, not just the tool</h3>
<p>Statistics Canada found that among Canadian businesses using AI in 2026, only about a third had given AI-related training to existing employees. Training should cover how to write a clear request, how to check the output, and the policy itself.</p>
<p>At {CASE}, the AI quoting assistant was introduced to two volunteer estimators first. Each AI draft was checked against a manual quote for a month, and the errors found were shared at the estimators' weekly meeting.</p>
""", ["Answer 'will this replace me?' honestly and specifically; never promise what you cannot keep.",
      "Build trust with human review rules and by showing where the AI is wrong.",
      "Give people a one-page acceptable-use policy, start with volunteers and train the skill of checking output."],
 "Draft a one-page AI acceptable-use policy for your business: approved tools, what never to enter, what must be reviewed, and who to ask.",
 "Why can sharing examples of AI mistakes help adoption?",
 ["It shows people their judgement still matters", "It discourages risky staff from using AI at all", "It is a requirement under Canadian privacy law", "It proves the vendor should refund the licence fee"], 0,
 "Seeing errors makes the human reviewer's role clear and builds realistic trust."),
]

M4 = [
step("Measure adoption, not just go-live", 7, f"""
<p>Most projects measure the project: on time, on budget, system live. Few measure whether people use it and whether the benefits arrived. What you measure is what managers pay attention to, so measure adoption on three levels.</p>
<h3>1. Usage</h3>
<p>Are people working in the new system?</p>
<ul><li>Share of transactions entered in the new system (orders, receipts, job completions).</li>
<li>Number of side spreadsheets or paper forms still in use.</li>
<li>Active users per week compared with the number who should be using it.</li></ul>
<h3>2. Proficiency</h3>
<p>Are they using it well?</p>
<ul><li>Error rates: wrong items, missed scans, corrected entries.</li>
<li>Time per key transaction compared with the target.</li>
<li>Help requests per user, which should fall week by week.</li></ul>
<h3>3. Outcomes</h3>
<p>Are the business case benefits showing up?</p>
<ul><li>The measures the project was justified on: quote turnaround, inventory accuracy, on-time delivery, days to close the month.</li>
<li>Compare with a baseline measured before go-live. Without a baseline, benefits become arguments.</li></ul>
<h3>Look by group</h3>
<p>An average hides problems. Eighty percent adoption across the company can mean shipping is at 100% and assembly at 40%. Report by group and act where it lags.</p>
<h3>The cost of slow adoption</h3>
<p>Every month that adoption is low, part of the yearly benefit is lost. If an ERP was justified on CA$240,000 a year of benefits and adoption reaches only 60% after nine months, the business has lost a large share of a year's benefit, often far more than a modest change management effort would have cost. The calculator after this lesson lets you put a number on it.</p>
<p>At {CASE}, the change lead reports four numbers weekly for twelve weeks after go-live: share of jobs scanned at every station, side spreadsheets still open, help requests, and quote turnaround time.</p>
""", ["Measure adoption on three levels: usage, proficiency and business outcomes.",
      "Measure a baseline before go-live and report by group, not only as an average.",
      "Slow or partial adoption delays and reduces the benefits in the business case."],
 "Choose one measure at each level (usage, proficiency, outcome) for your next change, and note how you would get its baseline today.",
 "Why report adoption by group rather than only as a company average?",
 ["An average can hide a group that is far behind", "Groups must be ranked against each other for staff bonuses", "Company averages are only reliable after a full year", "The vendor needs group figures for support"], 0,
 "A healthy average can mask one area still working the old way."),

step("Reinforce the new way", 6, f"""
<p>After go-live, attention moves on. The project team returns to their day jobs, the vendor leaves, and the pressure to deliver orders returns. This is when people drift back to old habits, unless something holds the new way in place. Reinforcement is the last element of ADKAR and Lewin's "refreeze".</p>
<h3>Close the old way</h3>
<p>As long as the old spreadsheet works, it is the fallback whenever the new system feels slow. Once the data has been reconciled, make old files read-only, then archive them on a date announced in advance. Remove paper forms from the racks. Take the old system's shortcut off desktops.</p>
<h3>Make the new way the easy way</h3>
<p>If a task takes more clicks than before, people will avoid it. Collect the top irritations from champions and fix them: a saved report, a default value, a scanner moved, a screen simplified. Each fix shows that feedback leads somewhere.</p>
<h3>Recognize the right behaviour</h3>
<p>Thank early adopters and champions publicly and specifically: "Shipping has processed every order in the system for three weeks, with zero lost packing slips." Recognition from the owner matters more than any prize. Avoid the opposite: naming people who are behind, in public, lowers trust everywhere.</p>
<h3>Align measures and routines</h3>
<p>Make the new system the source for the meetings people already attend. If the morning production meeting runs from the ERP planning board instead of the old whiteboard, everyone has a reason to keep the ERP current. Reviews and targets should use the new measures.</p>
<h3>Deal with persistent holdouts</h3>
<p>After support, practice and fixes, a few people may still work around the system. That becomes a performance conversation, held privately by their manager, focused on the business impact of missing data.</p>
<p>At {CASE}, the scheduling spreadsheet was reconciled and made read-only six weeks after go-live, with an archive date two weeks later. The morning meeting moved to the ERP board the same week.</p>
""", ["Close the old way on an announced date once data is reconciled.",
      "Make the new way easier by fixing irritations, and recognize good behaviour publicly and specifically.",
      "Run existing meetings and measures from the new system; handle holdouts privately."],
 "List every old tool, file or form that could act as a fallback for your next change, with a date to make each read-only or remove it.",
 "Which action best reinforces a new ERP after go-live?",
 ["Running the existing morning meeting from the ERP's data", "Keeping the old spreadsheets open as a backup", "Naming slow adopters at the all-staff meeting", "Ending all support as soon as go-live is done"], 0,
 "When routines depend on the new system, people keep it current."),

step("Hand over and sustain", 6, """
<p>Projects end; processes do not. Without a deliberate handover, the knowledge sits with a consultant who has left and a project manager who has moved on, and the system slowly degrades: new staff learn workarounds, settings are changed without thought, and reports stop being trusted.</p>
<h3>Process owners</h3>
<p>Name an owner for each main process, such as quote to order, purchasing, production, shipping and month-end. The owner is a business person, not IT. They decide how the process should work, approve changes to it, and watch its measures.</p>
<h3>Support after hypercare</h3>
<p>Write down how people get help once hypercare ends: champions first, then a named internal administrator, then the vendor or partner under the support agreement. Keep the issue log going as an improvement list.</p>
<h3>Onboard new hires into the new way</h3>
<p>New employees are trained by whoever sits next to them, so old habits spread unless onboarding includes the role-based scenarios and job aids built for go-live. Keep them current.</p>
<h3>Keep improving</h3>
<p>Go-live usually delivers the basics. Many benefits come in later phases: better reports, automation, more modules, AI features. Keep a prioritized list of improvements and review it quarterly. Each software update from the vendor is a small change too: tell people what changed and why.</p>
<h3>Review at 30, 60 and 90 days</h3>
<p>Hold short reviews with the sponsor, change lead and process owners at about 30, 60 and 90 days after go-live. Look at the adoption measures, open issues and benefits so far, and decide what still needs attention. The 90-day review is a natural point to close the project formally and confirm who owns what from then on.</p>
<h3>Capture the lessons</h3>
<p>Write down what worked and what did not while it is fresh. The next change, and there will be one, will start from a better place, and people will remember that this one was handled well.</p>
""", ["Name a business process owner for each main process.",
      "Define support after hypercare, keep onboarding materials current and keep an improvement list.",
      "Review adoption and benefits at 30, 60 and 90 days, then close the project and record lessons."],
 "Name the process owner for each of your five most important processes. If you cannot name one, that is the gap.",
 "Who should normally own a business process after an ERP go-live?",
 ["A business person responsible for that process", "The software vendor's implementation consultant", "Whoever has administrator rights in the system", "The change lead from the project team"], 0,
 "Business owners decide how their process works and approve changes."),

step("Your one-page change plan", 7, f"""
<p>Everything in this course fits on one page. A one-page plan is short enough that the sponsor will read it and specific enough that the change lead can run the change from it. Update it as you go.</p>
<h3>The sections</h3>
<ol><li><strong>The change:</strong> what is changing, in one sentence, and the go-live date.</li>
<li><strong>Why:</strong> the business problem, why now, and the two or three benefits you will measure.</li>
<li><strong>Who is affected:</strong> each group, its main impacts and a 1 to 5 degree of change.</li>
<li><strong>Roles:</strong> sponsor, change lead, champions by area, process owners.</li>
<li><strong>Readiness:</strong> the weakest factors and what you will do about each.</li>
<li><strong>Communication:</strong> key messages, who says them, channels and dates, and how feedback is collected.</li>
<li><strong>Training:</strong> role-based scenarios, dates, sandbox, job aids and how ability will be checked.</li>
<li><strong>Go-live support:</strong> go/no-go criteria, hypercare plan and exit criteria.</li>
<li><strong>Reinforcement:</strong> old tools to close and when, recognition, routines moved to the new system.</li>
<li><strong>Measures:</strong> usage, proficiency and outcome measures with baselines and targets, and the 30/60/90-day reviews.</li></ol>
<h3>A 90-day timeline</h3>
<p>For a typical SME system change, the people side runs roughly as follows. The weeks before go-live: confirm sponsor and champions, impact and readiness, first owner huddles. Final two weeks: role-based training and ability checks, go/no-go. Go-live and the first two to six weeks: hypercare. By week six to eight: old tools closed, recognition, routines moved. Days 30, 60 and 90: adoption reviews and handover.</p>
<h3>The {CASE} plan, in brief</h3>
<p><strong>Change:</strong> cloud ERP replacing accounting package, scheduling spreadsheet and paper travellers; AI quoting assistant for estimators. <strong>Why:</strong> late quotes, lost travellers, a ten-day month-end. <strong>Measures:</strong> quote turnaround, jobs scanned at every station, inventory accuracy, days to close. <strong>Sponsor:</strong> Maria. <strong>Change lead:</strong> operations manager, three days a week. <strong>Champions:</strong> five, a day a week until go-live. <strong>Highest impact:</strong> assembly, scheduler, estimators. <strong>Go-live support:</strong> two weeks of floor walkers, daily stand-ups, one issue log. <strong>Reinforcement:</strong> spreadsheets read-only at week six, morning meeting on the ERP board.</p>
<p>That is the whole method: know who changes and how much, give the change a visible leader and trusted helpers, tell people why, train them on their real work, support them hard at go-live, listen to objections, measure use, and close the old way.</p>
""", ["A one-page plan covers the change, why, who, roles, readiness, communication, training, go-live, reinforcement and measures.",
      "The people side spans the weeks before go-live through the 90-day review.",
      "Keep the plan short enough for the sponsor to read and update it as you go."],
 "Write the one-page plan for your next change using the ten sections. Leave blanks where you do not know yet; those are your next actions.",
 "What is the main advantage of keeping the change plan to one page?",
 ["The sponsor reads it and the change lead can run the change from it", "One page is the length required by most government funding programs", "It removes the need for a training plan", "It means no updates are needed after go-live"], 0,
 "Short and specific means it is actually used."),
]

# ---------- interactive go-live simulation (new lab type "scenario") ----------
SCEN = dict(
 start="announce",
 meters=[dict(key="adoption", label="Adoption outlook", unit="%", start=30, floor=10),
         dict(key="trust", label="Team trust", unit="/100", start=40),
         dict(key="cost", label="Change management spend", unit="CA$", start=0, money=True, lower_is_better=True)],
 nodes={
  "announce": dict(week="Week −6", title="Announcing the change",
   text="The owner, Maria, wants to tell all 85 staff about the new ERP this week. She has drafted an email: \"The new system goes live on March 3. Training dates to follow.\" Her day is full. What do you recommend?",
   choices=[
    dict(label="Send Maria's email as written; it is clear and saves her time.", next="champions", fx=dict(adoption=-6, trust=-8),
         why="The date is clear, but nobody learns why. People fill the gap with rumours: 'they are going to track us', 'the office wants fewer people'."),
    dict(label="Ask Maria to hold two 20-minute huddles, office and shop floor, explaining the problems the ERP fixes, with real examples.", next="champions", fx=dict(adoption=8, trust=10, cost=600),
         why="The sponsor explaining 'why' in person, with examples people recognize (lost travellers, late quotes), builds awareness and signals priority."),
    dict(label="Let the vendor announce it at the start of training.", next="champions", fx=dict(adoption=-4, trust=-6),
         why="Staff hear about a big change from an outsider. It looks like the owner has handed it off, so it must not be important."),
   ]),
  "champions": dict(week="Week −5", title="Choosing super users",
   text="You need people who will learn the system first and help their colleagues. Who do you pick?",
   choices=[
    dict(label="Jason from IT, who already knows the software best.", next="training", fx=dict(adoption=-3, trust=-2),
         why="One technical person becomes a bottleneck and knows the system, not the work. The shop floor and estimators have no one of their own to ask."),
    dict(label="One respected person from each area, with about a day a week freed up until go-live.", next="training", fx=dict(adoption=10, trust=8, cost=9000),
         why="Champions who know the work and are trusted by peers spread knowledge and surface problems early. Protected time is what makes it real."),
    dict(label="No super users; the vendor's support line will handle questions.", next="training", fx=dict(adoption=-8, trust=-5),
         why="A ticket queue is slow and remote. People stuck at the workstation fall back to paper instead of waiting."),
   ]),
  "training": dict(week="Week −4", title="Planning training",
   text="The vendor offers a two-day classroom course for everyone this week, using demo data. Your champions suggest something else.",
   choices=[
    dict(label="Take the two-day course this week for everyone; it is already booked.", next="resist", fx=dict(adoption=-5, trust=-2, cost=4000),
         why="Generic training, a month early and on demo data, is mostly forgotten by go-live. Shop-floor staff sat through finance screens they will never use."),
    dict(label="Short role-based sessions in the last two weeks, practising each person's real tasks in a test copy with Cedarline's own orders.", next="resist", fx=dict(adoption=10, trust=6, cost=6500),
         why="Training close to go-live, on real work, builds knowledge and ability. People leave knowing exactly what they will do on day one."),
    dict(label="Skip formal training; people learn best on the job after go-live.", next="resist", fx=dict(adoption=-12, trust=-8),
         why="Learning under live pressure turns every question into a delay. Customers notice, and people retreat to the old way."),
   ]),
  "resist": dict(week="Week −1", title="The lead hand pushes back",
   text="Dave, the most experienced lead hand in assembly, tells his crew that scanning every job at every station \"will kill the line\". Others are listening to him.",
   choices=[
    dict(label="Tell Dave the decision is made and everyone must scan, no exceptions.", next="golive", fx=dict(adoption=-4, trust=-12),
         why="Compliance without listening turns an informal leader into an opponent. His crew now watches for the system to fail."),
    dict(label="Walk the line with Dave, time the scans, and move the scanner so it fits his flow. Ask him to help test it.", next="golive", fx=dict(adoption=9, trust=12, cost=800),
         why="Dave's objection contained a real design problem: the scanner was at the wrong station. Fixing it with him turns a resister into an advocate."),
    dict(label="Let assembly keep paper travellers for now; they can switch later.", next="golive", fx=dict(adoption=-9, trust=2),
         why="It avoids conflict today, but the ERP cannot see work in progress, schedules are wrong and the exception becomes permanent."),
   ]),
  "golive": dict(week="Go-live week", title="Day two problems",
   text="Day two: labels print on the wrong printer, two orders show the wrong routing, and the estimators say quotes take longer. Shipping is 30% behind.",
   choices=[
    dict(label="Run hypercare: champions and consultants on the floor, a 15-minute stand-up each morning, one issue log, and Maria walking the floor.", next="sustain", fx=dict(adoption=10, trust=10, cost=7000),
         why="Fast visible support and daily updates keep people in the new system. Most issues turn out to be training gaps and data errors, fixed within days."),
    dict(label="Log everything with the vendor's ticket system and wait for fixes.", next="sustain", fx=dict(adoption=-8, trust=-8, cost=2000),
         why="Fixes take days. Meanwhile staff build their own workarounds and the backlog grows."),
    dict(label="Quietly let shipping go back to spreadsheets until things settle.", next="sustain", fx=dict(adoption=-14, trust=-4, cost=3000),
         why="A silent rollback in one area tells everyone the new system is optional. Data in the ERP is now incomplete for everyone else."),
   ]),
  "sustain": dict(week="Week +6", title="Spreadsheets are still alive",
   text="Six weeks after go-live, usage reports show most orders flow through the ERP, but the scheduler and two estimators still keep their old spreadsheets \"just in case\".",
   choices=[
    dict(label="Reconcile the spreadsheets with the ERP, make them read-only with a date to archive them, and thank the people who moved first, publicly.", next=None, fx=dict(adoption=10, trust=6, cost=500),
         why="Closing the old way removes the fallback, and recognition reinforces the new behaviour. This is the 'refreeze'."),
    dict(label="Leave it; both systems are working.", next=None, fx=dict(adoption=-8, trust=0, cost=4000),
         why="Two sources of truth cost time every week and the scheduling benefits in the business case never arrive."),
    dict(label="Name the three people in the all-staff meeting as holding the project back.", next=None, fx=dict(adoption=2, trust=-15),
         why="Public blame may force compliance, but trust drops across the company and the next change will be harder."),
   ]),
 },
 endings=[
  dict(min=85, title="Adopted", text="The ERP is how Cedarline works. Old spreadsheets are archived, quotes are faster and the month-end close is shrinking. The people side cost money, but it bought the benefits in the business case."),
  dict(min=65, title="Used, with workarounds", text="Most work runs in the ERP, but workarounds remain. Benefits arrive slowly; expect months of clean-up and a second round of training."),
  dict(min=0, title="Installed, not adopted", text="The system is live, but people work around it. The business case benefits are not appearing, and the next change will meet more skepticism. Try the scenario again with different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in SME implementations, not measured values. The spend meter shows only what the people side cost; the benefit lost to low adoption is usually far larger (try the cost-of-slow-adoption lab after lesson 13).",
)

course = dict(
 id="leading-technology-and-ai-adoption",
 title="Leading Technology and AI Adoption: Change Management for SMEs",
 tagline="Get people to actually use the new ERP, WMS or AI tool: plan the people side, handle resistance, run go-live and make the change stick.",
 summary=("A practical change management course for owners, managers and project leads in small and mid-sized businesses "
          "that are rolling out new software or AI. You will learn why technology projects stall after go-live, how the "
          "main change models apply in a small business, and how to plan, train, launch and reinforce a change so it is "
          "adopted and the business case benefits arrive. A fictional Vancouver manufacturer's ERP and AI rollout runs through every module."),
 audience=["Owners and general managers sponsoring a new system or AI rollout",
           "Project managers and implementation leads who also own the people side",
           "Supervisors and champions helping their teams through the change",
           "Consultants and advisors supporting SME digital adoption"],
 outcomes=["Explain the difference between go-live and adoption and why benefits depend on adoption",
           "Apply the Lewin, Kotter, ADKAR and Bridges models to a real change",
           "Assess change impact and readiness, and set up sponsor, change lead and champion roles",
           "Plan communication and role-based training for a system go-live",
           "Run go-live and hypercare, and treat resistance as information",
           "Measure adoption and reinforce the new way until it sticks"],
 modules=[
  dict(title="Why Technology Changes Stall", summary="Go-live versus adoption, the real reasons projects stall, four change models and what is different in an SME.", steps=M1),
  dict(title="Plan the Change Before Go-Live", summary="Impact assessment, sponsor and champion roles, readiness and communication.", steps=M2),
  dict(title="Train, Launch and Support", summary="Role-based training, go-live and hypercare, resistance, and the special concerns of AI adoption.", steps=M3),
  dict(title="Measure and Make It Stick", summary="Adoption metrics, reinforcement, handover and your one-page change plan.", steps=M4),
 ],
 labs=[
  dict(id="cm-adkar-diagnose", type="classify", title="Where is each person stuck?", after_step=3,
       intro="Eight people at Cedarline Windows & Doors (the course's fictional case company) are struggling with the new ERP. Use ADKAR to diagnose which element each one is missing, then check your answers.",
       config=dict(categories=["Awareness", "Desire", "Knowledge", "Ability", "Reinforcement"], items=[
        dict(text="An estimator asks why the company is spending money on a new system when the old quoting spreadsheet 'works fine'.", answer=0, why="He does not yet understand the reason for the change, so Awareness comes first."),
        dict(text="The scheduler understands why the ERP is needed but says she will wait and see if it lasts, since the last system was abandoned.", answer=1, why="She knows why but does not want to take part, shaped by a bad past experience: Desire."),
        dict(text="A shipper is keen to use the system but has not been shown how to create a packing slip in it.", answer=2, why="Willing but does not know how: Knowledge."),
        dict(text="An assembler attended training and knows the steps, but at the station the scanner is out of reach and the screen times out.", answer=3, why="He knows how but cannot do it in practice because of the workstation: Ability."),
        dict(text="Three weeks after go-live, a buyer has drifted back to emailing purchase orders from her old template because nobody checks.", answer=4, why="She could do it but nothing keeps the new way in place: Reinforcement."),
        dict(text="A finance clerk has heard there is a new system, but thinks it is only for the shop floor.", answer=0, why="She is not aware the change affects her or why: Awareness."),
        dict(text="A supervisor fears the new dashboards will be used to blame his crew, so he keeps reporting on paper.", answer=1, why="A personal concern blocks his willingness to take part: Desire."),
        dict(text="A sales rep knows the steps to convert a quote to an order but is slow and makes errors when a customer is waiting on the phone.", answer=3, why="He knows how but cannot yet perform it at normal speed; practice and job aids build Ability."),
       ])),
  dict(id="cm-impact-map", type="matrix", title="Who needs the most support?", after_step=5,
       intro="Rate each group at Cedarline by how ready it is and how much its daily work changes. Groups in the top-left need the most change support.",
       config=dict(x="Readiness", y="Degree of change", x_low="low", x_high="high", y_low="small", y_high="large",
                   quadrants=dict(top_left="Most support needed", top_right="Involve early: champions", bottom_left="Inform and watch", bottom_right="Light touch"),
                   items=[dict(name="Shop floor assembly", x=2, y=5), dict(name="Estimators", x=2, y=4), dict(name="Scheduler", x=3, y=5),
                          dict(name="Shipping and receiving", x=4, y=4), dict(name="Finance", x=4, y=3), dict(name="Sales", x=3, y=2),
                          dict(name="Owner and managers", x=5, y=2)])),
  dict(id="cm-readiness", type="assessment", title="Change readiness scorecard", after_step=7,
       intro="Score your own organization on eight readiness factors before a system change. Factors scored 1 or 2 become priorities in your change plan.",
       config=dict(scale=["Not in place", "Weak", "Partly", "Mostly", "Strong"], dimensions=[
        dict(name="Sponsor", question="The owner or GM visibly leads the change, not just approves it.", low="Agree a short sponsor roadmap: huddles, floor walks and decisions the sponsor will own.", high="Use the sponsor's visibility at key moments: kickoff, go-live and the first wins."),
        dict(name="Why", question="Staff can explain in one sentence why the change is happening.", low="Write the 'why' in plain words with two real examples and have the sponsor say it in person.", high="Keep repeating it; new people join and memories fade."),
        dict(name="Capacity", question="People have real time for testing, training and support.", low="Free up champions' time and stagger other initiatives before you set a date.", high="Protect that time through go-live; it is the first thing to be taken back."),
        dict(name="Champions", question="Each affected area has a respected champion.", low="Pick one trusted peer per area and give them early access.", high="Involve champions in testing and in the go/no-go decision."),
        dict(name="Past changes", question="The last major change went reasonably well.", low="Name what went wrong last time and show what is different now.", high="Point to that success as proof the team can do it again."),
        dict(name="Process", question="The new process is defined, not just the software.", low="Map the to-be process for each area before training.", high="Build training scenarios from the mapped process."),
        dict(name="Data", question="Master data is clean and owned.", low="Assign data owners and a clean-up deadline well before go-live.", high="Keep owners accountable after go-live."),
        dict(name="Support", question="Go-live support is planned: floor walkers, stand-ups, an issue log.", low="Plan hypercare now: who, where, how long and the exit criteria.", high="Agree when hypercare ends and who supports users afterwards."),
       ])),
  dict(id="cm-golive-sim", type="scenario", title="Six weeks at Cedarline: lead the go-live", after_step=10,
       intro="You are the change lead at Cedarline Windows & Doors, a fictional Vancouver manufacturer. Make six decisions from announcement to six weeks after go-live and watch their effect on adoption, trust and cost.",
       config=SCEN),
  dict(id="cm-adoption-cost", type="calc", title="The cost of slow adoption", after_step=13,
       intro="Enter the yearly benefit in your business case and two adoption paths, with and without a planned people side, to see how much benefit slow or partial adoption costs and how quickly change management pays back.",
       config=dict(calc="adoption_value", note="Adoption is assumed to rise in a straight line to its plateau, then stay there. Use the benefit figure from your own business case and keep the change management cost honest: include internal time as well as outside help.")),
 ],
 figures=[
  dict(step=1, type="compare", title="Go-live versus adoption", caption="Toggle between a project that stops at go-live and one that plans for adoption.",
       config=dict(left=dict(title="Stops at go-live", points=["Success = system live on the date", "Training once, weeks before", "Old spreadsheets stay open", "Benefits assumed, not measured"]),
                   right=dict(title="Plans for adoption", points=["Success = new way used and benefits showing", "Role-based training close to go-live", "Old tools switched off on a date", "Adoption measured and reinforced"]))),
  dict(step=3, type="flow", title="ADKAR: the five outcomes each person needs", caption="Click each element. A person cannot move past the first one they are missing.",
       config=dict(steps=[dict(label="Awareness", text="Understands why the change is needed and the risk of not changing."),
                          dict(label="Desire", text="Chooses to take part and support it."),
                          dict(label="Knowledge", text="Knows how to change: the new steps, screens and rules."),
                          dict(label="Ability", text="Can actually do it at the workstation, at normal speed."),
                          dict(label="Reinforcement", text="Has reasons and support to keep doing it: recognition, measures, the old way closed.")])),
  dict(step=10, type="timeline", title="From cut-over to steady state", caption="Click each phase to see the main actions.",
       config=dict(phases=[dict(label="Week −1", title="Go / no-go", items=["Data reconciled", "Key scenarios tested end to end", "Every user trained on own tasks"]),
                           dict(label="Days 1–5", title="Hypercare", items=["Floor walkers in every area", "15-minute daily stand-up", "One issue log, sorted by type"]),
                           dict(label="Weeks 2–4", title="Stabilize", items=["Fix data and training gaps", "Short daily updates", "Sponsor on the floor"]),
                           dict(label="Week 6", title="Exit hypercare", items=["No critical issues open", "Old tools read-only", "Hand over to champions"])])),
  dict(step=13, type="stack", title="Three levels of adoption measures", caption="Click each layer, from the bottom up: each level depends on the one below it.",
       config=dict(top_label="Business case benefits", layers=[
        dict(label="Usage", text="People work in the new system: transactions entered there, side spreadsheets closed, active users."),
        dict(label="Proficiency", text="People use it well: fewer errors, faster transactions, falling help requests."),
        dict(label="Outcomes", text="The business case shows up: faster quotes, accurate inventory, shorter month-end, measured against a baseline.")])),
  dict(step=16, type="timeline", title="The people side over about 90 days", caption="Click each phase to see its main actions.",
       config=dict(phases=[dict(label="Before go-live", title="Plan", items=["Sponsor, change lead, champions", "Impact and readiness", "Owner huddles and FAQ"]),
                           dict(label="Final 2 weeks", title="Prepare", items=["Role-based training in a sandbox", "Ability checks", "Go / no-go decision"]),
                           dict(label="Weeks 0–6", title="Support", items=["Hypercare and daily stand-ups", "Short daily updates", "Fix irritations"]),
                           dict(label="Days 30–90", title="Sustain", items=["Old tools closed", "30/60/90-day reviews", "Handover to process owners"])])),
 ],
 exam=[
  E("What distinguishes adoption from installation?", ["The system has passed acceptance testing by the vendor", "The new way is how the work is done and benefits show", "Every user has a login and has finished a training course", "The vendor has signed off the project as complete"], 1, "Adoption means the old way is gone, people are proficient and benefits appear."),
  E("Why do business case benefits depend on adoption rather than on go-live?", ["The software licence starts only when users log in", "Benefits come from people working differently", "Vendors invoice the final payment after adoption", "Benefits are counted only when the project closes"], 1, "Savings and speed come from changed work, not from the system existing."),
  E("What is the status of the claim that 70% of change initiatives fail?", ["It is a widely replicated academic finding", "It has no valid empirical evidence behind it", "It applies to ERP projects but not to AI projects", "It was measured by Statistics Canada in 2025"], 1, "Hughes (2011) found no valid, reliable evidence for the figure."),
  E("Which model is most useful for diagnosing where one person is stuck?", ["Lewin's unfreeze, change, refreeze", "ADKAR", "Kotter's eight steps", "A RACI chart"], 1, "ADKAR describes the five outcomes each individual needs, in order."),
  E("In Bridges' model, where does every transition begin?", ["With a new beginning", "With an ending or a loss", "With a sense of real urgency", "With the training plan"], 1, "Transitions start with letting go of the old way."),
  E("A buyer knows the steps for the new purchasing screen, but it freezes on the old warehouse laptop she must use. Which ADKAR element is missing?", ["Knowledge", "Ability", "Desire", "Awareness"], 1, "She knows how but cannot do it in practice because of her equipment: Ability."),
  E("What is a change impact assessment?", ["A forecast of the project's total cost and its payback period", "A list of each group, what changes in its work and how much", "A vendor's report on system performance after go-live", "A survey of how staff feel about the company"], 1, "It identifies who is affected, how, and to what degree."),
  E("Which group usually needs the most change support?", ["A ready group whose work changes a little", "A less ready group whose work changes a lot", "A ready group whose work changes a lot", "A less ready group whose work barely changes"], 1, "High degree of change plus low readiness means the highest risk."),
  E("Who is best placed to sponsor a system change in an SME?", ["The vendor's project manager", "The owner or general manager", "The most technical staff member", "An outside trainer"], 1, "The sponsor needs authority over the people affected and must be visible."),
  E("What makes a good champion?", ["The person who knows the software best", "A respected peer from the area, with protected time", "Whoever has the lightest workload this month", "A manager from a different department who can stay neutral"], 1, "Champions need their peers' trust and time to help."),
  E("Three major changes are landing on the same finance team next quarter. What does this indicate?", ["The team is well prepared for change", "A risk of change saturation; move dates or drop something", "The team should get all three changes done at once to save time", "Finance should be left out of the impact assessment"], 1, "Three or more changes on one group at the same time is a warning sign; move dates or drop something."),
  E("In what order should change communication answer people's questions?", ["What to do, when, then where to get help", "Why, why now and what it means for me, then what to do", "Training dates first, then the business reasons", "Software features first, then the benefits for customers and staff"], 1, "People listen to the how only after the why and the personal impact."),
  E("When is role-based training usually most effective?", ["Two to three months before go-live", "In the final one to two weeks before go-live", "Only after go-live, while doing real work", "At the project kickoff, before configuration"], 1, "Training close to go-live, on real tasks, is remembered."),
  E("Which is a sound go-live practice?", ["Decide the fall-back plan on the day if problems arise", "Agree go/no-go criteria and a fall-back plan in advance", "Keep the old system fully editable for several months", "Let each department choose its own go-live date"], 1, "Criteria and a fall-back agreed in advance prevent improvised rollbacks."),
  E("When should hypercare end?", ["On a fixed date agreed in the vendor contract", "When evidence shows issues have settled", "As soon as the vendor's consultants leave the site", "After the first month-end close, whatever happened"], 1, "Exit criteria are based on issue volumes and confidence, not the calendar."),
  E("Why is it risky to let one team keep its old paper process 'for now'?", ["Paper records are harder to audit at year-end", "The exception tends to become permanent and breaks shared data", "It costs more in printing and storage than running the new system does", "The paper team will fall behind in its training"], 1, "Quiet exceptions become workarounds and leave gaps in the system's data."),
  E("Which is the best way to handle staff fears that an AI tool will replace them?", ["Promise clearly that no job will ever change", "Say what the tool is for and what you plan for roles", "Avoid the subject until the tool is fully adopted", "Tell staff that only the slowest workers have anything to worry about"], 1, "Honest, specific answers build trust; promises you cannot keep destroy it."),
  E("What belongs in a one-page AI acceptable-use policy?", ["The full technical specifications of each AI model in use", "Approved tools, what never to enter, what to review", "A complete list of every AI tool on the market", "The vendor's marketing claims about accuracy and speed"], 1, "A short, plain policy tells people how to use AI safely."),
  E("Which measure tells you about proficiency rather than usage?", ["Number of active users per week", "Error rate on key transactions", "Share of orders entered in the new system", "Number of side spreadsheets still open"], 1, "Errors show how well people use the system, not just whether they use it."),
  E("Six weeks after go-live, a scheduler still keeps her old spreadsheet 'just in case'. What should the change lead do first?", ["Delete the spreadsheet from the shared drive without warning", "Reconcile it with the system, then set a read-only date", "Report her to the owner as resisting the project", "Leave it, since two sources of data are a safe backup"], 1, "Reconcile first so nothing is lost, then close the fallback on an announced date."),
 ],
)

if __name__ == "__main__":
    write(course, "change-adoption", __file__, balance=True, balance_ex=True, lengths=True)
