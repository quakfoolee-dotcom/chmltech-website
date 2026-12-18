"""Source for content/courses/change-stakeholders.json (run: python3 content/courses/src/change_stakeholders.py).

Change Management course 3 of 3 ("Leading change" path): Stakeholders, Communication and Resistance. Draft V1 (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

CASE = "Cedarline Windows &amp; Doors"

M1 = [
step("Find every stakeholder", 6, f"""
<p>A <strong>stakeholder</strong> is anyone who affects a change or is affected by it. Missing one is how changes get blocked late: the bookkeeper whose month-end breaks, the key customer who hears about a new ordering process from the delivery driver, the bank that was not told about a new reporting system.</p>
<h3>Look in four directions</h3>
<ul><li><strong>Up:</strong> owners, the board, investors, lenders.</li>
<li><strong>Across:</strong> other managers and departments whose work connects to the change.</li>
<li><strong>Down:</strong> supervisors, team leads and the employees who will work differently.</li>
<li><strong>Out:</strong> customers, suppliers, contractors, partners, a union if you have one, regulators, your accountant and IT providers.</li></ul>
<h3>Groups and individuals</h3>
<p>List groups ("assemblers", "key customers") but also name the individuals who matter on their own: the lead hand others follow, the customer who is a fifth of your revenue, the long-serving scheduler whose spreadsheet runs the plant. In a small business a single person can make or break a change.</p>
<h3>Informal influence</h3>
<p>The organization chart shows formal authority. It does not show who people listen to. Ask: "If this person said the change was a bad idea, how many others would agree?" Those informal leaders are some of your most important stakeholders, whatever their title.</p>
<h3>Write it down</h3>
<p>Start a stakeholder register: name or group, their role, what the change means for them, what they care about, and who has the best relationship with them. You will add to it through this course.</p>
<p>At {CASE}, the fictional Vancouver manufacturer used throughout this path, the first register for the ERP and reorganization included 14 entries. Three were outside the business: the two biggest builder customers and the outside bookkeeper. Two were informal leaders: Dave, a senior lead hand in assembly, and Priya, the scheduler.</p>
""", ["A stakeholder is anyone who affects or is affected by the change.",
      "Look up, across, down and out, and name key individuals as well as groups.",
      "Informal leaders matter as much as formal authority; start a stakeholder register."],
 "Start a stakeholder register for your next change with at least ten entries, including two outside the business and one informal leader.",
 "Which question best reveals an informal leader?",
 ["If this person opposed it, how many would follow?", "Who has the most senior job title in this department?", "Who has worked at the company the longest of anyone?", "Who sends the most emails to the owner every week?"], 0,
 "Informal leaders are identified by who others follow, not by title."),

step("Map power and interest", 7, """
<p>Not every stakeholder needs the same attention. A simple way to decide is to place each one on a grid of <strong>power</strong> (how much they can affect the change) against <strong>interest</strong> (how much they care about or are affected by it). The grid comes from Aubrey Mendelow's work on stakeholders (1981, often cited as 1991); later strategy textbooks popularized labels such as "key players" and "minimal effort" for two of the quadrants.</p>
<table><thead><tr><th></th><th>Low interest</th><th>High interest</th></tr></thead><tbody>
<tr><td><strong>High power</strong></td><td><strong>Keep satisfied:</strong> brief them, avoid surprises, ask for input on what affects them</td><td><strong>Manage closely:</strong> involve them, consult often, build support actively</td></tr>
<tr><td><strong>Low power</strong></td><td><strong>Monitor:</strong> general updates, watch for changes in their position</td><td><strong>Keep informed:</strong> regular updates, involve in testing and training, listen to their concerns</td></tr>
</tbody></table>
<h3>Power comes in several forms</h3>
<p>Formal authority is one. Others are control of resources (the person who schedules overtime), expertise nobody else has (the only person who understands the costing), relationships (the supervisor everyone trusts) and the ability to delay (the customer who can refuse a new order format). Score power on all of them.</p>
<h3>Positions move</h3>
<p>Stakeholders move on the grid. A customer with low interest becomes high interest the day their invoices change format. A low-power group becomes high power if it can slow production. Review the grid at each phase of the change.</p>
<h3>Don't ignore the bottom right</h3>
<p>Front-line employees often sit in "keep informed": individually they have little formal power, but they are the people who must actually change. Their interest is high because their daily work changes. Treat them as partners, not an audience. Together, as a group, their power is real.</p>
<p>The lab after this lesson lets you map Cedarline's stakeholders on the grid.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Mendelow, A. L. (1981), <a href="https://aisel.aisnet.org/icis1981/20" rel="noopener">Environmental scanning: the impact of the stakeholder concept</a>, <em>ICIS 1981 Proceedings</em></li>
</ul>
""", ["Map stakeholders by power and interest to decide how much attention each needs.",
      "Power includes authority, resources, expertise, relationships and the ability to delay.",
      "Positions move; review the grid at each phase and treat front-line employees as partners."],
 "Place the ten entries in your stakeholder register on a power and interest grid. Who is in 'manage closely'?",
 "A long-serving scheduler is the only person who understands how jobs are sequenced. Where does her power come from?",
 ["Expertise that nobody else has", "Her formal position on the org chart", "Her control of the company budget", "Her seniority in years of service"], 0,
 "Unique knowledge gives her real power over the change, regardless of title."),

step("Plan engagement for each stakeholder", 7, f"""
<p>The grid tells you how much attention each stakeholder needs. An <strong>engagement plan</strong> says where each one is now, where you need them to be, and what you will do to close the gap.</p>
<h3>Five levels of engagement</h3>
<p>A common scale, from the stakeholder engagement assessment matrix in PMI's <em>PMBOK<sup>®</sup> Guide</em> (6th edition, 2017), describes each stakeholder as:</p>
<ul><li><strong>Unaware:</strong> does not know about the change or its effects.</li>
<li><strong>Resistant:</strong> aware and opposed.</li>
<li><strong>Neutral:</strong> aware, neither for nor against.</li>
<li><strong>Supportive:</strong> aware and in favour.</li>
<li><strong>Leading:</strong> actively helping the change succeed.</li></ul>
<h3>Current versus desired</h3>
<p>For each key stakeholder, mark current and desired levels. Not everyone needs to be "leading"; most need to be supportive. The sponsor and champions should be leading. Look hardest at the gaps: a high-power stakeholder who is resistant now and needs to be supportive is your top priority.</p>
<h3>Actions</h3>
<p>For each gap, write one or two concrete actions, an owner and a date. "Communicate more" is not an action. "Maria meets Dave on the floor on Tuesday to hear his concerns about scanning" is.</p>
<h3>Who should engage</h3>
<p>Match the messenger to the stakeholder. Customers hear from their account manager, crews from their supervisor, the bank from the owner. The change lead coordinates but should not try to be everyone's contact.</p>
<p>Part of the {CASE} engagement plan:</p>
<table><thead><tr><th>Stakeholder</th><th>Now</th><th>Needed</th><th>Action and owner</th></tr></thead><tbody>
<tr><td>Dave, senior lead hand</td><td>Resistant</td><td>Supportive</td><td>Owner walks the line with him; involve him in testing scanning (Maria, this week)</td></tr>
<tr><td>Priya, scheduler</td><td>Neutral</td><td>Leading</td><td>Make her the scheduling champion; early access to the planning board (operations manager)</td></tr>
<tr><td>Largest builder customer</td><td>Unaware</td><td>Supportive</td><td>Account manager explains new order confirmations, two weeks before go-live (sales lead)</td></tr>
<tr><td>Outside bookkeeper</td><td>Unaware</td><td>Supportive</td><td>Meeting on new month-end reports (controller)</td></tr>
</tbody></table>
<h3>Sources</h3>
<ul class="sources">
<li>Project Management Institute (2017), <em>A Guide to the Project Management Body of Knowledge (PMBOK<sup>®</sup> Guide)</em>, 6th edition, section 13.2.2.5 (stakeholder engagement assessment matrix)</li>
</ul>
<p class="muted" style="font-size:14px">PMBOK<sup>®</sup> is a registered mark of the Project Management Institute, Inc. This course is not affiliated with or endorsed by PMI.</p>
""", ["Mark each key stakeholder's current and desired engagement: unaware, resistant, neutral, supportive, leading.",
      "Focus first on high-power stakeholders with the biggest gap.",
      "Write concrete actions with an owner and date, and match the messenger to the stakeholder."],
 "For your five most important stakeholders, write current level, desired level, one action, an owner and a date.",
 "Which is a well-written engagement action?",
 ["Owner meets the lead hand on Tuesday to hear his concerns", "Communicate more often and more clearly with all affected staff", "Increase buy-in across the whole shop floor this quarter", "Make sure everyone is fully on board well before go-live"], 0,
 "Good actions name who, what and when."),
]

M2 = [
step("Craft the message", 7, """
<p>People decide quickly whether a message is worth their attention. A good change message is short, specific and answers their questions, not the project team's.</p>
<h3>The core message</h3>
<p>Write a core message of three to five sentences that every leader can repeat:</p>
<ul><li><strong>What</strong> is changing.</li>
<li><strong>Why</strong> it matters: the problem it solves, with a concrete example.</li>
<li><strong>Why now:</strong> what happens if nothing changes.</li>
<li><strong>What it means</strong> for the business, customers and staff.</li>
<li><strong>What happens next</strong> and when.</li></ul>
<h3>Tailor it by group</h3>
<p>Keep the core the same, then add what each group needs: for assemblers, what changes at their station; for customers, what changes in ordering and when; for the bookkeeper, what changes in reports. People listen for "what does this mean for me?"</p>
<h3>Plain language</h3>
<ul><li>Use words your audience uses, not project jargon. "The new job screen at your station", not "MES integration".</li>
<li>Use a real example from your business. "Last month we lost three job travellers and remade two orders" is more persuasive than "improve efficiency".</li>
<li>Say what is not changing, too. It reduces anxiety.</li>
<li>Be honest about uncertainty: "We have not decided the shift pattern yet; we will tell you by March 15."</li></ul>
<h3>Test it</h3>
<p>Read the message to one or two people from the audience before sending it. Ask them to tell you, in their own words, what it means for them. If they cannot, rewrite it.</p>
""", ["Write a three-to-five sentence core message: what, why, why now, what it means, what happens next.",
      "Tailor it by group, in plain language with real examples, saying what is not changing.",
      "Test the message on a few people from the audience before sending it."],
 "Write the core message for your next change in five sentences, then rewrite the 'what it means' part for two different groups.",
 "What is the best way to check that a change message works?",
 ["Ask a few of the audience to restate it in their own words", "Count how many people opened and read the email draft", "Ask the project team whether every detail is accurate", "Check that it uses the correct technical terms throughout"], 0,
 "If the audience cannot restate what it means for them, the message has not landed."),

step("Choose channels and timing", 7, """
<p>The same message lands differently depending on how and when it arrives. In a small business the most effective channels are usually the simplest.</p>
<h3>Match the channel to the message</h3>
<table><thead><tr><th>Message</th><th>Best channel</th></tr></thead><tbody>
<tr><td>Big news, or anything affecting jobs</td><td>Face to face from the sponsor, then supervisors with their teams</td></tr>
<tr><td>What changes for my team</td><td>Supervisor huddle or team meeting</td></tr>
<tr><td>Details to refer back to</td><td>One-page summary, FAQ, intranet or shared folder</td></tr>
<tr><td>Quick progress updates</td><td>Shift-start huddles, notice board, short message in the team chat</td></tr>
<tr><td>How to do a task</td><td>Hands-on training and job aids at the workstation</td></tr>
<tr><td>Sensitive individual news</td><td>Private one-to-one conversation, never in a group or by email</td></tr>
</tbody></table>
<h3>Reach everyone</h3>
<p>Not everyone reads email. Shop-floor staff, drivers and part-time staff often miss office channels. Plan how each group will actually receive the message: printed notices, huddles at each shift, a supervisor walking round.</p>
<h3>Sequence matters</h3>
<p>Brief people in this order: those most affected and those who must answer questions (supervisors) before their teams; staff before customers; everyone before the news can reach them second-hand. Nothing damages trust like hearing about your own job from a customer or a rumour.</p>
<h3>Cadence</h3>
<p>Set a rhythm people can rely on, such as a two-minute update at the Monday huddle throughout the change. Regular updates, even when there is little new, stop rumours filling the gaps.</p>
<p>The lab after this lesson asks you to choose the best channel for eight Cedarline messages.</p>
""", ["Match the channel to the message: big or job-related news face to face, details in writing, how-to in hands-on training.",
      "Plan how each group actually receives messages, including staff without email.",
      "Brief supervisors before teams and staff before customers, and keep a regular rhythm of updates."],
 "List every group affected by your next change and write down how each one will actually receive updates.",
 "A change will affect three employees' jobs directly. How should they first hear about it?",
 ["In a private conversation with their manager", "In the all-staff email announcing the change", "At the group huddle with the rest of the team", "In the FAQ posted on the shared drive"], 0,
 "Sensitive individual news belongs in a private conversation first."),

step("Listen, answer and handle rumours", 7, f"""
<p>Communication that only goes one way tells you nothing about whether the change is landing. Two-way communication finds problems early and shows people they are being heard.</p>
<h3>Ways to listen</h3>
<ul><li><strong>Ask in every huddle:</strong> "What questions or concerns do you have?" Then wait.</li>
<li><strong>Champions and supervisors</strong> bring back what they hear informally each week.</li>
<li><strong>An anonymous channel:</strong> a question box or a simple online form, for people who will not speak up in a group.</li>
<li><strong>Short pulse checks:</strong> three questions every couple of weeks, for example "I understand why we are changing", "I know what it means for me", "I know where to get help", rated 1 to 5.</li></ul>
<h3>Close the loop</h3>
<p>Listening without response is worse than not asking. Keep a running list of questions and concerns, answer them in the next update, and say what changed because of feedback: "You told us the scanner at station 3 was in the wrong place. We moved it on Thursday."</p>
<h3>Rumours</h3>
<p>Rumours fill silence. When you hear one:</p>
<ul><li>Respond quickly, before it hardens into "fact".</li>
<li>Say what is true and what is not, plainly.</li>
<li>If you cannot share something yet, say that, and say when you will.</li>
<li>Ask where the worry comes from; a rumour often points to a real fear that needs answering.</li></ul>
<p>At {CASE}, a rumour spread that the new ERP would be used to cut the second shift. Maria addressed it at both shift huddles the next day: there were no plans to cut the shift, the system would show where work was waiting, and she would share the first monthly figures with everyone. The question box went quiet on that topic within a week.</p>
""", ["Listen through huddles, champions, an anonymous channel and short pulse checks.",
      "Close the loop: answer questions and show what changed because of feedback.",
      "Respond to rumours quickly and plainly, and look for the fear behind them."],
 "Set up one anonymous way for staff to ask questions about your next change, and decide who answers and when.",
 "Why respond quickly to a rumour about a change?",
 ["Before it hardens into something people treat as fact", "Because spreading rumours is a disciplinary matter", "So you can find out who started the rumour", "Because employment law requires a written response"], 0,
 "A quick, plain answer stops a rumour becoming accepted truth."),
]

M3 = [
step("Why people resist", 7, """
<p>Resistance is a normal response to being asked to change. It is not a character flaw, and it is often a sign that people care about their work. Understanding where it comes from is the first step to dealing with it well.</p>
<h3>Common sources</h3>
<ul><li><strong>They do not see why.</strong> The most common cause, and the easiest to fix.</li>
<li><strong>Loss:</strong> of status, expertise, control, relationships, routine or a sense of competence.</li>
<li><strong>Fear:</strong> for their job, of failing at something new, of being measured.</li>
<li><strong>Extra work:</strong> the new way really is harder for them, at least for a while.</li>
<li><strong>Disagreement:</strong> they think the change is a mistake, sometimes for good reasons.</li>
<li><strong>History:</strong> past changes went badly or promises were broken.</li>
<li><strong>Overload:</strong> too many changes at once.</li>
<li><strong>Distrust</strong> of the people leading the change.</li></ul>
<h3>How resistance shows up</h3>
<p>Open resistance is easier to handle: people argue, object or refuse. Quiet resistance is more common and more damaging: agreeing in meetings and doing nothing, "forgetting" the new step, keeping the old spreadsheet, waiting for the change to fade, or telling colleagues privately that it will never work.</p>
<h3>Resistance can be useful</h3>
<p>Some objections are simply correct: the new process misses a real case, the scanner is in the wrong place, the timing clashes with the busy season. People closest to the work see problems the project team cannot. Treat objections as information first and as a problem to manage second.</p>
<h3>Leaders resist too</h3>
<p>Managers and supervisors resist as often as front-line staff, and their resistance spreads to their teams. A supervisor who says "head office wants us to do this" has distanced themselves from the change. Pay as much attention to middle managers as to front-line staff.</p>
""", ["Resistance is normal and usually comes from not seeing why, loss, fear, extra work, disagreement, history, overload or distrust.",
      "Quiet resistance is more common and more damaging than open objection.",
      "Some objections are correct; treat them as information. Watch for resistance among managers too."],
 "Think of one person resisting a current change. Which of the sources listed is most likely behind it? How could you check?",
 "A supervisor tells his crew, 'Head office wants us to do this.' What does this suggest?",
 ["He has distanced himself from it, and his crew will notice", "He is fully committed and is simply passing on instructions", "Head office should take over all communication from him", "His crew is likely to adopt the change faster than others"], 0,
 "Distancing language from a manager signals resistance that spreads to the team."),

step("Diagnose before you respond", 7, """
<p>The same behaviour, such as someone not using a new system, can have completely different causes. The response that fixes one cause makes another worse. Diagnose first.</p>
<h3>Use ADKAR as a diagnostic</h3>
<p>The Prosci ADKAR<sup>®</sup> Model (developed by Jeff Hiatt) describes five outcomes a person needs, in order. Find the first one missing:</p>
<table><thead><tr><th>Missing</th><th>You might hear</th><th>What helps</th></tr></thead><tbody>
<tr><td>Awareness</td><td>"Why are we doing this? The old way works."</td><td>Explain the business reasons, with real examples; let the sponsor say it</td></tr>
<tr><td>Desire</td><td>"I get it, but it's not for me." / "It won't last."</td><td>Listen to concerns, show what is in it for them, address fears, involve them</td></tr>
<tr><td>Knowledge</td><td>"I don't know how to do it."</td><td>Training on their own tasks</td></tr>
<tr><td>Ability</td><td>"I know how, but it takes me forever." / "The screen times out."</td><td>Practice, coaching, job aids, fix the workstation or the process</td></tr>
<tr><td>Reinforcement</td><td>"Nobody checks, so I went back to the old way."</td><td>Recognition, measures, close the old way</td></tr>
</tbody></table>
<h3>Ask, don't assume</h3>
<p>Short, open questions find the cause quickly: "What do you think about the change?", "What would make it work better for you?", "What gets in the way when you try it?" Listen for the words in the table.</p>
<h3>Common mistakes</h3>
<ul><li><strong>More training for a desire problem:</strong> the person learns the steps and still does not use them.</li>
<li><strong>More persuasion for an ability problem:</strong> they already agree; they need practice or a better workstation.</li>
<li><strong>Treating a correct objection as resistance:</strong> fix the design.</li></ul>
<p>The lab after this lesson gives you eight comments from Cedarline staff to diagnose.</p>
<p class="muted" style="font-size:14px">ADKAR<sup>®</sup> is a registered trademark of Prosci, Inc.; PMBOK<sup>®</sup> is a registered mark of the Project Management Institute, Inc. This course describes these ideas for education only and is not affiliated with or endorsed by Prosci or PMI.</p>
""", ["The same behaviour can have different causes; diagnose before responding.",
      "Use ADKAR to find the first missing element and match the response to it.",
      "Ask short open questions; avoid giving training for a desire problem or persuasion for an ability problem."],
 "For one person resisting a change, write down three open questions you will ask, and which ADKAR answer each might reveal.",
 "An employee says, 'I know how to use it, it just takes me forever.' What is the most likely missing element?",
 ["Ability", "Awareness", "Desire", "Knowledge"], 0,
 "They have the knowledge but cannot yet perform it well: Ability."),

step("Have the difficult conversation", 8, f"""
<p>Sooner or later a change lead or manager has to sit down with someone who is strongly against the change. How that conversation goes often decides whether the person becomes an opponent or an ally.</p>
<h3>Before</h3>
<ul><li>Choose a private place and enough time. Not in front of their crew.</li>
<li>Know the facts: what is changing for them, what is fixed and what is still open.</li>
<li>Decide what you can offer: involvement, timing, support, a fix to a real problem.</li></ul>
<h3>During: listen, acknowledge, explore, agree</h3>
<ol><li><strong>Listen.</strong> Open with a question: "I'd like to understand how you see the change." Let them talk without interrupting or defending.</li>
<li><strong>Acknowledge.</strong> Reflect back what you heard, including the feelings: "You've run this line for eleven years and the new step feels like it slows you down and second-guesses your judgement." Acknowledging is not agreeing.</li>
<li><strong>Explore.</strong> Ask what specifically worries them and what would make it work. Separate the parts that can change from those that cannot. Be honest about which is which.</li>
<li><strong>Agree next steps.</strong> One or two concrete actions for both of you, with a date to check in.</li></ol>
<h3>What to avoid</h3>
<ul><li>Arguing point by point or repeating the benefits louder.</li>
<li>Promising what you cannot deliver.</li>
<li>Threats early on. Consequences may be needed eventually, but not as an opening.</li>
<li>Discussing it afterwards in front of others.</li></ul>
<h3>When listening is not enough</h3>
<p>If, after being heard and supported, someone continues to block the change, it becomes a performance matter for their manager, handled privately and fairly. That is rare. Most people move once they feel heard and see something change because of what they said.</p>
<p>The lab after this lesson puts you in a conversation with Raj, a production supervisor at {CASE} who is against the move to product-line teams. It is a one-to-one follow-up with a supervisor whose concerns the announcement did not reach.</p>
""", ["Prepare: private place, the facts, and what you can offer.",
      "Listen, acknowledge, explore, then agree concrete next steps with a check-in date.",
      "Avoid arguing, over-promising and early threats; persistent blocking after support becomes a private performance matter."],
 "Plan a difficult conversation you need to have about a change: your opening question, what you can and cannot change, and one next step to propose.",
 "What does 'acknowledge' mean in a difficult conversation about change?",
 ["Reflecting back what you heard, without necessarily agreeing", "Agreeing that the change should be stopped or delayed", "Accepting the blame for the change on behalf of leadership", "Confirming the consequences if the person keeps resisting"], 0,
 "Acknowledging shows you heard them; it is not agreement."),
]

M4 = [
step("Equip managers to lead their teams", 7, """
<p>Most employees experience a change through their direct manager or supervisor. The manager's attitude, words and actions shape how the team responds more than any announcement. Yet managers are often the last to be prepared.</p>
<h3>What managers need to do</h3>
<ul><li><strong>Communicate:</strong> explain what the change means for their team, in their own words.</li>
<li><strong>Advocate:</strong> show visible support, even when the team is skeptical.</li>
<li><strong>Coach:</strong> help each person through the change, using a diagnostic such as ADKAR.</li>
<li><strong>Spot and handle resistance</strong> early, and escalate what they cannot solve.</li>
<li><strong>Feed back:</strong> tell the change lead what is and is not working.</li></ul>
<h3>What managers need from you</h3>
<ul><li><strong>Early briefing,</strong> before their teams, with time for their own questions and concerns. Managers who are still resisting cannot lead others.</li>
<li><strong>A manager's pack:</strong> the core message, what it means for their team, an FAQ, key dates, where to send questions.</li>
<li><strong>Simple coaching tools:</strong> a few questions to ask in one-to-ones, and the ADKAR table.</li>
<li><strong>Time:</strong> leading a team through change takes hours each week.</li>
<li><strong>A channel upward</strong> for concerns and escalations, with quick answers.</li></ul>
<h3>Watch the managers</h3>
<p>Track each manager's own engagement on the stakeholder register. A manager who is neutral or resistant needs a private conversation with the sponsor before their team will move.</p>
""", ["Managers shape their team's response through communication, advocacy, coaching and handling resistance.",
      "Brief managers first, give them a manager's pack, coaching tools, time and a channel upward.",
      "Track managers' own engagement; resistant managers need a conversation with the sponsor."],
 "Put together a one-page manager's pack for your next change: core message, team impact, FAQ, dates and where to send questions.",
 "A supervisor is still unconvinced about a change. What should happen before he briefs his team?",
 ["A private talk with the sponsor about his concerns", "He reads the core message to his team word for word", "The change lead briefs the team instead, without him", "His team is told to report his comments to HR directly"], 0,
 "A manager who is not convinced cannot lead others; address his concerns first."),

step("Recognize, reinforce and sustain", 6, """
<p>Engagement fades once the launch is over. The stakeholders who supported the change at the start need to see it was worth it, and those who held back need reasons to keep going.</p>
<h3>Recognition that works</h3>
<ul><li><strong>Specific:</strong> "Shipping has processed every order in the new system for three weeks with no lost slips" beats "great job, team".</li>
<li><strong>Timely:</strong> close to the behaviour.</li>
<li><strong>From the right person:</strong> recognition from the owner or sponsor carries weight.</li>
<li><strong>Public where appropriate,</strong> private where the person prefers.</li>
<li><strong>Includes the helpers:</strong> champions and the early critics whose feedback improved the change.</li></ul>
<h3>Keep communicating</h3>
<p>Share results as they come: the first month's delivery figures, time saved, customer feedback. Results are the strongest reinforcement because they prove the change was worth the effort.</p>
<h3>Keep listening</h3>
<p>Continue pulse checks and the question channel for a few months after launch. Problems that appear later, such as month-end issues or a new hire who was never trained, need a place to surface.</p>
<h3>Update the register</h3>
<p>Review the stakeholder register at 30, 60 and 90 days. Has anyone moved backwards? Has a new stakeholder appeared, for example a new major customer? Close the plan only when the key stakeholders are where you need them and the change is part of normal work.</p>
""", ["Recognition should be specific, timely, from the right person and include helpers and early critics.",
      "Share results as they come; they are the strongest reinforcement.",
      "Keep listening and review the stakeholder register at 30, 60 and 90 days."],
 "Write three specific recognition messages for people who helped your last change, and decide who should deliver each.",
 "Which is the most effective recognition?",
 ["The owner thanks shipping for three weeks with no lost slips", "A general thank-you email sent to all staff by the HR team", "A bonus paid quietly into pay with no explanation given", "A note on the notice board saying 'great job, everyone'"], 0,
 "Specific recognition from the right person reinforces the behaviour."),

step("Your stakeholder and communication plan", 7, f"""
<p>This course comes together in one working document: a stakeholder and communication plan. It can be one table in a spreadsheet, updated weekly by the change lead.</p>
<h3>The stakeholder part</h3>
<p>For each stakeholder or group: role, what the change means for them, power and interest, current and desired engagement, the person best placed to engage them, actions with owners and dates, and notes from the latest conversation.</p>
<h3>The communication part</h3>
<p>For each message: audience, purpose, key points, messenger, channel, date, and how you will collect feedback. Include the regular rhythm (the Monday huddle update) and the one-off moments (announcement, training start, go-live, first results).</p>
<h3>The resistance log</h3>
<p>For each concern or objection raised: who raised it, the likely cause (using ADKAR), the response, and whether it led to a change in the plan. This log is also your evidence that people were heard.</p>
<h3>Review rhythm</h3>
<ul><li>Weekly during the busiest phase: update actions and the resistance log.</li>
<li>At each milestone: re-map power and interest.</li>
<li>At 30, 60 and 90 days after launch: check engagement levels and close what is done.</li></ul>
<h3>The {CASE} plan, in brief</h3>
<p>Fourteen stakeholders, five in "manage closely" (Maria, the operations manager, Dave, Priya and the largest customer). Core message: product-line teams and the new ERP to stop lost travellers and late deliveries. Supervisors briefed a day before their crews; customers two weeks before go-live; Monday huddle updates for twelve weeks. Resistance log with 23 entries by go-live, eight of which changed the plan, including the scanner position and the shared saw schedule.</p>
<p>That completes the "Leading change" path. "Change Management Foundations" gives you the models and the charter; "Leading Technology and AI Adoption" applies them to a system go-live; this course gives you the tools to bring people with you.</p>
""", ["A stakeholder and communication plan combines the register, the communication schedule and a resistance log.",
      "The resistance log records each concern, its likely cause, the response and whether the plan changed.",
      "Review weekly in busy phases, at each milestone, and at 30, 60 and 90 days."],
 "Build the first version of your stakeholder and communication plan as a single table, with at least ten stakeholders and five scheduled messages.",
 "Why keep a resistance log?",
 ["To track each concern, its cause and the response", "To record which employees should be disciplined later on", "Because ISO 9001 requires a formal resistance register", "To show the sponsor how many people disagree with them"], 0,
 "It ensures concerns are answered and shows people were heard."),
]

SCEN = dict(
 start="open",
 curve_title="Projected support from Raj and his crew", curve_from_start=True, curve_start="today", curve_you="Your projected outcome", curve_ref="A well-handled conversation",
 outcome_label="Outcome · looking 12 weeks ahead",
 meters=[dict(key="adoption", label="Raj's support", unit="%", start=40, floor=5),
         dict(key="trust", label="Trust between you", unit="/100", start=40)],
 nodes={
  "open": dict(week="Opening", title="Starting the conversation",
   text="Raj, a production supervisor for eleven years, has told his crew the move to product-line teams is \"a mess dreamed up in the office\". You have asked to meet him in a quiet room. How do you open?",
   choices=[
    dict(label="\"I need you to stop undermining the reorganization in front of your crew.\"", next="vent", fx=dict(adoption=-8, trust=-12),
         why="Opening with an accusation puts him on the defensive. He stops talking about the real issue."),
    dict(label="\"I'd like to understand how you see the change. What worries you about it?\"", next="vent", fx=dict(adoption=6, trust=12),
         why="An open question invites him to explain. You will learn what is behind the resistance."),
    dict(label="\"Let me walk you through the benefits again; I think you've misunderstood.\"", next="vent", fx=dict(adoption=-3, trust=-6),
         why="Repeating benefits assumes the problem is understanding. He feels unheard."),
   ]),
  "vent": dict(week="Listening", title="Raj explains",
   text="Raj says: \"For eleven years I've run the cutting and assembly floor. Now I get one product line and someone younger gets the busiest one. And nobody asked us how the floor actually works.\"",
   choices=[
    dict(label="\"It's not about you personally; the structure just makes more sense.\"", next="explore", fx=dict(adoption=-4, trust=-8),
         why="Dismissing the personal loss makes it bigger. He hears that his feelings do not count."),
    dict(label="\"You've held that floor together for a long time, and this feels like losing something you built, without being asked. Is that right?\"", next="explore", fx=dict(adoption=8, trust=12),
         why="Acknowledging the loss and the lack of involvement, without agreeing the change is wrong, builds trust."),
    dict(label="\"Your pay isn't changing, so you're not really losing anything.\"", next="explore", fx=dict(adoption=-6, trust=-8),
         why="Pay is not the loss he described. Status and voice are."),
   ]),
  "explore": dict(week="Exploring", title="Finding what can change",
   text="Raj agrees that is how he feels. He also says the new layout splits the saw between two product lines, which will cause fights over saw time every day.",
   choices=[
    dict(label="\"The layout is final; it has been approved.\"", next="agree", fx=dict(adoption=-8, trust=-8),
         why="He has just raised a real design problem. Shutting it down wastes it and confirms nobody listens."),
    dict(label="\"That's a real problem. Would you work with the operations manager this week on a saw schedule both lines can live with?\"", next="agree", fx=dict(adoption=12, trust=8),
         why="His objection was useful information. Involving him in the fix uses his expertise and gives him a valued role."),
    dict(label="\"I'll see if we can give your line priority on the saw.\"", next="agree", fx=dict(adoption=4, trust=-2),
         why="A private favour may win him over short term, but creates a new conflict with the other line."),
   ]),
  "agree": dict(week="Closing", title="Agreeing next steps",
   text="Raj is calmer. How do you close the conversation?",
   choices=[
    dict(label="Agree that he leads the saw schedule fix, that he will raise concerns with you rather than the crew, and meet again in a week.", next="followup", fx=dict(adoption=8, trust=6),
         why="Clear actions on both sides and a check-in date turn a good conversation into change."),
    dict(label="Thank him and leave it there; he has been heard.", next="followup", fx=dict(adoption=-4, trust=-2),
         why="Without next steps, nothing changes and the conversation fades."),
    dict(label="Tell him that if the comments to his crew continue, it will become a disciplinary matter.", next="followup", fx=dict(adoption=-6, trust=-12),
         why="Ending with a threat undoes the trust you built. Consequences may come later, but not as the close."),
   ]),
  "followup": dict(week="One week later", title="The follow-up",
   text="Raj and the operations manager have drafted a shared saw schedule. Raj's crew is still lukewarm.",
   choices=[
    dict(label="Ask Raj to present the saw schedule at both product lines' huddles, and thank him publicly for spotting the problem.", next=None, fx=dict(adoption=12, trust=8),
         why="Public credit for a real fix turns Raj into a visible supporter, and his crew follows him."),
    dict(label="Present the schedule yourself so it carries management's authority.", next=None, fx=dict(adoption=-2, trust=-4),
         why="It takes the credit away from Raj, and his crew sees the same old top-down change."),
    dict(label="Email the schedule to everyone without comment.", next=None, fx=dict(adoption=0, trust=-2),
         why="The fix is shared, but the chance to show that feedback changed the plan is lost."),
   ]),
 },
 endings=[
  dict(min=80, title="From critic to advocate", text="Raj supports the product-line teams in front of his crew and leads the saw schedule. His objection improved the design, and others see that raising concerns is worth it."),
  dict(min=55, title="Grudging acceptance", text="Raj stops openly criticizing the change but does not champion it. His crew follows the new structure without much energy. More listening and visible credit would help."),
  dict(min=0, title="An opponent", text="Raj feels unheard and his crew has picked that up. The reorganization will face quiet resistance on his line. Try the conversation again with different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in workplace conversations, not measured values.",
)

course = dict(
 id="stakeholders-communication-and-resistance",
 title="Stakeholders, Communication and Resistance",
 tagline="Bring people with you through change: map stakeholders, communicate so it lands, handle resistance and keep support going.",
 summary=("A practical course for owners, managers, supervisors and project leads in small and mid-sized businesses who need people "
          "on side for a change. You will identify and map stakeholders, plan engagement, write messages that land, choose channels, "
          "listen and handle rumours, diagnose resistance, hold difficult conversations, equip managers to lead their teams and build a "
          "stakeholder and communication plan. A fictional Vancouver manufacturer's ERP and reorganization run through every module."),
 audience=["Owners and managers who need staff, customers and partners on side",
           "Supervisors and team leads facing resistance in their teams",
           "Project managers and change leads who own communication",
           "HR and operations staff supporting a change"],
 outcomes=["Identify stakeholders in four directions, including informal leaders",
           "Map stakeholders by power and interest and plan engagement for each",
           "Write a core change message and tailor it by group",
           "Choose channels, sequence and cadence so messages reach everyone",
           "Diagnose resistance and hold a difficult conversation well",
           "Build a stakeholder and communication plan with a resistance log"],
 modules=[
  dict(title="Know Your Stakeholders", summary="Finding every stakeholder, mapping power and interest, and planning engagement.", steps=M1),
  dict(title="Communicate So It Lands", summary="Crafting the message, choosing channels and timing, and listening and handling rumours.", steps=M2),
  dict(title="Understand and Handle Resistance", summary="Why people resist, diagnosing before responding, and difficult conversations.", steps=M3),
  dict(title="Sustain Support", summary="Equipping managers, recognition and reinforcement, and your stakeholder and communication plan.", steps=M4),
 ],
 labs=[
  dict(id="cs-power-interest", type="matrix", title="Map Cedarline's stakeholders", after_step=2,
       intro="Rate eight stakeholders at Cedarline Windows & Doors (the course's fictional case company) by interest in the change and power over it. The grid shows how much attention each needs.",
       config=dict(x="Interest", y="Power", x_low="low", x_high="high", y_low="low", y_high="high",
                   quadrants=dict(top_left="Keep satisfied", top_right="Manage closely", bottom_left="Monitor", bottom_right="Keep informed"), highlight="top_right",
                   items=[dict(name="Maria, owner and sponsor", x=5, y=5), dict(name="Dave, senior lead hand", x=5, y=4), dict(name="Priya, scheduler", x=4, y=4),
                          dict(name="Largest builder customer", x=4, y=5), dict(name="Outside bookkeeper", x=4, y=2), dict(name="Assemblers", x=5, y=2),
                          dict(name="Bank (line of credit)", x=1, y=4), dict(name="Uniform supplier", x=1, y=1)])),
  dict(id="cs-channel", type="classify", title="Which channel fits?", after_step=5,
       intro="Eight messages Cedarline needs to send during its changes. Choose the best first channel for each, then check your answers.",
       config=dict(categories=["All-staff meeting with the sponsor", "Team huddle", "Written summary or FAQ", "Private one-to-one", "Hands-on training"], items=[
        dict(text="The owner announces the move to product-line teams and why.", answer=0, why="Big news with reasons belongs face to face from the sponsor, to everyone at once."),
        dict(text="This week's progress on the ERP project for the assembly crew.", answer=1, why="Regular short updates fit the shift huddle."),
        dict(text="Answers to the 20 most common questions about the new structure.", answer=2, why="Details people will look up again belong in writing."),
        dict(text="A supervisor's role is changing significantly in the reorganization.", answer=3, why="Sensitive individual news comes first in a private conversation."),
        dict(text="How to scan a job at your station in the new system.", answer=4, why="How-to content needs hands-on practice."),
        dict(text="Key dates for training and go-live, for everyone to refer back to.", answer=2, why="Dates to refer back to belong in a written summary."),
        dict(text="This week's order priorities and a reminder about the new packing station for the shipping crew.", answer=1, why="Routine team-level updates fit the team huddle."),
        dict(text="A lead hand has been openly criticizing the change to his crew.", answer=3, why="A conversation about one person's behaviour is private."),
       ])),
  dict(id="cs-resistance-diagnose", type="classify", title="Diagnose the resistance", after_step=8,
       intro="Eight comments from Cedarline staff about the changes. Diagnose which ADKAR element each person is missing first, then check your answers.",
       config=dict(categories=["Awareness", "Desire", "Knowledge", "Ability", "Reinforcement"], items=[
        dict(text="\"Why are we changing anything? We've shipped windows this way for 20 years.\"", answer=0, why="He does not see why the change is needed: Awareness."),
        dict(text="\"I understand the reasons, but I'm not doing extra scanning for the office's benefit.\"", answer=1, why="He understands but does not want to take part: Desire."),
        dict(text="\"Nobody has shown me where the new job board is or how to read it.\"", answer=2, why="She needs to learn how: Knowledge."),
        dict(text="\"I did the training, but with gloves on I can't work the touchscreen.\"", answer=3, why="She knows how but cannot do it in practice: Ability."),
        dict(text="\"We were all scanning for the first month, then the supervisor stopped checking.\"", answer=4, why="Nothing keeps the new behaviour going: Reinforcement."),
        dict(text="\"The last reorganization was reversed after six months. Why bother with this one?\"", answer=1, why="Past experience is reducing his willingness: Desire."),
        dict(text="\"I didn't know the change affected the second shift at all.\"", answer=0, why="He is not aware the change applies to him: Awareness."),
        dict(text="\"I want to use the new screen, but I haven't had any training on it yet.\"", answer=2, why="Willing but not yet taught: Knowledge."),
       ])),
  dict(id="cs-conversation-sim", type="scenario", title="The conversation with Raj", after_step=9,
       intro="Raj, a production supervisor at the fictional Cedarline Windows & Doors, is openly against the move to product-line teams. Make five choices in your conversation and follow-up, and watch his support and your trust.",
       config=SCEN),
 ],
 figures=[
  dict(step=2, type="compare", kicker="Two views", title="Formal power and informal influence", caption="Toggle between the two views of the same organization.",
       config=dict(neutral=True, left=dict(title="The organization chart", points=["Owner at the top", "Managers and supervisors below", "Shows who decides formally", "Misses who people listen to"]),
                   right=dict(title="The influence map", points=["The lead hand others follow", "The scheduler whose spreadsheet runs the plant", "The customer who is a fifth of revenue", "Shows who can make or break the change"]))),
  dict(step=3, type="flow", title="Five levels of engagement", caption="Click each level. Most stakeholders need to reach supportive; sponsor and champions need to lead.",
       config=dict(steps=[dict(label="Unaware", text="Does not know about the change or its effects."),
                          dict(label="Resistant", text="Aware and opposed."),
                          dict(label="Neutral", text="Aware, neither for nor against."),
                          dict(label="Supportive", text="Aware and in favour."),
                          dict(label="Leading", text="Actively helping the change succeed.")])),
  dict(step=9, type="cycle", title="Four steps in a difficult conversation", caption="Click each step. Repeat listening and acknowledging as often as needed.",
       config=dict(stages=[dict(label="Listen", text="Open with a question and let them talk."),
                           dict(label="Acknowledge", text="Reflect back what you heard, including feelings."),
                           dict(label="Explore", text="Find what can change and what cannot; be honest."),
                           dict(label="Agree", text="One or two concrete actions and a date to check in.")])),
 ],
 exam=[
  E("Which best defines a stakeholder in a change?", ["Anyone who affects or is affected by the change", "Anyone who owns shares or has invested in the company", "The people who approve the project budget", "Employees whose daily jobs will change"], 0, "Stakeholders include everyone who affects or is affected by it."),
  E("Why should informal leaders be on the stakeholder register?", ["Others follow them, whatever their title", "They have formal authority over budgets", "They tend to be the longest-serving staff", "They must sign off the change plan"], 0, "Informal influence can make or break a change."),
  E("Your bank, which provides the line of credit, has little interest in a new ERP but could restrict credit if reporting slipped. How should it be handled?", ["Keep it satisfied: brief it and avoid surprises", "Manage it closely with weekly progress meetings", "Monitor it and send only occasional general updates", "Keep it informed like front-line staff"], 0, "High power, low interest: keep satisfied."),
  E("A large customer says it will not accept the new order confirmation format until its own system is updated. Which source of power is it using?", ["The ability to delay the change", "Formal authority over your staff", "Control of your company's budget", "Expertise in your internal systems"], 0, "A stakeholder who can hold up a change has power over it, whatever its role."),
  E("In an engagement plan, which stakeholder is the top priority?", ["A resistant high-power stakeholder who must be supportive", "A low-power stakeholder who is already fully supportive", "A neutral stakeholder with no real influence on the outcome", "An unaware stakeholder who sits well outside the change"], 0, "Big gaps for high-power stakeholders come first."),
  E("What belongs in a core change message?", ["What, why, why now, what it means and what is next", "Every technical detail of the new system and its set-up", "The full project budget, timeline and vendor contract", "The names of the staff who opposed the change so far"], 0, "A short core message covers these five points."),
  E("Why say what is NOT changing?", ["It reduces anxiety about the change", "It is required for legal reasons", "It shortens the message", "It helps the project team stay on schedule"], 0, "Knowing what stays the same reduces worry."),
  E("Which channel is best for teaching staff how to do a new task?", ["Hands-on training and job aids", "An all-staff email with screenshots", "A notice on the lunchroom board", "A short video from the owner"], 0, "How-to content needs practice."),
  E("Who should be briefed before front-line teams?", ["Their supervisors", "The company's customers", "The software vendor", "The bank"], 0, "Supervisors need answers before their teams ask."),
  E("What does 'closing the loop' on feedback mean?", ["Telling people what was done with their concerns", "Stopping all feedback once the change is formally announced", "Forwarding all feedback to the owner without reading it", "Removing the anonymous question box straight after launch"], 0, "Showing the response proves people were heard."),
  E("Which is an example of quiet resistance?", ["Agreeing in meetings, then keeping the old spreadsheet", "Raising a strong objection at the weekly team meeting", "Asking the supervisor for more training on the system", "Sending the change lead a written list of concerns"], 0, "Quiet resistance looks like agreement but changes nothing."),
  E("A buyer says, 'I see why we need it, but the purchasing team will just get blamed when it fails.' Which ADKAR element is missing?", ["Desire", "Awareness", "Knowledge", "Ability"], 0, "She understands why; fear is holding back her willingness."),
  E("What is the main risk of giving more training to someone with a desire problem?", ["They learn the steps but still do not use them", "They learn the system faster than their peers", "Training costs will exceed the project budget", "Their manager will feel undermined by it"], 0, "Training fixes knowledge, not desire."),
  E("In a difficult conversation, what should come right after listening?", ["Acknowledging what you heard", "Explaining the benefits again", "Setting out the consequences", "Agreeing to stop the change"], 0, "Acknowledge before exploring solutions."),
  E("What should a manager's pack include?", ["Core message, team impact, FAQ, dates and contacts", "The full project plan, risk register and budget", "Each team member's latest performance review notes", "The software vendor's full contract terms"], 0, "It equips managers to brief and support their teams."),
  E("Three months after go-live, a supervisor claims nobody ever listened to the shop floor. What is the best evidence to review with him?", ["The resistance log: concerns, responses and changes", "The software vendor's list of support tickets", "The original project budget and its approvals", "The attendance sheets from the training sessions"], 0, "The resistance log shows each concern, the response and any change to the plan."),
 ],
)

if __name__ == "__main__":
    write(course, "change-stakeholders", __file__, lengths=True, shuffle_seed=3303)
