"""Deep-dive sections, practice problems, capstone case and extra exam questions for capital_projects.py (Draft V4, Dec 2026).
All case numbers are invented and were recomputed in Python. DEEP[lesson] = (title, html); PRACTICE[lesson] = [(question, solution html), ...]."""
from _common import E

DEEP = {
3: ("Size a line that runs more than one product", r"""
<p>The calculation in this lesson treats all 5.2 million bottles as one size. Tansy Point really sells two: 3.8 million bottles of 500 mL, which run at 75 a minute, and 1.4 million of 350 mL, which run at 80. A better check adds up hours, not bottles.</p>
<h4>Step 1: hours at full speed</h4>
<table><thead><tr><th>Size</th><th>Bottles a year</th><th>Speed (per hour)</th><th>Hours at full speed</th></tr></thead><tbody>
<tr><td>500 mL</td><td>3,800,000</td><td>4,500</td><td>844</td></tr>
<tr><td>350 mL</td><td>1,400,000</td><td>4,800</td><td>292</td></tr>
<tr><td><strong>Total</strong></td><td>5,200,000</td><td></td><td><strong>1,136</strong></td></tr>
</tbody></table>
<h4>Step 2: take out the time you already know you will lose</h4>
<ul><li>Cleaning: 250 days × 40 minutes = 167 hours.</li>
<li>Size changes: 150 a year × 30 minutes = 75 hours.</li></ul>
<p>Of the 2,000 scheduled hours, 2,000 − 167 − 75 = 1,758 are left for running. Stops, slow running and rejects must fit in the rest.</p>
<h4>Step 3: how well must it run?</h4>
<p>1,136 ÷ 1,758 = <strong>65%</strong> of full speed during the running hours. As OEE over all scheduled hours, that is 1,136 ÷ 2,000 = 57%, below the 65% that Mei plans for. The specification has room.</p>
<h4>Step 4: ask which assumption hurts most</h4>
<p>If a size change takes 50 minutes instead of 30, the changes use 125 hours and the line must reach 67% while it runs. That does not sound serious. But 50 hours at the line's normal pace, 65% of full speed, are about 146,000 bottles. Remember this number: it comes back in Lesson 15.</p>
<h4>Where this method misleads</h4>
<ul><li><strong>Peaks.</strong> A yearly average hides the busy season. Repeat the calculation for your busiest month.</li>
<li><strong>Small orders.</strong> More customers often mean more size changes, not only more bottles.</li>
<li><strong>The next machine.</strong> A filler at 75 a minute is useless if the case packer after it stops at 60. The slowest step sets the pace of the line.</li>
<li><strong>Double margins.</strong> If sales, production and engineering each add 15% in secret, you buy a machine 52% too large (1.15 × 1.15 × 1.15). Keep one margin, and write it down.</li></ul>
"""),
4: ("Build the contingency, and test the whole investment", r"""
<p>Many budgets add "10% for contingency" because it sounds reasonable. The sponsor then asks, "Why not 5%?" and nobody can answer. Build it from the risks instead.</p>
<h4>From a risk list to a number</h4>
<table><thead><tr><th>Risk before Gate 3</th><th>Chance</th><th>Cost if it happens (CA$)</th><th>Chance × cost</th></tr></thead><tbody>
<tr><td>Bad drain or floor under the old line</td><td>40%</td><td>60,000</td><td>24,000</td></tr>
<tr><td>Euro rises by CA$0.10 before the order</td><td>30%</td><td>45,000</td><td>13,500</td></tr>
<tr><td>Larger electrical service needed</td><td>25%</td><td>120,000</td><td>30,000</td></tr>
<tr><td>Four extra weeks with the line stopped</td><td>30%</td><td>66,000</td><td>19,800</td></tr>
<tr><td>Second trip for a repeated factory test</td><td>30%</td><td>20,000</td><td>6,000</td></tr>
<tr><td>Harder installation, extra crane days</td><td>40%</td><td>30,000</td><td>12,000</td></tr>
<tr><td><strong>Total</strong></td><td></td><td>341,000</td><td><strong>105,300</strong></td></tr>
</tbody></table>
<p>CA$105,300 is the <strong>expected cost</strong>: the average if you could run the project many times. You run it once. If the six risks are independent of each other, a budget of 105,300 covers them in only about 55% of cases. The approved CA$150,000 covers about 75%. That is a choice you can explain: "Three times out of four, this is enough for the risks we know."</p>
<p>The four extra weeks cost 4 × 75,000 bottles × CA$0.22 = CA$66,000. This is the extra money the project pays. The benefit that arrives later is a separate loss, and Lesson 9 adds both. Always show where a cost comes from.</p>
<h4>What the list cannot do</h4>
<ul><li>It assumes that every other number in the budget is exact. Quotes and quantities also move. If the work budget can be wrong by about 5% either way, the CA$150,000 covers about 68% of cases, not 75%. So 75% is the best case, not a promise.</li>
<li>It covers only the risks you thought of. Look at old projects for the ones you forget.</li>
<li>Risks are often linked. A bad floor also delays the installation. Linked risks make the bad cases worse than this calculation shows.</li>
<li>The chances are judgments. Ask three people separately, then discuss the differences.</li></ul>
<p>For a large plant, the same idea is run thousands of times by computer. Our paper on <a href="../post/setting-cost-contingency-by-monte-carlo-p50-p80-and-the-risks-behind-them-for-a-100-million-process-plant.html">cost contingency by Monte Carlo</a> shows how.</p>
<h4>A quick estimate for Gate 1</h4>
<p>You know that a similar line at 50 bottles a minute cost CA$600,000, in today's prices. What would 75 a minute cost? Cost usually grows more slowly than size. A common rule of thumb raises the size ratio to the power 0.6:</p>
\[ 600{,}000 \times \left(\frac{75}{50}\right)^{0.6} = 600{,}000 \times 1.275 \approx \text{CA\$}765{,}000 \]
<p>This is a rough average for process equipment, not a law, and packaging machines may not follow it. With a power of 0.3 the answer is CA$678,000, and with 1.0 it is CA$900,000. The answer also covers only what the CA$600,000 covered. If that was the machine alone, add installation and the rest. Use it for a Class 5 number, then get quotes.</p>
<h4>Beyond payback</h4>
<p>Payback ignores everything after the money comes back. <strong>Net present value (NPV)</strong> counts the whole life in today's money. Lesson 8 explains the factor. For 10 years at 8% it is 6.710.</p>
<ul><li>Approved case: 400,000 × 6.710 − 1,500,000 = about <strong>+CA$1.18 million</strong>.</li>
<li>Bad case, high cost and lower benefit: 340,000 × 6.710 − 1,950,000 = about <strong>+CA$0.33 million</strong>.</li></ul>
<p>Even the bad case is above zero, but only if the benefit lasts at least 8 years. The model also leaves out tax. So ask two questions before you sign: will the product live that long, and what does your accountant say about tax?</p>
"""),
6: ("Three ways a bid comparison goes wrong", r"""
<h4>1. The weights are changed after the scores are known</h4>
<p>Suppose somebody prefers Bid A and suggests "a small correction": service and parts from 25 to 35, size change from 30 to 20. Nothing else moves.</p>
<table><thead><tr><th></th><th>Bid A</th><th>Bid B</th></tr></thead><tbody>
<tr><td>Original weights (30, 25, 25, 20)</td><td>75</td><td><strong>79</strong></td></tr>
<tr><td>Changed weights (20, 25, 35, 20)</td><td><strong>79</strong></td><td>77</td></tr>
</tbody></table>
<p>The winner changes, and both tables look professional. So write the weights down, with a date, before anyone opens a bid. Then test them openly: "Would a reasonable change of weights change the winner?" Here the answer is yes. It tells the team that the scores alone cannot decide.</p>
<h4>2. The cheap bid with the empty spaces</h4>
<p>A second example, from a different buyer. A supplier quotes €410,000 for a line, far below the others. The buyer reads the exclusions on page 14 and prices each one:</p>
<table><thead><tr><th>Item</th><th>CA$</th></tr></thead><tbody>
<tr><td>Quoted price, €410,000 × 1.65</td><td>676,500</td></tr>
<tr><td>Infeed conveyor, "by others"</td><td>28,000</td></tr>
<tr><td>Canadian electrical approval, "if required"</td><td>25,000</td></tr>
<tr><td>Interlocked guards on the capper, listed as an option</td><td>18,000</td></tr>
<tr><td>Start-up help: 15 days at €1,200</td><td>29,700</td></tr>
<tr><td>Freight, broker, unloading</td><td>37,500</td></tr>
<tr><td>First spare parts</td><td>20,000</td></tr>
<tr><td><strong>Comparable price</strong></td><td><strong>834,700</strong></td></tr>
</tbody></table>
<p>The "cheap" bid is now 23% higher than it looked, and no longer the lowest. The guards deserve a second look. A supplier that sells safeguarding as an option may not have understood your specification. That is a "must", not a price item.</p>
<h4>3. Questions with no record</h4>
<p>Keep one <strong>clarification log</strong> for each bid: the question, the written answer, the effect on price or date, and whether it is closed. Attach the closed log to the contract. Without it, the sales manager's friendly "yes, that is included" disappears when the project manager takes over.</p>
<h4>When should you reject the lowest price?</h4>
<p>Not because it is low, but when you cannot see how the bidder will deliver. Ask for three things: where each requirement is covered in the price, a reference for a similar product, and the names of the people who will do the work. If the answers are vague, the risk is yours after you sign.</p>
"""),
7: ("Follow the money: what are you exposed to?", r"""
<p>Payment terms look fair in a table of percentages. Look at them again as a question: "If the supplier stopped tomorrow, what would we lose?"</p>
<h4>Bid B, step by step</h4>
<table><thead><tr><th>After this event</th><th>Paid so far (€)</th><th>What protects the money</th></tr></thead><tbody>
<tr><td>Order signed</td><td>90,000</td><td>Bank guarantee</td></tr>
<tr><td>Drawings approved</td><td>180,000</td><td>Bank guarantee for both payments</td></tr>
<tr><td>Factory test passed</td><td>337,500</td><td>A tested line, if the contract makes it yours</td></tr>
<tr><td>Site test passed</td><td>405,000</td><td>The line is on your floor; 10% is still unpaid</td></tr>
<tr><td>Performance test passed</td><td>450,000</td><td>Warranty only</td></tr>
</tbody></table>
<p>The dangerous moment is the third row. You have paid 75%, and the line is still in another country. Three questions for your lawyer: When does ownership pass? Does the bank guarantee end before or after that moment? Who insures the line while it waits for the truck?</p>
<p>Also read the guarantee itself. Who can demand payment, with which documents, and until what date? A guarantee that expires in week 20 does not help with a factory test in week 22.</p>
<h4>Does the delay term cover your loss?</h4>
<p>Tansy Point agreed 0.5% a week, with a cap of 5%:</p>
<ul><li>€2,250 a week, or about CA$3,700.</li>
<li>The cap of €22,500 is reached after 10 weeks. After that, more delay costs the supplier nothing extra.</li></ul>
<p>What does a late week cost Tansy Point? The new line should bring CA$400,000 a year, or about CA$7,700 a week. So the delay term covers less than half. If the old line is already gone, the loss is much larger. Lesson 9 works that out.</p>
<p>This is normal. A supplier will rarely accept your full loss, and a very high rate may not be enforceable. The practical conclusion is different: <strong>protect yourself with the schedule, not only with the contract</strong>. Do not remove the old line until the new one has shipped.</p>
<h4>What if the line works, but slowly?</h4>
<p>A performance guarantee needs an ending. Agree in advance what happens if the line reaches 83% and never 85%:</p>
<ol><li>How many times may the supplier repair and repeat the test, and by what date?</li>
<li>Is there an agreed price reduction for each point below the target?</li>
<li>Below which level may you reject the line, and who pays to remove it?</li></ol>
<p>Without these answers, both sides argue about a machine that is already running. The numbers are commercial. The wording is for your lawyer.</p>
"""),
8: ("Downtime, and machines with different lives", r"""
<h4>Put a price on downtime</h4>
<p>The basic model ignored stops. Suppose reference customers had told Anton that a line like A stops for 40 hours a year and a line like B for 55. Each hour costs 4,500 bottles × CA$0.22 = CA$990 in extra co-packing.</p>
<table><thead><tr><th>CA$</th><th>Bid A</th><th>Bid B</th></tr></thead><tbody>
<tr><td>Energy, supplies, maintenance, per year</td><td>72,000</td><td>49,000</td></tr>
<tr><td>Downtime: 40 h or 55 h × 990</td><td>39,600</td><td>54,450</td></tr>
<tr><td><strong>Yearly cost</strong></td><td><strong>111,600</strong></td><td><strong>103,450</strong></td></tr>
<tr><td>Life-cycle cost, 10 years at 8%</td><td><strong>1,448,845</strong></td><td><strong>1,494,158</strong></td></tr>
</tbody></table>
<p>Now A wins by about CA$45,000. Fifteen hours a year change the decision. This is why Renata asked for evidence on parts and service before she agreed to B, and why the evidence mattered more than another discussion about price.</p>
<p>Not every stopped hour costs CA$990. If you can make up the bottles on Saturday, the cost is overtime. If a customer leaves, it is far higher. Use the cost that fits your situation, and say which one you used.</p>
<h4>Different lives: use a yearly cost</h4>
<p>Machine P costs CA$300,000 and lasts 6 years. Machine Q costs CA$420,000 and lasts 10. Running costs are CA$40,000 and CA$32,000 a year. Comparing the totals is not fair, because Q also serves you in years 7 to 10.</p>
<p>The <strong>equivalent annual cost</strong> spreads the price over the life, including the cost of money. Divide the price by the factor \(F\) for that life, then add the running cost:</p>
\[ \text{EAC} = \frac{\text{Price}}{F} + \text{Yearly cost} \]
<ul><li>P: 300,000 ÷ 4.623 + 40,000 = <strong>CA$104,895 a year</strong></li>
<li>Q: 420,000 ÷ 6.710 + 32,000 = <strong>CA$94,592 a year</strong></li></ul>
<p>Q costs about CA$10,300 less a year. The method assumes that you will need the machine for a long time and can replace it at a similar price. If the product may end in five years, do not use it. Compare both machines over five years, with an honest resale value.</p>
<h4>Choosing the discount rate</h4>
<p>A higher rate favours the cheap machine, because later savings count for less. So the rate is not a technical detail. Ask finance for one rate and use it for all projects. Do not choose a rate after you have seen the result.</p>
<h4>Do not forget what stays the same</h4>
<p>If both options need the same crew and the same building work, those costs do not change the choice between them. Leave them out of the comparison, but put them back in the total installed cost. Many budget surprises come from a cost that was "the same for both" and then belonged to neither.</p>
"""),
9: ("Check a utility, and price a late week", r"""
<h4>Is there enough compressed air?</h4>
<p>Devon measures the plant's air demand for one busy week. All figures are cubic metres of free air per minute.</p>
<table><thead><tr><th>Item</th><th>m³/min</th></tr></thead><tbody>
<tr><td>Highest demand measured</td><td>6.1</td></tr>
<tr><td>Old line, to be removed</td><td>−0.9</td></tr>
<tr><td>New line, from the supplier's data at full speed</td><td>+2.4</td></tr>
<tr><td><strong>New peak</strong></td><td><strong>7.6</strong></td></tr>
<tr><td>Compressor capacity, tested</td><td>8.0</td></tr>
</tbody></table>
<p>7.6 ÷ 8.0 = 95%. It fits on paper, with almost nothing left for a warm day, a dirty filter or a new leak. Before anyone buys a second compressor, Devon tests for leaks at night with the plant stopped. He finds 0.8 m³/min. Repairing them brings the peak to 6.8, or 85%. This is the best case. You rarely repair every leak, and new ones appear, so repeat the test every few months. If only half of it is repaired, the peak is 7.2, or 90%. The cheapest capacity was already paid for.</p>
<p>Do the same for electrical load, water, drainage and steam. Measure the busiest hour, add and subtract, then compare with a tested capacity. Leave the electrical load calculation to a licensed electrician or an engineer.</p>
<h4>Which chain sets the date?</h4>
<p>Two chains must meet in week 28:</p>
<ul><li><strong>The line:</strong> drawings, fabrication, factory test, shipping.</li>
<li><strong>The switchboard:</strong> load confirmed, order, 20 weeks of delivery, cables.</li></ul>
<p>If the switchboard is ordered in week 6, it arrives in week 26, with two weeks to spare. If the order waits until week 10, it arrives in week 30, two weeks <em>after</em> it is needed. A box that costs a small share of the budget now controls the whole project. Look for these items in the first month.</p>
<h4>What does one late week cost?</h4>
<table><thead><tr><th>When the delay happens</th><th>What is lost each week</th><th>CA$ a week</th></tr></thead><tbody>
<tr><td>Before the old line is removed</td><td>The benefit of the new line: 400,000 ÷ 52</td><td>about 7,700</td></tr>
<tr><td>After it is removed</td><td>All 100,000 bottles a week go to the co-packer (100,000 × 0.22)</td><td>about 22,000</td></tr>
</tbody></table>
<p>The same delay costs almost three times as much after the old line is gone. The old line's waste and overtime have stopped too, so they are not counted again. This assumes that the co-packer has room for all the bottles. If it does not, you lose sales, and the cost is higher. That is the reason for Mei's rule: nothing is removed until the new line has passed its factory test and has shipped.</p>
<h4>Plan the shutdown backward, in hours</h4>
<p>For the stopped weeks, a weekly plan is too rough. List each task with its crew, its hours and what must be finished first. Then mark the tasks that need the same crane, the same floor area or the same electrician. Most shutdown delays are not slow work. They are two crews waiting for one thing.</p>
"""),
11: ("What a short test can and cannot prove", r"""
<p>A factory test runs for two hours. The line will run for about 2,000 hours a year. How much can two hours tell you?</p>
<h4>Turn a failed test into a repair list</h4>
<p>In week 22 the line made 6,930 of 9,000 possible bottles. "77%" tells you that it failed. It does not say why. Anton's team sorts the 2,070 lost bottles:</p>
<table><thead><tr><th>Loss</th><th>Bottles</th><th>Share of the loss</th></tr></thead><tbody>
<tr><td>Stops: 14 minutes, mostly caps jammed in the feeder</td><td>1,050</td><td>51%</td></tr>
<tr><td>Slow running after each restart</td><td>600</td><td>29%</td></tr>
<tr><td>Rejected bottles: loose caps</td><td>420</td><td>20%</td></tr>
</tbody></table>
<p>The first two point at the cap feeder. The loose caps may have the same cause, but the team also checks the closing torque of the capping heads before it agrees. The supplier repairs what the log shows instead of "tuning the line". Always ask for the raw log: time of each stop, reason, and count.</p>
<h4>One stop can decide a short test</h4>
<p>In a two-hour test, one stop of 10 minutes costs 8.3 percentage points. In four hours it costs 4.2. A short test punishes bad luck and rewards good luck. So agree in advance how to treat a stop that is not the line's fault, such as a power cut at the factory, and make the site and performance tests longer.</p>
<h4>Zero defects is not zero risk</h4>
<p>Suppose you check 1,000 bottles and find no leaks. Is the leak rate zero? No. A useful rule says that if you see no failures in \(n\) independent tries, the real rate could still be as high as about \(3/n\), with 95% confidence. Here that is 3 ÷ 1,000 = 0.3%. On 5.2 million bottles a year, 0.3% is 15,600 leaking bottles.</p>
<p>To support a claim of "less than 0.1%", you need about 3,000 bottles with no leak at all. This is the <strong>rule of three</strong>. It needs more than about 30 units. It assumes that failures are independent, that the check finds every bad bottle, and that the test looks like normal production. A test with perfect bottles and a rested crew does not.</p>
<h4>So what is the test for?</h4>
<ul><li>It proves that safety functions work, one by one. This part needs no statistics: every function must pass.</li>
<li>It finds large faults while they are cheap to repair.</li>
<li>It gives both sides a measured starting point.</li></ul>
<p>It does not prove a year of reliability. For that you have the performance test, the warranty and your own records. Write down which requirement each test covers. If one has no test, such as the time for a size change, you have found a hole in the contract.</p>
<h4>Source</h4>
<ul class="sources"><li>Hanley, J. A. and Lippman-Hand, A. (1983), <a href="https://doi.org/10.1001/jama.1983.03330370053031" rel="noopener">If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators</a>, <em>JAMA</em>, 249(13), 1743–1745 (the rule of three)</li></ul>
"""),
12: ("Hard calls at Gate 4, and planning the ramp-up", r"""
<h4>Five open items: go or no-go?</h4>
<p>The review in week 35 lists these items. Decide on each one before you read the last column.</p>
<table><thead><tr><th>Open item</th><th>Decision</th><th>Reason</th></tr></thead><tbody>
<tr><td>Guard door switch on the labeller works, but its test record is missing</td><td><strong>No-go</strong></td><td>No record means not proven. Test it again today and sign. It takes minutes</td></tr>
<tr><td>Two night-shift operators have not been checked on clearing jams</td><td><strong>Go with a condition</strong></td><td>Start with the trained day shift only, and take the two names off the line's schedule tonight. Nobody untrained runs the line, so no safety item stays open. If you cannot run without them, it is a no-go</td></tr>
<tr><td>Allergen cleaning result is still at the laboratory</td><td><strong>No-go for product</strong></td><td>Water runs may continue. Product waits for the result</td></tr>
<tr><td>Paint scratch on a panel</td><td><strong>Go</strong></td><td>No effect on safety, food or output. List C, with a date</td></tr>
<tr><td>Manual for the date coder is a draft</td><td><strong>Go with a condition</strong></td><td>Acceptable if the start, stop, cleaning and lockout steps are final and on the floor, and the printed date and lot code have been checked</td></tr>
</tbody></table>
<p>Two rules help. First, a condition must be something you can enforce tonight, not a hope for next week. Second, a condition may keep people or product away from a hazard, but it may never accept the hazard. A safeguard works and is proven, or the line does not run.</p>
<h4>Who can say no?</h4>
<p>If the project lead is also the person who must report the delay, the pressure is unfair. At Tansy Point, three people must each sign before the start: Mei for operations, Devon for maintenance and safety devices, and the food safety lead. One missing signature means no-go.</p>
<p>But the right to stop is not theirs alone. Anyone who sees a danger, including an operator or a contractor, can stop the start-up at once. In BC, a person must not run a machine, or ask others to run it, with reasonable cause to believe that it creates an undue hazard (<a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-03-rights-and-responsibilities" rel="noopener">OHS Regulation, Part 3</a>, section 3.12). Nobody is punished for speaking up.</p>
<h4>The line will not start at 100%</h4>
<p>Plan the first weeks as a curve. Tansy Point needs 100,000 bottles a week in total:</p>
<table><thead><tr><th>Week</th><th>36</th><th>37</th><th>38</th><th>39</th><th>40</th><th>Total</th></tr></thead><tbody>
<tr><td>Planned (thousands)</td><td>40</td><td>60</td><td>75</td><td>90</td><td>100</td><td>365</td></tr>
<tr><td>One week slower</td><td>40</td><td>40</td><td>60</td><td>75</td><td>90</td><td>305</td></tr>
</tbody></table>
<p>The five weeks need 500,000 bottles. On the planned curve, 135,000 are missing. The co-packer already fills 25,000 a week, or 125,000 in five weeks, so only 10,000 more are needed. On the slower curve, 195,000 are missing: 70,000 more than usual, or about CA$15,400 at CA$0.22 each. That is a small price for not pushing the crew. Mei books the capacity in advance and tells the customer the truth.</p>
<h4>What to watch in the ramp-up</h4>
<ul><li>The three most frequent stops each day, not only the output.</li>
<li>Any safeguard that trips often. People bypass devices that annoy them, so find the cause early.</li>
<li>Rejects by reason, compared with the factory test.</li>
<li>Tired people. The best operators are asked to stay late every day in these weeks.</li></ul>
"""),
14: ("Forecast one contract, and know when to give money back", r"""
<h4>Paid is not committed, and committed is not forecast</h4>
<p>Look inside the electrical line of the week 30 report. The budget is CA$150,000.</p>
<table><thead><tr><th>Electrical and controls</th><th>CA$</th></tr></thead><tbody>
<tr><td>Signed contract</td><td>138,000</td></tr>
<tr><td>Approved change: longer cable route</td><td>8,000</td></tr>
<tr><td><strong>Committed</strong></td><td><strong>146,000</strong></td></tr>
<tr><td>Still to buy: labels, testing, final inspection</td><td>12,000</td></tr>
<tr><td><strong>Forecast at the end</strong></td><td><strong>158,000</strong></td></tr>
<tr><td>Paid so far</td><td>96,000</td></tr>
</tbody></table>
<p>Somebody who looks at invoices says, "We have CA$54,000 left." Somebody who looks at commitments says, "We have CA$4,000 left." Only the forecast tells the truth: this line will end CA$8,000 over. The three numbers come from three different questions, so put them side by side.</p>
<h4>Ask for the "still to buy" list every month</h4>
<p>It is the weakest number and the most useful one. Ask each contract owner: "What will you need that nobody has ordered?" Expect small answers such as signs, permits, rental, disposal and overtime. They add up.</p>
<h4>Contingency should fall with the risk</h4>
<table><thead><tr><th>Moment</th><th>Contingency left (CA$)</th><th>Expected cost of open risks (CA$)</th><th>Cover</th></tr></thead><tbody>
<tr><td>Gate 3</td><td>150,000</td><td>105,300</td><td>1.4 times</td></tr>
<tr><td>Week 22, after the factory test</td><td>138,000</td><td>70,000</td><td>2.0 times</td></tr>
<tr><td>Week 30, floor open, line delivered</td><td>110,000</td><td>37,000</td><td>3.0 times</td></tr>
</tbody></table>
<p>Money was used, and the project still became <em>safer</em>, because risks closed faster than the money went out. Watch the cover, not only the balance. If the cover falls below about 1, you do not have enough for the average case. Tell the sponsor that day.</p>
<p>Cover is not a probability. A cover of 1 means only that the money equals the average cost, so it is too small in many cases. A cover of 2 or 3 is comfortable when the open risks are many and small. It can still fail when one risk is large. A 10% chance of losing CA$370,000 also has an expected cost of 37,000, so CA$110,000 gives a cover of 3. If it happens, you are CA$260,000 short. So check a second number each time: is the money left larger than the largest open risk?</p>
<p>High cover is a message too. If no single open risk is larger than the money left, Anton can tell Renata in week 30, "We may be able to return some of this." At the end, CA$60,000 went back. Project leads often hide spare contingency "just in case", and then spend it on extras. Returning it builds the trust you need for the next request.</p>
<h4>A change order that looks free</h4>
<p>A contractor offers to move a panel "at no cost". Ask three questions before you say yes. Does it change the drawings that your electrician and inspector rely on? Does it add days? Does it affect access for maintenance? A change with a price of zero still needs a signature, because its effects are not zero.</p>
"""),
15: ("Separate what the line did from what the market did", r"""
<p>Renata sees a benefit of CA$340,000 instead of CA$400,000 and asks a fair question: "Was the project a mistake?" Mei answers with numbers.</p>
<h4>Step 1: split the gap</h4>
<table><thead><tr><th>CA$ a year</th><th>Approved</th><th>Real</th><th>Gap</th></tr></thead><tbody>
<tr><td>Bottles filled in-house (1.3M and 1.1M × 0.22)</td><td>286,000</td><td>242,000</td><td>44,000</td></tr>
<tr><td>Less waste and overtime</td><td>114,000</td><td>98,000</td><td>16,000</td></tr>
<tr><td><strong>Total</strong></td><td><strong>400,000</strong></td><td><strong>340,000</strong></td><td><strong>60,000</strong></td></tr>
</tbody></table>
<h4>Step 2: find the physical cause</h4>
<p>The line filled 200,000 fewer bottles than planned. Lesson 3 showed that 150 size changes at 50 minutes instead of 30 use 50 more hours a year. At full speed that would be 225,000 bottles. But the line reaches only about 65% of full speed while it runs, so a fair number is about 146,000 bottles. The slow size changes explain about three quarters of the shortfall. For the other 54,000, Mei reads the stop log. She also checks the orders: customers still wanted all 5.2 million bottles, so the market did not cause the gap.</p>
<h4>Step 3: decide what is worth fixing</h4>
<p>If practice, better tools and a standard method bring the change back to 30 minutes, about CA$32,000 a year is within reach (146,000 × CA$0.22). Mei can spend some money on this and still be well ahead. Compare each repair with its own benefit, as if it were a small project. It is one.</p>
<h4>Step 4: judge the investment again</h4>
<p>Using the 10-year factor of 6.710 from Lesson 8:</p>
<ul><li>Approved: 400,000 × 6.710 − 1,500,000 = about CA$1.18 million.</li>
<li>If year 1 repeats: 340,000 × 6.710 − 1,440,000 = about CA$0.84 million.</li></ul>
<p>The project is still clearly worth doing. It is worth less than promised, and everybody now knows why.</p>
<h4>When the market moves</h4>
<p>Imagine that sales had also dropped by 10%. Then part of the gap would belong to the market. A fair method is to ask, "With the real sales, what would the approved line have earned?" The difference between that and the approved case is the market. The rest is the project. Do this calculation before the meeting, because in the meeting people will argue about blame.</p>
<h4>Make the next estimate better</h4>
<p>Keep a one-page record of each project: approved and real cost for every line, approved and real dates, the risks that happened, and the risks that nobody had listed. After three projects, you have something no consultant can sell you: your own ranges.</p>
"""),
}

