"""Deep-dive sections, practice problems, capstone case and extra exam questions for pricing_margins.py (Draft V4, Dec 2026).
All company numbers are invented and were recomputed in Python. DEEP[lesson] = (title, html); PRACTICE[lesson] = [(question, solution html), ...]."""
from _common import E

DEEP = {
3: ("Growth that crosses a step, and products that look like losers", r"""
<p>A builder offers Alderpoint a yearly contract for extra wall bays at CA$360. (This is below Alderpoint's usual floor, so Lena must decide. Lesson 13 explains the rule.) Each bay contributes 360 − 240 = CA$120. Arjun says, "The more, the better." Marta checks where the costs jump.</p>
<h4>Find each step before you say yes</h4>
<ul><li>The van has room for 600 more bays a year. After that, a second van with a driver costs CA$66,000 a year.</li>
<li>The crew has 1,000 free hours, enough for 1,000 bays. After that, she needs one more person: CA$72,000 a year, for up to 1,600 more bays.</li></ul>
<table><thead><tr><th>Extra bays a year</th><th>Contribution (CA$)</th><th>Step costs (CA$)</th><th>What is left (CA$)</th></tr></thead><tbody>
<tr><td>600</td><td>72,000</td><td>0</td><td><strong>72,000</strong></td></tr>
<tr><td>1,000</td><td>120,000</td><td>66,000</td><td>54,000</td></tr>
<tr><td>1,200</td><td>144,000</td><td>138,000</td><td><strong>6,000</strong></td></tr>
<tr><td>1,800</td><td>216,000</td><td>138,000</td><td>78,000</td></tr>
<tr><td>2,600</td><td>312,000</td><td>138,000</td><td>174,000</td></tr>
</tbody></table>
<p>At 1,200 bays, Alderpoint works twice as hard as at 600 and keeps almost nothing. To do better than the 600 bays, it needs (72,000 + 138,000) ÷ 120 = 1,750. The worst place to stop is just after a step.</p>
<h4>Rent the step before you buy it</h4>
<p>A carrier would deliver the bays above 600 for CA$28 more each. For 1,000 bays, that is 400 × 28 = CA$11,200 instead of CA$66,000. Now 1,000 bays leave CA$108,800, clearly better than 600. The van is cheaper only after 66,000 ÷ 28 = 2,357 bays above the limit. Overtime, a carrier or an outside shop costs more per unit, but it stops when the orders stop. A van does not.</p>
<h4>The product that "loses money"</h4>
<p>The bookkeeper shows a small product line with a loss of CA$16,000:</p>
<table><thead><tr><th>CA$ a year</th><th>In the report</th><th>If the product is dropped</th></tr></thead><tbody>
<tr><td>Sales</td><td>180,000</td><td>180,000 is lost</td></tr>
<tr><td>Variable costs</td><td>−126,000</td><td>126,000 is saved</td></tr>
<tr><td>Share of fixed costs</td><td>−70,000</td><td>Only 12,000 really stops</td></tr>
<tr><td><strong>Effect on profit</strong></td><td>−16,000</td><td><strong>−42,000</strong></td></tr>
</tbody></table>
<p>The other CA$58,000 of fixed cost stays, and moves to the products that remain. Dropping the line makes profit worse, unless the freed hours can earn more than CA$42,000 elsewhere.</p>
<h4>What experienced people check</h4>
<ul><li><strong>Does the cost really stop?</strong> Ask for the name of the invoice, the lease or the person. "It is allocated" is not an answer.</li>
<li><strong>How fast does it stop?</strong> Costs climb a step in a week and come down in a year.</li>
<li><strong>What is the period?</strong> A contract for three years deserves full cost, not only the steps you can see today.</li></ul>
"""),
4: ("Two segments, and how wrong a value estimate can be", r"""
<p>The estimate of CA$450 belongs to one store chain. Arjun repeats the work for two other kinds of buyer.</p>
<table><thead><tr><th>CA$ per bay</th><th>Clinic group</th><th>Self-storage owner</th></tr></thead><tbody>
<tr><td>Next best choice</td><td>440</td><td>360</td></tr>
<tr><td>Smooth finish, less cleaning</td><td>+52</td><td>0</td></tr>
<tr><td>Faster installation</td><td>+30 (no night work)</td><td>+22.50 (own staff, 45 minutes at CA$30)</td></tr>
<tr><td>Extra documents, or a longer wait</td><td>−12</td><td>−7.50</td></tr>
<tr><td><strong>Estimated value</strong></td><td><strong>510</strong></td><td><strong>375</strong></td></tr>
</tbody></table>
<p>At the trade price of CA$414, the clinic group gets a bargain, and the storage owner never buys. One price is wrong for both.</p>
<h4>Change the offer, not only the price</h4>
<p>A lower price for one buyer soon becomes the price for all. Alderpoint can build two offers instead:</p>
<ul><li><strong>Clinic version, CA$465:</strong> smooth finish, cleaning documents, night delivery. It costs CA$15 more to supply.</li>
<li><strong>Basic version, CA$365:</strong> one colour, picked up at the shop. Its variable cost is CA$215, so it still contributes CA$150.</li></ul>
<p>Each buyer chooses. The difference in price has a reason that Arjun can say out loud to anyone.</p>
<h4>How wrong could CA$450 be?</h4>
<p>Go back to the store chain and give every line a low and a high figure:</p>
<table><thead><tr><th>CA$ per bay</th><th>Low</th><th>Estimate</th><th>High</th><th>Spread</th></tr></thead><tbody>
<tr><td>Next best choice</td><td>380</td><td>390</td><td>400</td><td>20</td></tr>
<tr><td>Installation saving (20, 45 or 60 minutes at CA$80 an hour)</td><td>27</td><td>60</td><td>80</td><td><strong>53</strong></td></tr>
<tr><td>Fewer replacement parts</td><td>0</td><td>10</td><td>15</td><td>15</td></tr>
<tr><td>Longer delivery</td><td>−25</td><td>−10</td><td>−5</td><td>20</td></tr>
<tr><td><strong>Value</strong></td><td><strong>382</strong></td><td><strong>450</strong></td><td><strong>490</strong></td><td></td></tr>
</tbody></table>
<p>The real figure is probably between these ends, because it is rare that every line is low at once. But note two things. At the low end, CA$414 is already too much. And one line, the minutes saved, causes half of the doubt. So the next step is not a better spreadsheet. It is a stopwatch on three installations.</p>
<h4>Where the method misleads</h4>
<ul><li><strong>The saving lands in another budget.</strong> The store manager gains 45 minutes, but the buyer is judged on unit price. Bring the person who feels the saving into the talk.</li>
<li><strong>The customer does not believe it.</strong> Value that you cannot show is worth little in a negotiation. Measure it together, and claim only what you have measured.</li>
<li><strong>The next best choice is to do nothing.</strong> Then your competitor is the old shelf, and it is free.</li></ul>
"""),
5: ("When volume falls, or when a machine is the limit", r"""
<p>The rates of CA$45 and CA$50 stand on a plan: 22,400 chargeable hours. What if the hours do not come?</p>
<h4>The same people, fewer hours</h4>
<table><thead><tr><th>Chargeable hours sold</th><th>Crew rate</th><th>Overhead rate</th><th>Together</th><th>Full cost of the clinic job</th></tr></thead><tbody>
<tr><td>22,400 (plan)</td><td>45.00</td><td>50.00</td><td>95.00</td><td>6,600</td></tr>
<tr><td>19,600 (−12.5%)</td><td>51.43</td><td>57.14</td><td>108.57</td><td>7,007</td></tr>
<tr><td>16,800 (−25%)</td><td>60.00</td><td>66.67</td><td>126.67</td><td>7,550</td></tr>
</tbody></table>
<p>If Alderpoint sells 19,600 hours and still quotes with CA$95, it fails to recover 2,800 × 95 = CA$266,000. Last year's whole operating profit was CA$272,000. And the real damage is larger, because the missing hours would also have paid for machines and earned some profit. If the plan was last year's volume, 12.5% less work takes 12.5% of the CA$2,640,000 contribution, or CA$330,000. The profit becomes a loss of CA$58,000, although nobody made a mistake on any job.</p>
<h4>Should Wen raise the rates?</h4>
<p>Not automatically. If she puts CA$108.57 in every quote, prices rise just when orders are weak. She loses more jobs, the hours fall again, and the rates rise again. This is a well-known trap. A better habit has three parts:</p>
<ol><li>Set rates on a <strong>normal</strong> year, not on this month.</li>
<li>Show the unsold hours on a separate line each month, in dollars. It is a sales or capacity problem, not a job cost.</li>
<li>If orders stay low for two or three quarters, or a large customer has gone for good, cut fixed costs or change the plan. Then reset the rates once.</li></ol>
<p>Keeping the rate does not remove the loss. It only avoids making it worse.</p>
<h4>When a machine is the limit</h4>
<p>Overhead here follows crew hours. That hides jobs that use a lot of machine time. Compare the clinic wall with an order for perforated panels:</p>
<table><thead><tr><th></th><th>Clinic wall</th><th>Panels</th></tr></thead><tbody>
<tr><td>Price (CA$)</td><td>7,500</td><td>6,000</td></tr>
<tr><td>Variable cost (CA$)</td><td>3,390</td><td>2,900</td></tr>
<tr><td>Crew hours; machine hours</td><td>30; 6</td><td>12; 14</td></tr>
<tr><td>Full cost (CA$)</td><td>6,600</td><td>4,880</td></tr>
<tr><td>Margin after full cost</td><td>12.0%</td><td><strong>18.7%</strong></td></tr>
<tr><td>Contribution per crew hour (CA$)</td><td>137</td><td><strong>258</strong></td></tr>
<tr><td>Contribution per machine hour (CA$)</td><td><strong>685</strong></td><td>221</td></tr>
</tbody></table>
<p><strong>Contribution per limited hour</strong> is:</p>
\[ \frac{\text{price} - \text{variable cost}}{\text{hours on the limit}} \]
<p>If the crew is the limit, take the panels. If the laser cutter is full, the clinic wall earns three times as much from each of its hours. The margin percentage cannot tell you this.</p>
<h4>What experienced people check</h4>
<ul><li>What is the limit <em>this month</em>? It can move from the laser to the crew, or to the coating supplier.</li>
<li>Do estimated hours include setup, programming and rework?</li>
<li>When did anyone last compare the 1,600 hours with real time sheets?</li></ul>
"""),
6: ("Setup time, small quantities and the chance of winning", r"""
<h4>Why ten pieces are never a tenth of a hundred</h4>
<p>A customer wants small steel brackets. Setup takes 3 crew hours and 1 machine hour, whatever the quantity: 3 × 95 + 60 = CA$345. After that, each bracket costs CA$30.50 in material, crew, machine and overhead.</p>
<table><thead><tr><th>Quantity</th><th>Setup per piece</th><th>Full cost per piece</th><th>Price at a 12% margin</th></tr></thead><tbody>
<tr><td>5</td><td>69.00</td><td>99.50</td><td>113.07</td></tr>
<tr><td>20</td><td>17.25</td><td>47.75</td><td>54.26</td></tr>
<tr><td>100</td><td>3.45</td><td>33.95</td><td>38.58</td></tr>
</tbody></table>
<p>The buyer asks, "Can I have 20 at the price for 100?" That gives 20 × 38.58 = CA$772 for work that costs CA$955. The answer is a clear structure: <strong>CA$392 for setup, plus CA$34.66 a piece</strong>. The total covers the cost at every quantity, and the customer sees why a larger order is cheaper. A minimum order does the same job more simply.</p>
<h4>The best price depends on your chance and your order book</h4>
<p>Wen looks at past quotes for jobs like the clinic wall and estimates the chance of winning at three prices. The variable cost is CA$3,390. In a full shop, the job also pushes out CA$4,800 of contribution.</p>
<table><thead><tr><th>Price (CA$)</th><th>Chance of winning</th><th>Average gain per quote, free hours (CA$)</th><th>Average gain per quote, full shop (CA$)</th></tr></thead><tbody>
<tr><td>7,000</td><td>50%</td><td><strong>1,805</strong></td><td>−595</td></tr>
<tr><td>7,500</td><td>40%</td><td>1,644</td><td>−276</td></tr>
<tr><td>8,200</td><td>25%</td><td>1,203</td><td><strong>+3</strong></td></tr>
</tbody></table>
<p>For example, 50% × (7,000 − 3,390) = 1,805. With free hours, the lower price earns more on average. When the shop is full, only the highest price avoids a loss. Same job, same customer, different answer.</p>
<p>Do not trust the third digit. The chances are estimates from a log, and a small error changes the winner. Lower prices also teach customers what to expect next time. Use the table to see the direction, then decide.</p>
<h4>A win rate can hide two businesses</h4>
<p>Alderpoint won 40 of 100 custom quotes. Split them by fit:</p>
<ul><li>60 quotes for work it does well: 36 won, or 60%.</li>
<li>40 quotes for work outside its strengths: 4 won, or 10%.</li></ul>
<p>Each quote takes about 6 hours. The second group used 240 hours to win four jobs. Wen now answers these requests the same day with a rough price range. She prepares a full quote only if the range is acceptable.</p>
<h4>What experienced people check</h4>
<ul><li><strong>You win almost everything.</strong> Your price is probably too low, or your estimate has forgotten something.</li>
<li><strong>You win the jobs with the largest estimating errors.</strong> When you are far below the others, look for the missing line before you celebrate.</li></ul>
"""),
7: ("Overtime, a customer who may leave, and a fair test", r"""
<h4>A price cut in a shop that is almost full</h4>
<p>You have seen a shop with free time and a full one. Most shops are between the two. Take the cut from CA$400 to CA$380. It gives away 3,000 × 20 = CA$60,000. Suppose the crew has only 300 free hours this year, and every bay after that needs overtime.</p>
<ul><li>The first 300 extra bays earn 140 each: CA$42,000.</li>
<li>Each later bay earns 95, so 18,000 ÷ 95 = 190 more are needed.</li></ul>
<p>Break-even is about <strong>490 extra bays</strong>, or 16.3%. With 700 extra bays, the gain is 42,000 + 400 × 95 − 60,000 = CA$20,000. That is a lot of overtime for a small gain.</p>
<h4>One customer, two possible results</h4>
<p>Harbourline does not leave by 5%. It stays or it goes. After the increase, its pocket price rises from CA$370 to 420 × 0.95 − 10 = CA$389. (The 5% is its rebate plus its payment discount.) So if it stays, Alderpoint gains 19 × 1,440 = CA$27,360 a year. If it leaves, Alderpoint loses CA$187,200.</p>
<p>How sure must Lena be? Divide the gain if they stay by the gain plus the loss if they leave. The increase pays, on average, if the chance of leaving is below:</p>
\[ \frac{27\,360}{27\,360 + 187\,200} = 12.8\% \]
<p>If Arjun thinks the chance is 5%, go. If it is 20%, a plain increase is a bad bet.</p>
<p>This assumes only two results, counts one year, and treats both dollar figures as exact. It also assumes that Harbourline would surely stay without the increase, and that the crew is paid for the whole year in either case. If the crew could shrink by those 1,440 hours, the loss would be CA$122,400 and the limit 18.3%. If the loss would last for several years, count those years on both sides.</p>
<p>Three more things can change the answer:</p>
<ul><li><strong>Can you refill the hours?</strong> If half of the freed hours went to other bays at CA$160, the loss would fall to CA$72,000, and the limit would rise to 27.5%.</li>
<li><strong>Can you make a better offer?</strong> The trade in Lesson 11 brings a pocket price of CA$391.02, or about CA$30,300 a year, with less risk of losing the customer.</li>
<li><strong>Can you survive the bad result?</strong> An average is for a bet that you make many times. You make this one once. A loss of CA$187,200 would take most of a CA$272,000 profit.</li></ul>
<p>(Lesson 11 shows the trade ahead by about CA$2,300. The full pocket figures give 2,900, because a lower invoice also means a smaller rebate and payment discount.)</p>
<h4>Test on one group, and keep a second one</h4>
<p>Alderpoint raises the price for 60 similar small customers and leaves 60 others unchanged. After three months, orders fell by 6% in the first group and by 4% in the second. The increase explains only about 2 points. The market did the rest. Without the second group, Lena would blame the price for everything.</p>
<p>Keep the groups similar, and decide the length before you start. Remember the limits: groups this small move by chance, customers talk to each other, and some leave only when their contract ends.</p>
"""),
8: ("Three customers, three waterfalls", r"""
<p>Alderpoint now builds the waterfall for two more trade customers. All three buy the same wall bay.</p>
<table><thead><tr><th>CA$ per bay</th><th>Harbourline</th><th>Regional dealer</th><th>Clinic group</th></tr></thead><tbody>
<tr><td>List price</td><td>460.00</td><td>460.00</td><td>460.00</td></tr>
<tr><td>Trade discount</td><td>−46.00</td><td>−46.00</td><td>−46.00</td></tr>
<tr><td>Project discount</td><td>−14.00</td><td>0</td><td>0</td></tr>
<tr><td><strong>Invoice price</strong></td><td><strong>400.00</strong></td><td><strong>414.00</strong></td><td><strong>414.00</strong></td></tr>
<tr><td>Year-end rebate (3%, 5%, none)</td><td>−12.00</td><td>−20.70</td><td>0</td></tr>
<tr><td>Early-payment discount, 2%</td><td>−8.00</td><td>−8.28</td><td>0</td></tr>
<tr><td>Cost of waiting, at 8% a year</td><td>0 (pays early)</td><td>−6.81 (75 days)</td><td>−2.72 (30 days)</td></tr>
<tr><td>Extra trips and returns</td><td>−10.00</td><td>−12.00</td><td>0</td></tr>
<tr><td><strong>Pocket price</strong></td><td><strong>370.00</strong></td><td><strong>366.21</strong></td><td><strong>411.28</strong></td></tr>
<tr><td>Pocket margin, after CA$240</td><td>35.1%</td><td>34.5%</td><td>41.6%</td></tr>
</tbody></table>
<h4>What the invoice did not say</h4>
<p>The dealer pays CA$14 more than Harbourline on paper, and leaves less in your pocket. It is also below the 35% floor that Lesson 13 sets. Two lines look strange, so Wen opens the file:</p>
<ul><li>The 5% rebate is for 200 bays a year. The dealer bought 162 and received it anyway.</li>
<li>The 2% discount is for payment in 10 days. The dealer takes it and pays after 75.</li></ul>
<p>Nobody checked either condition. Together they cost 28.98 × 162 = about CA$4,700 a year. No new price is needed here. Alderpoint only has to apply the terms that both sides already agreed, after a friendly call.</p>
<h4>What does "2% for early payment" really cost?</h4>
<p>Harbourline pays in 10 days instead of 30. You give 2% to get 98% of the money 20 days sooner. As a yearly rate:</p>
\[ \frac{2}{98} \times \frac{365}{20} = 37\% \]
<p>Alderpoint borrows at 8%. Waiting 20 days for CA$400 would cost only CA$1.75, so the CA$8 discount is an expensive loan. Over 1,440 bays, the difference is about CA$9,000 a year. It can still make sense if cash is very short or if the customer often pays late. Do not end it in the same week as a price increase. Keep it as something to trade.</p>
<h4>How to judge a hard line</h4>
<ul><li><strong>Would this cost stop without this customer?</strong> If yes, it belongs in the waterfall. If it is shared, note your rule for dividing it.</li>
<li><strong>Is it a price cut or a service?</strong> An extra trip that saves the customer money can be sold. A forgotten rebate is only a leak.</li>
<li><strong>Do not count twice.</strong> If normal delivery is already in the CA$240, only the extra trips go here.</li></ul>
"""),
9: ("What to do with your worst account", r"""
<p>A trade customer, a hotel fit-out firm, buys for CA$60,000 a year. Contribution is CA$24,000, or 40%. Then Wen adds the cost to serve:</p>
<table><thead><tr><th>CA$ a year</th><th>Today</th><th>After repair</th></tr></thead><tbody>
<tr><td>Contribution</td><td>24,000</td><td>24,000</td></tr>
<tr><td>Fees for drawing changes (60 h × 85)</td><td>0</td><td>+5,100</td></tr>
<tr><td>Rebate</td><td>−1,800</td><td>−1,800</td></tr>
<tr><td>Rush trips</td><td>−2,700</td><td>−1,200</td></tr>
<tr><td>Drawing and office time (260 h, then 120 h, at 60)</td><td>−15,600</td><td>−7,200</td></tr>
<tr><td>Returns</td><td>−4,500</td><td>−2,250</td></tr>
<tr><td>Paying 60 days late, at 8%</td><td>−789</td><td>−789</td></tr>
<tr><td><strong>After cost to serve</strong></td><td><strong>−1,389</strong></td><td><strong>+15,861</strong></td></tr>
</tbody></table>
<h4>"It loses money, so let it go"?</h4>
<p>Ask which costs really stop. The rebate, trips, returns and late payment do: CA$9,789. The office team stays on salary. So if the account leaves, Alderpoint loses 24,000 and saves 9,789. Profit <strong>falls</strong> by CA$14,211.</p>
<p>The exception is important. If those 260 hours could do other work worth more than 14,211 ÷ 260 = CA$55 an hour, letting go is right. In a busy drawing office, that is quite possible. In a quiet one, it is not.</p>
<h4>Repair first</h4>
<p>The right-hand column comes from three changes, not from a price increase: two free rounds of drawing changes and then CA$85 an hour, rush trips only when the customer pays for them or plans ahead, and a check of measurements before cutting. The figures are targets. Be careful with the result: CA$8,400 of the improvement is office time, and it becomes money only if those 140 hours do other useful work. Without that, the gain is CA$8,850. Look again after two quarters.</p>
<h4>An average order hides the bad orders</h4>
<p>The 200 online orders average CA$450. Each costs CA$150 to deliver and handle, and leaves 45% − 2.4% for card fees = 42.6% of its value. So an order pays for itself only above 150 ÷ 0.426 = <strong>CA$352</strong>.</p>
<ul><li>80 orders of CA$200 lose CA$65 each: −CA$5,184.</li>
<li>120 orders of about CA$617 earn CA$113 each: +CA$13,524.</li></ul>
<p>Together they give the CA$8,340 in the lesson. A minimum order near CA$350 attacks the right group, if the office can use the time. CA$90 of the CA$150 is salaried office work. If those hours would stay empty, an order pays for itself above 60 ÷ 0.426 = CA$141, and a CA$200 order adds about CA$25. Then make small orders cheaper to handle before you refuse them.</p>
<p>A price increase for all would punish the good ones. If you prefer a fee that every buyer must pay, it belongs in the advertised price (Lesson 15).</p>
<h4>Before you end a relationship</h4>
<ol><li>Check the contract, open orders and money owed.</li>
<li>Offer the new terms in writing, with a date. Many "bad" customers accept, because nobody ever told them.</li>
<li>If they decline, finish the open work well. People remember the ending.</li></ol>
"""),
11: ("One negotiation, move by move", r"""
<p>Suppose Harbourline's buyer had fought harder. Before the meeting, Arjun writes a price list for concessions. All values are for 1,440 bays a year, counted on the invoice as in the lesson.</p>
<table><thead><tr><th>Item</th><th>Value to Alderpoint (CA$ a year)</th></tr></thead><tbody>
<tr><td>Each 1% off CA$420</td><td>−6,048</td></tr>
<tr><td>Price fixed for 12 months, instead of 6</td><td>−2,880 (if cost rises by CA$4 in the second half)</td></tr>
<tr><td>Two scheduled deliveries a month</td><td>+14,400</td></tr>
<tr><td>Standard colours only</td><td>+4,320 (CA$3 a bay)</td></tr>
</tbody></table>
<h4>The conversation</h4>
<table><thead><tr><th>Move</th><th>What is said</th><th>Total so far</th></tr></thead><tbody>
<tr><td>1. Buyer</td><td>"5% off, or we look elsewhere." Arjun gives no number. He asks, "Compared with what?"</td><td>0</td></tr>
<tr><td>2. Buyer</td><td>"I have an offer at 398." Arjun asks what it includes. Freight of CA$12 is extra, so it is really 410, and it takes 45 minutes longer to install</td><td>0</td></tr>
<tr><td>3. Arjun</td><td>"If you take two scheduled deliveries, then we can do 2%."</td><td>+2,304</td></tr>
<tr><td>4. Buyer</td><td>"Fine, but 3.5%." Arjun: "If you also order standard colours, then 3%. That is CA$407.40."</td><td>+576</td></tr>
<tr><td>5. Buyer</td><td>"And fix it for a year." Arjun: "If you commit to 1,440 bays, then yes, with a clause for steel."</td><td>+576</td></tr>
<tr><td>6. Buyer</td><td>"Round it to 405 and we sign." That is CA$3,456 for a round number. Arjun: "407.40 is the price. I can give you a named contact and a fixed delivery day."</td><td>+576</td></tr>
</tbody></table>
<p>They sign at CA$407.40. The buyer reports 3% to the boss. Alderpoint is no worse off, as long as the steel clause returns the CA$4 rise from his list. With a threshold as in Lesson 12, it would not, and the total would fall to −CA$2,304. In return, there is a volume commitment. "Meeting in the middle" at 2.5% for nothing would have cost CA$15,120.</p>
<h4>Did Arjun stay inside the rules?</h4>
<p>After the increase, the list is CA$483 and the trade price is CA$434.70. So CA$407.40 is 6.3% below the trade price, inside his 7% limit (Lesson 13). The pocket margin is about 39%, above the 35% floor. He checked both <em>before</em> the meeting.</p>
<h4>What makes the deal fail later</h4>
<ul><li><strong>The savings never arrive.</strong> Put a rule in the agreement: if extra trips start again, the discount falls to 1% from the next quarter.</li>
<li><strong>The last small request.</strong> It comes when you are tired and happy. Keep one cheap item in reserve, and give it only for a signature.</li>
<li><strong>The offer at 398 is not what it seems.</strong> Ask the buyer about it, never the other supplier. Contact with a competitor about prices is a legal risk, not research.</li></ul>
"""),
12: ("A clause with two inputs and a threshold", r"""
<p>Alderpoint signs a two-year contract at CA$400 a bay. Steel is 23.75% of the price. Powder coating, CA$45, is another 11.25%. The other 65% stays fixed. Both indexes start at 100.</p>
\[ \text{New price} = 400 \times \left(0.65 + 0.2375 \times \frac{S}{100} + 0.1125 \times \frac{C}{100}\right) \]
<p>Nobody wants a new price for every small move. So the two sides add a <strong>threshold</strong>: the price changes only if the result is more than 3% away from CA$400.</p>
<table><thead><tr><th>Quarter</th><th>Steel \(S\)</th><th>Coating \(C\)</th><th>Result (CA$)</th><th>Change</th><th>Price to invoice (CA$)</th></tr></thead><tbody>
<tr><td>1</td><td>104</td><td>102</td><td>404.70</td><td>+1.2%</td><td>400.00</td></tr>
<tr><td>2</td><td>115</td><td>106</td><td>416.95</td><td>+4.2%</td><td><strong>416.95 or 404.95?</strong></td></tr>
<tr><td>3</td><td>98</td><td>104</td><td>399.90</td><td>0.0%</td><td>400.00</td></tr>
</tbody></table>
<h4>The sentence that costs CA$4,320</h4>
<p>In quarter 2, the change passes the threshold. Now what? One reading passes on the <em>whole</em> change: CA$416.95. The other passes on only the part <em>above</em> 3%: 416.95 − 12 = CA$404.95. The difference is CA$12 a bay. On 360 bays in a quarter, that is CA$4,320. Both readings are reasonable, so write yours down with a worked example.</p>
<p>A second gap: "3% away" from what? From the original CA$400, or from the last price invoiced? If quarter 3 were compared with 416.95, the fall would be 4.1%, and the price would become CA$399.90. Here it goes back to CA$400. The result is close this time. It will not always be.</p>
<h4>What the clause does not protect</h4>
<ul><li><strong>Your margin percentage.</strong> If the whole change is passed on, the clause returns CA$16.95 in quarter 2, exactly the added cost (95 × 15% + 45 × 6%). Contribution stays at CA$160, but as a share of price it falls from 40% to 38.4%. Under the other reading, it falls to CA$148.</li>
<li><strong>The space under the threshold.</strong> A change of 2.9% is yours to carry: up to about CA$4,200 a quarter here. A smaller threshold means more paperwork. Choose with these numbers in view.</li>
<li><strong>The delay.</strong> You buy steel in January, and the index is published weeks later. Say which month's index applies, and what happens if it is revised.</li></ul>
<h4>What experienced people check</h4>
<ul><li><strong>Does the index move like your invoices?</strong> Compare the two over the last eight purchases. A general metal index may miss your thin sheet.</li>
<li><strong>Is the start date the quote date?</strong> If prices rose between the quote and the contract, a later start date hides the loss.</li>
<li><strong>Does it work downward?</strong> The customer will ask. A clause that only goes up invites a fight.</li>
<li><strong>What if it goes too far?</strong> Agree that above 15%, for example, both sides meet again.</li></ul>
"""),
14: ("Three products that add up exactly", r"""
<p>With one product, there are three effects. With three products, <strong>mix</strong> appears, and many spreadsheets stop adding up. Here are Alderpoint's next two quarters:</p>
<table><thead><tr><th></th><th>Units before → after</th><th>Price before → after</th><th>Variable cost before → after</th><th>Contribution before → after</th></tr></thead><tbody>
<tr><td>Wall bay</td><td>720 → 860</td><td>414 → 417</td><td>244 → 246</td><td>122,400 → 147,060</td></tr>
<tr><td>Corner bay</td><td>150 → 140</td><td>535 → 540</td><td>305 → 309</td><td>34,500 → 32,340</td></tr>
<tr><td>Mobile unit</td><td>130 → 100</td><td>900 → 880</td><td>520 → 526</td><td>49,400 → 35,400</td></tr>
<tr><td><strong>Total</strong></td><td>1,000 → 1,100</td><td></td><td></td><td><strong>206,300 → 214,800</strong></td></tr>
</tbody></table>
<h4>Four steps, one order</h4>
<ol><li><strong>Volume:</strong> all extra units at the old average contribution, CA$206.30. 100 × 206.30 = <strong>+20,630</strong></li>
<li><strong>Mix:</strong> the new units at old contributions, minus the new total at the old average. (860 × 170 + 140 × 230 + 100 × 380) − 1,100 × 206.30 = 216,400 − 226,930 = <strong>−10,530</strong></li>
<li><strong>Price:</strong> 860 × 3 + 140 × 5 − 100 × 20 = <strong>+1,280</strong></li>
<li><strong>Cost:</strong> −(860 × 2 + 140 × 4 + 100 × 6) = <strong>−2,880</strong></li></ol>
<p>The sum is +8,500, which matches 214,800 − 206,300. If yours does not match, look for a product that is missing in one period, or for price and cost effects at the old volume.</p>
<h4>What the split says</h4>
<p>"Units are up 10%" sounds like a very good quarter. Contribution grew by only 4.1%. Half of the volume gain disappeared, because growth came from the bay that earns least per unit. The mobile unit tells the real story: a price cut of CA$20, and 30 fewer units. That product alone lost CA$14,000. Arjun must find out why, before anyone celebrates.</p>
<h4>Where this method misleads</h4>
<ul><li><strong>Customer mix can look like price.</strong> Say that Harbourline pays CA$400 and others pay CA$430. If Harbourline's share falls from 50% to 40%, the average rises from 415 to 418. Nobody's price changed. Split by customer before you praise the sales team.</li>
<li><strong>Units must be comparable.</strong> Adding shelves and screws gives a "volume" that means nothing. Use separate groups, or hours of work.</li>
<li><strong>A higher contribution per unit may use more hours.</strong> If the shop is full, compare contribution per limited hour too (Lesson 5).</li>
<li><strong>New products have no "before".</strong> Show them on their own line.</li></ul>
<p>The order of the steps is a choice. Other books start with price. Your totals stay the same, but the parts move a little. Pick one order, write it on the page and never change it in the middle of a year.</p>
"""),
}

