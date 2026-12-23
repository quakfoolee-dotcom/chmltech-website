"""Chmltech Online Journal, Vol. 106, Issue 51: What is a better forecast worth?
Paper B2 of the series "AI for smart manufacturing" (Track B). Model: models/invforecast/ (inventory_V2.py, results_V2.json); figures: figure-scripts/invforecast_figs.py (V2).

Changelog
  V3 (Dec 22 2026): three schematics added (from forecast to cost, the order cycle, two rules on two products); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. Every forecast run under every rule (the rule saves 14% to 22%, the forecast 6% to 15%, depending
    on the order); cost of order lines, slow smoothing, the spread of sales as a safety stock measure, class-by-class cover and goods in transit added; explanations that the
    data did not support removed; rule of thumb lowered to 4% to 6%; claims about references 2, 3, 4, 7 and 13 corrected.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_R = json.load(open(os.path.join(_H, "models", "invforecast", "results_V2.json"), encoding="utf-8"))

SLUG = 'what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales'
PUBLISHED = "2026-12-22"
META = dict(
    volume=106, issue=51,
    title='What Is a Better Forecast Worth? Accuracy, Safety Stock and Inventory Cost on a Year of Real Sales',
    short_title='What Is a Better Forecast Worth?',
    meta='Forecasts from a 13-week average to AI set a year of orders for 3,000 products. A better safety stock rule and simple smoothing saved far more than AI added.',
    keywords=['inventory control', 'safety stock', 'demand forecasting', 'forecast accuracy', 'service level', 'lead time', 'gradient boosting', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'goltsos': ('Goltsos, T. E., Syntetos, A. A., Glock, C. H., &amp; Ioannou, G. (2022). Inventory – forecasting: Mind the gap. <em>European Journal of Operational Research, 299</em>(2), 397–419.',
        'https://doi.org/10.1016/j.ejor.2021.07.040'),
    'judges': ('Syntetos, A. A., Nikolopoulos, K., &amp; Boylan, J. E. (2010). Judging the judges through accuracy-implication metrics: The case of inventory forecasting. <em>International Journal of Forecasting, 26</em>(1), 134–143.',
        'https://doi.org/10.1016/j.ijforecast.2009.05.016'),
    'petwang': ('Petropoulos, F., Wang, X., &amp; Disney, S. M. (2019). The inventory performance of forecasting methods: Evidence from the M3 competition data. <em>International Journal of Forecasting, 35</em>(1), 251–265.',
        'https://doi.org/10.1016/j.ijforecast.2018.01.004'),
    'theo': ('Theodorou, E., Spiliotis, E., &amp; Assimakopoulos, V. (2025). Forecast accuracy and inventory performance: Insights on their relationship from the M5 competition data. <em>European Journal of Operational Research, 322</em>(2), 414–426.',
        'https://doi.org/10.1016/j.ejor.2024.12.033'),
    'theof': ('Theodorou, E., &amp; Spiliotis, E. (2023). Better forecasts or more appropriate stock control policies? <em>Foresight: The International Journal of Applied Forecasting</em>, (68), 40–44.',
        'https://ideas.repec.org/a/for/ijafaa/y2023i68p40-44.html'),
    'spil': ('Spiliotis, E., Makridakis, S., Kaltsounis, A., &amp; Assimakopoulos, V. (2021). Product sales probabilistic forecasting: An empirical evaluation using the M5 competition data. <em>International Journal of Production Economics, 240</em>, 108237.',
        'https://doi.org/10.1016/j.ijpe.2021.108237'),
    'kour20': ('Kourentzes, N., Trapero, J. R., &amp; Barrow, D. K. (2020). Optimising forecasting models for inventory planning. <em>International Journal of Production Economics, 225</em>, 107597.',
        'https://doi.org/10.1016/j.ijpe.2019.107597'),
    'trapero': ('Trapero, J. R., Cardós, M., &amp; Kourentzes, N. (2019). Quantile forecast optimal combination to enhance safety stock estimation. <em>International Journal of Forecasting, 35</em>(1), 239–250.',
        'https://doi.org/10.1016/j.ijforecast.2018.05.009'),
    'b1': ('Lee, Q. F. (2026). Do machine learning and pretrained models beat simple forecasts? A test on 3,000 products and a year of weekly sales. <em>Chmltech Online Journal, 106</em>(50).',
        'https://www.chmltech.com/post/do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products'),
    'gardner': ('Gardner, E. S., Jr. (2006). Exponential smoothing: The state of the art—Part II. <em>International Journal of Forecasting, 22</em>(4), 637–666.',
        'https://doi.org/10.1016/j.ijforecast.2006.03.005'),
    'j3': ('Lee, Q. F. (2026). Beyond the formula: Setting safety stock with Monte Carlo simulation. <em>Chmltech Online Journal, 106</em>(3).',
        'https://www.chmltech.com/post/beyond-the-formula-setting-safety-stock-with-monte-carlo-simulation'),
    'm5data': ('Kaggle. (2024). <em>M5 Forecasting Accuracy dataset</em> [Data set]. Zenodo.',
        'https://doi.org/10.5281/zenodo.12636070'),
    'silver': ('Silver, E. A., Pyke, D. F., &amp; Thomas, D. J. (2017). <em>Inventory and production management in supply chains</em> (4th ed.). CRC Press.',
        'https://doi.org/10.1201/9781315374406'),
    'prak': ('Prak, D., Teunter, R., &amp; Syntetos, A. (2017). On the calculation of safety stocks when demand is forecasted. <em>European Journal of Operational Research, 256</em>(2), 454–461.',
        'https://doi.org/10.1016/j.ejor.2016.06.035'),
    'corsten': ('Corsten, D., &amp; Gruen, T. (2003). Desperately seeking shelf availability: An examination of the extent, the causes, and the efforts to address retail out-of-stocks. <em>International Journal of Retail &amp; Distribution Management, 31</em>(12), 605–617.',
        'https://doi.org/10.1108/09590550310507731'),
    'j5': ('Lee, Q. F. (2026). Beyond the unit price: Total landed cost optimization for SME sourcing. <em>Chmltech Online Journal, 106</em>(5).',
        'https://www.chmltech.com/post/beyond-the-unit-price-total-landed-cost-optimization-for-sme-sourcing'),
    'kolassa22': ('Kolassa, S. (2022). Commentary on the M5 forecasting competition. <em>International Journal of Forecasting, 38</em>(4), 1562–1568.',
        'https://doi.org/10.1016/j.ijforecast.2021.08.006'),
}

DOWNLOADS = [{'file': 'forecast_to_inventory_cost.py',
  'label': 'Inventory model',
  'note': 'inventory_V2.py: a year of weekly orders for 3,000 products under each forecast (Python 3 with numpy and numba; needs the forecast files made by the scripts of Issue '
          '50)'},
 {'file': 'chmltech-forecast-inventory-model.zip', 'label': 'Model package', 'note': 'Model, results and README'}]
DOWNLOADS_BOX = {'button': 'Model and results', 'note': 'Free, no sign-up. Put in your own forecasts, lead times and costs.', 'title': 'Download the inventory model'}

BODY = r"""
## Introduction

