"""Deep-dive sections, practice problems, capstone case and extra exam questions for business_strategy.py (Draft V4, Dec 2026).
All case numbers are invented and were recomputed in Python. DEEP[lesson] = (title, html); PRACTICE[lesson] = [(question, solution html), ...]."""
from _common import E

DEEP = {
2: ("Which costs really disappear?", r"""
<p>The lesson says that small restaurant deliveries lose CA$76,000 a year. So why not stop them tomorrow? Because the CA$310,000 of cost will not leave with the customers.</p>
<h4>Build the cost from activities</h4>
<p>Rosa asks what happens for each order and prices it. A truck stop costs CA$38. Picking costs CA$2 per order line.</p>
<table><thead><tr><th>Restaurants, per year</th><th>Small accounts</th><th>Large accounts</th></tr></thead><tbody>
<tr><td>Deliveries</td><td>5,000</td><td>5,000</td></tr>
<tr><td>Lines per order</td><td>12</td><td>28</td></tr>
<tr><td>Cost per delivery</td><td>38 + 24 = CA$62</td><td>38 + 56 = CA$94</td></tr>
<tr><td>Deliveries and picking</td><td>310,000</td><td>470,000</td></tr>
<tr><td>Visits, returns, credits</td><td>0</td><td>100,000</td></tr>
<tr><td><strong>Cost to serve</strong></td><td><strong>310,000</strong></td><td><strong>570,000</strong></td></tr>
</tbody></table>
<p>The total is the 880,000 in the lesson. A small order costs two thirds as much to deliver as a large one, but it brings far less margin.</p>
<h4>Then ask when each cost can stop</h4>
<table><thead><tr><th>Small accounts</th><th>CA$ a year</th><th>If the deliveries end</th></tr></thead><tbody>
<tr><td>Fuel and maintenance</td><td>30,000</td><td>Stops quickly</td></tr>
<tr><td>Overtime of drivers and pickers</td><td>70,000</td><td>Stops when the routes are redrawn</td></tr>
<tr><td>Regular paid hours</td><td>180,000</td><td>Stays, unless hours are cut or used for other work</td></tr>
<tr><td>Truck lease and insurance</td><td>30,000</td><td>Stays until the lease ends</td></tr>
</tbody></table>
<p>If Fernhollow drops these accounts, it loses the whole margin of 234,000 and quickly saves 100,000. Profit <strong>falls</strong> by CA$134,000. Dropping them helps only if more than 234,000 ÷ 310,000 = <strong>75%</strong> of the cost really goes away.</p>
<h4>Why the minimum order is better</h4>
<p>Anneke expects 2,400 larger orders of about CA$292 with 20 lines. Sales are CA$700,000, margin 182,000 and cost 2,400 × 78 = 187,000. The loss shrinks from 76,000 to about 5,000. That is the "about 70" in Lesson 9. But it needs a real saving of CA$123,000. Use the same test again. With about half of the stops gone, fuel falls by about 16,000. If all the overtime also ends, the fast saving is 86,000, and profit improves by only about CA$34,000. The rest of the 70,000 counts only if the free hours replace hours that Fernhollow would pay for anyway, such as new café deliveries. Kwame must show this in the plan.</p>
<h4>When the numbers mislead</h4>
<ul><li><strong>The truck passes anyway.</strong> A small stop between two large ones may cost CA$10, not CA$38. Look at the route, not only at the average.</li>
<li><strong>New accounts.</strong> A small customer in its first months may grow. Give it a date, not a label.</li>
<li><strong>Profitable accounts that look poor.</strong> If the margin is larger than <em>all</em> the cost to serve, dropping the account can only hurt, unless something better takes its place.</li></ul>
<h4>Source</h4>
<ul class="sources"><li>Kaplan, R. S. with Anderson, S. R. (2005), <a href="https://www.library.hbs.edu/working-knowledge/rethinking-activity-based-costing" rel="noopener">Rethinking Activity-Based Costing</a>, HBS Working Knowledge (cost rates per activity, and unused capacity)</li></ul>
"""),
3: ("How wrong could your market size be?", r"""
<p>Leila's CA$21.6 million is one number made from two guesses. Before it carries a plan, give it a range and check it from another side.</p>
<h4>Step 1: a low and a high case</h4>
<table><thead><tr><th></th><th>Low</th><th>Best guess</th><th>High</th></tr></thead><tbody>
<tr><td>Reachable cafés and bakeries</td><td>750</td><td>900</td><td>1,000</td></tr>
<tr><td>Yearly spend each (CA$)</td><td>18,000</td><td>24,000</td><td>28,000</td></tr>
<tr><td><strong>Market (CA$ million)</strong></td><td><strong>13.5</strong></td><td><strong>21.6</strong></td><td><strong>28.0</strong></td></tr>
<tr><td>Share needed for sales of 4.0 million</td><td>30%</td><td>19%</td><td>14%</td></tr>
</tbody></table>
<p>Both guesses are unlikely to be low together, so the ends are extreme. But the question is now clear: would the plan survive a share of 30%? If not, improve the weaker guess first.</p>
<h4>Step 2: watch the average</h4>
<p>Where does 24,000 come from? Leila saw one year of purchases at ten cafés, in thousands: 11, 13, 15, 17, 18, 20, 22, 28, 41 and 55. The average is 24. The middle value (the <strong>median</strong>) is only 19, and two cafés make up 40% of the total. Use the average to size the market. Use the median to imagine a normal customer. Ten cafés chosen by a salesperson are also not a fair sample, because salespeople know the bigger ones.</p>
<h4>Step 3: check it with your own customers</h4>
<p>Fernhollow sells to 250 cafés, and each buys CA$12,000 on average. Split the share in two:</p>
\[ \text{Share} = \frac{250}{900} \times \frac{12{,}000}{24{,}000} = 28\% \times 50\% = 14\% \]
<p>The first part is <strong>reach</strong>: how many of the customers you serve. The second is <strong>share of wallet</strong>: how much of their spending you get. The answer agrees with the lesson, and it also shows two roads to CA$1.0 million more:</p>
<ul><li><strong>More wallet:</strong> each present café buys CA$4,000 more. The share of wallet goes from 50% to 67%.</li>
<li><strong>More reach:</strong> about 84 new cafés at today's average of 12,000. Only if each new café moves <em>all</em> its spending are 42 enough. Do not plan on 42: your present cafés give you half of their spending, not all of it.</li></ul>
<p>These roads need different work. Small packs may help the first one most, because present cafés already trust the delivery. So count both in the trial: new cafés, and old cafés that buy more. Also write down who stops buying full cases.</p>
<h4>Common errors</h4>
<ul><li>Counting customers you cannot win, such as cafés in a chain with central buying.</li>
<li>Counting products you do not sell.</li>
<li>Checking a guess with a second guess from the same person.</li>
<li>Forgetting that a national rival's sales are part of the market, but not easy to take.</li></ul>
"""),
5: ("Test the score, then test the competitor", r"""
<p>In the lesson, fixing small packs lifts Fernhollow to 3.5, ahead of 3.3 and 3.2. Is that lead real? Change one thing at a time and see.</p>
<h4>A sensitivity test in five minutes</h4>
<table><thead><tr><th>What if...</th><th>Fernhollow</th><th>National</th><th>Local rival</th></tr></thead><tbody>
<tr><td>Small packs are fixed (the lesson)</td><td><strong>3.5</strong></td><td>3.3</td><td>3.2</td></tr>
<tr><td>Price matters 5, not 4</td><td><strong>3.43</strong></td><td>3.38</td><td>3.24</td></tr>
<tr><td>Online ordering matters 5, not 3</td><td>3.36</td><td><strong>3.45</strong></td><td>3.18</td></tr>
<tr><td>The national firm copies small packs (2 to 4)</td><td>3.5</td><td><strong>3.7</strong></td><td>3.2</td></tr>
<tr><td>The local rival copies the advice (3 to 4)</td><td><strong>3.5</strong></td><td>3.3</td><td>3.4</td></tr>
</tbody></table>
<p>The lead disappears in two of four tests. So a gap of 0.2 is close to a tie, and small packs alone are not an advantage. They open the door. Advice, where Fernhollow scores 5 against 2 and 3, is what a rival cannot copy quickly. The two belong in one offer.</p>
<h4>Will they answer?</h4>
<p>Ask three questions about each rival. Will they notice? Will they care? What is the easiest answer for <em>them</em>, with their assets and habits?</p>
<table><thead><tr><th>Possible answer by the national firm</th><th>Likely?</th><th>What Fernhollow does</th></tr></thead><tbody>
<tr><td>Nothing in year 1. Cafés here are a tiny part of its sales</td><td>Most likely</td><td>Use the time to win the best accounts</td></tr>
<tr><td>Cuts café prices by 5%. Fast and easy</td><td>Possible</td><td>Does the arithmetic below first</td></tr>
<tr><td>Packs small sizes. Needs space, staff and new codes</td><td>Later, if we grow</td><td>Ties small packs to advice and recipes</td></tr>
</tbody></table>
<h4>Should Fernhollow match a 5% price cut?</h4>
<p>Matching on CA$3.0 million of café sales costs CA$150,000 a year, for sure. Holding the price costs margin only on the sales it loses. At a 32% margin, 150,000 ÷ 0.32 = about CA$469,000 of lost sales, or 16% of the café business. If Leila expects to lose less than 16%, holding the price is better. (This ignores the delivery cost saved on lost sales, so the real limit is a little higher.)</p>
<h4>Before you trust a matrix</h4>
<ul><li>Your own team gives your own company kind scores. Ask ten customers to score all three names.</li>
<li>A "must" is not a factor. Food safety is not worth 4 points. Without it, you are out.</li>
<li>Do not change the weights after you have seen the winner.</li></ul>
<h4>Source</h4>
<ul class="sources"><li>McKinsey &amp; Company (2023), <a href="https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/how-to-predict-your-competitors-next-move" rel="noopener">How to predict your competitor's next move</a> (interview with John Horn)</li></ul>
"""),
6: ("Make the options real, and give \"as today\" a number", r"""
<p>A weak option list has one favourite and three that nobody would defend. Test each line: could one person in the room argue for it honestly? If not, it is decoration.</p>
<h4>Give "continue as today" a number</h4>
<p>Suppose the national firms take 5% of Fernhollow's sales in a year:</p>
<ul><li>Lost margin: CA$800,000 × 25.75% = CA$206,000.</li>
<li>Saved cost to serve: 5% of 2,320,000 is 116,000. Perhaps half of it really stops: CA$58,000.</li>
<li>Operating profit: 480,000 − 206,000 + 58,000 = <strong>CA$332,000</strong>.</li></ul>
<p>Now the comparison is fair. The question is no longer "Is the café program risky?" but "Is it riskier than a slow loss of CA$148,000 a year?" One warning: do not add the full 148,000 to the café program as a benefit. The program protects only the sales that would really have left <em>and</em> now stay.</p>
<h4>Look for a smaller version</h4>
<p>A big bet often has a smaller cousin. Kwame proposes "Calgary light": no branch, but 15 large bakeries served from a rented corner of another company's warehouse. It needs CA$120,000 and brings about CA$35,000 a year for five years. At 12%, the NPV is about CA$6,000. It is hardly worth more than zero, and it still uses Leila's time. But it is an honest option, and it shows what a first step would cost. The team keeps it in the file for the October 2028 review.</p>
<h4>Stopping is worth more than the money</h4>
<p>The minimum order cuts deliveries from 5,000 to 2,400 a year. That frees 50 truck stops a week. The café program needs new stops, perhaps 40 a week if present cafés bring about half of the growth. So the "small" stop option makes room for much of the big bet. Check how your options fit together:</p>
<table><thead><tr><th>Pair</th><th>Relation</th><th>What it means</th></tr></thead><tbody>
<tr><td>Café program and Calgary</td><td>Exclude each other</td><td>Together CA$1.06 million and the same four managers. Choose</td></tr>
<tr><td>Minimum order and café program</td><td>One helps the other</td><td>Do the minimum order first</td></tr>
<tr><td>Ten grocers and minimum order</td><td>Independent in money</td><td>Judge each one alone, but both need Leila's hours (Lesson 12)</td></tr>
</tbody></table>
<h4>Where the value and effort scores fail</h4>
<ul><li>A 4 is not twice a 2. The scores sort ideas. They cannot be added or used as money.</li>
<li>The person who loves an idea scores its effort too low. Let somebody else score the effort.</li>
<li>Legal duties do not belong in the matrix. A safety repair with "low value" must still be done.</li>
<li>Many quick wins together are a big bet for the person who must do them all.</li></ul>
<p>The toolkit allows at most three priorities, so this step is also about saying no. For each option you drop, write one line: "not now, because...", with a date to look again.</p>
"""),
7: ("Uneven years, money that comes back, and project size", r"""
<p>Real options do not bring the same cash every year. The factor \(F\) works only for equal amounts. For anything else, go year by year.</p>
<h4>The café program, one year at a time</h4>
<p>Year 1 is slow (CA$105,000). At the end of year 5, Fernhollow could sell the stock and collect the unpaid invoices, so the CA$90,000 of <strong>working capital</strong> comes back. Each year's cash is multiplied by a discount factor, \(1 \div 1.12^{\text{year}}\):</p>
<table><thead><tr><th>Year</th><th>Cash (CA$)</th><th>Factor</th><th>Value today (CA$)</th></tr></thead><tbody>
<tr><td>1</td><td>105,000</td><td>0.893</td><td>93,750</td></tr>
<tr><td>2</td><td>160,000</td><td>0.797</td><td>127,551</td></tr>
<tr><td>3</td><td>160,000</td><td>0.712</td><td>113,885</td></tr>
<tr><td>4</td><td>160,000</td><td>0.636</td><td>101,683</td></tr>
<tr><td>5</td><td>160,000 + 90,000</td><td>0.567</td><td>141,857</td></tr>
<tr><td><strong>Total</strong></td><td></td><td></td><td><strong>578,725</strong></td></tr>
</tbody></table>
<p>NPV = 578,725 − 400,000 = <strong>CA$178,725</strong>. The slow start costs about 49,000 and the returned money adds about 51,000, so the result is close to the simple one. That is luck, not a rule.</p>
<h4>The same method for Calgary</h4>
<p>A new branch starts slowly: 100,000, then 200,000, then 275,000 a year. Suppose that CA$150,000 of its investment is working capital and comes back. NPV falls from 331,313 to <strong>CA$200,388</strong>. If both plans work, Calgary was ahead by about CA$155,000. Now it is ahead by only about CA$22,000. (Lesson 8 adds the chance of success, and the café program moves ahead. The gaps there look similar by accident.) And per dollar invested:</p>
<ul><li>Café program: 178,725 ÷ 400,000 = <strong>0.45</strong></li>
<li>Calgary: 200,388 ÷ 660,000 = <strong>0.30</strong></li></ul>
<p>The ratio now favours the smaller project. Use it when money is limited, but choose the <em>set</em> of projects with the highest total NPV that you can pay for and staff.</p>
<h4>The question that changes everything</h4>
<p>"Is the extra really extra?" Suppose CA$100,000 of the small-pack sales come from cafés that stop buying full cases from Fernhollow. At a 32% margin, CA$32,000 a year is not new. Over five years this is worth 32,000 × 3.6048 = CA$115,000, and NPV drops from 178,725 to about <strong>CA$63,000</strong>. Few questions about the model matter more. This effect is called <strong>cannibalization</strong>. The trial in Lesson 8 records it.</p>
<h4>What does not belong in the cash</h4>
<ul><li><strong>Depreciation.</strong> The room is already counted as investment.</li>
<li><strong>Loan payments and interest.</strong> The discount rate covers the cost of money.</li>
<li><strong>Money already spent</strong>, such as last year's market study.</li>
<li><strong>Overhead you pay anyway.</strong> But include any new supervisor.</li></ul>
<p>Treat inflation in one way only: cash in today's prices with a rate that leaves inflation out, or both with inflation in.</p>
<h4>Source</h4>
<ul class="sources"><li>Damodaran, A., <a href="https://pages.stern.nyu.edu/~adamodar/pdfiles/acf4E/presentations/invretB.pdf" rel="noopener">Applied Corporate Finance, lecture slides on measuring investment returns</a> (NYU Stern; working capital that comes back, sales taken from yourself, NPV per dollar)</li></ul>
"""),
8: ("Three outcomes, and what a test is worth", r"""
<p>"Works or fails" is too simple. Give each option three outcomes, and keep the lesson's judgement: an 85% chance that the café program reaches its plan or better, and 60% for Calgary.</p>
<table><thead><tr><th>Outcome</th><th>Café: chance</th><th>Café: NPV (CA$)</th><th>Calgary: chance</th><th>Calgary: NPV (CA$)</th></tr></thead><tbody>
<tr><td>High</td><td>25%</td><td>320,955</td><td>20%</td><td>565,624</td></tr>
<tr><td>Plan</td><td>60%</td><td>176,764</td><td>40%</td><td>331,313</td></tr>
<tr><td>Low</td><td>15%</td><td>−39,522</td><td>40%</td><td>−191,379</td></tr>
<tr><td><strong>Weighted</strong></td><td></td><td><strong>180,369</strong></td><td></td><td><strong>169,099</strong></td></tr>
</tbody></table>
<p>The café program leads by about CA$11,000. The main lesson gave about 22,000, because it had no high case. Here is which number to use:</p>
<table><thead><tr><th>Question</th><th>Use</th><th>Café program ahead by (CA$)</th></tr></thead><tbody>
<tr><td>How sure must we be, if failure means losing everything?</td><td>Strict test (main lesson)</td><td>155,461</td></tr>
<tr><td>Which option is better, if failure is only a weak result?</td><td>Plan and low case (main lesson)</td><td>22,085</td></tr>
<tr><td>Same question, when you can also describe a good case</td><td>Three outcomes (this section)</td><td>about 11,000</td></tr>
</tbody></table>
<p>For a final decision, use three outcomes with the year-by-year cash from Lesson 7. If every Calgary case starts slowly and its stock money comes back, its average falls to about CA$74,000. The café program stays at about CA$182,000. So a gap of 11,000 between simple estimates is close to a tie. Improve the estimates before you trust the average.</p>
<p>Look at the bad end: 15% chance of losing about 40,000, against 40% chance of losing about 191,000. The second loss is 40% of a year's operating profit. Ask the question that averages hide: "Can we survive the low case, and is it likely?"</p>
<h4>What is a test worth?</h4>
<p>The low case is not even the worst. The plan needs a price about 10% higher. If cafés refuse it, about CA$90,000 a year is missing, and cash falls to CA$70,000. NPV would be 70,000 × 3.6048 − 400,000 = <strong>−CA$147,666</strong>.</p>
<p>Now look only at this one danger. Suppose its chance is 15%. (This is a separate, simpler question. Do not add it to the table above.) A perfect test would let you stop in time and avoid the loss. On average it saves:</p>
\[ 0.15 \times 147{,}666 = \text{CA\$}22{,}150 \]
<p>The trial costs CA$15,000, so it is worth doing, but not by a wide margin. That leaves about CA$7,000. We count the 15,000 as an extra cost, to be careful. In Fernhollow's plan it is part of the launch money. If the trial finds the problem only 8 times in 10, the value is 17,720. That is still more than its cost. Below a chance of about 10% (15,000 ÷ 147,666), a perfect test would cost more than it saves.</p>
<p>This gives you a simple rule. <strong>A test has value only if it can change your decision.</strong> Before you pay for one, complete two sentences: "If we see..., we go on. If we see..., we stop." If you would go on in both cases, keep the money.</p>
<h4>The other mistake: stopping a good project</h4>
<p>A trial can also fail for the wrong reason, such as bad weather or a weak sample. If a good program is stopped by mistake 1 time in 10, the average loss is 0.10 × 0.85 × 176,764 = about CA$15,000. With both weaknesses together, the trial would lose money: 17,720 − 15,025 − 15,000 = about −CA$12,000. So the quality of the test matters more than its price. This is why Fernhollow's gate has a middle zone: 8 to 11 cafés means "extend", not "stop".</p>
<h4>Be careful with chances</h4>
<ul><li>Ask three people separately and write down their reasons. Then compare.</li>
<li>If the chances do not add to 100%, the table is wrong.</li>
<li>One cause, such as a recession, can make several of your options fail together.</li></ul>
<h4>Source</h4>
<ul class="sources"><li>Wikipedia, <a href="https://en.wikipedia.org/wiki/Expected_value_of_perfect_information" rel="noopener">Expected value of perfect information</a> (what a perfect test is worth)</li>
<li>Kirkwood, C. W. (2002), <a href="https://course.ccs.neu.edu/is2000f10/readings/DecisionTreePrimer-3.pdf" rel="noopener">Decision Tree Primer, chapter 3: The Value of Information</a> (perfect and imperfect information)</li></ul>
"""),
10: ("Measures that lie, and targets that are fair", r"""
<h4>One name, two measures</h4>
<p>"94% on time and in full" sounds clear. But 94% of what? Suppose an order has 20 lines, and each line is right 99% of the time. If errors are independent, the whole order is right only 0.99<sup>20</sup> = <strong>82%</strong> of the time. A team can report 99% (lines) or 82% (orders) for the same week. Write a definition before you set a target:</p>
<table><thead><tr><th>Definition card</th><th>Fernhollow's text</th></tr></thead><tbody>
<tr><td>Measure</td><td>Orders on time and in full</td></tr>
<tr><td>Counted as good</td><td>Every line correct, inside the booked time window</td></tr>
<tr><td>Not counted</td><td>Nothing. A late order caused by weather is still late</td></tr>
<tr><td>Source and owner</td><td>Delivery records; Kwame</td></tr>
<tr><td>Paired with</td><td>Overtime hours, so that service is not bought with overtime</td></tr>
</tbody></table>
<h4>Is it news, or noise?</h4>
<p>Fernhollow ships about 400 orders a week. Even if nothing changes, the result moves up and down. A rough range for 95% of weeks, with \(p\) as the usual result and \(n\) orders, is:</p>
\[ \pm\, 2 \sqrt{\frac{p\,(1-p)}{n}} = \pm\, 2 \sqrt{\frac{0.94 \times 0.06}{400}} = \pm\, 2.4\ \text{points} \]
<p>So 92% in one week proves nothing. For a month of 1,700 orders the range is about 1.2 points, and 92% would be a real signal. One broken truck spoils many orders at once, so true swings are larger than this formula says. Use the month for decisions and the week for questions.</p>
<h4>A yearly target is not a straight line</h4>
<p>The café target for 2027 is CA$3.375 million. Half of that is 1.69 million. A manager who compares June with this number sees red. But small packs start on 1 July. The fair plan is 1.5 million by June and 1.875 million after. Put the plan month by month next to the target, before the year starts.</p>
<h4>Four ways a good measure goes bad</h4>
<table><thead><tr><th>Measure alone</th><th>What people may do</th><th>Add this</th></tr></thead><tbody>
<tr><td>Fewer orders under CA$250</td><td>Push customers away</td><td>Restaurants still buying after 90 days</td></tr>
<tr><td>Number of new grocers</td><td>Sign tiny shops</td><td>Average sales per new grocer</td></tr>
<tr><td>Recipe notes written</td><td>Write 40 weak notes</td><td>Notes used by a salesperson this month</td></tr>
<tr><td>Café sales</td><td>Give discounts</td><td>Average price per kilogram</td></tr>
</tbody></table>
<p>The right column does not need its own target. Looking at both numbers together is enough. Keep the page at six measures, and let the owner of each measure keep its partner number ready for the meeting.</p>
"""),
11: ("The cash plan, month by month", r"""
<p>The final plan in the lesson ends with CA$400,000 in June and CA$625,000 in December. This is how Rosa gets there (thousands of CA$). Stock and credit for new grocers are included: 25 by June and 40 by December. 60 of the dividend is paid in December, not in June:</p>
<table><thead><tr><th>Month</th><th>From operations</th><th>Room, stock, invoices</th><th>Loan</th><th>Tax, dividends, trucks</th><th>Cash at the end</th></tr></thead><tbody>
<tr><td>January</td><td>44</td><td>0</td><td>0</td><td>−20</td><td>624</td></tr>
<tr><td>February</td><td>46</td><td>−5</td><td>0</td><td>−20</td><td>645</td></tr>
<tr><td>March</td><td>46</td><td>−5</td><td>0</td><td>−140</td><td>546</td></tr>
<tr><td>April</td><td>43</td><td>−55</td><td>0</td><td>−30</td><td>504</td></tr>
<tr><td>May</td><td>44</td><td>−85</td><td>0</td><td>−50</td><td>413</td></tr>
<tr><td>June</td><td>44</td><td>−215</td><td>+200</td><td>−41</td><td><strong>400</strong></td></tr>
<tr><td>July to December</td><td>411</td><td>−15</td><td>−27</td><td>−144</td><td><strong>625</strong></td></tr>
</tbody></table>
<p>"From operations" is profit plus depreciation. The figures are rounded and each month is treated as normal. The company's minimum is 350, so June has a cushion of 50.</p>
<h4>What moves the low point?</h4>
<table><thead><tr><th>Change</th><th>Lowest month</th></tr></thead><tbody>
<tr><td>The room costs 10% more (25)</td><td>375 in June: still above the minimum</td></tr>
<tr><td>The loan arrives one month late</td><td>200 in June</td></tr>
<tr><td>All customers pay 3 days later</td><td>about 268 in June</td></tr>
<tr><td>The 60 of dividend stays in June</td><td>340 in June: below the minimum</td></tr>
<tr><td>The 60 of dividend moves only to July</td><td>382, now in July</td></tr>
</tbody></table>
<p>The third line surprises people. Yearly sales of 16.0 million are about CA$44,000 a day. Three days are worth CA$132,000, more than half of the bank loan. Nobody decides this in a meeting. It happens quietly. So put "average days until customers pay" beside the cash number.</p>
<p>The last two lines show why Anneke waits until December. Moving a dividend costs nothing. It is a decision of the owner, and it buys more safety than most cost cuts. But a move of only one month also moves the low point to July, with 32 above the minimum. So always look again at the whole year after a change.</p>
<h4>What the table leaves out</h4>
<ul><li><strong>The season.</strong> If December stock is bought in October, October may be the dangerous month.</li>
<li><strong>Days inside a month.</strong> Payroll on the 15th and customers who pay on the 30th can create a gap that a monthly table hides. Use a 13-week forecast for the tight months.</li>
<li><strong>GST and payroll deductions.</strong> Part of the money in your account is not yours.</li>
<li><strong>A credit line is not cash.</strong> Ask your bank which conditions apply, and when it could reduce the limit.</li></ul>
<h4>Which lever first?</h4>
<p>Start with what you control and what is free: timing of dividends, truck purchases and deposits. Then collect faster and agree on stage payments with the builder. Borrow last, but arrange it first. A loan is easiest to get before you need it.</p>
"""),
12: ("Four people, one quarter", r"""
<p>Kwame's hours now fit. Does the whole team fit? Rosa makes the same table for everybody, for April to June. Leila takes one week of holiday, so she has 12 weeks.</p>
<table><thead><tr><th>Person</th><th>Hours available</th><th>Hours needed</th><th>Load</th></tr></thead><tbody>
<tr><td>Kwame: room 90, routes 20</td><td>130</td><td>110</td><td>85%</td></tr>
<tr><td>Anneke: grocers 60, reviews 20</td><td>8 × 13 = 104</td><td>80</td><td>77%</td></tr>
<tr><td>Leila: restaurants 50, café launch 40, grocers 25</td><td>8 × 12 = 96</td><td>115</td><td><strong>120%</strong></td></tr>
<tr><td>Rosa: loan and room costs 30, forecasts 20</td><td>5 × 13 = 65</td><td>50</td><td>77%</td></tr>
<tr><td><strong>Total</strong></td><td><strong>395</strong></td><td><strong>355</strong></td><td><strong>90%</strong></td></tr>
</tbody></table>
<h4>The total lies</h4>
<p>90% looks fine. But Rosa's free hours cannot sell to cafés. Leila is 19 hours over, and her work touches all three priorities. When she is late, everything is late. Always look for the <strong>highest</strong> load, not the average.</p>
<p>The fix: the order desk lead makes 20 hours of calls to restaurants, and 15 hours of launch work move to July. Leila now needs 80 hours, or 83%. As a rule of thumb, this team plans to at most about 85%, because illness, customers and surprises take the rest.</p>
<h4>A quarter can hide a month</h4>
<p>Kwame's 110 hours are not spread evenly. He has about 43 hours a month:</p>
<ul><li>April: 15 for the room and 20 to correct the new routes after their start on 1 April = 35, or 81%.</li>
<li>May: 30 for the room, or 69%.</li>
<li>June: 45 for the room, or <strong>104%</strong>.</li></ul>
<p>June is also the month of the inspection and the lowest cash. Moving 7 hours of June work, such as labels and training sheets, into May brings June to 88% and May to 85%. It is still tight, but possible.</p>
<h4>The person nobody listed</h4>
<p>The scorecard asks for 40 recipe notes. At three hours each, that is <strong>120 hours</strong> from two former bakers who also serve customers. No capacity table shows it. Read every goal and every measure once with the question, "Whose hands do this?" You will usually find a missing name.</p>
<h4>Judging hard cases</h4>
<table><thead><tr><th>Situation</th><th>Better answer</th></tr></thead><tbody>
<tr><td>"I will do it in the evenings"</td><td>Fine for one week. Not a plan for a quarter</td></tr>
<tr><td>One expert is needed in every project</td><td>Put the projects in a sequence around that person, or teach a second person</td></tr>
<tr><td>A new employee will help from May</td><td>Count few hours at first, and subtract the time of the trainer</td></tr>
<tr><td>Everybody is at 60%</td><td>Check the estimates. Perhaps daily work was forgotten</td></tr>
</tbody></table>
<p>Estimates of hours are often too low. After each quarter, compare planned and real hours. If work took 30% longer than planned, add 30% next time, and do fewer things.</p>
"""),
13: ("Read a variance like a detective", r"""
<p>It is October 2027. Small packs brought CA$110,000 in the third quarter instead of CA$150,000. Leila says: "We are 27% behind, so we need more visits." Is she right?</p>
<h4>Split the gap into volume and price</h4>
<table><thead><tr><th></th><th>Plan</th><th>Actual</th></tr></thead><tbody>
<tr><td>Kilograms sold</td><td>12,500</td><td>10,000</td></tr>
<tr><td>Average price per kg (CA$)</td><td>12.00</td><td>11.00</td></tr>
<tr><td>Sales (CA$)</td><td>150,000</td><td>110,000</td></tr>
<tr><td>Cost of goods per kg (CA$)</td><td>7.68</td><td>7.68</td></tr>
<tr><td>Gross margin (CA$)</td><td>54,000</td><td>33,200</td></tr>
</tbody></table>
<ul><li><strong>Volume:</strong> 2,500 kg fewer. At the planned price, sales are 30,000 lower. At the planned margin of 4.32 a kilogram, margin is 10,800 lower.</li>
<li><strong>Price:</strong> CA$1 less on 10,000 kg. Sales are 10,000 lower, and margin is also 10,000 lower.</li></ul>
<p>In sales, volume explains 75% of the gap. In <strong>margin</strong>, price explains almost half of it. A discount falls straight to the bottom line. So always do this split in margin, not only in sales.</p>
<h4>Now use the three questions</h4>
<ol><li><strong>Did we do the work?</strong> Planned visits: 60. Done: 62. Yes. More visits are not the answer.</li>
<li><strong>Was an assumption wrong?</strong> Of 30 small-pack cafés, 12 got a discount, nearly all from one salesperson. Eighteen pay the full price and keep ordering. The assumption holds where it was respected.</li>
<li><strong>Did the world change?</strong> No new rival and no new tariff.</li></ol>
<p>The conclusion is narrow: the price was given away without a reason. Three decisions leave the meeting. No discount on small packs without Leila's approval, from today. Agree with each of the 12 cafés on a date when the full price starts. Look at volume again in November, when prices are clean.</p>
<h4>A green number can hide a problem</h4>
<p>The grocer line is green: seven signed, as planned. But their orders run at CA$60,000 a year on average, and the plan needs CA$100,000 each. At this size, CA$1.0 million would need 17 grocers, not ten. The measure is on target and the assumption behind it is not. For each green line ask, "Would we still reach the goal if this continues?"</p>
<h4>Run the meeting so that this can happen</h4>
<table><thead><tr><th>Weak meeting</th><th>Strong meeting</th></tr></thead><tbody>
<tr><td>Each manager explains every number</td><td>Only numbers outside the trigger, plus one green line to challenge</td></tr>
<tr><td>"Sales will improve"</td><td>What we saw, why, what we decide, who, by when</td></tr>
<tr><td>Bad news brings blame</td><td>Bad news early gets thanks. Late news gets the hard questions</td></tr>
</tbody></table>
<p>Blame has a price: next quarter, people hide the problem until it is too large to hide.</p>
"""),
15: ("Two shocks at once, and a list sorted by speed", r"""
<p>The lesson takes one shock at a time. Real trouble likes company. What if the tariff arrives <em>and</em> the chain leaves?</p>
<h4>Do not just add the two</h4>
<p>Adding gives 120,000 + 400,000 at best. But suppose the chain buys CA$600,000 of the CA$3.0 million of US goods. When it leaves, Fernhollow buys less there, so the tariff hits only CA$2.4 million:</p>
<table><thead><tr><th>Operating profit, full year (CA$)</th><th>All service cost removed</th><th>None removed</th></tr></thead><tbody>
<tr><td>Budget</td><td>542,000</td><td>542,000</td></tr>
<tr><td>Chain leaves</td><td>−400,000</td><td>−720,000</td></tr>
<tr><td>Tariff: 2.4 million × 10% × 40% not passed on</td><td>−96,000</td><td>−96,000</td></tr>
<tr><td><strong>Result</strong></td><td><strong>46,000</strong></td><td><strong>−274,000</strong></td></tr>
</tbody></table>
<p>Shocks can also make each other worse. A weaker company may pass on only 40% of the cost increase, not 60%. Then the tariff costs 144,000, and the best case is −2,000. Ask for each pair: does one shock shrink the other, or feed it?</p>
<h4>Cash tells a false story first</h4>
<p>When the chain leaves, it still pays its last invoices. If it pays after 45 days, that is about CA$493,000 coming in while no new goods are bought for it. The bank account looks <em>better</em> for some weeks. Then the missing margin of CA$60,000 a month begins to show. Do not let the good balance delay the first actions.</p>
<h4>Sort the actions by speed</h4>
<table><thead><tr><th>Action</th><th>Saves per year (CA$)</th><th>Starts after</th><th>First-year saving (CA$)</th></tr></thead><tbody>
<tr><td>Stop overtime and temporary drivers</td><td>90,000</td><td>2 weeks</td><td>86,000</td></tr>
<tr><td>Combine routes</td><td>110,000</td><td>2 months</td><td>92,000</td></tr>
<tr><td>Change the warehouse shift</td><td>70,000</td><td>3 months</td><td>52,500</td></tr>
<tr><td>Return a leased truck</td><td>50,000</td><td>5 months</td><td>29,000</td></tr>
<tr><td><strong>Total</strong></td><td><strong>320,000</strong></td><td></td><td><strong>about 260,000</strong></td></tr>
</tbody></table>
<p>So the first year after the chain leaves, without a tariff, ends at about 542,000 − 720,000 + 260,000 = <strong>CA$82,000</strong>. That is between the lesson's two extremes. Each month of waiting costs about 320,000 ÷ 12 = CA$27,000. Three months of "let us see" take almost everything that is left.</p>
<h4>Reversible first</h4>
<p>On a rumour, do what you can undo: pause hiring, hold spending, call the customer. On a written notice, start the list. Leave the steps that are hard to undo, such as ending leases or jobs, until the facts are clear and you have legal advice.</p>
<h4>What experienced managers check</h4>
<ul><li>Which loan conditions break first, and what the bank wants to hear early.</li>
<li>Who tells the staff, on which day, before the rumour does.</li>
<li>Which spending for the future must <em>not</em> be cut. If the café program dies in month one, the hole stays forever.</li></ul>
"""),
}