PRACTICE = {
3: [
 ("A caterer's van handles 40 deliveries a day. A second van with a driver costs CA$5,500 a month. Each delivery contributes CA$22. The company works 21 days a month. How many extra deliveries a day pay for the van?",
  "<p>5,500 ÷ 22 = 250 a month. 250 ÷ 21 = 11.9, so <strong>12 a day</strong>. Between 41 and 51 deliveries a day, the caterer earns less than at 40. If the growth will be slow, a courier for the first few extra deliveries is safer.</p>"),
 ("A product sells CA$95,000 a year with variable costs of CA$61,000. The report also gives it CA$45,000 of fixed costs, and shows a loss of CA$11,000. Only CA$8,000 of the fixed costs would stop without it. Should you drop it?",
  "<p>Without it, you lose 34,000 of contribution and save 8,000. Profit <strong>falls by CA$26,000</strong>. Keep it, unless the freed time or space can earn more than CA$26,000. The \"loss\" is mostly rent that would stay.</p>"),
 ("An owner says, \"We paid CA$40,000 for this mould, so we must keep selling the product.\" Next year the product will contribute CA$14,000, but it needs a new certificate for CA$18,000. What do you advise?",
  "<p>The 40,000 is sunk, so leave it out. Next year alone, the result is 14,000 − 18,000 = <strong>−CA$4,000</strong>. Then ask how long the certificate is valid. If it lasts three years and sales hold, three years bring 42,000 against 18,000, and keeping the product is right. The mould is irrelevant. The future is not.</p>"),
],
4: [
 ("A customer's next best choice costs CA$1,200. Your unit saves 3 hours of labour at CA$65, needs an adapter for CA$40, and has a shorter warranty that the customer values at CA$60. What is the value? Is CA$1,250 a fair price?",
  "<p>1,200 + 195 − 40 − 60 = <strong>CA$1,295</strong>. A price of 1,250 leaves the customer CA$45 better off. It is fair, but the advantage is thin. Any doubt about the 3 hours could remove it.</p>"),
 ("In the same case, the labour saving may be anywhere from 1 to 4 hours. Give the range of value. How many hours must you save for CA$1,250 to be worth it?",
  "<p>Low: 1,200 + 65 − 100 = CA$1,165. High: 1,200 + 260 − 100 = CA$1,360. At 1,250, the customer needs a saving of 150 ÷ 65 = <strong>2.3 hours</strong>. Measure two or three real jobs before you use the figure in a sales meeting.</p>"),
 ("Rewrite this sales sentence so that a buyer can use it: \"Our quality is much better, so 10% more is a fair price.\"",
  "<p>For example: \"We timed three installations. Two people finished 40 minutes sooner with our system. That is 80 minutes of work. At your rate of CA$41 an hour, it is about CA$55 per unit, and our price is CA$39 higher.\" It names a measured fact, the customer's own money and the difference. Use it only if you really measured it.</p>"),
],
5: [
 ("Six workers cost CA$78,000 each a year and have 1,560 chargeable hours each. Overhead is CA$390,000. What rate per hour covers crew and overhead? What happens if only 8,000 hours are sold?",
  "<p>Crew: 78,000 ÷ 1,560 = CA$50. Overhead: 390,000 ÷ 9,360 = CA$41.67. Together: <strong>CA$91.67</strong>. At 8,000 hours, 1,360 hours are not sold, and 1,360 × 91.67 = about <strong>CA$124,700</strong> is not recovered. The fall in profit is larger, because the missing jobs also carried some profit. Show the unsold hours as their own line in the monthly report, so that nobody looks for the problem inside the jobs.</p>"),
 ("The oven is full. Product A contributes CA$48 and needs 12 oven minutes. Product B contributes CA$35 and needs 7. Which one should get the next free oven hour?",
  "<p>A: 5 units an hour × 48 = CA$240. B: 60 ÷ 7 × 35 = <strong>CA$300</strong>. Push B, although A earns more per unit. Two limits: you must be able to sell the extra B, and another step may become the new limit.</p>"),
 ("Orders are weak. A colleague wants to raise all hourly rates by 12%, \"because we have fewer hours to share the rent\". What do you answer?",
  "<p>The arithmetic is right and the decision is risky. Higher quotes in a weak market can lose more work and leave still fewer hours. Keep the rates on a normal year, show the unsold hours in dollars, and use the low period rule from Lesson 6 for a few special orders. If the lower volume is permanent, cut fixed costs first and then reset the rates.</p>"),
],
6: [
 ("Setup costs CA$180. Each piece then costs CA$6.50. The target margin is 20%. Give the price per piece for 10, 50 and 300 pieces.",
  "<p>10: (18 + 6.50) ÷ 0.80 = <strong>CA$30.63</strong>. 50: (3.60 + 6.50) ÷ 0.80 = <strong>CA$12.63</strong>. 300: (0.60 + 6.50) ÷ 0.80 = <strong>CA$8.88</strong>. If a customer who orders 50 wants the price for 300, you lose. 50 × 8.88 = 444, and the cost is 505.</p>"),
 ("A job has variable costs of CA$2,000. You think the chance of winning is 60% at CA$3,000, 45% at CA$3,400 and 25% at CA$3,900. Which price is best with free capacity? And if the job would push out CA$900 of contribution?",
  "<p>Free capacity: 600, <strong>630</strong> and 475. CA$3,400 is slightly ahead of 3,000, but this is also too close to call. Only 3,900 is clearly wrong. With the 900: 60, 225 and <strong>250</strong>, so CA$3,900. In the second case, 225 and 250 are too close to call, because the chances are guesses. The clear message is that 3,000 is wrong when you are full.</p>"),
 ("A shop sent 80 quotes of 5 hours each. Of 50 good-fit quotes, 24 were won. Of 30 poor-fit quotes, 2 were won. What do you see?",
  "<p>The total win rate is 32.5%, but it is <strong>48% and 7%</strong>. The good group used 10 hours for each job won, and the poor group 75. Answer poor-fit requests with a quick price range, or with a polite no. Use the hours to answer good requests faster.</p>"),
],
7: [
 ("A product sells at CA$90 with a variable cost of CA$54. You sell 2,000 a year. You cut the price by 5%. The shop can make 200 more in normal hours. Each unit after that costs CA$12 more in overtime. How many extra units break even?",
  "<p>The cut gives away 4.50 × 2,000 = CA$9,000. The first 200 extra units earn 31.50 each, or 6,300. The other 2,700 needs 2,700 ÷ 19.50 = 139 units. Total: about <strong>339 extra units, or 17%</strong>. Without overtime it would be 286. Ask whether a 5% cut has ever brought 17% more volume.</p>"),
 ("If a large customer accepts your increase, you gain CA$18,000 a year. If it leaves, you lose CA$90,000. It would surely stay without the increase. Up to what chance of leaving does the increase pay, on average, over one year? You estimate 10%. What do you do?",
  "<p>18,000 ÷ 108,000 = <strong>16.7%</strong>. At 10%, the average result is 0.9 × 18,000 − 0.1 × 90,000 = +CA$7,200. It is worth trying, if your company can survive a loss of CA$90,000. Prepare a trade first. It can lower the chance of leaving and cost less than the increase brings.</p>"),
 ("You raise the price by 4% for 200 similar customers. Their orders fall by 7%. In a second group of 200 with no increase, orders fall by 3%. The contribution margin was 35%. Was the increase a good idea?",
  "<p>The price explains about 4 points of the fall (0.93 ÷ 0.97 = 0.959). Break-even is 35 ÷ 39 = 0.897, so you could lose 10.3%. The increase <strong>pays</strong>, with room to spare. Watch the next quarter before you extend it, because some customers react only when they plan the next order.</p>"),
],
8: [
 ("The list price is CA$80. Customer A gets 15% off, a 2% payment discount on the invoice, and CA$1.50 of free freight. Customer B gets 10% off and a 6% rebate on the invoice, pays after 60 days (you borrow at 9%), and returns cost CA$2.20 a unit. Who leaves more?",
  "<p>A: 68 − 1.36 − 1.50 = <strong>CA$65.14</strong>. B: 72 − 4.32 − 1.07 − 2.20 = <strong>CA$64.41</strong>. B pays CA$4 more on the invoice and leaves CA$0.73 less. A salesperson who sees only invoices will defend the wrong customer.</p>"),
 ("You offer 1.5% for payment in 10 days instead of 45. What does this cost as a yearly rate? You borrow at 9%.",
  "<p>1.5 ÷ 98.5 × 365 ÷ 35 = <strong>15.9% a year</strong>. That is dearer than the bank. Keep it only if cash is tight, or if the customer tends to pay very late. Otherwise, use it as something to trade.</p>"),
 ("A customer gets a 4% rebate for buying 500 units a year. It bought 430 at CA$72 and still received the rebate. How much did this cost, and what do you do next?",
  "<p>430 × 72 × 4% = <strong>CA$1,238</strong>. First read the agreement and find out who approved it. Perhaps somebody made a promise. Then decide with the owner, and speak to the customer about next year. Do not take money off the next invoice without a talk. Add a check of the volume before any rebate is paid.</p>"),
],
9: [
 ("Orders contribute 38% of their value. Card fees take 2%. Each order costs CA$54 to pick, pack and handle. What is the smallest order that pays for itself? What does an order of CA$90 leave?",
  "<p>54 ÷ 0.36 = <strong>CA$150</strong>. An order of 90 leaves 32.40 − 54 = <strong>−CA$21.60</strong>. Set a minimum order or make small orders cheaper to handle. Remember that part of the CA$54 is staff time, which stops only if the hours find other work.</p>"),
 ("An account contributes CA$30,000. Rebates cost 2,000, special trips 6,500 and returns 3,500. Office time is 240 hours at CA$55. What is left? If the office has no other work for these hours, what happens to profit when the account leaves?",
  "<p>30,000 − 12,000 − 13,200 = <strong>CA$4,800</strong> after cost to serve. If it leaves, you lose 30,000 and save only 12,000, so profit <strong>falls by CA$18,000</strong>. The account needs repair, not an ending. Start with the trips and the hours.</p>"),
 ("Write a short message to a good customer who asks for five or six drawing changes on every order. You want to introduce a limit.",
  "<p>For example: \"From 1 May, each order includes two rounds of drawing changes. After that, we charge CA$85 an hour, and we will always tell you before we start. To help you stay within two rounds, Wen will call you before the first drawing.\" It gives a date, a rule and a price, and it offers help. It does not blame anyone.</p>"),
],
11: [
 ("A customer buys CA$250,000 a year and pays after 60 days. The buyer asks for 4% off. You think about 1.5% off for payment in 15 days. You borrow at 8%. Is this a good trade?",
  "<p>The 1.5% costs CA$3,750. Payment 45 days earlier saves 250,000 × 0.08 × 45 ÷ 365 = CA$2,466. You are <strong>CA$1,284 worse off</strong>. Offer 1% (CA$2,500), which is about even, or ask for something more, such as full pallets. It is still far better than 4% for nothing, which costs CA$10,000.</p>"),
 ("Rewrite this answer to a buyer: \"OK, let's meet in the middle at 3%, but please don't tell anyone.\"",
  "<p>For example: \"I cannot do 3% on the same terms. If you order every two weeks in full pallets, then I can do 2%, until 31 December.\" It has a condition, a number and an end date. A discount that must stay secret is usually one that breaks your own rules.</p>"),
 ("Everything is agreed. At the door, the buyer says, \"And you will store our stock for three months, right?\" Storage would cost you about CA$1,800. What do you do?",
  "<p>Do not say yes to be polite. Say: \"That was not part of the price. Storage is CA$600 a month. If you want it included, we can go back to the 2% discount.\" The request is now part of a trade again. Being friendly costs nothing. Three months of space does.</p>"),
],
12: [
 ("The base price is CA$250. Steel is 30% of it, resin 20%, and 50% is fixed. Steel rises by 10% and resin falls by 5%. What is the calculated price? The threshold is 3%. What do you invoice?",
  "<p>0.50 + 0.30 × 1.10 + 0.20 × 0.95 = 1.02, so <strong>CA$255</strong>. That is +2%, inside the threshold. The invoice stays at <strong>CA$250</strong>. You carry CA$5 a unit, as you agreed when you signed.</p>"),
 ("Later, steel is 18% and resin 4% above the base. Give the price under each reading of the threshold.",
  "<p>0.50 + 0.354 + 0.208 = 1.062. Whole change: <strong>CA$265.50</strong>. Only the part above 3%: 250 × 1.032 = <strong>CA$258</strong>. If the contract does not say which, you have a disagreement of CA$7.50 on every unit. Add one sentence and one example before you sign.</p>"),
 ("Find at least four gaps in this clause: \"Prices may be increased if material costs go up.\"",
  "<p>It does not name the index, the base date, the share of the price that moves, how often it changes, how much notice is given, a threshold or limit, or what happens when costs fall. The word \"may\" also does not say who decides. A customer can dispute almost every increase under it. Ask a lawyer to write the final text.</p>"),
],
14: [
 ("Before: 400 units of A at a contribution of CA$25, and 100 of B at CA$60. After: 500 of A (price up CA$1) and 100 of B (cost up CA$3). Find volume, mix, price and cost, and check the total.",
  "<p>Before: 16,000, or 32 a unit. After: 13,000 + 5,700 = 18,700. Volume: 100 × 32 = <strong>+3,200</strong>. Mix: 18,500 − 600 × 32 = <strong>−700</strong>. Price: <strong>+500</strong>. Cost: <strong>−300</strong>. Total: +2,700, which matches. The growth is real, but it came from the product that earns less.</p>"),
 ("The average price of a product rose from CA$94 to CA$96. The sales manager says the increase worked. Customer X pays CA$90 and customer Y pays CA$100, both before and after. What happened?",
  "<p>X's share of units fell from 60% to 40%: 0.6 × 90 + 0.4 × 100 = 94, and 0.4 × 90 + 0.6 × 100 = 96. <strong>No price moved.</strong> The increase never reached an invoice, or it was never applied. Check price realization for each customer, not only for the average.</p>"),
],
}