Nobody buys a forecast for its own sake. A distributor forecasts so that it can order, and orders so that the shelf is neither empty nor overfull. A vendor's claim of "20% more accurate" says nothing about money until it has passed through an ordering rule, a lead time and a safety stock.

Research has long warned that the two steps are studied apart. Most work on forecasting stops at accuracy, and most work on stock control assumes that demand is known [@goltsos]. Studies that join them find a link that is real but loose. Inventory results do not follow directly from accuracy measures [@judges]. Methods based on combinations gave better inventory performance in a study of monthly industry data [@petwang]. The link also depends on costs: accuracy matters more where holding stock costs as much as losing sales, or more. Where a lost sale costs more, as in this paper, the most accurate method may not be the cheapest, above all with short lead times [@theo]. A simulation on the same retail data as this paper's found that improving the inventory policy can bring larger benefits than improving the forecast [@theof], and another study of those data found that simple methods gave better inventory results than sophisticated ones [@spil]. Other work skips the middle step and tunes the forecast directly to the stock target [@kour20], or estimates the upper tail of the forecast errors directly [@trapero].

The first paper of this pair compared simple methods, machine learning and a pretrained model on 3,000 products from three stores [@b1]. Exponential smoothing [@gardner] beat the common 13-week average by a wide margin; gradient boosting and the pretrained model, used alone, hardly beat smoothing; and an average of all three did best. This paper puts those same forecasts to work. It asks three questions a small firm would ask. What is each forecast worth in dollars a year? How much is a given gain in accuracy worth? And how does better forecasting compare with setting the safety stock differently, or with a shorter lead time?

Issue 3 of this journal showed how to set the safety stock of one product by simulation [@j3]. Here the question is what the forecast behind it contributes, across a whole range.

## The Test

Figure 1 shows the chain that turns a forecast into dollars. Only the first two links were varied by method; everything after them was the same for all.

FIG s1-from-forecast-to-cost || From forecast to cost. Each method is judged by the last box, not the first. || Flow of five boxes: forecast, from a 13-week average to AI; ordering rule, which adds a safety stock, three rules tested; order, which arrives after a lead time of one, two or ten weeks; shelf, which meets the real sales of 3,000 products over 52 weeks; yearly cost, stock held plus margin lost, in dollars. A dashed arrow leads from the shelf back to the forecast. ||

### 2.1 Products, sales and orders