PRACTICE = {
2: [
 ("A group brings a gross margin of CA$90,000 and costs CA$120,000 to serve. If you drop it, CA$70,000 of the cost stops within a year. What happens to profit? What share of the cost must stop before dropping it helps?",
  "<p>You lose 90,000 and save 70,000: profit falls by <strong>CA$20,000</strong>. The break-even is 90,000 ÷ 120,000 = <strong>75%</strong>. Only 58% stops here. Fix the account first, or find work for the free hours.</p>"),
 ("A stop costs CA$40, picking costs CA$1.50 a line, and the gross margin is 25%. An order has 10 lines and is worth CA$200. Does it pay for its delivery? What order size would?",
  "<p>Cost: 40 + 15 = CA$55. Margin: CA$50. It loses <strong>CA$5</strong>. The break-even for this order is 55 ÷ 0.25 = <strong>CA$220</strong>. A larger order may also have more lines, so set the minimum a little higher, perhaps CA$250.</p>"),
 ("A manager says: \"This customer has a customer contribution of zero, so it costs us nothing to lose it.\" What is wrong?",
  "<p>Zero means that margin equals cost to serve. If the customer leaves, the margin goes at once, but only part of the cost does. Profit falls by the cost that stays. Before you decide, list which costs stop, and when. If the customer pays late, also count the cash you would get back.</p>"),
],
3: [
 ("There are 300 to 450 reachable dental clinics, and each spends CA$8,000 to CA$12,000 a year on your service. Your best guess is 400 and CA$10,000. You sell CA$600,000 today. Give the market range and your share at each point.",
  "<p>Low: 300 × 8,000 = CA$2.4 million, share <strong>25%</strong>. Best guess: CA$4.0 million, share <strong>15%</strong>. High: CA$5.4 million, share <strong>11%</strong>. If your plan needs CA$1.2 million of sales, the low case means half of the market. Check the number of clinics first, because it is easy to count.</p>"),
 ("You serve 60 of these 400 clinics, and they buy CA$10,000 each. What are your reach and your share of wallet? Where should you look for growth?",
  "<p>Reach: 60 ÷ 400 = <strong>15%</strong>. Share of wallet: 10,000 ÷ 10,000 = <strong>100%</strong>. Present customers already buy everything from you, so growth must come from <strong>new clinics</strong> or from a new service. A plan called \"sell more to existing customers\" would fail here.</p>"),
],
5: [
 ("Three factors have importance 5, 3 and 2. You score 4, 2 and 5. A rival scores 3, 5 and 3. Calculate both weighted scores. Then raise the importance of the second factor to 5. What do you learn?",
  "<p>You: (20 + 6 + 10) ÷ 10 = <strong>3.6</strong>. Rival: (15 + 15 + 6) ÷ 10 = <strong>3.6</strong>. A tie. With importance 5: you 40 ÷ 12 = <strong>3.33</strong>, the rival 46 ÷ 12 = <strong>3.83</strong>. The second factor decides everything. Ask customers how important it really is before you argue about scores.</p>"),
 ("A rival cuts its price by 4%. Matching it would affect CA$2.0 million of your sales. Your gross margin is 25%. How much in sales could you lose before holding your price becomes the worse choice?",
  "<p>Matching costs 2,000,000 × 4% = CA$80,000. 80,000 ÷ 0.25 = <strong>CA$320,000</strong>, or 16% of these sales. If you expect to lose less, hold the price. The estimate ignores the service cost you would save on lost sales, so the true limit is a bit higher.</p>"),
 ("Your company leads on \"friendly staff\". Rewrite this advantage so that it can be checked with VRIO.",
  "<p>For example: \"A named technician answers 90% of calls within ten minutes, and the two largest rivals use a call centre.\" Now you can ask for evidence. Is it valuable (do customers mention it)? Rare (two rivals do not have it)? Hard to imitate (how long would they need)? Organized (what happens when the technician is on holiday)?</p>"),
],
6: [
 ("A company has CA$10.0 million of sales, a 30% gross margin and CA$1.8 million of cost to serve. Operating profit is CA$300,000. Without action it expects to lose 4% of sales, and only half of the matching cost to serve would stop. What does \"continue as today\" bring?",
  "<p>Lost margin: 400,000 × 30% = 120,000. Matching cost: 1,800,000 × 4% = 72,000, half of it is 36,000. Profit: 300,000 − 120,000 + 36,000 = <strong>CA$216,000</strong>. Compare every option with 216,000, not with 300,000.</p>"),
 ("Improve this option list: (1) open a second shop, (2) do nothing, (3) close the company. What is missing?",
  "<p>Two of the three are there only to make the first look good. Add real alternatives: a <strong>smaller version</strong> (a weekend stand or a shared space for six months), a <strong>core</strong> option (more sales per visit in the present shop) and a <strong>stop</strong> option (drop the product group that uses most time and earns least). Give \"do nothing\" a number.</p>"),
],
7: [
 ("An option costs CA$200,000 and brings 50,000, 80,000 and 120,000 in years 1 to 3. At 10%, the factors are 0.909, 0.826 and 0.751. What is the NPV? What if CA$30,000 of the investment was stock that you can sell at the end?",
  "<p>45,455 + 66,116 + 90,158 = 201,728. NPV = <strong>about CA$1,700</strong>, almost exactly the required return. The stock adds 30,000 × 0.751 = 22,539, so NPV becomes <strong>about CA$24,300</strong>. (Results use unrounded factors.) Leaving out the stock could have killed a fair option.</p>"),
 ("You have CA$500,000 to invest. Project X needs 500,000 and has an NPV of 120,000. Project Y needs 300,000 (NPV 90,000) and Z needs 200,000 (NPV 50,000). What do you choose?",
  "<p>X earns 0.24 per dollar, Y 0.30 and Z 0.25. Y and Z together use the same 500,000 and bring <strong>CA$140,000</strong>, more than X. So choose <strong>Y and Z</strong>, if you have the people for two projects. If you do not, X is the better single choice.</p>"),
 ("A bakery adds a premium line with a yearly margin of CA$80,000. A quarter of this margin comes from customers who used to buy the normal line, which gave the bakery CA$14,000 a year. The room lease of CA$10,000 a year is paid anyway. The accountant wants to subtract it. What is the extra yearly cash?",
  "<p>80,000 − 14,000 = <strong>CA$66,000</strong>, before any other new running costs. Subtract the margin you lose, because it is a real effect of the decision. Do not subtract the lease, because it does not change. The quarter in the question is not needed: what counts is the old margin that disappears.</p>"),
],
8: [
 ("An option has a 30% chance of an NPV of CA$200,000, a 50% chance of 60,000 and a 20% chance of −150,000. What is the weighted NPV? What else do you tell the owner?",
  "<p>60,000 + 30,000 − 30,000 = <strong>CA$60,000</strong>. Also say: \"There is one chance in five that we lose 150,000 in today's money.\" Compare that with yearly profit and with the cash you hold. An option with a good average can still be too big for you.</p>"),
 ("A trial costs CA$12,000. It would show for certain whether a project fails. The chance of failure is 25% and the loss would be CA$80,000. Is the trial worth it? What if you are 90% sure of success?",
  "<p>Value: 0.25 × 80,000 = 20,000. That is more than 12,000, so <strong>yes</strong>. With only a 10% chance of failure, the value is 8,000: <strong>no</strong>, unless you also learn something else that you need. The less you know, the more a test is worth.</p>"),
 ("The team says: \"Whatever the trial shows, we will open in June, because the lease is signed.\" What is the value of the trial?",
  "<p>Close to <strong>zero</strong> as a decision tool, because no result can change the decision. Either do the trial before you sign the lease, or treat it as training and marketing and give it a smaller budget. If results look very bad, still compare the cost of ending the lease with the cost of going on.</p>"),
],
10: [
 ("An order has 15 lines, and each line is correct 98% of the time. How many orders are fully correct, if errors are independent? A supplier promises \"98% accuracy\". What do you ask?",
  "<p>0.98<sup>15</sup> = <strong>74%</strong>. Ask: \"98% of lines or 98% of orders?\" For the customer who waits for one missing item, only complete orders count.</p>"),
 ("A team answers 90% of 100 calls a week in time. This week it was 86%. Is something wrong?",
  "<p>The normal range is about ± 2 × √(0.90 × 0.10 ÷ 100) = ± 6 points, so 84% to 96%. One week at 86% is <strong>inside the noise</strong>. Ask if anything special happened, but do not change the process. If four weeks in a row stay near 86%, that is a signal.</p>"),
],
11: [
 ("Cash is CA$300,000 at the start of April. Operations bring 30,000 a month. Payments: equipment 90,000 in April and 110,000 in May, tax 60,000 in June. A loan of 100,000 arrives in June. The minimum is 100,000. Find the low point.",
  "<p>April: 240,000. May: <strong>160,000</strong>. June: 160,000 + 30,000 − 60,000 + 100,000 = 230,000. The low point is May, 60,000 above the minimum. If the loan came in July, June would be 130,000 and become the low point. The plan would still hold.</p>"),
 ("Sales are CA$9.1 million a year. Customers start to pay 4 days later. What happens to cash and to profit?",
  "<p>9,100,000 ÷ 365 × 4 = about <strong>CA$100,000 less cash</strong>. Profit does not change, apart from some interest. That is why the profit report will not warn you. The money comes back only if customers pay faster again.</p>"),
 ("A budget shows a yearly profit of CA$240,000, and a manager plans CA$20,000 of cash for each month. Give three reasons why this can be wrong.",
  "<p>For example: (1) sales have a season, so some months bring a loss; (2) stock is bought and wages are paid before customers pay; (3) loan payments, equipment and tax are not in operating profit, and depreciation is a cost without cash. Build the month from real payment dates.</p>"),
],
12: [
 ("Ana has 90 project hours in a quarter and needs 60. Ben has 60 and needs 72. Carl has 50 and needs 30. What is the team's load? What is the problem, and what do you do?",
  "<p>Total: 162 ÷ 200 = <strong>81%</strong>. It looks fine, but Ben is at <strong>120%</strong>. To reach about 85%, he can do 51 hours, so 21 must move. Ask which of his tasks Ana can really do. If only Ben has the skill, move work to the next quarter and start to teach somebody.</p>"),
 ("Last quarter, a manager planned 80 hours and used 104. The next plan has 90 hours, and 110 are available. Does it fit?",
  "<p>Real work took 104 ÷ 80 = 1.3 times the plan. 90 × 1.3 = <strong>117 hours</strong>, which is more than 110. It does not fit. Take out about 25 hours at the real rate to reach 85%, or find out why the last estimate was wrong and show that the reason is gone.</p>"),
],
13: [
 ("Plan: 2,000 units at CA$50, with a cost of CA$35 each. Actual: 2,200 units at CA$46, with the same cost. Sales are above plan. Is this good news?",
  "<p>Sales: 100,000 planned, 101,200 actual. Margin: 30,000 planned, 2,200 × 11 = 24,200 actual. Volume added 200 × 15 = +3,000. Price took 2,200 × 4 = −8,800. Together: <strong>−CA$5,800</strong>. The team worked more and earned less. Ask who gave the discounts and why.</p>"),
 ("A new service is behind plan. Planned demonstrations: 40. Done: 17. Of these, 6 customers bought, and the plan expected 12 from 40. What is your conclusion?",
  "<p>The plan expected 12 ÷ 40 = 30%. The real rate is 6 ÷ 17 = <strong>35%</strong>. The offer works at least as well as expected, although 17 is a small number. The work was not done. <strong>Fix the execution</strong>: ask what kept people from the demonstrations. Do not change the price or the offer now.</p>"),
 ("Rewrite this line from a review meeting: \"Sales to follow up with key accounts to improve the situation.\"",
  "<p>For example: \"Leila calls the ten largest accounts below CA$250 by 14 July, and reports to the August meeting how many changed their order pattern.\" It has one owner, a number, a date and a result to look at. If nobody can say what will be different after the action, cross it out.</p>"),
],
15: [
 ("Your largest customer gives a gross margin of CA$400,000 and costs CA$150,000 to serve. Half of the cost stops after one month and the other half after five months. It leaves on 1 January. How much profit do you lose in the first year?",
  "<p>Savings: 75,000 × 11/12 = 68,750, and 75,000 × 7/12 = 43,750. Together 112,500. Loss: 400,000 − 112,500 = <strong>CA$287,500</strong>. In later years the loss is 250,000. If all savings start one month later, year 1 is worse by 12,500.</p>"),
 ("A currency move raises the cost of CA$2.0 million of imported goods by 8%. You can pass on half. In the same year, a customer who takes a quarter of these goods leaves. What does the currency move cost you, and why not simply 80,000?",
  "<p>Imports fall to CA$1.5 million. 1,500,000 × 8% × 50% = <strong>CA$60,000</strong>. The 80,000 would count goods that you no longer buy. The lost margin of the customer is a separate, and probably larger, line. The result assumes that the other customers buy the same amount after the price rise.</p>"),
],
}

