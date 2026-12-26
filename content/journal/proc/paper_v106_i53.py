"""Chmltech Online Journal, Vol. 106, Issue 53: How many options should a small manufacturer offer?
Paper B6 of the series "AI for smart manufacturing" (Track B). Model: models/variety/ (variety_V2.py, results_V2.json; checks_V3.py, checks_V3.json); figures: figure-scripts/variety_figs.py (V2).

Changelog
  V4 (Dec 26 2026): after a second independent red team. No earlier loss changed. Corrected: the plain choice model failed because tastes followed no pattern over size, finish and top, not because two options
    were judged as a pair (the two are now tested apart, and a term for every variant repairs it); one switching rate cuts too much for three reasons, not one; the best number ran from 4 to 55, not 9 to 48;
    average costing cannot tell variants with one margin apart; the full range costs 12%, scored on fresh customers. Standard errors, a year of sales, other cut-offs and a dollar gap for random firms added.
  V3 (Dec 22 2026): three schematics added (a missing variant, cost per unit by volume, from quotes to a range); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. The V1 finding that switching counted from stock-outs misleads came mostly from a crude estimator; it is now
    shown as the danger of one rate for every distance, next to two sounder uses of the same counts, which do well. Added: a choice model without machine-learned segments, three other
    kinds of customers, wrong upkeep estimates, other cut-off shares, every input halved and doubled. Median losses given beside means, all 300 firms included, a wrong dollar claim
    removed, advice on what to record corrected, claims about four references corrected.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_R = json.load(open(os.path.join(_H, "models", "variety", "results_V2.json"), encoding="utf-8"))
_X = json.load(open(os.path.join(_H, "models", "variety", "checks_V3.json"), encoding="utf-8"))

SLUG = 'how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell'
PUBLISHED = "2026-12-22"
REVISED = "2026-12-26"
META = dict(
    volume=106, issue=53,
    title='How Many Options Should a Small Manufacturer Offer? The Cost of Variety and What Order Data Can Tell',
    short_title='How Many Options Should a Small Manufacturer Offer?',
    meta='Simulated firms with 60 variants did best with about half. A one-line cost rule or a choice model on past quotes shows which to drop.',
    revision_note="follows a second independent review. The losses first reported are unchanged, but two explanations were corrected: the plain choice model fails when tastes follow no pattern over size, finish and top, not when two options are judged together, and a model with a term for every variant repairs it; a single switching rate cuts too much for three reasons, not one. The range of the best number of variants was also misstated.",
    keywords=['product variety', 'product customization', 'assortment planning', 'complexity cost', 'discrete choice', 'substitution', 'configurator', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'lancaster': ('Lancaster, K. (1990). The economics of product variety: A survey. <em>Marketing Science, 9</em>(3), 189–206.',
        'https://doi.org/10.1287/mksc.9.3.189'),
    'ramdas': ('Ramdas, K. (2003). Managing product variety: An integrative review and research directions. <em>Production and Operations Management, 12</em>(1), 79–101.',
        'https://doi.org/10.1111/j.1937-5956.2003.tb00199.x'),
    'elmaraghy': ('ElMaraghy, H., Schuh, G., ElMaraghy, W., Piller, F., Schönsleben, P., Tseng, M., &amp; Bernard, A. (2013). Product variety management. <em>CIRP Annals, 62</em>(2), 629–652.',
        'https://doi.org/10.1016/j.cirp.2013.05.007'),
    'vanryzin': ('van Ryzin, G., &amp; Mahajan, S. (1999). On the relationship between inventory costs and variety benefits in retail assortments. <em>Management Science, 45</em>(11), 1496–1509.',
        'https://doi.org/10.1287/mnsc.45.11.1496'),
    'macduffie': ('MacDuffie, J. P., Sethuraman, K., &amp; Fisher, M. L. (1996). Product variety and manufacturing performance: Evidence from the International Automotive Assembly Plant Study. <em>Management Science, 42</em>(3), 350–369.',
        'https://doi.org/10.1287/mnsc.42.3.350'),
    'fisherittner': ('Fisher, M. L., &amp; Ittner, C. D. (1999). The impact of product variety on automobile assembly operations: Empirical evidence and simulation analysis. <em>Management Science, 45</em>(6), 771–786.',
        'https://doi.org/10.1287/mnsc.45.6.771'),
    'trattner': ('Trattner, A., Hvam, L., Forza, C., &amp; Herbert-Hansen, Z. N. L. (2019). Product complexity and operational performance: A systematic literature review. <em>CIRP Journal of Manufacturing Science and Technology, 25</em>, 69–83.',
        'https://doi.org/10.1016/j.cirpj.2019.02.001'),
    'randall': ('Randall, T., &amp; Ulrich, K. (2001). Product variety, supply chain structure, and firm performance: Analysis of the U.S. bicycle industry. <em>Management Science, 47</em>(12), 1588–1604.',
        'https://doi.org/10.1287/mnsc.47.12.1588.10237'),
    'fogliatto': ('Fogliatto, F. S., da Silveira, G. J. C., &amp; Borenstein, D. (2012). The mass customization decade: An updated review of the literature. <em>International Journal of Production Economics, 138</em>(1), 14–25.',
        'https://doi.org/10.1016/j.ijpe.2012.03.002'),
    'hvam': ('Hvam, L., Mortensen, N. H., &amp; Riis, J. (2008). <em>Product customization</em>. Springer.',
        'https://doi.org/10.1007/978-3-540-71449-1'),
    'kok': ('Kök, A. G., &amp; Fisher, M. L. (2007). Demand estimation and assortment optimization under substitution: Methodology and application. <em>Operations Research, 55</em>(6), 1001–1021.',
        'https://doi.org/10.1287/opre.1070.0409'),
    'fishvaid': ('Fisher, M., &amp; Vaidyanathan, R. (2014). A demand estimation procedure for retail assortment optimization with results from implementations. <em>Management Science, 60</em>(10), 2401–2415.',
        'https://doi.org/10.1287/mnsc.2014.1904'),
    'anupindi': ('Anupindi, R., Dada, M., &amp; Gupta, S. (1998). Estimation of consumer demand with stock-out based substitution: An application to vending machine products. <em>Marketing Science, 17</em>(4), 406–423.',
        'https://doi.org/10.1287/mksc.17.4.406'),
    'vulcano': ('Vulcano, G., van Ryzin, G., &amp; Ratliff, R. (2012). Estimating primary demand for substitutable products from sales transaction data. <em>Operations Research, 60</em>(2), 313–334.',
        'https://doi.org/10.1287/opre.1110.1012'),
    'train': ('Train, K. E. (2009). <em>Discrete choice methods with simulation</em> (2nd ed.). Cambridge University Press.',
        'https://doi.org/10.1017/CBO9780511805271'),
    'talluri': ('Talluri, K., &amp; van Ryzin, G. (2004). Revenue management under a general discrete choice model of consumer behavior. <em>Management Science, 50</em>(1), 15–33.',
        'https://doi.org/10.1287/mnsc.1030.0147'),
    'silver': ('Silver, E. A., Pyke, D. F., &amp; Thomas, D. J. (2017). <em>Inventory and production management in supply chains</em> (4th ed.). CRC Press.',
        'https://doi.org/10.1201/9781315374406'),
    'eppen': ('Eppen, G. D. (1979). Effects of centralization on expected costs in a multi-location newsboy problem. <em>Management Science, 25</em>(5), 498–501.',
        'https://doi.org/10.1287/mnsc.25.5.498'),
    'j29': ('Lee, Q. F. (2026). From SOP to working agent: Building a quote-request agent for a small fabrication shop, step by step. <em>Chmltech Online Journal, 106</em>(29).',
        'https://www.chmltech.com/post/from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop'),
}

DOWNLOADS = [{'file': 'product_variety_model.py',
  'label': 'Variety model',
  'note': 'variety_V2.py: the firms, their customers and the ten ways of choosing; checks_V3.py is in the package (Python 3 with numpy, scipy and numba)'},
 {'file': 'chmltech-product-variety-model.zip', 'label': 'Model package', 'note': 'Model, results and README'}]
DOWNLOADS_BOX = {'button': 'Model and results', 'note': 'Free, no sign-up. Put in your own margins, changeovers and upkeep.', 'title': 'Download the variety model'}

BODY = r"""
## Introduction