CASE = dict(id="pm2-case", type="case", title="Capstone case: Quillbrook Labels raises its price", after_step=15,
 intro="A second company in another industry, with new numbers and no hints in the text. Work through six tasks, then compare with the model answers. Allow about an hour.",
 config=dict(story=r"""
<h3>The situation</h3>
<p><strong>Quillbrook Labels</strong> is a fictional label printer near Vancouver, BC with 18 people. Daniela owns it and Omar runs sales. Profit is falling, although the presses are busy. Daniela asks you to help. Here is everything you know.</p>
<h4>Cost records</h4>
<table><thead><tr><th>Item</th><th>Figure</th></tr></thead><tbody>
<tr><td>Press crew: 6 people, wage CA$32 an hour</td><td>CA$69,000 a year each, with employer costs</td></tr>
<tr><td>Hours per person</td><td>2,080 paid; 1,500 on customers' jobs</td></tr>
<tr><td>Presses</td><td>CA$120,000 a year; 3,000 job hours</td></tr>
<tr><td>Overhead, recovered on crew hours</td><td>CA$486,000 a year</td></tr>
</tbody></table>
<h4>The festival job</h4>
<p>A summer festival wants special labels. Materials cost CA$620, finishing CA$180 and delivery CA$100. The job needs 10 crew hours and 6 press hours. Quillbrook wants a 15% margin. Omar added 15% to the full cost and quoted CA$2,461. The festival answers with CA$1,500.</p>
<h4>The standard roll</h4>
<p>Quillbrook sells 10,000 standard rolls a year at an average of CA$60, after discounts and rebates. The variable cost on file is CA$33, including CA$18 of paper and one normal delivery. A press makes 12 rolls an hour. A letter from the paper mill lies beside the file: paper goes up by 10% on 1 March.</p>
<h4>The largest customer</h4>
<p><strong>Dunmarrow Markets</strong>, a fictional grocery chain, buys 4,000 of the 10,000 rolls at an invoice price of CA$60. Its agreement says:</p>
<ul><li>Rebate at year-end: 2% of all purchases in the year. If purchases reach CA$250,000 in a year, 5% of all purchases.</li>
<li>45 days' written notice for any price change.</li>
<li>Payment in 30 days. (Dunmarrow pays after 75. Quillbrook borrows at 7%.)</li></ul>
<p>Every year, Dunmarrow also asks for about 90 rush trips at CA$75 each, and artwork changes that take 160 office hours at CA$55. The artwork team is on salary.</p>
<h4>The plan</h4>
<p>Daniela wants to raise the standard roll by 5%, to CA$63, on 1 May. Omar says, "Let me ask my friend at the other printer when they go up." Dunmarrow's buyer has heard a rumour and writes: "No increase. But give us 3% off CA$60, and we will buy 15% more."</p>
<p>Leave out tax, and assume that fixed costs stay the same.</p>
""", tasks=[
 ("What does the festival job really cost, and what should the quote have been?", r"""<p>Crew: 69,000 ÷ 1,500 = CA$46 an hour. Press: 120,000 ÷ 3,000 = CA$40. Overhead: 486,000 ÷ 9,000 = CA$54.</p>
<p>900 + 460 + 240 + 540 = <strong>CA$2,140</strong>. Price: 2,140 ÷ 0.85 = <strong>CA$2,518</strong>. (The rounding adds 35 cents, and the margin stays at 15.0%.) Omar used markup instead of margin, so his quote was CA$57 too low.</p>"""),
 ("Should Quillbrook accept CA$1,500 if the job runs in a quiet week? And in a week when the presses are full? (Both weeks are before 1 March.)", r"""<p><strong>Quiet week:</strong> the floor is the added cost, CA$900. The job adds CA$600. Accept once, if the crew is free, with a written reason and an end date.</p>
<p><strong>Full week:</strong> six press hours could make 72 standard rolls, which contribute 72 × 27 = CA$1,944. The floor is 900 + 1,944 = <strong>CA$2,844</strong>. Even the target price of 2,518 is too low that week. Offer another date, or a higher price. After 1 March, repeat this with the new paper cost.</p>"""),
 ("How many standard rolls can Quillbrook lose after the increase to CA$63?", r"""<p>First correct the cost. Paper rises from 18 to 19.80, so the variable cost is <strong>CA$34.80</strong>, not 33. The new contribution is CA$28.20.</p>
<ul><li>To earn what it earns today (270,000), it must sell 9,575 rolls. It can lose only <strong>4.3%</strong>.</li>
<li>To earn the same as with no increase after the paper rise (252,000), it must sell 8,937. It can lose <strong>10.6%</strong>.</li></ul>
<p>The second is the right test for the decision, because paper goes up either way. The first tells Daniela whether profit comes back. And one customer buys 40%, so both averages are weak without a separate plan for Dunmarrow. The average also assumes that Quillbrook keeps the full CA$3 on every roll. Check that in the agreement (Task 5).</p>"""),
 ("What does Dunmarrow really earn for Quillbrook today?", r"""<table><thead><tr><th>CA$ a year, before the paper rise</th><th></th></tr></thead><tbody>
<tr><td>Contribution: 4,000 × 27</td><td>108,000</td></tr>
<tr><td>Rebate, 2% of 240,000</td><td>−4,800</td></tr>
<tr><td>Rush trips</td><td>−6,750</td></tr>
<tr><td>Waiting 75 days at 7%</td><td>−3,452</td></tr>
<tr><td><strong>Pocket margin</strong></td><td><strong>92,998</strong></td></tr>
<tr><td>Artwork time</td><td>−8,800</td></tr>
<tr><td><strong>After cost to serve</strong></td><td><strong>84,198</strong></td></tr></tbody></table>
<p>It is a good customer with bad habits. If it left, the artwork salaries would stay, so the real loss is about CA$93,000 a year. The paper rise alone takes another CA$7,200.</p>"""),
 ("Plan the increase for Dunmarrow. What must you check before you decide the price?", r"""<p><strong>The trap:</strong> at CA$63, yearly purchases become 4,000 × 63 = CA$252,000. That passes the CA$250,000 step, and the rebate jumps to 5% <em>of everything</em>.</p>
<table><thead><tr><th>CA$ in a full year</th><th>At 60</th><th>At 63</th><th>At 62.49</th></tr></thead><tbody>
<tr><td>Purchases</td><td>240,000</td><td>252,000</td><td>249,960</td></tr>
<tr><td>Rebate</td><td>−4,800</td><td>−12,600</td><td>−4,999</td></tr>
<tr><td><strong>Purchases minus rebate</strong></td><td><strong>235,200</strong></td><td><strong>239,400</strong></td><td><strong>244,961</strong></td></tr></tbody></table>
<p>The increase of CA$12,000 leaves only CA$4,200, less than the CA$7,200 of extra paper cost. A lower price, CA$62.49, brings more than CA$63. In fact, any price from 62.50 to about 64.46 brings less. But 62.49 is fragile: one more roll passes the step. At CA$62, there is room for only 32 more rolls, and Quillbrook keeps CA$243,040. This is still thin. If the buyer orders 33 more rolls for CA$2,046, the rebate grows by about CA$7,500. The problem may also hide for a year: with four months at CA$60, this year's purchases would be about CA$248,000. The lasting repair is to renegotiate the rebate, for example 5% only on purchases <em>above</em> the step.</p>
<p>Omar must not ask his friend. Talking with a competitor about when or how much to raise prices is a serious legal risk (Lesson 15). Daniela decides alone and keeps a dated note.</p>"""),
 ("Answer the buyer's offer, and write a better trade.", r"""<p>3% off and 15% more volume means 4,600 rolls at CA$58.20, or CA$267,720. That passes the step too: the rebate is CA$13,386. With the new paper cost, the same trips and the same late payment, the pocket margin is <strong>CA$83,653</strong>. With no change at all, it would be CA$85,798. Quillbrook would print 600 more rolls and earn CA$2,100 less.</p>
<p><strong>A better trade:</strong> "If you take two planned deliveries a week, with no rush trips, pay in 30 days as agreed, and accept the 5% rebate only on purchases above CA$250,000, then the price is CA$61.50 instead of CA$62." The pocket margin becomes <strong>CA$100,465</strong>, against CA$93,523 at CA$62 with the old habits. Both sides gain. On these terms, 15% more volume would be welcome: about CA$107,000 even with the old rebate. The problem was the price cut, not the volume.</p>
<p><strong>A strong answer also</strong> limits free artwork changes and says what happens if the rush trips come back.</p>
<p><strong>Test the risk too (Lesson 7):</strong> compared with no change, CA$62 gains about CA$7,700 a year, and losing Dunmarrow costs about CA$85,800. So CA$62 alone pays only if the added chance of leaving is below 8.3%. With the trade, the limit is 14.6%. Call the buyer first. Then send the written notice by 17 March, 45 days before 1 May. If nothing is agreed by then, Daniela chooses between CA$62 and a later date, with these limits in view.</p>"""),
], check=["I corrected the paper cost before I calculated break-even", "I found the rebate step in Task 5 without help", "I compared the buyer's offer with doing nothing, not only with today's profit", "I stopped Omar's call to the other printer and noted why"]))

