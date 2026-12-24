"""Deep-dive sections, practice problems, capstone case and extra exam questions for owner_to_leader.py (Draft V4, Dec 2026).
All case numbers are invented and were recomputed in Python. DEEP[lesson] = (title, html); PRACTICE[lesson] = [(question, solution html), ...]."""
from _common import E

DEEP = {
2: ("Read the audit: interruptions, busy seasons and noise", r"""
<p>The table in this lesson shows where 58 hours went. It does not show how broken those hours were, or whether March looks like July. Victor asks three more questions of the same sheet.</p>
<h4>What does an interruption really cost?</h4>
<p>Victor times ten questions. The talk takes 4 minutes on average. Getting back to the earlier task takes another 6. With 42 questions a week:</p>
<table><thead><tr><th>Questions a week</th><th>Minutes each</th><th>Hours a week</th></tr></thead><tbody>
<tr><td>The 29 that others could answer</td><td>4 + 6</td><td><strong>4.8</strong></td></tr>
<tr><td>The 13 that need him</td><td>4 + 6</td><td><strong>2.2</strong></td></tr>
<tr><td>All 42</td><td>4 + 6</td><td><strong>7.0</strong></td></tr>
</tbody></table>
<p>These 7 hours are not extra. They are hidden inside the six categories, so do not add them to the 58. Ten timed questions are a small sample, so call it "about seven".</p>
<p>Be careful with famous numbers about lost minutes. In one laboratory study of 48 people, interrupted people finished an email task <em>faster</em>, but reported more stress and time pressure. Time your own week instead.</p>
<h4>Is this a normal season?</h4>
<p>The audit weeks in March had 11 emergency calls each. Last summer had 19 a week, for 13 weeks. Of the 13 hours that Victor spends on daily problems, 9 depend on emergency calls. So a summer week looks like this:</p>
\[ 58 - 9 + 9 \times \frac{19}{11} \approx 64.5 \text{ hours} \]
<p>The estimate assumes that each call takes the same time in summer. It still gives a useful warning: hand over dispatch <em>before</em> June. If the handover starts in July, Priya learns the job in its hardest month, and Victor will be tempted to take it back.</p>
<h4>Signal or noise?</h4>
<p>Victor's two weeks were 55 and 61 hours, with an average of 58. So his weeks can differ by 6 hours when nothing has changed. If the day 90 audit shows 55, he has proved nothing. If it shows 49, as his plan says, the change is larger than that swing. Two weeks are little evidence of a normal range, so if you are unsure, record one more week.</p>
<h4>What experienced people check</h4>
<ul><li><strong>Blocks, not totals.</strong> Eight hours of owner work in fourteen short pieces is not eight hours of thinking. Count the blocks of 90 minutes or more. Victor has two.</li>
<li><strong>One-time events.</strong> Mark them. An insurance claim in week one is not a weekly task.</li>
<li><strong>The letter M.</strong> Ask a colleague to mark the same list. Owners write M for tasks that others already do on the owner's days off.</li></ul>
<h4>Source</h4>
<ul class="sources"><li>Mark, G., Gudith, D. and Klocke, U. (2008), <a href="https://interruptions.net/literature/Mark-CHI08.pdf" rel="noopener">The cost of interrupted work: more speed and stress</a>, <em>Proceedings of CHI 2008</em></li></ul>
"""),
5: ("A handover written in full, and a failed one repaired", r"""
<h4>One full page: purchasing goes to Priya</h4>
<p>On day 61, Victor hands over parts purchases up to CA$5,000. He writes it down:</p>
<table><thead><tr><th>Point</th><th>What Victor writes</th></tr></thead><tbody>
<tr><td>Result</td><td>Parts for 95% of planned jobs are here the day before the job. Parts cost stays within each job's budget</td></tr>
<tr><td>Level and limits</td><td>Level 4 until day 90, then level 5. Up to CA$5,000 for the whole purchase. No contract longer than 12 months. You never release a payment alone for anything you ordered or approved</td></tr>
<tr><td>Means</td><td>Price lists, last year's purchases, two hours with me, an introduction to our four main suppliers</td></tr>
<tr><td>Checks</td><td>Until day 90: a weekly list of purchases above CA$1,000. Later: the monthly audit</td></tr>
<tr><td>Playback</td><td>"I buy anything up to 5,000 for an approved job. If a job goes over its parts budget, you hear before I order, not after."</td></tr>
</tbody></table>
<p>The playback added something. Victor had not said when he wants to hear about a budget problem. Priya's version is better than his, so it goes on the page.</p>
<h4>A handover that failed</h4>
<p>In January, Victor told Dale, "Can you look after training? Keep me in the loop." Six weeks later, Dale had forwarded two course brochures. Nobody was trained. Victor thought, "He is not interested." Dale thought, "I sent him the options, and he never answered."</p>
<p>Both were waiting. Look for the missing points before you look for a guilty person:</p>
<ul><li><strong>Result:</strong> "training" is a topic, not a result.</li>
<li><strong>Level:</strong> Dale worked at level 2, recommend. Victor expected level 4.</li>
<li><strong>Means:</strong> no budget and no hours away from jobs.</li>
<li><strong>Checks:</strong> "keep me in the loop" has no date.</li>
<li><strong>Playback:</strong> none.</li></ul>
<h4>The same task, repaired</h4>
<blockquote><p>"Dale, I gave you a topic and no authority. That was my mistake. Here is a better version. By June 30, a second technician can diagnose rack systems without you, shown on three jobs while you watch. Choose the person with Priya. Decide, act, and tell me the same day. You have CA$3,000 and four hours a week. We look at it on the first Monday of each month. What did you hear?"</p></blockquote>
<h4>Which level, when you are not sure?</h4>
<p>Ask two questions. Can the decision be reversed? How many good examples have you seen?</p>
<table><thead><tr><th></th><th>Few good examples yet</th><th>Many good examples</th></tr></thead><tbody>
<tr><td><strong>Easy to reverse, low cost</strong></td><td>Level 3 or 4</td><td>Level 5</td></tr>
<tr><td><strong>Hard to reverse, high cost</strong></td><td>Level 1 or 2</td><td>Level 3 or 4</td></tr>
</tbody></table>
<p>A level can also go down, for one task and for a stated time. Say why, and say what brings it back. Otherwise, the person hears "I do not trust you". Keep it small and agree on it together. In BC, taking away much of a manager's authority or duties without agreement can be treated like a demotion (Lesson 12). Get advice first.</p>
<h4>Source</h4>
<ul class="sources"><li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-8-section-66" rel="noopener">Employment Standards Act, section 66, guidelines on altered conditions</a></li></ul>
"""),
6: ("Set a limit from your own purchases", r"""
<p>Where does CA$5,000 come from? Many owners pick a round number. Victor takes the 620 job purchases that he approved last year and sorts them by size.</p>
<table><thead><tr><th>Size (CA$)</th><th>Purchases</th><th>Average (CA$)</th><th>Total (CA$)</th></tr></thead><tbody>
<tr><td>Up to 500</td><td>372</td><td>220</td><td>81,840</td></tr>
<tr><td>500 to 1,000</td><td>104</td><td>740</td><td>76,960</td></tr>
<tr><td>1,000 to 2,500</td><td>72</td><td>1,650</td><td>118,800</td></tr>
<tr><td>2,500 to 5,000</td><td>41</td><td>3,600</td><td>147,600</td></tr>
<tr><td>5,000 to 10,000</td><td>21</td><td>7,200</td><td>151,200</td></tr>
<tr><td>Above 10,000</td><td>10</td><td>17,500</td><td>175,000</td></tr>
<tr><td><strong>All purchases</strong></td><td><strong>620</strong></td><td></td><td><strong>751,400</strong></td></tr>
</tbody></table>
<h4>What still reaches Victor at each limit?</h4>
<table><thead><tr><th>Limit (CA$)</th><th>Approvals left</th><th>Share of approvals</th><th>Share of the money he still sees</th></tr></thead><tbody>
<tr><td>500</td><td>248</td><td>40%</td><td>89%</td></tr>
<tr><td>2,500</td><td>72</td><td>12%</td><td>63%</td></tr>
<tr><td><strong>5,000</strong></td><td><strong>31</strong></td><td><strong>5%</strong></td><td><strong>43%</strong></td></tr>
<tr><td>10,000</td><td>10</td><td>2%</td><td>23%</td></tr>
</tbody></table>
<p>At CA$5,000, he drops 589 approvals and still sees 43% of the money. A limit of CA$10,000 removes only 21 more approvals a year, but CA$151,200 more passes without him. That is a poor trade for now.</p>
<h4>What risk is left?</h4>
<p>First ask what the approvals did. Last year, Victor changed 12 of the 620 purchases. Nine of those were above CA$5,000. So in 589 smaller approvals, he changed three. An approval that almost never changes anything adds little. But people may be careful because they know that someone looks. So keep the monthly audit when the approval goes.</p>
<p>Then estimate errors. In a random sample of 40 purchases between CA$500 and CA$5,000, two were wrong (5%), and each cost about CA$300 to correct. For all 217 purchases of this size, that suggests 217 × 5% × 300 = about <strong>CA$3,300 a year</strong>. The sample is small, so the real figure could be several times higher. A single purchase inside the limit can still lose up to CA$5,000.</p>
<h4>Where an amount is the wrong limit</h4>
<ul><li><strong>Small but long.</strong> A software contract at CA$80 a month for 36 months is CA$2,880, and it may renew by itself. Limit the length too.</li>
<li><strong>Small but many.</strong> Give a budget per job or month as well as a limit per purchase.</li>
<li><strong>Small but sensitive.</strong> New suppliers and bank changes follow their own rule at any amount.</li></ul>
<h4>Watch the edge</h4>
<p>After three months, list the purchases just below the limit. In all of last year, three were between CA$4,500 and CA$5,000. If this quarter alone has seven, look at them. It is a clue, not proof. Perhaps prices rose, and the limit needs a review. Check for the same supplier, the same week and the same job.</p>
"""),
8: ("Three cases, and the month when cash is lowest", r"""
<h4>Low, plan and high</h4>
<p>One result gives false comfort. Change several inputs together, and use reasons, not wishes.</p>
<table><thead><tr><th></th><th>Low</th><th>Plan</th><th>High</th></tr></thead><tbody>
<tr><td>Hours handed over a week</td><td>16</td><td>20</td><td>20</td></tr>
<tr><td>Share used well</td><td>50%</td><td>60%</td><td>70%</td></tr>
<tr><td>Value of an hour (CA$)</td><td>140</td><td>180</td><td>200</td></tr>
<tr><td>Ramp-up (months)</td><td>6</td><td>4</td><td>3</td></tr>
<tr><td>First-year result (CA$)</td><td>−61,680</td><td>−15,600</td><td>+15,600</td></tr>
<tr><td><strong>Result of a full year, once it works (CA$)</strong></td><td><strong>−38,240</strong></td><td><strong>+11,680</strong></td><td><strong>+42,400</strong></td></tr>
</tbody></table>
<p>All three use 48 weeks and the same cost: CA$92,000 a year and CA$10,000 once. In the low case, the plan never pays for itself. The low case is not a disaster. It is four ordinary disappointments at once.</p>
<h4>Value is not cash</h4>
<p>The wages leave every month. The money from new contracts comes later. Suppose that customers pay two months after the value is earned. The table shows the total change in cash since the start:</p>
<table><thead><tr><th>End of month</th><th>All 12 hours bring cash (CA$)</th><th>Only half of them do (CA$)</th></tr></thead><tbody>
<tr><td>1</td><td>−17,667</td><td>−17,667</td></tr>
<tr><td>3</td><td>−31,920</td><td>−32,460</td></tr>
<tr><td>6</td><td><strong>−38,720</strong></td><td>−47,360</td></tr>
<tr><td>12</td><td>−32,880</td><td>−67,440</td></tr>
<tr><td>24</td><td>−21,200</td><td>−107,600</td></tr>
</tbody></table>
<p>In the middle column, the lowest point is month 6. The scorecard in Lesson 10 shows a lowest forecast balance of CA$140,000. If both low points meet, 140,000 − 38,720 = 101,280 is left. That is just above Victor's safe minimum of CA$100,000. Only CA$1,280 is spare. If an hour is worth CA$165, or customers pay one month later, he is below it. The forecast covers only 13 weeks, so make a longer one before you decide.</p>
<p>In the same column, the cash is back only after about 46 months. The 28 months in the lesson count value, not cash. Both are right, but only cash pays the wages.</p>
<p>The last column is closer to the truth. Coaching and planning are useful, but no customer pays an invoice for them. Then the cash never comes back by itself. If the rest of the business stays the same, the balance would fall below his minimum in month 5 (about CA$96,500) and reach about CA$72,600 after 12 months.</p>
<h4>So should he do it?</h4>
<p>Perhaps, but for honest reasons. If half the hours bring no cash, Victor is partly <em>buying</em> something: a shorter week, a company that survives his absence, and time to prepare his exit. An owner may choose that. He should know the price, and existing profit must be able to pay it.</p>
<h4>Set review dates before you start</h4>
<ul><li><strong>Every month:</strong> is the cash forecast above the safe minimum?</li>
<li><strong>Month 3:</strong> are about 15 of the 20 hours a week really gone from my list?</li>
<li><strong>Month 6:</strong> have the freed hours won contracts?</li>
<li><strong>If not:</strong> first look at your own week. Changing the manager's job has legal and human costs, and she may not be the cause.</li></ul>
<p>Cheaper steps come first. An approval limit costs almost nothing. Do that before you hire, and measure again. Ask your accountant to check the cash view.</p>
"""),
9: ("Interview for evidence, and decide when scores are close", r"""
<h4>A question that gives evidence</h4>
<p>"Are you organized?" has one answer: yes. Ask for a real event, then follow it down. Karim is the outside candidate from this lesson.</p>
<blockquote><p><strong>Victor:</strong> Tell me about a week when your plan fell apart. What happened?<br>
<strong>Karim:</strong> Two people were off, and we had a big installation. We managed.<br>
<strong>Victor:</strong> What did <em>you</em> do on the first morning?<br>
<strong>Karim:</strong> I listed the jobs and called three customers to move them. I kept the installation.<br>
<strong>Victor:</strong> How did you choose those three?<br>
<strong>Karim:</strong> No food at risk, and no fixed opening date.</p></blockquote>
<p>The first answer says "we". The last one shows judgment. Write the words down, and score them after the interview against a scale that you agreed before:</p>
<table><thead><tr><th>Score</th><th>Plans work and follows through</th></tr></thead><tbody>
<tr><td>1</td><td>No example, or waits for instructions</td></tr>
<tr><td>3</td><td>Real example, reacts well, no clear rule for choosing</td></tr>
<tr><td>5</td><td>Real example, clear rule, told customers early, changed the method afterwards</td></tr>
</tbody></table>
<h4>Two scorers, two winners</h4>
<p>Victor asks Meera, the company's outside accountant, to join the interviews and score alone. She uses the same weights.</p>
<table><thead><tr><th>Weighted score</th><th>Priya</th><th>Karim</th></tr></thead><tbody>
<tr><td>Victor</td><td><strong>3.65</strong></td><td>3.45</td></tr>
<tr><td>Meera</td><td>3.35</td><td><strong>3.65</strong></td></tr>
<tr><td>Average</td><td>3.50</td><td>3.55</td></tr>
</tbody></table>
<p>The average says Karim by 0.05. That is nothing. In the workbook we call a gap of 0.3 or less close. One interviewer can move the gap that much on the 30% criterion, with one point less for one person and one point more for the other. It is a rule of thumb, not a statistical test. Do not add a decimal place. Ask where the two people differ. Meera gave Priya 3 for planning, and Victor gave her 4. She gave Karim 4 for handling conflict, and Victor gave him 3. The useful question is, "What did you hear that I did not?"</p>
<h4>Break the tie with better evidence</h4>
<ol><li><strong>Work sample.</strong> Both plan the same difficult week: 50 jobs, two absent technicians, one failing cooler. The marking list of ten points is written first. Both interviewers mark the sample separately, and then agree. Priya gets 8 of 10, and Karim gets 6.</li>
<li><strong>References.</strong> With the candidate's permission, ask former managers the same three questions.</li>
<li><strong>The whole cost.</strong> Promoting Priya leaves a gap at the dispatch desk. If you hire Karim, you may lose a strong coordinator. Price both.</li></ol>
<p>Now Victor can write one honest sentence: "The scores were too close to decide, with Karim ahead by 0.05. The work sample, marked on a list that we wrote before, went to Priya by 8 points to 6." If knowledge of customers matters, make it a criterion with a weight before you meet anyone.</p>
<h4>What not to ask, or to write down</h4>
<p>BC's Human Rights Code protects candidates against discrimination on grounds such as age, disability, family status, religion and place of origin. So do not ask about children, health or "where you are really from". Ask what the job needs, in the same words for everybody: "The role covers one Saturday a month. Can you do that?" If a candidate asks for an adjustment, or says no because of health, family or religion, get HR or legal advice before you decide. In BC, do not ask what earlier employers paid, and show the expected pay or range in a public job advertisement.</p>
<h4>Source</h4>
<ul class="sources"><li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/gender-equity/pay-transparency-laws-in-bc" rel="noopener">Pay transparency laws in BC</a></li></ul>
"""),
10: ("Repair a measure that drives the wrong behaviour", r"""
<h4>The number went up, and the work did not</h4>
<p>Erin's goal is to send 85% of quotes within three working days. After ten weeks she reaches it. Everybody is pleased, except Dale. He says that technicians keep finding missing items in the quotes. Victor compares one month before with one month after:</p>
<table><thead><tr><th>Month of 40 quotes</th><th>Before</th><th>After</th></tr></thead><tbody>
<tr><td>Sent within 3 working days</td><td>22 (55%)</td><td>34 (85%)</td></tr>
<tr><td>Of these, corrected by us later</td><td>2</td><td>12</td></tr>
<tr><td><strong>On time and right the first time</strong></td><td><strong>20 (50%)</strong></td><td><strong>22 (55%)</strong></td></tr>
</tbody></table>
<p>The scorecard says 30 points better. The customer sees 5, and that is only two quotes. It may be chance. Erin did nothing dishonest. She did what the number asked for.</p>
<h4>The repair</h4>
<p>Change the definition, not the person: "Quotes sent within 3 working days that need no correction by us later." Changes that the customer asks for do not count as corrections. The new starting point is 55%, and Erin helps to set the next goal. Victor tells the team, "The old measure was mine, and it was wrong."</p>
<h4>Test every number before you use it</h4>
<table><thead><tr><th>Question</th><th>Example: jobs started on the promised day</th></tr></thead><tbody>
<tr><td>Can two people count it and get the same answer?</td><td>Is it the first promised day, or the last?</td></tr>
<tr><td>How could I improve the number and not the result?</td><td>Promise a later day</td></tr>
<tr><td>Which second number would show that?</td><td>Average days from call to promised day</td></tr>
<tr><td>Can the owner of the number change it?</td><td>Yes, if Priya decides the schedule. No, if Victor overrules her</td></tr>
</tbody></table>
<p>The second question matters most. Ask it aloud in the meeting. People will tell you, if you do not punish the answer.</p>
<h4>Do not chase noise</h4>
<p>Harbourfrost does about 50 jobs a week. At 92%, 46 of them start on time. If next week shows 88%, that is 44: two jobs fewer. Even if nothing has changed, chance alone often moves this number by about 4 points. This simple view assumes that jobs are independent. A storm that delays ten jobs at once breaks the rule.</p>
<p>Repeat visits are noisier still. In a week of 50 jobs, 9% is four or five visits. Going from four to six is not news. So:</p>
<ul><li>Use a four-week total for rare events. Fifty jobs become 200.</li>
<li>Act at once on one serious event, such as an injury. Never average it.</li>
<li>For the rest, three weeks in a row off track calls for a plan. One week calls for a question.</li></ul>
<h4>When nothing is ever off track</h4>
<p>A scorecard that is all green for two months is a warning too. The goals may be too easy, or people may be afraid. Compare it with what customers and technicians say.</p>
"""),
12: ("A hard conversation, line by line", r"""
<p>It is week 14. For four weeks, five safety actions have been past their dates. The goal is zero, and Priya owns the number. Victor is annoyed, so he prepares.</p>
<h4>Before the talk</h4>
<ul><li><strong>Danger first.</strong> Victor asks Dale to look at all five open actions that morning. One is a loose ladder rack on a van. A technician has already taken the van off the road, as anyone may, and it is repaired that day. The other four are paperwork and training, with no immediate danger. If one were dangerous, the work would stop until it was safe.</li>
<li><strong>Four checks.</strong> Clear? Yes. Able? Yes. Backed? Yes. Equipped? He does not know. So he will ask, not judge.</li></ul>
<h4>The talk</h4>
<table><thead><tr><th>Who</th><th>What is said</th><th>Why</th></tr></thead><tbody>
<tr><td>Victor</td><td>"I want to talk about one result. For four weeks, five safety actions were past their dates. One was closed today. The goal is zero."</td><td>One topic and facts. No "always", no "everyone says"</td></tr>
<tr><td>Victor</td><td>"What is getting in the way?" Then he stays quiet.</td><td>An open question, and time to answer it</td></tr>
<tr><td>Priya</td><td>"The vans. And I have to leave early twice a week. Things at home."</td><td></td></tr>
<tr><td>Victor</td><td>"Thank you for telling me. You do not need to give me details. Is there something at work that we should adjust?"</td><td>This may be about family duties or health. He asks about the work, not the private matter</td></tr>
<tr><td>Priya</td><td>"Maybe my hours, for a while. I am not sure yet."</td><td></td></tr>
<tr><td>Victor</td><td>"Then we stop the discussion of targets here. I will get advice on how we can support you, and we meet on Thursday. Dale found no immediate danger in the four open safety actions, but they are late and cannot wait longer. Would it help if Dale covers them this week? They stay your area. Nothing has been decided, and asking for support will not be held against you."</td><td>The review stops. He offers cover and does not take the work away. There is a date</td></tr>
<tr><td>Priya</td><td>"Yes, that would help."</td><td>She agrees to the cover</td></tr>
</tbody></table>
<h4>The moment that changes everything</h4>
<p>After "things at home", Victor may have a legal duty to look into support. The BC Human Rights Tribunal explains that this duty starts when an employer knows, or reasonably should know, that there may be a link between a problem and a protected characteristic, such as a disability or family status. The employer must then find out whether the person needs an adjustment, before any discipline. One question is a start, not the whole duty. BC also protects some leaves for illness and family duties. So Victor makes no decision about her role, pay or future that day. He calls his HR adviser.</p>
<h4>If nothing points to such a reason</h4>
<p>Suppose that Priya mentions only the vans, and Victor has seen no other sign. Then finish the talk: "By June 15, no safety action is past its date. Anything dangerous is stopped or made safe the same day. I will give you two hours of Joanne's time each week. We look at it on the first and the fifteenth. What did you hear?" It has a result, help, dates and a playback.</p>
<h4>The note afterwards</h4>
<blockquote><p>"Priya, thank you for today. As we agreed, Dale covers the four open safety actions this week only. They remain part of your role. You and I meet on Thursday at 10:00 about what would help you at work. No decision has been made about your role or pay."</p></blockquote>
<p>Leave private details out of the message, and share them only with the few people who need them.</p>
<h4>Sources</h4>
<ul class="sources"><li>BC Human Rights Tribunal, <a href="https://bchrt.bc.ca/human-rights-duties/employment" rel="noopener">Human rights and duties: employment</a></li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/time-off/leaves-of-absence" rel="noopener">Leaves of absence</a></li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-8-section-66" rel="noopener">Employment Standards Act, section 66, guidelines on altered conditions</a></li></ul>
"""),
13: ("What an audit sample can and cannot show", r"""
<p>Victor checks five finished jobs a month. All five are perfect. How sure should he be?</p>
<h4>The chance of catching a problem</h4>
<p>Suppose that a share \(p\) of all jobs has a fault, and you check \(n\) jobs chosen at random. The chance of seeing at least one fault is:</p>
\[ 1 - (1 - p)^{n} \]
<table><thead><tr><th>Jobs with a fault</th><th>5 checked (one month)</th><th>15 checked (a quarter)</th><th>60 checked (a year)</th></tr></thead><tbody>
<tr><td>2%</td><td>10%</td><td>26%</td><td>70%</td></tr>
<tr><td>10%</td><td>41%</td><td>79%</td><td>almost 100%</td></tr>
<tr><td>30%</td><td>83%</td><td>almost 100%</td><td>almost 100%</td></tr>
</tbody></table>
<p>So five jobs a month will find a bad habit in time, but not a rare event. If one job in ten has a fault, a clean month happens more often than not (59%). The calculation assumes that faults are independent, that the choice is random, and that the checker sees every fault.</p>
<p>And the five perfect jobs? They fit a company with no faults, but also one where up to about half of all jobs have a fault (a 95% range). One clean month is weak evidence. Twelve clean months are much stronger.</p>
<h4>Match the check to the risk</h4>
<ul><li><strong>Common and cheap</strong>, such as missing photos: a small random sample is enough.</li>
<li><strong>Rare and expensive</strong>, such as a false bank change: do not sample. Harbourfrost has two or three changes a month, so Victor checks <em>all</em> of them.</li>
<li><strong>Suspicious</strong>, such as purchases near a limit: choose them on purpose, and report them separately. If you mix chosen cases with random ones, the percentage means nothing.</li></ul>
<h4>You found something. Now what?</h4>
<p>After three months, 3 of 15 jobs have no photos. That is 20%. But with only 15 jobs, the true share could be anywhere from about 4% to 48% (a 95% range). Do not announce "20% of our jobs are incomplete". Say, "This is not a single slip." Check ten more, ask the technicians what makes photos difficult, and repair the method.</p>
<h4>The jobs that are not on the list</h4>
<p>Victor picks finished jobs from the <em>invoice</em> file and looks for the job sheet. This can never find a job that was done and not invoiced, because that job is not in the file. So he sometimes works in the other direction. He takes five visits from the dispatch calendar and looks for the invoice. In one month he finds a visit of CA$640 that nobody billed. Always ask, "If something were missing, would it be on this list?"</p>
<h4>What no sample shows</h4>
<ul><li>Two people who agree to hide something, with perfect papers.</li>
<li>Whether the customer was happy. Call two customers a month.</li>
<li>Problems that people know and are afraid to mention.</li></ul>
<h4>Choose jobs so that nobody can guess</h4>
<p>Number the finished jobs, and let a spreadsheet pick. Do not ask Dale for "five typical ones". Do not always audit in the first week. And let somebody else check one of Victor's own expense claims, so that everyone sees that the rule applies to him.</p>
"""),
14: ("Score the one-person risks, and test the backup plan", r"""
<h4>A simple score</h4>
<p>Give each risk two numbers from 1 to 5, and multiply them:</p>
<ul><li><strong>Impact:</strong> how much harm would two weeks without this person cause?</li>
<li><strong>Cover gap:</strong> 1 = a backup has done it recently; 3 = a backup is named but not tested; 5 = nobody.</li></ul>
<table><thead><tr><th>Only one person can…</th><th>Who</th><th>Impact</th><th>Gap</th><th>Score</th></tr></thead><tbody>
<tr><td>Release routine payments</td><td>Victor</td><td>5</td><td>5</td><td><strong>25</strong></td></tr>
<tr><td>Prepare payroll and tax payments</td><td>Joanne</td><td>5</td><td>5</td><td><strong>25</strong></td></tr>
<tr><td>Fill the named roles on the licence</td><td>Victor</td><td>4</td><td>5</td><td><strong>20</strong></td></tr>
<tr><td>Speak for us to the largest grocer</td><td>Victor</td><td>3</td><td>5</td><td><strong>15</strong></td></tr>
<tr><td>Repair rack systems</td><td>Dale</td><td>4</td><td>3</td><td><strong>12</strong></td></tr>
<tr><td>Open shared files and passwords</td><td>Joanne</td><td>3</td><td>3</td><td><strong>9</strong></td></tr>
</tbody></table>
<p>The second row was not on Victor's first list. Everybody looks at the owner, and nobody asks who prepares the payroll when the bookkeeper is ill. The numbers are judgments. They sort the list and do not measure it, so the difference between 12 and 15 means little.</p>
<h4>Does the backup break another rule?</h4>
<p>Erin could learn to prepare the payroll. But she is also the temporary second releaser. One person must not do both. So Victor asks an outside payroll service to act as the backup that <em>prepares</em> and never releases. Test each fix with the question, "Who now holds two keys?"</p>
<h4>Try the plan on paper</h4>
<p>Victor is away. Walk real cases through the rules from this lesson:</p>
<table><thead><tr><th>Case</th><th>Who acts</th></tr></thead><tbody>
<tr><td>CA$420 to a regular supplier, ordered by a technician inside his limit</td><td>Priya releases</td></tr>
<tr><td>CA$3,200, ordered by a technician and approved by Priya</td><td>Erin releases, because Priya approved it</td></tr>
<tr><td>CA$4,100 for parts that Priya ordered</td><td>Erin releases</td></tr>
<tr><td>Two invoices from one supplier: CA$6,500 due on Friday and CA$5,200 due on Monday</td><td>CA$11,700 within seven days: both must release both payments</td></tr>
<tr><td>CA$650 for quoting software that Erin ordered and Priya approved</td><td>The backup releaser, because neither of them may release it alone</td></tr>
<tr><td>CA$2,400 to a supplier whose new bank details Priya approved</td><td>Erin releases; Priya then confirms with the supplier that it arrived</td></tr>
<tr><td>A new purchase of CA$7,800</td><td>It waits, or goes to the emergency contact with a written limit</td></tr>
</tbody></table>
<p>When Victor is here, he releases what Priya approves. While he is away, nobody else checks her approvals, so her rule is stricter.</p>
<p>Then add one more problem: Priya is ill on payday. The payroll total is above CA$10,000, so it needs two releases. Erin and the backup releaser give them. This is why the plan names a <em>backup releaser</em> before he leaves, and why payroll is prepared and tested early.</p>
<h4>The calendar around an absence</h4>
<ul><li><strong>Four weeks before:</strong> bank access for Erin and the backup releaser. A small test payment by each.</li>
<li><strong>One week before:</strong> approve known large purchases. Prepare payroll and tax payments. Tell key customers who to call.</li>
<li><strong>During:</strong> keep one log of decisions, with date, person and reason. No daily calls.</li>
<li><strong>First day back:</strong> read the log, review every release, and have the bank remove Erin's access.</li></ul>
<p>Sort the log into three groups: decided well, needed a clearer limit, really needed the owner. The middle group is next month's work.</p>
"""),
15: ("A first look at the routes: questions, not answers", r"""
<p>You do not need to choose a route now. But find out what each one asks of the business, because some of it takes years.</p>
<h4>Four routes, and what must be true</h4>
<table><thead><tr><th>Route</th><th>What must be true</th><th>Ask first</th></tr></thead><tbody>
<tr><td>Family member</td><td>The person wants it, and can lead it</td><td>Would we hire this person if the surname were different? What is fair to children who do not work here?</td></tr>
<tr><td>Managers or employees</td><td>They can lead, and can raise the money</td><td>How would they pay? How long would I carry the risk of not being paid?</td></tr>
<tr><td>Outside buyer</td><td>Clean records prove the results, and the results do not depend on you</td><td>What would a buyer find in our books? How long must I stay?</td></tr>
<tr><td>Orderly closing</td><td>Nobody can or wants to continue</td><td>What do we owe to employees, customers and lenders? What are the assets worth without the business?</td></tr>
</tbody></table>
<p>Tax, financing and employment duties differ for each route. Take the questions to your accountant and your lawyer.</p>
<h4>Measure how much depends on you</h4>
<p>"The business depends on me" is a feeling. Make it a number. Harbourfrost's ten largest customers bring 58% of its contribution. Victor asks, "Who would they call?"</p>
<table><thead><tr><th>Main contact</th><th>Customers</th><th>Share of contribution</th></tr></thead><tbody>
<tr><td>Victor only</td><td>6</td><td>41%</td></tr>
<tr><td>Victor and one manager</td><td>3</td><td>12%</td></tr>
<tr><td>A manager</td><td>1</td><td>5%</td></tr>
</tbody></table>
<p>If customers with half of the 41% left with him, the company would lose about 20% of its contribution. This is a "what if", not a forecast. The repair is ordinary work: introduce a manager to two of these customers each year, and all six are covered in three years.</p>
<h4>Two questions, four combinations</h4>
<p>Who leads and who owns can be separate. Erin could own shares one day and not run the company. Priya could run it and own nothing. Draw the two questions as a small grid with your family, before anyone falls in love with one square.</p>
<h4>How to open the subject with family</h4>
<blockquote><p><strong>Victor:</strong> I am not asking you to decide anything. I would like to know what you want, even if it is not this company.<br>
<strong>Erin:</strong> And if I say no?<br>
<strong>Victor:</strong> Then I have time to look at the other routes. A no now is more helpful than a yes you do not mean.</p></blockquote>
<p>The poor version is, "One day all this will be yours." It promises something undefined, and it may surprise the rest of the family.</p>
<h4>One page of wishes</h4>
<p>Write five lines: when you might step back; what you need from the business, in a rough range; what must not happen to your employees; which route you prefer today; and what would change your mind. Date it, and review it every year. It is a starting point for advisers, not a legal document.</p>
"""),
}