Customers like choice, and saying yes to one more colour or size feels free. The bill arrives elsewhere: another changeover on the line, another item in stock, another drawing to keep up to date, another chance to ship the wrong thing. Small manufacturers often know that their range has grown too wide and do not know which options to drop.

The trade-off has been studied for decades [@lancaster, @ramdas, @elmaraghy], and for shops there is theory on how wide a range should be when each item needs its own stock [@vanryzin]. In a study of 70 car plants, variety hurt productivity and quality much less than conventional wisdom predicts, though complexity in parts did lower productivity [@macduffie]. At one plant, day-to-day variation in options had no significant short-run effect on direct labour hours but raised overhead, rework and stock [@fisherittner]. A review of the literature found that product complexity goes with worse cost and time, and less clearly with worse quality and delivery [@trattner]. A study of bicycle makers added that some kinds of variety, such as frame material, mostly raise production cost and others, such as colour, mostly raise the cost of mismatch between supply and demand [@randall]. Mass customization promises a way out, with configurators, modular designs and late finishing [@fogliatto, @hvam].

The hard part is the customer. When an option disappears, some buyers take the next best one and others leave. A firm that ignores this will either cut too little, because every variant seems to bring in sales, or cut too much. Retail research has methods for estimating it from sales data. At a Dutch supermarket chain one of them pointed to a large rise in profit [@kok], and another, which breaks each product down into its attributes, raised sales by 4% to 6% where it was put to use [@fishvaid]. How to learn switching from days when an item was out of stock is a subject of its own [@anupindi, @vulcano]. A small manufacturer has something a supermarket lacks: its quotes record what each customer asked for, and whether the order was won.