The products are those of the first paper: 1,000 from each of three stores in the public M5 data [@m5data], with their real weekly sales and prices over 52 weeks. Together they sold {UN} million units worth ${SALES} million. The three stores are treated as one firm with 3,000 products. The dollar amounts are in US dollars, the currency of the data.

At the end of every week the firm reviews each product and orders. The order arrives after a lead time of two weeks, so each order has to cover three weeks: the two weeks of waiting and the week until the next review. A sale that cannot be served from the shelf is lost. Lead times of one and ten weeks were also run, the second to stand for imported goods. Every product starts with a full shelf, and the first 12 weeks of each run are not counted.

### 2.2 The ordering rule

The order brings stock on hand and on order up to a level S:

TEX S = F_{L+1} + k \, \sigma

where F<sub>L+1</sub> is the forecast of total sales over the lead time L plus the review week, σ the typical error of past forecasts of that same total, and k a safety factor. Figure 2 follows one product. The typical error is the root mean square of the forecast's own misses for that product, using only forecasts whose outcome was known by the day of the order. Eq. (1) is the textbook rule [@silver]. The error must be measured over the whole order cycle: scaling up a one-week figure leaves safety stock too low, by up to 30% in one study [@prak].

FIG s2-the-order-cycle || The ordering rule at work on one invented product, with a two-week lead time. Each week's order fills stock on hand and on order up to S. The safety stock is what covers a week that sells more than forecast. || Line chart over nine weeks. A dashed line, stock on the shelf and on order, falls each week and is brought back up to level S of 42 units. A solid line, stock on the shelf, saws up and down between about 8 and 23 units. The level S is made of a forecast of three weeks, 30 units, on top of a safety stock of 12 units. A two-week arrow marks the lead time, a one-week arrow the time to the next arrival. ||


Many small firms do not use σ at all. They keep a fixed number of weeks of sales as cover:

TEX S = F_{L+1} \, (1 + c)

with c the same for every product. Eq. (2) treats a steady seller and an erratic one alike. Each of the two rules was run with the 13-week average and with smoothing.

A third rule needs no record of past forecasts. It uses Eq. (1), but σ is the standard deviation of the product's last 52 weekly sales, multiplied by the square root of L + 1.

### 2.3 What it costs

A unit is taken to cost 70% of its price. Stock costs 25% of its value a year in capital, space, insurance and loss. A lost sale costs the 30% margin; the harm of a customer who does not come back is left out, though studies of out-of-stocks suggest it is real [@corsten]. The yearly cost is

TEX C = 0.25 \times 0.70 \, \overline{V} + 0.30 \, \textstyle\sum \text{lost sales}

where V̄ is the average stock valued at selling price. Eq. (3) leaves out the work of ordering, receiving and putting away. Section 5.3 adds it, because it turns out to matter. In the simulation, forecasts see the full sales of a week even when the simulated shelf was empty.

Each forecast was run with a wide range of safety factors, and each is reported at the factor that made Eq. (3) smallest for the year. The choice uses hindsight, but every method gets the same help, so the comparison is fair and the cost levels are slightly flattering. Section 6 tests this.

## What Each Forecast Is Worth

TABLE Stock and yearly cost by forecast, two-week lead time. || 3,000 products, $ thousand. Error: over the three-week order cycle, as a share of sales. Stock at 98%: average stock, at cost, needed to fill that share of demand from the shelf. Order lines: products ordered, summed over the weeks of the year. Lowest cost: Eq. (3) at the best safety factor. All rows use Eq. (1) unless weeks of cover is named.
| Forecast and rule | Error | Stock at 98% | Share filled at lowest cost | Order lines, thousand | Lowest cost | Against smoothing |
{T1}

FIG fig1-stock-against-service || Average stock needed for each level of service, two-week lead time. || Line chart, share of demand filled from 90% to 99% on the horizontal axis, average stock on the vertical axis. All curves rise steeply above 97%. The two dashed weeks-of-cover lines lie above the rest, at 98% about 287 thousand dollars with the 13-week average and 222 thousand with smoothing. The five error-based lines run close together, 180 to 205 thousand at 98%, with the 13-week average highest and the average of three lowest. ||

With the same ordering rule, moving from the 13-week average to exponential smoothing saved ${S_ses} thousand a year, or {P_ses} (Table 1). Gradient boosting saved a further ${S_lgb} thousand, the pretrained model ${S_c2} thousand and the average of three ${S_combo} thousand, {P_combo} of the cost. The curves in Figure 3 lie close together.

How firm are these savings? The average of three was cheaper than smoothing in each of the three stores, in both halves of the year. The two AI methods used alone were cheaper in five of those six cases, by amounts that could be luck. With one year of data, a saving of ${S_lgb} thousand should be read as none.