PRACTICE = {
2: [
 ("An owner answers 36 questions a week. Each takes 5 minutes, plus 7 minutes to get back to work. Clear limits would let others answer 24 of them. How many hours a week do the questions cost, and how many would come back?",
  "<p>36 × 12 = 432 minutes, or <strong>7.2 hours</strong>. The 24 questions cost 24 × 12 = 288 minutes, or <strong>4.8 hours</strong>. This time is already inside the audit categories, so do not add it to the total. It shows how much one page of limits could return.</p>"),
 ("An audit in February shows 52 hours a week. Ten of them depend on emergency calls, at 8 calls a week. In the busy season there are 20 calls a week. Estimate the owner's busy week, and say what you conclude.",
  "<p>10 × 20 ÷ 8 = 25 hours, so 52 − 10 + 25 = <strong>67 hours</strong>. This assumes that each call takes the same time. The conclusion: hand over emergency calls before the busy season, and give the new person some quiet weeks to learn. A February audit alone would have hidden the problem.</p>"),
 ("Before the plan, the two audit weeks were 50 and 60 hours. At day 90, one week shows 51. The owner says, \"It works: four hours less than the average.\" What do you say?",
  "<p>The average was 55, but the two weeks already differed by 10 hours. <strong>One week at 51 proves nothing</strong>, because a week of 50 happened before any change. Record another week or two. Also compare the mix: if owner work rose from 6 to 14 hours, that is a clearer sign than the total.</p>"),
],
4: [
 ("Sort these borderline tasks: (a) checking the weekly timesheets; (b) signing the yearly insurance renewal; (c) visiting every finished job to check quality; (d) interviewing every new technician.",
  "<p>(a) <strong>Delegate</strong>, and let the system flag unusual hours. (b) <strong>Keep the decision</strong>, because it is about serious risk, but delegate the quotes and the comparison. (c) <strong>Delegate the check</strong>, and keep a small random audit. (d) <strong>Delegate</strong> to the manager who will lead the person, within approved positions and pay. The owner may meet the final candidate. Borderline tasks often split into two parts: preparation and decision. Label each part.</p>"),
 ("An owner checks all 30 quotes a month, which takes six hours a week, \"because customers trust my price\". Last month he changed three quotes, all above CA$20,000. What do you recommend?",
  "<p>He changed 3 of 30, or 10%, and none below CA$20,000. So let the estimator send quotes up to that amount at the target margin, and <strong>keep only the large ones and any below margin</strong>. One month is little evidence, so check five smaller quotes at random each month. If they stay right, keep the limit. If customers trust his price, a written pricing rule can carry that trust.</p>"),
],
5: [
 ("Rewrite this handover: \"Can you sort out the tool storage? You know what I like.\"",
  "<p>One good answer: \"Result: by May 31, any technician can find any tool on the list in two minutes, and the monthly count shows nothing missing. Level 4: decide and act, and tell me the same day. You have CA$1,200. Do not change the locked refrigerant storage. You have Friday mornings for this. We look at it together on the 15th. What did you hear?\" It gives a result, a level, a limit, the means, a check and a playback. \"What I like\" was none of these.</p>"),
 ("A supervisor may buy tools up to CA$5,000. In April she buys a machine for CA$4,200. The owner is angry, because the tool budget for the whole year was CA$6,000 and 3,100 was already spent. Who made the mistake, and which point failed?",
  "<p>4,200 + 3,100 = 7,300, which is <strong>CA$1,300 over the yearly budget</strong>. She stayed inside the only limit she knew. The failure is in \"level and limits\" (no yearly total) and in \"means\" (nobody showed her the budget). The owner should say so. Then add the budget to the page: \"Up to CA$5,000 a purchase, within the yearly budget of CA$6,000.\"</p>"),
 ("A coordinator is new to customer credits, at level 2. In three weeks she recommended 25 credits, all under CA$250. The owner agreed with 23 of them. The other two were CA$40 too generous. What level now?",
  "<p>The owner agreed in 23 of 25 cases (92%), and the two errors would have cost CA$80 in total. The credits are small. So move her to <strong>level 4 within a CA$250 limit</strong>, and give her a written example of the two cases. If one error had cost CA$3,000, the cost would matter more than the count, and she should stay at level 2 or 3 for large cases.</p>"),
],
6: [
 ("A shop owner approved 300 purchases last year: 150 up to CA$250, 90 from 250 to 1,000, 45 from 1,000 to 4,000, and 15 above 4,000. How many approvals are left with a manager's limit of CA$1,000, and of CA$4,000? What else do you need to know?",
  "<p>At CA$1,000: 45 + 15 = <strong>60 left (20%)</strong>. At CA$4,000: <strong>15 left (5%)</strong>. The higher limit saves 45 more approvals a year, less than one a week. Before you choose, ask how much money is in those 45 purchases, how often the owner changed one, and whether the company could absorb a CA$4,000 mistake.</p>"),
 ("Rewrite this rule: \"Use common sense on spending, and ask me about anything big.\"",
  "<p>For example: \"For an approved job, you may buy parts and tools up to CA$2,000 for the whole purchase, within the job's budget. Above that, ask Sam before you order. Do not split an order. Any contract longer than 12 months, and any new supplier, goes to Sam at any amount.\" Now two people would give the same answer to the same question.</p>"),
 ("Harbourfrost's normal rules apply and nobody is away. (a) Victor himself orders a tool for CA$3,600. (b) Two invoices from one supplier, CA$5,600 on Friday and CA$4,900 on the next Tuesday, are due for parts ordered by technicians. Who releases each payment?",
  "<p>(a) Victor ordered it, so <strong>Priya releases it with him</strong>. (b) The total is CA$10,500 within seven days, above CA$10,000, so <strong>both Victor and Priya</strong> must release both payments. The weekend between them changes nothing. In both cases Joanne prepares and never releases, and the releasers must see the invoice, the order and proof of receipt. The rules bind the owner too. That makes them easier to accept.</p><p>There is one more question in (b): a technician's limit is CA$500. Who approved these orders? Priya may approve up to CA$5,000, so the larger one needed Victor.</p>"),
 ("A manager's limit is CA$3,000. In one week she places three orders with the same supplier: CA$2,900, CA$2,850 and CA$900. Did she split a purchase?",
  "<p>You cannot tell yet. The total is <strong>CA$6,650</strong>, which is a clue and not proof. If the three orders are for three separate approved jobs, she followed the rule. If they are parts of one job, it was one purchase of CA$6,650 and needed approval. Look at the job numbers first, then ask her calmly. If separate jobs often fill the week like this, the limit may simply be too low.</p>"),
],
8: [
 ("A helper costs CA$45,000 a year and CA$6,000 once. The owner hands over 12 hours a week for 50 weeks, uses 55% well and values an hour at CA$150. The ramp-up is four months. Find the full-year result, the first-year result and the break-even share.",
  "<p>Full-year value: 12 × 0.55 × 150 × 50 = 49,500. Minus 45,000 = <strong>CA$4,500 ahead</strong>. First year: 49,500 × 10 ÷ 12 = 41,250, minus 51,000 = <strong>CA$9,750 behind</strong>. Break-even: 45,000 ÷ 90,000 = <strong>50%</strong>. The margin is thin: at 49%, even a full year loses money.</p>"),
 ("Use the same helper. Now the owner uses 45% of the time well and an hour is worth CA$110. What is the full-year result? What would you test before you hire?",
  "<p>12 × 0.45 × 110 × 50 = 29,700. Minus 45,000 = <strong>CA$15,300 behind</strong>. Two modest disappointments turn a small gain into a clear loss. So test the weakest number first. For one month, take six hours a week away from old tasks with better limits, spend them on the planned work and record what they bring. That costs almost nothing.</p>"),
 ("A plan costs CA$5,000 at the start and CA$4,000 a month. New cash is zero in months 1 to 3, CA$2,000 in month 4 and CA$5,000 a month from month 5. What is the lowest point? The lowest forecast bank balance is CA$30,000, and the safe minimum is CA$15,000. Can the company start?",
  "<p>Month 3: −5,000 − 12,000 = −17,000. Month 4: −17,000 − 4,000 + 2,000 = <strong>−19,000, the lowest point</strong>. After that, cash improves by CA$1,000 a month. If both low points meet, 30,000 − 19,000 = 11,000, which is <strong>CA$4,000 below the safe minimum</strong>. So do not start yet. Raise cash first, start with fewer hours, or choose a month when the bank balance is higher.</p>"),
],
9: [
 ("The weights are 40% planning, 35% coaching and 25% numbers. Interviewer 1 gives Ana 4, 3, 3 and Ben 3, 4, 4. Interviewer 2 gives Ana 4, 4, 3 and Ben 3, 3, 4. Calculate the scores. What do you do next?",
  "<p>Interviewer 1: Ana 1.60 + 1.05 + 0.75 = <strong>3.40</strong>, Ben 1.20 + 1.40 + 1.00 = <strong>3.60</strong>. Interviewer 2: Ana <strong>3.75</strong>, Ben <strong>3.25</strong>. The averages are about 3.58 and 3.43, which is too close to decide. The two interviewers disagree only about coaching, for both people. So compare notes on coaching, and give both candidates the same coaching exercise.</p>"),
 ("Rewrite three interview questions for an operations manager: \"Do you have small children?\", \"Aren't you a bit old for this pace?\" and \"Are you good under pressure?\"",
  "<p>The first two ask about family status and age. BC's Human Rights Code protects both. Replace them with what the job needs, asked of everyone: \"The role starts at 06:30 and covers one Saturday a month. Can you do that?\" The third question tells you almost nothing, because everybody says yes. Ask instead: \"Tell me about a day when two urgent jobs arrived together. What did you do first, and why?\" Score the answer on a scale that you wrote before the interview.</p>"),
],
10: [
 ("A repair firm sets a goal for calls closed per technician per day. Calls rise from 5.0 to 5.5. The share that needs a repeat visit rises from 6% to 14%. Did the work improve?",
  "<p>Calls that stay closed: before, 5.0 × 0.94 = <strong>4.70</strong>; after, 5.5 × 0.86 = <strong>4.73</strong>. The gain almost disappears, and more customers had to wait for a second visit. Repair the measure: \"calls closed with no repeat visit within 30 days\". Then ask what a technician needs to finish the first time, such as parts or a longer slot.</p>"),
 ("A small team does 25 jobs a week. On-time starts fall from 88% to 80%. The owner wants an urgent meeting. What do you advise?",
  "<p>88% is 22 jobs and 80% is 20. The difference is <strong>two jobs</strong>. In such small numbers, chance alone can move the result by this much. Ask one question about the two jobs, and look at the four-week total. If the number is off track for three weeks in a row, make a plan. If one of the two late jobs hurt a key customer, talk about that job now, for its own sake.</p>"),
 ("Turn this into a number for a weekly scorecard: \"Improve customer service.\" Give the definition, the owner, and the number that protects it from misuse.",
  "<p>For example: \"Share of customer calls answered by a person or returned within one working hour. Source: the phone log. Owner: the service coordinator. Goal: 90%.\" Someone could reach it by calling back quickly and solving nothing. So add a partner number: \"customers who call again about the same problem within seven days\". Together, the two numbers describe service better than either one alone.</p>"),
],
12: [
 ("Rewrite this opening for a talk with a manager: \"Everyone is complaining about you. You need to improve your attitude.\"",
  "<p>For example: \"I want to talk about two events. On May 4 and May 11, you changed the crew plan after 16:00, and three technicians heard about it the next morning. I would like to understand what happened.\" It names facts that she can answer. \"Everyone\" and \"attitude\" only invite an argument. If the complaint is about bullying or harassment, do not handle it as coaching. Follow your reporting and investigation procedure.</p>"),
 ("A supervisor has been over his overtime budget for three months. He never received the budget in writing. In two of those months, the owner approved extra shifts in the hallway. Use the four checks. What happens first?",
  "<p>Clear? <strong>No.</strong> Backed? <strong>No</strong>: the owner used the overtime and left him with the number. Able and equipped are still unknown. So the first step belongs to the owner. Put the budget in writing, stop approving shifts around him, and agree on a new starting date. A warning now would judge him for the owner's decisions. Overtime already worked must still be paid, unless the employee is excluded by law.</p>"),
 ("In a talk about late reports, a manager says, \"My doctor told me to cut down.\" What do you say next, and what do you not do?",
  "<p>Say: \"Thank you for telling me. You do not have to share details. Is there something at work that we should adjust?\" Then <strong>pause the performance talk</strong>, set a date to meet again soon, and get HR or legal advice. Do not ask for the diagnosis, do not give a warning or a deadline that day, and do not tell the team. Find a temporary owner for any urgent or safety work.</p>"),
],
13: [
 ("One job in five has a missing safety form. The owner checks four random jobs a month. What is the chance of seeing at least one in a month, and in three months?",
  "<p>One month: 1 − 0.8⁴ = <strong>59%</strong>. Three months, 12 jobs: 1 − 0.8¹² = <strong>93%</strong>. This assumes random jobs and independent faults. A problem this common will probably be found soon. But a clean first month still happens in about four cases of ten, so do not stop after one good result.</p>"),
 ("The bookkeeper gives you ten invoices. All ten have a signed job sheet. The owner says, \"So every job was invoiced.\" Is this right? What would you check?",
  "<p><strong>No.</strong> The sample began with invoices, so a job that was never invoiced could not appear. It shows only that these ten invoices have a signed job sheet. To look for missing invoices, start from the other end: choose ten visits from the dispatch calendar, and look for the invoice of each. Choose the ten yourself, at random. Whoever prepares the file should not choose the sample.</p>"),
],
14: [
 ("Score these risks as impact × cover gap (gap: 1 = tested backup, 3 = named but not tested, 5 = nobody). (a) Only Kim can prepare payroll: impact 5, nobody else. (b) Only Lou can use the bending machine: impact 4, a backup is named. (c) The owner alone knows the alarm code: impact 2, nobody else. Which one do you repair first?",
  "<p>(a) 5 × 5 = <strong>25</strong>; (b) 4 × 3 = <strong>12</strong>; (c) 2 × 5 = <strong>10</strong>. Payroll is the most serious, so start there today. But repair (c) today as well, because it takes five minutes. A score shows importance, not effort. For payroll, make sure that the backup who prepares it cannot also release it.</p>"),
 ("Victor is away, and the temporary rules apply. (a) Priya ordered a part for CA$1,900. (b) A supplier emails new bank details for a CA$700 invoice. (c) A message \"from Victor\" asks Erin to pay CA$2,000 today, and he does not answer his phone. What happens in each case?",
  "<p>(a) <strong>Erin releases it</strong>, because Priya ordered it. (b) No payment yet. Joanne calls the number already on file, asks the person to state the details, and records the call. Priya checks the number against the file herself, then approves the change. Erin releases, and Priya confirms with the supplier that the money arrived. (c) <strong>Nothing is paid.</strong> No answer means no payment. In (a) and (c) alike, Erin first needs the invoice, the order and proof of receipt. A small amount changes none of these rules.</p>"),
 ("Rewrite an owner's message before a two-week absence: \"Call me if anything important comes up.\"",
  "<p>For example: \"I am away from June 3 to 17. Priya is in charge and decides everything in the approval table up to her limits. Decisions that only I may make wait for me, or go to the emergency contact named on the page, within the written limit. The exception list still applies: it says what I must hear, and how soon. In an emergency, act first. The person in charge notifies WorkSafeBC immediately when the law requires it, and does not wait for me. Everything else goes into the log, and we read it together on June 18.\" \"Important\" means something different to each reader. A list does not.</p>"),
],
15: [
 ("A company earns a contribution of CA$1.5 million a year. Customers who deal only with the owner bring 40% of it. If customers with a third of that amount left with the owner, what would be lost? What would you do this year?",
  "<p>40% is CA$600,000, and a third of that is <strong>CA$200,000 a year</strong>, or 13% of the total. This year, introduce a manager to the two largest of these customers, and let the manager run the next visit. Measure the share again in twelve months. The figure is a \"what if\" and not a forecast, but it makes the subject concrete for you and your advisers.</p>"),
 ("A founder tells his nephew at dinner, \"One day all this will be yours.\" What is wrong with it? Write a better version.",
  "<p>It mixes two questions, who leads and who owns. It has no date and no conditions, and other family members may hear a promise. A better version, at work and not at dinner: \"I would like to know if you want to lead this company one day. Nothing is decided. If you are interested, we could agree on two roles and the results we would both like to see. Ownership is a separate talk, with the family and our advisers.\" Speak with a lawyer before you put anything about shares in writing.</p>"),
],
}