This paper asks two questions. How does the result of a small manufacturer change with the number of options, and what moves the best number? And can the firm's own quote history tell it which options to keep, with a simple rule or with a machine learning model of customer choice? Both are answered by simulation, in which the true best range is known.

## The Firm and Its Customers

### 2.1 The range

Table 1 lists what is assumed about the firm, which makes one product family, such as a workbench, in 4 sizes, 5 finishes and 3 tops: 60 variants. It makes them in batches for stock. In the base case it receives 3,000 quote requests a year and earns C$450 on each unit sold, after materials and direct labour.

Each customer has an ideal size, finish and top. Tastes are concentrated, so some variants are asked for far more than others. If the ideal variant is not offered, the customer compares the rest, each of which is worth less the further it is from the ideal, with buying elsewhere. Some buy elsewhere even when their ideal is on offer: with the full range the middle firm won {WON} of its quotes. How much less differs from customer to customer: a wrong size weighs most, a wrong finish least. Figure 1 follows one of them. This is a model of discrete choice with random tastes [@train, @talluri].

FIG s1-a-missing-variant || What happens when the variant asked for is not offered. Left, one customer's view of the range; right, the choice he faces. || Left, the 60 variants as three blocks, one for each top, with four sizes across and five finishes down. One cell is outlined as asked for but not offered; the same size in another finish is shaded darkest, a different size much paler. Right, a decision chart: if the variant is on offer the customer buys it or buys elsewhere; if not, he compares the best one left with buying elsewhere, and either switches, so that the sale is kept, or leaves. ||


### 2.2 What variety costs

TABLE The inputs, with the base case and the range drawn for random firms. || All are assumptions. Ranges are drawn evenly on a logarithmic scale, except the last.
| Input | Base | Range |
{T1}

Each variant offered costs money in five ways.

- **Changeovers and batch stock.** The firm makes each variant in its economic batch [@silver]. With yearly demand D, a changeover cost K and a holding cost h per unit and year, changeovers and the average batch stock together cost

TEX C_{\text{batch}} = \sqrt{2\,K\,h\,D}

Eq. (1) explains why slow movers are expensive. A variant that sells a quarter as much still costs half as much. Figure 2 shows what that does to the cost of each unit.

- **Safety stock**, for a 95% chance of no stock-out in a replenishment cycle. It too grows with the square root of demand, so sixty small stocks need more than thirty larger ones, the well-known pooling effect [@eppen]. The spread of demand over the lead time is taken as 1.2 times the square root of its mean.
- **Upkeep**, a fixed amount per variant and year for drawings, bills of material, prices, fixtures and the catalogue.
- **Order errors**, whose cost per unit rises with the logarithm of the number of variants.

The result for a year is

TEX \text{result} = \sum_{v} \left( m\, D_v - C_{\text{batch},v} - C_{\text{safety},v} - C_{\text{upkeep}} \right) - C_{\text{errors}}

where m is the margin per unit and the sum runs over the variants offered. In Eq. (2) the demand D<sub>v</sub> of each variant depends on which others are offered.

FIG s2-cost-per-unit-by-volume || What a variant costs per unit sold, by how much it sells, with the base case inputs. Order errors are left out. The dashed line belongs to a rule tested in Section 5.3. || Stacked bars for variants that sell 200, 50, 25 and 10 units a year. Their own cost per unit is 35, 85, 137 and 272 Canadian dollars. Changeovers and batch stock, safety stock and upkeep all rise as sales fall, upkeep fastest, from 7.50 to 150 dollars. Only the last bar passes the dashed line at 225 dollars, half of the margin. ||


## Finding the Best Range

With 60 variants there are far too many possible ranges to try. The search starts from the full range and removes, one at a time, the variant whose loss helps most; the best point on that path is then improved by adding or removing single variants. The search uses the true behaviour of 4,000 simulated customers, so its answer serves as the benchmark. The ways of choosing are scored on 12,000 other customers.

The first question is answered with 40 firms that share the base case costs but differ in their customers' tastes, and by changing one input at a time. For the second, 300 firms were drawn with all inputs random.

## Choosing Without Knowing the Customers

A real firm sees only its records. Each random firm was given a history of 300, 1,000 or 3,000 past quotes: what the customer asked for, what was available and what was bought, if anything. A variant was out of stock for 8% of the quotes, so the history holds some cases in which customers met a gap. Ten ways of choosing the range were compared (Table 2, Figure 3). The first five are within reach of anyone with a spreadsheet.