PRACTICE = {
3: [
 ("A packing line must make 3.6 million packs a year in 2,400 hours at 70% OEE. What speed does it need, in packs a minute? What do you specify with one margin of 15%?",
  "<p>3,600,000 ÷ (2,400 × 0.70) = 2,143 packs an hour, or 35.7 a minute. With 15%: 35.7 × 1.15 = <strong>41 packs a minute</strong>. Write the 15% in the design basis, so that nobody adds it twice.</p>"),
 ("A line makes 1.8 million units of size S at 60 a minute and 0.9 million of size L at 45 a minute. It is scheduled for 1,800 hours. There are 120 size changes a year of 45 minutes each. Does it fit?",
  "<p>Hours at full speed: 1,800,000 ÷ 3,600 = 500, and 900,000 ÷ 2,700 = 333. Total 833. Size changes use 120 × 0.75 = 90 hours, so 1,710 remain. The line must reach 833 ÷ 1,710 = <strong>49%</strong> while it runs. That is comfortable. Next, check the busiest month and the machine after this one.</p>"),
 ("Rewrite this requirement so that it can be tested: \"The machine must be easy to maintain.\"",
  "<p>One good answer: \"One technician can replace each wear part on the attached list in 30 minutes or less, with standard tools, with the machine locked out. All parts on the list can be delivered in Canada within five working days.\" It names the person, the task, the limit and the condition. You can test it at the factory with a stopwatch.</p>"),
],
4: [
 ("Equipment CA$420,000, installation 85,000, electrical 60,000, building work 45,000, engineering 50,000, start-up and training 40,000. Add a contingency of 10%. What is the total installed cost, and what share is the equipment?",
  "<p>Work budget: 700,000. Contingency: 70,000. Total: <strong>CA$770,000</strong>. The equipment is 420,000 ÷ 770,000 = <strong>55%</strong>.</p>"),
 ("A Class 4 estimate is CA$900,000. Give the widest typical range. What should you tell a sponsor who wants \"one number\"?",
  "<p>−30% to +50%: <strong>CA$630,000 to CA$1,350,000</strong>. Tell the sponsor: \"The best single number today is 900,000, but the design can only support this range. We need the Gate 2 money to narrow it.\" Giving one number without the range turns a guess into a promise.</p>"),
 ("Three risks: 30% chance of CA$50,000, 20% of CA$80,000 and 50% of CA$12,000. The contingency is CA$40,000. What is the expected cost? Is the contingency enough?",
  "<p>15,000 + 16,000 + 6,000 = <strong>CA$37,000</strong>. It covers the average, but not the worst single risk: if the CA$80,000 event happens, the money is gone twice. Either reduce that risk before the order, or tell the sponsor clearly that it is not covered.</p>"),
 ("The project in the first problem brings CA$160,000 a year. What is the payback, and what is it if the cost ends 30% higher?",
  "<p>770,000 ÷ 160,000 = <strong>4.8 years</strong>. At 1,001,000 it is <strong>6.3 years</strong>. If your company's limit is five years, the project passes only if nothing goes wrong. That is worth saying out loud.</p>"),
],
6: [
 ("Bid X: CA$310,000 with freight and unloading. Start-up help is 15,000 extra, electrical approval 8,000, spare parts 12,000. Bid Y: €180,000 with start-up help and approval. Freight 18,000, broker 4,000, unloading 3,000, spare parts 10,000 (all CA$). The rate is 1.65. Compare them.",
  "<p>X: 310,000 + 35,000 = <strong>CA$345,000</strong>. Y: 297,000 + 35,000 = <strong>CA$332,000</strong>. Y is CA$13,000 lower. The quoted prices, 310,000 and 297,000, happen to show the same gap, but you could not know that before you added the missing items.</p>"),
 ("In the same case, at what exchange rate are the two bids equal? What happens at 1.75?",
  "<p>Y may rise by CA$13,000 on €180,000: 13,000 ÷ 180,000 = 0.072. They are equal at about <strong>CA$1.72</strong>. At 1.75, Y costs 350,000 and X is CA$5,000 lower. A move of 4% in the euro decides this purchase, so the currency needs a plan before you choose.</p>"),
 ("Weights are 40 (output), 35 (service) and 25 (cleaning). X scores 4, 3 and 5. Y scores 3, 5 and 3. Calculate both scores out of 100. What do you conclude?",
  "<p>X: (160 + 105 + 125) ÷ 5 = <strong>78</strong>. Y: (120 + 175 + 75) ÷ 5 = <strong>74</strong>. The gap is small. Look at the largest difference, which is service (3 against 5), and ask what poor service would cost you in downtime. Then decide with both numbers on the table.</p>"),
],
7: [
 ("A CA$600,000 contract is paid 30% at order, 50% on delivery and 20% after the performance test. How much is still unpaid on the day the machine first runs? Which question would you ask about the first payment?",
  "<p>20%, or <strong>CA$120,000</strong>. Ask what secures the first CA$180,000 if the supplier fails before delivery. Then ask what the 50% proves. \"Delivery\" shows that a crate arrived, not that the machine passed a factory test.</p>"),
 ("The delay term is 0.75% of CA$600,000 a week, with a cap of 6%. The machine is five weeks late. What is due? When is the cap reached?",
  "<p>0.75% is 4,500 a week, so five weeks are <strong>CA$22,500</strong>. The cap is 36,000 and is reached after <strong>eight weeks</strong>. If the machine could be later than that, ask what else the contract lets you do.</p>"),
 ("Rewrite this milestone: \"Third payment, 30%, due on 15 May.\"",
  "<p>For example: \"Third payment, 30%, due 15 days after both parties sign the report of a passed factory acceptance test, with all safety items closed.\" The money now follows proof. If the test is late, the payment is late too, without an argument.</p>"),
],
8: [
 ("A more efficient motor package costs CA$45,000 more and saves CA$9,000 a year. You will keep the machine for 8 years. At 8%, F = 5.747. Is it worth it?",
  "<p>9,000 × 5.747 = 51,720. Minus 45,000, the gain is about <strong>CA$6,700</strong> in today's money, so yes, by a little. Simple payback is 5 years. If the saving were only 7,500 a year, the answer would change (43,100 against 45,000). Check how sure you are of the saving.</p>"),
 ("Machine M costs CA$250,000 and 38,000 a year. N costs 310,000 and 26,000 a year. Compare them over 10 years at 10% (F = 6.145).",
  "<p>M: 250,000 + 38,000 × 6.145 = <strong>CA$483,494</strong>. N: 310,000 + 26,000 × 6.145 = <strong>CA$469,759</strong>. N is about CA$13,700 cheaper to own. (The totals use the unrounded factor.)</p>"),
 ("The product may be stopped after 4 years. Repeat the comparison with F = 3.170 and no resale value. What do you learn?",
  "<p>M: 370,455. N: 392,417. Now M is about <strong>CA$22,000 cheaper</strong>. The dearer machine needs time to pay back. If you are not sure that the product will live, buy the cheaper machine or ask what N would sell for after four years.</p>"),
 ("Unit S costs CA$90,000, lasts 5 years and costs 12,000 a year to run. Unit T costs 150,000, lasts 10 years and costs 9,000 a year. At 10%, F is 3.791 for 5 years and 6.145 for 10. Which has the lower equivalent annual cost?",
  "<p>S: 90,000 ÷ 3.791 + 12,000 = <strong>CA$35,742</strong>. T: 150,000 ÷ 6.145 + 9,000 = <strong>CA$33,412</strong>. T is lower by about CA$2,300 a year, if you will need the unit for ten years.</p>"),
],
9: [
 ("A chiller takes 22 weeks to arrive and is needed in week 34. You want a buffer of three weeks. When must you order it? In week 12 the order is still not signed. What do you report?",
  "<p>34 − 22 − 3 = <strong>week 9</strong>. In week 12 the buffer is used up: 12 + 22 = 34. Report it now: \"There is no buffer left on the chiller. Every further week moves the installation.\" Offer choices, such as a paid faster delivery, a rental unit or a new date.</p>"),
 ("Compressor capacity is 12 m³/min. The measured peak is 9.4. The old machine uses 1.1 and the new one 2.9. A leak test finds 1.2. What is the load before and after the leaks are repaired?",
  "<p>9.4 − 1.1 + 2.9 = 11.2, or <strong>93%</strong>. After the repairs: 10.0, or <strong>83%</strong>. Repair first, then decide about a new compressor.</p>"),
 ("A plant ships 40,000 units a week. The line will be stopped for six weeks. The co-packer can make 60,000 in that time. The plant can build 15,000 extra units a week. How early must it start?",
  "<p>Needed: 240,000. Minus 60,000, the stock must be 180,000. 180,000 ÷ 15,000 = <strong>12 weeks</strong> before the stop. Check two more things: the storage space, and the shelf life of the product.</p>"),
],
11: [
 ("A machine should make 40 pieces a minute. The test lasts three hours and the pass mark is 90%. It makes 6,300 good pieces. Pass or fail?",
  "<p>Possible: 40 × 180 = 7,200. The pass mark is 6,480. The result is 6,300 ÷ 7,200 = <strong>87.5%, a fail</strong>.</p>"),
 ("The log shows one stop of 12 minutes, caused by a power cut in the supplier's building. How much did it cost? What do you do?",
  "<p>12 × 40 = 480 pieces, or 6.7 points. Without the stop, the machine might have passed. But do not simply add the pieces back. If the contract has a rule for outside stops, follow it. If it has none, <strong>repeat the test</strong>. Add the rule to your next request for quotation.</p>"),
 ("You check 1,500 packs and find no leaks. What leak rate can you still not exclude? How many packs with no leak would support \"less than 0.05%\"?",
  "<p>3 ÷ 1,500 = <strong>0.2%</strong>. For 0.05% you need 3 ÷ 0.0005 = <strong>6,000 packs</strong> without one leak. Both use the rule of three, with about 95% confidence.</p>"),
],
12: [
 ("Sort these open items into go, go with a condition, or no-go: (a) an emergency stop button is stiff but works; (b) the lockout procedure is written but nobody has tried it on the real machine; (c) a spare motor has not arrived; (d) one floor drain cover is missing in the walkway.",
  "<p>(a) <strong>No-go</strong>. A stop that needs force may not work in an emergency. Replace it and test it again. (b) <strong>No-go</strong>. Walk through it with the people who will use it. This takes an hour. (c) <strong>Go</strong>, with a delivery date and a plan for a failure. (d) <strong>No-go until it is closed</strong>. Somebody can fall today, even if the machine is not running. Cover or barrier it at once.</p>"),
 ("The contract asks for five hours at 90 a minute and 88% test efficiency. The line makes 23,950 good units. Is the last payment due?",
  "<p>Possible: 90 × 300 = 27,000. Needed: 23,760. The result is 88.7%, <strong>a pass</strong>. The last payment is due only if the other conditions are met too, such as the final documents. Read the milestone again before you sign.</p>"),
],
14: [
 ("Budget 95,000. Signed contract 84,000. Approved change 6,500. Still to buy 9,000. Paid 40,000. Give the committed amount, the forecast and the message for the sponsor.",
  "<p>Committed: 90,500. Forecast: <strong>99,500</strong>. The line will end CA$4,500 over budget, although only 40,000 has been paid. Say so now, and say which risk it came from.</p>"),
 ("The contingency was 80,000. You have used 31,000. Open risks have an expected cost of 22,000. What is the cover? What would worry you?",
  "<p>49,000 are left. 49,000 ÷ 22,000 = <strong>2.2 times</strong>. That is healthy. It should worry you if one open risk alone could cost more than 49,000, or if nobody has updated the risk list for a month.</p>"),
 ("The sales team asks for a window in the machine, so that visitors can watch. It costs CA$6,000. The project has unused contingency. What do you answer?",
  "<p>\"It is a new idea, not a risk, so contingency cannot pay for it.\" Ask the supplier for the price, the days and any effect on guarding. Then the sponsor decides: new money, a swap, or later. A window is also a change to a guard, so the supplier must confirm that the safeguarding stays valid.</p>"),
],
15: [
 ("A machine was approved to pack 500,000 units in-house and save CA$0.30 on each. In year 1 the market fell, and only 450,000 could be sold. The machine packed 430,000. Split the gap.",
  "<p>Approved: 150,000. Real: 129,000. Gap: <strong>21,000</strong>. Market: 50,000 units × 0.30 = <strong>15,000</strong>. Machine: 20,000 units × 0.30 = <strong>6,000</strong>. Most of the gap is not the project's fault, and the 6,000 is what the team can work on.</p>"),
],
}