CASE = dict(id="ol-case", type="case", title="Capstone case: the print shop that waits for Rosa", after_step=15,
 intro="A second company, with new numbers and no hints in the text. Work through six tasks, then compare with the model answers. Allow about an hour.",
 config=dict(story=r"""
<h3>The situation</h3>
<p><strong>Quillmere Print</strong> is a fictional print and sign shop near Vancouver, BC with 24 people. Rosa Albrecht founded it. Five months ago she promoted Tomas Reyes to operations manager. She is disappointed and asks for your advice. Here is everything you know.</p>
<h4>Rosa's average week</h4>
<table><thead><tr><th>Category</th><th>Hours</th></tr></thead><tbody>
<tr><td>Approving quotes and purchases</td><td>14</td></tr>
<tr><td>Estimating jobs herself</td><td>14</td></tr>
<tr><td>Customer calls</td><td>9</td></tr>
<tr><td>Adding and moving jobs in production</td><td>7</td></tr>
<tr><td>Paperwork</td><td>5</td></tr>
<tr><td>Owner work: direction, people, cash, risk</td><td>7</td></tr>
</tbody></table>
<p>She marked 11 of the 14 approval hours with an O: others could do them with a clear limit.</p>
<h4>Last year's purchases</h4>
<table><thead><tr><th>Size (CA$)</th><th>Purchases</th><th>Total (CA$)</th></tr></thead><tbody>
<tr><td>Up to 500</td><td>270</td><td>51,300</td></tr>
<tr><td>500 to 2,000</td><td>130</td><td>136,500</td></tr>
<tr><td>2,000 to 5,000</td><td>52</td><td>166,400</td></tr>
<tr><td>Above 5,000</td><td>28</td><td>254,800</td></tr>
</tbody></table>
<p>Rosa approved all of them. She changed 11, and nine of those were above CA$5,000.</p>
<h4>Rosa's first idea: hire an estimator</h4>
<p>The salary is CA$66,000, plus 15% for employer costs. It would free her 14 hours of estimating, 48 weeks a year. She expects to use 60% of them well and values an hour at CA$110.</p>
<h4>Her second idea: move Tomas back</h4>
<p>Tomas's goal is 93% of jobs on time. "He is at 85%," Rosa says. "He is a great printer, but no manager. On Monday I will give him his old job and his old pay." The production log shows the last eight weeks, with 50 jobs due in each, rush jobs included. "Late" is the number of late jobs. "Rush" is the number of rush jobs that Rosa added:</p>
<table><thead><tr><th>Week</th><th>Late</th><th>Rush</th></tr></thead><tbody>
<tr><td>1</td><td>3</td><td>1</td></tr>
<tr><td>2</td><td>12</td><td>6</td></tr>
<tr><td>3</td><td>3</td><td>0</td></tr>
<tr><td>4</td><td>11</td><td>5</td></tr>
<tr><td>5</td><td>4</td><td>1</td></tr>
<tr><td>6</td><td>14</td><td>7</td></tr>
<tr><td>7</td><td>2</td><td>0</td></tr>
<tr><td>8</td><td>10</td><td>4</td></tr>
</tbody></table>
<h4>The holiday</h4>
<p>Rosa leaves for two weeks in Portugal next month. Quillmere follows the payment rules in Lessons 6 and 14: Rosa stands in Victor's place, Tomas in Priya's, and Wendy, the bookkeeper, in Joanne's. Nadia, the senior designer, will be the temporary second releaser. "Wendy also has my bank login in the safe, just for emergencies," Rosa says.</p>
<p>Two payments to the paper supplier are due during her holiday: CA$6,200 on a Friday and CA$5,900 on the next Monday. Tomas ordered both, with Rosa's written approval, and the paper has arrived. Payday is on day 8.</p>
""", tasks=[
 ("What does Rosa's week tell you, and what leaves her list first?", r"""<p>She works <strong>56 hours</strong>, with 7 on owner work (12.5%). Start with the <strong>11 approval hours</strong> marked O. They return every week, and one page of limits for quotes and purchases can remove most of them without hiring anyone. Then look at the 7 hours in production. She has a manager for that, so ask why she is still there.</p>"""),
 ("Which purchase limit do you suggest for Tomas?", r"""<p><strong>CA$5,000</strong> is a good first limit. Of 480 purchases, 28 still reach Rosa. That is 6% of the approvals and 42% of the money (254,800 of 609,000). She changed only 2 of the 452 smaller ones. Staff could buy up to CA$500 for an approved job, which covers 270 purchases.</p>
<p><strong>A strong answer also</strong> says that the limit is for the whole purchase, adds a budget, sends long contracts to Rosa and starts at level 4 with a weekly list.</p>"""),
 ("Should Rosa hire the estimator?", r"""<p><strong>Not on these numbers.</strong> The cost is 66,000 × 1.15 = CA$75,900. The value is 14 × 0.60 × 110 × 48 = CA$44,352. She would be <strong>CA$31,548 behind</strong> in each full year. The break-even share is 75,900 ÷ 73,920 = 103%, so even perfect use of the time would not pay for it.</p>
<p>Do the free step first: new limits for quotes and purchases. Then ask whether someone could do part of the estimating, or whether faster quotes would win work that this calculation leaves out.</p>"""),
 ("What do you tell Rosa about Tomas's results?", r"""<p>He has 59 late jobs in 400, so 85% is right. Now sort the weeks by Rosa's rush jobs. The odd weeks (1, 3, 5, 7) and the even weeks (2, 4, 6, 8) have 200 jobs each:</p>
<table><thead><tr><th>Week</th><th>Rush</th><th>Late</th><th>On time</th></tr></thead><tbody>
<tr><td>Odd</td><td>2</td><td>12</td><td><strong>94%</strong></td></tr>
<tr><td>Even</td><td>22</td><td>47</td><td><strong>76.5%</strong></td></tr></tbody></table>
<p><strong>The trap:</strong> when Rosa stays out of the plan, Tomas meets his goal. The number on his scorecard moves with <em>her</em> decisions. In the four checks of Lesson 12, "backed" is the first one to repair.</p>
<p>Eight weeks show a link, not proof. Look again: the late weeks are also every second week. Something else may come round every two weeks, such as a large order or a shift change. So ask Tomas what else was different. Then test it: for four weeks, every rush job goes through Tomas, and he may say no. Record the jobs he refuses. If all four weeks stay near 94%, Rosa's rush jobs become the most likely cause.</p>"""),
 ("What should happen on Monday, instead of Rosa's plan? Write her first sentences to Tomas.", r"""<p><strong>No demotion and no pay cut.</strong> The evidence points first at Rosa's own actions, and it does not show that Tomas is the cause. Also, a demotion or pay cut that the employer decides alone may be treated as ending the job in BC, so she needs HR or legal advice before any such step.</p>
<blockquote><p>"Tomas, I looked at the late jobs. In the four weeks when I added most rush work, 76.5% were on time. In the other four, you reached 94%. I think I made your job harder. What else was different in those weeks? From today, rush jobs come to you, and you decide. Let us look at the numbers together in four weeks. What else do you need from me?"</p></blockquote>
<p>Rosa must then tell the team, and customers who call her directly, that Tomas decides. A strong answer also asks him what else is in the way.</p>"""),
 ("What must change before the holiday, and who releases the two paper payments?", r"""<p><strong>The login first.</strong> Wendy prepares payments. With Rosa's login, she could also release them. Remove it from the safe, change the password, and never share a bank login. Then check the bank's release log for payments that Rosa does not recognize. An emergency needs a named backup releaser with a personal login.</p>
<p><strong>The payments:</strong> 6,200 + 5,900 = CA$12,100 to one supplier within seven days, so <strong>both Tomas and Nadia must release</strong> both payments. The weekend between them changes nothing. Tomas ordered the paper, so he may never release it alone. Nadia is the independent check. Both check the invoice, the order and proof of receipt.</p>
<p><strong>Payday:</strong> payroll for 24 people is above CA$10,000, so Tomas and Nadia must both release it. Wendy prepares and tests it before Rosa leaves. Name a backup releaser in case one of them is ill. Then write one page: limits, exception list, emergency contact, and a date to remove Nadia's access.</p>"""),
], check=["I compared the late jobs with Rosa's rush jobs, and called it a link, not proof", "I saw that the estimator cannot pay for itself through Rosa's time alone", "I removed the shared bank login before I planned the payments", "I wrote first sentences with facts, and Rosa's own part in them"]))