TABLE Ten ways to choose the range. || The first five need only sales figures and costs. The others use the quote history. Own costs: changeovers and batch stock from Eq. (1), safety stock and upkeep; order errors are left out.
| Way | How it decides |
| Keep everything | No change |
| Top 80% of sales | Keeps the best sellers that make up 80% of units, the usual ABC cut |
| Average cost per unit | Spreads all variety costs evenly over units, as standard costing does, and drops variants that did not sell or whose margin does not cover the average |
| Own costs, no switching | Charges each variant its own costs and drops it if its margin does not cover them. Assumes every buyer of a dropped variant is lost |
| Own costs, half switch | The same, but assumes that half the buyers take another variant |
| Own costs, counted switching | The same, with the share of buyers who switched when their variant was out of stock, counted from the quotes |
| One switching rate + search | Searches for the best range, assuming that the counted share of buyers goes to the nearest variant left, however far away it is |
| Distance model + search | Searches for the best range with a model of how buying falls off as an offer moves away from what was asked for in size, finish or top |
| Choice model, one segment | Searches with a model of what customers buy, fitted to all quotes: one set of preferences for sizes, finishes and tops |
| Choice model, five segments | The same, with five customer segments found in the data by machine learning |

The last is a latent class logit [@train], fitted by expectation-maximization. A segment might be, in effect, buyers who insist on the large size and do not mind the finish. The choice models use what was bought, which quotes were lost and what was available. They do not use what was asked for; the three ways above them do.

FIG s3-from-quotes-to-a-range || Three routes from the same quote records to a range. Keeping everything, the tenth way, needs no records. || Flow chart. Quote records, with what was asked for, what was on offer and what was bought or lost, lead along three routes to a range that is scored against the best range, which knows the customers. Top route: units sold of each variant feed a spreadsheet rule. Middle route: who switched and how far, when a variant was missing, feeds one switching rate or a model of distance. Bottom route: what was bought and lost, out of what was on offer, feeds a model of customer choice with one segment or five. The two lower routes use a computer search. ||



## Results

### 5.1 The curve is steep at first and flat at the top

FIG fig1-profit-and-variants || Left, the yearly margin and the result after variety costs. Right, where the cost of variety comes from. Mean of 40 base case firms, dropping the least useful variant first. || Two charts against 1 to 60 variants. Left, margin before variety costs rises fast to about 520 thousand dollars at 20 variants and then flattens near 605 thousand at 60. The result after variety costs peaks at 387 thousand at 27 variants and falls to 339 thousand at 60. Right, stacked costs grow from under 10 thousand to about 266 thousand dollars at 60 variants, with upkeep and order errors the largest parts at the right end. ||

In the base case the best range had {BN} of the 60 variants. Offering all 60 sold {UP} more units and earned about C${LOSS} thousand less a year, {LOSSP} of the result (Figure 4, left). The first ten variants brought in {TEN} of the best result. The curve is flat around its top. A typical firm could offer anywhere from {SPa} to {SPb} variants and stay within 3% of its best result. It does not need the exact number, but the band sits in a different place for each firm.

The right side of Figure 4 shows why the result falls. Changeovers and stock grow more slowly as variants are added, because each addition is a smaller seller. Upkeep grows in a straight line, since a drawing costs the same to maintain whether it sells three units or three hundred. By 60 variants upkeep and order errors made up {OH} of the cost of variety. They are also the two parts that a cost system rarely ties to a variant.

Across the 300 random firms the best number ran from {F0} to {F100}, and from {F5} to {F95} in nine firms out of ten, with {F50} in the middle. In the middle firm the full range gave away {G50} of the best possible result; in the worst twentieth it turned a profit into a loss. In the best twentieth the full range cost almost nothing. There is no single right number of options for a small manufacturer, only a right number for its own costs and volume.

### 5.2 What moves the best number

FIG fig2-what-moves-the-best-number || Best number of variants when one input is halved or doubled. || Dot chart around the base case of 27 variants, two dots for each input. Halved and doubled, the best number of variants moves: margin 13 and 41; concentration of tastes 37 and 16; quotes 19 and 35; upkeep 32 and 21; order errors 30 and 21; changeover time 29 and 25; lead time 27 and 26; how particular customers are 28 and 28. ||

Figure 5 halves and doubles each input in turn. Four inputs move the number most: margin, volume, upkeep and how concentrated tastes are. A firm with twice the quotes could afford {TW} variants, one with half {HA}. If a few variants draw most of the requests, the best range is short; if tastes are spread evenly, it is long.

**Faster changeovers did less than expected.** Shorter changeovers are the usual advice for firms that want more variety. Here, cutting them to a quarter raised the best number only to {SQ}. It was still worth C${SQP} thousand a year, since every remaining variant became cheaper to make. In a plant where the line is the bottleneck the gain would be larger, as the model charges changeover hours at a fixed rate.

**Cheaper paperwork did more.** A configurator is software that lets a customer or salesperson combine options by rule and then produces the drawing, the bill of material and the price [@hvam]. If it halves upkeep and removes three quarters of order errors, the best number rises to {CF} and the result by C${CFP} thousand. These effects were assumed, not measured, so a firm should put in its own.

**How particular customers are hardly mattered to the number.** It mattered to the result, and to which variants should stay.

The random firms broadly agree. Ranked by how closely it went with the best number, the strongest input was upkeep, followed by how concentrated tastes are, order errors, quotes and margin. Changeover time and lead time hardly showed.

### 5.3 Choosing from the firm's own records