CASE = dict(id="bs-case", type="case", title="Capstone case: Tidewell Door Service chooses its next step", after_step=15,
 intro="A second company, in another industry, with new numbers. Work through six tasks, then compare with the model answers. Allow about an hour.",
 config=dict(story=r"""
<h3>The situation</h3>
<p><strong>Tidewell Door Service</strong> is a fictional company near Vancouver, BC. Its 24 people install and repair large doors for warehouses and shops. Ines owns it, Tomasz runs the service team and Beth looks after finance. Operating profit is CA$156,000 on sales of CA$5.2 million. Ines has money and time for one larger project. She asks you to help her choose it and to check the plan. This is everything you know.</p>
<h4>Customers last year (thousands of CA$)</h4>
<table><thead><tr><th>Group</th><th>Sales</th><th>Gross margin</th><th>Cost to serve</th></tr></thead><tbody>
<tr><td>Builders (new doors)</td><td>2,400</td><td>528</td><td>300</td></tr>
<tr><td>Property managers (repairs)</td><td>1,600</td><td>608</td><td>300</td></tr>
<tr><td>Small shops (single calls)</td><td>700</td><td>280</td><td>294</td></tr>
<tr><td>One grocery chain</td><td>500</td><td>150</td><td>60</td></tr>
</tbody></table>
<p>Shared overhead is 456. The small shops made 1,400 calls. A call brings CA$200 of margin and costs CA$210 to serve. Of the 210, only CA$80 (overtime and fuel) stops when a call goes away. The rest is regular wages and vans.</p>
<h4>Two ideas</h4>
<table><thead><tr><th>Thousands of CA$</th><th>M: maintenance contracts</th><th>N: second branch in the Fraser Valley</th></tr></thead><tbody>
<tr><td>Investment</td><td>180, of which 30 is stock and unpaid invoices</td><td>240, of which 60 is stock and unpaid invoices</td></tr>
<tr><td>Extra yearly cash</td><td>84 every year: 150 contracts bring 210 of margin, minus 126 of new running costs</td><td>20, 70, then 110 in years 3 to 5</td></tr>
<tr><td>Chance that the plan works</td><td>80%</td><td>50%</td></tr>
<tr><td>NPV if it goes badly</td><td>−40</td><td>−130</td></tr>
</tbody></table>
<p>Count five years, a rate of 12% before tax (F = 3.605; factors 0.893, 0.797, 0.712, 0.636, 0.567) and the return of the stock and invoice money at the end of year 5. The two "goes badly" values already include everything that can go wrong. Use them as they are.</p>
<h4>What people told you</h4>
<ul><li>Tomasz: "Of the 150 contracts, 60 will go to property managers who already call us. They will love it. With regular checks, their repair bills should fall by about CA$75,000 a year in total."</li>
<li>Beth: "The small shops never complain about our prices. If we add a CA$60 travel fee, maybe 15% of the calls will go elsewhere."</li>
<li>Ines: "The bank says yes to a loan of 100. It arrives in June."</li></ul>
<h4>Tomasz, April to June</h4>
<p>He can give 8 hours a week for 13 weeks, minus one week of holiday. The plan asks him for 30 hours to choose software, 36 to train technicians, 20 to hire one technician and 25 to support the travel fee in its first weeks.</p>
<h4>Cash (thousands of CA$)</h4>
<p>On 1 January there is 210. Normal operations bring 18 a month, and 22 from April, because the travel fee starts on 1 April. Tax of 45 is due in March. Contracts start later, so they bring no cash before July. The project needs 60 in April, 90 in May and 30 in June. The loan of 100 arrives in June. Ines never wants to be below 120.</p>
<h4>Later: the end of September</h4>
<p>Tidewell chose M. The plan said 60 contracts signed, at CA$2,400 a year each. The result: 50 signed, at an average of CA$2,100. All planned visits were made. Of the 50, 35 are present customers.</p>
""", tasks=[
 ("Where does the profit come from, and should Ines drop the small shops?", r"""<p>Customer contribution: builders 528 − 300 = 228. Property managers <strong>308</strong>. Small shops <strong>−14</strong>. Chain 90. Total 612, minus 456 = 156. Builders bring 46% of sales, but property managers earn the most.</p>
<p><strong>Do not drop the shops.</strong> The company would lose 280,000 of margin and quickly save only 1,400 × 80 = 112,000. Profit would fall by <strong>CA$168,000</strong>, into a loss.</p>
<p>The travel fee is better. 1,190 calls stay: 1,190 × 60 = +71,400. 210 calls go: −42,000 of margin, +16,800 of cost saved. Together about <strong>+CA$46,000</strong> a year. The 15% is a guess, so watch it from the first month.</p>"""),
 ("What is each idea worth if its plan works?", r"""<p>N, year by year: 17.9 + 55.8 + 78.3 + 69.9 + (110 + 60) × 0.567 = 318.3. Minus 240, NPV is about <strong>CA$78,000</strong>.</p>
<p>M looks better at first: 84 × 3.605 − 180 = 123, plus 30 × 0.567 = about CA$140,000.</p>
<p><strong>The trap:</strong> part of M is not extra. Tomasz says that present customers will spend CA$75,000 less on repairs. At the property managers' margin of 38% (608 ÷ 1,600), Tidewell loses 28,500 a year. The real extra yearly cash is 84 − 28.5 = 55.5, and NPV falls to about <strong>CA$37,000</strong>. A sentence that sounded like good news cost more than CA$100,000. If some repair visits also stop costing money, the loss is a little smaller. Ask Tomasz.</p>"""),
 ("Which idea do you recommend, and what do you test first?", r"""<table><thead><tr><th>Thousands of CA$</th><th>M</th><th>N</th></tr></thead><tbody>
<tr><td>If the plan works</td><td>37 (80%)</td><td>78 (50%)</td></tr>
<tr><td>If it goes badly</td><td>−40 (20%)</td><td>−130 (50%)</td></tr>
<tr><td>Weighted</td><td><strong>about +22</strong></td><td><strong>about −26</strong></td></tr></tbody></table>
<p><strong>M</strong>, but only just. The chances are judgements: if N had a 75% chance, it would win. A loss of 130 is also most of a year's profit. "Continue with the travel fee only" is an honest third option, because it needs almost no money.</p>
<p><strong>Test first:</strong> not "do customers like contracts?" but "will buildings that do <em>not</em> use us today sign at the full price?" For example: 15 signed contracts with new customers at CA$2,400 by 31 March means go on. Choose the numbers before you start. (Another number is fine if you can explain it.)</p>"""),
 ("Does the plan fit Tomasz's hours?", r"""<p>Available: 8 × 12 = 96. Needed: 30 + 36 + 20 + 25 = 111, or <strong>116%</strong>. It does not fit.</p>
<p>The travel fee is not technical work. Give its 25 hours to Beth or the dispatcher, after you check their hours too. 86 hours are left, or 90%. Move about 5 hours of the software choice as well, and he is at 84%. Protect the training of technicians, because customers will notice if it is weak.</p>"""),
 ("Is the cash safe?", r"""<p>Month ends: January 228, February 246, March 219, April 181, <strong>May 113</strong>, June 205.</p>
<p>No. May ends at 113, below the limit of 120, although June looks comfortable. The loan arrives one month too late. Ask the bank to pay it out in May (May ends at 213), or move part of the May payment to June. Fix this <strong>before</strong> anything is ordered. Even 7 below the limit matters, because the plan has no reserve for a late customer.</p>"""),
 ("It is the end of September. What do you conclude, and what do you do?", r"""<p>Yearly contract value: 144,000 planned, 105,000 signed. Volume: 10 fewer × 2,400 = −24,000. Price: 50 × 300 = −15,000. The visits were made, so the work is not the problem. An <strong>assumption</strong> is wrong.</p>
<p>The number that matters is 35 of 50: <strong>70% present customers</strong>, where the plan had 60 of 150, or 40%. At 70%, about 105 of 150 contracts would replace repair work. The extra yearly cash falls to about 34,000, and NPV to about <strong>−CA$40,000</strong>, even at the full price. The discount makes it worse. Perhaps present customers only signed first. Tomasz can check: how many of his 60 are still left? Until you know, plan for the bad case.</p>
<p><strong>Decide:</strong> no more discounts without Ines's approval. Stop offering contracts first to present customers. Direct the visits to new buildings for one quarter, with a target set today. Do not hire anybody else or add new spending until then. If new buildings still do not sign at the full price, stop growing the program and serve the contracts you have. The money already spent does not count.</p>"""),
], check=["I found the lost repair margin in Task 2 without help", "I counted only the costs that really stop in Task 1", "I looked for the lowest month, not the last one, in Task 5", "I used the share of present customers in Task 6, not only the sales gap"]))

