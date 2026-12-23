"""Source for content/courses/frontline-supervisor.json (run: python3 content/courses/src/frontline_supervisor.py).

Frontline Supervisor Essentials. V5.170 (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("From peer to supervisor", 7, """
<p>A <strong>frontline supervisor</strong> directs the daily work of the people who make the product, move the goods or serve the customer. If you were promoted because you were good at that work, your job has just changed more than your title suggests.</p>
<h3>Your results now come through others</h3>
<p>As a skilled worker or lead hand, you were judged on your own output. As a supervisor, you are judged on the whole shift: safe, on time, right first time, with people who want to come back tomorrow. When a line stops, your old habit is to fix it yourself. Your new job is to make sure it gets fixed, that others learn from it, and that the rest of the shift keeps running.</p>
<h3>Responsibility and authority</h3>
<p><strong>Responsibility</strong> is what you answer for. <strong>Authority</strong> is what you may decide. New supervisors often receive the first without a clear picture of the second. Ask your manager to agree a simple list with you:</p>
<table><thead><tr><th>Level</th><th>Meaning</th><th>Example</th></tr></thead><tbody>
<tr><td>Decide</td><td>Act; no need to ask</td><td>Move people between tasks they are trained for</td></tr>
<tr><td>Decide and tell</td><td>Act, then inform your manager the same day</td><td>Approve 30 minutes of overtime</td></tr>
<tr><td>Ask first</td><td>Get approval from your manager or human resources (HR)</td><td>A written warning, a pay question</td></tr>
<tr><td>Stop and report</td><td>Halt the work and report now</td><td>A guard is missing on a machine</td></tr>
</tbody></table>
<p>The examples are typical, not universal. Your company sets the limits, and a union contract, if you have one, may set some of them too.</p>
<h3>Leading former peers</h3>
<p>Some teammates are friends. Have a short, honest talk with each person in the first week: "I value working with you. My job now includes assigning work and raising problems, and I will do that the same way for everyone." You can stay friendly. You cannot share confidential information, give favours or join in complaints about management.</p>
<h3>The example used in this course</h3>
<p>We follow <strong>Second Narrows Beverages</strong>, a fictional co-packer in Vancouver with 80 staff. A co-packer fills and packs drinks for other brands. Jasleen, a lead hand for four years, has just been promoted to supervisor of a 14-person day shift. Six people run the canning line and eight build variety packs by hand. Her friend Marc also applied for the job.</p>
""", ["A supervisor is judged on the results of the whole shift, not on personal output.",
      "Agree with your manager what you decide, what you report and what you must ask about first.",
      "Talk early and honestly with former peers, and treat everyone by the same rules."],
 "Copy the four-level table. Write two decisions from your own job in each row, then check the list with your manager this week.",
 "A canning line stops. The new supervisor is the best mechanic on the shift. What is usually the best first move?",
 ["Assign a trained person and keep the whole shift in view", "Fix it personally, since that is the fastest way to restart", "Wait for the plant manager to decide who should fix it", "Send everyone on break until the line is running again"], 0,
 "The supervisor makes sure the problem is handled while still running the rest of the shift."),

step("Your health and safety duties in BC", 8, """
<p>In British Columbia, a supervisor has legal health and safety duties. They start the day you begin directing other people's work, whatever your job title says. This lesson is an introduction, not legal advice.</p>
<h3>What the law asks of you</h3>
<p>WorkSafeBC policy treats you as a supervisor if you instruct, direct and control workers. Lead hands can fit that description. Section 23 of the <em>Workers Compensation Act</em> says supervisors must, in summary:</p>
<ul><li>ensure the health and safety of the workers they directly supervise;</li>
<li>know the health and safety rules that apply to that work, and follow them;</li>
<li>make sure workers know the hazards in their area, and that they follow the rules too;</li>
<li>cooperate with WorkSafeBC and with the joint health and safety committee or worker representative.</li></ul>
<p>When anyone reports an unsafe condition to you, you must look into it and make sure it is corrected without delay, even if nobody has refused to work.</p>
<p>Your employer has its own duties under section 21, including giving you training and support. Workers have duties under section 22.</p>
<h3>New and young workers</h3>
<p>Employers must give new workers orientation and training specific to that workplace before they start. The same applies to workers under 25 and to anyone moved to an area with different hazards. The topics include hazards, protective equipment, emergencies, first aid and the right to refuse unsafe work. Keep the record.</p>
<h3>When someone refuses unsafe work</h3>
<p>Workers must not do work they reasonably believe creates an undue hazard. Under section 3.12 of the Occupational Health and Safety Regulation, you must investigate immediately. Then fix the condition or, if you find no hazard, tell the worker so. If the worker still refuses, investigate again with the worker and a second worker present: a worker member of the joint committee, a worker chosen by the union, or, where there is no committee or union, another available worker whom the refusing worker chooses. If that does not settle it, you (or the employer) and the worker must both notify a WorkSafeBC prevention officer immediately.</p>
<p>Never punish the worker. In law that includes a reprimand, lost pay, changed hours or duties, and threats. You may give other work for the time being, with no loss of pay. Do not hand the refused job to someone else. Until the matter is settled, section 3.12.1 allows that only if the employer first gives written notice to the next worker and to the committee, union or chosen worker. The notice must cover the refusal, the unsafe condition reported, why the work would not create an undue hazard, and the next worker's right to refuse. Call your manager before anyone writes it.</p>
<h3>When someone is hurt, or nearly</h3>
<p>Get first aid, call 911 if needed, make the area safe and call your manager. Your employer must tell WorkSafeBC immediately about a serious injury or a death. The same applies, even if nobody is hurt, to a major release of a hazardous substance, a major structural collapse, or a fire or explosion that could have caused serious injury. Do not disturb the scene except to help people, prevent more harm or protect endangered property, unless an officer directs otherwise.</p>
<p>Never discourage anyone from reporting an injury, illness or hazard to WorkSafeBC, or from making a claim. Section 73 of the Act forbids this for supervisors as well as employers, whether by threat, promise or reward.</p>
<p>Other provinces, and federally regulated employers such as airlines and banks, have similar duties but different laws and steps. Machine lockout, chemical and confined space work need trained people and written procedures.</p>
<h3>Sources</h3>
<ul class="sources">
<li><a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/19001_02" rel="noopener">Workers Compensation Act, RSBC 2019, c. 1, Part 2</a>, sections 21 to 23, 47, 48, 68 and 73</li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-03-rights-and-responsibilities" rel="noopener">OHS Regulation Part 3, Rights and Responsibilities</a>, sections 3.10, 3.12, 3.12.1, 3.13 and 3.22 to 3.25</li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-policies/policies-for-the-workers-compensation-act" rel="noopener">Policies for the Workers Compensation Act</a>, item P2-23-1</li>
</ul>
""", ["Anyone who instructs, directs and controls workers can be a supervisor in BC law, whatever the title.",
      "Know the rules, make workers aware of hazards, and make sure the rules are followed.",
      "A refusal of unsafe work means investigate at once, never punish and never just reassign the job."],
 "Find out four things on your site: the first aid attendant, the joint committee contact, where orientation records are kept, and how an unsafe-work refusal is recorded.",
 "A worker refuses to clear a jam because a guard looks loose. What must the supervisor do first?",
 ["Investigate the condition immediately", "Ask a more experienced worker to clear it", "Send the worker home until the next shift", "Note it for the next safety committee meeting"], 0,
 "Section 3.12 requires an immediate investigation. Giving the job to someone else without the required written notice is not allowed."),

step("Set clear expectations", 6, """
<p>Most "attitude problems" start as unclear expectations. People cannot meet a standard that lives only in your head. Your first task with any team is to say what good work looks like.</p>
<h3>Four areas to cover</h3>
<ul><li><strong>Safety:</strong> the rules that are never traded for speed, such as lockout, guards and eye protection.</li>
<li><strong>Quality:</strong> what a good unit looks like and what to do with a bad one.</li>
<li><strong>Output and time:</strong> the target, start times, breaks and how to report an absence.</li>
<li><strong>Conduct:</strong> how we speak to each other, phones, and leaving an area clean.</li></ul>
<h3>Turn vague words into behaviour</h3>
<p>A clear expectation describes something you could see or count. It also says why it matters.</p>
<table><thead><tr><th>Vague</th><th>Clear</th></tr></thead><tbody>
<tr><td>Be on time</td><td>Be at the board for the huddle at 06:30, and at your station with protective equipment on by 06:45</td></tr>
<tr><td>Watch the quality</td><td>Check one variety pack in every 20 against the photo; set aside any that differ</td></tr>
<tr><td>Communicate better</td><td>If a stop passes five minutes, call me on the radio</td></tr>
<tr><td>Keep it tidy</td><td>Clear cardboard from the walkway at each break</td></tr>
</tbody></table>
<h3>Check that it was understood</h3>
<p>"Do you understand?" nearly always gets a yes. Instead ask, "Tell me how you will handle a bad pack." If the answer is wrong, your explanation needs work. This matters even more when people speak different first languages. Use photos, samples and a demonstration.</p>
<h3>Be consistent</h3>
<p>The real standard is the one you enforce on a busy Friday. If you walk past an open guard or a blocked aisle without a word, you have approved it. If a rule no longer makes sense, get it changed through the proper channel rather than ignoring it.</p>
<h3>At Second Narrows Beverages</h3>
<p>Jasleen writes one page with two expectations for each area. She goes through it with the whole shift, asks what is unclear, and changes one line. The crew points out that the glue on the pack boxes needs a minute to set, so the quality check moves to after the glue dries. The page then goes up beside the board. Now she can point to an agreed standard, not a personal opinion.</p>
""", ["Cover safety, quality, output and time, and conduct in one page.",
      "Describe behaviour that can be seen or counted, and say why it matters.",
      "Ask people to explain it back, and enforce the same standard on busy days."],
 "Choose three vague instructions you gave this month. Rewrite each as something a visitor could see or count, then test one with a team member.",
 "Which of these is the clearest expectation?",
 ["Call me on the radio if a stop passes five minutes", "Everyone needs to communicate much better on this line", "Please use your common sense whenever the line stops", "I expect a professional attitude to downtime at all times"], 0,
 "It names a visible action and a trigger, so both sides can tell whether it was done."),

step("Build trust and be fair", 6, """
<p>People follow a new supervisor's instructions because they must. They bring problems early, stay late when it counts and tell the truth because they trust the supervisor. You build that trust in small, repeated actions.</p>
<h3>Three things people watch</h3>
<ul><li><strong>Do you keep your word?</strong> Promise less and deliver all of it. If you say you will ask about broken fans, come back with an answer, even if it is no.</li>
<li><strong>Do you know the work?</strong> You need not be the best at every job. You must be willing to learn it, and to say "I don't know, I will find out."</li>
<li><strong>Do you care about them?</strong> Learn names, notice when someone is unwell, and listen without looking at your phone.</li></ul>
<h3>Fair is not always identical</h3>
<p>Fairness means the same rules, applied for the same reasons. It covers who gets the hard jobs, who gets overtime and whose lateness is mentioned. Two habits help:</p>
<ul><li><strong>Use a visible method.</strong> A posted rotation for unpopular tasks beats your memory.</li>
<li><strong>Explain the decision.</strong> People accept an answer they dislike more easily when they can see how it was reached.</li></ul>
<p>Sometimes fairness requires different treatment. A worker with an injury or a disability may need changed duties, and a religious practice may affect a schedule. Under BC's Human Rights Code, employers have a duty to accommodate needs like these, up to the point of <strong>undue hardship</strong>, which is a high bar. If you see signs that someone may need help, the employer may have to ask, even without a request. Do not decide alone or promise a result. Keep it private and bring in HR or your manager the same day.</p>
<h3>The friend test</h3>
<p>Marc, Jasleen's friend, asks her to keep him off the palletizer, which nobody likes. She asks herself: "Would I give the same answer to someone I hardly know? Could I explain it to the whole crew?" The answer is no, so she posts a weekly rotation of everyone who is trained on the palletizer, Marc too, and plans training for the others. Nobody runs it untrained.</p>
<h3>Sources</h3>
<ul class="sources">
<li>BC's Office of the Human Rights Commissioner, <a href="https://bchumanrights.ca/wp-content/uploads/Infosheet_Accommodations-in-workplace.pdf" rel="noopener">Employment equity infosheet: Accommodations in the workplace</a></li>
<li>People's Law School, <a href="https://peopleslawschool.ca/employer-duty-to-accommodate" rel="noopener">Employer duty to accommodate</a></li>
</ul>
""", ["Trust grows when you keep promises, admit what you do not know and pay attention to people.",
      "Use visible methods, such as a posted rotation, and explain how you decided.",
      "Accommodation needs may require different treatment: keep them private and involve HR early."],
 "List the last five times you assigned an unpopular task or overtime. Would the pattern look fair to the person who likes you least? Set up one visible rotation.",
 "A worker says a medical condition makes the early shift hard and asks for help. What should the supervisor do?",
 ["Keep it private and involve HR or a manager that day", "Refuse, because the same hours must apply to everyone", "Ask the crew whether they would mind covering for him", "Agree on the spot to a permanent change of his shift"], 0,
 "The employer may have a duty to accommodate, so the request needs a private and proper process, not a quick yes or no."),
]

M2 = [
step("Start, hand over and finish the shift", 7, """
<p>A shift is often won or lost in its first and last fifteen minutes. Two short routines protect it: the <strong>start-of-shift huddle</strong>, a standing meeting with your own crew, and the <strong>handover</strong>, a conversation between the outgoing and incoming supervisors.</p>
<h3>A ten-minute huddle</h3>
<p>Meet at the board, standing, at the same time every day. Keep the same order so nothing is missed:</p>
<ol><li><strong>Safety (2 minutes):</strong> one hazard for today, any injury or near miss from yesterday, without names or medical details. A <strong>near miss</strong> is an event that could have hurt someone but did not.</li>
<li><strong>Yesterday (2 minutes):</strong> plan against actual, and the biggest loss.</li>
<li><strong>Today (3 minutes):</strong> the target, who is where, and what is different.</li>
<li><strong>Your turn (3 minutes):</strong> "What could stop us today?" Then wait. Write each issue on the board with a name and a date.</li></ol>
<p>Do not solve problems in the huddle. Name the owner and talk afterwards with the two people who need to be there.</p>
<h3>A handover that works</h3>
<p>The UK's Health and Safety Executive advises that handover should be face to face and two-way, use both spoken and written information, and focus on what the incoming person needs. It also warns that many accidents have followed poor communication at handover, often while maintenance was under way.</p>
<p>A one-page form with fixed headings is enough:</p>
<table><thead><tr><th>Heading</th><th>Example</th></tr></thead><tbody>
<tr><td>Safety</td><td>Labeller guard switch replaced and tested by maintenance</td></tr>
<tr><td>Equipment</td><td>Palletizer slow; mechanic booked for 15:00; do not run above 80%</td></tr>
<tr><td>Work in progress</td><td>Citrus order: 1,862 good cases, 238 still to run</td></tr>
<tr><td>Quality</td><td>38 cases on hold, tagged, bay 4</td></tr>
<tr><td>People</td><td>Two new hires tomorrow; trainers booked</td></tr>
</tbody></table>
<p>The incoming supervisor reads it, asks questions, walks the area and repeats back the critical points. Private matters about people go to those who need to know, not on the form.</p>
<h3>Between the two</h3>
<p>Plan two or three walks at fixed times during the shift. Look at the board, the work and the people. Ask one question at each stop, such as "What is slowing you down?" Finish the shift by checking the plan, updating the board and thanking someone for something specific.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Health and Safety Executive (UK), <a href="https://www.hse.gov.uk/humanfactors/topics/shift-handover.htm" rel="noopener">Human factors: Shift handover</a></li>
</ul>
""", ["Run the same ten-minute huddle every day: safety, yesterday, today, your turn.",
      "Hand over face to face, in writing as well as speech, and let the incoming person check.",
      "Name an owner for each problem in the huddle, then solve it afterwards."],
 "Write your huddle order on a card and time the next three huddles. If one runs past ten minutes, note what took the extra time.",
 "During the huddle, two operators start a long debate about a labeller fault. What should the supervisor do?",
 ["Name an owner, then discuss it with them after the huddle", "Let them finish, since the problem affects the whole line", "Tell them the huddle is not the place to raise any faults", "Cancel the rest of the agenda and solve the fault together"], 0,
 "The huddle brings problems to light and assigns them. Solving happens afterwards with the people involved."),

step("Assign work and staff to demand", 9, r"""
<p>"We are short today" is a feeling. "We need 8 people and have 7, so we will finish 195 cases short" is something you can act on. The arithmetic takes two minutes.</p>
<h3>From target to people</h3>
<p>You need three facts. The <strong>labour standard</strong> is the output one trained person achieves per hour at normal pace. The <strong>productive hours</strong> are paid hours minus paid time not spent producing, such as breaks, the huddle and clean-up. The <strong>performance allowance</strong> covers small interruptions; 90% is the planning figure in this example.</p>
<p>At Second Narrows Beverages, people are paid for 8 hours, with 60 minutes of that not producing. The standard for hand-built variety packs is 50 cases an hour. So one person builds:</p>
\[ (8 - 1) \times 50 \times 0.90 = 315 \text{ cases per shift} \]
<p>Today's target is 2,400 cases:</p>
\[ \text{People needed} = \frac{2{,}400}{315} = 7.6 \rightarrow 8 \]
<p>Round up, because you cannot assign 0.6 of a person.</p>
<h3>From people to gap</h3>
<p>One of the eight is off sick. Seven people will build \(7 \times 315 = 2{,}205\) cases, which is 195 short. At \(50 \times 0.90 = 45\) cases an hour, closing the gap takes \(195 / 45 = 4.3\) labour-hours, or about 37 minutes of overtime for each of the seven.</p>
<h3>Choose how to close it</h3>
<ul><li><strong>Move someone:</strong> a trained person from the canning line for about 4.3 hours, if that line is down for planned maintenance.</li>
<li><strong>Move the work:</strong> ask the planner whether 195 cases can ship tomorrow.</li>
<li><strong>Overtime:</strong> at CA$28 an hour and time and a half, \(4.33 \times 28 \times 1.5\) is about CA$182.</li></ul>
<p>In BC, most employees earn time and a half after 8 hours in a day or 40 in a week, and double time after 12 hours in a day. Averaging agreements, some jobs and union contracts differ. Employers must also not require or allow excessive hours, or hours that harm health or safety. Three more BC limits matter when you change a plan: nobody works more than 5 hours in a row without a meal break of at least 30 minutes; people need 8 hours free between shifts, except in an emergency; and they need 32 hours in a row free each week, or time and a half for work in that period. Before asking for overtime, think about fatigue and who stayed late yesterday.</p>
<h3>When more people will not help</h3>
<p>This method fits work paced by people: packing, picking, cleaning, serving. A canning line is paced by its slowest machine. A seventh person there will not make the filler run faster.</p>
<h3>Assigning people</h3>
<p>Fill the critical and safety-sensitive positions first with qualified people, then place learners beside a trainer, then rotate heavy or repetitive jobs.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/hours/overtime-pay" rel="noopener">Overtime pay</a></li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-4-section-39" rel="noopener">No excessive hours, Employment Standards Act, section 39</a></li>
</ul>
""", ["People needed = target ÷ (productive hours × standard × performance allowance), rounded up.",
      "Turn a shortage into a gap in units, then compare moving people, moving work and overtime.",
      "Extra people help where people set the pace, not where a machine does."],
 "Take tomorrow's target for one team. Work out output per person, people needed and any gap, then compare your answer with how you would have staffed it by feel.",
 "One person produces 300 cases a shift after allowances. The target is 2,000 cases. How many people are needed?",
 ["7", "6", "6.5", "8"], 0,
 "2,000 ÷ 300 = 6.67, so round up to 7. Six people would finish 200 cases short."),

step("Track the shift on a visual board", 8, """
<p>A <strong>visual board</strong> shows, at a glance, whether the shift is winning or losing while there is still time to act. A whiteboard and a marker are enough to begin.</p>
<h3>Four numbers, updated by the team</h3>
<ul><li><strong>Output:</strong> actual against target, every hour.</li>
<li><strong>Quality:</strong> units rejected, reworked or on hold.</li>
<li><strong>Downtime:</strong> minutes stopped and the reason.</li>
<li><strong>Labour:</strong> good units per labour-hour.</li></ul>
<p>Leave space for safety at the top and for open actions at the bottom.</p>
<h3>One shift on the canning line</h3>
<p>The target at Second Narrows Beverages is 300 cases an hour for 7 running hours, or 2,100 cases.</p>
<table><thead><tr><th>Hour</th><th>Actual</th><th>Lost</th><th>Reason written by the operator</th></tr></thead><tbody>
<tr><td>1</td><td>300</td><td>0</td><td></td></tr>
<tr><td>2</td><td>290</td><td>10</td><td>Short stops</td></tr>
<tr><td>3</td><td>180</td><td>120</td><td>Labeller jam, 24 min</td></tr>
<tr><td>4</td><td>295</td><td>5</td><td>Short stops</td></tr>
<tr><td>5</td><td>300</td><td>0</td><td></td></tr>
<tr><td>6</td><td>240</td><td>60</td><td>Changeover ran 12 min over</td></tr>
<tr><td>7</td><td>295</td><td>5</td><td>Short stops</td></tr>
<tr><td><strong>Total</strong></td><td><strong>1,900</strong></td><td><strong>200</strong></td><td></td></tr>
</tbody></table>
<ul><li><strong>Attainment</strong> (output as a share of target): 1,900 ÷ 2,100 = 90.5%.</li>
<li><strong>Quality:</strong> 38 cases rejected, so 1,862 ÷ 1,900 = 98.0% good.</li>
<li><strong>Recorded downtime:</strong> 24 + 12 = 36 of 420 minutes, or 8.6%.</li>
<li><strong>Labour:</strong> 1,862 good cases ÷ (6 people × 8 paid hours) = 38.8 cases per labour-hour.</li></ul>
<h3>Use it, or it becomes wallpaper</h3>
<p>The third hour matters most. When Jasleen sees 180, she goes to the labeller within minutes, not at the end of the day. Agree a trigger: two bad hours in a row, or any stop over ten minutes, brings the supervisor to the line.</p>
<p>The board must be safe to fill in honestly. If a red number brings blame, people will write green ones. Ask "What happened?" and "What do you need?" Never put individual names beside poor results.</p>
<p>The free Chmltech course on OEE (overall equipment effectiveness) goes further into measuring machine losses.</p>
""", ["Show output, quality, downtime and labour hour by hour, with the reason for each loss.",
      "Agree a trigger that brings the supervisor to the line while there is time to recover.",
      "Respond to a red number with questions and help, or the numbers will stop being honest."],
 "Draw an hourly board for one area on paper: target, actual, lost, reason. Run it for three shifts, then list the top two causes of loss.",
 "A line makes 1,710 cases against a target of 1,900. What is its attainment?",
 ["90%", "89%", "111%", "81%"], 0,
 "1,710 ÷ 1,900 = 0.90, or 90%. Dividing the other way round gives 111%, a common slip."),

step("Standard work and the skills matrix", 7, """
<p><strong>Standard work</strong> is the best known way, today, to do a job safely, to quality and on time. It is written down, everyone uses it, and it changes when someone finds a better way. A <strong>skills matrix</strong> shows who can do each job. Together they stop your shift depending on one person.</p>
<h3>Keep the standard short</h3>
<p>One page at the workstation: the main steps, the key points that affect safety or quality, the reason for each key point, and a photo. Write it with the people who do the job.</p>
<h3>Teach in four steps</h3>
<p>The Training Within Industry program, created in the United States during the Second World War, gave supervisors a method that is still used:</p>
<ol><li><strong>Prepare:</strong> put the person at ease and find out what they already know.</li>
<li><strong>Present:</strong> show the job one step at a time, with the key points and reasons.</li>
<li><strong>Try out:</strong> let them do it and explain it back; correct errors at once.</li>
<li><strong>Follow up:</strong> leave them to work, say who to ask, and check often at first.</li></ol>
<p>Watching someone else for a morning is not training.</p>
<h3>Read a skills matrix</h3>
<p>Here are five of Jasleen's crew. 0 = not trained, 1 = learning with a trainer, 2 = works alone to standard, 3 = can train others.</p>
<table><thead><tr><th>Person</th><th>Filler</th><th>Labeller</th><th>Variety pack</th><th>Palletizer</th><th>Lift truck</th></tr></thead><tbody>
<tr><td>Marc</td><td>2</td><td>3</td><td>1</td><td>2</td><td>0</td></tr>
<tr><td>Teresa</td><td>3</td><td>1</td><td>3</td><td>2</td><td>0</td></tr>
<tr><td>Tomas</td><td>0</td><td>0</td><td>2</td><td>3</td><td>3</td></tr>
<tr><td>Sam</td><td>0</td><td>1</td><td>2</td><td>1</td><td>2</td></tr>
<tr><td>Leila</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td></tr>
<tr><td><strong>Level 2 or 3</strong></td><td><strong>2</strong></td><td><strong>1</strong></td><td><strong>3</strong></td><td><strong>3</strong></td><td><strong>2</strong></td></tr>
</tbody></table>
<p>Only Marc can run the labeller alone. If he is away, the line may not run. So the first training goal is to bring Teresa or Sam to level 2 on the labeller.</p>
<h3>Set a rule and keep it true</h3>
<p>A useful target is at least two people, and preferably three, at level 2 for each critical job on each shift. Raise a level only after you have watched the person do the job. For lift trucks and other high-risk equipment, follow the legal and company training rules; a number on a matrix is not a qualification. Review the matrix monthly and train on quiet days, before the busy season.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Lean Enterprise Institute, <a href="https://www.lean.org/lexicon-terms/training-within-industry-twi/" rel="noopener">Training Within Industry (TWI)</a></li>
</ul>
""", ["Standard work is the current best way: one page, written with the people who do the job.",
      "Teach in four steps: prepare, present, try out, follow up.",
      "Use a skills matrix to find jobs that depend on one person, and train to close those gaps first."],
 "Build a matrix for your team with five critical jobs. Circle every job with fewer than two people at level 2 or higher and choose one to fix this month.",
 "A skills matrix shows one person at level 3 on the labeller and two at level 1. What is the main risk?",
 ["One absence could stop the labeller", "The level 3 person is likely paid too little", "Too many people are trained on one machine", "The two learners should be moved elsewhere"], 0,
 "Only one person can run it alone. Learners at level 1 still need a trainer beside them."),
]

M3 = [
step("Give feedback and coach", 7, """
<p><strong>Feedback</strong> tells people what effect their work is having. <strong>Coaching</strong> helps them find a better way themselves. Both are part of the daily job, not something saved for a yearly review.</p>
<h3>Situation, behaviour, impact</h3>
<p>The Center for Creative Leadership teaches a simple structure called SBI:</p>
<ul><li><strong>Situation:</strong> when and where.</li>
<li><strong>Behaviour:</strong> what you saw or heard, without judging the person.</li>
<li><strong>Impact:</strong> the effect it had.</li></ul>
<p>Compare "You're careless" with "At the 10:00 check (situation), four of your packs had the lemon and lime swapped (behaviour). The customer would have rejected that pallet (impact)." The second can be discussed and fixed. Then ask, "What happened there?" You may learn that the two flavours are staged side by side in look-alike cases.</p>
<h3>Aim at the task, not the person</h3>
<p>Feedback does not always help. A 1996 review by Kluger and DeNisi combined 607 results. On average feedback improved performance, but in more than one third of cases performance got worse. They argued that feedback works less well when it pulls attention toward the person's sense of self and away from the task. So describe the work, and leave character out of it.</p>
<h3>Practical habits</h3>
<ul><li>Give corrections in private and soon, ideally the same shift.</li>
<li>Speak at once if safety is involved, wherever you are.</li>
<li>One point at a time.</li>
<li>Give positive feedback with the same detail: "You stopped the line when the date code faded. That saved us sorting a whole pallet."</li>
<li>Do not hide a correction between two compliments. People miss it, or stop believing the compliments.</li></ul>
<h3>Coach with questions</h3>
<p>When someone has the basic skill but is stuck, ask before you tell: "What should be happening? What is happening? What have you tried? What will you try next?" It takes three minutes longer today and saves you the same question next week. Do not coach with questions when a person has never been shown the job, or when there is danger. Then give a clear instruction.</p>
<p>Jasleen finds that Leila, a new hire, is slow on variety packs. She watches two cycles before saying anything. Leila walks around the table for each flavour. Jasleen asks what would save steps, and Leila moves the lime cases to her side.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Center for Creative Leadership (2025), <a href="https://www.ccl.org/articles/leading-effectively-articles/sbi-feedback-model-a-quick-win-to-improve-talent-conversations-development/" rel="noopener">Improve talent development with our SBI feedback model</a></li>
<li>Kluger, A. N. and DeNisi, A. (1996), <a href="https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/" rel="noopener">The effects of feedback interventions on performance</a>, <em>Psychological Bulletin</em>, 119(2), 254–284</li>
</ul>
""", ["Describe the situation, the behaviour and the impact, then ask what happened.",
      "Keep feedback on the task; comments about character can make performance worse.",
      "Coach with questions when people have the basics; instruct clearly when they are new or in danger."],
 "Write one positive and one corrective message in SBI form for real events this week. Remove every word that judges the person, then deliver both.",
 "Which statement follows the situation, behaviour, impact structure?",
 ["At 14:00 you left a pallet in the aisle, so the lift truck had to reverse", "You never think about the other people who need to work here", "Good effort today, but please try to be more careful tomorrow", "Everyone has noticed that you have been rather messy lately"], 0,
 "It gives a time and place, a fact that can be seen, and an effect. The others judge the person or stay vague."),

step("Handle performance problems", 8, """
<p>Avoiding a problem does not make it go away. Your best people notice first, because they do the extra work. A calm, early and private conversation usually costs far less than a late one.</p>
<h3>First find the cause</h3>
<p>Before you call it a performance problem, check four things:</p>
<ul><li><strong>Clear?</strong> Did the person know the standard?</li>
<li><strong>Able?</strong> Have they been trained, and shown they can do it?</li>
<li><strong>Equipped?</strong> Do the tools, materials and time allow it?</li>
<li><strong>Willing?</strong> If the first three are in place, what is stopping them?</li></ul>
<p>The first three are yours to fix. Only the last is about the person's choice, and even then there may be a private reason such as illness, family trouble or conflict at work.</p>
<h3>The conversation in five moves</h3>
<ol><li><strong>Open with facts:</strong> "You started late on Monday, Wednesday and Thursday, by 10 to 25 minutes."</li>
<li><strong>Say the effect:</strong> "The labeller could not start, and five people waited."</li>
<li><strong>Listen:</strong> "Help me understand what is going on." Stay quiet and let them answer.</li>
<li><strong>Agree the change:</strong> what, by when, and what you will do to help.</li>
<li><strong>Follow up:</strong> set the date now, and keep it.</li></ol>
<p>Write a short factual note the same day: date, facts, what was agreed. Leave out opinions and medical details. Keep it where HR tells you to, not in an open notebook or on your own phone. Write it as if the person will read it, because in BC they can usually ask to.</p>
<h3>Know where your role ends</h3>
<p>Informal coaching is normally yours. Written warnings, suspension and termination are not decisions to make alone. Involve HR or your manager before you mention discipline. In BC, dismissing someone for poor performance without notice or pay is hard to justify. The employer would have to show clear standards, reasonable time and help to improve, a clear warning, and consistent treatment.</p>
<p>Be careful with sickness. After 90 days, most BC employees have 5 paid and 3 unpaid days of protected sick leave each year. Do not count protected days against anyone. Since November 2025, employers may not ask for a sick note for the first two health-related absences of five consecutive days or fewer in a calendar year, including care of close family. There are narrow exceptions, so leave note requests to HR. If health, disability, family or religion may be involved, stop and get HR advice. Other provinces have different rules.</p>
<h3>At Second Narrows Beverages</h3>
<p>When Jasleen asks Marc about his late starts, he says his child's daycare now opens later. She does not promise a new start time. She takes the question to the plant manager, Anika, and HR that day, because family status is also protected under the Human Rights Code.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/termination/quit-fired" rel="noopener">Quitting or getting fired</a></li>
<li>Government of British Columbia (12 November 2025), <a href="https://news.gov.bc.ca/releases/2025LBR0041-001106" rel="noopener">news release on limits to sick notes</a></li>
<li><a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/00_96210_01" rel="noopener">Human Rights Code, RSBC 1996, c. 210</a>, section 13</li>
</ul>
""", ["Check whether the standard was clear, and the person able and equipped, before blaming willingness.",
      "Open with facts, say the effect, listen, agree the change and follow up on a set date.",
      "Involve HR or your manager before any formal discipline, and whenever health or family may be involved."],
 "Think of a problem you have been putting off. Run the four checks, write your opening sentence using facts only, and book the conversation.",
 "An operator's reject rate doubled this month. What should the supervisor check first?",
 ["Whether the standard, training and tools were in place", "Whether a written warning can be issued before month end", "Whether coworkers think the operator has a bad attitude", "Whether another operator is willing to take over the job"], 0,
 "Unclear standards, missing training and poor equipment are management causes, so rule them out before judging the person."),

step("Conflict and a respectful workplace", 8, """
<p>Conflict about work is normal and can be useful. Disrespect is neither. Your job is to settle the first early and to act on the second properly.</p>
<h3>Settle everyday conflict</h3>
<p>Two operators argue about who should clear the drain at shift end. Try this sequence:</p>
<ol><li>Talk to each person alone. Ask for facts, not verdicts.</li>
<li>Find what each one needs. Often it is a clear rule or some recognition.</li>
<li>Bring them together if both feel safe to do so. Each explains the other's view first.</li>
<li>Agree a specific change, write it down and check in a week.</li></ol>
<p>Many personal conflicts are really process problems. If nobody owns the drain, two people will fight about it. Give the task an owner.</p>
<h3>What bullying and harassment means in BC</h3>
<p>WorkSafeBC policy describes it as inappropriate conduct or comments toward a worker, by a person who knew or reasonably ought to have known that they would humiliate or intimidate that worker. Examples include verbal aggression, insulting names, hazing and spreading malicious rumours. The person can be a coworker, a supervisor, a customer or a contractor.</p>
<p>It does not include reasonable action to manage people. Assigning work, giving constructive feedback and fair discipline are part of your job. How you do them still matters: shouting at someone in front of the crew is not reasonable management.</p>
<h3>Your duties</h3>
<p>Under WorkSafeBC policy P2-23-2, supervisors must not bully or harass anyone at work, and must apply and follow the employer's policies and procedures. Workers must report what they see or experience. So when you see it or hear about it:</p>
<ul><li>Stop the behaviour and make sure the person is safe.</li>
<li>Take every report seriously. Never say "that's just how he is."</li>
<li>Do not promise complete secrecy. Say you will share it only with those who need to know.</li>
<li>Report it through the company procedure the same day. Do not run your own investigation.</li>
<li>Record the facts, and watch for retaliation: worse shifts, lost hours, threats or being shut out because someone spoke up. Report it at once.</li></ul>
<p>If the behaviour relates to race, sex, disability, religion, age or another protected characteristic, it may also be discrimination under BC's Human Rights Code. Threats or violence need an immediate response, including calling 911 if someone is in danger.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/health-safety/hazards-exposures/bullying-harassment" rel="noopener">Bullying and harassment</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-policies/policies-for-the-workers-compensation-act" rel="noopener">Policies for the Workers Compensation Act</a>, items P2-21-2, P2-22-1 and P2-23-2</li>
</ul>
""", ["Settle work conflicts early: hear each side, find the need, agree a change and check back.",
      "Reasonable management action is not harassment, but humiliating someone is never reasonable.",
      "When you see or hear about bullying, stop it, report it the same day and do not investigate alone."],
 "Find your company's bullying and harassment procedure. Write down who receives a report, who receives it if the report is about your own manager, and where the form is.",
 "A worker tells the supervisor in confidence that a coworker calls him insulting names. What is the best response?",
 ["Explain who must be told, then follow the procedure today", "Promise to keep it secret, as the worker asked for privacy", "Ask the crew in the next huddle whether anyone has seen it", "Suggest he ignore it unless the coworker does it again"], 0,
 "Supervisors must apply the employer's procedure, so complete secrecy cannot be promised."),

step("Motivate and recognize people", 6, """
<p>You probably do not control pay. You do control much of what makes a day at work good or bad: clear goals, fair treatment, useful feedback, and whether problems get fixed.</p>
<h3>Three needs</h3>
<p>Self-determination theory, a large body of research led by Edward Deci and Richard Ryan, says people are better motivated when three needs are met at work:</p>
<table><thead><tr><th>Need</th><th>What it means</th><th>What a supervisor can do</th></tr></thead><tbody>
<tr><td>Autonomy</td><td>Some say in how I work</td><td>Let the crew design the variety-pack table layout</td></tr>
<tr><td>Competence</td><td>I am good at this and improving</td><td>Teach a new station; show progress on the skills matrix</td></tr>
<tr><td>Relatedness</td><td>I belong and matter here</td><td>Learn names, eat with the crew, ask for opinions</td></tr>
</tbody></table>
<p>Fair pay and safe conditions still matter. A kind word does not replace a broken fan or an unfair schedule. Remove what frustrates people first.</p>
<h3>Recognition that works</h3>
<p>Good recognition is specific, prompt and true. "Good job, everyone" is polite and quickly forgotten. "Teresa, you taught Leila the glue check and she had no rejects today" tells the whole crew what matters.</p>
<ul><li>Recognize improvement and prevention, not only rescue. If only the person who saves the day is thanked, nobody is thanked for a quiet day.</li>
<li>Include quiet workers and the least popular jobs.</li>
<li>Ask what people prefer. Some hate public praise.</li>
<li>Pass credit upward by name.</li></ul>
<h3>Watch out for contests</h3>
<p>A prize for the fastest packer can push people to skip checks, hide injuries or stop helping each other. If you set a team goal, balance speed with quality and safety. Never reward low injury numbers in a way that discourages reporting.</p>
<h3>Ask before you lose someone</h3>
<p>Do not wait for an exit interview. Every few months ask each person: "What do you like about working here? What would you change? What do you want to learn next?" Then act on one answer. At Second Narrows Beverages, Jasleen learns that Sam wants lift truck work and that Teresa dislikes being interrupted by questions all day. She gives Teresa a fixed training hour, and both problems get smaller.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Deci, E. L., Olafsen, A. H. and Ryan, R. M. (2017), <a href="https://doi.org/10.1146/annurev-orgpsych-032516-113108" rel="noopener">Self-determination theory in work organizations: the state of a science</a>, <em>Annual Review of Organizational Psychology and Organizational Behavior</em>, 4, 19–43</li>
</ul>
""", ["People do better with some choice, growing skill and a sense of belonging.",
      "Make recognition specific, prompt and true, and thank prevention as well as rescue.",
      "Avoid contests that reward speed or low injury counts at the cost of quality or honest reporting."],
 "Name one specific, true thing each person on your team did well in the last two weeks. If you cannot for someone, observe their work tomorrow.",
 "Which recognition is most likely to encourage the behaviour a supervisor wants?",
 ["\"Sam, you tagged the bent pallet before it was loaded\"", "\"Great job this week, everyone, please keep up the work\"", "\"You are the only person here that I can truly rely on\"", "\"Our fastest packer this month will win a gift card\""], 0,
 "It names one specific, true action, so everyone knows what to repeat, and it does not set people against each other."),
]

M4 = [
step("Solve daily problems and escalate", 7, """
<p>Every shift brings problems. If you solve the same one each week, you are not solving it. The goal is to protect people and customers now, and to remove the cause afterwards.</p>
<h3>Contain first, then fix</h3>
<p><strong>Containment</strong> is a quick action that stops the harm from spreading: stop the machine, hold the pallets, sort the stock. It buys time. A <strong>corrective action</strong> removes the cause so that the problem does not return. Write both on the board so that a quick patch is not mistaken for the cure.</p>
<h3>A ten-minute problem routine</h3>
<ol><li><strong>Go and see.</strong> Look at the machine or product, not only the report. Keep hands out of a machine until it is stopped and locked out under your site's procedure. In BC, clearing a jam counts as maintenance.</li>
<li><strong>State it with numbers.</strong> "The labeller jammed 6 times this week, always with the narrow label roll."</li>
<li><strong>Ask why</strong> until you reach something you can change, and check each answer against evidence.</li>
<li><strong>Test one change,</strong> with an owner and a date.</li>
<li><strong>Check</strong> next week. If it worked, update the standard work and tell the other shifts.</li></ol>
<p>Larger problems need a full root cause analysis, covered in a separate Chmltech course.</p>
<h3>Escalate early and clearly</h3>
<p>To <strong>escalate</strong> is to pass a problem to someone with more authority or skill. It is not a failure. Failing to escalate is. Agree triggers in advance:</p>
<table><thead><tr><th>Trigger (example)</th><th>Who</th><th>How soon</th></tr></thead><tbody>
<tr><td>Injury, fire, spill or serious near miss</td><td>First aid or 911 as needed, then plant manager</td><td>Immediately</td></tr>
<tr><td>Suspect product may have shipped</td><td>Quality and plant manager</td><td>Immediately</td></tr>
<tr><td>Line down</td><td>Maintenance, then plant manager</td><td>10 min, then 30 min</td></tr>
<tr><td>Order will miss its truck</td><td>Planner</td><td>As soon as you can see it</td></tr>
</tbody></table>
<p>Use four short sentences: what happened, the effect, what you have done, and what you need. For example: "The labeller has been down 30 minutes. We will miss the 15:00 truck by about 150 cases. Maintenance is here and I have moved three people to variety packs. I need you to ask the customer for a 17:00 pickup."</p>
<h3>Close the loop</h3>
<p>Tell the person who raised a problem what happened to it. If the answer is no, say why. People stop reporting when reports disappear.</p>
""", ["Contain the problem to stop the harm, then remove the cause so it does not come back.",
      "Go and see, state it with numbers, ask why, test one change and check the result.",
      "Agree escalation triggers in advance, and say what happened, the effect, your action and your need."],
 "List three problems that came back this month. For each, write the containment, the likely cause you will check, one owner and one date.",
 "Mislabelled cases are found on a pallet. Which action is containment?",
 ["Hold and tag all the pallets made since the last good check", "Rewrite the changeover standard to add a label check step", "Train every operator again on how to change a label roll", "Buy a camera system that rejects any mislabelled case"], 0,
 "Holding the suspect pallets stops the harm from spreading. The other three are possible corrective actions for later."),

step("Manage your time and energy", 6, """
<p>New supervisors often finish exhausted and unable to say what they did all day. The day fills with interruptions unless you decide in advance what must happen.</p>
<h3>Protect a few fixed points</h3>
<p>Standard work is for you too. Put these in the calendar and let other things move around them:</p>
<ul><li>15 minutes before the crew starts: read the handover, check absences, set the plan. This is working time, so ask your manager how early starts and handovers are paid.</li>
<li>The huddle: 10 minutes.</li>
<li>Three walks of the area, at set times: 15 minutes each.</li>
<li>One 15-minute conversation with a team member.</li>
<li>30 minutes for messages, records and tomorrow's plan.</li>
<li>The handover: 15 minutes.</li></ul>
<p>That adds up to a little over two hours. The rest stays open for the shift, because problems will come.</p>
<h3>Sort interruptions</h3>
<p>Ask of each request: Is it a safety, quality or delivery risk now? If yes, act. If not: can someone else do it, can it wait for my 30 minutes, or should it not be done at all? When someone brings you a problem they could solve, ask, "What do you suggest?" before you take it over.</p>
<h3>Delegate properly</h3>
<p><strong>Delegating</strong> means handing over a task with the authority to do it, while you stay accountable. Say what result you need, by when, the limits, and when you will check. Choose people who will learn from it, not only the person who never says no. Do not delegate discipline, private matters or your own safety duties.</p>
<h3>Fatigue is a safety hazard</h3>
<p>WorkSafeBC notes that fatigue slows reaction time and weakens alertness, memory and decisions. Poor sleep, night shifts, extended hours and demanding work all add to it. Watch for it in your crew. Do not assign risky tasks to a person who seems unfit for the work, and call your manager. If the person must leave, arrange a safe way home. Your employer needs a clear process for this, so learn it.</p>
<p>The same applies to you. Take your breaks. Agree with your manager who covers your phone when you are off. After a hard shift, write down the open items, hand them over, and go home. If the load is too high week after week, bring your manager facts: hours, tasks and what will not get done.</p>
<p>If stress is affecting your health, talk to a health professional or your employer's assistance program, if it has one.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/health-safety/hazards-exposures/fatigue-impairment" rel="noopener">Fatigue impairment</a></li>
</ul>
""", ["Fix a few daily points, such as huddle, walks, one conversation and handover, and protect them.",
      "Act on safety, quality and delivery risks now; delegate, schedule or drop the rest.",
      "Treat fatigue as a hazard, in your crew and in yourself."],
 "Keep a simple log for two shifts: what interrupted you and who could have handled it. Choose two items to delegate, with a result, a date and a limit.",
 "Which task should a shift supervisor not delegate to a lead hand?",
 ["A private conversation about a worker's performance", "Updating the hourly board on the packing line", "Showing a new hire how to stack a finished pallet", "Counting label rolls before the afternoon changeover"], 0,
 "Private performance matters stay with the supervisor. The other tasks can be good chances to develop someone."),

step("Common new-supervisor mistakes", 6, """
<p>Almost every new supervisor makes some of these mistakes. Knowing the pattern helps you notice it sooner and recover.</p>
<h3>Eight patterns and what to do</h3>
<table><thead><tr><th>Mistake</th><th>What it causes</th><th>Do this instead</th></tr></thead><tbody>
<tr><td>Doing the work yourself</td><td>Nobody is watching the shift; nobody learns</td><td>Assign, coach, check</td></tr>
<tr><td>Staying "one of the gang"</td><td>Favourites, and rules nobody believes</td><td>Same rules, friendly manner</td></tr>
<tr><td>Coming in too hard</td><td>People hide problems</td><td>Listen for two weeks; act at once only on safety and conduct</td></tr>
<tr><td>Avoiding a hard talk</td><td>Good workers carry the load, then leave</td><td>Speak early, privately, with facts</td></tr>
<tr><td>Promising too much</td><td>Trust falls when you cannot deliver</td><td>"I will ask and tell you by Thursday"</td></tr>
<tr><td>Blaming the office</td><td>The team stops respecting you both</td><td>Question decisions privately, then explain them plainly</td></tr>
<tr><td>Hiding bad news</td><td>Small problems reach the customer</td><td>Escalate early, with a proposal</td></tr>
<tr><td>Changing everything at once</td><td>Nothing sticks</td><td>One or two changes at a time</td></tr>
</tbody></table>
<h3>When you get it wrong</h3>
<p>You will. A short, honest repair builds more trust than looking perfect:</p>
<ol><li>Say what you did: "I corrected you in front of the crew this morning."</li>
<li>Say what it caused: "That was embarrassing and it was not fair."</li>
<li>Say what you will do: "Next time I will speak to you alone."</li>
<li>Then do it.</li></ol>
<h3>Explaining a decision you disagree with</h3>
<p>Suppose head office moves a break time. Do not say, "I think it's stupid too, but they told me to." Raise your concern with your manager first, with facts. Then tell the crew what is changing, why, what is still open, and where to send questions. You can say honestly, "I raised your concern about the bus times, and Anika will answer by Friday." If a decision seems unsafe or unlawful, do not pass it on. Stop and escalate it.</p>
<h3>Find support</h3>
<p>Pick one experienced supervisor to talk with every two weeks. Ask your manager for feedback on one thing at a time, such as how you run the huddle. WorkSafeBC also offers a free online course, Supervising for Safety, for supervisors in any industry.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/resources/health-safety/interactive-tools/supervising-for-safety-course" rel="noopener">Supervising for Safety course</a></li>
</ul>
""", ["The most common trap is doing the old job instead of the new one.",
      "Repair a mistake quickly: say what you did, what it caused and what you will change.",
      "Raise disagreement privately with your manager, then explain decisions plainly to the team."],
 "Choose the two mistakes in the table that are most like you. For each, write one early warning sign and one sentence you will say or action you will take instead.",
 "Head office changes the break schedule and the crew is annoyed. The supervisor also dislikes it. What is the best response?",
 ["Explain the reason and take concerns to the manager", "Tell the crew that you think it is a bad decision too", "Quietly let the crew keep to the old break schedule", "Tell the crew the matter is closed, so stop asking"], 0,
 "Explain the decision and carry the concerns upward. Joining the complaint or ignoring the change damages trust on both sides."),

step("Your one-page 90-day plan", 8, """
<p>You now have the pieces. This lesson turns them into one page that you can agree with your manager and review every month.</p>
<h3>How to use the 90 days</h3>
<ul><li><strong>Days 1 to 30, learn and steady:</strong> agree your authority, learn the safety duties, meet each person, start the huddle.</li>
<li><strong>Days 31 to 60, run by the numbers:</strong> hourly board, staffing calculation, skills matrix, first training.</li>
<li><strong>Days 61 to 90, improve:</strong> remove one repeated problem, delegate two tasks, ask for feedback.</li></ul>
<h3>Fill in your plan</h3>
<p>Copy the table. The middle column shows Jasleen's entries at Second Narrows Beverages, the fictional company in this course. Write your own in the last column.</p>
<table><thead><tr><th>Item</th><th>Example</th><th>My entry (write here)</th></tr></thead><tbody>
<tr><td>Authority agreed with my manager (date)</td><td>Four-level list agreed, day 5</td><td></td></tr>
<tr><td>Safety: my duties and contacts</td><td>Site orientation; committee contact met, day 3</td><td></td></tr>
<tr><td>One-to-one talks with each person</td><td>14 talks by day 20</td><td></td></tr>
<tr><td>Expectations page shared</td><td>Day 10, eight points</td><td></td></tr>
<tr><td>Huddle and handover routine</td><td>Huddle 06:30 daily; handover form in use</td><td></td></tr>
<tr><td>Main measure: now and goal</td><td>Canning attainment 90.5% to 95%</td><td></td></tr>
<tr><td>Skill gap to close</td><td>Labeller: from 1 to 2 people at level 2 or 3</td><td></td></tr>
<tr><td>Repeated problem to remove</td><td>Labeller jams, by day 75</td><td></td></tr>
<tr><td>Two tasks to delegate, and to whom</td><td>Board totals to Sam; pack training to Teresa</td><td></td></tr>
<tr><td>My habit to change</td><td>Stop fixing the labeller myself</td><td></td></tr>
<tr><td>Reviews with my manager</td><td>Days 30, 60 and 90</td><td></td></tr>
</tbody></table>
<h3>Review it honestly</h3>
<p>At each review ask three questions. What improved, with a number? What did the team tell me? What will I stop, start or continue? Ask two team members the same questions. If something slipped, cut the plan rather than your sleep.</p>
<h3>Where to go next</h3>
<ul><li><strong>Change Management Foundations:</strong> when you need to lead your team through a new system or structure.</li>
<li><strong>Root Cause Analysis and Problem Solving:</strong> to remove repeated problems for good.</li>
<li><strong>Workplace Transformation via 5S Mastery:</strong> to build an organized, safer work area with your crew.</li></ul>
""", ["Learn and steady first, run by the numbers next, then improve one thing.",
      "Give each item a date, a number or a name so that you can review it.",
      "Review with your manager at days 30, 60 and 90, and ask the team too."],
 "Fill in the last column today, even with rough answers. Book the three review meetings with your manager before you close this page.",
 "Which goal is best suited to a one-page 90-day plan?",
 ["Raise canning attainment from 90.5% to 95% by day 90", "Become a much better leader and communicator on shift", "Fix all the equipment, staffing and quality problems", "Make sure that everyone on the shift is always happy"], 0,
 "It has a starting point, a target and a date, so progress can be checked."),
]

SCEN = dict(
 start="friend",
 curve_title="Projected shift performance after the promotion", curve_from_start=True, curve_start="start", curve_you="Your shift's projected performance", curve_ref="A well-led shift",
 outcome_label="Outcome · 12 weeks after the promotion",
 meters=[dict(key="adoption", label="Shift performance outlook", unit="%", start=40, floor=10),
         dict(key="trust", label="Team trust", unit="/100", start=40)],
 nodes={
  "friend": dict(week="Week 1", title="The friend who wanted the job",
   text="Marc also applied for the supervisor job. He is Jasleen's friend and the only person who can run the labeller alone. In the lunchroom he says, loudly, \"So, do I call you boss now?\" People laugh and wait.",
   choices=[
    dict(label="Tell him firmly, in front of everyone, that things are different now.", next="short", fx=dict(adoption=-4, trust=-9),
         why="A public put-down makes Marc lose face and tells the crew that jokes are risky. The authority gained is thin."),
    dict(label="Promise him the easier jobs, to make up for his disappointment.", next="short", fx=dict(adoption=-6, trust=-8),
         why="A private favour does not stay private. The crew sees one set of rules for friends and another for everyone else."),
    dict(label="Smile it off, then talk privately: say you value him, and that the same rules apply to all.", next="short", fx=dict(adoption=9, trust=9),
         why="An early, private and honest talk protects the friendship and the fairness of the shift."),
   ]),
  "short": dict(week="Week 2", title="One person short",
   text="One of the eight variety-pack builders is off sick. The target is 2,400 cases. Seven people will build about 2,205. The canning line is down for planned maintenance until noon. It is 07:00 and the truck leaves at the end of the shift.",
   choices=[
    dict(label="Join the table yourself all day so the team can catch up.", next="late", fx=dict(adoption=-5, trust=3),
         why="The crew likes the help, but nobody is running the shift. The maintenance job runs late, and you find out only at noon."),
    dict(label="Work out the gap, then borrow a trained person from the canning line, with overtime as backup.", next="late", fx=dict(adoption=9, trust=6),
         why="A number turns a worry into choices. Using a trained person who is free costs least and keeps you available."),
    dict(label="Tell the crew to work faster and skip the pack check today.", next="late", fx=dict(adoption=-9, trust=-8),
         why="Speed bought by skipping checks comes back as rejects, and the crew learns that quality is optional."),
   ]),
  "late": dict(week="Week 4", title="Marc is late again",
   text="Marc has started late three times this week. Each time the labeller waited and so did five people. Teresa asks you quietly, \"Is it because he's your friend?\"",
   choices=[
    dict(label="Meet Marc privately with the dates, listen, and involve HR if a personal reason comes up.", next="insult", fx=dict(adoption=9, trust=9),
         why="Facts, listening and a follow-up date deal with the lateness. HR helps because family status may be involved."),
    dict(label="Send the whole crew a message reminding everyone to be on time.", next="insult", fx=dict(adoption=-5, trust=-7),
         why="Thirteen other people feel accused and the one person concerned may not see himself in it."),
    dict(label="Give him a written warning straight away, so that nobody can say you have favourites.", next="insult", fx=dict(adoption=-3, trust=-6),
         why="Formal discipline before hearing him, and without HR, is unfair and risky. It may also punish a protected reason."),
   ]),
  "insult": dict(week="Week 6", title="A name that is not a joke",
   text="Leila, the newest hire, tells you a coworker keeps calling her an insulting nickname about her accent. She asks you not to make a fuss.",
   choices=[
    dict(label="Respect her wish and just keep an eye on it.", next="jams", fx=dict(adoption=-6, trust=-8),
         why="It feels kind, but supervisors must apply the employer's procedure. Silence lets the behaviour continue."),
    dict(label="Thank her, explain who has to be told, stop the behaviour and report it today under the company procedure.", next="jams", fx=dict(adoption=8, trust=10),
         why="She is protected and the process is fair to both people. An insult about an accent may also be discrimination, so HR needs to know today."),
    dict(label="Raise it in the huddle and ask the person responsible to own up.", next="jams", fx=dict(adoption=-5, trust=-10),
         why="This exposes Leila in front of everyone and damages a fair process."),
   ]),
  "jams": dict(week="Week 8", title="The labeller jams again",
   text="The board shows the labeller is still the top loss. You know the machine well and can lock it out and clear a jam faster than anyone. Your manager asks how you will fix it for good.",
   choices=[
    dict(label="Go and see with Marc and maintenance, test one change to the label roll, and train Sam on the labeller.", next=None, fx=dict(adoption=10, trust=6),
         why="You attack the cause, share the skill and remove the dependence on one person."),
    dict(label="Keep clearing the jams yourself; nobody is faster.", next=None, fx=dict(adoption=-7, trust=-2),
         why="Fast containment is not a cure. The jams return, each one exposes someone to the machine, and your old job comes back too."),
    dict(label="Ask for a new labeller and wait for the budget.", next=None, fx=dict(adoption=-5, trust=-3),
         why="A new machine may be right one day, but nobody has checked the cause, and the losses go on."),
   ]),
 },
 endings=[
  dict(min=65, title="A shift that runs well", text="Output is steadier, problems surface early, and a second person can run the labeller. Marc is a respected trainer. The crew says Jasleen is fair, even when they do not like the answer."),
  dict(min=45, title="Getting there", text="Some routines work, but a few decisions cost performance or trust. Pick the weakest one, repair it openly with the team and carry on."),
  dict(min=0, title="Fighting fires", text="Jasleen works harder than anyone and the shift still slips. People keep quiet about problems. Try again, and look for choices that use facts, privacy and other people's skills."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to show common patterns, not measured values. Real cases need your company's policies and HR advice.",
)

course = dict(
 id="frontline-supervisor-essentials",
 title="Frontline Supervisor Essentials",
 tagline="Move from doing the work to leading it: run a safe, productive shift, coach people and solve daily problems.",
 summary=("A practical first course for new supervisors, lead hands and team leads: run a safe shift, use simple numbers, coach people and handle problems. "
          "You will learn a supervisor's health and safety duties in BC, how to run a huddle and handover, staff to demand, use a visual board "
          "and a skills matrix, give feedback, deal with performance and conflict, and escalate well. A fictional Vancouver beverage co-packer "
          "runs through every module, and you finish with a one-page 90-day plan. General information only, not legal or HR advice."),
 audience=["Newly promoted supervisors and lead hands",
           "Team leads in warehouses, plants, shops and services",
           "Experienced workers preparing for their first leadership role",
           "Managers who develop and support frontline supervisors"],
 outcomes=["Explain how the supervisor's role, responsibility and authority differ from a worker's",
           "Describe a supervisor's main health and safety duties in BC",
           "Calculate people needed, expected output, gap and overtime for a shift",
           "Run a huddle, handover, visual board and skills matrix",
           "Give feedback and handle performance, conflict and respect issues properly",
           "Solve and escalate daily problems, and write a 90-day plan"],
 modules=[
  dict(title="Your New Role", summary="The shift from peer to supervisor, health and safety duties in BC, clear expectations, trust and fairness.", steps=M1),
  dict(title="Run the Shift with Numbers", summary="Huddle and handover, staffing to demand, the visual board, standard work and the skills matrix.", steps=M2),
  dict(title="Lead People", summary="Feedback and coaching, performance problems, conflict and respect, motivation and recognition.", steps=M3),
  dict(title="Sustain It and Grow", summary="Daily problem solving, time and energy, common mistakes and your 90-day plan.", steps=M4),
 ],
 labs=[
  dict(id="fse-authority", type="classify", title="Decide, tell, ask or stop?", after_step=4,
       intro="Ten situations on Jasleen's shift at Second Narrows Beverages, a fictional co-packer. Choose the right level of authority for each, using the four-level list from the first lesson. Assume the limits shown there; your own company may set different ones.",
       config=dict(categories=["Decide", "Decide and tell", "Ask first", "Stop and report"], items=[
        dict(text="Swap two trained people between the filler and the palletizer for the afternoon.", answer=0, why="Moving people between tasks they are trained for is a normal shift decision."),
        dict(text="Keep three people who agree to stay for 30 minutes of paid overtime to finish an order.", answer=1, why="A small overtime cost is within the limit, but your manager should hear about it the same day."),
        dict(text="Give an operator a written warning for repeated lateness.", answer=2, why="Formal discipline needs HR or your manager before anything is said or written."),
        dict(text="The guard on the case sealer is missing and the machine is running.", answer=3, why="An unguarded machine can injure someone now. Stop it safely and report it."),
        dict(text="Change the order of topics in the start-of-shift huddle.", answer=0, why="How you run your own huddle is yours to decide."),
        dict(text="Promise a worker a permanent change of hours for a medical reason.", answer=2, why="This may involve the duty to accommodate. HR or your manager must handle it with you."),
        dict(text="A worker refuses a task because of a strong chemical smell in the room.", answer=3, why="Move people out, stay out yourself and report now. Only trained, equipped people go in to check. The refusal still has to be investigated immediately. Never pressure the worker or simply reassign the task."),
        dict(text="Hold one pallet for a quality check, which makes a small order 20 minutes late.", answer=1, why="Holding suspect product is right. Tell your manager the same day because a customer is affected."),
        dict(text="Tell a job applicant what hourly pay the company will offer.", answer=2, why="Pay is set by the company. Ask before you say anything a person may rely on."),
        dict(text="Choose who trains the new hire on variety packs this week.", answer=0, why="Pairing a learner with a qualified trainer is part of assigning the work."),
       ])),
  dict(id="fse-shift-staffing", type="calc", title="Shift staffing and output calculator", after_step=8,
       intro="Enter a target, a labour standard and the people you have. The starting numbers are the variety-pack team at Second Narrows Beverages from the staffing lesson.",
       config=dict(calc="shift_staffing", note="For work paced by people, not by a machine. Assumes everyone is trained and overtime runs at the same pace. The cost uses BC's daily thresholds (time and a half after 8 hours, double time after 12) and leaves out weekly overtime, averaging agreements, union terms and benefits. Check fatigue before you plan overtime.")),
  dict(id="fse-first-weeks", type="scenario", title="Jasleen's first eight weeks", after_step=14,
       intro="You are Jasleen, newly promoted at Second Narrows Beverages, a fictional Vancouver co-packer. Make five decisions and watch their effect on the shift's performance and on trust.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Two roles", title="Skilled worker and supervisor", caption="Toggle between the two roles. Both matter, but they are measured in different ways.",
       config=dict(neutral=True, left=dict(title="Skilled worker", points=["Judged on personal output", "Fixes the problem", "Knows one or two jobs deeply", "Raises concerns to the supervisor"]),
                   right=dict(title="Supervisor", points=["Judged on the whole shift", "Makes sure it gets fixed, and others learn", "Knows who can do each job", "Acts on concerns and escalates them"]))),
  dict(step=2, type="flow", title="When a worker refuses unsafe work (BC)", caption="Click each step. This is a summary of section 3.12 of the OHS Regulation; follow your employer's written procedure.",
       config=dict(steps=[dict(label="Report", text="The worker tells the supervisor or employer about the condition immediately."),
                          dict(label="Investigate", text="The supervisor investigates immediately, and fixes the condition or explains why there is no undue hazard."),
                          dict(label="Look again", text="If the worker still refuses, investigate with the worker and a worker from the committee or union present. If there is none, the refusing worker chooses another available worker."),
                          dict(label="Call officer", text="If it is still not settled, both sides notify a WorkSafeBC prevention officer immediately.")])),
  dict(step=5, type="timeline", title="A supervisor's shift", caption="Click each part of the day to see its fixed points.",
       config=dict(phases=[dict(label="Before", title="Prepare", items=["Read the handover", "Check absences", "Set the plan"]),
                           dict(label="Start", title="Huddle", items=["Safety first", "Yesterday and today", "Your turn"]),
                           dict(label="During", title="Walk and act", items=["Hourly board", "Two or three walks", "One good conversation"]),
                           dict(label="End", title="Hand over", items=["Written form", "Talk face to face", "Walk the area"])])),
  dict(step=7, type="bars", title="Where 200 cases were lost", caption="Cases lost by cause on the canning line in one shift. One cause explains most of the gap.",
       config=dict(unit="cases", items=[dict(label="Labeller jam", value=120, highlight=True), dict(label="Changeover", value=60), dict(label="Short stops", value=20)],
                   note="Lost cases = 2,100 target − 1,900 made = 200. The labeller jam alone is 60% of the loss.")),
  dict(step=10, type="stack", title="From expectation to formal process", caption="Click each layer, from the bottom up. Most problems should be solved in the lower layers.",
       config=dict(top_label="Rarely needed", layers=[dict(label="Clear standard", text="The person knows what is expected and why."),
                                                     dict(label="Feedback", text="Quick, private and factual, on the same shift."),
                                                     dict(label="Private talk", text="Facts, effect, listening, an agreed change, a follow-up date and a short note."),
                                                     dict(label="Formal process", text="Led with HR or your manager, following company policy and any union contract.")])),
  dict(step=13, type="cycle", title="The daily problem loop", caption="Click each stage. Skipping the last two is why problems come back.",
       config=dict(center="Every day", stages=[dict(label="Contain", text="Protect people and customers: stop, hold, tag or sort."),
                                               dict(label="Go and see", text="Look at the real thing and state the problem with numbers."),
                                               dict(label="Find why", text="Ask why and check each answer against evidence."),
                                               dict(label="Test", text="Try one change, with an owner and a date."),
                                               dict(label="Standardize", text="If it worked, update standard work and tell the other shifts.")])),
 ],
 exam=[
  E("What changes most when a skilled worker becomes a supervisor?", ["Results now come through other people's work", "Personal output must be higher than the crew's", "Safety becomes the safety committee's duty alone", "All technical knowledge of the job loses its value"], 0, "A supervisor is judged on the whole shift, so results depend on other people."),
  E("Karim leads four people on a loading dock and directs their work, but his title is still 'shipper'. How does WorkSafeBC policy see him?", ["He can be a supervisor, because he directs the work", "He is not a supervisor until his job title changes", "He is a supervisor only if he leads ten people or more", "He is not one, because only managers can supervise"], 0, "The policy looks at what a person does (instructs, directs and controls workers), not the title."),
  E("A worker refuses a task as unsafe. You investigate and find no hazard, but he still refuses. What comes next under BC rules?", ["Investigate again with him and a second worker present", "Send him home without pay for refusing a direct order", "Ask another worker to do it without mentioning the refusal", "Wait for the next monthly safety committee meeting"], 0, "Section 3.12 calls for a second look with the worker and a committee, union or chosen worker present, then a prevention officer if needed."),
  E("Which expectation is written as visible behaviour?", ["Tag any damaged case and place it in bay 4", "Show more ownership of quality on the line", "Always keep a positive attitude at the station", "Take more pride in how the area looks each day"], 0, "Anyone can see whether the case was tagged and placed in bay 4."),
  E("A friend on your crew asks to be left off the least popular task. What is the fairest response?", ["Use a posted rotation of all the trained people", "Agree this once, but ask him to keep it quiet", "Give him the task twice, to prove you are neutral", "Let the newest worker take his turn from now on"], 0, "A visible method treats friends and others the same way, and only trained people do the job. Punishing a friend is not fair either."),
  E("What is the main purpose of a start-of-shift huddle?", ["Share the plan and raise problems early", "Solve each technical problem in full detail", "Review each person's individual performance", "Replace the written handover between shifts"], 0, "The huddle aligns the crew and brings up problems, which are solved afterwards."),
  E("An outgoing supervisor leaves a detailed written note and goes home before the next one arrives. What is missing?", ["A two-way talk so the incoming person can ask", "A copy of the note for each worker on the crew", "A longer note that lists every event of the shift", "A signature from the plant manager on the note"], 0, "Good handover is face to face and two-way as well as written."),
  E("A packer is paid for 8 hours, of which 1 hour is not productive. The standard is 40 orders an hour and you plan at 90%. How many orders should you expect from one packer in a shift?", ["252", "280", "288", "320"], 0, "(8 − 1) × 40 × 0.90 = 252. Forgetting the 90% gives 280, and forgetting the lost hour gives 288."),
  E("The target is 1,900 units and one person makes 252 in a shift. You have 7 people. How big is the gap?", ["136 units short", "116 units short", "384 units short", "No gap at all"], 0, "7 × 252 = 1,764, and 1,900 − 1,764 = 136 units short."),
  E("A bottling line is limited by its filler. The supervisor adds two people to the line. What will most likely happen?", ["Output stays about the same, since the filler sets the pace", "Output rises in proportion to the number of people added", "The filler speeds up to match the larger crew on the line", "Downtime falls to zero, as more people watch the machines"], 0, "On machine-paced work, the slowest machine sets the output."),
  E("A crew of 5 works 8 paid hours each and makes 1,500 units, of which 60 are rejected. What is the output of good units per labour-hour?", ["36.0", "37.5", "180.0", "288.0"], 0, "1,440 good units ÷ (5 × 8 = 40 labour-hours) = 36.0. Using all 1,500 units gives 37.5."),
  E("An hourly board always shows green, yet the shift misses its target most days. What is the most likely reason?", ["People do not feel safe writing down bad hours", "The board is too large for the crew to read easily", "The target is missed only on the night shift", "The team has too many trained people on the line"], 0, "If red brings blame, people record green. The supervisor's reaction decides how honest the board is."),
  E("In the four-step method for teaching a job, what comes right after presenting it?", ["The learner tries it and explains it back", "The learner works alone for the first full shift", "The trainer signs the learner off as qualified", "The learner reads the written standard at home"], 0, "The steps are prepare, present, try out and follow up."),
  E("Why is it risky to give feedback about a person's character?", ["It pulls attention from the task to the self", "It is against the law in every Canadian province", "It takes much longer than feedback about work", "It can only be given by a trained HR specialist"], 0, "Kluger and DeNisi argued that feedback is less effective when attention moves toward the self."),
  E("A normally reliable worker has started making errors. In a private talk she mentions a new medication. What should the supervisor do?", ["Keep it private, keep her safe and involve HR now", "Ask her for the name of the drug and look it up", "Warn the crew, so that they can check her work", "Begin written warnings, as the errors are on record"], 0, "Health information is private and accommodation may be needed. Safety comes first, with HR's help."),
  E("Which of these is reasonable management action rather than bullying?", ["Privately telling a worker his count was wrong", "Mocking a worker's mistake at the morning huddle", "Shouting at a worker who asked for more training", "Giving a new hire an embarrassing 'welcome' task"], 0, "Constructive feedback on work, given respectfully, is part of managing. The others humiliate."),
  E("Your manager offers a prize to the shift with the fewest reported injuries. What is the main concern?", ["People may stop reporting injuries", "The prize may be too small to motivate", "Only one of the shifts can win the prize", "Injuries have no link with motivation"], 0, "Rewarding low reports can hide injuries. BC law also forbids employers and supervisors to discourage reports to WorkSafeBC. Reward hazard reporting instead."),
  E("A filler has leaked four times this month. Each time the operator tightened the same fitting. What is missing?", ["A corrective action that removes the cause", "A faster way for operators to tighten the fitting", "A second operator to watch for the next leak", "A warning to the operator who tightened it last"], 0, "Tightening is containment. The leak returns because the cause was never found and removed."),
  E("Which message is the best escalation to a plant manager?", ["\"Line 2 down 30 min, truck at risk, mechanic here, please call the customer\"", "\"We are having another really bad day down here, and everybody is getting upset\"", "\"Line 2 stopped again, and I did tell people last month that this would happen\"", "\"No action needed from you, but there may possibly be some kind of issue today\""], 0, "It gives the event, the effect, the action taken and the request."),
  E("A new supervisor works through every break, answers calls at home and clears each jam herself. What should she change first?", ["Delegate suitable tasks and protect fixed routines", "Come in two hours earlier to get ahead of the work", "Stop the daily huddle, since it takes ten minutes", "Ask the crew not to report problems until Friday"], 0, "Delegating and keeping a few fixed points protects both the shift and her energy. Longer hours add fatigue."),
 ],
)

if __name__ == "__main__":
    write(course, "frontline-supervisor", __file__, lengths=True, shuffle_seed=1208, links=True)