FIG fig3-how-close-each-rule-comes || Yearly result lost against the best range, by way of choosing. {NF} random firms, history of 1,000 quotes. || Pairs of bars, middle firm and mean. Choice model with one segment 0.3% and 1.0%; five segments 0.8% and 1.3%; distance model 2.4% and 3.4%; own costs with half switching 1.8% and 4.3%; with counted switching 2.3% and 8.8%; top 80% of sales 2.9% and 7.5%; own costs without switching 5.3% and 8.7%; one switching rate with search 7% and 28%; average cost per unit 11% and 29%; keep everything 15% and 34%. ||

TABLE Result lost against the best range, with a history of 1,000 quotes. || {NF} random firms. Middle firm: half of the firms lost less. Worst twentieth: the loss exceeded by one firm in twenty. A loss above 100% means that the firm loses money.
| Way | Variants kept | Middle firm | Mean | Worst twentieth |
{T3}

The mean and the middle firm tell different stories here (Table 3, Figure 6). Keeping everything cost the middle firm {R_all} of its best result. The mean is {A_all}, because a few firms with thin margins and high upkeep lost everything. Both numbers are used below. The means have standard errors of about {SE_c1} for the plain choice model, {SE_half} for the half rule, {SE_top} for the 80% cut and {SE_all} for keeping everything.

**The usual cost accounting hardly improved on keeping everything.** It spreads the cost of variety evenly over all units, so slow movers look as cheap as best sellers. In this family every variant earns the same margin, and then the method cannot tell them apart at all. It kept {AVN} of the 60 variants, and nearly all that it dropped were those with no recorded sale.

**The 80% cut is a fair start.** It ignores costs altogether, and still lost only {R_top} in the middle firm. Its weakness is that it cuts at the same point whether upkeep is C$500 or C$4,500 a variant, and so its worst cases were poor. Cutting at 70% or 90% did not help: the mean losses were {A_t70} and {A_t90}.

**A better rule fits on one line.** Charge each variant its own changeovers, stock and upkeep. Keep it only if half its margin covers them. The half stands for the buyers who would take something else. This rule lost {R_half} in the middle firm and {A_half} on average. When the range was cut to its best size, {SW50} of the buyers of dropped variants took another one in the middle firm, and between {SW5} and {SW95} in nine firms out of ten. The rule does not depend on the exact half: keeping 40% of the margin lost {A_k4} on average and keeping 60% lost {A_k6}. Its worst cases are small firms in which it dropped too much. The rule needs only sales figures, and a firm has a whole year of them. With a year of sales instead of 1,000 quotes it lost {R_hy} in the middle firm and {A_hy} on average.

**The choice models came closest, and the plain one was enough.** With 1,000 quotes the choice model with one set of preferences lost {A_c1} on average, and with 300 quotes {A_c1s}. Letting machine learning find five customer segments did not improve it: {A_c5} and {A_c5s}. For the base case firm the gap between the plain choice model and the half rule was worth about C${DIFF} thousand a year; over the random firms, some of them larger and with costlier variants, it averaged C${DIFFR} thousand. For most small firms that will not pay for a specialist.

### 5.4 Counting how customers switch

A firm can count, in its own quotes, how often a customer whose variant was out of stock bought another one. How much that count is worth depends on what is done with it.

The count itself came out a little high, {CNT} in the middle firm against the {SW50} who really switched after the cut. A customer who finds the grey finish missing on an ordinary day can choose among more than 50 other variants, and one of them is usually close. After the range is cut by half, the closest one may be gone as well.

**One rate for every distance is a trap.** The natural next step is to tell a computer that this share of buyers will move to the nearest variant left, and let it search for the best range. The search then finds that it can drop almost everything, because the buyers seem to follow wherever they are sent. In {ONE} of the firms it ended with a single variant. The average loss was {A_one}, not much better than doing nothing.

Three things work together here. The search ignores how far the buyers are sent. The count is too high for a range that has been cut. And the cost of order errors, as modelled, falls to nothing when one variant is left, which rewards the last cuts. With errors charged as for the full range, {ONEf} of the firms still ended with one variant and the loss was {A_onef}. If buyers move only to a variant that differs in one respect, the loss was {A_step}. With a cautious rate of 30% it was {A_o3}, but that figure was found by trying, and another market may need another.

**The same count is useful in other ways.** Put in place of the half in the one-line rule, it lost {R_cnt} in the middle firm, about as much as the half itself, though it failed badly in one firm in twenty. Part of that is chance, since 1,000 quotes hold only about 80 stock-outs. A count averaged with a half, as if 20 more cases had been seen, lost {A_pull} on average instead of {A_cnt}. A model of distance does better. It learns from the quotes how much less a customer wants an offer with the wrong size, the wrong finish or the wrong top, and lets buying fall as the offers move away from the request. It lost {R_dis} in the middle firm and {A_dis} on average, with few bad cases.

### 5.5 How far the ranking holds

The simulated customers weigh size, finish and top separately, and so do the choice models. That is an advantage which real customers may not grant. Table 4 repeats the test with customers of other kinds. Some accept only the exact variant. Some judge finish and top together as one look. In the last market tastes follow no pattern: one size may be popular in one finish only. The table adds an eleventh way, a plain choice model with an extra term for every variant.