CASE = dict(id="cp-case", type="case", title="Capstone case: Larkstone Bakery buys a wrapper", after_step=15,
 intro="A second company, with new numbers and no hints in the text. Work through six tasks, then compare with the model answers. Allow about an hour.",
 config=dict(story=r"""
<h3>The situation</h3>
<p><strong>Larkstone Bakery</strong> is a fictional bakery near Vancouver, BC with 45 people. It wraps its granola bars on an old machine that breaks down every week. Farah, the general manager, wants a new wrapping machine. She asks you to lead the project. Here is everything you know.</p>
<h4>The need</h4>
<p>Sales need 2.6 million packs a year. The line is scheduled for 2,500 hours a year. The team plans for an OEE of 65% and wants one margin of 15%. Both suppliers build this machine for 32 packs a minute.</p>
<h4>The first budget, before any bids</h4>
<table><thead><tr><th>Item</th><th>CA$</th></tr></thead><tbody>
<tr><td>Wrapping machine, comparable price</td><td>260,000</td></tr>
<tr><td>Installation</td><td>45,000</td></tr>
<tr><td>Electrical and air</td><td>55,000</td></tr>
<tr><td>Building work</td><td>20,000</td></tr>
<tr><td>Engineering and project lead</td><td>35,000</td></tr>
<tr><td>Start-up and training</td><td>25,000</td></tr>
<tr><td>Contingency</td><td>50,000</td></tr>
</tbody></table>
<p>The expected benefit is CA$140,000 a year. The estimate is Class 3.</p>
<h4>Two bids</h4>
<table><thead><tr><th></th><th>Bid P (Quebec)</th><th>Bid Q (United States)</th></tr></thead><tbody>
<tr><td>Quoted price</td><td>CA$228,000, delivered</td><td>US$190,000</td></tr>
<tr><td>Start-up help</td><td>CA$12,000 extra</td><td>Included</td></tr>
<tr><td>Canadian electrical approval</td><td>CA$5,000 extra</td><td>Included</td></tr>
<tr><td>Spare parts</td><td>CA$10,000</td><td>CA$7,000</td></tr>
<tr><td>Freight and broker</td><td>Included</td><td>CA$12,000</td></tr>
<tr><td>Running cost per year</td><td>CA$38,000</td><td>CA$31,000</td></tr>
</tbody></table>
<p>The planning rate is CA$1.40 per US dollar. The broker has confirmed that no duty applies. Larkstone will keep the machine for 8 years and uses a discount rate of 9% (F = 5.535). Both bids meet every "must".</p>
<h4>The schedule</h4>
<p>The machine arrives in week 20. A new electrical panel must be on site in week 19. It takes 14 weeks to arrive, and you want a buffer of two weeks.</p>
<h4>Later: the factory test</h4>
<p>The contract asks for 90 minutes at 32 packs a minute, with a pass mark of 90%. The machine makes 2,506 good packs. One light curtain stops the machine, but the measured stopping time is longer than the supplier's own safety calculation allows. The supplier says, "It stops, so it is fine. We will adjust it in Vancouver."</p>
<h4>Later still: the day before start-up</h4>
<p>Four items are open: (1) the light curtain has been repaired, and the retest is booked for tomorrow afternoon; (2) the metal detector after the wrapper is not yet calibrated; (3) one of six operators is on holiday and not trained; (4) the machine's nameplate has a spelling mistake. A supermarket expects its order in three days.</p>
""", tasks=[
 ("What speed do you specify?", r"""<p>2,600,000 ÷ (2,500 × 0.65) = 1,600 packs an hour, or 26.7 a minute. With 15%: 30.7, so 31 is enough. Both suppliers offer 32 as a standard speed, so specify <strong>32 packs a minute</strong>. That makes the real margin 20%. Write 20% in the design basis, so that nobody adds more.</p>
<p><strong>A strong answer also</strong> names the bar and film for which the speed must be reached, and checks that the oven before the machine and the case packing after it can keep up.</p>"""),
 ("What does the first budget tell Farah? Do not ask her to approve it yet.", r"""<p>Work budget: 440,000. With contingency: <strong>CA$490,000</strong>. Payback: 490,000 ÷ 140,000 = <strong>3.5 years</strong>. At the high end of Class 3 (+30%), the cost is 637,000 and payback is <strong>4.6 years</strong>.</p>
<p>Tell her both numbers, and ask what would make her say no. She approves the money only after the bids are compared, so check this budget again in the next task.</p>"""),
 ("Which bid do you recommend?", r"""<table><thead><tr><th>CA$</th><th>Bid P</th><th>Bid Q</th></tr></thead><tbody>
<tr><td>Comparable price</td><td>228,000 + 27,000 = 255,000</td><td>266,000 + 19,000 = 285,000</td></tr>
<tr><td>Life-cycle cost, 8 years at 9%</td><td>465,323</td><td>456,579</td></tr></tbody></table>
<p>Q costs CA$30,000 more to buy, saves CA$7,000 a year (payback 4.3 years) and is cheaper to own by about <strong>CA$8,700</strong>. That is less than 2% of the total, so call it <strong>a tie</strong>. At CA$1.50 per US dollar, Q costs CA$19,000 more and P wins by about CA$10,300. The two are equal near CA$1.45.</p>
<p><strong>The recommendation:</strong> do not let CA$8,700 decide. Ask both references about yearly downtime and parts delivery. Either choice is defensible if you can explain it. The lead also disappears if Q saves CA$5,400 a year instead of 7,000. If the references do not separate the two bids, P is the safer choice: no exchange risk, CA$30,000 less to pay, and it fits the budget.</p>
<p><strong>The trap:</strong> the budget has 260,000 for the machine. Bid Q needs 285,000. If you choose Q, the work budget rises by 25,000 to 465,000 and the total to CA$515,000. Payback becomes 3.7 years, or 4.8 years at +30%. Farah must know <em>before</em> she approves. Do not take it quietly from the contingency. Bid P fits, with 5,000 to spare.</p>"""),
 ("When do you order the electrical panel?", r"""<p>19 − 14 − 2 = <strong>week 3</strong>. That is very early, perhaps before the final machine drawings. So ask both bidders for the electrical load now, as part of the bid, and get a licensed electrician to confirm it. If week 3 is not possible, the panel sets the date of the project and not the machine.</p>"""),
 ("What do you do after the factory test?", r"""<p>Possible: 32 × 90 = 2,880. Pass mark: 2,592. Result: 2,506, or <strong>87%, a fail</strong>. But the output is the smaller problem.</p>
<p>The light curtain is a <strong>failed safety function</strong>. The stopping time decides how far the curtain must be from the danger. "It stops" is not enough if a hand can arrive first. The supplier must correct the machine or the distance, show the new calculation and repeat the safety test at the factory. Then it repeats the full 90 minutes. Ask a qualified safety professional to check the new calculation, and measure the stopping time again after installation in Vancouver. Do not ship, and do not release the payment.</p>"""),
 ("Go or no-go for tomorrow?", r"""<p><strong>No-go for now.</strong></p>
<ul><li>Item 1: no-go. A repaired safeguard is not a proven one. Keep the machine locked out except for the controlled retest, measure the stopping time again, and sign the record.</li>
<li>Item 2: no-go for product. The metal detector protects the customer. Make no product for sale until it is calibrated, finds every test piece and rejects the pack, with a signed record. The food safety lead releases it.</li>
<li>Item 3: go with a condition. The five trained operators run the machine, and the sixth does not until trained.</li>
<li>Item 4: go. It is a C item. But ask the supplier whether the plate needs a formal correction for the electrical approval.</li></ul>
<p>If items 1 and 2 are closed tomorrow afternoon, hold the review again, and then decide. Call the supermarket today, not in three days. Offer a part delivery from the old machine or a co-packer, if one of them is still available.</p>"""),
], check=["I found the budget problem in Task 3 without help", "I treated the bid result as a tie and looked for better evidence", "I put the safety fault before the output in Task 5", "I separated conditions that can be enforced from hopes in Task 6"]))

