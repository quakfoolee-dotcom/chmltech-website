"""Source for content/courses/business-strategy.json (run: python3 content/courses/src/business_strategy.py).

Business Strategy and Annual Planning for SMEs. Draft V4, deep version (Dec 2026).
Case company: Fernhollow Foods (fictional). All case numbers are invented and were recomputed in Python (see the author's report).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write
from business_strategy_deep import DEEP, PRACTICE, CASE, EXTRA, EXISTING_MODULE

M1 = [
step("What strategy is, and what it is not", 7, r"""
<p>Ask five managers for the company's strategy and you may hear "grow 10%", "better service" and "a new website". None of these is a strategy. This lesson gives you a working definition and a quick test.</p>
<h3>Strategy is a set of choices</h3>
<p>A <strong>strategy</strong> is a small set of linked choices: which customers you serve, with what, how you win them, and what you give up to do it well. The last part matters most. Michael Porter's 1996 article "What Is Strategy?" argues that a strategy needs <strong>trade-offs</strong>: choosing one way of competing makes another way harder, so a rival cannot easily do both.</p>
<p>Costco is a clear example. It limits its range to about 4,000 products and caps its markup. It gives up choice and extra margin to win on price and trust. Our <a href="../post/costco-case-study-4000-products-and-a-capped-markup">Costco case study</a> tells that story.</p>
<h3>Four things people mix up</h3>
<table><thead><tr><th>Term</th><th>What it is</th><th>Example</th></tr></thead><tbody>
<tr><td>Strategy choice</td><td>Where you compete, how you win, what you give up</td><td>Focus on independent cafés and bakeries, not on home delivery</td></tr>
<tr><td>Goal</td><td>A result you want by a date</td><td>Operating profit of CA$800,000 in 2029</td></tr>
<tr><td>Tactic</td><td>An action that carries out a choice</td><td>Send sample packs to 60 cafés in February</td></tr>
<tr><td>Operational fix</td><td>Doing existing work better, whatever the strategy</td><td>Cut picking errors with a barcode check</td></tr>
</tbody></table>
<p>All four are useful. But better operations alone rarely keep you ahead, because competitors can copy good practice. Use this test: <strong>could a sensible competitor choose the opposite?</strong> Nobody chooses "bad service", so "good service" is not a strategy.</p>
<h3>The company in this course</h3>
<p>We follow <strong>Fernhollow Foods</strong>, a fictional specialty food distributor near Vancouver with 40 staff and CA$16.0 million in yearly sales. National distributors are adding specialty ranges, and profit is thin. Four people do the planning: Anneke Vos (owner and general manager), Kwame Boateng (operations), Leila Haddad (sales) and Rosa Delgado (finance).</p>
<p>If vision and SWOT are new to you, take <a href="../challenge-page/business-basics-for-owners">Business Basics for Owners</a> first. This course goes further: numbers, options and a yearly plan. It is general education, not financial, tax or legal advice.</p>
<h3>Sources</h3>
<ul class="sources"><li>Porter, M. E. (1996), <a href="https://www.vumc.org/faculty/sites/vumc.org.faculty/files/public_files/What%20is%20Strategy.pdf" rel="noopener">What Is Strategy?</a>, <em>Harvard Business Review</em>, November–December</li>
<li>Rumelt, R. (2011), <a href="https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/the-perils-of-bad-strategy" rel="noopener">The perils of bad strategy</a>, <em>McKinsey Quarterly</em> (on mistaking goals for strategy)</li></ul>
""", ["A strategy is a few linked choices about where you compete, how you win and what you give up.",
      "Goals, tactics and operational fixes are useful, but they are not the strategy.",
      "Test: if no sensible competitor would choose the opposite, it is not a strategic choice."],
 "Write your company's strategy in two sentences. Then underline what you have chosen to give up. If nothing is underlined, there is no trade-off yet.",
 "Which statement is a strategic choice?",
 ["Serve only independent cafés, and turn down chains", "Increase total yearly sales by 12% before December", "Give every customer friendly and professional service", "Replace the old forklift before the busy summer season"], 0,
 "It names a customer group and gives something up. The others are a goal, a wish that nobody would oppose, and an operational fix."),

step("Facts first: where your profit really comes from", 8, r"""
<p>Good choices start with facts. The first fact to find is which customers really earn your profit. The answer often surprises people, because the sales report hides it.</p>
<h3>From sales to customer contribution</h3>
<p><strong>Gross margin</strong> is sales minus the cost of the goods. It misses a lot: small deliveries, rush orders, returns, long phone calls. The cost of these activities is the <strong>cost to serve</strong>. In this course, <strong>customer contribution</strong> means gross margin minus cost to serve. It is what each customer group leaves to pay for the shared overhead and then profit. (It is not the same as contribution margin in Business Basics, which is price minus variable costs. Cost to serve also includes costs that are partly fixed, such as drivers and trucks, so it does not all disappear when a customer leaves.)</p>
<h3>Fernhollow's numbers</h3>
<p>Rosa splits last year's results by customer group (thousands of CA$):</p>
<table><thead><tr><th>Group</th><th>Sales</th><th>Gross margin</th><th>Cost to serve</th><th>Customer contribution</th><th>% of sales</th></tr></thead><tbody>
<tr><td>Independent grocers</td><td>5,000</td><td>1,400</td><td>700</td><td>700</td><td>14%</td></tr>
<tr><td>Cafés and bakeries</td><td>3,000</td><td>960</td><td>420</td><td>540</td><td>18%</td></tr>
<tr><td>Restaurants</td><td>4,000</td><td>1,040</td><td>880</td><td>160</td><td>4%</td></tr>
<tr><td>One regional chain</td><td>4,000</td><td>720</td><td>320</td><td>400</td><td>10%</td></tr>
<tr><td><strong>Total</strong></td><td>16,000</td><td>4,120</td><td>2,320</td><td>1,800</td><td>11.3%</td></tr>
</tbody></table>
<p>Shared overhead is 1,320, so operating profit is 1,800 − 1,320 = CA$480,000, or 3.0% of sales. Restaurants bring a quarter of sales but only 9% of contribution.</p>
<h3>Look one level deeper</h3>
<p>Ninety small restaurants order about CA$180 at a time: 5,000 deliveries and CA$900,000 of sales a year. Gross margin is 26%, or CA$234,000. Each delivery costs about CA$62 in driver time, truck and picking, or CA$310,000. This group <strong>loses CA$76,000</strong>. An order must reach 62 ÷ 0.26 = about CA$238 just to cover its delivery.</p>
<h3>Two cautions</h3>
<ul><li>Cost to serve is an estimate. Start with the biggest activities: deliveries, order lines, visits, returns.</li>
<li>Dropping a customer removes the sales at once. The cost falls only if you really cut routes, overtime or hours. Try to fix the account first: a minimum order, fewer delivery days, a delivery fee.</li></ul>
<h3>Sources</h3>
<ul class="sources"><li>Kaplan, R. S. (2005), <a href="https://www.library.hbs.edu/working-knowledge/a-balanced-scorecard-approach-to-measure-customer-profitability" rel="noopener">A Balanced Scorecard Approach to Measure Customer Profitability</a>, HBS Working Knowledge</li>
<li>Kaplan, R. S. and Narayanan, V. G. (2001), <a href="https://www.hbs.edu/faculty/Pages/item.aspx?num=11052" rel="noopener">Measuring and Managing Customer Profitability</a>, <em>Cost Management</em>, 15(5)</li></ul>
""", ["Customer contribution is gross margin minus cost to serve; it shows which customers pay for the business.",
      "A large customer group can earn little once deliveries, service and returns are counted.",
      "Fix a weak account before you drop it, and remember that costs fall only when activities stop."],
 "Take your three largest customer groups. Estimate the sales, gross margin and cost to serve of each. Which group moves most in the ranking?",
 "A group buys CA$500,000 a year at a 30% gross margin. Its cost to serve is CA$120,000. What is its customer contribution?",
 ["CA$30,000", "CA$150,000", "CA$380,000", "CA$120,000"], 0,
 "Gross margin is CA$150,000. Minus the CA$120,000 cost to serve, CA$30,000 is left."),

step("Read the market and your customer segments", 7, r"""
<p>Your own numbers show where you earn money today. The market shows where you could earn it tomorrow. You need three things: a rough size, clear segments and real customer words.</p>
<h3>Group customers by what they need</h3>
<p>A <strong>segment</strong> is a group of customers who need similar things and buy in a similar way. Size or location alone often misleads. Fernhollow's customers want very different things:</p>
<table><thead><tr><th>Segment</th><th>What they care about most</th><th>What annoys them</th></tr></thead><tbody>
<tr><td>Independent grocers</td><td>Products the big stores do not have; help with displays</td><td>Short shelf dates</td></tr>
<tr><td>Cafés and bakeries</td><td>Steady quality, small packs, recipe advice, a reliable delivery time</td><td>Paying for a 20 kg case when they need 5 kg</td></tr>
<tr><td>Restaurants</td><td>Low price and late order cut-off</td><td>Missing items on a Friday</td></tr>
<tr><td>Regional chain</td><td>Price, fill rate, electronic orders</td><td>Any price change</td></tr>
</tbody></table>
<h3>Size it from the bottom up</h3>
<p>Do not start with "the market is worth billions and we need 1%". Count the customers you can really reach. Leila estimates that about 900 independent cafés and bakeries are inside the delivery area, and that each buys about CA$24,000 a year of the products Fernhollow sells:</p>
<p>900 × 24,000 = CA$21.6 million. Fernhollow sells CA$3.0 million of it, a share of about 14%. One more million would mean a share of about 19%. That is a stretch, but possible. Both inputs are estimates, so she writes down where each came from.</p>
<p>For British Columbia, the BC government publishes counts of business locations by area. It is a good place to check your number of customers.</p>
<h3>Listen before you choose</h3>
<p>Talk to about ten customers, including two or three you lost. Ask about what they did, not what they might do: "Tell me about the last time you changed supplier." Leila hears the same story from six of ten cafés: they buy some ingredients in retail shops, at a high price, because distributors sell only full cases. That is a fact about a need that is not met.</p>
<p>Ten talks are not proof. They tell you what to test next with real orders.</p>
<h3>Sources</h3>
<ul class="sources"><li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/data/statistics/economy/number-of-businesses-and-employment-by-industry" rel="noopener">Number of businesses and employment by industry</a></li></ul>
""", ["Group customers by what they need and how they buy, not only by size or location.",
      "Estimate the market from the bottom up: reachable customers × yearly spend.",
      "Ask customers about what they really did; treat interviews as clues to test."],
 "Pick one segment. Estimate the number of reachable customers and their yearly spend. Write the source of each number beside it.",
 "There are 400 reachable customers who each spend CA$15,000 a year on your type of product. You sell CA$900,000 to them. What is your share?",
 ["15%", "6%", "22.5%", "9%"], 0,
 "The segment is worth 400 × 15,000 = CA$6.0 million. 0.9 ÷ 6.0 = 15%."),

step("Industry forces and competitors", 7, r"""
<p>Some markets are hard to earn money in, even for well-run companies. Before you choose where to compete, look at the pressure on prices and margins, and at who else wants your customers.</p>
<h3>Porter's five forces</h3>
<p>Michael Porter first described the five forces in 1979 and updated them in 2008. Together they shape how much profit an industry keeps:</p>
<ul><li><strong>Rivalry:</strong> how hard existing competitors fight, often on price.</li>
<li><strong>New entrants:</strong> how easily a new competitor can start.</li>
<li><strong>Buyer power:</strong> how strongly customers can push prices down.</li>
<li><strong>Supplier power:</strong> how strongly suppliers can push costs up.</li>
<li><strong>Substitutes:</strong> other ways to meet the same need.</li></ul>
<h3>Score them, then discuss</h3>
<p>The free <a href="../business-strategy-toolkit">Chmltech Business Strategy Toolkit</a> gives three statements for each force. You rate each from 1 (not true) to 5 (very true). The average is the pressure: 3.5 or more is high, 2.5 to under 3.5 is medium, below 2.5 is low. Fernhollow's result:</p>
<table><thead><tr><th>Force</th><th>Ratings</th><th>Average</th><th>Pressure</th></tr></thead><tbody>
<tr><td>Rivalry</td><td>4, 5, 4</td><td>4.3</td><td>High</td></tr>
<tr><td>New entrants</td><td>3, 2, 3</td><td>2.7</td><td>Medium</td></tr>
<tr><td>Buyer power</td><td>4, 4, 3</td><td>3.7</td><td>High</td></tr>
<tr><td>Supplier power</td><td>2, 2, 3</td><td>2.3</td><td>Low</td></tr>
<tr><td>Substitutes</td><td>3, 3, 2</td><td>2.7</td><td>Medium</td></tr>
</tbody></table>
<p>The toolkit's market score is 6 minus the average of the five forces: 6 − 3.1 = 2.9 out of 5, a "moderately attractive market". High pressure becomes a threat in your SWOT and low pressure becomes an opportunity. The scores are opinions, so the talk about <em>why</em> is worth more than the number.</p>
<h3>Score the segment, not only the industry</h3>
<p>Forces differ by segment. The chain has strong buyer power: it is 25% of sales and compares prices every quarter. A café that buys CA$8,000 a year does not. The same industry can be tough in one segment and fair in another.</p>
<h3>Competitors: what will they do next?</h3>
<p>For each main competitor, write down what they are good at, what they cannot easily do, and how they will probably answer your move. Use public facts such as websites, job ads and price lists, and what customers tell you freely. Never agree with a competitor on prices, on who serves which customers or areas, or on limiting supply. Under Canada's Competition Act these agreements are criminal offences. So are agreements between employers to fix wages or not to hire each other's staff. If you are unsure about a contact, ask a lawyer first.</p>
<h3>Sources</h3>
<ul class="sources"><li>Porter, M. E. (2008), <a href="https://hbr.org/2008/01/the-five-competitive-forces-that-shape-strategy" rel="noopener">The Five Competitive Forces That Shape Strategy</a>, <em>Harvard Business Review</em></li>
<li>Justice Canada, <a href="https://laws-lois.justice.gc.ca/eng/acts/C-34/section-45.html" rel="noopener">Competition Act, section 45</a></li></ul>
""", ["Five forces shape industry profit: rivalry, new entrants, buyers, suppliers and substitutes.",
      "Score the forces for each main segment, because pressure can differ a lot between them.",
      "Ask what each competitor cannot easily do and how it may answer your move."],
 "Run the Five Forces step of the toolkit for your main segment. Then write one sentence on the force with the highest pressure and why.",
 "One customer brings 40% of your sales and asks for a lower price every year. Which force is this?",
 ["Buyer power", "Supplier power", "New entrants", "Substitutes"], 0,
 "A large customer who can push your price down has strong buyer power."),
]

M2 = [
step("Your advantage, and whether it lasts", 7, r"""
<p>Customers choose you for a reason. This lesson helps you find that reason, check it against competitors, and ask how long it will last.</p>
<h3>Compare on what customers buy on</h3>
<p>List the factors that matter to one segment and weight each from 1 to 5. Score yourself and your main competitors from 1 (poor) to 5 (excellent). Here is Fernhollow's view of the café and bakery segment:</p>
<table><thead><tr><th>Factor</th><th>Importance</th><th>Fernhollow</th><th>National distributor</th><th>Local rival</th></tr></thead><tbody>
<tr><td>Reliable delivery time</td><td>5</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>Product and recipe advice</td><td>4</td><td>5</td><td>2</td><td>3</td></tr>
<tr><td>Small packs</td><td>4</td><td>2</td><td>2</td><td>3</td></tr>
<tr><td>Price</td><td>4</td><td>2</td><td>5</td><td>4</td></tr>
<tr><td>Easy online ordering</td><td>3</td><td>2</td><td>5</td><td>3</td></tr>
<tr><td><strong>Weighted score</strong></td><td></td><td><strong>3.1</strong></td><td><strong>3.3</strong></td><td><strong>3.2</strong></td></tr>
</tbody></table>
<p>The weighted score is the sum of importance × score, divided by the sum of importance: 62 ÷ 20 = 3.1. Overall, Fernhollow is slightly behind. But it leads on two factors that these customers rate highly. If it fixes small packs (from 2 to 4), its score becomes 70 ÷ 20 = 3.5, the best of the three.</p>
<p>In the toolkit's competitor matrix, being at least one point ahead of the <em>best</em> competitor on a factor with importance 3 or more becomes a strength. One point behind becomes a weakness.</p>
<h3>Will it last? Four questions</h3>
<p>Jay Barney's work on company resources led to a simple test called <strong>VRIO</strong>. Is the resource <strong>valuable</strong> to customers? Is it <strong>rare</strong>? Is it hard to <strong>imitate</strong>? Is the company <strong>organized</strong> to use it?</p>
<table><thead><tr><th>Resource</th><th>V</th><th>R</th><th>I</th><th>O</th><th>Result</th></tr></thead><tbody>
<tr><td>Low purchase prices</td><td>No</td><td></td><td></td><td></td><td>A disadvantage against the national firm</td></tr>
<tr><td>Small packs, once fixed</td><td>Yes</td><td>No</td><td></td><td></td><td>Equal to others; needed to compete</td></tr>
<tr><td>Booked delivery times</td><td>Yes</td><td>Yes</td><td>No</td><td></td><td>A temporary advantage</td></tr>
<tr><td>Advice from two former bakers and 20 years of recipe notes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Not yet</td><td>Strong, but only temporary until it is organized</td></tr>
</tbody></table>
<p>The last row is the discovery. Nobody has organized that advice into an offer. If the two bakers leave, it is also gone, so writing the knowledge down is part of the strategy.</p>
<h3>Sources</h3>
<ul class="sources"><li>Barney, J. B. (1991), <a href="https://www.doi.org/10.1016/S0742-3322(00)17018-4" rel="noopener">Firm Resources and Sustained Competitive Advantage</a>, <em>Journal of Management</em>, 17(1) (link: later reprint)</li>
<li>Virginia Tech, <a href="https://pressbooks.lib.vt.edu/strategicmanagement/chapter/4-3-resource-based-view/" rel="noopener">Strategic Management, section 4.3: Resource-Based View</a> (free textbook; explains VRIO)</li></ul>
""", ["Compare yourself with competitors on the factors one segment buys on, weighted by importance.",
      "Use VRIO: valuable, rare, hard to imitate, and organized to use it.",
      "A valuable advantage that nobody has organized is often the best place to start."],
 "Name your best advantage. Answer the four VRIO questions with evidence. Which question gets the weakest answer?",
 "Your fast quotes win orders, few rivals offer them, but any rival could copy them within months. What do you have?",
 ["A temporary advantage", "A lasting advantage", "A clear disadvantage", "An unused advantage"], 0,
 "It is valuable and rare, but easy to imitate, so the lead will probably not last."),

step("Create real options, including stopping", 7, r"""
<p>Many planning meetings compare one favourite idea with doing nothing. That is not a choice. Aim for four to six real options before you judge any of them.</p>
<h3>Four places to look</h3>
<ul><li><strong>Core:</strong> sell more of what you have to the customers you know.</li>
<li><strong>Adjacent:</strong> take one step away: a new offer for the same customers, or the same offer in a new place.</li>
<li><strong>New:</strong> new products for new customers. Igor Ansoff's 1957 growth matrix calls this diversification, and it usually carries the most risk.</li>
<li><strong>Stop:</strong> leave, shrink or reprice something that uses up time and money.</li></ul>
<h3>Turn your SWOT into options</h3>
<p>A SWOT list does nothing by itself. Heinz Weihrich's 1982 <strong>TOWS</strong> matrix pairs the lists: use strengths to capture opportunities (SO), fix weaknesses to capture opportunities (WO), use strengths against threats (ST), and reduce weaknesses that make threats worse (WT). The <a href="../business-strategy-toolkit">toolkit</a> drafts one option for each pair. You then rate <strong>value</strong> and <strong>effort</strong> from 1 to 5. Value 3 or more with effort 3 or less is a <strong>quick win</strong>. The same value with effort 4 or 5 is a <strong>big bet</strong>. Low value is a <strong>fill-in</strong> (effort 1 to 3) or something to <strong>avoid</strong>.</p>
<table><thead><tr><th>Fernhollow option</th><th>Type</th><th>Pair</th><th>Value</th><th>Effort</th><th>Result</th></tr></thead><tbody>
<tr><td>Café and bakery program: small packs plus recipe advice</td><td>Adjacent</td><td>WO</td><td>5</td><td>4</td><td>Big bet</td></tr>
<tr><td>Branch in Calgary</td><td>Adjacent</td><td>SO</td><td>4</td><td>5</td><td>Big bet</td></tr>
<tr><td>Win ten more independent grocers, to depend less on the chain</td><td>Core</td><td>ST</td><td>4</td><td>3</td><td>Quick win</td></tr>
<tr><td>Minimum order of CA$250 for restaurants</td><td>Stop</td><td>WT</td><td>4</td><td>2</td><td>Quick win</td></tr>
<tr><td>Online shop for households</td><td>New</td><td>WO</td><td>2</td><td>4</td><td>Avoid</td></tr>
</tbody></table>
<h3>Write each option so it can be tested</h3>
<p>One line is enough: for whom, what we offer, why they will choose us, what we stop. Add one more line for <strong>"continue as today"</strong>. Doing nothing is also an option, and it has a cost: if the national firms take 5% of Fernhollow's sales, continuing is not free.</p>
<p>A 1-to-5 score is a first filter, not a decision. The two big bets need real money, and Fernhollow cannot pay for both. They go to the next lesson.</p>
<h3>Sources</h3>
<ul class="sources"><li>Ansoff, H. I. (1957), Strategies for Diversification, <em>Harvard Business Review</em>, 35(5), 113–124; summary: <a href="https://en.wikipedia.org/wiki/Ansoff_matrix" rel="noopener">Ansoff matrix</a></li>
<li>Weihrich, H. (1982), The TOWS matrix: a tool for situational analysis, <em>Long Range Planning</em>; summary: <a href="https://www.mindtools.com/auqstul/the-tows-matrix" rel="noopener">Mind Tools</a></li></ul>
""", ["Write four to six real options from core, adjacent, new and stop, plus 'continue as today'.",
      "TOWS pairs strengths and weaknesses with opportunities and threats to create options.",
      "Use value and effort as a first filter; big bets need a proper estimate."],
 "Write one option of each type: core, adjacent, new and stop. For the stop option, say what time or money it would free.",
 "In the toolkit's rating, an option has value 4 and effort 5. What is it called?",
 ["A big bet", "A quick win", "A fill-in", "One to avoid"], 0,
 "Value of 3 or more with effort above 3 is a big bet: worth studying, but it needs a careful estimate."),

step("Estimate each option in dollars", 9, r"""
<p>You do not need a finance degree to compare options. You need four numbers for each option, the same rules for all of them, and honest low and high cases.</p>
<h3>The four numbers</h3>
<ul><li><strong>Investment (I):</strong> all the money you must put in: equipment, launch, training, and the extra stock and unpaid invoices that growth needs.</li>
<li><strong>Extra yearly cash (C):</strong> the cash the option brings each year after its own running costs, before tax and loan payments.</li>
<li><strong>Years (n):</strong> how long you count on it. Compare all options over the same period. If something will still have value at the end, such as stock or equipment, ask your accountant to add it.</li>
<li><strong>Discount rate (r):</strong> the yearly return you require on money you invest. Fernhollow uses 12% before tax: more than its bank loan costs, because owners also carry risk. Your accountant can help you set yours. Use a before-tax rate with before-tax cash.</li></ul>
<h3>Where Fernhollow's numbers come from</h3>
<p>The café program (option A) needs CA$400,000: 250,000 for a repacking room, 60,000 for launch and training, 90,000 for stock and unpaid invoices. Extra sales of CA$1.0 million at a 36% margin give 360,000. Take away 140,000 for delivery and selling and 60,000 to run the room: <strong>CA$160,000 a year</strong>. In the same way, the Calgary branch (option B) needs CA$660,000 and brings <strong>CA$275,000 a year</strong>.</p>
<h3>Payback and net present value</h3>
<p><strong>Payback</strong> is I ÷ C. A: 2.5 years. B: 2.4 years. It is easy to explain, but it ignores everything after payback.</p>
<p><strong>Net present value</strong> (NPV) turns future money into today's money. A dollar next year is worth less than a dollar today, because today's dollar could earn a return.</p>
<p>\[ \text{NPV} = C \times F - I, \qquad F = \frac{1 - (1 + r)^{-n}}{r} \]</p>
<p>At 12% over 5 years, F = 3.6048. So each yearly dollar for five years is worth about CA$3.60 today, not CA$5.</p>
<p>A: 160,000 × 3.6048 − 400,000 = <strong>CA$176,764</strong>. B: 275,000 × 3.6048 − 660,000 = <strong>CA$331,313</strong> (the results use the unrounded factor). Above zero means the option earns more than the 12% you require.</p>
<h3>Low, plan and high</h3>
<table><thead><tr><th>NPV by case (CA$)</th><th>Low</th><th>Plan</th><th>High</th></tr></thead><tbody>
<tr><td>A: extra yearly cash 100,000 / 160,000 / 200,000</td><td>−39,522</td><td>176,764</td><td>320,955</td></tr>
<tr><td>B: extra yearly cash 130,000 / 275,000 / 340,000</td><td>−191,379</td><td>331,313</td><td>565,624</td></tr>
</tbody></table>
<p>B wins in the plan and loses much more in the low case. B is also a bigger project. Per dollar invested, the plan NPV is 0.44 for A and 0.50 for B. When money is limited, look at this ratio as well as the total. The model is simple: equal amounts every year, no tax, nothing after year 5, and the clock starts when the option opens. Ask your accountant to add tax and check it before you commit.</p>
""", ["Estimate investment, extra yearly cash, years and a required return, with the same rules for every option.",
      "Payback is I ÷ C; NPV also counts the value of time and the years after payback.",
      "Show low, plan and high cases, because one number hides the risk."],
 "Estimate the four numbers for one option you are considering. Then write a low case that would really worry you.",
 "An option needs CA$200,000 and brings CA$70,000 a year for 5 years. With F = 3.6048, what is its NPV?",
 ["About CA$52,000", "About CA$150,000", "About CA$252,000", "About −CA$130,000"], 0,
 "70,000 × 3.6048 = 252,336. Minus 200,000, the NPV is about CA$52,000."),

step("Compare options and test the assumptions", 8, r"""
<p>On plan numbers, Calgary beats the café program. But a plan is a guess. This lesson adds the chance of success and then finds the assumptions that decide the result.</p>
<h3>Add the chance of success</h3>
<p>Ask for each option: how likely is it that we reach the plan? Fernhollow already sells to cafés and has six interviews that support the idea, so the team says 85% for A. In Calgary it has no customers and no manager, so the team says 60% for B. These are judgements. Write down the reasons.</p>
<p>The simplest version is a strict stress test: with chance \(p\) the plan arrives in full; otherwise the option earns nothing and the whole investment is lost.</p>
<p>\[ \text{Chance-weighted NPV} = p \times C \times F - I \]</p>
<table><thead><tr><th>CA$</th><th>A: café program</th><th>B: Calgary</th></tr></thead><tbody>
<tr><td>NPV if the plan works</td><td>176,764</td><td>331,313</td></tr>
<tr><td>Chance</td><td>85%</td><td>60%</td></tr>
<tr><td>Chance-weighted NPV</td><td><strong>90,250</strong></td><td><strong>−65,212</strong></td></tr>
<tr><td>Lowest chance that breaks even, I ÷ (C × F)</td><td>69%</td><td>67%</td></tr>
</tbody></table>
<p>The order changes. In this strict test, A is ahead by CA$155,461. The last row is the most useful one, because you can argue about it: "Are we more than 69% sure about cafés? Are we more than 67% sure about Calgary?"</p>
<p>But a weak result is rarely zero. If failure means the low case from lesson 7, the weighted NPV is CA$144,321 for A and CA$122,236 for B. A still leads, but only by CA$22,085, and B wins if its chance is above about 64%. Use the strict test to ask how sure you must be. Use the low-case result to compare options, because it is closer to real life. So Calgary is not a bad project. It is a riskier one that needs more money, and the choice depends on a chance that nobody knows well. Fernhollow picks A because it can be tested for CA$15,000 first.</p>
<p>Two cautions. The weighted figure is an average, not a forecast of what you will get. And do not also raise the discount rate for risk, or you count the same risk twice.</p>
<h3>What must be true?</h3>
<p>Lafley, Martin, Rivkin and Siggelkow suggest asking, for each option, what would have to be true for it to succeed, and then testing the condition you doubt most. For the café program:</p>
<ul><li>Cafés will pay about 10% more per kilogram for small packs. <em>Most doubtful.</em></li>
<li>Our plan meets the food rules. In BC, a health officer must approve the plans before you build or alter a place where food is packed. Packing food for sale in another province or for export generally needs a federal licence, and some products have extra rules. Ask your regional health authority and the Canadian Food Inspection Agency before you spend.</li>
<li>The room costs no more than CA$250,000.</li>
<li>The first year is not too slow. If it brings only CA$105,000 in year one, NPV falls to CA$127,657, still above zero.</li></ul>
<h3>Buy information before you buy equipment</h3>
<p>Test the most doubtful condition cheaply. Fernhollow spends CA$15,000 of the launch money on a trial: a licensed co-packer fills small packs for three months. The rule is set <strong>before</strong> the trial: 12 or more cafés reordering at the full small-pack price by 31 March means build, 8 to 11 means extend the trial and fix the offer, fewer than 8 means stop. This is a <strong>decision gate</strong>. Twelve cafés do not prove CA$1.0 million of sales. They show that the price holds. CA$1.0 million means about 84 new cafés at today's average of CA$12,000 a year, or fewer if present cafés also buy more. So Leila lists where the sales will come from. The trial also records which cafés stop buying full cases, because those sales are not new. If many do, the team recalculates the NPV before it builds.</p>
<p>The team chooses A. Calgary becomes "not now", to be looked at again in the October 2028 planning. The two quick wins from lesson 6 need no equipment, so they go ahead too. New grocers will still need some extra stock and credit, so Rosa adds that to the cash plan in lesson 11. Try your own numbers in the calculator after this lesson.</p>
<h3>Sources</h3>
<ul class="sources"><li>Lafley, A. G., Martin, R. L., Rivkin, J. W. and Siggelkow, N. (2012), Bringing Science to the Art of Strategy, <em>Harvard Business Review</em>, September; <a href="https://cd-www.rotman.utoronto.ca/Connect/MediaCentre/NewsReleases/Bringing-Science-to-Strategy" rel="noopener">summary from the Rotman School</a></li>
<li>Canadian Food Inspection Agency, <a href="https://inspection.canada.ca/en/food-licences/food-business-activities" rel="noopener">Food business activities that require a licence</a></li>
<li>Government of British Columbia, <a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/210_99" rel="noopener">Food Premises Regulation, B.C. Reg. 210/99</a>, section 3</li></ul>
""", ["Chance-weighted NPV = chance × yearly cash × factor − investment; it can change the order of the options.",
      "The break-even chance, I ÷ (C × F), shows how sure you must be.",
      "Test the most doubtful assumption cheaply, with a pass or stop rule set in advance."],
 "For your favourite option, list what must be true. Circle the condition you doubt most and design a test that costs less than 5% of the investment.",
 "An option needs CA$300,000. If it works, its yearly cash is worth CA$500,000 today. If it fails, it brings nothing. What is the lowest chance of success that breaks even?",
 ["60%", "40%", "67%", "50%"], 0,
 "300,000 ÷ 500,000 = 60%. Below that chance, the weighted result is negative."),
]

M3 = [
step("Put the strategy on one page", 7, r"""
<p>A strategy that fills 40 slides will not guide anybody on a busy Tuesday. One page forces you to choose, and it lets every manager check a new idea in a minute.</p>
<h3>What goes on the page</h3>
<p>The <a href="../business-strategy-toolkit">toolkit</a> builds a Strategy on a Page from your answers: your three-year goal, where you stand (SWOT), the outside forces to watch, and up to three priorities, each with a first 90-day action and an owner. We add two lines that keep it honest: <strong>how we win</strong> and <strong>what we will not do</strong>.</p>
<h3>Fernhollow's page</h3>
<table><thead><tr><th>Line</th><th>Text</th></tr></thead><tbody>
<tr><td>Three-year goal (2029)</td><td>Operating profit of CA$800,000 on sales of CA$17.8 million (today: CA$480,000 on CA$16.0 million)</td></tr>
<tr><td>Where we compete</td><td>We grow with independent cafés, bakeries and grocers in our own delivery area. We keep restaurants and the chain only on terms that pay, and we do not invest to grow them</td></tr>
<tr><td>How we win</td><td>Real product advice, small packs and a delivery time you can plan around</td></tr>
<tr><td>Priority 1</td><td>Café and bakery program. Owner: Kwame. First 90 days: trial with a co-packer, 12 cafés reordering at full price</td></tr>
<tr><td>Priority 2</td><td>Restaurant orders of CA$250 or more. Owner: Leila. First 90 days: tell every customer, start 1 April</td></tr>
<tr><td>Priority 3</td><td>Ten more independent grocers. Owner: Anneke. First 90 days: first three signed</td></tr>
<tr><td>What we will not do</td><td>No Calgary branch before the October 2028 review. No online shop for households. No customer above 25% of sales</td></tr>
</tbody></table>
<h3>Check that the goal adds up</h3>
<p>Add the parts of the plan and see if they reach the goal. In thousands: 480 today + 160 from the café program + 70 from ending most of the loss on small restaurant orders (only if the saved delivery cost really stops) + 140 from CA$1.0 million more grocer sales at 14% − 50 a year of new depreciation = <strong>800</strong>. Sales: 16.0 million today + 1.0 cafés + 1.0 grocers − about 0.2 lost restaurant orders = CA$17.8 million. This is in today's prices and assumes the other overhead stays flat. If your parts do not reach the goal, change the goal or the plan, not the arithmetic.</p>
<h3>How many priorities?</h3>
<p>Business Basics suggests three to five yearly priorities. The toolkit allows three at most, and for a team of 40 we agree with three. Everything else is normal work or waits. The same rule helps with AI projects: see <a href="../post/one-page-ai-strategy-for-smes">A One-Page AI Strategy for SMEs</a>, which ranks AI ideas by value and feasibility and keeps a "not yet" list.</p>
""", ["One page holds the goal, where you compete, how you win, up to three priorities and what you will not do.",
      "Each priority needs one owner and a first 90-day action.",
      "Add up the parts of the plan to check that they really reach the goal."],
 "Draft your page in the toolkit (about 45 minutes). Then add two lines by hand: how we win, and what we will not do.",
 "Why does the page need a 'what we will not do' line?",
 ["It lets managers say no without a new debate", "It shows the bank that the company has low risk", "It lists the projects that failed in the past", "It is where you keep ideas for the budget"], 0,
 "Clear limits protect time and money, and managers can use them on their own."),

step("Goals and measures: OKRs or a balanced scorecard?", 8, r"""
<p>A plan needs a few measures that tell you early if it is working. Two methods are popular. Both are good; they solve different problems.</p>
<h3>Two methods, compared fairly</h3>
<p><strong>OKRs</strong> (objectives and key results) began with Andy Grove at Intel, and John Doerr later brought them to Google. An objective says what you want to achieve. Three to five key results say how you will know. They are often set each quarter.</p>
<p>The <strong>balanced scorecard</strong> was published by Robert Kaplan and David Norton in 1992. It looks at the company from four sides: financial, customer, internal processes, and learning and growth. Its point is that financial results alone come too late to steer by.</p>
<table><thead><tr><th></th><th>OKRs</th><th>Balanced scorecard</th></tr></thead><tbody>
<tr><td>Best for</td><td>Focusing teams on a change this quarter</td><td>Watching the health of the whole company</td></tr>
<tr><td>Rhythm</td><td>Usually quarterly</td><td>Yearly targets, checked monthly or quarterly</td></tr>
<tr><td>Strength</td><td>Fast, focused, ambitious</td><td>Balanced; links today's work to later profit</td></tr>
<tr><td>Common problem</td><td>Too many objectives; daily service is forgotten</td><td>Grows into 30 measures nobody uses</td></tr>
</tbody></table>
<p>Start with one method, not both. Fernhollow delivers every day, so a small scorecard fits: six measures, with quarterly milestones for the priorities (lesson 12). A software team that changes its product every month might prefer OKRs.</p>
<h3>Fernhollow's scorecard for 2027</h3>
<table><thead><tr><th>Side</th><th>Measure</th><th>2026</th><th>2027 target</th></tr></thead><tbody>
<tr><td>Financial</td><td>Operating profit (CA$)</td><td>480,000</td><td>542,000</td></tr>
<tr><td>Financial</td><td>Café and bakery sales (CA$)</td><td>3.0 million</td><td>3.375 million</td></tr>
<tr><td>Customer</td><td>Orders delivered on time and in full</td><td>94%</td><td>97%</td></tr>
<tr><td>Customer</td><td>Largest customer, share of sales</td><td>25%</td><td>24.3%</td></tr>
<tr><td>Process</td><td>Restaurant orders under CA$250, per week</td><td>96</td><td>15 or fewer by June</td></tr>
<tr><td>Learning</td><td>Recipe notes written and shared</td><td>0</td><td>40</td></tr>
</tbody></table>
<h3>Leading and lagging measures</h3>
<p>Profit is a <strong>lagging</strong> measure: it reports the past. Small orders per week and recipe notes are <strong>leading</strong> measures: they move first, and you can act on them. Keep both kinds.</p>
<p>Be careful with bonuses. When pay depends on one number, people push that number and may hurt another. A driver paid only for speed will skip the check at the door. To build the charts, see <a href="../challenge-page/data-and-dashboards-for-smes">Data and Dashboards for SMEs</a>.</p>
<h3>Sources</h3>
<ul class="sources"><li>Kaplan, R. S. and Norton, D. P. (1992), <a href="https://hbr.org/1992/01/the-balanced-scorecard-measures-that-drive-performance-2" rel="noopener">The Balanced Scorecard: Measures that Drive Performance</a>, <em>Harvard Business Review</em></li>
<li>ICAEW, <a href="https://www.icaew.com/technical/business/balanced-scorecard" rel="noopener">Balanced scorecard</a> (the four perspectives)</li>
<li>What Matters, <a href="https://www.whatmatters.com/faqs/okr-meaning-definition-example" rel="noopener">What is an OKR?</a></li></ul>
""", ["OKRs focus teams on change this quarter; a balanced scorecard watches the whole company.",
      "Pick one method first and keep it small: about six measures is enough.",
      "Mix leading measures you can act on now with lagging measures such as profit."],
 "List the measures you review now. Mark each one leading or lagging. If all are lagging, add one leading measure for your top priority.",
 "Which of these is a leading measure for next quarter's sales of small packs?",
 ["Cafés that ordered a sample this month", "Operating profit for the last quarter", "Total company sales in the last year", "Small-pack sales in the last quarter"], 0,
 "Samples ordered now move before sales do. The other three report results that already happened."),

step("The annual plan and budget", 8, r"""
<p>A strategy becomes real when it has people, dates and money. The annual plan answers three questions together: what will we do, who will do it, and can we pay for it each month?</p>
<h3>Build the budget from the strategy</h3>
<p>Many companies take last year's budget and add 3%. That funds last year's strategy. Start from the groups and priorities instead. Fernhollow's 2027 budget (thousands of CA$):</p>
<table><thead><tr><th></th><th>Sales</th><th>Customer contribution</th><th>Why it changes</th></tr></thead><tbody>
<tr><td>Independent grocers</td><td>5,300</td><td>742</td><td>Ten new accounts during the year, at 14%</td></tr>
<tr><td>Cafés and bakeries</td><td>3,375</td><td>592.5</td><td>Small packs from 1 July: 52.5 for a slow first half-year</td></tr>
<tr><td>Restaurants</td><td>3,800</td><td>212.5</td><td>Minimum order from 1 April: 52.5, nine months of 70, if the cost really stops (new routes ready by 1 April)</td></tr>
<tr><td>Regional chain</td><td>4,000</td><td>400</td><td>No change</td></tr>
<tr><td><strong>Total</strong></td><td><strong>16,475</strong></td><td><strong>1,947</strong></td><td></td></tr>
</tbody></table>
<p>Minus overhead of 1,320, one-time launch costs of 60 and new depreciation of 25, operating profit is <strong>CA$542,000</strong> (3.3% of sales). That is only a little better than CA$480,000. Say so early: in the first year, the costs of a new strategy often arrive before the benefits.</p>
<h3>Profit is not cash</h3>
<p>Rosa's first draft of the same year in cash (thousands of CA$): opening 600 + operating profit 542 + depreciation 135 (it is a cost, but no cash leaves) − repacking room 250 − stock and unpaid invoices 90 + equipment loan 200 − loan payments 27 − tax, dividends and truck replacement 445 = <strong>665</strong> at year end.</p>
<p>The year end looks comfortable, but the first half is not. January to June: opening 600 + operating profit 211 (after the launch costs) + depreciation 55 − repacking room 250 − stock and unpaid invoices 90 + equipment loan 200 − tax, dividends and truck replacement 361 (most of these are paid by June) = <strong>365</strong>. That is close to the company's minimum of 350, and one item is still missing. The new grocers also need stock and credit (lesson 8). Rosa plans 25 for this by June and 40 by December. June falls to <strong>340</strong>, below the minimum.</p>
<p><strong>The decision:</strong> before the plan is approved, Anneke moves 60 of the dividend from June to December. June now ends at <strong>400</strong> and December at <strong>625</strong>. If cash is weak in December, the dividend waits. These are the numbers in the final plan.</p>
<p>The loan still matters. If the 200 arrived one month late, June would fall to 200. So the loan must be signed <strong>before</strong> the builder is. For a 13-week cash forecast, see <a href="../challenge-page/business-basics-for-owners">Business Basics for Owners</a>. Our article on <a href="../post/canadian-smes-in-2026-financing-ceba-and-ai-adoption">Canadian SMEs in 2026</a> describes how careful lenders are about cash flow.</p>
<h3>Link projects, people and cash</h3>
<p>For every priority, write one line with the owner, the hours needed, the cost, the month the cash leaves and the budget line it changes. If a priority has no line in the budget, it is a wish. If a budget line has no owner, nobody will defend it.</p>
<p>Keep a small reserve for surprises, and decide in advance who may use it. Before you sign a loan, a lease or a building contract, talk to your accountant and, if needed, a lawyer.</p>
""", ["Build the budget from customer groups and priorities, not from last year plus a few percent.",
      "Check cash month by month; a good year can still have a dangerous June.",
      "Every priority needs an owner, hours, a cost and a budget line."],
 "Take your top priority. Write its owner, hours, cost, the month the cash leaves and the budget line it changes. Which one is missing?",
 "The plan shows a good profit, but cash falls below your minimum in May. What should you do first?",
 ["Change timing or funding before you commit", "Accept it, because the year ends with a profit", "Take depreciation out to raise the cash total", "Raise the yearly sales target to fill the gap"], 0,
 "Move spending, arrange the loan earlier or start later. Yearly profit does not pay May's bills."),

step("Quarterly priorities, owners and capacity", 7, r"""
<p>Many plans fail even when the ideas are good, because the same three people are asked to do everything in the same month. This lesson turns the year into quarters that fit the hours you have.</p>
<h3>One milestone per priority per quarter</h3>
<p>A <strong>milestone</strong> is a result you can see, with a date and one owner. "Work on the repacking room" is an activity. "Room passes its final inspection by 25 June" is a milestone. One owner does not mean one worker: the owner makes sure it happens and speaks up early if it will not.</p>
<h3>Do the capacity arithmetic</h3>
<p>Kwame has a full-time job running operations. He can give about 10 hours a week to projects: 10 × 13 weeks = 130 hours in a quarter. The first plan for April to June asks for:</p>
<table><thead><tr><th>Work for Kwame, April to June</th><th>First plan (hours)</th><th>After the fix (hours)</th></tr></thead><tbody>
<tr><td>Build the repacking room</td><td>90</td><td>90</td></tr>
<tr><td>Correct the new delivery routes after their start on 1 April</td><td>35</td><td>20 (lead driver takes 15)</td></tr>
<tr><td>Upgrade the online ordering portal</td><td>60</td><td>0 (moved to October to December)</td></tr>
<tr><td><strong>Total, against 130 available</strong></td><td><strong>185</strong></td><td><strong>110</strong></td></tr>
</tbody></table>
<p>The first plan is 55 hours too much. Without the arithmetic, all three jobs would run late and nobody would know why. After the fix he uses 85% of his hours, which leaves room for surprises.</p>
<h3>Four ways to make it fit</h3>
<ul><li><strong>Move</strong> work to a later quarter. The ordering portal is an operational fix, not a strategic priority.</li>
<li><strong>Share</strong> it with somebody who can grow from it.</li>
<li><strong>Shrink</strong> it: do the part that matters first.</li>
<li><strong>Stop</strong> something else. Hiring is a fifth way, but new people take months to help.</li></ul>
<p>Protect the hours in the calendar, for example every Tuesday and Thursday morning. Hours that are not booked disappear.</p>
<h3>Gates between quarters</h3>
<p>Fernhollow's plan has one important gate: on 31 March the café trial decides whether the room is built. Kwame signs nothing for the room before that date. He does send the room plans to the health authority in January, because building cannot start until they are approved. If approval is late, the opening moves too. For schedules, critical paths and risk registers, take <a href="../challenge-page/project-management-fundamentals">Project Management Fundamentals</a>.</p>
""", ["Give each priority one visible milestone per quarter, with one owner and a date.",
      "Compare hours needed with hours available, person by person, before you promise dates.",
      "Make it fit: move, share, shrink or stop work."],
 "Pick the busiest person in your plan. Add up the project hours you expect next quarter and compare them with the hours that person really has.",
 "Which one is written as a milestone?",
 ["Ten grocers signed by 30 November, owner Anneke", "Continue to improve relations with grocers", "Anneke spends more time on sales this year", "Sales team supports the growth of the company"], 0,
 "It has a visible result, a date and an owner. The others are activities or intentions."),
]

M4 = [
step("Monthly and quarterly reviews: when to change course", 7, r"""
<p>A plan is a set of guesses about the future. Reviews tell you which guesses were wrong while you still have time to act.</p>
<h3>Three meetings, three jobs</h3>
<table><thead><tr><th>Meeting</th><th>Length</th><th>Question</th></tr></thead><tbody>
<tr><td>Monthly</td><td>60 minutes</td><td>Are we doing what we planned? What is blocked?</td></tr>
<tr><td>Quarterly</td><td>Half a day</td><td>Is it working? Are the assumptions still true? What changes next quarter?</td></tr>
<tr><td>Yearly, September to November</td><td>Two or three sessions</td><td>Is the strategy still right?</td></tr>
</tbody></table>
<p>Keep them separate. If daily problems fill the quarterly meeting, nobody ever looks at the strategy. Send the numbers two days before, so that the meeting is for decisions, not for reading. End with a short list: what, who, by when.</p>
<h3>Three reasons to be off plan</h3>
<p>When a measure is red, ask in this order:</p>
<ol><li><strong>Did we do the work?</strong> If not, fix the execution. The strategy has not been tested yet.</li>
<li><strong>We did the work. Was an assumption wrong?</strong> Fix the offer, the target or the option.</li>
<li><strong>Did the world change?</strong> A tariff, a new rival, a lost customer. Go back to the options.</li></ol>
<p>Changing the strategy when the real problem is number 1 is a common and expensive mistake.</p>
<h3>Decide the triggers in advance</h3>
<p>One bad month is often noise. Write down now what will make you act, while you are calm:</p>
<table><thead><tr><th>Signal</th><th>Trigger</th><th>Agreed action</th></tr></thead><tbody>
<tr><td>Cafés reordering at full price, 31 March</td><td>12 or more / 8 to 11 / fewer than 8</td><td>Build / extend the trial six weeks and fix the offer / stop</td></tr>
<tr><td>Small restaurant orders per week</td><td>Above 15 at the end of June</td><td>Leila visits the ten largest accounts still below CA$250</td></tr>
<tr><td>Cash forecast, next three months</td><td>Below CA$350,000 in any month</td><td>Rosa and Anneke delay spending within one week</td></tr>
<tr><td>Orders from the chain</td><td>Down 15% two months in a row</td><td>Start the "chain leaves" plan (lesson 15)</td></tr>
</tbody></table>
<p>At the gate, also check how many of the reordering cafés stopped buying full cases. Those sales are not new. If the trial is extended, the build, the loan, the 1 July opening and the budget move too. Update all four on the same day.</p>
<h3>New ideas in the middle of the year</h3>
<p>Good ideas arrive all year. Use one rule: a new idea starts this year only if it fits the page, passes the limits <strong>and</strong> replaces something of equal effort. If not, it goes on the list for the October planning. This is not a "no" to the idea. It is a "yes" to finishing.</p>
""", ["Monthly reviews check the work; quarterly reviews check the assumptions; the yearly review checks the strategy.",
      "When you are off plan, ask first if the work was done, then if an assumption was wrong.",
      "Set triggers and actions in advance, and make each new idea replace something."],
 "Choose two measures from your plan. For each, write the trigger that will make you act and the action you will take.",
 "Sales calls are at half of the planned number, and the new offer is behind target. What should you conclude first?",
 ["The strategy has not been tested yet", "The strategy was wrong from the start", "The market has changed for this offer", "The target was too low for the team"], 0,
 "The work was not done, so the result says little about the strategy. Fix the execution first."),

step("Tell people the strategy, so they can use it", 7, r"""
<p>Your staff make hundreds of small decisions a day without you. They can support the strategy only if they know it. Many do not: in a large survey, only about a third of senior managers could name their company's top three priorities.</p>
<h3>Four questions people really have</h3>
<ol><li><strong>Why?</strong> The problem in plain numbers, including the bad news.</li>
<li><strong>What did we choose, and what will we not do?</strong></li>
<li><strong>What changes for me?</strong> My route, my hours, my tasks, my customers.</li>
<li><strong>How will we know if it works?</strong> Two or three measures, shown to everyone.</li></ol>
<h3>An example you can copy</h3>
<p>Anneke says this at the January staff meeting, in under three minutes:</p>
<p>"We sell CA$16 million and keep three cents of each dollar. The big distributors are coming for our customers, and we cannot beat their prices. We can beat their advice and their service to cafés, bakeries and independent grocers. So this year we do three things: small packs for cafés, no more tiny restaurant deliveries, and ten new grocers. We will not open in Calgary, and we will not deliver to homes. Drivers: routes change on 1 April, and Kwame will ask you for ideas before he draws them. We do not plan any job cuts. If that changes, you will hear it from me first."</p>
<p>Notice the last two sentences. She says only what she knows and does not promise what she cannot control.</p>
<h3>Repeat it in the work, not only in the speech</h3>
<ul><li><strong>Brief supervisors first.</strong> Staff will ask them, not you.</li>
<li><strong>Put the measures on the wall</strong> or in the daily meeting, and update them.</li>
<li><strong>Explain decisions with the page:</strong> "We said no to this customer because..." One real "no" teaches more than ten posters.</li>
<li><strong>Ask for a reply.</strong> "What in this plan will not work?" Drivers know which customers will complain.</li></ul>
<h3>Test it</h3>
<p>Two weeks later, ask five people from different teams: "What are our three priorities, and what do they mean for your job?" If you hear five different answers, the message was not clear. Repeat it in simpler words.</p>
<p>Some staff will lose something, such as a favourite route or a long-time customer. <a href="../challenge-page/stakeholders-communication-and-resistance">Stakeholders, Communication and Resistance</a> shows how to handle that well.</p>
<h3>Sources</h3>
<ul class="sources"><li>Sull, D., Homkes, R. and Sull, C. (2015), <a href="https://hbr.org/2015/03/why-strategy-execution-unravelsand-what-to-do-about-it" rel="noopener">Why Strategy Execution Unravels, and What to Do About It</a>, <em>Harvard Business Review</em>; survey summary: <a href="https://www.london.edu/news-and-events/news/two-thirds-of-senior-managers-cant-name-their-firms-top-priorities" rel="noopener">London Business School</a> (mostly larger companies)</li></ul>
""", ["Answer four questions: why, what we chose, what changes for me, and how we will know.",
      "Be honest about bad news and do not promise what you cannot control.",
      "Test understanding: ask five people to name the priorities and what they mean for their job."],
 "Write your strategy as a three-minute talk. Read it to one person outside management and ask them to repeat the priorities.",
 "What is the best check that staff understand the strategy?",
 ["Ask them what it changes in their own job", "Check that everybody opened the email", "Count how many people came to the meeting", "Ask managers if the message was clear"], 0,
 "Opening an email or attending is not understanding. People understand when they can apply it."),

step("Common mistakes, and planning for shocks", 8, r"""
<p>You cannot predict the next shock. You can decide today what you would do. First, look at the mistakes that make every shock worse.</p>
<h3>Six common mistakes</h3>
<ul><li><strong>A goal instead of a strategy:</strong> "Grow 20%" with no choice behind it.</li>
<li><strong>Something for everyone:</strong> eleven priorities, so nobody is disappointed and nothing is finished.</li>
<li><strong>One option:</strong> the favourite idea is compared with nothing.</li>
<li><strong>A budget that does not know the strategy.</strong></li>
<li><strong>No stop list:</strong> new work is added and old work never leaves.</li>
<li><strong>Sunk cost:</strong> "We already spent CA$100,000, so we must continue." Money already spent is gone. Compare only the cost and benefit from today.</li></ul>
<h3>Scenarios: a few stories, not one forecast</h3>
<p>Paul Schoemaker described <strong>scenario planning</strong> as a way to correct two habits: being too sure, and looking too narrowly. For a small company, three steps are enough. Pick two or three shocks that would really hurt. Estimate the effect on profit and cash. Write the trigger and the first actions.</p>
<h3>Shock 1: a tariff on part of what you buy</h3>
<p>Fernhollow buys goods worth CA$3.0 million a year from the United States. If a counter-tariff or a weaker dollar adds 10%, the cost rises by CA$300,000. If it can pass on 60% in prices, and loses no sales, it absorbs CA$120,000, and planned profit falls from CA$542,000 to <strong>CA$422,000</strong>. First actions: check the tariff line and any relief for each product, quote for shorter periods, and find a second source for the ten largest items. If you start to import food yourself, check first if you need a federal food licence. Rates and lists change often. Start with our <a href="../post/us-tariffs-2026-what-canadian-smes-need-to-know">tariff guide</a> and ask a customs broker.</p>
<h3>Shock 2: the chain leaves</h3>
<p>The chain gives CA$720,000 of gross margin a year and costs CA$320,000 to serve. Over a full year:</p>
<ul><li>If Fernhollow removes all that service cost at once, profit falls by 400,000 to <strong>CA$142,000</strong>.</li>
<li>If it removes none, profit falls by 720,000 to a <strong>loss of CA$178,000</strong>.</li></ul>
<p>The speed of the response is worth up to CA$320,000. So the plan is written now: which routes combine, which overtime stops, which spending pauses, who calls the bank. The trigger is in lesson 13. Changes to jobs or hours have legal rules, so get advice from an employment lawyer or HR professional first.</p>
<p>For three ready-made scenarios for the economy, see <a href="../post/canada-sme-outlook-2027">Canada SME Outlook 2027</a>.</p>
<h3>Sources</h3>
<ul class="sources"><li>Schoemaker, P. J. H. (1995), <a href="https://sloanreview.mit.edu/article/scenario-planning-a-tool-for-strategic-thinking" rel="noopener">Scenario Planning: A Tool for Strategic Thinking</a>, <em>Sloan Management Review</em></li></ul>
""", ["Common mistakes: goals without choices, too many priorities, one option, no stop list, sunk cost.",
      "For two or three shocks, estimate the effect on profit and cash and write the first actions now.",
      "After losing a large customer, how fast you remove the cost decides how much profit you lose."],
 "Calculate your profit without your largest customer, once with all of its service cost removed and once with none removed.",
 "You have spent CA$80,000 on a project. Finishing costs CA$60,000 more and will bring CA$40,000. What should you do?",
 ["Stop, because finishing costs more than it brings", "Finish, because the CA$80,000 would be wasted", "Finish, because most of the money is already spent", "Wait until the project has recovered its past cost"], 0,
 "The 80,000 is gone either way. From today, you would pay 60,000 to receive 40,000."),

step("Your one-page strategy and annual plan", 8, r"""
<p>Now bring everything together. This page is short enough to fill in during one meeting and strong enough to run your year. Start with a rough version. You can improve it at the first quarterly review.</p>
<h3>Fill in your page</h3>
<table><thead><tr><th>Line</th><th>Fernhollow's answer</th><th>Your answer</th></tr></thead><tbody>
<tr><td>1. Facts: which group earns most, which earns least?</td><td>Grocers CA$700,000; restaurants CA$160,000 on CA$4.0 million of sales</td><td></td></tr>
<tr><td>2. Three-year goal</td><td>CA$800,000 operating profit on CA$17.8 million by 2029</td><td></td></tr>
<tr><td>3. Where we compete</td><td>Grow: independent cafés, bakeries and grocers in our delivery area. Keep on terms that pay: restaurants and the chain</td><td></td></tr>
<tr><td>4. How we win</td><td>Advice, small packs, a delivery time you can plan around</td><td></td></tr>
<tr><td>5. What we will not do</td><td>Calgary, home delivery, any customer above 25% of sales</td><td></td></tr>
<tr><td>6. Up to three priorities, with owners</td><td>Café program (Kwame), minimum order (Leila), ten grocers (Anneke)</td><td></td></tr>
<tr><td>7. First 90-day action for each</td><td>Trial until 12 cafés reorder at full price; tell all restaurants; sign three grocers</td><td></td></tr>
<tr><td>8. Six measures at most</td><td>The 2027 scorecard in lesson 10</td><td></td></tr>
<tr><td>9. Money: investment, profit, lowest cash month</td><td>CA$400,000; CA$542,000; CA$400,000 in June</td><td></td></tr>
<tr><td>10. What must be true, and how we test it</td><td>Cafés pay more for small packs; gate on 31 March</td><td></td></tr>
<tr><td>11. Two shocks and the first action</td><td>Tariff: second source. Chain leaves: combine routes</td><td></td></tr>
<tr><td>12. Review dates</td><td>First Tuesday monthly; half a day each quarter; October planning</td><td></td></tr>
</tbody></table>
<h3>A simple calendar</h3>
<ul><li><strong>September:</strong> facts, customer talks, market and competitors.</li>
<li><strong>October:</strong> options, estimates, choice.</li>
<li><strong>November:</strong> page, budget, capacity, triggers.</li>
<li><strong>December or January:</strong> tell everyone, then start.</li></ul>
<p>Not on this calendar? Start now and do a short version in four weeks.</p>
<h3>Where to go next</h3>
<ul><li><strong>Project Management Fundamentals</strong>: deliver your priorities on time.</li>
<li><strong>Pricing and Profit Margins for SMEs</strong>: set prices and stop discounts from draining profit.</li>
<li><strong>From Owner-Operator to Leader</strong>: hand over daily work so that you have time for the plan.</li>
<li><strong>Change Management Foundations</strong>: help people adopt the change.</li>
<li><strong>Sales and Operations Planning (S&amp;OP) for SMEs</strong>: match demand, supply and cash each month.</li>
<li><strong>Data and Dashboards for SMEs</strong>: show your measures clearly.</li>
<li><strong>Business Basics for Owners: Cash, Costs, Strategy and Sales</strong>: refresh the financial basics.</li></ul>
<p>Use the free <a href="../business-strategy-toolkit">Business Strategy Toolkit</a> to work through PESTLE, Five Forces, competitors, SWOT, TOWS and the page. Your answers stay in your browser unless you ask for the emailed report. Before a large investment or a loan, review your page with your accountant.</p>
""", ["One page connects facts, choices, priorities, money, tests, shocks and review dates.",
      "Plan from September to November, or do a short version in four weeks.",
      "A rough page that is reviewed every quarter beats a perfect one in a drawer."],
 "Fill in all twelve lines this week, even roughly. Mark the two weakest lines and give each an owner and a date.",
 "You have filled in the page, but line 5 (what we will not do) is empty. What does that suggest?",
 ["The hard choices have not been made yet", "The company has no weaknesses to fix", "The plan is ready to show to the bank", "The budget should be raised for new ideas"], 0,
 "Without a trade-off, the page is a list of wishes. Go back to lesson 1 and lesson 6."),
]

SCEN = dict(
 start="facts",
 curve_title="Projected strategy focus after the plan starts", curve_from_start=True, curve_start="start", curve_you="Your team's projected focus", curve_ref="A well-run first quarter",
 outcome_label="Outcome · 12 weeks after the plan starts",
 meters=[dict(key="adoption", label="Strategy focus", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "facts": dict(week="Week −12", title="How to start the planning",
   text="It is early October, a little later than planned. Anneke has booked the first planning session with her managers and asks you what should be on the table.",
   choices=[
    dict(label="Contribution by customer group, ten customer talks and a short view of competitors.", next="options", fx=dict(adoption=9, trust=8),
         why="Facts first. The table shows that restaurants bring a quarter of sales but little contribution, and the talk changes."),
    dict(label="A blank wall and sticky notes, so everyone can share ideas freely.", next="options", fx=dict(adoption=-5, trust=2),
         why="It is a pleasant day, but the ideas are opinions. Nobody can tell which ones would earn money."),
    dict(label="Last year's budget, so you can add a growth percentage to each line.", next="options", fx=dict(adoption=-7, trust=-3),
         why="This funds last year's strategy again. The loss on small deliveries stays hidden."),
   ]),
  "options": dict(week="Week −8", title="Two big bets",
   text="Calgary shows the higher NPV if the plan works: CA$331,313 against CA$176,764 for the café program. A manager says the numbers have decided.",
   choices=[
    dict(label="Choose Calgary, because its NPV and payback are both better.", next="tell", fx=dict(adoption=-9, trust=-4),
         why="The plan case ignores the risk. If it fails completely, its weighted NPV at a 60% chance is negative, and it cannot be tested cheaply first. Anneke's accountant raises the same concern, and the team returns to the café program with less time."),
    dict(label="Do half of each, so that no manager is disappointed.", next="tell", fx=dict(adoption=-8, trust=-5),
         why="Two half-funded projects share the same few people. This avoids the choice instead of making it. Anneke's accountant raises the same concern, and the team returns to the café program with less time."),
    dict(label="Add the chance of success, choose the café program and set a gate at 31 March.", next="tell", fx=dict(adoption=10, trust=6),
         why="The weighted result puts the café program ahead, and the trial tests the most doubtful assumption before the big spending."),
   ]),
  "tell": dict(week="Week −1", title="Telling the staff",
   text="The page is ready. Drivers have heard a rumour that routes will be cut. Anneke asks how to present the plan.",
   choices=[
    dict(label="Send the full 20-page plan by email, so that everybody has all the details.", next="offer", fx=dict(adoption=-5, trust=-5),
         why="Few people read it, and it does not answer the drivers' question about their own work."),
    dict(label="Brief supervisors, then give a short talk: why, what, what not, and what changes for each team.", next="offer", fx=dict(adoption=9, trust=11),
         why="Supervisors can answer questions, and drivers hear the truth about routes before the rumour grows."),
    dict(label="Tell only the managers for now, and tell the staff when the routes are final.", next="offer", fx=dict(adoption=-6, trust=-10),
         why="Silence feeds the rumour, and you lose the drivers' ideas about the new routes."),
   ]),
  "offer": dict(week="Week +6", title="A very tempting offer",
   text="The regional chain offers eight more stores: CA$1.2 million of extra sales. Its share would rise from about 24% to 29% of sales, and Kwame's team would have to set it up during the café work.",
   choices=[
    dict(label="Accept. Nobody says no to CA$1.2 million, and the plan can wait a quarter.", next="gate", fx=dict(adoption=-12, trust=-4),
         why="It breaks the 25% limit, uses the hours planned for the café program and gives your strongest buyer more power."),
    dict(label="Thank them, decline for this year with a clear reason, and put it on the October list.", next="gate", fx=dict(adoption=10, trust=7),
         why="The offer would add about CA$120,000 a year, but it breaks the 25% limit and makes losing the chain far more costly. A clear reason keeps the relationship and shows staff that the page is real."),
    dict(label="Accept half of the stores without telling the team that it breaks the limit.", next="gate", fx=dict(adoption=-8, trust=-9),
         why="Four stores still take the share above 25%. A limit that is broken in silence is no longer a limit."),
   ]),
  "gate": dict(week="Week +12", title="The gate",
   text="It is 31 March. The trial was done as planned, and 9 cafés are reordering at the full price. The rule was: 12 or more, build; 8 to 11, extend; fewer than 8, stop. The builder wants an answer today.",
   choices=[
    dict(label="Follow the rule: extend six weeks, ask the cafés that stopped why, and fix the offer.", next=None, fx=dict(adoption=10, trust=8),
         why="Nine is a sign of interest, not proof. Six weeks cost little compared with a room of CA$250,000."),
    dict(label="Sign the builder's contract. Nine is close to twelve, and momentum matters.", next=None, fx=dict(adoption=-8, trust=-3),
         why="If the rule changes when the result is inconvenient, it was not a rule. The main assumption is still not proven."),
    dict(label="Cancel the program and look at Calgary again.", next=None, fx=dict(adoption=-10, trust=-8),
         why="The rule says stop only below 8. Changing course now throws away what the trial has taught you."),
   ]),
 },
 endings=[
  dict(min=80, title="Focused and learning", text="The team knows the three priorities, says no to good offers that do not fit, and lets the gate decide. The café program moves forward with better facts."),
  dict(min=60, title="A good plan with leaks", text="Some choices were clear, but others were bent or not explained. The team works hard on too many things. Use the quarterly review to close the leaks."),
  dict(min=0, title="Busy, but no strategy", text="The page exists, but offers, rumours and habits make the decisions. Go back to the facts and make one clear choice. Then try again."),
 ],
 note="A teaching simulation: the effects are illustrative and chosen to reflect common patterns. They are not measured values.",
)

course = dict(
 id="business-strategy-and-annual-planning",
 title="Business Strategy and Annual Planning for SMEs",
 tagline="Find where your profit comes from, compare real options with numbers and turn one clear choice into a yearly plan.",
 summary=("A free, practical course on business strategy and annual planning for small and mid-sized companies: facts, options, NPV, budget and reviews. "
          "You will find which customers earn your profit, score your market and competitors, create real options and compare them with payback, net present value "
          "and the chance of success. Then you will put the strategy on one page, choose a few measures, build a budget with cash and capacity, run reviews, "
          "explain the plan to staff and prepare for shocks such as tariffs or losing a large customer. A fictional food distributor near Vancouver runs through every module. "
          "General education, not financial, tax or legal advice."),
 audience=["Owners and general managers who must choose where to invest next",
           "Department heads who own a priority, a budget or a team",
           "Finance and operations managers who build the annual plan",
           "Advisers who help small and mid-sized companies plan"],
 outcomes=["Tell a strategic choice from a goal, a tactic and an operational fix",
           "Find which customer groups earn your profit after the cost to serve",
           "Compare options with payback, net present value and the chance of success",
           "Write a strategy on one page, including what you will not do",
           "Build an annual plan that links priorities, people, budget and cash",
           "Run reviews with triggers and prepare for two or three shocks"],
 modules=[
  dict(title="Strategy Starts with Facts", summary="What strategy is, where profit really comes from, customer segments, industry forces and competitors.", steps=M1),
  dict(title="Choose, with Numbers", summary="Your advantage, real options, payback and net present value, chance of success and decision gates.", steps=M2),
  dict(title="From Choice to Annual Plan", summary="Strategy on a page, goals and measures, the budget and cash, quarterly milestones and capacity.", steps=M3),
  dict(title="Keep It Alive", summary="Reviews and triggers, telling staff, common mistakes and shocks, and your one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="bs-strategy-or-not", type="classify", title="Strategy, goal, tactic or fix?", after_step=4,
       intro="Nine lines from the first planning meeting at Fernhollow Foods (the fictional distributor in this course). Decide what each one is, then check your answers.",
       config=dict(categories=["Strategy choice", "Goal", "Tactic", "Operational fix"], items=[
        dict(text="Compete for independent cafés and bakeries on advice and small packs, and leave price-only buyers to others.", answer=0, why="It says where to compete, how to win and what to give up."),
        dict(text="Reach CA$17.8 million in sales by 2029.", answer=1, why="A result with a date. It does not say how you will get there."),
        dict(text="Send sample packs to 60 cafés in February.", answer=2, why="One action that carries out the café choice."),
        dict(text="Replace the cooler door that does not close well.", answer=3, why="It must be done, whatever the strategy is."),
        dict(text="Stay inside our own delivery area, and do not open in other provinces for now.", answer=0, why="It is a clear limit on where you compete. A competitor could sensibly choose the opposite."),
        dict(text="Raise on-time and in-full delivery from 94% to 97% this year.", answer=1, why="A measurable target. The actions that get you there are something else."),
        dict(text="Offer a free baking workshop to new bakery accounts in May.", answer=2, why="A specific action that supports the choice to win on advice."),
        dict(text="Correct the wrong product codes that cause picking errors.", answer=3, why="It makes existing work better but does not change how you compete."),
        dict(text="Refuse any customer that would bring more than 25% of sales, even when the offer is good.", answer=0, why="It gives up attractive sales in order to stay independent. That is a trade-off."),
       ])),
  dict(id="bs-option-compare", type="calc", title="Compare two options", after_step=8,
       intro="Enter two options and compare payback, net present value and the chance-weighted result. The default numbers are Fernhollow's café program (A) and Calgary branch (B) from lessons 7 and 8.",
       config=dict(calc="strategy_options", note="Same simple model as in the lessons: equal cash every year, before tax and loan payments, nothing after the last year. In the chance-weighted rows, the option brings either the full yearly cash or nothing at all. That is stricter than a normal weak result, so do not reject an option on this number alone. Fernhollow's gap of CA$155,461 shrinks to CA$22,085 when failure means the low case. A way to compare and discuss, not financial advice.")),
  dict(id="bs-plan-sim", type="scenario", title="Lead the planning cycle", after_step=14,
       intro="You advise Anneke, the owner of Fernhollow Foods, a fictional food distributor near Vancouver. Make five decisions, from the first planning session to the end of the first quarter, and watch strategy focus and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Both are needed", title="Strategy and good operations", caption="Switch between the two. Good operations keep you in the game; strategy decides which game.",
       config=dict(neutral=True,
                   left=dict(title="Strategy", points=["Choose where to compete", "Be different on purpose", "Give something up", "Example: cafés, not homes"]),
                   right=dict(title="Operations", points=["Do existing work better", "Fewer errors, lower cost", "Good practice can be copied", "Example: a barcode check"]))),
  dict(step=2, type="bars", title="Customer contribution by group", caption="Fernhollow's groups after the cost to serve. Restaurants buy as much as the chain, but leave far less.",
       config=dict(unit="thousand dollars", total=False, items=[dict(label="Grocers", value=700), dict(label="Cafés", value=540), dict(label="Restaurants", value=160, highlight=True), dict(label="Chain", value=400)],
                   note="Sales: grocers 5,000, cafés 3,000, restaurants 4,000, chain 4,000. Total contribution: 1,800.")),
  dict(step=8, type="flow", title="From estimate to decision", caption="Click each step to see what Fernhollow did. Do not skip the third step: it tells you what to test.",
       config=dict(steps=[dict(label="Estimate", text="Investment, extra yearly cash, years and required return for each option."),
                          dict(label="Weight", text="Add the chance of success. A: 85%. B: 60%. The order of the options changes."),
                          dict(label="Question", text="What must be true? Find the condition you doubt most: cafés pay more for small packs."),
                          dict(label="Test", text="Spend CA$15,000 on a trial before CA$250,000 on a room."),
                          dict(label="Decide", text="At the gate, count the cafés that reorder at full price: 12 or more, build. 8 to 11, extend. Fewer than 8, stop.")])),
  dict(step=9, type="stack", title="What holds up what", caption="Click each layer. Each layer must support the one above it.",
       config=dict(top_label="Three-year goal: CA$800,000", hint="Read from the bottom up: facts support choices, and choices support priorities.", layers=[
        dict(label="Facts", text="Contribution by customer group, market size, five forces and the competitor matrix."),
        dict(label="Where we compete", text="Grow with independent cafés, bakeries and grocers in our own delivery area. Keep restaurants and the chain only on terms that pay."),
        dict(label="How we win", text="Product advice, small packs and a delivery time that customers can plan around."),
        dict(label="What we will not do", text="No Calgary for now, no home delivery, no customer above 25% of sales."),
        dict(label="Three priorities", text="Café program, restaurant minimum order and ten new grocers. Each has an owner and a first 90-day action.")])),
  dict(step=12, type="timeline", title="Fernhollow's 2027 by quarter", caption="Click each quarter. The online ordering portal moved to the last quarter so that the work fits the hours.",
       config=dict(phases=[dict(label="Jan-Mar", title="Prove", items=["Café trial with a co-packer", "Room plans sent for approval", "Restaurants told; new routes drawn", "Three grocers signed", "Gate on 31 March"]),
                           dict(label="Apr-Jun", title="Build", items=["Repacking room built", "Minimum order and new routes start 1 April", "Routes corrected in the first weeks"]),
                           dict(label="Jul-Sep", title="Launch", items=["Room opens 1 July", "Small packs for all cafés", "Seven grocers signed in total"]),
                           dict(label="Oct-Dec", title="Grow and plan", items=["Ten grocers by 30 November", "Upgrade the ordering portal", "October planning for 2028"])])),
  dict(step=13, type="cycle", title="The planning year", caption="Click each stage. The cycle repeats every year, and the quarterly review can send you back to any stage.",
       config=dict(center="1 year", stages=[
        dict(label="Facts", text="September: contribution, customers, market and competitors."),
        dict(label="Choose", text="October: options, estimates, tests and one clear choice."),
        dict(label="Plan", text="November: the page, the budget, capacity and triggers."),
        dict(label="Do", text="From January: milestones, with a 60-minute review every month."),
        dict(label="Review", text="Each quarter, half a day: is it working, and are the assumptions still true?")])),
 ],
 exam=[
  E("A competitor could sensibly choose the opposite of your statement. What does this suggest?", ["It may be a real strategic choice", "It is probably a mistake to keep it", "It is a goal that needs a clear date", "It is an operational fix for the team"], 0, "A real choice has a sensible alternative that you gave up."),
  E("'Increase profit by 15% next year' is on your strategy page as the strategy. What is missing?", ["The choices that would produce it", "A higher target, to push the team", "The names of all the employees", "A comparison with last year's sales"], 0, "It is a goal. A strategy says where and how you will win, and what you give up."),
  E("Customer group X buys CA$2.0 million at a 25% gross margin and costs CA$350,000 to serve. Group Y buys CA$1.2 million at 30% and costs CA$160,000. Which has the higher customer contribution?", ["Y, by CA$50,000", "X, by CA$140,000", "X, by CA$800,000", "Both are equal"], 0, "X: 500,000 − 350,000 = 150,000. Y: 360,000 − 160,000 = 200,000."),
  E("A delivery costs CA$45 and your gross margin is 30%. What order size just covers the delivery?", ["CA$150", "CA$135", "CA$58.50", "CA$64"], 0, "45 ÷ 0.30 = CA$150."),
  E("Small accounts lose money because of many tiny deliveries. What should you normally try first?", ["A minimum order or fewer delivery days", "Close all of these accounts this week", "A discount, to make them order more often", "Move the cost into the shared overhead"], 0, "Fix the reason for the loss first. Moving a cost to overhead only hides it."),
  E("Which question gives the most useful fact in a customer talk?", ["Tell me about the last time you changed supplier", "Would you buy from us if we were a bit cheaper?", "Do you agree that our service is excellent?", "How much might you spend with us in five years?"], 0, "Past behaviour is a fact. The others invite guesses or polite answers."),
  E("In the toolkit's method, a force has ratings of 4, 3 and 4. What is the pressure?", ["High", "Medium", "Low", "Not enough data"], 0, "The average is 3.7. An average of 3.5 or more is high."),
  E("Your workshop software is useful, but every rival can buy the same package. What is it, in VRIO terms?", ["Valuable but not rare, so only equal", "Valuable and rare, so a real advantage", "Rare but not valuable, so a weakness", "Hard to imitate, so a lasting advantage"], 0, "It is needed to compete, but it does not set you apart."),
  E("Why should 'continue as today' be on the list of options?", ["It is a real choice with its own costs and risks", "It is the safest option in almost every market", "It is needed to reach the right number of options", "It lets the team avoid the work of estimating"], 0, "Comparing against it shows the cost of not acting."),
  E("An option needs CA$150,000 and brings CA$60,000 a year. What is the payback?", ["2.5 years", "0.4 years", "4.0 years", "3.5 years"], 0, "150,000 ÷ 60,000 = 2.5 years."),
  E("At your required return, the 5-year factor is 3.6. An option needs CA$250,000 and brings CA$80,000 a year. What does NPV tell you?", ["CA$38,000: it beats your required return", "CA$150,000: it beats your required return", "−CA$38,000: it misses your required return", "Zero: it exactly meets your required return"], 0, "80,000 × 3.6 = 288,000. Minus 250,000 gives +38,000."),
  E("Option P needs CA$280,000. If it works (a 50% chance), it is worth CA$600,000 today; if not, nothing. What is its chance-weighted NPV?", ["CA$20,000", "CA$320,000", "CA$160,000", "−CA$20,000"], 0, "0.5 × 600,000 − 280,000 = CA$20,000."),
  E("A colleague wants to use a low chance of success and also a much higher discount rate because of the same risk. What is wrong?", ["The same risk is counted twice", "The discount rate must always be zero", "A chance can never be used with NPV", "Nothing: more caution is always better"], 0, "Put the risk in one place. Otherwise good options look bad."),
  E("When should you set the pass or stop rule for a trial?", ["Before the trial starts", "When half of the results are in", "After you have seen the final result", "Only if the trial goes badly"], 0, "A rule written after the result is easy to bend."),
  E("A manager says: 'We need daily service to stay strong while we change one part of the business. Which method watches the whole company?' What fits best?", ["A small balanced scorecard", "Stretch OKRs for each person", "A five forces analysis", "A list of all open projects"], 0, "The scorecard looks at finance, customers, processes and learning together. OKRs focus on a change."),
  E("The owner of a priority has 8 project hours a week for 13 weeks. The plan needs 140 hours. What does the arithmetic show?", ["36 hours too much", "104 hours too much", "It fits, with 36 hours left", "12 hours too much"], 0, "8 × 13 = 104 hours available. 140 − 104 = 36 hours too much."),
  E("In a budget meeting, a top priority has no cost, no hours and no budget line. What is the best next step?", ["Fund and staff it, or take it off the list", "Keep it as it is, to motivate the team", "Give it to the finance manager to own", "Add a general 3% to the overhead lines"], 0, "Without people and money it is a wish. Decide openly."),
  E("The team did all the planned work well, but customers do not want the offer at that price. What should you review first?", ["The assumption about price and need", "The number of hours the team works", "The length of the monthly meeting", "The way the team records its results"], 0, "The work was done, so an assumption was wrong."),
  E("A large customer has a gross margin of CA$300,000 and a service cost of CA$180,000 a year. It leaves, and you can remove only CA$60,000 of the cost. How much yearly profit do you lose?", ["CA$240,000", "CA$120,000", "CA$300,000", "CA$180,000"], 0, "300,000 of margin is gone and 60,000 of cost is saved: 240,000."),
  E("In May, a good idea arrives that is not on your strategy page. The team is at full capacity. What is the best rule?", ["Start it only if it fits and replaces something", "Start it now, because good ideas are rare", "Reject it for good, because the plan is fixed", "Give it to the busiest and best manager"], 0, "It must fit the page and the limits and take the place of equal work. If not, it waits for the yearly planning."),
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
course["workbook"] = dict(href="assets/downloads/Chmltech_Strategy_Planning_Workbook.xlsx", label="Strategy and Annual Planning Workbook")

if __name__ == "__main__":
    write(course, "business-strategy", __file__, lengths=True, shuffle_seed=2202, links=True)