TABLE Mean loss against the best range when customers behave differently. || History of 1,000 quotes. The first column has {NF} firms, the others {NO} each. Exact only: that share of customers buys the variant asked for or nothing. One look: finish and top must both be right or count as wrong. No pattern: popularity is spread over the 60 variants at random.
| Way | As modelled | 30% exact only | 70% exact only | One look | No pattern |
{T4}

**The plain choice model fails when tastes have no pattern.** Judging two options as one look did it no harm ({A_look}). Its loss rose to {A_scat} when the popularity of a variant could not be put together from its size, its finish and its top, because the model has no other way to describe it. Five segments softened this. The extra term for every variant cured most of it: the loss was {A_tscat}, against {A_tmain} in the original market. With both changes at once the figures were {A_c1p} without the term and {A_tpair} with it. A firm that uses a choice model should therefore include that term, or compare the model's shares with the units sold of each variant.

The half rule lost most where few customers switch, as it must. The distance model was never first in the original market and never bad in any. It needs one thing that the choice models do without: a record of what the customer asked for first.

**What if the inputs are wrong?** The half rule was tried with a wrong figure for upkeep. Guessing twice the true cost raised its mean loss from {A_half} to {A_up2}; guessing half of it raised it to {A_up05}. The share of margin matters in the same way: a rule that kept a variant only if 30% of its margin covered the costs lost {A_k3}, one that used 70% lost {A_k7}. Both point the same way. Cutting too much costs more than cutting too little.

## Discussion

### 6.1 What it means for a small manufacturer

CALLOUT Charge every variant its own changeovers, stock and upkeep, and keep it only if half its margin pays for them. Where customers need the exact variant, as with spare parts, assume that far fewer than half will switch. Protect the variants that key customers buy. Cut in steps, not all at once.

**Find out what upkeep costs.** It had one of the strongest influences on the answer and is the input that firms know least. List everything that somebody does each year because the variant exists, from price lists to test certificates, and count the hours. Make a low and a high estimate. Too high a figure is the expensive mistake, since it drops variants that pay their way (Section 5.5), so cut first what fails on the low one. If upkeep is C$1,500 and the margin C$450, a variant must sell four units a year to pay for its paperwork, and seven by the half rule, before any changeover or stock.

**Record every quote, won or lost.** The choice models work because they see what was bought, what was lost and what was on offer. Many firms keep only orders. A record of all quotes costs little, and a note of what was out of stock at the time helps, though the model did almost as well without it. What the customer first asked for is worth a column too: the distance model needs it. An agent that reads quote requests can fill it in, as an earlier paper described [@j29]. A customer who believes that an option does not exist will not ask for it, so such records understate the wish for what is missing.

**Cut in steps.** The curve is flat at the top, so half the cut brings well over half the gain. After each step the firm can watch whether the buyers of the dropped variants come back for something else. This should help against the trap in Section 5.4, since each step is measured with the range that it leaves. It was not simulated.

**Dropping from stock is not the same as refusing.** A slow variant can stay in the catalogue as made to order, at a longer lead time and a price that covers its changeover. That removes its stock, and most of the problem if stock is what makes it expensive. It does not remove upkeep, which is why the drawings and price lists of dead variants deserve a clear-out of their own.

**Where a language model or an image generator fits.** Both can help a customer describe or picture an option. Neither knows what the option costs. A firm that adds a design assistant to its website without a rule for what it may offer is adding variety without a price.

### 6.2 Limitations

- **A simulated firm.** Every input is an assumption, and so are the customers. The ranking of the ways to choose changed with the kind of customer in Section 5.5.
- **The half rule fits these firms.** It works best where half the buyers or more switch. Few firms know their own share, and that is a reason to count it.
- **One order, one unit.** A large customer who buys one slow variant along with a hundred fast ones may leave with all the business if it is dropped. That needs a person's judgement.
- **Prices stay fixed.** The firm could also charge more for rare options, which often beats dropping them. That was not tested.
- **No capacity limit.** If the line is full, the hours freed by fewer changeovers are worth more than their cost, and the best range is smaller.
- **Purchased parts are left out.** Fewer variants often mean fewer parts and better prices from suppliers, another reason for a smaller range.

### 6.3 A practical sequence

- List the variants of one product family with units sold and margin per unit over the past year.
- Estimate the upkeep of a variant in hours and dollars.
- For each variant, add changeovers and batch stock from Eq. (1), safety stock and upkeep.
- Mark the variants for which half the margin does not cover that sum.
- Take out of the list those bought by customers who must be kept, and those that others depend on.
- Move the worst third of the rest to made to order or drop them. Tell customers what replaces each one.
- From today, record in every quote what was first asked for, what was offered and what was bought.
- After six months, repeat the sums with the counted share of buyers who switched, averaged with a half until there are a few hundred cases. Consider a choice model if the family brings in several hundred quotes a year, and test it against the simple rule before trusting it.

## Conclusions