EXTRA = [  # (module, question)
 (1, E("Which sentence describes a leader's work rather than an owner-operator's?", ["Getting results through managers and agreed limits", "Fixing the hardest technical problems every week", "Approving all quotes, so that quality stays high", "Being the first person that each customer calls"], 0, "A leader sets direction, chooses managers, agrees limits and checks results.")),
 (1, E("Which important fact will a time audit not show by itself?", ["Work that should have happened but never did", "The hours spent on approvals in a normal week", "How many tasks are repeated from week to week", "How much of the work is done in the evenings"], 0, "The audit records what you did. Ask separately what important work did not happen at all.")),
 (1, E("Which reason for keeping a task is the weakest?", ["\"Nobody does it as well as I do\"", "\"It decides how much risk we accept\"", "\"It is about which managers we choose\"", "\"It sets the markets that we will serve\""], 0, "Being the best at a task is not a reason to keep it. The others are direction, people or risk.")),
 (1, E("A repeated, rule-based task uses clean data, and customers need the result. What fits best?", ["Automate it, and name a person who checks", "Stop it, because the task is only routine", "Keep it, because customers depend on it", "Delegate it first, and automate it later on"], 0, "It is needed, so do not stop it. Rules and clean data make it a good task for software, with a person who checks.")),
 (1, E("An owner answers 30 questions a week. Each takes 3 minutes, plus 7 minutes to return to the earlier task. Others could answer 18 of them. How much time could come back each week?", ["3 hours", "5 hours", "54 minutes", "2 hours"], 0, "18 × 10 minutes = 180 minutes. Counting only the talk (54 minutes) misses most of the cost.")),
 (2, E("A careful employee has never bought equipment, and a wrong choice would be expensive. Which level fits best at the start?", ["Level 2: she recommends, and you decide", "Level 5: she owns it, and reports weekly", "Level 4: she acts, and tells you that day", "No level: she waits until you have time"], 0, "Match the level to her skill in this task and to the cost of a mistake. Raise it as she gains experience.")),
 (2, E("Last year an owner approved 500 purchases. 460 were under CA$3,000. He changed two of these and eight of the larger ones. What follows?", ["A CA$3,000 limit would remove 92% of the approvals", "No limit is safe, because he had to change ten of them", "The limit must be CA$500, as small orders are common", "All 500 approvals were wasted, so controls can be ended"], 0, "460 ÷ 500 = 92%, and he changed only 2 of the 460. The larger ones still need his attention.")),
 (2, E("A new manager's plan earns more than it costs in a full year. Why can it still cause a cash problem?", ["Wages leave each month, but new income comes later", "Loaded cost is always higher than the plan assumes", "Banks do not lend to companies that hire managers", "A full-year gain cannot be reached before year five"], 0, "The ramp-up and the payment delay create a low point. Check it against the safe minimum in your forecast.")),
 (3, E("Two interviewers score the same two candidates. Each prefers a different person, and the averages are almost equal. What helps most?", ["Give both candidates the same work sample", "Calculate the averages to three decimals", "Choose the one that the owner scored higher", "Change the weights until one is clearly ahead"], 0, "The scores cannot decide. New evidence on the real job, judged the same way for both, can.")),
 (3, E("On-time quotes rise from 55% to 85%, but corrections after sending rise from 2 to 12 a month. What should the owner do first?", ["Count only on-time quotes that need no correction", "Praise the team, and raise the on-time goal to 95%", "Replace the estimator, as she misused the measure", "Remove the number, as no measure can be trusted"], 0, "The number rewarded speed only. Repair the definition, then set a new starting point.")),
 (3, E("Two managers disagree, and each complains to the owner about the other. What should the owner do?", ["Bring them together and ask what the company needs", "Carry messages between them until both calm down", "Tell each one in private that he or she is right", "Wait, because disagreement about work is unhealthy"], 0, "Do not carry messages. If they cannot agree together, decide and explain why.")),
 (3, E("In a talk about missed goals, a manager mentions a health problem. What should the owner do next?", ["Pause, ask what would help at work, and get HR advice", "Finish the warning first, then discuss her health later", "Ask for the diagnosis, so that the goals can be adjusted", "Move her to an easier job at lower pay from next Monday"], 0, "BC human rights rules may require support. Ask about the work, not the diagnosis, and get advice before any decision.")),
 (3, E("Which rule for family members in the business is sound?", ["They have the same pay method and limits as others", "They report to the owner, to keep matters private", "They may use limits that other staff do not have", "They are promised shares, so that they remain loyal"], 0, "Same role, limits, pay method and scorecard. Where possible, they report to someone outside the family.")),
 (4, E("An owner checks five random jobs a month and finds no fault. What is a fair conclusion?", ["Even a common fault could still have been missed", "The company had no faulty jobs in that month", "The checks can now stop until the next year", "The sample proves that all reports are correct"], 0, "If one job in ten had a fault, a clean sample of five would still happen 59% of the time.")),
 (4, E("Only two or three bank-detail changes happen each month. How should the owner audit them?", ["Check all of them, as they are few and high risk", "Check one a year, because they are not frequent", "Include them in the random sample of finished jobs", "Ask the bookkeeper to choose one typical example"], 0, "A small sample would miss a rare event. There are few of them, so check each call record and second name.")),
 (4, E("The bookkeeper is the only one who can prepare payroll. Who is the best backup?", ["An outside service that prepares but never releases", "The second releaser, who already has a bank login", "The owner, who can both prepare and release it alone", "Nobody, if payroll was always on time until now"], 0, "The backup must not hold both keys: preparing a payment and releasing it.")),
 (4, E("The owner is away. A serious injury happens on site. What does the person in charge do?", ["Get help, notify WorkSafeBC at once, protect the scene", "Call the owner first, and wait for the instructions", "Record it, and raise it at the next weekly meeting", "Clean the area quickly, so that the work can continue"], 0, "The legal duty does not wait for the owner. The owner also hears at once, after emergency help.")),
 (4, E("What is the best order for an absence test?", ["One day, then one week, then two weeks", "Two weeks at once, with the phone left on", "One month, as soon as a manager is hired", "One week, but only when all goals are met"], 0, "Build up, and learn from what breaks each time. Waiting for perfect numbers means that the test never happens.")),
 (4, E("An owner takes a task back after the first costly error. Why is this usually a mistake?", ["People learn that authority ends after one error", "The law protects a manager's right to each task", "The owner may not legally change a delegation", "Errors always disappear without any correction"], 0, "Ask what was learned, then adjust the limit or the training. Taking it back restores the bottleneck.")),
 (4, E("Six of the ten largest customers deal only with the owner. Why does this matter for succession?", ["They may leave when the owner leaves", "They must approve the sale of the company", "They will want to buy the company's shares", "They show that family should take over"], 0, "Dependence on the owner makes a business harder to pass on. Introducing managers takes time, so start early.")),
]
EXISTING_MODULE = [1]*5 + [2]*7 + [3]*5 + [4]*3
