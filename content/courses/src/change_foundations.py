"""Source for content/courses/change-foundations.json (run: python3 content/courses/src/change_foundations.py).

Change Management course 1 of 3 ("Leading change" path): Change Management Foundations. Draft V1 (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

CASE = "Cedarline Windows &amp; Doors"

M1 = [
step("What organizational change is", 6, f"""
<p>Every business changes all the time: a new customer, a new hire, a price increase. <strong>Organizational change</strong>, in the sense used in this course, is a deliberate shift in how people in the organization work: their processes, systems, structure, roles or behaviour. It is planned, it affects a group of people, and it only succeeds when those people actually work differently.</p>
<h3>Three sizes of change</h3>
<ul><li><strong>Developmental:</strong> improving what you already do. A better quoting template, a tidier warehouse layout. Low disruption, people mostly keep their roles.</li>
<li><strong>Transitional:</strong> moving from a known current state to a defined new state. A new ERP, a move to a new building, merging two departments. The destination is clear; the journey is disruptive.</li>
<li><strong>Transformational:</strong> a fundamental shift in strategy, business model or culture, where the end state is not fully known at the start. Moving from custom orders to selling standard products online, or rebuilding the business around AI. High uncertainty, long duration.</li></ul>
<p>This three-way split is often attributed to Linda Ackerman (1986). The size matters because the effort should match it. A developmental change may need a good explanation and some practice. A transformational change needs sustained leadership over months or years.</p>
<h3>Planned and emergent change</h3>
<p>Some change is <strong>planned</strong>: a project with a start, a plan and a go-live date. Some is <strong>emergent</strong>: it builds up from many small decisions, such as staff quietly adopting an AI tool on their own. Most SME changes are a mix. Change management applies to both: for planned change you lead it; for emergent change you notice it, shape it and set rules around it.</p>
<h3>The people side and the technical side</h3>
<p>Every change has a technical side (the system, the layout, the new process map) and a people side (whether people understand it, want it, can do it and keep doing it). Projects usually plan the technical side carefully. <strong>Change management</strong> is the structured work on the people side, so that the change is adopted and its benefits arrive.</p>
<h3>The example used in this course</h3>
<p>We follow <strong>{CASE}</strong>, a fictional Vancouver manufacturer with 85 staff, through two changes: reorganizing its production supervisors into product-line teams, and replacing spreadsheets and paper with a new ERP system. If you take the course "Leading Technology and AI Adoption" next, you will meet the same company at its ERP go-live.</p>
""", ["Organizational change is a deliberate shift in how a group of people work.",
      "Developmental, transitional and transformational changes need different levels of effort.",
      "Change management is the structured work on the people side of a change."],
 "List three changes your business made in the last two years. Classify each as developmental, transitional or transformational, and note whether it was planned or emergent.",
 "A company is moving from its old accounting package to a defined new ERP with a set go-live date. What type of change is this?",
 ["Transitional", "Developmental", "Transformational", "Emergent"], 0,
 "The current and future states are both defined: a transitional change."),

step("How people experience change", 7, """
<p>Announcing a change does not change people. Each person goes through their own reaction, at their own pace, and a leader who expects instant enthusiasm will mistake normal reactions for resistance.</p>
<h3>The change curve</h3>
<p>Many organizations use a "change curve" to describe the typical emotional path: <strong>shock or denial</strong> ("this won't really happen"), then <strong>frustration or resistance</strong> ("this is a mistake"), a low point of <strong>uncertainty</strong>, then <strong>exploration</strong> ("let me see how it works") and finally <strong>commitment</strong>. The curve is adapted from Elisabeth Kübler-Ross's work on grief, which was not about organizations, so treat it as a useful picture rather than a law. People do not all go through every stage, or in the same order. But a dip in mood and performance after a change is common, and worth planning for.</p>
<h3>Why the dip happens</h3>
<ul><li><strong>Loss of competence:</strong> experts become beginners again.</li>
<li><strong>Loss of control:</strong> the change was decided by someone else.</li>
<li><strong>Uncertainty:</strong> people do not yet know what the change means for them.</li>
<li><strong>Extra effort:</strong> learning while keeping the daily work going.</li></ul>
<h3>What leaders can do at each point</h3>
<ul><li><strong>Early (shock, denial):</strong> explain clearly and repeat; give facts, not slogans.</li>
<li><strong>The dip (frustration, uncertainty):</strong> listen, acknowledge the losses, give support and quick help, and fix real problems people raise.</li>
<li><strong>Climbing out (exploration):</strong> give chances to practise, celebrate early wins, involve people in improving the new way.</li>
<li><strong>Commitment:</strong> recognize the new behaviour and close the old way.</li></ul>
<h3>Different people, different speeds</h3>
<p>Some people are early adopters who want to try anything new; others wait to see whether it works for their colleagues. Neither is wrong. Early adopters make good champions. Cautious people often spot real risks. Plan for both, and do not judge the change by the first week's mood.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Kübler-Ross, E. (1969), <em>On Death and Dying</em>, Macmillan (the origin of the stages later adapted as the organizational "change curve")</li>
</ul>
""", ["People react to change emotionally and at different speeds; the dip after a change is normal.",
      "The change curve is adapted from grief research; use it as a picture, not a law.",
      "Explain early, listen and support in the dip, celebrate wins and recognize commitment."],
 "Think of a change you went through at work. Sketch your own path: when was the low point, and what helped you climb out?",
 "Two weeks after a new system goes live, staff are frustrated and productivity has dipped. What does this most likely mean?",
 ["A normal dip that support and practice can shorten", "The change has failed and should be reversed before it gets worse", "The staff are deliberately resisting the change as a group", "Training was not needed and should be cut back for others"], 0,
 "A temporary dip is expected; support shortens it."),

step("Who does what in a change", 6, f"""
<p>Change fails quietly when everyone assumes someone else is handling the people side. Five roles cover it, even in a business of 20 people.</p>
<table><thead><tr><th>Role</th><th>Who, in an SME</th><th>Main job</th></tr></thead><tbody>
<tr><td>Sponsor</td><td>Owner or general manager</td><td>Authorizes the change, explains why, stays visible, removes barriers</td></tr>
<tr><td>Change lead</td><td>Project manager, operations manager or an advisor, part time</td><td>Plans and runs the people side: impact, communication, training, measures</td></tr>
<tr><td>People managers</td><td>Supervisors and team leads</td><td>Translate the change for their team, coach, notice and raise resistance</td></tr>
<tr><td>Champions</td><td>Respected peers in each area</td><td>Learn early, help colleagues, bring feedback back</td></tr>
<tr><td>Employees</td><td>Everyone affected</td><td>Learn the new way, raise concerns, adopt it</td></tr>
</tbody></table>
<h3>The sponsor cannot delegate visibility</h3>
<p>People judge a change by what the most senior leader does. If the owner announces a new system and is never seen using its reports, staff conclude it is optional. The sponsor can delegate planning to a change lead; they cannot delegate being seen.</p>
<h3>Managers are the main channel</h3>
<p>Employees usually want to hear what a change means for them from their own supervisor. That puts supervisors in a hard spot: they are being changed and leading change at the same time. Brief them first, answer their own questions, and give them the words and facts they need.</p>
<h3>Making roles explicit</h3>
<p>A simple <strong>RACI</strong> chart helps: for each key activity (for example "approve the new process", "train the shipping team", "decide the go-live date"), mark who is <strong>R</strong>esponsible for doing it, who is <strong>A</strong>ccountable (one person), who is <strong>C</strong>onsulted and who is <strong>I</strong>nformed.</p>
<p>At {CASE}, the owner Maria is sponsor, the operations manager is change lead for the supervisor reorganization, each of the four production supervisors is a people manager in the change, and two experienced lead hands act as champions.</p>
""", ["Five roles: sponsor, change lead, people managers, champions and employees.",
      "The sponsor can delegate planning but not visibility.",
      "Supervisors are the main channel; brief them first and use a RACI to make roles explicit."],
 "Draw a RACI for three key activities in your next change. Check that each activity has exactly one person accountable.",
 "Why should supervisors be briefed before their teams?",
 ["Teams ask them first, so they need answers ready", "They must formally approve the change before it goes ahead", "Employment law requires managers to be told first", "It keeps the change confidential for a few more weeks"], 0,
 "Employees ask their supervisor first; supervisors need answers ready."),
]

M2 = [
step("Lewin and Kotter: change at the organizational level", 8, f"""
<p>Two of the best-known models look at change from the organization's point of view: what leaders must do to move the whole business.</p>
<h3>Lewin: unfreeze, change, refreeze</h3>
<p>The three-step idea is usually attributed to the psychologist Kurt Lewin, although historians note that he wrote little about it in this form and the neat three-step version was largely built by later writers. The idea is still useful:</p>
<ul><li><strong>Unfreeze:</strong> make it clear the current way can no longer continue. Share the data, the customer complaints, the risk.</li>
<li><strong>Change:</strong> move to the new way with support, training and involvement.</li>
<li><strong>Refreeze:</strong> make the new way the norm: new procedures, measures and habits, and the old way closed.</li></ul>
<p>Its value is in the two ends that projects often skip: building the case for change before starting, and locking the change in after it.</p>
<h3>Kotter's eight steps</h3>
<p>John Kotter's 1995 <em>Harvard Business Review</em> article (March–April issue) described eight steps, drawn from his observation of companies trying to transform themselves:</p>
<ol><li>Establish a sense of urgency.</li>
<li>Form a powerful guiding coalition.</li>
<li>Create a vision.</li>
<li>Communicate the vision.</li>
<li>Empower others to act on the vision.</li>
<li>Plan for and create short-term wins.</li>
<li>Consolidate improvements and produce still more change.</li>
<li>Institutionalize new approaches.</li></ol>
<p>Kotter's main warning was that skipping steps creates only an illusion of speed. Leaders who declare victory too early, after the first wins, often see the change slide back.</p>
<h3>Applying them in an SME</h3>
<p>In a business of 85 people, the "guiding coalition" may be the owner, the operations manager and two respected supervisors; the "vision" may be one paragraph; "institutionalizing" may mean updating the job descriptions and the weekly meeting agenda. The steps still apply, just at a smaller scale. The figure below lets you step through Kotter's eight steps.</p>
<p>At {CASE}, Maria "unfroze" the supervisor reorganization by sharing late-delivery figures by product line at a team meeting, showing that no single supervisor owned any customer's order from start to finish.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Kotter, J. P. (1995), <a href="https://hbr.org/1995/03/leading-change-why-transformation-efforts-fail-2" rel="noopener">Leading change: why transformation efforts fail</a>, <em>Harvard Business Review</em></li>
<li>Cummings, S., Bridgman, T. and Brown, K. G. (2016), <a href="https://doi.org/10.1177/0018726715577707" rel="noopener">Unfreezing change as three steps: rethinking Kurt Lewin's legacy for change management</a>, <em>Human Relations</em>, 69(1)</li>
</ul>
""", ["Lewin: unfreeze the old way, change, then refreeze the new way; the ends are what projects skip.",
      "Kotter: eight leadership steps from urgency to institutionalizing new approaches.",
      "Both apply in an SME at a smaller scale; declaring victory too early lets change slide back."],
 "For your next change, write one sentence for each of Kotter's first four steps: the urgency, who is in the guiding coalition, the vision and how you will communicate it.",
 "According to Kotter, what often happens when leaders declare victory after the first short-term wins?",
 ["The change slides back before it is anchored", "Staff immediately ask for more change to follow", "The guiding coalition grows too large to manage well", "The vision has to be rewritten from the very start"], 0,
 "Kotter warned that declaring victory too soon lets old habits return."),

step("ADKAR and Bridges: change at the individual level", 8, f"""
<p>Organizations do not change; people do. Two models look at change from the individual's point of view.</p>
<h3>The Prosci ADKAR<sup>®</sup> Model</h3>
<p>Developed by Jeff Hiatt, founder of Prosci, ADKAR names five outcomes a person needs, in order:</p>
<ul><li><strong>Awareness</strong> of why the change is needed.</li>
<li><strong>Desire</strong> to support and take part in it.</li>
<li><strong>Knowledge</strong> of how to change.</li>
<li><strong>Ability</strong> to do it in practice.</li>
<li><strong>Reinforcement</strong> to keep it going.</li></ul>
<p>The order matters. Training (knowledge) is wasted on someone who does not see why the change is needed (awareness) or does not want it (desire). When a person is stuck, find the first missing element and work on that. This makes ADKAR a strong diagnostic tool for a supervisor talking with one person.</p>
<h3>Bridges: change versus transition</h3>
<p>William Bridges distinguished <strong>change</strong>, the external event (a new structure on Monday), from <strong>transition</strong>, the inner process people go through to come to terms with it. Transition has three phases:</p>
<ul><li><strong>Ending, losing, letting go:</strong> people give up something: a familiar boss, a way of working, a sense of being the expert.</li>
<li><strong>The neutral zone:</strong> the old is gone but the new does not feel natural yet. Confusing and uncomfortable, but also a time when people are open to new ideas.</li>
<li><strong>The new beginning:</strong> people develop a new identity and energy in the new way.</li></ul>
<p>Bridges' key insight: transitions start with an ending. Leaders who talk only about the exciting future and never acknowledge what people are losing make the transition longer.</p>
<h3>Using them together</h3>
<p>Use Bridges to understand the emotional journey of a group and plan for losses; use ADKAR to diagnose one person and decide what help they need next.</p>
<p>At {CASE}, two supervisors lost their status as "the person who runs half the floor" in the move to product-line teams. Maria acknowledged that openly at the announcement, thanked them for years of holding the floor together and explained their new roles, which shortened the neutral zone.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Prosci, <a href="https://www.prosci.com/methodology/adkar" rel="noopener">The Prosci ADKAR<sup>®</sup> Model</a> (developed by Jeff Hiatt)</li>
<li>Bridges, W. and Bridges, S. (2017), <em>Managing Transitions: Making the Most of Change</em>, 4th edition, Da Capo Lifelong Books</li>
</ul>
<p class="muted" style="font-size:14px">ADKAR<sup>®</sup> is a registered trademark of Prosci, Inc. This course describes the models for education only and is not affiliated with or endorsed by Prosci, John Kotter or his firm, or McKinsey &amp; Company.</p>
""", ["ADKAR: Awareness, Desire, Knowledge, Ability, Reinforcement, in that order; fix the first missing one.",
      "Bridges: change is the event, transition is the inner journey: ending, neutral zone, new beginning.",
      "Use Bridges for a group's emotional journey and ADKAR to diagnose one person."],
 "Pick one person affected by a current change. Which ADKAR element are they missing first, and what is one action that would address it?",
 "In Bridges' model, what is the neutral zone?",
 ["The time after the old way ends, before the new feels natural", "The quiet phase before a change is announced to any staff", "A neutral third party brought in to mediate resistance", "The final phase, when the change is complete and stable"], 0,
 "It is the in-between time after the ending and before the new beginning."),

step("McKinsey 7-S and choosing a model", 7, f"""
<p>The models so far focus on the steps of change and the people going through it. The <strong>McKinsey 7-S framework</strong>, described by Waterman, Peters and Phillips in 1980, looks at what else in the organization must change for a change to hold. It names seven interconnected elements:</p>
<ul><li><strong>Strategy:</strong> the plan to win.</li>
<li><strong>Structure:</strong> who reports to whom, how work is divided.</li>
<li><strong>Systems:</strong> the processes and tools: ERP, scheduling, pay, reporting.</li>
<li><strong>Shared values:</strong> what the organization believes in and rewards.</li>
<li><strong>Style:</strong> how leaders actually behave.</li>
<li><strong>Staff:</strong> the people, and how they are hired and developed.</li>
<li><strong>Skills:</strong> what the organization is good at.</li></ul>
<p>The first three are sometimes called the "hard" elements and the last four the "soft" ones. The point is alignment: change one element and the others must fit. A new product-line structure with old systems that still report by department, or a new ERP with a leadership style that never looks at its data, will pull the change back.</p>
<h3>Which model to use when</h3>
<table><thead><tr><th>Your question</th><th>Reach for</th></tr></thead><tbody>
<tr><td>What must leaders do, in what order?</td><td>Kotter</td></tr>
<tr><td>Have we built the case, and have we locked it in?</td><td>Lewin</td></tr>
<tr><td>Why is this person not changing?</td><td>ADKAR</td></tr>
<tr><td>What are people losing, and how do we help them through?</td><td>Bridges</td></tr>
<tr><td>What else in the organization must change to fit?</td><td>7-S</td></tr>
</tbody></table>
<p>No model is complete, and you do not need to pick one forever. Experienced change leads use several as checklists, each for the question it answers best. The first lab after this lesson asks you to match situations to the model that helps most; the second lets you check your own organization's alignment across the seven elements.</p>
<p>At {CASE}, a 7-S check before the reorganization found that the bonus scheme (systems) still rewarded each supervisor for their old department's output. It was changed to reward on-time delivery by product line before the new teams started.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Waterman, R. H., Peters, T. J. and Phillips, J. R. (1980), Structure is not organization, <em>Business Horizons</em>, 23(3), 14–26</li>
</ul>
<p class="muted" style="font-size:14px">This course describes the McKinsey 7-S framework for education only and is not affiliated with or endorsed by McKinsey &amp; Company.</p>
""", ["7-S names seven connected elements: strategy, structure, systems, shared values, style, staff and skills.",
      "A change holds only when the other elements are realigned to fit it.",
      "Choose the model by the question you are asking; use several as checklists."],
 "Score your organization 1 to 5 on how well each of the 7-S elements supports your next change. Which element is most out of line?",
 "A new team structure is introduced, but the bonus scheme still rewards the old departments. Which model best highlights this problem?",
 ["McKinsey 7-S", "ADKAR", "Bridges", "Lewin's three steps"], 0,
 "7-S checks that systems such as pay align with the new structure."),
]

M3 = [
step("Assess the impact", 7, f"""
<p>Before planning communication or training, find out who is affected and how much. A <strong>change impact assessment</strong> lists each group, what changes for them and how big the change is.</p>
<h3>What to look at</h3>
<p>For each group ask what changes in their <strong>processes</strong>, <strong>tools and systems</strong>, <strong>roles and responsibilities</strong>, <strong>skills</strong>, <strong>reporting lines</strong>, <strong>performance measures</strong> and <strong>location or hours</strong>. Then rate the degree of change from 1 (small) to 5 (large).</p>
<h3>Hidden impacts</h3>
<ul><li><strong>Loss of status or expertise:</strong> the person who knew the old system best.</li>
<li><strong>Changes in visibility:</strong> work that was invisible becomes measured.</li>
<li><strong>Knock-on groups:</strong> customers, suppliers, the bookkeeper who receives different reports.</li></ul>
<h3>An example</h3>
<table><thead><tr><th>Group at {CASE}</th><th>What changes in the reorganization</th><th>Degree</th></tr></thead><tbody>
<tr><td>Production supervisors</td><td>From one department each to one product line each, end to end; new measures</td><td>5</td></tr>
<tr><td>Lead hands</td><td>Report to a new supervisor; some move between areas</td><td>4</td></tr>
<tr><td>Assemblers</td><td>New supervisor for some; same tasks</td><td>2</td></tr>
<tr><td>Customer service</td><td>One supervisor to call per product line</td><td>3</td></tr>
<tr><td>Customers</td><td>Clearer contact for order status</td><td>1</td></tr>
</tbody></table>
<h3>Using the result</h3>
<p>The groups with the largest degree of change need the most communication, involvement and support. Groups barely affected still need to know what is happening, so they do not hear it first as a rumour. Keep the assessment as a living table and update it as the design changes.</p>
""", ["A change impact assessment lists each group, what changes for them and how much.",
      "Look at processes, tools, roles, skills, reporting, measures and location; watch for hidden impacts.",
      "Focus support where the degree of change is highest; keep everyone informed."],
 "Write an impact table for your next change with at least five groups, including one outside the company.",
 "Why include customers or suppliers in an impact assessment?",
 ["The change can affect them, and they should not be surprised", "They must formally approve any internal change in advance", "They usually pay for part of the change management work", "It is a formal requirement for ISO 9001 certification"], 0,
 "Knock-on groups outside the business are often forgotten until something goes wrong."),

step("Readiness and culture", 7, """
<p>The same change can succeed in one company and fail in another because of where each starts. <strong>Change readiness</strong> is how prepared an organization, team or person is to take on a change now.</p>
<h3>Signs of readiness</h3>
<ul><li>A sponsor who is committed and visible.</li>
<li>A shared understanding that the current way cannot continue.</li>
<li>People with time and energy to spare, not already stretched by other changes.</li>
<li>Trust in leaders, built on how past changes were handled.</li>
<li>Managers who are willing and able to lead their teams through it.</li></ul>
<h3>History matters</h3>
<p>Staff remember the last change. If a new system was dropped halfway through, or promises about job security were broken, the next change starts with doubt. Ask directly: "What happened last time, and what would make this time different?" Then say openly what you are doing differently.</p>
<h3>Culture</h3>
<p>Culture is "how things are really done around here": what gets rewarded, what gets ignored, how mistakes are treated, who makes decisions. A change that goes against the culture needs much more effort. In a company where the owner makes every decision, a change that asks supervisors to make their own decisions will stall unless the owner visibly lets go.</p>
<h3>How to check readiness</h3>
<p>Short conversations with supervisors and a few employees from each affected group tell you most of what you need. A simple survey can add numbers: rate statements like "I understand why this change is needed" or "I have time to learn the new way" from 1 to 5. Repeat before key milestones to see whether readiness is rising.</p>
<h3>What to do with low readiness</h3>
<p>Low readiness is not a reason to cancel. It tells you where to work first: build the case for change, free up time, repair trust, or change the timing. Proceeding without addressing it is the real risk.</p>
""", ["Readiness depends on the sponsor, a shared case for change, capacity, trust and capable managers.",
      "Past changes and culture shape how the next one will be received.",
      "Check readiness with conversations and simple surveys; low readiness shows where to work first."],
 "Ask three people in your business: 'What happened with the last big change here, and what would make the next one go better?' Note the themes.",
 "Staff are doubtful about a new change because the last system was abandoned halfway through. What is the best response?",
 ["Acknowledge what happened and say what is different this time", "Avoid mentioning the last system so it is forgotten", "Wait until the most doubtful staff have left the company", "Announce that this change will be the last one for many years"], 0,
 "Naming the past openly and showing what is different rebuilds trust."),

step("Too much change at once", 6, f"""
<p>In a small business the same few people carry every initiative. When too many changes land on them at the same time, each one gets less attention, people become tired and cynical, and none of the changes is adopted well. This is called <strong>change saturation</strong> or change fatigue.</p>
<h3>Spot it</h3>
<p>List every change planned for the next six to twelve months: systems, structure, processes, new products, new customers, a move, even a big audit. For each, note which groups it affects and when the heaviest work falls on them. A simple grid of groups by months, with each change marked, quickly shows hot spots where one team carries three or four changes in the same quarter.</p>
<h3>Signs it is already happening</h3>
<ul><li>"Here we go again" reactions to every announcement.</li>
<li>Deadlines slipping on several projects at once.</li>
<li>Old ways creeping back after earlier changes.</li>
<li>Rising absence or turnover in the busiest teams.</li></ul>
<h3>What to do</h3>
<ul><li><strong>Prioritize:</strong> rank changes by business value and urgency. Some can wait.</li>
<li><strong>Sequence:</strong> stagger heavy phases so one group is not testing a system, reorganizing and onboarding a big customer in the same month.</li>
<li><strong>Combine:</strong> where two changes touch the same people, consider one combined message and training plan.</li>
<li><strong>Finish before starting:</strong> make sure one change is reinforced before the next begins.</li></ul>
<p>At {CASE}, the owner planned the supervisor reorganization, the ERP go-live and a move of the paint line in the same few months. Mapping them showed the production supervisors would carry all three in the same few weeks around the March ERP go-live. The paint line move was pushed to the autumn, and the reorganization went first so the new product-line supervisors could lead their teams through the ERP go-live.</p>
<p>The lab after this lesson asks you to place a list of planned changes on a grid of value against effort to decide what goes first.</p>
""", ["Change saturation happens when too many changes land on the same people at once.",
      "Map planned changes by group and month to find hot spots.",
      "Prioritize, sequence, combine and finish one change before starting the next."],
 "List every change planned for your business in the next six months and the groups each affects. Mark any group carrying three or more at once.",
 "Mapping planned changes shows one team carrying three heavy changes in the same quarter. What is the best response?",
 ["Re-sequence or postpone some changes", "Ask the team to work overtime for the quarter", "Cut training to save the team's time", "Keep the plan and rely on the team's commitment"], 0,
 "Sequencing protects the team's capacity to adopt each change well."),
]

M4 = [
step("Communicate the change", 7, """
<p>Communication is not one announcement. It is a series of conversations that answer people's questions, in the order they ask them, through people they trust.</p>
<h3>Answer the real questions</h3>
<ol><li>Why are we changing, and why now?</li>
<li>What will be different?</li>
<li>What does it mean for me: my job, my hours, my team?</li>
<li>What do I need to do, and when?</li>
<li>Where can I get help or raise a concern?</li></ol>
<p>People will not listen to the "what to do" until the first three are answered.</p>
<h3>Right messenger</h3>
<p>The sponsor explains the business reasons. The direct supervisor explains what it means for each team. Specialists explain how. Mixing these up, for example a consultant announcing a reorganization, undermines the message.</p>
<h3>Repeat, through several channels</h3>
<p>In a small business, face-to-face beats email: a short meeting, a talk on the floor, a slot in the weekly huddle. Back it up with a written summary and an FAQ for people who missed it. Repeat the core message over weeks; the first time, many people hear only that something is changing.</p>
<h3>Make it two-way</h3>
<p>Ask for questions and concerns, and show what was done with them. Unanswered questions turn into rumours. If you do not know an answer yet, say so and say when you will know.</p>
<h3>Be honest</h3>
<p>Say what will be hard and what is not yet decided. People forgive difficulty they were warned about; they do not forgive being misled. Never promise "nobody's job will change" unless you are sure.</p>
<p>The course "Stakeholders, Communication and Resistance" goes deeper into messages, channels and difficult conversations.</p>
""", ["Answer why, what changes and what it means for me before what to do.",
      "The sponsor explains why, supervisors explain the team impact, specialists explain how.",
      "Repeat face to face and in writing, make it two-way and be honest about what is hard."],
 "Write the five answers for your next change in plain language, and note who will deliver each one.",
 "Who is usually the best person to explain the business reasons for a major change?",
 ["The sponsor, usually the owner or general manager", "An outside consultant hired for the project", "The IT administrator who configures the new system", "A new hire, who can see the business with fresh eyes"], 0,
 "The business case carries most weight from the most senior leader."),

step("Make it stick", 7, f"""
<p>A change is not done when it starts; it is done when the new way has become normal and nobody goes back. This is Lewin's "refreeze", Kotter's "institutionalize" and ADKAR's "reinforcement". It is also the step most often skipped, because attention moves on to the next project.</p>
<h3>Why changes slide back</h3>
<ul><li>The old way is still available and feels easier under pressure.</li>
<li>Measures, bonuses and meetings still reward the old way.</li>
<li>Leaders stop paying attention.</li>
<li>New hires are trained by colleagues who use workarounds.</li></ul>
<h3>Ways to reinforce</h3>
<ul><li><strong>Close the old way</strong> on an announced date: archive old files, remove old forms.</li>
<li><strong>Align the system around it:</strong> job descriptions, measures, bonuses and meeting agendas match the new way (the 7-S idea again).</li>
<li><strong>Recognize</strong> people who adopt the new way, publicly and specifically.</li>
<li><strong>Keep leaders looking:</strong> the sponsor asks about the new measures in every review for months.</li>
<li><strong>Fix what makes it hard:</strong> act on feedback so the new way is also the easier way.</li>
<li><strong>Onboard new people</strong> into the new way from day one.</li></ul>
<h3>Culture changes last</h3>
<p>You cannot announce a new culture. Culture follows repeated behaviour that is rewarded. When the new way has worked long enough and been rewarded consistently, it becomes "how we do things here".</p>
<p>At {CASE}, six months after the reorganization the weekly production meeting is run by product line, the supervisors' bonus is based on product-line delivery, and new supervisors are hired into product-line roles. Nobody remembers the old department structure as the normal way.</p>
""", ["Changes slide back when the old way stays open and measures still reward it.",
      "Reinforce by closing the old way, aligning measures and rewards, recognizing people and keeping leaders engaged.",
      "Culture changes last, after the new behaviour has been repeated and rewarded."],
 "For a change you made last year, check: is the old way still available somewhere? Do measures and meetings reflect the new way?",
 "Why do changes often slide back months after they were introduced?",
 ["The old way stays available and measures still reward it", "Staff naturally forget most of their training after six months", "Software always needs to be replaced or upgraded after a year", "The sponsor must formally approve the change again each year"], 0,
 "Without reinforcement, the easier old habits return."),

step("Measure success and write your change charter", 7, f"""
<p>How will you know the change worked? Decide before you start, and measure at three levels.</p>
<ul><li><strong>Adoption:</strong> are people working the new way? (Share of work done in the new process, old tools still in use.)</li>
<li><strong>Proficiency:</strong> are they doing it well? (Errors, time per task, help requests.)</li>
<li><strong>Outcomes:</strong> did the business result arrive? (On-time delivery, cost, quality, customer satisfaction, compared with a baseline taken before the change.)</li></ul>
<p>Report by group, not just as an average, and review at regular points: for example 30, 60 and 90 days after the change starts.</p>
<h3>A change charter on one page</h3>
<p>A change charter pulls the foundations of this course together. It is the first document of any change and the one the sponsor signs.</p>
<ol><li><strong>The change:</strong> what is changing, its type (developmental, transitional, transformational) and timing.</li>
<li><strong>Why:</strong> the case for change and why now.</li>
<li><strong>Vision:</strong> what will be different when it is done, in two or three sentences.</li>
<li><strong>Roles:</strong> sponsor, change lead, managers, champions.</li>
<li><strong>Who is affected:</strong> the impact table, with degree of change.</li>
<li><strong>Readiness and risks:</strong> weak points, history, other changes competing for the same people.</li>
<li><strong>Approach:</strong> which models you will use as checklists, and the main communication, training and reinforcement steps.</li>
<li><strong>Measures:</strong> adoption, proficiency and outcome measures, with baselines and review dates.</li></ol>
<p>The {CASE} reorganization charter fitted on one page: product-line teams to cut late deliveries; Maria as sponsor; the operations manager as change lead; supervisors and lead hands most affected; the bonus scheme and meeting agenda aligned; on-time delivery by product line measured monthly against the last six months' baseline.</p>
<p>Next in the "Leading change" path: "Leading Technology and AI Adoption" applies these foundations to a system go-live, and "Stakeholders, Communication and Resistance" goes deeper into the people you need on side.</p>
""", ["Measure adoption, proficiency and outcomes, against a baseline, by group.",
      "Review at regular points such as 30, 60 and 90 days.",
      "A one-page change charter sets out the change, why, vision, roles, impact, readiness, approach and measures."],
 "Write a one-page change charter for your next change using the eight headings. Leave blanks where you do not yet know; those are your next actions.",
 "Why take a baseline measure before a change starts?",
 ["So the outcome can be compared with how things were before", "Because a baseline is needed to set staff bonuses for the year", "So the change can be cancelled quickly if early results are poor", "Because most software cannot produce reports without a baseline"], 0,
 "Without a baseline, nobody can show whether the outcome improved."),
]

SCEN = dict(
 start="announce",
 curve_title="Projected commitment after the change starts", curve_from_start=True, curve_start="start", curve_you="Your team's projected commitment", curve_ref="A well-led reorganization",
 outcome_label="Outcome · 12 weeks after the change",
 meters=[dict(key="adoption", label="Commitment outlook", unit="%", start=40, floor=10),
         dict(key="trust", label="Trust in leaders", unit="/100", start=40)],
 nodes={
  "announce": dict(week="Week −4", title="Announcing the reorganization",
   text="Cedarline is moving from four department supervisors to four product-line supervisors, each owning orders from start to finish. Maria asks how to announce it.",
   choices=[
    dict(label="A memo on the notice board with the new organization chart.", next="losses", fx=dict(adoption=-6, trust=-8),
         why="A chart shows the what, not the why. People fill the gap with rumours about who is being demoted."),
    dict(label="Maria meets the supervisors first, then the whole floor, sharing late-delivery figures and explaining why product lines fix them.", next="losses", fx=dict(adoption=9, trust=10),
         why="Supervisors hear it first and can answer their teams; the figures build the case for change (Lewin's unfreeze, Kotter's urgency)."),
    dict(label="Wait until the new structure starts, to avoid weeks of worry.", next="losses", fx=dict(adoption=-9, trust=-10),
         why="It leaks anyway. Staff learn it from rumours and conclude leaders hid it from them."),
   ]),
  "losses": dict(week="Week −3", title="Two supervisors lose status",
   text="Two long-serving supervisors each ran half the floor. In the new structure they lead one product line like everyone else. Both are quiet and unhappy.",
   choices=[
    dict(label="Tell them that their pay is unchanged, so nothing important has changed.", next="coalition", fx=dict(adoption=-4, trust=-6),
         why="Pay is not the loss they feel; status and identity are. Denying the loss makes it last longer."),
    dict(label="Maria meets each privately, acknowledges what they are giving up, thanks them, and asks them to mentor the two newer supervisors.", next="coalition", fx=dict(adoption=8, trust=10),
         why="Acknowledging the ending (Bridges) and giving a valued new role shortens the neutral zone."),
    dict(label="Leave them to adjust; they are professionals.", next="coalition", fx=dict(adoption=-5, trust=-4),
         why="Unspoken losses come out as quiet resistance their crews pick up on."),
   ]),
  "coalition": dict(week="Week −2", title="The bonus scheme",
   text="The operations manager points out that supervisors' bonuses still reward their old department's output.",
   choices=[
    dict(label="Change the bonus to on-time delivery by product line before the new teams start.", next="dip", fx=dict(adoption=10, trust=4),
         why="Aligning systems and rewards with the new structure (7-S) removes a reason to keep working the old way."),
    dict(label="Leave the bonus until year-end to avoid another change now.", next="dip", fx=dict(adoption=-8, trust=-2),
         why="People follow what they are paid for. Supervisors keep optimizing their old department."),
    dict(label="Remove supervisor bonuses entirely to keep things simple.", next="dip", fx=dict(adoption=-4, trust=-10),
         why="A surprise loss of pay on top of a reorganization damages trust and adds a new grievance."),
   ]),
  "dip": dict(week="Week +2", title="The dip",
   text="Two weeks in, deliveries are slightly worse, lead hands are confused about who to ask, and the mood is low.",
   choices=[
    dict(label="Hold a short daily stand-up per product line for a month, clarify who to ask for what, and fix the questions raised each day.", next="sustain", fx=dict(adoption=10, trust=8),
         why="The dip is normal. Visible support and quick fixes shorten it, and people see their concerns acted on."),
    dict(label="Announce that the reorganization is under review.", next="sustain", fx=dict(adoption=-12, trust=-6),
         why="Signalling a possible reversal during the normal dip tells everyone to wait it out."),
    dict(label="Remind everyone in an email that the change is final and results are expected.", next="sustain", fx=dict(adoption=-3, trust=-6),
         why="Pressure without support deepens the dip and does not answer anyone's questions."),
   ]),
  "sustain": dict(week="Week +10", title="Making it stick",
   text="Deliveries are improving, but the weekly production meeting is still run department by department, as it always was.",
   choices=[
    dict(label="Run the meeting by product line, using the new measures, and recognize the first line to hit its delivery target.", next=None, fx=dict(adoption=10, trust=5),
         why="Routines and recognition anchor the new structure (Lewin's refreeze, Kotter's institutionalize)."),
    dict(label="Keep the old meeting format; it works.", next=None, fx=dict(adoption=-8, trust=0),
         why="The old structure lives on in the meeting, and people drift back to department thinking."),
    dict(label="Declare the reorganization a success and move on to the ERP project.", next=None, fx=dict(adoption=-5, trust=0),
         why="Declaring victory before the change is anchored lets it slide back, as Kotter warned."),
   ]),
 },
 endings=[
  dict(min=80, title="Committed", text="Product-line teams are how Cedarline works now. On-time delivery has improved, supervisors own their lines, and the business is ready for its ERP go-live."),
  dict(min=65, title="Accepted, not yet embedded", text="The new structure works on paper, but old habits remain in meetings and rewards. Expect slippage unless reinforcement continues."),
  dict(min=0, title="Structure changed, behaviour not", text="The organization chart changed, but people still work the old way and trust has dropped. Try again with different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in SME change, not measured values.",
)

course = dict(
 id="change-management-foundations",
 title="Change Management Foundations",
 tagline="Understand how organizations and people change, apply the main change models and lead a change that sticks.",
 summary=("A practical introduction to change management for owners, managers and supervisors in small and mid-sized businesses. "
          "You will learn what organizational change is, how people experience it, who does what, and how to use the Lewin, Kotter, "
          "ADKAR, Bridges and McKinsey 7-S models as practical checklists. You will assess impact, readiness and change overload, "
          "communicate and reinforce a change, and write a one-page change charter. A fictional Vancouver manufacturer's "
          "reorganization runs through every module."),
 audience=["Owners and general managers about to lead a change",
           "Managers and supervisors who must lead their teams through change",
           "Project managers who want to add the people side to their projects",
           "Anyone new to change management who wants a practical foundation"],
 outcomes=["Classify a change and explain how people typically experience it",
           "Set out the roles of sponsor, change lead, managers, champions and employees",
           "Apply the Lewin, Kotter, ADKAR, Bridges and 7-S models to a real change",
           "Assess change impact, readiness and saturation",
           "Plan communication and reinforcement so a change sticks",
           "Write a one-page change charter with measures"],
 modules=[
  dict(title="Understanding Change", summary="What organizational change is, how people experience it and who does what.", steps=M1),
  dict(title="The Main Change Models", summary="Lewin and Kotter at the organizational level, ADKAR and Bridges at the individual level, and McKinsey 7-S.", steps=M2),
  dict(title="Assess Before You Act", summary="Impact assessment, readiness and culture, and change saturation.", steps=M3),
  dict(title="Communicate, Reinforce and Measure", summary="Communication, making change stick, measures and a one-page change charter.", steps=M4),
 ],
 labs=[
  dict(id="cf-which-model", type="classify", title="Which model helps most?", after_step=6,
       intro="Eight situations at Cedarline Windows & Doors (the course's fictional case company). For each, choose the model that best answers the question being asked, then check your answers.",
       config=dict(categories=["Lewin", "Kotter", "ADKAR", "Bridges", "McKinsey 7-S"], items=[
        dict(text="The owner wants to know what leadership actions to take, and in what order, over the next year.", answer=1, why="Kotter's eight steps set out leadership actions in sequence."),
        dict(text="One lead hand still will not use the new job board, and his supervisor wants to know why.", answer=2, why="ADKAR diagnoses where one individual is stuck."),
        dict(text="Staff seem to be mourning the old way of working, even though they agree with the change.", answer=3, why="Bridges explains transitions as starting with an ending or loss."),
        dict(text="The new team structure is in place, but bonuses and reports still follow the old departments.", answer=4, why="7-S checks that systems and rewards align with the new structure."),
        dict(text="Leaders want a simple check: did we build the case for change before starting, and did we lock the new way in afterwards?", answer=0, why="Lewin's unfreeze and refreeze are exactly those two checks."),
        dict(text="The owner asks what leaders should do first, before forming a team or writing a vision.", answer=1, why="Kotter's sequence starts with establishing a sense of urgency."),
        dict(text="A scheduler understands the change and wants it, but cannot yet use the new planning board at normal speed.", answer=2, why="ADKAR: knowledge is there, ability is missing."),
        dict(text="Leaders want a quick check of which parts of the organization must change to fit a new strategy.", answer=4, why="7-S looks across strategy, structure, systems, values, style, staff and skills."),
       ])),
  dict(id="cf-7s-check", type="assessment", title="7-S alignment check", after_step=6,
       intro="Score how well each of the seven elements of your organization supports a change you are planning. Elements scored 1 or 2 are where the change is most likely to be pulled back.",
       config=dict(scale=["Works against it", "Weak", "Neutral", "Supports it", "Strongly supports it"], dimensions=[
        dict(name="Strategy", question="The change clearly serves the business strategy.", low="Write down how the change serves the strategy; if you cannot, question the change.", high="Use the strategic link in every explanation of why."),
        dict(name="Structure", question="Reporting lines and team design fit the new way of working.", low="Adjust reporting lines or team boundaries before the change starts.", high="Keep the structure stable while people adjust."),
        dict(name="Systems", question="Processes, tools, pay and reports support the new way.", low="Change measures, bonuses and reports so they reward the new way.", high="Review systems again after go-live for leftovers."),
        dict(name="Shared values", question="The change fits what the company believes in and rewards.", low="Explain the change in terms of values people already hold, or address the conflict openly.", high="Point to the values in your communication."),
        dict(name="Style", question="Leaders behave in ways that model the change.", low="Agree specific behaviours leaders will show, starting with the sponsor.", high="Make leaders' support visible at key moments."),
        dict(name="Staff", question="You have the right people, and hiring and onboarding fit the new way.", low="Plan who will fill new roles and update onboarding.", high="Use new hires to reinforce the new way."),
        dict(name="Skills", question="People have, or can quickly gain, the skills the change needs.", low="Plan role-based training and practice time.", high="Use skilled people as champions and coaches."),
       ])),
  dict(id="cf-change-priority", type="matrix", title="Which changes go first?", after_step=9,
       intro="Cedarline has seven changes planned for the next year. Rate each by the effort it puts on people and its value to the business to decide which to sequence first.",
       config=dict(x="Effort on people", y="Business value", x_low="low", x_high="high", y_low="low", y_high="high",
                   quadrants=dict(top_left="Do first", top_right="Plan carefully and sequence", bottom_left="Fit in where capacity allows", bottom_right="Postpone or drop"),
                   items=[dict(name="Supervisor reorganization", x=4, y=5), dict(name="ERP go-live", x=5, y=5), dict(name="Paint line move", x=4, y=2),
                          dict(name="New quoting template", x=1, y=4), dict(name="Office desk reshuffle", x=2, y=1),
                          dict(name="AI quoting assistant pilot", x=2, y=4), dict(name="New uniform supplier", x=1, y=1)])),
  dict(id="cf-reorg-sim", type="scenario", title="Lead the Cedarline reorganization", after_step=11,
       intro="You advise Maria, the owner of Cedarline Windows & Doors, a fictional Vancouver manufacturer, through a move from department supervisors to product-line teams. Make five decisions and watch their effect on commitment and trust.",
       config=SCEN),
 ],
 figures=[
  dict(step=2, type="timeline", title="A typical change curve", caption="Click each stage to see what helps. Not everyone goes through every stage, or in this order.",
       config=dict(phases=[dict(label="Stage 1", title="Shock or denial", items=["Explain clearly", "Repeat the facts", "Answer early questions"]),
                           dict(label="Stage 2", title="Frustration and uncertainty", items=["Listen", "Acknowledge losses", "Fix real problems"]),
                           dict(label="Stage 3", title="Exploration", items=["Practice time", "Early wins", "Involve people"]),
                           dict(label="Stage 4", title="Commitment", items=["Recognize the new way", "Close the old way", "Share results"])])),
  dict(step=4, type="flow", title="Kotter's eight steps (1995)", caption="Click each step for a one-line SME example.",
       config=dict(steps=[dict(label="Urgency", text="Share late-delivery figures by product line."),
                          dict(label="Coalition", text="Owner, operations manager and two respected supervisors."),
                          dict(label="Vision", text="One paragraph: each product line owned end to end."),
                          dict(label="Communicate", text="Owner huddles, supervisor briefings, a one-page FAQ."),
                          dict(label="Empower", text="Remove barriers such as old bonus rules."),
                          dict(label="Short-term wins", text="First product line to hit its delivery target, celebrated."),
                          dict(label="Consolidate", text="Use the wins to tackle the next process issues."),
                          dict(label="Institutionalize", text="Job descriptions, meetings and bonuses on the new structure.")])),
  dict(step=5, type="flow", title="ADKAR: five outcomes, in order", caption="Click each element. Work on the first one that is missing.",
       config=dict(steps=[dict(label="Awareness", text="Understands why the change is needed."),
                          dict(label="Desire", text="Chooses to support and take part."),
                          dict(label="Knowledge", text="Knows how to change."),
                          dict(label="Ability", text="Can do it in practice, at normal speed."),
                          dict(label="Reinforcement", text="Has reasons and support to keep doing it.")])),
  dict(step=6, type="compare", kicker="Two groups", title="McKinsey 7-S: hard and soft elements", caption="Toggle between the two groups. All seven are connected, with shared values (called superordinate goals in the 1980 article) at the centre; change one and the others must fit.",
       config=dict(neutral=True, left=dict(title="Hard elements", points=["Strategy: the plan to win", "Structure: reporting lines and how work is divided", "Systems: processes, tools, pay and reports", "Easier to define and change on paper"]),
                   right=dict(title="Soft elements", points=["Shared values: what the company believes in and rewards", "Style: how leaders actually behave", "Staff and skills: the people and what they are good at", "Harder to change, and often what pulls a change back"]))),
 ],
 exam=[
  E("Which best describes organizational change in this course?", ["A deliberate shift in how a group of people work", "Any change in the company's revenue, costs or profit", "A new piece of software being installed on every PC", "A change in who owns the company"], 0, "It is a deliberate shift in processes, systems, structure, roles or behaviour."),
  E("Which is an example of a transformational change?", ["Rebuilding the business model around AI", "Improving the layout of the shipping and receiving area", "Replacing the accounting package with a defined new one", "Updating the quoting template used by the estimators"], 0, "Transformational change shifts strategy or business model with an uncertain end state."),
  E("What is the main caution about the 'change curve'?", ["It is adapted from grief research, not a fixed law", "It applies only to large organizations with HR teams", "It was disproved by Kotter's research in 1995", "It predicts exactly how long each stage will last"], 0, "It is a useful picture adapted from Kübler-Ross, not a rule everyone follows."),
  E("What can a sponsor delegate to a change lead?", ["Planning and running the people side day to day", "Being visible and explaining to staff why it matters", "Formal authority over all the people affected", "The final decision to start or stop the change"], 0, "Planning can be delegated; visibility and authority cannot."),
  E("In a RACI chart, how many people should be Accountable for an activity?", ["Exactly one", "At least two", "Everyone involved", "None; accountability is shared"], 0, "One accountable person avoids confusion."),
  E("Six weeks into a reorganization, the first product line hits its target and the owner wants to announce that the change is complete. What is the main risk?", ["Old ways return before the change is anchored", "Staff will ask for higher pay straight away", "The vision will have to be rewritten", "The guiding coalition will disband early"], 0, "Kotter warned that declaring victory too soon lets old ways return."),
  E("Which is the first of Kotter's eight steps?", ["Establish a sense of urgency", "Create a vision for the future", "Plan for and create short-term wins", "Form a powerful guiding coalition"], 0, "Urgency comes first."),
  E("A customer service rep agrees with the change and has been trained, but her desk has one small screen, so the new order screen keeps closing while she is on calls. Which ADKAR element is missing?", ["Ability", "Awareness", "Desire", "Reinforcement"], 0, "Willing and trained, but blocked in practice: Ability."),
  E("According to Bridges, what do leaders often neglect that lengthens transitions?", ["Acknowledging what people are losing", "Announcing the go-live date early", "Explaining the new software features", "Setting targets for the new teams"], 0, "Transitions start with endings; ignoring losses prolongs them."),
  E("Which are the 'hard' elements of the McKinsey 7-S framework?", ["Strategy, structure and systems", "Style, staff and skills", "Shared values, style and staff", "Skills, systems and shared values"], 0, "Strategy, structure and systems are the hard elements."),
  E("After a new ERP goes live, the owner still asks for the old paper reports at every meeting and never opens the dashboards. Which 7-S element is out of line?", ["Style", "Structure", "Strategy", "Skills"], 0, "How leaders actually behave is the style element."),
  E("What is change saturation?", ["Too many changes landing on the same people at once", "A change that has been fully adopted by every team", "The point when the change curve reaches commitment", "A change that affects every department equally hard"], 0, "Saturation is overload from concurrent changes."),
  E("Which is a sign of low change readiness?", ["The last major change was abandoned halfway through", "The sponsor is visible, committed and available", "Staff agree the current way cannot continue as it is", "Managers have time set aside to lead their teams"], 0, "A poor track record lowers readiness."),
  E("People will not listen to 'what to do' until which questions are answered?", ["Why, what changes and what it means for them", "Which software vendor was chosen and why", "How much the whole project will cost in total", "Who approved the budget for the change"], 0, "The why and the personal impact come first."),
  E("Which action best helps a change stick?", ["Close the old way and align measures and rewards", "Move straight on to the next project to keep momentum", "Keep the old way available as a fallback for busy days", "Stop measuring once the change has started"], 0, "Closing the fallback and aligning rewards anchor the change."),
  E("What belongs in a one-page change charter?", ["The change, why, roles, impact, approach and measures", "The vendor contract and the software licence terms", "The full training manual for every affected role", "Each employee's latest performance rating"], 0, "The charter sets out the essentials of the change on one page."),
 ],
)

if __name__ == "__main__":
    write(course, "change-foundations", __file__, lengths=True, shuffle_seed=1101)