Simulated manufacturers with up to 60 variants of one product were used to find the best range and to test ten ways of choosing it from their own records.

- In the base case the best range was about {BN} of 60 variants. Offering all of them sold {UP} more units and lowered the yearly result by {LOSSP}.
- Margin, volume, the upkeep of each variant and the concentration of tastes moved the best number most. Faster changeovers moved it little.
- Keeping everything lost {R_all} of the best result in the middle firm and {A_all} on average. The 80% cut lost {R_top} and {A_top}. A rule that charges each variant its own costs against half its margin lost {R_half} and {A_half}.
- Models of customer choice fitted to 1,000 past quotes lost about {A_c1} on average, and the plain one did as well as the one with machine-learned segments. Where tastes followed no pattern over the options, the plain one lost {A_scat}, and {A_tscat} with a term for every variant.
- Assuming the counted switching rate for every distance made a search cut far too much.

The first step needs no model. It is a list of variants with the cost of keeping each one alive.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. One of the references is the author's own paper in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_C = _R["cases"]; _F = _R["firms"]; _B0 = _R["base"]; _O = _R["other"]
_p = lambda x, d=0: f"{100 * x:.{d}f}%".replace("-", "−")
_pt = np.array(_C["Base case"]["path"]); _b = _pt[_pt[:, 1].argmax()]; _full = _pt[_pt[:, 0] == 60][0]; _at = lambda n: _pt[_pt[:, 0] == n][0]; _n = lambda k: f"{np.mean(_C[k]['n']):.0f}"; _z = lambda k: np.mean(_C[k]["z"])
_l = lambda k, h="1000", F=None: np.array([(f["best"] - f["rules"][h][k][0]) / f["best"] for f in (F or _F)]); _m = lambda k, h="1000", d=0, F=None: _p(_l(k, h, F).mean(), d); _md = lambda k, d=1: _p(np.median(_l(k)), d); _kn = lambda k: f"{np.mean([f['rules']['1000'][k][1] for f in _F]):.0f}"
_W = ["Choice model, one segment", "Choice model, five segments", "Distance model + search", "Own costs, half switch", "Own costs, counted switching", "Top 80% of sales", "Own costs, no switching", "One switching rate + search", "Average cost per unit", "Keep everything"]
_T3 = "\n".join(f"| {k} | {_kn(k)} | {_md(k)} | {_m(k, d=1)} | {_p(np.percentile(_l(k), 95))} |" for k in _W)
_TV = "Choice model, a term per variant"
_xl = lambda k, w: np.array([f["loss"][w] for f in _X[k]]); _xm = lambda k, w, d=1: _p(_xl(k, w).mean(), d); _se = lambda l: f"{100 * np.std(l) / len(l) ** .5:.1f} points"
for _k in ("exact30", "exact70", "pair"): assert abs(np.mean([f["best"] for f in _O[_k]]) / np.mean([f["best"] for f in _X[_k]]) - 1) < 1e-9
_ORD = [k for k in _W if k not in ("Average cost per unit", "Keep everything")]; _ORD.insert(1, _TV)
_T4 = "\n".join(f"| {k} | " + " | ".join((_xm("None", k), _xm("exact30", k), _xm("exact70", k)) if k == _TV else (_m(k, d=1, F=F) for F in (_F, _O["exact30"], _O["exact70"]))) + f" | {_xm('look', k)} | {_xm('scatter', k)} |" for k in _ORD)
_bf = 1 - sum(f["all"] for f in _B0) / sum(f["best"] for f in _B0)
_IN = [("Quote requests a year", "3,000", "1,500–6,000"), ("Margin per unit, after materials and direct labour", "C$450", "C$300–675"), ("Value of a unit in stock", "C$700", "C$500–1,000"), ("Yearly cost of holding stock, share of its value", "25%", "18–35%"), ("Hours per changeover", "1.5", "0.5–4.5"), ("Line and crew, per hour", "C$160", "C$110–230"),
    ("Upkeep per variant and year", "C$1,500", "C$500–4,500"), ("Replenishment time, weeks", "4", "2–8"), ("Cost of order errors per unit sold, at 60 variants", "C$60", "C$20–180"), ("How particular customers are (multiplier)", "1", "0.5–2"), ("How concentrated tastes are (exponent)", "1", "0.5–2"), ("Appeal of the product against buying elsewhere", "0", "−0.35 to 0.35")]