The ranking by cost roughly followed the ranking by error, with exceptions. The pretrained model's median had a slightly lower error than its mean ({E_c2med} against {E_c2}) and cost ${S_med} thousand more. Croston's method had the largest error of all and cost less than the 13-week average. Accuracy is a guide to cost, not a measure of it.

## What Accuracy Is Worth, and Where It Stops

A perfect forecast cannot be bought, but it can be simulated. The smoothing forecast was moved step by step towards the true sales, which gives forecasts with any error between smoothing's and none (Figure 4).

FIG fig2-cost-against-accuracy || Yearly cost against forecast error, two-week lead time. The line shows a forecast that improves step by step to a perfect one; the points are the real methods; smoothing, gradient boosting and Chronos-2 nearly coincide. || Line rising from 7 thousand dollars at zero error to 71 thousand at an error of 31%. Points for smoothing, gradient boosting, Chronos-2 and the average of three sit at its upper end between 29% and 31% error and 69 to 71 thousand dollars. The 13-week average is at 36% and 75 thousand, Croston at 40% and 75 thousand, and the two weeks-of-cover points lie well above the line, at 82 thousand with smoothing and 97 thousand with the 13-week average. ||

The line is nearly straight. **Cutting the error by a tenth in this way cut the cost by {TEN}.** That is the upper end. It describes a forecast that is pulled towards the truth for every product at once. The real changes of method brought less: from the 13-week average to smoothing, {SLa} for each tenth of error removed, and from smoothing to the average of three, {SLb}. A fair rule of thumb is 4% to 6% less cost for a tenth less error, with {TEN} as a ceiling.

The real methods all sit at the top end. The step from the moving average to smoothing cut the error over the order cycle by {G_ses}. The best combination cut it by a further {G_combo}. The first paper showed that chance alone sets a floor under the error, and that the best methods are still well above it. How much of the gap can be closed, nobody knows. No method in this test came near.

The points for the 13-week average and Croston's method lie below where the line would continue. Their errors are larger, but σ in Eq. (1) knows it, and the safety stock goes where it is needed. A good ordering rule forgives a poor forecast.

## What Else Would Save Money

### 5.1 The rule and the forecast

TABLE Yearly cost of the two rules with the two simple forecasts, two-week lead time. || $ thousand, at the best safety factor or cover. Last row and column: the saving from changing only that one thing.
| Forecast | Weeks of cover, Eq. (2) | Error-based, Eq. (1) | Saved by the rule |
{T2x2}

FIG fig3-what-each-change-saves || Yearly saving from single changes, two-week lead time, before the cost of handling orders. || Horizontal bars in thousand dollars a year. Changing the rule from weeks of cover to error-based safety stock saves 21.7 with the 13-week average and 11.4 with smoothing. Changing the forecast from the 13-week average to smoothing saves 14.9 under weeks of cover and 4.6 under the error-based rule. With smoothing and the error-based rule in place, gradient boosting saves 0.6, Chronos-2 1.1 and the average of three 1.9. A lead time of one week instead of two saves 15.5. ||

A firm that starts from weeks of cover on a 13-week average has two repairs open to it, and neither needs AI (Table 2, Figure 5). Changing the rule saves {P_rule}, changing the forecast {P_fc}, and doing both {P_both}. The two overlap: whichever comes first takes the larger share. Once both are done, the best AI combination adds {P_combo}.

**What the better rule does.** Eq. (2) gives every product the same number of weeks. Figure 6 shows why that is wasteful: one of the two products needs far less, the other more. Table 3 shows that the error-based rule needed less stock in every demand class. The difference lies inside the classes. Among the smooth products, take the steadiest quarter. The cover rule held {WS_c} weeks of stock for them and the error-based rule {WS_e}. For the most restless quarter of the same class both held about {WR} weeks. The gain comes from knowing which steady-looking product really is steady. It is also concentrated: a twentieth of the products gave {TOP5} of the saving.

FIG s3-two-rules-two-products || Two invented products with the same average sales. The same total safety stock is shared out equally by weeks of cover, and by need when each product's own spread sets it. || Three charts. A steady seller sells between 15 and 26 units a week, an erratic one between 2 and 46, both 20 on average. With weeks of cover each gets a safety stock of 25 units. With its own spread the steady seller gets 7 and the erratic one 44. ||


TABLE Where each rule puts the stock when both fill 98% of demand. || 13-week average, two-week lead time. Weeks: average stock in weeks of the group's sales. Filled: share of the group's demand served from the shelf.
| Demand pattern | Products | Weeks of cover rule: weeks | Filled | Error-based rule: weeks | Filled |
{T4}

**Different cover for different classes does not repair it.** Many firms give A, B and C products different weeks of cover. That was tested with the best cover for each class. It cost ${C_abc} thousand instead of ${C_cover}; with a cover for each demand pattern, ${C_cls} thousand. Most of the gain needs a number for each product.