EXTRA = [  # (module, question)
 (1, E("Sales are CA$3,000,000 and profit is CA$150,000. The average discount grows by 1% of sales, and volume does not change. What happens to profit?", ["It falls by 20%", "It falls by 1% only", "It falls by about 5%", "It stays exactly the same"], 0, "1% of 3,000,000 is 30,000. 30,000 ÷ 150,000 = 20%.")),
 (1, E("A customer's next best choice costs CA$500. Your product saves CA$40 in labour, but costs CA$15 more to run. What is its estimated value?", ["CA$525", "CA$555", "CA$540", "CA$485"], 0, "500 + 40 − 15 = 525. Count the difference that hurts you as well.")),
 (1, E("A company spent CA$30,000 on tooling for a product that sells badly. What should decide whether it continues?", ["The future sales and future costs", "The CA$30,000 that must be recovered", "The age of the tooling in the workshop", "The average margin of other products"], 0, "The tooling money is sunk. Only what happens next can change.")),
 (1, E("A contract brings 900 more units that contribute CA$100 each. It also needs a second van (CA$60,000) and one more worker (CA$50,000) a year. What is the yearly result?", ["A loss of CA$20,000", "A gain of CA$90,000", "A gain of CA$30,000", "A loss of CA$110,000"], 0, "90,000 − 60,000 − 50,000 = −20,000. The volume stops just after two steps.")),
 (1, E("A report shows a CA$8,000 loss on a product. It contributes CA$30,000, and only CA$5,000 of its share of fixed costs would stop without it. What happens if you drop it?", ["Profit falls by CA$25,000", "Profit rises by CA$8,000", "Profit rises by CA$5,000", "Profit falls by CA$38,000"], 0, "You lose 30,000 and save 5,000. The rest of the fixed cost moves to other products.")),
 (2, E("Setup costs CA$300 and each piece costs CA$5 after that. What is the cost per piece for an order of 20?", ["CA$20", "CA$305", "CA$15", "CA$6.50"], 0, "300 ÷ 20 + 5 = 20. For 100 pieces it would be CA$8.")),
 (2, E("If a customer accepts an increase, you gain CA$10,000. If it leaves, you lose CA$70,000. Without the increase, it would stay. Up to what chance of leaving does the increase pay, on average?", ["12.5%", "14.3%", "50%", "87.5%"], 0, "10,000 ÷ (10,000 + 70,000) = 12.5%.")),
 (3, E("Variable cost rose from CA$64 to CA$70 a unit, and the price stayed at CA$100. The company sells 2,000 units a year. How much contribution does it lose each year?", ["CA$12,000", "CA$6,000", "CA$60,000", "CA$140,000"], 0, "6 × 2,000 = 12,000. A price that stands still is a price cut when costs rise.")),
 (3, E("A customer buys CA$200,000 a year. You offer 3% off if it orders in full pallets, which saves you CA$8,500 a year. What is the result for you?", ["CA$2,500 better off", "CA$6,000 worse off", "CA$8,500 better off", "CA$14,500 worse off"], 0, "3% costs 6,000 and the pallets save 8,500.")),
 (3, E("You announce an increase for 1 April and accept orders at the old price until then. What stops customers from ordering a year of stock?", ["A latest delivery date for the old price", "A smaller increase for the first few months", "A letter that explains your costs in detail", "A second increase later in the same year"], 0, "Orders before 1 April keep the old price only if they are delivered by a set date.")),
 (3, E("A clause moves 30% of a CA$500 price with a steel index. The other 70% is fixed. The index rises by 20%. What is the new price?", ["CA$530", "CA$600", "CA$515", "CA$570"], 0, "500 × (0.70 + 0.30 × 1.20) = 500 × 1.06 = 530.")),
 (3, E("Orders contribute 40% of their value, and each order costs CA$60 to deliver and handle. What is the smallest order that pays for itself?", ["CA$150", "CA$100", "CA$240", "CA$84"], 0, "60 ÷ 0.40 = 150. Smaller orders lose money, even with a good product margin.")),
 (3, E("After cost to serve, an account shows a loss of CA$1,000. This includes CA$12,000 of time from salaried office staff with no other work. What happens to profit if the account leaves?", ["It falls, as the salaries stay", "It rises by CA$1,000 every year", "It rises by CA$12,000 every year", "Nothing changes, as it is a small account"], 0, "Only costs that really stop count. Without the office time, the account brings in CA$11,000.")),
 (3, E("A cost clause has a 3% threshold. Costs move the price by 5%. What must the contract say to avoid a dispute?", ["If the whole 5% applies, or only the part above 3%", "If the customer's own costs have also gone up by 5%", "If other suppliers have already raised their prices", "If the sales team thinks that the change is fair"], 0, "Both readings are possible, and they give different prices. Add a worked example.")),
 (4, E("Under Alderpoint's rules, a customer asks for 8% off the trade price. The pocket margin would be 37%. Who must approve it?", ["The owner", "The salesperson", "The sales manager", "Nobody, as it is above the floor"], 0, "More than 7% always goes to the owner, even when the price is above the floor.")),
 (4, E("Salespeople earn a commission on total sales. What does this reward?", ["Volume at any price", "Deals with a high pocket margin", "Fewer exceptions in the price log", "Customers who pay their bills early"], 0, "A discount lowers the commission only a little, but it can take most of the margin.")),
 (4, E("A dealer sells your product below your suggested price. What is the right reaction?", ["Accept that dealers set their own prices", "Stop supplying it until the price goes up", "Warn it that it will lose its next rebate", "Ask other dealers to complain about it"], 0, "Pressure to keep resale prices up, or refusing supply because of low prices, can be challenged under section 76.")),
 (4, E("Total sales stay the same, but CA$100,000 moves from a product with a 50% contribution margin to one with 30%. What is the effect?", ["Contribution falls by CA$20,000", "Contribution falls by CA$50,000", "Contribution rises by CA$30,000", "Contribution stays just the same"], 0, "100,000 × (50% − 30%) = 20,000. This is a mix effect. No price or cost changed.")),
 (4, E("The average price rose by 3%. No customer pays a different price than before. What is the most likely reason?", ["Customers with higher prices bought a larger share", "The planned price increase reached all the invoices", "Variable cost per unit fell by 3% at the same time", "The company sold more units in total to everybody"], 0, "This is customer mix. Check the price for each customer before you say that an increase worked.")),
 (4, E("The old average contribution is CA$50 a unit. Units rise from 1,000 to 1,200. At old contributions, the new units would earn CA$54,000 in total. What is the mix effect?", ["−CA$6,000", "+CA$4,000", "+CA$10,000", "−CA$10,000"], 0, "54,000 − 1,200 × 50 = −6,000. The volume effect is +10,000, so together they give +4,000.")),
]
EXISTING_MODULE = [1]*5 + [2]*8 + [3]*3 + [4]*4