EXTRA = [  # (module, question)
 (1, E("A plan has three separate margins of 15%, added by sales, production and engineering. How much larger than the need is the machine?", ["About 52%", "Exactly 45%", "About 15%", "About 38%"], 0, "1.15 × 1.15 × 1.15 = 1.52. Use one margin and write it down.")),
 (1, E("Two risks: a 25% chance of CA$80,000 and a 50% chance of CA$20,000. What is their expected cost?", ["CA$30,000", "CA$100,000", "CA$50,000", "CA$37,500"], 0, "0.25 × 80,000 + 0.50 × 20,000 = 20,000 + 10,000.")),
 (1, E("A contingency equals the expected cost of the known risks. What is true?", ["It covers the average, so it can easily be too small", "It covers every case, because all risks are included", "It is too high, because most risks never happen", "It also pays for good ideas that arrive later on"], 0, "The project runs once, not many times. The real cost can be well above the average.")),
 (2, E("A bid is 25% below the others. The exclusions list says guards are optional. What is the best reaction?", ["Treat it as a failed must until the scope is clear", "Accept it, and buy the guards from another firm", "Add the guard price and rank it by total only", "Ask the other bidders to match the lower price"], 0, "Safeguarding is a must. The supplier may not have understood the specification.")),
 (2, E("Somebody wants to change the scoring weights after the bids are opened. What should the team do?", ["Keep the agreed weights and test changes openly", "Change them if the project lead alone agrees", "Change them so that the cheaper bid can win", "Remove the scoring, and use the price alone"], 0, "Changing weights later can choose the winner. A sensitivity test is fair if everybody sees it.")),
 (2, E("Machine P lasts 6 years and Q lasts 10. Both will be replaced when they wear out. Which figure compares them fairly?", ["Equivalent annual cost", "Purchase price per tonne", "Total cost over each life", "Simple payback of each one"], 0, "It turns price and running cost into a cost per year, so different lives can be compared.")),
 (2, E("Bid B is cheaper to own by CA$8,000 a year, but may stop 12 hours more each year. A stopped hour costs CA$900. What follows?", ["The downtime would cancel the advantage", "The advantage stays almost the same size", "Downtime belongs in the contingency only", "The bids can no longer be compared at all"], 0, "12 × 900 = CA$10,800 a year, more than the CA$8,000.")),
 (3, E("In a 2-hour test, the line stops once for 6 minutes and otherwise runs perfectly at full speed. What is the test efficiency?", ["95%", "94%", "88%", "97%"], 0, "114 of 120 minutes = 95%.")),
 (3, E("You inspect 600 packs and find no defects. Which statement is fair, at about 95% confidence?", ["The defect rate could still be up to 0.5%", "The defect rate is zero for this machine", "The defect rate is certain to be below 0.1%", "Nothing at all can be said about the rate"], 0, "Rule of three: 3 ÷ 600 = 0.5%.")),
 (3, E("Air demand peaks at 7.0 of 8.0 m³/min. The new machine adds 1.8, and the old one releases 0.6. Leaks of 0.9 can be repaired. What is the load after repair?", ["91%", "103%", "88%", "80%"], 0, "7.0 − 0.6 + 1.8 − 0.9 = 7.3. 7.3 ÷ 8.0 = 91%. Without the repair it would be 103%.")),
 (3, E("Why should the old line stay until the new one has passed its factory test and shipped?", ["A delay costs far more once the old line is gone", "The supplier needs it to copy the old settings", "The law requires two lines during an installation", "It lets the team skip the site acceptance test"], 0, "With the old line gone, you lose its output as well as the new benefit.")),
 (3, E("At the start-up review, the test record of one guard switch is missing. The switch seems to work. What is the right decision?", ["No-go until it is tested again and recorded", "Go, because the switch works when you try it", "Go, if a supervisor stands beside the machine", "Go, and look for the record during the week"], 0, "Without a record it is not proven. The retest takes minutes.")),
 (4, E("A contract has CA$70,000 signed, CA$5,000 of approved changes, CA$8,000 still to buy and CA$30,000 paid. What is the forecast?", ["CA$83,000", "CA$75,000", "CA$113,000", "CA$45,000"], 0, "70,000 + 5,000 + 8,000. The amount paid is already inside the contract.")),
 (4, E("CA$60,000 of contingency is left. Open risks have an expected cost of CA$75,000. What should the project lead do?", ["Tell the sponsor now, with options", "Wait, because the risks may not happen", "Lower the chances to make the list fit", "Stop recording new risks for the moment"], 0, "The cover is 0.8. It does not even cover the average case.")),
 (4, E("Risks close, and much more contingency is left than the project can need. What is the best use?", ["Return part of it to the sponsor", "Spend it on useful extra features", "Keep it quiet until the project ends", "Share it out between the contractors"], 0, "Returning it frees money for other work and builds trust.")),
 (4, E("A contractor offers to move a control panel for free. What should you do first?", ["Check drawings, days and access, then sign", "Accept at once, because it costs nothing", "Refuse, because free work is not allowed", "Let the foreman decide, and note it later"], 0, "A price of zero does not mean that there is no effect.")),
 (4, E("A line was approved to save CA$0.20 on each of 1,000,000 packs. Only 900,000 could be sold, and it packed 850,000. How much of the gap is due to the line?", ["CA$10,000", "CA$30,000", "CA$20,000", "CA$50,000"], 0, "The line missed 50,000 of the packs it could have made: 50,000 × 0.20. The other CA$20,000 is the market.")),
 (4, E("Why keep a record of approved and real cost for each line of a finished project?", ["To base the next estimate on your own data", "To decide who should pay for the overruns", "To meet a legal duty for all equipment buyers", "To show suppliers what you can afford to pay"], 0, "Your own history shows where your estimates are usually wrong.")),
 (4, E("After handover, a warranty repair is refused because no proof of maintenance exists. Which step was missed?", ["Keeping records of the warranty tasks", "Repeating the factory acceptance test", "Paying the last milestone to the supplier", "Holding a second review at the money gate"], 0, "Many warranties depend on set tasks being done. Keep the proof from the first day.")),
 (4, E("Which handover question matters most to the maintenance team?", ["Which part would stop us longest, and do we have it?", "Which operator will run the line on the very first day?", "Which supplier quoted us the shortest delivery time?", "Which payment is still open in the supply contract?"], 0, "The critical spare part decides how long a breakdown lasts.")),
]
EXISTING_MODULE = [1]*7 + [2]*6 + [3]*5 + [4]*2