**The forecast archive can wait.** The third rule, with the spread of past sales in place of past forecast errors, did as well or slightly better: ${C_masales} thousand with the 13-week average and ${C_sessales} thousand with smoothing. What matters is that each product has its own measure of variability. The spread of last year's sales is one formula in a spreadsheet, and a firm can start with it today. The factor k is different for the two measures ({KSa} against {KSb} with smoothing), so it has to be set again when changing from one to the other.

How often should σ be refreshed? Weekly was best. Once a quarter raised the cost by {Q_ma} with the 13-week average and {Q_ses} with smoothing, still far below the cover rule.

### 5.2 Shorter lead times

Cutting the lead time from two weeks to one saved ${S_lead} thousand a year with the same smoothing forecast. Shorter waits shrink both the stock and the error, since a shorter period is easier to forecast. If the firm owns the goods while they travel, each week also ties up ${TR1} thousand of stock on the way, another ${TR} thousand a year at the same 25%.

### 5.3 The cost of handling orders

The better rules order more often. The error-based rule placed {LN} thousand more order lines a year than weeks of cover. Each line has to be ordered, received, put away and paid. Table 4 charges for it. Every rule was also allowed to order in lots of one, two, four or eight weeks' sales, whichever was cheapest.

TABLE Savings when every order line costs money, two-week lead time. || $ thousand a year, with percentages of the cost before the change. Lots: weeks of sales per order, best choice for smoothing with the error-based rule.
| Cost of a line | Rule: weeks of cover to error-based | Forecast: 13-week average to smoothing | Smoothing to the average of three | Best lots |
{TL}

At one dollar a line it no longer pays to order most products every week. Lots of four weeks' sales are cheaper, and the saving from the better rule falls to ${LRk} thousand, about half. The order of the three changes stays the same. It also shows that smaller lots are no free gain: cutting them from four weeks' sales to two saved ${S_pack} thousand in stock and lost sales, but took {LNP} thousand more lines, so it pays only if a line costs less than about {BEP} cents.

### 5.4 Long lead times

With goods that take ten weeks to arrive, everything costs more, and the forecast earns its keep.

TABLE Yearly cost with a ten-week lead time. || 3,000 products, $ thousand. Error over the eleven-week order cycle.
| Forecast and rule | Error | Share filled at lowest cost | Lowest cost | Against smoothing |
{T2}

Three things change (Table 5). The better rule saves less, {P10_rule} with the 13-week average. The usual smoothing loses to the plain 13-week average: its weights were chosen to follow the next week, and a level that follows last month swings too much when it is projected over a quarter. And gradient boosting saves {P10_lgb} against it.

Most of that last gain can be had for nothing. A slow smoothing, which gives only a tenth of the weight to the newest week, cost ${C10_s10} thousand, close to gradient boosting. Averaging it with the two AI forecasts gave the lowest cost of all, ${C10_avg} thousand. The lesson for an importer is to match the speed of the smoothing to the length of the order cycle, and only then to compare it with machine learning.

Gradient boosting's remaining lead comes mostly from knowing the season. In the first paper of this pair the model was also trained without last year's sales and without the calendar of holidays and events. Over 13 weeks its error rose from 28.6% to 29.7%, barely better than an average of quick and slow smoothing [@b1]. That test was scored on error, not on inventory cost.

The bill for the long wait is itself worth noting. With the usual smoothing, the same sales cost ${C10} thousand a year to serve with a ten-week lead time and ${C_ses} thousand with two weeks. If the firm pays for the goods when they are shipped, eight more weeks in transit add about ${TR8} thousand. A buyer who compares a domestic supplier with one overseas should set these amounts against the lower unit price; Issue 5 of this journal works through such a comparison [@j5].

## Do the Answers Depend on the Costs?

The costs in Eq. (3) are assumptions. Table 6 repeats the main comparison with cheaper and dearer stock and with thinner and fatter margins.

TABLE Savings under other costs, two-week lead time. || Percentages of the yearly cost before each change, made one after the other from left to right. Each cell uses the best safety factor for its own costs.
| Holding cost a year | Margin on price | Error-based rule instead of weeks of cover | Smoothing instead of 13-week average | Average of three instead of smoothing |
{T3}

The order of the three changes was the same in every row.

**Does the hindsight matter?** Each method was given its best safety factor for the year, which no firm knows in January. The test was repeated with the factor chosen on one half of the year and the cost counted in the other. The costs moved by less than half a percent, and the savings stayed the same. The cost is flat near its lowest point: with smoothing, half a unit too low or too high raised it by {K_lo} and {K_hi}.

## Discussion

### 7.1 What it means for a small firm

CALLOUT Give every product its own safety stock, based on how much its sales or its forecast errors vary, and replace a long moving average by smoothing. On these data the two together saved {P_both} of holding cost and lost margin with a two-week lead time. The best AI combination added {P_combo}. If handling an order line costs a dollar or more, set sensible lot sizes first; the savings are then smaller.