EXTRA = [  # (module, question)
 (1, E("A group brings CA$200,000 of gross margin and costs CA$260,000 to serve. If you drop it, half of that cost stops. What happens to yearly profit?", ["It falls by CA$70,000", "It rises by CA$60,000", "It rises by CA$130,000", "It falls by CA$200,000"], 0, "You lose 200,000 of margin and save only 130,000 of cost.")),
 (1, E("You sell to 30% of the reachable customers and get 40% of what they spend on your type of product. They spend about as much as the other customers. What is your market share?", ["12%", "70%", "35%", "10%"], 0, "Reach × share of wallet: 0.30 × 0.40 = 0.12.")),
 (1, E("At a trade show, a competitor suggests that each of you stays out of the other's area. What should you do?", ["Refuse, leave, and ask a lawyer for advice", "Agree, but only for the smallest customers", "Agree by phone, so that nothing is in writing", "Ask to include a third competitor to be fair"], 0, "Agreements between competitors on who serves which areas can be a criminal offence in Canada.")),
 (2, E("In the toolkit's rating, an option has value 4 and effort 2. What is it called?", ["A quick win", "A big bet", "A fill-in", "One to avoid"], 0, "Value of 3 or more with effort of 3 or less is a quick win.")),
 (2, E("A new product brings CA$100,000 of extra yearly cash. But some buyers switch from your old product, which loses CA$30,000 of margin a year. Which amount belongs in the NPV?", ["CA$70,000 a year", "CA$100,000 a year", "CA$130,000 a year", "CA$30,000 a year"], 0, "Only what is really new counts: 100,000 − 30,000.")),
 (2, E("There is a 20% chance that a project fails and loses CA$100,000. A test would show this for certain in advance. What is the most the test is worth, on average?", ["CA$20,000", "CA$100,000", "CA$80,000", "CA$5,000"], 0, "It saves 100,000 in one case out of five: 0.20 × 100,000.")),
 (3, E("Profit today is CA$300,000. Three priorities should add 80,000, 60,000 and 40,000. New depreciation is CA$30,000. The goal is CA$500,000. What does the check show?", ["The plan is CA$50,000 short of the goal", "The plan reaches the goal exactly", "The plan is CA$20,000 short of the goal", "The plan beats the goal by CA$10,000"], 0, "300 + 80 + 60 + 40 − 30 = 450 (thousands). Change the goal or the plan.")),
 (3, E("Your draft page has five top priorities for a team of 40 people. What does the course advise?", ["Cut the list to three at most, and let the rest wait", "Keep all five, and give each one half of an owner", "Add a sixth one, so that every department has one", "Keep all five, but do not show them to the staff"], 0, "The toolkit allows three priorities at most. More of them compete for the same few people.")),
 (3, E("Opening cash CA$200,000, operating profit 150,000, depreciation 40,000, new equipment 180,000, loan payments 30,000. Nothing else changes. What is the closing cash?", ["CA$180,000", "CA$100,000", "CA$140,000", "CA$360,000"], 0, "200 + 150 + 40 − 180 − 30 = 180. Depreciation is added back because no cash leaves.")),
 (3, E("The plan shows a low point of CA$90,000 in May, including a loan of CA$120,000 that arrives in May. The loan comes in June instead. What is the cash in May?", ["Minus CA$30,000", "CA$90,000", "CA$30,000", "CA$210,000"], 0, "90,000 − 120,000 = −30,000. Sign the loan before you sign the spending.")),
 (3, E("Each order has 10 lines, and each line is right 98% of the time, independently. About how many orders are completely right?", ["82%", "98%", "80%", "90%"], 0, "0.98 multiplied by itself ten times is about 0.82. Say whether you measure lines or orders.")),
 (3, E("A team of four is at 88% of its hours on average. One person is at 125%, and her work is part of every priority. What is true?", ["The plan does not fit until her load is fixed", "The plan fits, because the average is below 100%", "The plan fits if the others also work faster", "The plan needs a fifth priority to balance it"], 0, "Hours of one person cannot always replace those of another. Look at the highest load.")),
 (3, E("Sales are CA$7.3 million a year. All customers start to pay five days later. What happens?", ["Cash falls by about CA$100,000", "Profit falls by about CA$100,000", "Cash falls by about CA$20,000", "Nothing, as sales stay the same"], 0, "7.3 million ÷ 365 = 20,000 a day. Five days are 100,000 of cash. Profit hardly changes.")),
 (4, E("You have spent CA$50,000 on a project. Finishing costs CA$30,000 more and will bring CA$45,000. What should you do?", ["Finish it: from today it brings CA$15,000 more", "Stop it: in total it loses CA$35,000 for the firm", "Stop it: the money already spent is too high", "Wait until the CA$50,000 has been recovered"], 0, "The 50,000 is gone either way. From today, 30,000 brings 45,000.")),
 (4, E("The agreed trigger is: orders down 15% for two months in a row. This month they are down 16% for the first time. What fits the rule?", ["Watch closely, and be ready to act next month", "Start the full emergency plan this afternoon", "Raise the limit to 20% to avoid false alarms", "Ignore it, as one month can never mean much"], 0, "The trigger is not reached yet. It was set in advance so that one bad month does not cause a panic.")),
 (4, E("Drivers have heard a rumour that the new strategy will change their routes. Who should hear the facts first?", ["The supervisors, because drivers will ask them", "The customers, as they pay for the deliveries", "Nobody, until each new route has been printed", "The bank, because it must approve the changes"], 0, "Brief supervisors first, so that they can answer questions correctly.")),
 (4, E("A tariff raises your costs by CA$200,000. You pass on 70% in prices and sell the same amount. By how much does profit fall?", ["CA$60,000", "CA$140,000", "CA$200,000", "CA$70,000"], 0, "You absorb the 30% that you cannot pass on: 200,000 × 0.30.")),
 (4, E("Plan: 1,000 units at CA$20. Actual: 900 units at CA$18. Unit cost is as planned. How much margin did the lower price cost?", ["CA$1,800", "CA$2,000", "CA$3,800", "CA$16,200"], 0, "CA$2 less on each of the 900 units sold. The missing 100 units are the volume effect.")),
 (4, E("After a large customer leaves, you can remove CA$240,000 of yearly cost. What does each month of waiting cost?", ["About CA$20,000", "About CA$240,000", "About CA$2,000", "Nothing, if you act later"], 0, "240,000 ÷ 12. The speed of the response decides much of the loss.")),
 (4, E("Two shocks hit together: a tariff on imported goods, and the loss of the customer who buys many of those goods. How should you estimate the total?", ["Recalculate the tariff on the smaller purchases", "Add the two separate estimates without change", "Use only the larger of the two estimates", "Take the average of the two estimates"], 0, "Without that customer you import less, so the tariff costs less than in the separate estimate.")),
]
EXISTING_MODULE = [1]*7 + [2]*7 + [3]*3 + [4]*3