_all = [f["n"] for f in _F]; _sw = [f["switch"] for f in _F if f["switch"] is not None]; _sp = np.median(_R["span"], 0)
_sub = dict(T1="\n".join("| " + " | ".join(r) + " |" for r in _IN), T3=_T3, T4=_T4, NF=len(_F), NO=len(_O["pair"]), BN=f"{_b[0]:.0f}", UP=_p(_full[7] / _b[7] - 1), LOSS=f"{np.mean([f['best'] - f['all'] for f in _B0]) / 1000:.0f}", LOSSP=_p(_bf), WON=_p(np.median([f["won"] for f in _F])), F0=min(_all), F100=max(_all), TEN=_p(_at(10)[1] / _b[1]), SPa=f"{_sp[0]:.0f}", SPb=f"{_sp[1]:.0f}", OH=_p((_full[5] + _full[6]) / _full[3:7].sum()),
    F5=f"{np.percentile(_all, 5):.0f}", F50=f"{np.median(_all):.0f}", F95=f"{np.percentile(_all, 95):.0f}", G50=_md("Keep everything", 0), TW=_n("quotes x2"), HA=_n("quotes x0.5"), SQ=_n("Changeovers cut to a quarter"), SQP=f"{(_z('Changeovers cut to a quarter') - _z('Base case')) / 1000:.0f}", CF=_n("Both configurator effects"), CFP=f"{(_z('Both configurator effects') - _z('Base case')) / 1000:.0f}",
    AVN=_kn("Average cost per unit"), R_all=_md("Keep everything", 0), A_all=_m("Keep everything"), R_top=_md("Top 80% of sales"), A_top=_m("Top 80% of sales", d=1), R_half=_md("Own costs, half switch"), A_half=_m("Own costs, half switch", d=1), A_c1=_m("Choice model, one segment", d=1), A_c1s=_m("Choice model, one segment", "300", 1), A_c5=_m("Choice model, five segments", d=1), A_c5s=_m("Choice model, five segments", "300", 1),
    DIFF=f"{np.mean([f['rules']['1000']['Choice model, one segment'][0] - f['rules']['1000']['Own costs, half switch'][0] for f in _B0]) / 1000:.0f}", SW5=_p(np.percentile(_sw, 5)), SW50=_p(np.median(_sw)), SW95=_p(np.percentile(_sw, 95)), CNT=_p(np.median([f["counted1000"] for f in _F])), ONE=_p(np.mean([f["rules"]["1000"]["One switching rate + search"][1] == 1 for f in _F])), A_one=_m("One switching rate + search"),
    R_cnt=_md("Own costs, counted switching"), R_dis=_md("Distance model + search"), A_dis=_m("Distance model + search", d=1), A_c1p=_m("Choice model, one segment", F=_O["pair"]), A_up2=_m("half switch, upkeep guessed x2", d=1), A_up05=_m("half switch, upkeep guessed x0.5", d=1), A_k3=_m("keep if 0.3 of margin covers"), A_k7=_m("keep if 0.7 of margin covers"), A_k4=_m("keep if 0.4 of margin covers", d=1), A_k6=_m("keep if 0.6 of margin covers", d=1), SE_c1=_se(_l(_W[0])), SE_half=_se(_l("Own costs, half switch")), SE_top=_se(_l("Top 80% of sales")), SE_all=_se(_l("Keep everything")),
    A_t70=_xm("None", "top 70%"), A_t90=_xm("None", "top 90%"), R_hy=_p(np.median(_xl("None", "half rule, a year of sales")), 1), A_hy=_xm("None", "half rule, a year of sales"), DIFFR=f"{np.mean([f['rules']['1000'][_W[0]][0] - f['rules']['1000']['Own costs, half switch'][0] for f in _F]) / 1000:.0f}",
    ONEf=_p(np.mean([f["kept"]["one rate, errors as at 60"] == 1 for f in _X["None"]])), A_onef=_xm("None", "one rate, errors as at 60", 0), A_step=_xm("None", "one rate, one step only", 0), A_o3=_xm("None", "one rate, fixed at 0.3", 0), A_pull=_xm("None", "counted switching, pulled to a half"), A_cnt=_m("Own costs, counted switching", d=1),
    A_look=_xm("look", _W[0]), A_scat=_xm("scatter", _W[0], 0), A_tscat=_xm("scatter", _TV, 0), A_tmain=_xm("None", _TV, 0), A_tpair=_xm("pair", _TV, 0))

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "Every option that a manufacturer offers wins some orders and adds changeovers, stock, paperwork and mistakes. This paper asks how many options a small manufacturer should offer and whether its own records can tell it which ones to drop. "
    f"Simulated firms offered a product in up to 60 variants to customers with different tastes, some of whom took a substitute when their first choice was missing. In the base case the best range had about {_sub['BN']} variants; offering all 60 sold {_sub['UP']} more units and lowered the yearly result by {_sub['LOSSP']}. "
    "Margin, volume, upkeep and the concentration of tastes moved the best number most, and faster changeovers moved it little. Ten ways of choosing the range were tested on 300 random firms. "
    f"In the middle firm, keeping everything lost {_sub['R_all']} of the best result, the usual 80% cut {_sub['R_top']}, and a rule that charges each variant its own costs against half its margin {_sub['R_half']}. Models of customer choice fitted to 1,000 past quotes came closer still, but machine-learned customer segments added nothing, "
    f"and the plain model failed where tastes followed no pattern over the options, until it was given a term for every variant. Assuming that a fixed share of buyers always switches, however far the substitute, led a search to cut far too much. "
    "A small firm should first find out what it costs to keep a variant alive, and cut with care: dropping too much cost more than dropping too little.")