**How to use the rule of thumb.** A vendor offers a forecast that is 20% better. First ask: better than what? If the comparison is with last month's sales or a long average, smoothing may deliver most of it for nothing. Then ask for the error over the firm's own order cycle, on the firm's own products, for last year. Suppose that after all this a real gain of 5% remains. By the figures of Section 4 it is worth 2% to 3% of the cost, or some $1.5 to $2 thousand a year for a firm like this one.

**A better forecast has a price ceiling.** For the firm simulated here, with ${SALES} million of sales, the best combination was worth about ${S_combo} thousand a year over smoothing with a two-week lead time. A subscription or a consultant that costs more than that would lose money. A firm ten times the size, or one with long lead times, faces a different sum.

**Accuracy is not the last test.** The median forecast had a lower error and a higher cost, as earlier work on such data would lead one to expect [@theo, @kolassa22]. A firm that compares methods should run them through its own ordering rule, on its own past year. The model that comes with this paper does that.

**The best safety factor is a business decision.** The lowest cost came with about {FILL} of demand filled. A firm whose customers leave after one empty shelf should aim higher and accept the stock.

### 7.2 Limitations

- **Sales stand in for demand.** The stores' own empty shelves are hidden in the data, so true demand is somewhat higher and more variable.
- **One year of consumer goods.** Business customers order in larger, rarer lots, which raises safety stocks and may change the size of the savings.
- **Fixed lead times.** Late deliveries were not simulated. They call for more safety stock whatever the forecast, and Issue 3 found them the largest driver in its case [@j3].
- **Costs are assumed** and are the same for every product. Volume discounts and shelf life are left out. A real order line costs less when it is one of many on the same delivery.
- **No reaction by people.** Buyers who override orders can add value or destroy it, and neither is simulated.
- **Three stores and one year.** The savings held in each store and half year, but another year may differ.

### 7.3 A practical sequence

- Find out which rule sets the safety stock now. If it is a number of weeks, start there.
- Estimate what an order line costs in time, from placing it to putting the goods away. Set lot sizes for the slow movers accordingly.
- Compute, for each product, the spread of its last 52 weeks of sales, times the square root of the order cycle in weeks. Use it as σ in Eq. (1).
- Set k for the whole range so that the share of demand filled is the one you want, by running last year's sales through the rule.
- Replace the 13-week average by exponential smoothing. For items with long lead times, use a small weight.
- Start saving each week's forecast. After a year, σ can come from the forecast's own errors.
- Then test a better forecast on last year's data, in dollars, before paying for it.

## Conclusions

Real weekly sales of 3,000 products were run for a year under an ordering rule fed by each forecast of the first paper.

- With a two-week lead time, a safety stock based on each product's own variability, instead of a fixed number of weeks, saved {P_rule} of holding cost and lost margin with a 13-week average and {P_rule2} with smoothing.
- Exponential smoothing instead of the 13-week average saved {P_fc} under the weeks-of-cover rule and {P_ses} under the better rule. The best AI combination added {P_combo}.
- A tenth less forecast error was worth 4% to 6% of the cost with real methods.
- Charging a dollar for every order line halved the saving from the better rule and left the order of the changes as it was.
- With a ten-week lead time the better rule saved {P10_rule}. Gradient boosting beat the usual smoothing by {P10_lgb} and a slow smoothing by {P10_lgbs}.

