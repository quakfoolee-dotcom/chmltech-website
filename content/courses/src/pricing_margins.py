"""Source for content/courses/pricing-margins.json (run: python3 content/courses/src/pricing_margins.py).

Pricing and Profit Margins for SMEs. Draft V4, deep version (Dec 2026).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write
from pricing_margins_deep import DEEP, PRACTICE, CASE, EXTRA, EXISTING_MODULE

NOTE = ('<p class="muted" style="font-size:14px">This course is general education. It is not financial, tax or legal advice. '
        'For your own prices, taxes and contracts, ask your accountant and your lawyer.</p>')

M1 = [
step("What price does for profit", 7, r"""
<p>Price is one of the strongest profit levers a business has, and often one of the least managed. This lesson shows why a small change in price moves profit so much.</p>
<h3>The company in this course</h3>
<p>We follow <strong>Alderpoint Shelving</strong>, a fictional Vancouver manufacturer with 25 staff. It makes steel shelving for shops, clinics and offices. Most sales go to trade customers such as store chains and designers. The rest go direct to small businesses, mostly online. You will meet Lena (owner), Arjun (sales manager), Wen (estimator) and Marta (operations manager).</p>
<h3>One year of numbers</h3>
<table><thead><tr><th>Alderpoint, one year</th><th>CA$</th></tr></thead><tbody>
<tr><td>Sales</td><td>4,800,000</td></tr>
<tr><td>Variable costs (materials, coating, packaging, delivery)</td><td>2,160,000</td></tr>
<tr><td>Fixed costs (shop crew, machines, rent, office)</td><td>2,368,000</td></tr>
<tr><td><strong>Operating profit</strong></td><td><strong>272,000 (5.7% of sales)</strong></td></tr>
</tbody></table>
<p><strong>Variable costs</strong> rise and fall with each unit sold. <strong>Fixed costs</strong> stay about the same this year, whatever the volume. Lesson 3 looks at both.</p>
<h3>Move each lever by 1%</h3>
<p>Raise all prices by 1% and lose no sales. Sales rise by CA$48,000 and no cost moves, so profit goes from 272,000 to 320,000. That is 17.6% more profit from a 1% change. The chart below compares the four levers.</p>
<p>This works in reverse too. An average discount of 1% that nobody notices takes away the same CA$48,000.</p>
<h3>What the published studies say</h3>
<p>Marn and Rosiello (1992) made the same comparison for an average of 2,463 companies. A 1% better price raised operating profit by about 11%, compared with about 3% for 1% more volume. Your figures will differ. The effect is largest where profit is thin.</p>
<p>The comparison leaves something out: it assumes that customers buy the same amount after the change. Some will not. Lesson 7 shows how much volume you can afford to lose.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Marn, M. V. and Rosiello, R. L. (1992), <a href="https://store.hbr.org/product/managing-price-gaining-profit/92507" rel="noopener">Managing price, gaining profit</a>, <em>Harvard Business Review</em></li>
</ul>
""" + NOTE,
 ["A price change goes straight to profit, because most costs do not move with price.",
  "At Alderpoint, 1% more price with the same volume means 17.6% more profit.",
  "Small discounts that nobody tracks work the same way in reverse."],
 "Take 1% of last year's sales. Divide it by last year's operating profit. The result is the share of your profit that a 1% price change would add or remove, if volume held.",
 "A company sells CA$2,000,000 a year and earns CA$100,000 profit. It raises prices by 2% and volume does not change. What is the new profit?",
 ["CA$140,000", "CA$102,000", "CA$120,000", "CA$104,000"], 0,
 "2% of 2,000,000 is 40,000. No cost changes, so it all adds to profit: 100,000 + 40,000 = 140,000."),

step("Markup, gross margin and contribution", 7, r"""
<p>Three people can look at the same product and quote three different "margins". Before you discuss prices, agree on which one you mean.</p>
<h3>A short recap</h3>
<p>The free course <a href="../challenge-page/business-basics-for-owners">Business Basics for Owners</a> teaches markup, margin and break-even in its first module. Here is the short version:</p>
<ul><li><strong>Markup</strong> is profit divided by cost.</li>
<li><strong>Margin</strong> is profit divided by price.</li>
<li><strong>Contribution</strong> is price minus variable costs. It pays the fixed costs first, and then becomes profit.</li></ul>
<p>To reach a target margin, divide the cost. Do not add the percentage on top:</p>
<p>\[\text{Price} = \frac{\text{Cost}}{1 - \text{target margin}}\]</p>
<h3>One product, three margins</h3>
<p>Alderpoint's main product is the <strong>wall bay</strong>, a standard shelving unit. The average price is CA$400, after discounts and rebates.</p>
<table><thead><tr><th>Measure</th><th>Costs counted (CA$ per bay)</th><th>Left over</th><th>% of price</th></tr></thead><tbody>
<tr><td>Contribution</td><td>Variable costs: 240</td><td>160</td><td>40.0%</td></tr>
<tr><td>Gross margin</td><td>Materials, coating, crew, machines and shop overhead, without packaging, delivery or office: 286 (from Alderpoint's accounts)</td><td>114</td><td>28.5%</td></tr>
<tr><td>Margin after full cost</td><td>Every cost, with a share of the office: 350</td><td>50</td><td>12.5%</td></tr>
</tbody></table>
<p>All three are correct. They answer different questions. What counts in gross margin also depends on your accounting, so ask your accountant what is inside yours.</p>
<h3>Which one to use</h3>
<ul><li><strong>Contribution</strong> for a decision about volume: a discount, a special order, a price change.</li>
<li><strong>Gross margin</strong> for following your income statement from month to month.</li>
<li><strong>Full cost</strong> for long-term prices, since every cost must be paid by somebody.</li></ul>
<h3>The mistake to watch for</h3>
<p>Wen once added 12% to a job cost of CA$6,600 and quoted CA$7,392. The target was a 12% margin, so the right price was 6,600 ÷ 0.88 = CA$7,500. The slip cost CA$108 on one job. On hundreds of quotes a year, it becomes a real loss.</p>
<p>The article <a href="../post/contribution-margin-and-break-even-for-smes.html">Contribution margin and break-even</a> has more examples and a calculator.</p>
""",
 ["Markup is profit over cost; margin is profit over price.",
  "Contribution is price minus variable costs, and it is the figure for volume decisions.",
  "To reach a target margin, divide the cost by (1 − margin)."],
 "Ask three colleagues what margin means in your company and how they calculate it. Write one shared definition and put it on the price list.",
 "A job costs CA$900 in total. What price gives a 25% margin?",
 ["CA$1,200", "CA$1,125", "CA$1,150", "CA$1,225"], 0,
 "900 ÷ (1 − 0.25) = 1,200. Adding 25% to cost gives 1,125, which is only a 20% margin."),

step("Which cost matters for which decision", 7, r"""
<p>There is no single "true cost" of a product. The cost that matters depends on the decision in front of you.</p>
<h3>Four kinds of cost</h3>
<table><thead><tr><th>Kind</th><th>Meaning</th><th>At Alderpoint</th></tr></thead><tbody>
<tr><td>Variable</td><td>Rises with each unit</td><td>Steel, powder coating, packaging, delivery</td></tr>
<tr><td>Fixed</td><td>Stays the same over the period, within a range of volume</td><td>Rent, office salaries, machine leases</td></tr>
<tr><td>Step</td><td>Flat, then jumps when you pass a limit</td><td>A second van; a second shift lead</td></tr>
<tr><td>Sunk</td><td>Already spent; no decision can bring it back</td><td>Drawings for a cancelled product</td></tr>
</tbody></table>
<h3>Is labour fixed or variable?</h3>
<p>It depends on how you pay and how far ahead you look. Workers paid per piece are a variable cost. Alderpoint's shop crew works regular hours, so their pay does not fall when one order is lost. For decisions about the next few weeks or months, while she plans to keep the same crew, Lena treats their regular pay as fixed. For a yearly decision, she also checks whether the crew must grow, shrink or work overtime. Overtime for a rush order is different: that order causes it, so it counts.</p>
<p>Over a year or more, almost every cost can change. You can hire, move or sell a machine. That is why long-term prices must cover everything.</p>
<h3>Match the cost to the question</h3>
<ul><li><strong>Should we take one extra order in a quiet month?</strong> Count only the costs that the order adds.</li>
<li><strong>What should our standard price be?</strong> Start from full cost, and then look at the market.</li>
<li><strong>Should we grow this product by 30%?</strong> Add the step costs: the van, the shift lead, the storage.</li>
<li><strong>Should we go on with a weak product?</strong> Ignore what you spent to develop it. Look at future sales and future costs.</li></ul>
<h3>Two traps</h3>
<p><strong>Forgetting the step.</strong> Marta's van handles about 60 deliveries a week. The 61st needs a second van. A discount that brings in "just a little more volume" can cost far more than its materials.</p>
<p><strong>Using short-term cost every day.</strong> An order that covers only its variable cost helps once, in a quiet week. If every order is priced that way, nobody pays the rent.</p>
<p>The first lab, after the next lesson, lets you sort Alderpoint's costs.</p>
""",
 ["Costs can be variable, fixed, step or sunk, and the time period matters.",
  "For a one-time decision, count only the costs that the decision changes.",
  "Long-term prices must cover all costs; ignore money that is already spent."],
 "List your ten largest costs. Mark each one variable, fixed or step for the next three months. For each step cost, write the volume at which it jumps.",
 "Which cost should Alderpoint leave out when it decides whether to keep selling a product?",
 ["Money already spent on designing it", "Steel that next month's units will need", "Overtime pay that next month's orders will cause", "Delivery charges for units that are sold next month"], 0,
 "The design money is sunk. It is gone whether the product stays or not. The others depend on the decision."),

step("Three ways to set a price", 7, r"""
<p>You can start from your costs, from your competitors or from the value to the customer. Each one tells you something. None is enough alone.</p>
<h3>The three starting points</h3>
<ul><li><strong>Cost-based:</strong> work out the full cost and add a target profit. It is simple and easy to explain. It says nothing about what the customer would pay.</li>
<li><strong>Competition-based:</strong> set your price near the alternatives. It keeps you realistic. But the competitor may have different costs, or may be making a mistake.</li>
<li><strong>Value-based:</strong> work out what your offer is worth to this customer, compared with their next best choice. It often supports a better price. It takes real knowledge of the customer.</li></ul>
<h3>A value estimate, step by step</h3>
<p>A store chain can buy a similar bay from another maker for CA$390. Arjun asks how the two compare for the customer:</p>
<table><thead><tr><th>Item</th><th>CA$ per bay</th></tr></thead><tbody>
<tr><td>Price of the next best choice</td><td>390</td></tr>
<tr><td>Installs 45 minutes faster, at CA$80 an hour</td><td>+60</td></tr>
<tr><td>Fewer replacement parts</td><td>+10</td></tr>
<tr><td>Alderpoint's delivery takes two weeks longer</td><td>−10</td></tr>
<tr><td><strong>Estimated value to this customer</strong></td><td><strong>450</strong></td></tr>
</tbody></table>
<p>At CA$450, the two offers are equal for this customer. A price below 450 gives them a reason to choose Alderpoint.</p>
<h3>Put the three together</h3>
<ul><li><strong>Floor:</strong> full cost, CA$350 a bay.</li>
<li><strong>Ceiling:</strong> value to the customer, about CA$450.</li>
<li><strong>Reference:</strong> the next best choice, CA$390.</li></ul>
<p>Alderpoint's list price is CA$460, with 10% off for trade customers. That gives CA$414, inside the range. The value estimate is only as good as the facts behind it, so check the installation time with real customers.</p>
<h3>Learn prices in a legal way</h3>
<p>You may use public price lists and what customers choose to tell you. Do not discuss or agree on prices with a competitor. In Canada that can be a crime. Lesson 15 explains why.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Nagle, T. T., Müller, G. and Gruyaert, E. (2023), <a href="https://www.routledge.com/9781032016825" rel="noopener">The Strategy and Tactics of Pricing</a>, 7th edition, Routledge (chapter on economic value)</li>
</ul>
""",
 ["Cost gives a floor, value gives a ceiling, and the next best choice is the reference.",
  "Value is the price of the alternative, plus and minus the differences that matter to the customer.",
  "Never discuss or agree on prices with a competitor."],
 "Pick one product and one real customer. Name their next best choice and its price, then put a dollar figure on three differences.",
 "A customer's next best choice costs CA$200. Your product saves them CA$30 in labour but costs them CA$5 more to store. What is your estimated value to them?",
 ["CA$225", "CA$230", "CA$235", "CA$195"], 0,
 "200 + 30 − 5 = 225. Count the differences that hurt you as well as those that help."),
]

M2 = [
step("Build the full cost of a job", 9, r"""
<p>If the cost is wrong, every price built on it is wrong too. Labour and overhead are where most small shops go astray.</p>
<h3>Step 1: the real cost of an hour</h3>
<p>Alderpoint pays its crew an average of CA$30 an hour for 2,080 hours a year. That is 62,400 per person. The employer also pays Canada Pension Plan and Employment Insurance contributions, WorkSafeBC premiums, B.C. employer health tax and benefits. At Alderpoint these come to about 9,600, for a total of CA$72,000.</p>
<p>Nobody makes shelves for 2,080 hours. Take away vacation, 11 statutory holidays, sick days, training, cleaning and waiting. About 1,600 <strong>chargeable hours</strong> remain: hours that go into customers' jobs.</p>
<p>\[\frac{72\,000}{1\,600} = 45 \text{ dollars per chargeable hour}\]</p>
<p>So the CA$30 worker costs CA$45. The extra cost on top of the wage is called <strong>labour burden</strong>.</p>
<h3>Step 2: machine time</h3>
<p>The laser cutter and the press brake cost CA$240,000 a year in leases, power and maintenance. They run 4,000 hours on jobs. That is CA$60 per machine hour.</p>
<h3>Step 3: overhead recovery</h3>
<p>Rent, insurance, sales and office costs come to CA$1,120,000 a year. The 14 crew members provide 22,400 chargeable hours. Each hour must recover 1,120,000 ÷ 22,400 = CA$50. This is <strong>overhead recovery</strong>. If fewer hours are sold than planned, part of the overhead is not recovered, so check the rate at least once a year.</p>
<h3>Step 4: add up the job</h3>
<p>A clinic asks for a custom storage wall:</p>
<table><thead><tr><th>Item</th><th>Calculation</th><th>CA$</th></tr></thead><tbody>
<tr><td>Materials, with waste</td><td>From the drawing</td><td>2,400</td></tr>
<tr><td>Powder coating</td><td>Supplier quote</td><td>650</td></tr>
<tr><td>Packaging and delivery</td><td>One trip</td><td>340</td></tr>
<tr><td>Crew</td><td>30 h × 45</td><td>1,350</td></tr>
<tr><td>Machines</td><td>6 h × 60</td><td>360</td></tr>
<tr><td>Overhead</td><td>30 h × 50</td><td>1,500</td></tr>
<tr><td><strong>Full cost</strong></td><td></td><td><strong>6,600</strong></td></tr>
</tbody></table>
<p>With a 12% target margin, the price is 6,600 ÷ 0.88 = CA$7,500 before sales tax. After the job, compare the real hours with the estimate. That is how the next estimate gets better.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of B.C., <a href="https://www2.gov.bc.ca/gov/content/taxes/employer-health-tax/employer-health-tax-overview" rel="noopener">Employer health tax overview</a> (no tax if B.C. pay is CA$1,000,000 or less)</li>
<li>Government of B.C., <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/time-off/vacation" rel="noopener">Vacation</a> and <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/statutory-holidays" rel="noopener">Statutory holidays</a></li>
<li>Canada Employment Insurance Commission, <a href="https://www.canada.ca/en/employment-social-development/news/2026/09/canada-employment-insurance-commission-confirms-2027-employment-insurance-premium-rate.html" rel="noopener">2027 EI premium rate</a> (payroll rates can change each January)</li>
</ul>
""",
 ["Divide the yearly cost of a worker by chargeable hours, not by paid hours.",
  "Recover machine time and overhead through hourly rates that you review every year.",
  "Compare estimated and actual hours after each job."],
 "Calculate your real cost per chargeable hour for one typical worker. Compare it with the rate in your quotes.",
 "A worker costs CA$66,000 a year, including employer costs, and has 1,500 chargeable hours. What labour rate should go into a job cost?",
 ["CA$44", "CA$31.73", "CA$50", "CA$37.50"], 0,
 "66,000 ÷ 1,500 = CA$44 per chargeable hour. Dividing by 2,080 paid hours gives 31.73 and leaves part of the cost unpaid."),

step("Quoting and your minimum price", 8, r"""
<p>Every quote needs two numbers: the price you want, and the lowest price you would accept. The second one depends on how busy you are.</p>
<h3>Three floors for one job</h3>
<p>Take the clinic's storage wall from lesson 5. Its target price is CA$7,500. Its variable costs are 2,400 + 650 + 340 = CA$3,390. It needs 30 crew hours.</p>
<table><thead><tr><th>Situation</th><th>Floor</th><th>CA$</th></tr></thead><tbody>
<tr><td>Normal work</td><td>Full cost</td><td>6,600</td></tr>
<tr><td>Quiet month, crew already paid and free</td><td>Costs the job adds</td><td>3,390</td></tr>
<tr><td>Shop is full</td><td>Costs the job adds, plus the contribution it pushes out</td><td>8,190</td></tr>
</tbody></table>
<h3>Why a full shop raises the floor</h3>
<p>A standard bay takes one crew hour and contributes CA$160. If the custom job uses 30 hours that would have made 30 bays, Alderpoint loses 30 × 160 = 4,800. The floor is 3,390 + 4,800 = CA$8,190, which is more than the target price. This lost contribution is called an <strong>opportunity cost</strong>. If the bays are only late, not lost, the cost is smaller. Then count the overtime and the effect on the customers who wait.</p>
<h3>The quiet-month offer</h3>
<p>In a slow February, the clinic offers CA$5,000. The job would add 5,000 − 3,390 = CA$1,610 of contribution, while the crew is paid anyway. (The extra machine power and wear are small here and left out. Add them if yours are not.) The offer is 1,600 below full cost. Lena asks four questions:</p>
<ol><li>Is the capacity really free, with no overtime?</li>
<li>Is it a one-time order?</li>
<li>Will other customers hear about it and expect the same?</li>
<li>Could we reduce the work instead of the price, for example with a simpler finish?</li></ol>
<p>She accepts, and writes on the quote what is special: a February start, a standard colour, and a price for this order only.</p>
<h3>What a good quote says</h3>
<ul><li>What is included, and what is not.</li>
<li>Quantity, delivery terms, payment terms, and taxes shown separately.</li>
<li>How long the price is valid. Alderpoint uses 30 days.</li>
<li>What happens if material costs change (lesson 12).</li></ul>
<p>Decide the floor before you talk to the customer. It is hard to calculate calmly while somebody is waiting for a yes. The article <a href="../post/quote-to-cash-process-in-manufacturing.html">The quote-to-cash process in manufacturing</a> shows how days are lost between the quote and the payment.</p>
""",
 ["The long-term floor is full cost.",
  "With free capacity, the short-term floor is the cost the order adds; use it rarely.",
  "When you are full, take the job's variable costs and add the contribution of the work you would push out."],
 "Take your last quote. Write its target price, its full cost, and its floor in a quiet month and in a full one.",
 "A job has variable costs of CA$2,000. The shop is full, and the job would replace work that contributes CA$1,500. What is the lowest sensible price?",
 ["CA$3,500", "CA$2,000", "CA$1,500", "CA$500"], 0,
 "2,000 of added cost plus 1,500 of lost contribution is 3,500. Below that, the old work is better."),

step("Price changes and break-even volume", 8, r"""
<p>If you raise a price, how many sales can you lose before you are worse off? If you cut it, how many more must you sell? One small formula answers both.</p>
<h3>The break-even volume</h3>
<p>You break even on a price change when total contribution stays the same as before:</p>
<p>\[\text{Break-even units} = \frac{\text{contribution per unit before} \times \text{units before}}{\text{contribution per unit after}}\]</p>
<p>This is not the usual break-even point, where the whole company makes zero profit. It compares two prices only.</p>
<h3>Worked example: a 5% increase</h3>
<p>Alderpoint sells 3,000 wall bays a year at an average of CA$400. The variable cost is CA$240. Lena is thinking about CA$420.</p>
<table><thead><tr><th></th><th>Now</th><th>After</th></tr></thead><tbody>
<tr><td>Price (CA$)</td><td>400</td><td>420</td></tr>
<tr><td>Contribution per bay (CA$)</td><td>160 (40.0%)</td><td>180 (42.9%)</td></tr>
<tr><td>Bays a year, expected</td><td>3,000</td><td>2,850</td></tr>
<tr><td>Total contribution (CA$)</td><td>480,000</td><td>513,000</td></tr>
</tbody></table>
<p>Break-even is 480,000 ÷ 180 = 2,667 bays. Alderpoint could lose 333 bays (11.1%) and earn the same. Arjun expects to lose 5%, or 150 bays. Then yearly profit rises by CA$33,000, if fixed costs do not change.</p>
<h3>Now the other way</h3>
<p>A 5% cut to CA$380 leaves CA$140 a bay. Break-even is 480,000 ÷ 140 = 3,429 bays, so Alderpoint must sell 14.3% more just to stand still. Those extra 429 bays also need 429 crew hours. That is fine if the crew has free time. If the shop is full, overtime at time and a half costs at least CA$45 a bay. Each extra bay then earns 95, not 140, and Alderpoint needs 60,000 ÷ 95 = 632 extra bays (21.1%). The 60,000 is what the lower price gives away on the first 3,000 bays.</p>
<table><thead><tr><th>Price change</th><th>Break-even change in volume</th></tr></thead><tbody>
<tr><td>−10%</td><td>+33.3%</td></tr>
<tr><td>−5%</td><td>+14.3%</td></tr>
<tr><td>−2%</td><td>+5.3%</td></tr>
<tr><td>+5%</td><td>−11.1%</td></tr>
<tr><td>+10%</td><td>−20.0%</td></tr>
</tbody></table>
<p>This table is for a 40% contribution margin only. With a thinner margin, a price cut needs even more volume.</p>
<h3>What the formula cannot tell you</h3>
<p>It gives the volume you <em>can</em> lose, not the volume you <em>will</em> lose. For that, look at past increases, talk to customers and test on one group first. It also treats volume as smooth. If one customer buys a large share, the real result may be all or nothing. Lesson 10 returns to this.</p>
""",
 ["Break-even units = old total contribution ÷ new contribution per unit.",
  "At a 40% contribution margin, +5% can lose 11.1% of volume; −5% needs 14.3% more.",
  "The formula gives a limit, not a forecast of what customers will do."],
 "Choose one product. Work out the break-even volume for +5% and for −5%. Would your sales really move that much?",
 "A product sells at CA$50 with a variable cost of CA$30, and 1,000 units are sold. The price falls to CA$46. How many units give the same contribution?",
 ["1,250", "1,087", "1,080", "1,200"], 0,
 "Before: 20 × 1,000 = 20,000. After: 46 − 30 = 16 a unit. 20,000 ÷ 16 = 1,250 units."),

step("From list price to pocket price", 8, r"""
<p>The price on the invoice is not always the money you keep. Rebates, payment discounts and extra trips take a little each, and rarely appear in one place.</p>
<h3>The price waterfall</h3>
<p>A <strong>price waterfall</strong> starts at the list price and takes off each reduction in turn. What remains is the <strong>pocket price</strong>. Take away the variable cost and you have the <strong>pocket margin</strong>. Marn and Rosiello made the tool widely known in 1992.</p>
<h3>Alderpoint's largest customer</h3>
<p><strong>Harbourline Home</strong> is a fictional store chain that buys 1,440 wall bays a year.</p>
<table><thead><tr><th>Per bay</th><th>CA$</th></tr></thead><tbody>
<tr><td>List price</td><td>460</td></tr>
<tr><td>Trade discount, 10%</td><td>−46</td></tr>
<tr><td>Extra "project" discount</td><td>−14</td></tr>
<tr><td><strong>Invoice price</strong></td><td><strong>400</strong></td></tr>
<tr><td>Year-end rebate, 3% of invoice</td><td>−12</td></tr>
<tr><td>Early-payment discount, 2%</td><td>−8</td></tr>
<tr><td>Extra split deliveries</td><td>−10</td></tr>
<tr><td><strong>Pocket price</strong></td><td><strong>370</strong></td></tr>
</tbody></table>
<p>The variable cost of CA$240 already includes one normal delivery. So the pocket margin is 370 − 240 = CA$130, not the CA$160 that the invoice suggests. Nearly a fifth of the contribution disappears after the invoice.</p>
<p>Harbourline pays less than the average customer. Others pay more, and that keeps the average price at CA$400 after discounts and rebates.</p>
<h3>Why nobody saw it</h3>
<ul><li>Rebates are paid once a year and booked in another account.</li>
<li>The payment discount appears as a finance cost.</li>
<li>Extra trips are mixed into general delivery spending.</li></ul>
<p>No single person did anything wrong. Nobody was asked to add it up.</p>
<h3>Payment terms are part of the price</h3>
<p>Money that arrives late has a cost. If Harbourline paid CA$400 after 90 days and Alderpoint borrows at 8% a year:</p>
<p>\[400 \times 0.08 \times \frac{90}{365} \approx 7.89\]</p>
<p>That is almost CA$8 a bay. A customer who asks for longer terms is asking for a lower price. The <a href="../financial-health-toolkit">Financial Health and Cash Toolkit</a> shows how much cash your receivables tie up.</p>
<p>The next lab lets you test price changes with your own numbers. Use average prices after discounts and rebates.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Marn, M. V. and Rosiello, R. L. (1992), <a href="https://store.hbr.org/product/managing-price-gaining-profit/92507" rel="noopener">Managing price, gaining profit</a>, <em>Harvard Business Review</em></li>
<li>Marn, M. V., Roegner, E. V. and Zawada, C. C. (2003), <a href="https://www.mckinsey.com/business-functions/growth-marketing-and-sales/our-insights/the-power-of-pricing" rel="noopener">The power of pricing</a>, <em>McKinsey Quarterly</em></li>
</ul>
""",
 ["Pocket price is what you keep after every discount, rebate, payment term and extra service.",
  "Reductions after the invoice hide in different accounts, so add them up per customer.",
  "Longer payment terms are a price cut; put a dollar figure on them."],
 "Build the waterfall for your largest customer: list, invoice, then every reduction after the invoice. Compare the pocket price with your floor.",
 "An invoice price is CA$200. The customer gets a 4% rebate and a 1% payment discount, both on the invoice, and CA$6 of free rush freight. What is the pocket price?",
 ["CA$184", "CA$190", "CA$194", "CA$189"], 0,
 "200 − 8 − 2 − 6 = 184. Stopping at the percentages gives 190 and misses the freight."),
]

M3 = [
step("Which customers and products earn the money", 8, r"""
<p>Two customers can buy the same product at the same price and leave you with very different profit. The difference is what it takes to serve them.</p>
<h3>Cost to serve</h3>
<p><strong>Cost to serve</strong> is everything you spend on a customer after the product itself: rebates, extra trips, drawing changes, small orders, returns, late payments. Cokins (2015) notes that demanding customers can be unprofitable even when they buy high-margin products.</p>
<h3>Three customer groups, one year</h3>
<table><thead><tr><th>CA$</th><th>Harbourline</th><th>Design studio</th><th>200 small online orders</th></tr></thead><tbody>
<tr><td>Sales at invoice price</td><td>576,000</td><td>144,000</td><td>90,000</td></tr>
<tr><td>Variable product cost</td><td>345,600</td><td>72,000</td><td>49,500</td></tr>
<tr><td>Contribution</td><td>230,400 (40%)</td><td>72,000 (50%)</td><td>40,500 (45%)</td></tr>
<tr><td>Rebates, payment discounts, card fees</td><td>−28,800</td><td>0</td><td>−2,160</td></tr>
<tr><td>Extra deliveries</td><td>−14,400</td><td>−900</td><td>−12,000</td></tr>
<tr><td>Office and drawing time, CA$60 an hour</td><td>−19,200</td><td>−2,400</td><td>−18,000</td></tr>
<tr><td><strong>After cost to serve</strong></td><td><strong>168,000 (29.2%)</strong></td><td><strong>68,700 (47.7%)</strong></td><td><strong>8,340 (9.3%)</strong></td></tr>
</tbody></table>
<h3>Read it with care</h3>
<ul><li><strong>Harbourline</strong> has a modest percentage but brings the most dollars. Fix the terms. Do not push the customer away.</li>
<li><strong>The design studio</strong> is a model customer. Look for more like it.</li>
<li><strong>Small online orders</strong> look fine at 45%, but almost nothing is left. The problem is the order size, not the product.</li></ul>
<p>Office time is a real cost only if you can use the hours for something else, or avoid them. Treat that line as an estimate, and do not add it to a full cost that already includes overhead. The last row is not profit: it must still pay for the crew, the machines and the rent.</p>
<h3>Actions, in order</h3>
<ol><li>Reduce the cost: fewer trips, standard drawings, online ordering.</li>
<li>Charge for the extra: a delivery fee or a minimum order, shown clearly from the start.</li>
<li>Change the price or the terms.</li>
<li>Only then consider ending the relationship, and only if the freed capacity has a better use.</li></ol>
<h3>Products need the same view</h3>
<p>When one machine or team limits your output, rank products by contribution per hour of that limit, not by margin percentage. The article <a href="../post/contribution-margin-and-break-even-for-smes.html">Contribution margin and break-even</a> works through a case where the best percentage and the best result per hour are not the same.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Cokins, G. (2015), Measuring and managing customer profitability, <em>Strategic Finance</em>, February issue, Institute of Management Accountants</li>
</ul>
""",
 ["Cost to serve can turn a good product margin into a poor customer margin.",
  "Look at dollars and percentages together before you act.",
  "First reduce the cost, then charge for it, then change the price."],
 "Pick your three largest customers and your smallest orders. Estimate their rebates, extra trips and office time for one quarter.",
 "A small order contributes CA$90. It takes 1 hour of office time at CA$60 and a special delivery at CA$45. What is left after cost to serve?",
 ["A loss of CA$15", "A gain of CA$30", "A gain of CA$45", "Nothing, it breaks even"], 0,
 "90 − 60 − 45 = −15. The product makes money, but the order does not."),

step("Plan and announce a price increase", 8, r"""
<p>Many small companies raise prices late, all at once and with an apology. A planned increase is smaller, clearer and easier for customers to accept.</p>
<h3>Why now, and how much</h3>
<p>Over 18 months, the variable cost of a wall bay rose from CA$225 to CA$240. The average price stayed at CA$400. Contribution per bay fell from 175 (43.8%) to 160 (40.0%). At 3,000 bays a year, that is CA$45,000 of contribution lost each year.</p>
<ul><li>An increase of CA$15 (3.75%) recovers the lost dollars.</li>
<li>An increase of CA$20 (5%) also brings back most of the lost percentage: 180 ÷ 420 = 42.9%.</li></ul>
<p>Lena chooses 5%, on her own, and keeps a dated note of the reasons. From lesson 7, she can lose up to 333 bays before she is worse off.</p>
<h3>Check who carries the volume</h3>
<p>Harbourline buys 1,440 of the 3,000 bays. Its pocket margin today is 1,440 × 130 = CA$187,200 a year. A 5% increase on all the other bays would add only about CA$33,000. So the forecast of a 5% loss is true only if Harbourline stays. An average hides this risk. Treat a large customer as a separate decision.</p>
<h3>Before you announce</h3>
<ol><li>Read each contract. Harbourline's supply agreement asks for 60 days' written notice.</li>
<li>Decide who gets which change. The increase does not have to be the same for everyone.</li>
<li>Decide what you can offer, and what you want in return (lesson 11).</li>
<li>Brief everybody who talks to customers. Give them the reason, the date and the answers to hard questions.</li>
<li>Keep your word on open quotes until they expire.</li></ol>
<h3>The message</h3>
<p>Phone the largest customers first, then send the letter. Keep it short: the new price, the start date, the reason, what stays the same and who to call. For example:</p>
<p><em>"From 1 April, our wall bay price goes up by 5%. Steel and coating have cost us more for 18 months, and we held our price until now. Orders confirmed before that date, for delivery by 30 April, keep the current price. Arjun will call you this week."</em></p>
<p>A delivery limit stops customers from ordering a year of stock at the old price.</p>
<p>Give a true reason. Do not blame tariffs if your steel is not affected by them. Do not say "everyone is raising prices", and never settle the date or the amount with a competitor.</p>
<h3>After the start date</h3>
<p>Check the first invoices. An increase that never reaches the invoice is a common and silent failure.</p>
""",
 ["Work out what cost increases took from you, in dollars and as a percentage.",
  "Check contracts and treat very large customers as a separate decision.",
  "Give clear notice, a true reason and a date, then check the invoices."],
 "Compare the variable cost of your main product today with 18 months ago. How much of the change reached your price?",
 "One customer buys half of a product's volume. Your break-even calculation says you can lose 11%. What is the best next step?",
 ["Plan that customer's increase as its own decision", "Go ahead, since half is well above 11%", "Cancel the increase for every customer this year", "Raise the price only for the smallest customers"], 0,
 "If that customer leaves, the loss is about 50%, not 11%. Look at its margin, contract and choices separately."),

step("Negotiate without giving margin away", 8, r"""
<p>A buyer who asks for a better price is doing a normal job. Your job is to protect the value of the deal, not to win an argument.</p>
<h3>Prepare three numbers</h3>
<ul><li><strong>Target:</strong> the price you want.</li>
<li><strong>Floor:</strong> the price at which you would rather say no (lessons 6 and 13).</li>
<li><strong>Your choices:</strong> what you will do if there is no deal. A full order book gives you calm.</li></ul>
<h3>Trade, never just give</h3>
<p>If you drop the price at the first request, the buyer learns that your first price was not serious. Malhotra advises asking openly for something in return, and tying each concession to a specific one from the other side. A simple sentence does it: <strong>"If you can …, then we can …"</strong></p>
<table><thead><tr><th>You could offer</th><th>You could ask for</th></tr></thead><tbody>
<tr><td>A small price reduction</td><td>Fewer, larger deliveries</td></tr>
<tr><td>A price held for a longer time</td><td>A committed yearly volume</td></tr>
<tr><td>A faster start</td><td>A deposit, or payment in 15 days</td></tr>
<tr><td>A lower-cost version</td><td>A standard size and colour</td></tr>
</tbody></table>
<h3>Worked example</h3>
<p>The new wall bay price for Harbourline is CA$420. The buyer asks for 5% off, or CA$21 a bay. On 1,440 bays that is CA$30,240 a year, for nothing in return.</p>
<p>Arjun offers a trade: 2% off (CA$8.40 a bay, CA$12,096 a year) if Harbourline moves to two scheduled deliveries a month. That ends the extra trips, which cost CA$14,400 a year. Alderpoint comes out about CA$2,300 ahead, and Harbourline gets a lower price and predictable deliveries. The deal works only if the trips really stop, so the discount is reviewed every quarter.</p>
<h3>When you hear "you are too expensive"</h3>
<ol><li>Stay quiet for a moment, then ask: "Compared with what?"</li>
<li>Check that the other offer covers the same thing: freight, coating, installation time, warranty.</li>
<li>Go back to value: what does the lower price cost them later?</li>
<li>Change the offer before you change the price.</li></ol>
<h3>Habits that leak margin</h3>
<ul><li>Splitting the difference because it sounds fair.</li>
<li>Offering a discount before anyone asks.</li>
<li>Giving a second concession before the first one is answered.</li>
<li>Agreeing to a "one-time" price with no end date.</li></ul>
<p>Be honest at all times. Do not invent another buyer or a false deadline.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Malhotra, D., <a href="https://www.pon.harvard.edu/daily/negotiation-skills-daily/four-strategies-for-making-concessions" rel="noopener">Four strategies for making concessions</a>, Program on Negotiation, Harvard Law School</li>
</ul>
""",
 ["Set the target, the floor and your other choices before you talk.",
  "Trade each concession for something that saves you money or adds certainty.",
  "Change the scope or the terms before you change the price."],
 "Write three 'If you can …, then we can …' sentences for your next negotiation, with a dollar value for each side.",
 "A buyer asks for 3% off. Which answer protects your margin best?",
 ["\"If you order in full pallets, then we can do 2%.\"", "\"We can meet in the middle at 1.5%, just for today.\"", "\"We can do the 3% now and look at the terms next year.\"", "\"Our price is final, so please look for another supplier.\""], 0,
 "It gives a smaller reduction and gets a real saving back. The others give for nothing, or close the door."),

step("Surcharges, contracts, tariffs and input costs", 8, r"""
<p>Steel, freight and tariffs can move faster than your price list. Decide in advance who carries the change, and write it down.</p>
<h3>Four ways to handle a cost change</h3>
<ul><li><strong>Short validity:</strong> the quote holds for 30 days, then you price it again.</li>
<li><strong>Adjustment clause:</strong> the contract price follows a published index, up and down.</li>
<li><strong>Surcharge:</strong> a separate, temporary line for one named cost, with a rule for ending it.</li>
<li><strong>New price:</strong> best when the change looks permanent.</li></ul>
<h3>Worked example: steel up 12%</h3>
<p>Each wall bay contains CA$95 of steel. A 12% rise adds CA$11.40, so the variable cost goes from 240 to CA$251.40.</p>
<ul><li>Absorb it, and Alderpoint loses 3,000 × 11.40 = CA$34,200 a year.</li>
<li>Pass on the dollars: a price of CA$411.40 keeps the contribution at CA$160 a bay. The margin slips to 38.9%.</li>
<li>Keep the 40% margin: 251.40 ÷ 0.60 = CA$419.</li></ul>
<p>With an adjustment clause, only the steel share of the price moves. Steel is 95 ÷ 400 = 23.75% of it:</p>
<p>\[400 \times \left(0.7625 + 0.2375 \times \frac{112}{100}\right) = 411.40\]</p>
<p>Statistics Canada's guide says such a clause should name the exact index, the base period, how often the price adjusts and how index revisions are treated. You can also set a cap, a floor or a threshold.</p>
<h3>Use surcharges fairly</h3>
<p>Tie the surcharge to a real, documented cost. Tell customers before they order. Remove it when the cost returns to normal. If the charge is mandatory, it belongs in the price that you advertise to the public. Lesson 15 explains why.</p>
<h3>Contracts come first</h3>
<p>In general, you cannot raise an agreed price during a contract unless the contract allows it, or the customer agrees. An accepted quote is usually a contract too. Get any change in writing, and do not force it with threats: a change made under duress may not hold. Read the price, notice and term clauses, and ask a lawyer about anything important.</p>
<h3>Tariffs: check, then price</h3>
<p>Ask four questions about each product and each input: What is its tariff classification? Where does it originate? Who is the importer of record, the party that owes the duty? Does any relief apply? The rules changed several times in 2026, and more US changes are scheduled for 1 January 2027. The article <a href="../post/us-tariffs-2026-what-canadian-smes-need-to-know.html">US tariffs in 2026</a> gives the position in early December. Confirm current rates with a customs broker before you quote.</p>
<p>Look at the whole cost of a supplier, not only the unit price. A <a href="../post/beyond-the-unit-price-total-landed-cost-optimization-for-sme-sourcing.html">Chmltech paper on total landed cost</a> models a case where the plan with the lowest supplier prices was not the cheapest overall.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Archer, J. (2022), <a href="https://www150.statcan.gc.ca/n1/pub/62f0014m/62f0014m2022012-eng.htm" rel="noopener">Price Adjustment Guide for Contract Escalation</a>, Statistics Canada</li>
<li>BLG (2018), <a href="https://www.blg.com/en/insights/2018/07/bc-court-of-appeal-adopts-a-new-approach-to-contractual-amendments" rel="noopener">B.C. Court of Appeal adopts a new approach to contractual amendments</a> (on Rosas v. Toca, 2018 BCCA 191)</li>
</ul>
""",
 ["Choose between short validity, an index clause, a surcharge and a new price.",
  "Passing on dollars protects contribution; protecting the percentage needs a larger increase.",
  "Read the contract first, and confirm tariff rates before you quote."],
 "Find your three most unstable input costs. For each one, check whether your quotes and contracts say who carries a change.",
 "A product sells at CA$100 with a variable cost of CA$60. An input rises by CA$6. What price keeps the contribution in dollars the same?",
 ["CA$106", "CA$110", "CA$100", "CA$104"], 0,
 "106 − 66 = 40, the same as before. CA$110 would keep the 40% margin instead."),
]

M4 = [
step("Price rules and who may approve a discount", 7, r"""
<p>If every salesperson decides alone, you have as many price lists as salespeople. A short set of rules protects the margin and makes saying no easier.</p>
<h3>Rules on one page</h3>
<ol><li><strong>One price list,</strong> with a date and an owner.</li>
<li><strong>Standard discounts</strong> that any customer in the group can earn, such as the 10% trade discount or a volume step.</li>
<li><strong>Extra discounts</strong> only for a reason, and only with approval.</li>
<li><strong>A floor</strong> that needs the owner's decision.</li>
<li><strong>An end date</strong> on every exception.</li></ol>
<h3>Alderpoint's approval table</h3>
<p>The percentages are extra discounts, below the standard trade price.</p>
<table><thead><tr><th>Extra discount</th><th>Who approves</th><th>What is needed</th></tr></thead><tbody>
<tr><td>Up to 2%</td><td>Salesperson</td><td>Something in return, noted on the quote</td></tr>
<tr><td>More than 2%, up to 7%</td><td>Arjun, sales manager</td><td>Reason, trade, end date, pocket margin</td></tr>
<tr><td>More than 7%, or any price below the floor</td><td>Lena, owner</td><td>All of the above, plus the state of the order book</td></tr>
</tbody></table>
<p>The floor for standard products is a pocket margin of 35% of the pocket price. For a wall bay that is 240 ÷ 0.65, or about CA$369, a little above its full cost of CA$350. The floor for custom jobs is full cost.</p>
<h3>Testing the rule on Harbourline</h3>
<p>Today Harbourline's pocket margin is 130 ÷ 370 = 35.1%, just above the floor. Its "project" discount of CA$14 on a trade price of CA$414 is 3.4%, so it needs Arjun's approval. But it began three years ago, with no reason and no end date on file. Under the new rules, that would not pass.</p>
<p>The clinic job in lesson 6 was priced below full cost. That was Lena's decision to make, and she made it with the order book open.</p>
<h3>Make the rules work</h3>
<ul><li><strong>Answer fast.</strong> If an approval takes three days, people will go around it. Alderpoint promises an answer in four working hours.</li>
<li><strong>Show the effect.</strong> Put the pocket margin on the quote screen, not only the discount.</li>
<li><strong>Look at the bonus.</strong> A commission on sales rewards volume at any price. A commission on contribution rewards good deals. Before you change anyone's pay, get advice on employment law.</li>
<li><strong>Keep a log.</strong> Once a month, read the list of exceptions. If one repeats, change the list or stop the exception.</li></ul>
<p>Rules also help the customer. People accept a price more easily when they see that the same rule applies to everyone in the same position.</p>
""",
 ["Keep one price list, standard discounts, a floor and an end date on every exception.",
  "Match approval levels to the size of the discount and the pocket margin.",
  "Fast answers and a monthly exceptions log keep the rules alive."],
 "Draft a three-row approval table for your company. Test it on your last ten discounts: how many would have passed?",
 "Under Alderpoint's rules, a salesperson wants 5% off the trade price. The pocket margin would still be 38%. Who approves?",
 ["The sales manager", "The salesperson", "The owner", "Nobody, as it is above the floor"], 0,
 "5% is above the salesperson's 2% and within the sales manager's 7%. The price stays above the 35% floor, so the owner is not needed."),

step("Track price, volume, cost and mix", 8, r"""
<p>Margin moves for four reasons: price, volume, cost and mix. If you do not separate them, you may fix the wrong one.</p>
<h3>Four effects in one table</h3>
<p>Alderpoint compares wall bays in two quarters, before and after the price increase:</p>
<table><thead><tr><th></th><th>Before</th><th>After</th></tr></thead><tbody>
<tr><td>Bays sold</td><td>750</td><td>720</td></tr>
<tr><td>Average price, after discounts and rebates (CA$)</td><td>400</td><td>414</td></tr>
<tr><td>Variable cost (CA$)</td><td>240</td><td>244</td></tr>
<tr><td>Total contribution (CA$)</td><td>120,000</td><td>122,400</td></tr>
</tbody></table>
<ul><li><strong>Volume:</strong> (720 − 750) × 160 = −4,800</li>
<li><strong>Price:</strong> 720 × (414 − 400) = +10,080</li>
<li><strong>Cost:</strong> 720 × (240 − 244) = −2,880</li>
<li><strong>Total:</strong> +2,400, which matches 122,400 − 120,000</li></ul>
<h3>What it tells Lena</h3>
<p>The price went up by CA$14, not by the planned CA$20. So <strong>price realization</strong> is 14 ÷ 20 = 70%. About CA$4 of the gap is the 2% trade agreed with Harbourline. The other CA$2 leaked through open quotes, exceptions and invoices still at the old price. Cost also moved. Without the split, the team would see "+2,400" and conclude that very little had happened.</p>
<h3>The fourth effect: mix</h3>
<p>Mix appears when you compare more than one product. Suppose bays earn 40% and custom jobs about 55%. A quarter with CA$200,000 of each contributes 80,000 + 110,000 = CA$190,000. If sales stay at CA$400,000 but bays grow to 280,000, contribution falls to 112,000 + 66,000 = CA$178,000. No price changed and no cost changed. The mix alone took CA$12,000.</p>
<p>The article <a href="../post/gross-margin-bridge-for-smes.html">Gross margin bridge</a> does this for a whole company. It works from gross margin and an average price increase, so its steps differ slightly from this per-unit method. Choose one method and keep it.</p>
<h3>A monthly habit</h3>
<p>Alderpoint looks at one page a month:</p>
<ul><li>Average price and pocket margin of the main products.</li>
<li>Price realization after an increase.</li>
<li>Contribution by customer group.</li>
<li>Number and value of exceptions.</li>
<li>Quotes won and lost, with the reason.</li></ul>
<p>A falling win rate with a rising margin is not always bad. Look at total contribution before you react. The figure shows the monthly loop.</p>
""",
 ["Split each margin change into price, volume, cost and mix before you act.",
  "Price realization compares the increase you received with the one you planned.",
  "Review one page every month, and judge by total contribution."],
 "Take one product and two quarters. Calculate the volume, price and cost effects, and check that they add up to the total change.",
 "A company planned a CA$10 increase. The average price after discounts and rebates rose by CA$6. What is the price realization?",
 ["60%", "40%", "6%", "160%"], 0,
 "6 ÷ 10 = 60%. The other 40% leaked through exceptions, old quotes or billing."),

step("Common mistakes and Canadian legal limits", 8, r"""
<p>Most pricing mistakes cost money. A few can break the law. This lesson covers both.</p>
<h3>Six common mistakes</h3>
<ol><li>Mixing up markup and margin.</li>
<li>Costing labour at the wage instead of the full cost of a chargeable hour.</li>
<li>Waiting years, then asking for a large increase.</li>
<li>Copying a competitor's price without knowing what it includes.</li>
<li>Giving discounts with no reason and no end date.</li>
<li>Chasing volume that needs a new van, shift or machine.</li></ol>
<h3>What the Competition Act limits</h3>
<table><thead><tr><th>Topic</th><th>In plain words</th></tr></thead><tbody>
<tr><td>Agreements between competitors (section 45)</td><td>It is a crime to agree with a competitor to fix or raise prices, to divide customers or areas, or to limit supply. Nothing has to be in writing: a court can infer an agreement from circumstantial evidence. The maximum penalty is 14 years in prison, a fine set by the court, or both.</td></tr>
<tr><td>Drip pricing (sections 52 and 74.01)</td><td>Do not promote a price to the public that people cannot get because of mandatory fees added later. Only amounts that a law imposes on the buyer, such as sales tax, may be left out.</td></tr>
<tr><td>Sale claims (section 74.01)</td><td>A "regular" price must be real. You must be able to prove one of two things: you sold a substantial volume at that price or higher within a reasonable period, or you recently offered it in good faith for a substantial time. The Bureau looks for more than half of sales, usually within a year.</td></tr>
<tr><td>Advertised price (section 74.05)</td><td>With some exceptions, do not charge more than the price you advertise.</td></tr>
<tr><td>Resale prices (section 76)</td><td>You may suggest a price to your dealers. Make it clear that they are free to set their own, and that they will not suffer if they do. Pressure to keep prices up, or refusing to supply a dealer because its prices are low, can be challenged if it harms competition.</td></tr>
</tbody></table>
<p>For misleading price claims, the civil penalty for a company can be up to CA$10 million (CA$15 million for a repeat), or three times the benefit it gained if that is more. If the benefit cannot be worked out, the limit can be based on 3% of worldwide revenue. Misleading the public knowingly or recklessly can be a crime. Similar prices in a market are not proof of a crime. The agreement is the problem.</p>
<h3>If a competitor raises prices with you</h3>
<p>Say clearly that you set your own prices, end the conversation, note what happened, and call a competition lawyer. If you had already planned an increase, keep the dated record of your own decision and get advice before you announce it. Do the same at a trade association lunch. Silence can look like agreement.</p>
<h3>Selling to consumers in B.C.</h3>
<p>Extra provincial rules apply. Since 1 August 2026, many consumer contracts, including online sales, need more information before purchase, such as an itemized price and the total cost.</p>
<p>This is a summary, not the law. Confirm the current text at Justice Canada or the Competition Bureau, and ask a lawyer about your own case.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Justice Canada, Competition Act, <a href="https://laws-lois.justice.gc.ca/eng/acts/C-34/section-45.html" rel="noopener">section 45</a>, <a href="https://laws-lois.justice.gc.ca/eng/acts/C-34/section-52.html" rel="noopener">section 52</a>, <a href="https://laws-lois.justice.gc.ca/eng/acts/C-34/section-74.01.html" rel="noopener">section 74.01</a>, <a href="https://laws-lois.justice.gc.ca/eng/acts/C-34/section-76.html" rel="noopener">section 76</a> and <a href="https://laws.justice.gc.ca/eng/acts/C-34/page-12.html" rel="noopener">sections 74.05 and 74.1</a></li>
<li>Competition Bureau, <a href="https://competition-bureau.canada.ca/en/node/662" rel="noopener">Drip pricing</a>, <a href="https://www.canada.ca/en/competition-bureau/news/2025/11/businesses-make-sure-your-black-friday-deals-are-real.html" rel="noopener">Sale claims</a>, <a href="https://competition-bureau.canada.ca/en/node/129" rel="noopener">Price maintenance</a> and <a href="https://competition-bureau.canada.ca/en/node/26" rel="noopener">Retail gasoline prices</a> (why similar prices alone do not prove price-fixing)</li>
<li>Consumer Protection BC, <a href="https://www.consumerprotectionbc.ca/?p=21875" rel="noopener">Changes to B.C. consumer protection laws</a></li>
</ul>
""",
 ["Most losses come from simple errors in cost, margin and discount habits.",
  "Never agree with a competitor on prices, customers or supply, even informally.",
  "Show mandatory fees in the advertised price, and keep proof of every regular price."],
 "Check one public price on your website or flyer. Does it include every mandatory fee? Could you prove the regular price behind each sale claim?",
 "Alderpoint's website shows a shelf at CA$150. At checkout, every buyer must also pay a CA$12 handling fee. What should Alderpoint do?",
 ["Advertise CA$162 before sales tax", "Mention the fee in the terms page only", "Rename the fee as an environmental charge", "Show the fee in small print beside the cart button"], 0,
 "The fee is mandatory and no law imposes it on the buyer, so the advertised price must include it."),

step("Your one-page pricing plan", 10, r"""
<p>You now have the parts of a sound pricing system. This last lesson puts them on one page that you can share and review.</p>
<h3>Fill in the page</h3>
<p>Copy the table and complete the right-hand column for one product line. The middle column shows Alderpoint's answers.</p>
<table><thead><tr><th>Section</th><th>Alderpoint example</th><th style="width:36%">Your business</th></tr></thead><tbody>
<tr><td>1. Product and customers</td><td>Wall bays; trade customers and direct online buyers</td><td></td></tr>
<tr><td>2. Costs per unit</td><td>Variable CA$240; full cost CA$350</td><td></td></tr>
<tr><td>3. Value and next best choice</td><td>Next best CA$390; value about CA$450</td><td></td></tr>
<tr><td>4. Price today</td><td>List CA$460; average CA$400 after discounts and rebates</td><td></td></tr>
<tr><td>5. Planned change</td><td>+5% from 1 April; can lose up to 333 bays</td><td></td></tr>
<tr><td>6. Largest customer</td><td>Harbourline: pocket margin 35.1% before the increase; two scheduled deliveries a month in exchange for 2%</td><td></td></tr>
<tr><td>7. Floor and approvals</td><td>35% pocket margin; 2%, 7%, then owner</td><td></td></tr>
<tr><td>8. Cost changes</td><td>30-day quotes; steel clause in long contracts</td><td></td></tr>
<tr><td>9. Legal check</td><td>No contact with competitors on price; fees shown up front</td><td></td></tr>
<tr><td>10. Tracking</td><td>One page a month; Arjun owns price, Marta owns cost</td><td></td></tr>
<tr><td>11. Next review</td><td>Three months after the start date, then twice a year</td><td></td></tr>
</tbody></table>
<h3>Test it before you use it</h3>
<ul><li>Do sales, operations and the bookkeeper agree on the cost figures?</li>
<li>Does the plan still work if your largest customer says no?</li>
<li>Can a new salesperson find the right price in two minutes?</li>
<li>Has your accountant looked at the costs, and your lawyer at the contracts?</li></ul>
<h3>Your first 30 days</h3>
<ol><li>Week 1: calculate full cost and contribution for your top five products.</li>
<li>Week 2: build the waterfall for your three largest customers.</li>
<li>Week 3: write the approval table and set the floor.</li>
<li>Week 4: choose one price change, check break-even and plan the message.</li></ol>
<p>Start with one product line. A simple plan that people use beats a perfect one in a drawer.</p>
<h3>Where to go next</h3>
<ul><li><strong>Business Basics for Owners: Cash, Costs, Strategy and Sales:</strong> financial statements, cash flow, break-even and the sales pipeline.</li>
<li><strong>Business Strategy and Annual Planning for SMEs:</strong> choose which customers and products to grow.</li>
<li><strong>Data and Dashboards for SMEs:</strong> turn your monthly margin page into a dashboard.</li>
<li><strong>Sales and Operations Planning (S&amp;OP) for SMEs:</strong> balance demand and capacity, so you know when you are quiet and when you are full.</li></ul>
<p>The free <a href="../financial-health-toolkit">Financial Health and Cash Toolkit</a> covers the cash side: your cash cycle, key ratios and a 13-week forecast.</p>
""" + NOTE,
 ["One page is enough for costs, value, price, floor, approvals and tracking.",
  "Test the plan against the loss of your largest customer.",
  "Start with one product line and review it at least twice a year."],
 "Complete the right-hand column for one product line this week. Then book 45 minutes with sales, operations and your bookkeeper to check it.",
 "Which review date for a new price fits the plan in this lesson?",
 ["Three months after the start, then twice a year", "Only when a large customer complains about it", "Every day, with a new price each morning", "At year-end, when the accountant closes the books"], 0,
 "Three months gives enough invoices to judge the change, and regular reviews keep the next increase small."),
]

SCEN = dict(
 start="size",
 curve_title="Margin outlook, next 12 weeks", curve_from_start=True, curve_start="now",
 curve_you="Your price increase", curve_ref="A well-run increase", outcome_label="Outcome · after the new price starts",
 meters=[dict(key="adoption", label="Margin outlook", unit="%", start=40, floor=10),
         dict(key="trust", label="Trust and reputation", unit="/100", start=45)],
 nodes={
  "size": dict(week="Week 0", title="How much, and for whom?",
   text="Steel and coating have pushed the cost of a wall bay from CA$225 to CA$240, and the price has not moved for 18 months. Lena, the owner, asks for your proposal. Harbourline Home buys 1,440 of the 3,000 bays.",
   choices=[
    dict(label="Raise by 12% at once, to make up for the lost months.", next="call", fx=dict(adoption=-6, trust=-9),
         why="Past losses are gone. At CA$448, the average price takes almost all of the CA$450 value estimate, so buyers have little reason left to choose Alderpoint."),
    dict(label="Raise by 5%, check break-even, and plan Harbourline as a separate case.", next="call", fx=dict(adoption=10, trust=6),
         why="It recovers the lost dollars, up to 333 bays can go, and the largest risk gets its own plan."),
    dict(label="Hold the price for another year, so that nobody leaves.", next="call", fx=dict(adoption=-10, trust=1),
         why="It feels safe, but costs CA$45,000 a year, and the next increase will have to be bigger."),
   ]),
  "call": dict(week="Week 1", title="A call from a competitor",
   text="Lena settles on 5% from 1 April. She signs and dates a note of her reasons. Then the owner of another shelving company phones you. \"Steel is killing us both. We go up 7% on 1 May. If you do the same, nobody gets hurt.\"",
   choices=[
    dict(label="Say that sounds sensible, but put nothing in writing.", next="tell", fx=dict(adoption=-12, trust=-16),
         why="A spoken agreement to raise prices is still an agreement. It can be a crime under section 45 of the Competition Act."),
    dict(label="Stay friendly, make no promise, and mention your own planned date.", next="tell", fx=dict(adoption=-9, trust=-12),
         why="Sharing future prices with a competitor can be used as evidence of an agreement. A friendly tone does not help."),
    dict(label="Say you set your own prices, end the call, write a note and call a lawyer.", next="tell", fx=dict(adoption=9, trust=9),
         why="Clear and quick. Lena's dated note shows that she decided before the call. The lawyer should confirm the next steps before the increase is announced."),
   ]),
  "tell": dict(week="Week 2", title="Telling customers",
   text="The lawyer has reviewed Lena's dated note and the call, and Lena goes ahead with her own plan. Harbourline's supply agreement asks for 60 days' written notice. Some customers hold open quotes at the old price.",
   choices=[
    dict(label="Call the largest buyers, then send a short letter with the reason and a date after the notice period. Honour open quotes.", next="push", fx=dict(adoption=10, trust=10),
         why="Customers hear it from a person, the contract is respected, and promises are kept."),
    dict(label="Put the new price on the next invoices and explain if anyone asks.", next="push", fx=dict(adoption=-9, trust=-13),
         why="This breaks the notice clause and surprises people. Expect disputes and unpaid invoices."),
    dict(label="Email everyone tonight: 5% in two weeks, and open quotes are cancelled.", next="push", fx=dict(adoption=-6, trust=-10),
         why="Two weeks is less than Harbourline's 60 days, and cancelling valid quotes breaks your word."),
   ]),
  "push": dict(week="Week 5", title="Harbourline pushes back",
   text="Harbourline's buyer writes: \"Cancel the increase or we move all 1,440 bays to another supplier.\" The bays bring in CA$187,200 of pocket margin a year. You know that split deliveries to Harbourline cost CA$14,400 a year.",
   choices=[
    dict(label="Cancel the increase for Harbourline, and keep it for all the others.", next="check", fx=dict(adoption=-9, trust=-2),
         why="The largest customer keeps the old price for nothing in return, and learns that a threat works."),
    dict(label="Ask what the other offer includes. Hold CA$420, and offer 2% off for two scheduled deliveries a month.", next="check", fx=dict(adoption=11, trust=9),
         why="A real trade: 2% costs CA$12,096, and ending the extra trips saves CA$14,400. It is within the sales manager's limit."),
    dict(label="Reply that the price is final and they are free to leave.", next="check", fx=dict(adoption=-7, trust=-8),
         why="It risks CA$187,200 a year to avoid one conversation. Firm is good. Closing the door is not."),
   ]),
  "check": dict(week="Week 12", title="One week after the start date",
   text="The first invoices are out. Leaving Harbourline aside, the average bay price has gone up by only CA$9 of the planned CA$20. Lena asks what you will do.",
   choices=[
    dict(label="Report that the increase is done, since most customers accepted it.", next=None, fx=dict(adoption=-8, trust=0),
         why="More than half of the increase never reached the invoices. Nobody will look again unless you do."),
    dict(label="Announce a second increase now, to make up the difference.", next=None, fx=dict(adoption=-6, trust=-10),
         why="It punishes the customers who already pay the new price, and leaves the leak open."),
    dict(label="List every bay still sold at the old price, with the reason, the approver and an end date, and check invoices weekly.", next=None, fx=dict(adoption=9, trust=5),
         why="Some gaps are honest, such as open quotes. The rest are exceptions or billing errors that you can close."),
   ]),
 },
 endings=[
  dict(min=78, title="The increase holds", text="The new price reaches the invoices, Harbourline stays on better terms, and the margin recovers. The monthly page will show it early if the price starts to leak again."),
  dict(min=45, title="Half a result", text="Part of the increase arrived. Some customers pay the new price and some do not, and the difference has no good reason. Clean up the exceptions before the next review."),
  dict(min=0, title="Margin still leaking", text="The price list changed, but the money did not follow, and trust has suffered. Go back to the size of the change, the notice and the trade, then try again."),
 ],
 note="A teaching simulation: the effects are illustrative, not measured values. It is not legal advice.",
)

course = dict(
 id="pricing-and-profit-margins",
 title="Pricing and Profit Margins for SMEs",
 tagline="Know your real costs, set prices with confidence and keep more of every sale, with simple numbers you can check.",
 summary=("Learn to cost a job, set a fair price, plan a price increase and stop discounts from draining profit. Free beginner course for small and mid-sized firms. "
          "You will separate fixed, variable and step costs, calculate the full cost of a job and your lowest acceptable price, and work out how much volume a price change "
          "can lose or must gain. You will follow a price from the list to your pocket, see which customers really earn money, plan and announce an increase, negotiate with "
          "trades instead of gifts, and handle surcharges and tariffs. You will also learn the main Canadian legal limits on pricing, and finish with a one-page pricing plan. "
          "A fictional Vancouver shelving manufacturer runs through every module."),
 audience=["Owners and general managers of small and mid-sized businesses",
           "Sales managers and salespeople who quote or give discounts",
           "Estimators and operations managers who work out job costs",
           "Office managers and bookkeepers who look after price lists and invoices"],
 outcomes=["Explain how price, volume and costs change profit",
           "Calculate the full cost of a job and the lowest acceptable price",
           "Work out the break-even volume for a price increase or a discount",
           "Find the pocket price and the cost to serve of a customer",
           "Plan, announce and negotiate a price increase without giving margin away",
           "Set discount rules, track margin and respect the main Canadian legal limits"],
 modules=[
  dict(title="Pricing Foundations", summary="What price does for profit, three kinds of margin, which cost matters when, and three ways to set a price.", steps=M1),
  dict(title="Costs, Quotes and Break-even", summary="Full job cost, minimum price, break-even volume for a price change, and the way from list price to pocket price.", steps=M2),
  dict(title="Pricing in Practice", summary="Customer profitability, planning an increase, negotiating with trades, and handling surcharges, contracts and tariffs.", steps=M3),
  dict(title="Keep the Margin", summary="Discount rules, margin tracking, common mistakes, Canadian legal limits and a one-page pricing plan.", steps=M4),
 ],
 labs=[
  dict(id="pm2-cost-types", type="classify", title="Which kind of cost is it?", after_step=4,
       intro="Alderpoint Shelving (the course's fictional company) must decide on extra wall bay orders for the next three months. Sort each cost for that decision, then check your answers.",
       config=dict(categories=["Variable", "Fixed", "Step", "Sunk"], items=[
        dict(text="Sheet steel cut for each bay.", answer=0, why="More bays need more steel, so it rises with each unit."),
        dict(text="Rent for the workshop, on a five-year lease.", answer=1, why="The rent is the same whether the shop makes 600 or 750 bays this quarter."),
        dict(text="A second delivery van, needed once deliveries pass about 60 a week.", answer=2, why="It is flat up to the limit, then jumps by the full cost of a van."),
        dict(text="CA$3,500 paid last year for drawings of a product that was cancelled.", answer=3, why="The money is gone. No decision about bays can bring it back."),
        dict(text="Powder coating, charged per bay by an outside shop.", answer=0, why="The supplier charges for each piece, so the cost follows volume."),
        dict(text="Regular pay of the shop crew, who have free hours and are paid either way.", answer=1, why="For the next three months, their regular pay does not change with an extra order. Overtime would be different."),
        dict(text="A second shift lead, needed only if orders pass what one shift can make.", answer=2, why="Nothing until one shift is full, then a whole extra salary."),
        dict(text="Cardboard and wrapping for each bay.", answer=0, why="Each bay uses its own packaging."),
        dict(text="The office manager's salary.", answer=1, why="It does not move with a few more or fewer orders."),
        dict(text="Last spring's trade show booth fee, already paid.", answer=3, why="It was spent before this decision and stays the same whatever you choose."),
       ])),
  dict(id="pm2-price-volume", type="calc", title="Price change calculator", after_step=8,
       intro="Test a price change on one product. The starting numbers are Alderpoint's wall bay from lesson 7. Replace them with your own.",
       config=dict(calc="price_volume", note=("Use average prices after discounts and rebates, before sales tax. Variable cost means the costs that rise with each unit. "
        "If your cost per unit does not change, enter the same cost twice. For a discount, enter a new price below the current one. "
        "The result assumes that fixed costs stay the same, so add any overtime, second van or extra shift yourself. The expected volume is your own estimate. "
        "A planning aid, not financial advice."))),
  dict(id="pm2-increase-sim", type="scenario", title="Lead a price increase", after_step=14,
       intro="You help Lena, the owner of Alderpoint Shelving, through a price increase on wall bays. Make five decisions and watch the margin and your reputation.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="bars", title="Profit effect of a 1% improvement", caption="Alderpoint's numbers. Each bar shows how much operating profit grows when one lever improves by 1% and the others stay the same.",
       config=dict(unit="percent", total=False, items=[dict(label="Price", value=17.6, highlight=True), dict(label="Volume", value=9.7), dict(label="Fixed costs", value=8.7), dict(label="Variable costs", value=7.9)],
        note="Operating profit of CA$272,000 on sales of CA$4,800,000. It assumes that volume does not react to the price.")),
  dict(step=5, type="stack", title="What the clinic job's price must cover", caption="Click each layer, from the bottom up. The layers add up to CA$7,500.",
       config=dict(top_label="Price CA$7,500", hint="If the price is too low, profit disappears first, and then overhead goes unpaid.", layers=[
        dict(label="Variable costs", text="CA$3,390: materials, powder coating, packaging and delivery."),
        dict(label="Crew", text="CA$1,350: 30 chargeable hours at CA$45, not at the CA$30 wage."),
        dict(label="Machines", text="CA$360: 6 machine hours at CA$60."),
        dict(label="Overhead", text="CA$1,500: 30 hours at CA$50 for rent, insurance, sales and office."),
        dict(label="Target profit", text="CA$900: 12% of the price.")])),
  dict(step=8, type="flow", title="Harbourline's price waterfall", caption="Click each step, from the list price to the pocket price of one wall bay.",
       config=dict(steps=[
        dict(label="List", text="CA$460 on the price list."),
        dict(label="Trade", text="Trade discount: 10%, or CA$46, leaves CA$414."),
        dict(label="Project", text="Project discount: CA$14 more, with no reason on file, leaves CA$400 on the invoice."),
        dict(label="Rebate", text="3% of the invoice at year-end, CA$12, leaves CA$388."),
        dict(label="Early pay", text="Early-payment discount: 2% of the invoice, CA$8, leaves CA$380."),
        dict(label="Extra trips", text="Split deliveries cost CA$10 a bay and leave CA$370."),
        dict(label="Pocket", text="CA$370 is what Alderpoint keeps. Minus CA$240 of variable cost, the pocket margin is CA$130.")])),
  dict(step=10, type="timeline", title="A price increase in four phases", caption="Click each phase. The dates fit a customer with 60 days' notice; your contracts may differ.",
       config=dict(phases=[
        dict(label="Weeks 1–2", title="Prepare", items=["Update costs and break-even", "Read contracts and notice terms", "List the largest customers"]),
        dict(label="Weeks 3–4", title="Decide", items=["Set the change by customer group", "Agree on trades and floors", "Brief sales and the office"]),
        dict(label="Week 5", title="Announce", items=["Call the largest customers", "Send the letter with date and reason", "Honour open quotes"]),
        dict(label="Week 14 on", title="Start and check", items=["Update the list and the system", "Check the first invoices", "Track price realization"])])),
  dict(step=11, type="compare", title="Giving a discount or making a trade", caption="Switch between the two answers to Harbourline's request for a lower price.",
       config=dict(left=dict(title="Giving", points=["5% off, or CA$21 a bay", "Costs CA$30,240 a year", "Nothing changes in return", "The buyer learns to ask again"]),
                   right=dict(title="Trading", points=["2% off, or CA$8.40 a bay", "Costs CA$12,096 a year", "Two scheduled deliveries a month save CA$14,400", "Reviewed every quarter"]))),
  dict(step=14, type="cycle", title="The monthly margin loop", caption="Click each stage. One hour a month is enough for a small company.",
       config=dict(center="Margin", stages=[
        dict(label="Collect", text="Units, average price after discounts and rebates, and variable cost."),
        dict(label="Split", text="Separate the change into price, volume, cost and mix."),
        dict(label="Explain", text="Find the customers, products and exceptions behind it."),
        dict(label="Decide", text="Choose one or two actions, each with an owner and a date."),
        dict(label="Check", text="Look at the next invoices to see whether the action worked.")])),
 ],
 exam=[
  E("Why does a small price increase often raise profit so much?", ["Most costs stay the same when the price changes", "Customers usually buy more units after an increase", "Fixed costs fall when the price goes up", "Suppliers lower their prices at the same time"], 0, "The extra money has almost no cost against it, so it goes to profit."),
  E("A shop adds 40% to its cost and calls it a 40% margin. What is its real margin on price?", ["About 29%", "Exactly 40%", "About 67%", "About 60%"], 0, "Cost 100, price 140: 40 ÷ 140 = 28.6%. A 40% margin needs a price of 100 ÷ 0.60 = 166.67."),
  E("Which figure is best for judging a one-time special order?", ["Contribution from that order", "Average gross margin of last year", "Net profit of the whole company", "Total sales value of the order"], 0, "Contribution shows what the order adds after the costs that it causes."),
  E("A delivery van handles up to 60 trips a week. At 61 trips, a second van is needed. What kind of cost is the second van?", ["A step cost", "A sunk cost", "A variable cost that rises with each trip", "A fixed cost at any number of trips"], 0, "The cost is flat until the limit, then jumps."),
  E("In value-based pricing, where does the estimate start?", ["The price of the customer's next best choice", "Your own full cost, with a target profit added on", "The lowest price that any competitor offers", "The price that you charged last year"], 0, "Start from the alternative, then add and subtract the differences that matter to the customer."),
  E("A worker is paid for 2,080 hours, but only 1,600 go into customers' jobs. Which hours should set the hourly cost in quotes?", ["1,600, so that jobs pay for all the time", "2,080, because that is what the payroll shows", "1,840, as the average of the two figures", "Neither, because labour is part of overhead"], 0, "Only chargeable hours bring in money, so they must carry the full yearly cost."),
  E("A job has a full cost of CA$4,400. The target margin is 12%. What is the price?", ["CA$5,000", "CA$4,928", "CA$4,840", "CA$5,280"], 0, "4,400 ÷ 0.88 = 5,000. Adding 12% to cost gives 4,928, which is too low."),
  E("In a quiet month, a buyer offers CA$1,800 for a job. Variable costs are CA$1,200 and full cost is CA$2,300. The crew has free hours. What does accepting do?", ["It adds CA$600 of contribution this month", "It loses CA$500 of cash this month", "It adds CA$1,800 of profit this month", "It changes nothing, as the crew is already paid"], 0, "1,800 − 1,200 = 600 toward fixed costs. It is a short-term choice, not a standard price."),
  E("The shop is full. A new job would push out work that contributes CA$900. How should this affect the quote?", ["Add the CA$900 to the job's variable costs", "Take CA$900 off, to win the job quickly", "Ignore it, because it is not on an invoice", "Add it only if the customer asks for a rush"], 0, "Lost contribution is an opportunity cost, so it raises the lowest sensible price. Do not add it to full cost, or you count overhead twice."),
  E("A product sells at CA$80 with a variable cost of CA$60. Sales are 1,000 units. After a cut to CA$75, how many units give the same contribution?", ["1,333", "1,067", "1,250", "1,050"], 0, "Before: 20 × 1,000 = 20,000. After: 75 − 60 = 15 a unit. 20,000 ÷ 15 = 1,333."),
  E("The same product goes from CA$80 to CA$85, with a variable cost of CA$60 and 1,000 units. How many units could be lost before contribution falls below today's level?", ["200", "250", "59", "50"], 0, "20,000 ÷ 25 = 800 units, so up to 200 can be lost."),
  E("An invoice price is CA$500. The rebate is 4%, the payment discount is 2% (both on the invoice) and extra freight costs CA$15. What is the pocket price?", ["CA$455", "CA$470", "CA$485", "CA$440"], 0, "500 − 20 − 10 − 15 = 455."),
  E("A customer asks to pay in 90 days instead of 30, at the same price. What is this, in effect?", ["A price cut, because waiting for money costs you", "A neutral change, because the invoice is the same", "A benefit, because the receivable is larger", "A tax matter that only the accountant handles"], 0, "You finance the customer for 60 more days, and that has a cost."),
  E("Your largest customer has a lower margin percentage than most, but brings the most dollars after cost to serve. What should you do first?", ["Look for ways to cut the cost of serving it", "End the contract to lift the average margin", "Give it a bigger rebate to protect the volume", "Stop measuring it, as the dollars are good"], 0, "Reduce the cost first. Losing the customer would take away the most dollars."),
  E("A supply contract fixes the price until June and has no adjustment clause. Your steel cost rises in March. What is the right first step?", ["Read the contract, then ask the customer to discuss it", "Add a surcharge to the next invoice without notice", "Stop deliveries until the customer accepts the new price", "Lower the steel thickness and keep the price as it is"], 0, "In general, an agreed price holds unless the contract allows a change or the customer agrees."),
  E("A product costs CA$70 and sells for CA$100. An input rises by CA$7. Which price keeps the 30% margin?", ["CA$110", "CA$107", "CA$100", "CA$114"], 0, "77 ÷ 0.70 = 110. A price of 107 keeps the CA$30 but not the 30%."),
  E("Two company owners meet at an industry lunch. One suggests that both raise prices by 4% in May. What should the other do?", ["Refuse clearly, leave the talk and get legal advice", "Agree in words, but keep it out of any email", "Say nothing at lunch, and then raise prices by 4% in May", "Suggest 3% instead, so that it looks different"], 0, "An agreement between competitors on price can be a crime in Canada. A clear refusal and a record protect you."),
  E("A store advertises \"Was CA$300, now CA$200\". It never sold the item at CA$300 and never seriously offered it at that price. What is the problem?", ["The regular price is not genuine", "The discount is larger than the law allows", "Sale prices must end within 30 days in Canada", "The store has to show its cost beside the price"], 0, "A regular price needs real sales, or a real offer in good faith for a substantial time."),
  E("After a planned increase of CA$12, the average price rose by only CA$9. What is the price realization?", ["75%", "25%", "133%", "9%"], 0, "9 ÷ 12 = 75%. Look for exceptions, old quotes and billing errors behind the rest."),
  E("Units fell from 100 to 90, price rose from CA$50 to CA$54, and variable cost stayed at CA$30. What was the price effect, using the new volume?", ["+CA$360", "+CA$400", "−CA$200", "+CA$160"], 0, "90 × 4 = 360. The volume effect is −10 × 20 = −200, so the total change is +160."),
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
course["labs"].append(CASE)
course["time_text"] = "4 to 7 h"
course["workbook"] = dict(href="assets/downloads/Chmltech_Pricing_Margin_Workbook.xlsx", label="Pricing and Margin Workbook")

if __name__ == "__main__":
    write(course, "pricing-margins", __file__, lengths=True, shuffle_seed=2101, links=True)