These are results for one set of consumer products and assumed costs. The order of the steps should carry over more safely than the amounts.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Three of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_p = lambda x, d=1: f"{100 * x:.{d}f}%".replace("-", "−")
_k = lambda x, d=1: f"{x / 1000:,.{d}f}"
_c = lambda n, r="err", l="L2": _R[f"{n}|{r}|{l}" if l[0] == "L" else f"{n}|{l}"]["best"]["cost"]
_NM = [("ma13|cover", "13-week average, weeks of cover"), ("ses|cover", "Smoothing, weeks of cover"), ("ma13|err", "13-week average"), ("sba|err", "Croston (SBA)"), ("ses|err", "Exponential smoothing"), ("lgb|err", "Gradient boosting"), ("c2med|err", "Pretrained, median"), ("c2|err", "Pretrained, mean"), ("combo|err", "Average of all three")]
_ag = lambda k, l: "–" if k == "ses|err" else f"{100 * (_R[k + '|' + l]['best']['cost'] / _c('ses', 'err', l) - 1):+.1f}%".replace("-", "−")
def _row(k, l): v = _R[k + "|" + l]; return v, v["best"]
_T1 = "\n".join(f"| {lab} | {_p(v['wape'])} | {_k(v['f98'], 0)} | {_p(b['fill'])} | {b['lines'] / 1000:.0f} | {_k(b['cost'])} | {_ag(k, 'L2')} |" for k, lab in _NM for v, b in [_row(k, "L2")])
_N10 = [("ma13|cover", "13-week average, weeks of cover"), ("ses|cover", "Smoothing, weeks of cover"), ("ma13|err", "13-week average"), ("sba|err", "Croston (SBA)"), ("ses|err", "Exponential smoothing"), ("ses10|err", "Slow smoothing (weight 0.1)"), ("lgb|err", "Gradient boosting"), ("c2|err", "Pretrained, mean"), ("combo|err", "Average of all three"), ("avgslow|err", "Average of three, with slow smoothing")]
_T2 = "\n".join(f"| {lab} | {_p(v['wape'])} | {_p(b['fill'])} | {_k(b['cost'])} | {_ag(k, 'L10')} |" for k, lab in _N10 for v, b in [_row(k, "L10")])
_cv, _e = {n: _c(n, "cover") for n in ("ma13", "ses")}, {n: _c(n) for n in ("ma13", "ses")}
_T2x2 = "\n".join([f"| {lab} | {_k(_cv[n])} | {_k(_e[n])} | {_k(_cv[n] - _e[n])} ({_p(1 - _e[n] / _cv[n], 0)}) |" for n, lab in (("ma13", "13-week average"), ("ses", "Exponential smoothing"))] + [f"| Saved by the forecast | {_k(_cv['ma13'] - _cv['ses'])} ({_p(1 - _cv['ses'] / _cv['ma13'], 0)}) | {_k(_e['ma13'] - _e['ses'])} ({_p(1 - _e['ses'] / _e['ma13'], 0)}) | {_k(_cv['ma13'] - _e['ses'])} ({_p(1 - _e['ses'] / _cv['ma13'], 0)}) for both |"])
_L = _R["lines"]; _lc = lambda k, c: _L[k][c]["cost"]; _ls = lambda a, b, c: f"{_k(_lc(a, c) - _lc(b, c))} ({_p(1 - _lc(b, c) / _lc(a, c), 0)})"
_TL = "\n".join(f"| {'Nothing' if c == '0' else '$' + f'{float(c):.2f}'} | {_ls('ma13|cover', 'ma13|err', c)} | {_ls('ma13|err', 'ses|err', c)} | {_ls('ses|err', 'combo|err', c)} | {({0: 'Any quantity', 1: '1 week'}).get(_L['ses|err'][c]['pack'], str(_L['ses|err'][c]['pack']) + ' weeks')} |" for c in ("0", "0.5", "1", "2"))
def _cc(n, h, m): a = np.array(_R[n + "|L2"]["curve"]); return (a[:, 3] * h / .25 + a[:, 4] * m / .30 ).min() if m == .30 else (a[:, 3] * h / .25 * (1 - m) / .70 + a[:, 4] * m / .30).min()     # unit cost is one minus the margin
_T3 = "\n".join(f"| {_p(h, 0)} | {_p(m, 0)} | " + " | ".join(_p(1 - _cc(b, h, m) / _cc(a, h, m), 0) for a, b in (("ma13|cover", "ma13|err"), ("ma13|err", "ses|err"), ("ses|err", "combo|err"))) + " |" for h, m in ((.25, .30), (.15, .30), (.40, .30), (.25, .15), (.25, .45)))
_bl = _R["blend"]; _ten = 1 - _bl["0.1"]["best"]["cost"] / _bl["0.0"]["best"]["cost"]; _w = lambda n: _R[n + "|err|L2"]["wape"]
_slope = lambda a, b: (1 - _c(b) / _c(a)) / (1 - _w(b) / _w(a)) * .1
def _off(n, dk): a = np.array(_R[n]["curve"])[:, 2]; i = int(a.argmin()); return a[i + int(round(dk / .1))] / a[i] - 1
_Dt = _R["detail"]; _wi = _Dt["within"]; _tr = _R["sales"] * .70 / 52
_T4 = "\n".join(f"| {c} | {_Dt['cover']['cls'][i]['n']:,} | {_Dt['cover']['cls'][i]['weeks']:.1f} | {_p(_Dt['cover']['cls'][i]['fill'])} | {_Dt['err']['cls'][i]['weeks']:.1f} | {_p(_Dt['err']['cls'][i]['fill'])} |" for i, c in enumerate(("Smooth", "Erratic", "Intermittent", "Lumpy")))
_ln = lambda k: _R[k]["best"]["lines"]
assert all(_R["store"]["combo|err|L2"][a][h] < _R["store"]["ses|err|L2"][a][h] for a in range(3) for h in (0, 1)) and all(abs(_R["tuned"][k] / _R[k]["best"]["cost"] - 1) < .005 for k in _R["tuned"])
_sub = dict(T1=_T1, T2=_T2, T3=_T3, T4=_T4, T2x2=_T2x2, TL=_TL, UN=f"{_R['units'] / 1e6:.1f}", SALES=f"{_R['sales'] / 1e6:.1f}", S_ses=_k(_c("ma13") - _c("ses")), P_ses=_p(1 - _c("ses") / _c("ma13"), 0), S_lgb=_k(_c("ses") - _c("lgb")), S_c2=_k(_c("ses") - _c("c2")), S_combo=_k(_c("ses") - _c("combo")), P_combo=_p(1 - _c("combo") / _c("ses"), 0),
    E_c2med=_p(_w("c2med")), E_c2=_p(_w("c2")), S_med=_k(_c("c2med") - _c("c2")), TEN=_p(_ten, 0), SLa=_p(_slope("ma13", "ses"), 0), SLb=_p(_slope("ses", "combo"), 0), G_ses=_p(1 - _w("ses") / _w("ma13"), 0), G_combo=_p(1 - _w("combo") / _w("ses"), 0),
    P_rule=_p(1 - _e["ma13"] / _cv["ma13"], 0), P_rule2=_p(1 - _e["ses"] / _cv["ses"], 0), P_fc=_p(1 - _cv["ses"] / _cv["ma13"], 0), P_both=_p(1 - _e["ses"] / _cv["ma13"], 0), WS_c=f"{_wi['steady']['cover']:.1f}", WS_e=f"{_wi['steady']['err']:.1f}", WR=f"{_wi['restless']['err']:.1f}", TOP5=_p(_R["who"]["top5"], 0),
    C_abc=_k(_R["cover_by"]["abc"]), C_cls=_k(_R["cover_by"]["class"]), C_cover=_k(_cv["ma13"]), C_masales=_k(_c("ma13", "sales")), C_sessales=_k(_c("ses", "sales")), KSa=f"{_R['ses|err|L2']['best']['k']:.1f}", KSb=f"{_R['ses|sales|L2']['best']['k']:.1f}", Q_ma=_p(_c("ma13", "quarter") / _c("ma13") - 1, 0), Q_ses=_p(_c("ses", "quarter") / _c("ses") - 1, 0),
    S_lead=_k(_c("ses") - _c("ses", "err", "L1")), TR1=_k(_tr, 0), TR=_k(_tr * .25, 0), TR8=_k(_tr * .25 * 8, 0), LN=_k(_ln("ma13|err|L2") - _ln("ma13|cover|L2")), LRk=_k(_lc("ma13|cover", "1") - _lc("ma13|err", "1")), S_pack=_k(_c("ses", l="pack4") - _c("ses", l="pack2")), LNP=_k(_ln("ses|pack2") - _ln("ses|pack4"), 0), BEP=f"{100 * (_c('ses', l='pack4') - _c('ses', l='pack2')) / (_ln('ses|pack2') - _ln('ses|pack4')):.0f}",
    P10_rule=_p(1 - _c("ma13", "err", "L10") / _c("ma13", "cover", "L10"), 0), P10_lgb=_p(1 - _c("lgb", "err", "L10") / _c("ses", "err", "L10"), 0), P10_lgbs=_p(1 - _c("lgb", "err", "L10") / _c("ses10", "err", "L10"), 0), C10_s10=_k(_c("ses10", "err", "L10"), 0), C10_avg=_k(_c("avgslow", "err", "L10"), 0), C10=_k(_c("ses", "err", "L10"), 0), C_ses=_k(_c("ses"), 0), K_lo=_p(_off("ses|err|L2", -.5), 0), K_hi=_p(_off("ses|err|L2", .5), 0), FILL=_p(_R["ses|err|L2"]["best"]["fill"], 0))

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "A better forecast is only worth what it saves in stock and lost sales. This paper takes the forecasts of a companion paper, from a 13-week average to gradient boosting and a pretrained model, "
    f"and lets each set the weekly orders of 3,000 products from three stores over a year of real sales worth ${_sub['SALES']} million. With a two-week lead time, two repairs without AI brought most of the gain. A safety stock based on each product's own variability, "
    f"instead of a fixed number of weeks of cover, cut holding cost and lost margin by {_sub['P_rule']}; exponential smoothing instead of the 13-week average cut them by {_sub['P_fc']}; both together by {_sub['P_both']}. Averaging smoothing with two AI methods added {_sub['P_combo']}. "
    "The spread of past sales served as well as recorded forecast errors, so a firm can start without a forecast archive. With real methods, a tenth less error was worth 4% to 6% of the cost. Charging one dollar for every order line halved the saving from the better rule, since it orders more often. "
    f"With a ten-week lead time, gradient boosting beat the usual smoothing by {_sub['P10_lgb']}, but a slower smoothing by only {_sub['P10_lgbs']}. "
    "A small firm should give each product its own safety stock, use a simple forecast that suits its lead time, and test an AI forecast on its own past year, in dollars, before paying for it.")
