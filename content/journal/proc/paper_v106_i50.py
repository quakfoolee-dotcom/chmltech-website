"""Chmltech Online Journal, Vol. 106, Issue 50: Do machine learning and pretrained models beat simple forecasts?
Paper B1 of the series "AI for smart manufacturing" (Track B). Model: models/forecast/ (V2); figures: figure-scripts/forecast_figs.py (V2).

Changelog
  V4 (published Dec 25 2026): after a second independent red team. No forecast changed. Ranges in Table 2 now allow for products sold in more than one store and for weeks that share shocks, and are given for
    13 weeks as well; the average of the two newer models added, and how the averages were chosen disclosed; the explanations of Croston's and gradient boosting's low forecasts replaced by tested ones;
    the short-history test repeated after a small correction; lighter settings tried on small ranges; the pretrained model tested without leading zeros; four overstatements reworded.
  V3 (Dec 22 2026): three schematics added (how the test runs, what each method learns from, mean and median); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. A coding error in the gradient boosting model corrected (product age had been marked as the category
    instead of the department) and all its forecasts refitted; prices of coming weeks no longer given to it; the test with fewer years now really removes the older data; Croston and
    TSB tuned like smoothing; slow smoothing added, which shortens boosting's lead over 13 weeks; untested explanations removed; two preprints replaced by the published papers.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "forecast"); _R = json.load(open(os.path.join(_M, "score_V2.json"), encoding="utf-8")); _Q = json.load(open(os.path.join(_M, "more_V3.json"), encoding="utf-8")); _TR = json.load(open(os.path.join(_M, "trim_V3.json"), encoding="utf-8")); _C3 = json.load(open(os.path.join(_M, "curve_V3.json"), encoding="utf-8")); _C = _C3["main"]; _AB = json.load(open(os.path.join(_M, "ablation_V2.json"), encoding="utf-8"))

SLUG = 'do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products'
PUBLISHED = "2026-12-22"
REVISED = "2026-12-25"
META = dict(
    volume=106, issue=50,
    title='Do Machine Learning and Pretrained Models Beat Simple Forecasts? A Test on 3,000 Products and a Year of Weekly Sales',
    short_title='Do ML and Pretrained Models Beat Simple Forecasts?',
    meta='Gradient boosting and a pretrained model against spreadsheet methods on 3,000 products: alone they barely win, averaged with smoothing they do.',
    revision_note="follows a second independent review. The forecasts are unchanged. The ranges are wider, the averages and how they were chosen are reported in full, and the explanations of why two methods forecast too little were replaced.",
    keywords=['demand forecasting', 'exponential smoothing', 'gradient boosting', 'foundation models', 'Chronos-2', 'M5', 'forecast combination', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'trees': ('Januschowski, T., Wang, Y., Torkkola, K., Erkkilä, T., Hasson, H., &amp; Gasthaus, J. (2022). Forecasting with trees. <em>International Journal of Forecasting, 38</em>(4), 1473–1481.',
        'https://doi.org/10.1016/j.ijforecast.2021.10.004'),
    'chronos': ('Ansari, A. F., Stella, L., Turkmen, C., Zhang, X., Mercado, P., Shen, H., Shchur, O., Rangapuram, S. S., Pineda Arango, S., Kapoor, S., Zschiegner, J., Maddix, D. C., Wang, H., Mahoney, M. W., Torkkola, K., Wilson, A. G., Bohlke-Schneider, M., &amp; Wang, Y. (2024). Chronos: Learning the language of time series. <em>Transactions on Machine Learning Research</em>.',
        'https://openreview.net/forum?id=gerNCVqqtR'),
    'chronos2': ('Ansari, A. F., Shchur, O., Küken, J., Auer, A., Han, B., Mercado, P., Rangapuram, S. S., Shen, H., Stella, L., Zhang, X., Goswami, M., Kapoor, S., Maddix, D. C., Guerron, P., Hu, T., Yin, J., Erickson, N., Mutalik Desai, P., Wang, H., … Bohlke-Schneider, M. (2025). <em>Chronos-2: From univariate to universal forecasting</em> (arXiv:2510.15821) [Preprint]. arXiv.',
        'https://doi.org/10.48550/arXiv.2510.15821'),
    'm5acc': ('Makridakis, S., Spiliotis, E., &amp; Assimakopoulos, V. (2022). M5 accuracy competition: Results, findings, and conclusions. <em>International Journal of Forecasting, 38</em>(4), 1346–1364.',
        'https://doi.org/10.1016/j.ijforecast.2021.11.013'),
    'occam': ('Petropoulos, F., Grushka-Cockayne, Y., Siemsen, E., &amp; Spiliotis, E. (2025). Wielding Occam’s razor: Fast and frugal retail forecasting. <em>Journal of the Operational Research Society, 76</em>(8), 1564–1583.',
        'https://doi.org/10.1080/01605682.2024.2421339'),
    'kolassa22': ('Kolassa, S. (2022). Commentary on the M5 forecasting competition. <em>International Journal of Forecasting, 38</em>(4), 1562–1568.',
        'https://doi.org/10.1016/j.ijforecast.2021.08.006'),
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal, 106</em>(41).',
        'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'm5bg': ('Makridakis, S., Spiliotis, E., &amp; Assimakopoulos, V. (2022). The M5 competition: Background, organization, and implementation. <em>International Journal of Forecasting, 38</em>(4), 1325–1336.',
        'https://doi.org/10.1016/j.ijforecast.2021.07.007'),
    'm5data': ('Kaggle. (2024). <em>M5 Forecasting Accuracy dataset</em> [Data set]. Zenodo.',
        'https://doi.org/10.5281/zenodo.12636070'),
    'theorep': ('Theodorou, E., Wang, S., Kang, Y., Spiliotis, E., Makridakis, S., &amp; Assimakopoulos, V. (2022). Exploring the representativeness of the M5 competition data. <em>International Journal of Forecasting, 38</em>(4), 1500–1506.',
        'https://doi.org/10.1016/j.ijforecast.2021.07.006'),
    'gardner': ('Gardner, E. S., Jr. (2006). Exponential smoothing: The state of the art—Part II. <em>International Journal of Forecasting, 22</em>(4), 637–666.',
        'https://doi.org/10.1016/j.ijforecast.2006.03.005'),
    'sba': ('Syntetos, A. A., &amp; Boylan, J. E. (2005). The accuracy of intermittent demand estimates. <em>International Journal of Forecasting, 21</em>(2), 303–314.',
        'https://doi.org/10.1016/j.ijforecast.2004.10.001'),
    'tsb': ('Teunter, R. H., Syntetos, A. A., &amp; Babai, M. Z. (2011). Intermittent demand: Linking forecasting to inventory obsolescence. <em>European Journal of Operational Research, 214</em>(3), 606–615.',
        'https://doi.org/10.1016/j.ejor.2011.05.018'),
    'lightgbm': ('Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., &amp; Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. In <em>Advances in Neural Information Processing Systems 30</em>.',
        'https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html'),
    'kolassa20': ('Kolassa, S. (2020). Why the “best” point forecast depends on the error or accuracy measure. <em>International Journal of Forecasting, 36</em>(1), 208–211.',
        'https://doi.org/10.1016/j.ijforecast.2019.02.017'),
    'hk': ('Hyndman, R. J., &amp; Koehler, A. B. (2006). Another look at measures of forecast accuracy. <em>International Journal of Forecasting, 22</em>(4), 679–688.',
        'https://doi.org/10.1016/j.ijforecast.2006.03.001'),
    'sbc': ('Syntetos, A. A., Boylan, J. E., &amp; Croston, J. D. (2005). On the categorization of demand patterns. <em>Journal of the Operational Research Society, 56</em>(5), 495–503.',
        'https://doi.org/10.1057/palgrave.jors.2601841'),
    'comb': ('Wang, X., Hyndman, R. J., Li, F., &amp; Kang, Y. (2023). Forecast combinations: An over 50-year review. <em>International Journal of Forecasting, 39</em>(4), 1518–1547.',
        'https://doi.org/10.1016/j.ijforecast.2022.11.005'),
    'j7': ('Lee, Q. F. (2026). Forecasting lumpy demand: Does Croston beat a moving average?. <em>Chmltech Online Journal, 106</em>(7).',
        'https://www.chmltech.com/post/forecasting-lumpy-demand-does-croston-beat-a-moving-average'),
    'a8': ('Lee, Q. F. (2026). Keeping plant AI alive: What upkeep three models need over three years, and what it costs. <em>Chmltech Online Journal, 106</em>(48).',
        'https://www.chmltech.com/post/keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs'),
    'fildes09': ('Fildes, R., Goodwin, P., Lawrence, M., &amp; Nikolopoulos, K. (2009). Effective forecasting and judgmental adjustments: An empirical evaluation and strategies for improvement in supply-chain planning. <em>International Journal of Forecasting, 25</em>(1), 3–23.',
        'https://doi.org/10.1016/j.ijforecast.2008.11.010'),
    'fva': ('Fildes, R., Goodwin, P., &amp; De Baets, S. (2025). Forecast value added in demand planning. <em>International Journal of Forecasting, 41</em>(2), 649–669.',
        'https://doi.org/10.1016/j.ijforecast.2024.07.006'),
    'fildes22': ('Fildes, R., Ma, S., &amp; Kolassa, S. (2022). Retail forecasting: Research and practice. <em>International Journal of Forecasting, 38</em>(4), 1283–1318.',
        'https://doi.org/10.1016/j.ijforecast.2019.06.004'),
}

DOWNLOADS = [{'file': 'demand_forecast_comparison.py',
  'label': 'Scoring script',
  'note': 'score_V2.py: scores every method on the same 52 origins. The package holds the scripts that make the forecasts'},
 {'file': 'chmltech-demand-forecast-model.zip',
  'label': 'Model package',
  'note': 'All scripts (simple methods, gradient boosting, pretrained model), results and README. The M5 data are free to download from Zenodo'}]
DOWNLOADS_BOX = {'button': 'Scripts and results',
 'note': 'Free, no sign-up. Replace the M5 files with your own weekly sales to test the methods on your products.',
 'title': 'Download the forecasting comparison'}

BODY = r"""
## Introduction

A small distributor or manufacturer usually forecasts with whatever its ERP system offers: an average of the last 13 weeks, or a buyer's sense of what is coming. Two newer options are now within its reach. Machine learning models such as gradient-boosted trees learn from all products together [@trees]. Pretrained models learn from very large collections of other people's data and forecast a new series without any training [@chronos, @chronos2]. Both are sold as a step change.

The evidence is mixed. In the M5 competition, a large public test on Walmart sales, the top entries used machine learning, mostly gradient boosting. Yet only 7.5% of the teams beat the best simple benchmark, a form of exponential smoothing, and the winners' lead was large for totals and small for a single product in a single store [@m5acc]. A later study found that a family of exponential smoothing models was slightly more accurate than a gradient boosting ensemble on the same data, counting every series equally, though boosting was slightly ahead on other monthly data [@occam]. One commentator asked whether the added complexity of machine learning is worth the improvement [@kolassa22].

A small firm also differs from a competition in ways that matter. It has hundreds or a few thousand series of sales to learn from, not 30,000. It may have one or two years of history. It has nobody to tune a model. And it orders weekly, for the next few weeks, product by product, which is the level where the competition's gains were smallest.

This paper asks what a small firm would gain. It treats three stores of the M5 data as three firms with 1,000 products each and compares nine simple methods, a gradient boosting model trained only on the firm's own data, a pretrained model used as downloaded, and averages of them. It then asks how many products and how many years the machine learning model needs. The series' first paper listed demand forecasting among the uses of AI most ready for small firms [@a1]; Paper B2, in the next issue, turns the forecasts of this paper into orders and counts what the differences are worth.

## Three Firms and a Year of Weekly Forecasts

The data are daily unit sales of 3,049 products in each of ten Walmart stores from January 2011 to 2016, with prices, promotions seen as price changes, and a calendar of events [@m5bg, @m5data]. One store was taken in each of the three states: CA_1 in California, TX_2 in Texas and WI_3 in Wisconsin. Sales were added up to weeks, the rhythm at which a small firm reviews its stock. Products with less than about a year of sales before the test's first forecast were left out, and 1,000 of the remaining 2,600 or so were drawn at random in each store. Some were drawn in more than one store, so the 3,000 series are {UNIQ} different products.

The result looks like a small wholesaler's range. Just over half the products sell in at least three weeks out of four. The rest are intermittent or lumpy sellers in the terms of Section 4; those products are {ILN} of the range and {IL} of units. The average product sells about ten units a week. A study of the M5 data found them similar to those of two other retailers [@theorep], but they are still supermarket sales, not a manufacturer's order book, and Section 6 returns to this.

Forecasts were made at the end of each of 52 weeks in a row, for each of the following 13 weeks, using only what was known by then: past sales, the last known prices and the calendar of events. That gives 156,000 forecasts for each method. The main measure is the total of the next four weeks, about what a firm needs for a short order cycle. Figure 1 shows the pattern.

FIG s1-rolling-test || How the test runs. Every week a new forecast is made from what is known by then, and scored on the weeks that follow. Not to scale. || Diagram with four horizontal bars for forecasts 1, 2, 3 and 52. Each has a long blue part for the known past, a mark at the end of the week when the forecast is made, a dark orange part for the next four weeks, which are the main score, and a pale part up to week 13. Each bar ends a little later than the one before. ||


## The Methods

TABLE The methods compared. || Simple methods use only the product's own sales, except the seasonal version, which borrows a pattern from its department. All settings were fixed before the scored year.
| Method | How it works | What it needs |
| Last week | Next weeks equal the last one | Nothing |
| Same week last year | Next weeks equal the same weeks a year before | One year |
| 4-week and 13-week averages | Mean of the last 4 or 13 weeks, the common ERP default | A spreadsheet |
| Exponential smoothing | A weighted average that favours recent weeks; the weight is chosen for each product from its own past errors one week ahead [@gardner] | A spreadsheet |
| Slow smoothing | The same with a fixed small weight, 0.1, so that it follows recent weeks slowly | A spreadsheet |
| Smoothing + season | The same, adjusted by the seasonal pattern of the product's department over up to three past years | Two years or more |
| Croston (SBA) and TSB | Methods made for products that sell only in some weeks, with weights chosen as for smoothing [@sba, @tsb] | A spreadsheet |
| Gradient boosting | One LightGBM model per firm [@lightgbm], trained on all its products: recent sales, averages, the same weeks last year, price, events and department | A data analyst, clean history, refitting every 13 weeks |
| Pretrained | Chronos-2, a 120-million-parameter model, given up to three years of each product's sales and nothing else [@chronos2] | A download and a short script; no training |
| Averages | Plain averages of smoothing and the last two, in every combination | The above |

Table 1 lists the methods, and Figure 2 shows what the three main kinds learn from. The first seven rows can be run in a spreadsheet, and most ERP systems offer at least one of them.

FIG s2-what-each-learns-from || What the three main methods learn from. The lines are invented. || Diagram in three columns. Exponential smoothing takes one product's own sales, forms a weighted average and gives a forecast of that product. Gradient boosting takes the sales of all the firm's products with prices, events and last year, trains one model on them and forecasts every product. The pretrained model has learned from other people's data and is downloaded; it takes one product's own sales and forecasts that product. Arrows lead from all three to their plain average, which had the lowest error for the next four weeks. ||


**The gradient boosting model** predicts each of the 13 weeks ahead directly. Its loss is the Tweedie loss that several leading M5 entries used [@m5acc], which suits sales with many zeros. Four settings were tried on the 26 weeks before the scored year, in one store; the best was used everywhere, also for the smaller ranges of Section 5.5. A specialist could do better with weeks of work, and a firm without one could do worse.

**The pretrained model** was used as published. A model of this kind can look good because it saw the test data in training. That was checked: M5 is not among the training data listed for Chronos-2, whose authors use it as a test set [@chronos2].

**Mean, not median.** Weekly sales of one product are skewed: many small weeks and a few large ones. The median of such a distribution lies below its mean (Figure 3), and a forecast that minimizes the average miss will aim at the median and run low on purpose [@kolassa20]. Pretrained models report the median by default. Orders need the mean, so the mean was computed here from 13 of the model's 21 quantiles, from 1% to 99%. Section 5.4 shows what happens otherwise. For products first sold within the past three years the model was given zeros for the weeks before; leaving them out {TRIM}.

FIG s3-mean-and-median || Why the median runs low. Weekly sales of an invented product that sells nine units a week on average. || Bar chart of the share of weeks by units sold, from 0 to 30. Most weeks lie between 0 and 10, with a long tail of large weeks to the right. The median is 7 and the mean 9; a few large weeks pull the mean up. ||


## Scoring

Error is the sum of absolute misses as a share of units sold, over products i and forecast weeks t:

TEX \text{error} = \frac{\sum_{i,t} \left| y_{i,t} - f_{i,t} \right|}{\sum_{i,t} y_{i,t}}

where y is the total sold in the next four weeks and f its forecast. Eq. (1) weights products by their sales, never divides by zero and can be read directly: an error of 30% means that forecasts missed by 30 units for every 100 sold. Percentage errors product by product fail when a product sells nothing [@hk].

Bias is the same sum without the absolute value:

TEX \text{bias} = \frac{\sum_{i,t} \left( f_{i,t} - y_{i,t} \right)}{\sum_{i,t} y_{i,t}}

A negative value in Eq. (2) means the method forecasts too little, which empties shelves; a positive one means it fills them with surplus. To show how firm a difference is, the products and blocks of 13 weeks in a row were redrawn 2,000 times with replacement, and the middle 95% of the resulting differences is given. A product drawn in two stores was kept or dropped as one, and the blocks allow for weeks that share the same shocks. The range does not cover a different year or other kinds of stores.

Products are also grouped by their demand pattern, using the usual cut-offs for how often they sell and how much the amounts vary [@sbc]: smooth, erratic, intermittent and lumpy.

## Results

### 5.1 Neither newer method clearly beats smoothing; an average does

TABLE Error and bias of each method over 52 weeks and 3,000 products. || 4 and 13 weeks: error of the total of the next 4 and 13 weeks, Eq. (1). Bias: of the 4-week total, Eq. (2). Change: in the 4-week error against exponential smoothing, with the middle 95% over redrawn products and weeks. Average with: the average of smoothing and that method. Average of the two newer: gradient boosting and the pretrained model, without smoothing. Better: share of products forecast better than by exponential smoothing over the year.
| Method | 4 weeks | 13 weeks | Bias | Change | Middle 95% | Better |
{T2}

FIG fig1-error-and-bias || Error and bias of the four-week total for each method, 52 weeks and 3,000 products. || Left, horizontal bars of error: same week last year 51.9%, last week 38.8%, Croston 36.6%, 13-week average 34.6%, slow smoothing 32.9%, 4-week average 32.2%, smoothing with season 31.6%, exponential smoothing 30.1%, TSB and Chronos-2 30.0%, gradient boosting 29.7%, average of three 28.6%. Right, dots of bias: most methods lie within about 3% of zero; Croston is at minus 8% and gradient boosting at minus 4%. ||

The largest step costs nothing. Moving from the 13-week average to exponential smoothing cut the error from {E_ma13} to {E_ses}, a fall of {D_ma} (Table 2, Figure 4). A spreadsheet can do it. A firm that uses a 4-week average has less to gain, {D_ma4}. TSB with weights chosen in the same way did about as well as smoothing.

Neither newer method improved on that by much. Gradient boosting had an error of {E_lgb} and the pretrained model {E_c2}. The differences from smoothing are about one percent or less, and their ranges include zero. Gradient boosting forecast {B_lgb} of the products better than smoothing did, the pretrained model {B_c2}.

Averages did better than any single method. Smoothing averaged with the pretrained model reached {E_two}, {G_two} below smoothing; adding gradient boosting reached {E_combo}, {G_combo} below. The average of three beat smoothing in {W_combo} of the 52 weeks and in all three stores, though weeks that follow each other share most of their data. Averages were not singled out after the fact: every combination is in Table 2, and on the 22 forecasts made before the scored year the average of all three was already the best for four weeks ({PR3}, against {PRs} for smoothing and {PRn} for the two newer methods together). The methods make different mistakes, and averaging cancels part of them, a result found again and again for fifty years [@m5acc, @comb]. Averaging two simple methods did not do this: smoothing and slow smoothing together scored {E_simple2}. The gain is real but modest: about {PT} units fewer missed for every 100 sold.

The three stores did not agree on the newer methods. In the California and Texas stores both came out 1% to 2.5% better than smoothing. In the Wisconsin store both were worse, gradient boosting {WIb} and the pretrained model {WIc} against {WIs} for smoothing. A firm cannot know beforehand which kind of store it is. The averages won in all three, which is a further argument for them: an average gives up a little of the best case and avoids the worst.

Two simple ideas did badly. Last year's same week is a poor guide to a single product, because one product's week is mostly noise. And borrowing the department's seasonal pattern made smoothing slightly worse: a pattern borrowed in this simple way added more error than it removed.

### 5.2 The pattern of demand sets the error, not the method

FIG fig2-by-demand-pattern || Error of the four-week total by demand pattern for five methods. || Grouped bars for smooth, erratic, intermittent and lumpy products. For smooth products errors run from 25% for the average of three to 30% for the 13-week average; for erratic 37% to 45%; for intermittent 38% to 49%; for lumpy 44% to 53%. Within each pattern the average of three is lowest and the 13-week average highest. ||

The same method had an error of {SM} on smooth products and {LU} on lumpy ones (Figure 5). No method closed that gap. The order of the methods hardly changed from one pattern to the next: the 13-week average last, the average of three first, and smoothing, boosting and the pretrained model close together. On intermittent products the pretrained model was worse than smoothing, {INc} against {INs}, and on lumpy ones a little worse, {LUc} against {LU1}.

Croston's method, made for products that sell in some weeks only, was worse here than smoothing even on those products, and it ran low. Issue 7 of this journal found it needs less stock than a moving average when demand is stable [@j7]; here a tuned Croston had to follow changing demand with large weights. The low forecasts come from the correction built into this version, which cuts more the larger the weight. Without it the bias turned from {CRb} to {CPb}, but the error stayed at {CPe}. TSB, a later method for the same purpose, had no such trouble.

**How low can the error go?** Part of the error is chance. Suppose a product sells ten units a week on average and the firm knows this exactly. Sales will still be 7 one week and 13 the next. If the sales of every product varied only as much as independent customers arriving at random would cause, a perfect knowledge of each average would still leave an error of about {FLOOR} on the four-week total. Real demand is more restless than that, so the true floor is higher. The best method here reached {E_combo}. The room for any forecasting method, however clever, is the part between the two, and nobody knows how much of it can be won.

This helps to read claims. A vendor who promises to halve the error on single products over a few weeks is promising, for a range like this one, about 15%, not far above what chance alone leaves in the best imaginable case. Nothing in this test, or in the competition behind it, came near that. The promise may hold for the total of a store or of a product group, where chance averages out. It needs proof on the firm's own data.

### 5.3 Further ahead, machine learning pulls away

For the total of 13 weeks, about the horizon for imported goods, gradient boosting had an error of {E13_lgb} against {E13_ses} for smoothing, a fall of {D13} (range {R13}). The pretrained model reached {E13_c2}.

Part of that lead comes from a weak rival. Smoothing hardly beat the plain 13-week average at this range ({E13_ma13}). Its weights were chosen for the week ahead, and a level that reacts quickly to last month is a poor guide to the next quarter. Slow smoothing did better, {E13_ses10}, and the average of the two smoothings reached {E13_simple2}, as good as the pretrained model. Against that average, gradient boosting was ahead by {D13s}, with a range from {R13s}: a lead, but not a sure one. The best result at this range was the average of the two newer methods, {E13_new}. With all three it was {E13_combo}. So the advice to replace the moving average by smoothing holds for short horizons. For long ones the smoothing has to be slow.

What is left of the lead comes mostly from knowing the season. The model was trained again without last year's sales, the week of the year or any holiday and event. Over 13 weeks its error rose to {E13_nc}, barely ahead of the average of the two smoothings. Over four weeks it rose to {E4_nc}, and smoothing was better. A firm whose sales have little season should expect less from it.

### 5.4 Check the bias before trusting the error

Gradient boosting ran low by {BI_lgb} over four weeks and {BI13_lgb} over 13. A likely cause is a trend that ended. Sales of these products fell by {GB} in the year before the test and held steady in the test year. The model had probably learned that sales drift down. It ran lowest in the Wisconsin store, whose sales grew by {GW}. Refitting every quarter did not cure this. A bias of this size does not show in the error at all, and a buyer who follows the forecast would be a little short of everything.

The pretrained model shows the trap more plainly. Used with its default output, the median, it had almost the same four-week error ({E_c2med}, against {E_c2} for the mean) but a bias of {BI_c2med} instead of {BI_c2}. A buyer who looked only at the error would see no difference, and would order {BIA} too little on average.

### 5.5 How much data the machine learning model needs

A small firm may have far fewer than 1,000 products. The gradient boosting model was therefore trained again on smaller ranges, drawn at random, and scored against smoothing on the same products (Figure 6, left).

With 50 products the trained model was typically {M50} worse than smoothing, and with 100 it was {M100} worse; it won in 4 of 42 trials of these two sizes. At 300 products the two were level, with six wins and six losses. With 1,000 products and more it had a small lead in the middle one of the three stores, and in the Wisconsin store it had none even with the full range. The results at 50 products also swing widely, from 2% better to 55% worse, so a trial on a small range says little about what the model can do. Lighter settings, tried afterwards, helped a little: {L50} worse with 50 products and {L100} with 100, with {LW} wins in the 42 trials.

A likely reason is that such a model learns from products together. Each one adds examples of what follows a slow month or a price cut. With few products there is not enough to learn from, and the model finds patterns in noise. Exponential smoothing treats every product alone and does not have this problem.

**One year of history is not enough either.** When everything older than 52 weeks was removed from the data, for both methods, the trained model with 1,000 products was worse than smoothing in all three, by {Y1lo} to {Y1hi} (Figure 6, right). With two years it was slightly better in two stores and worse in the third, about as with four.

The pretrained model learned from other series before it met the firm. It looks at one product at a time, so its accuracy does not depend on how many products the firm has. For a firm with fewer than a few hundred products, or with a single year of records, it is the one of the two to try first, though it was not tested here on shortened histories.

FIG fig3-how-much-data || Error of gradient boosting against exponential smoothing on the same products, by number of products and by years of history. Each dot is one trial, scored on 13 forecasts, with the model refitted every 16 weeks. || Left, dots for ranges of 50, 100, 300, 1,000 and about 2,600 products, with the error change against smoothing on the vertical axis. At 50 products the dots spread from minus 2% to plus 55% with a median near plus 9%; at 100 the median is near plus 6%; at 300 near plus 1%; at 1,000 and 2,600 just below zero. Right, three stores each with one, two and about four years of history: medians near plus 5%, minus 1% and minus 1%, with one store clearly above zero in each case. ||

## Discussion

### 6.1 What a small firm should do

CALLOUT First replace a long moving average with exponential smoothing: for the next few weeks that removed more error than any AI method added to it. For a quarter ahead, use a slow smoothing. Then, if a forecast matters enough, average it with a pretrained model. A trained machine learning model of one's own comes third, and mainly for long horizons.

**The pretrained model changes the effort more than the accuracy.** It needed no training, no choice of settings and no history beyond the product's own. On two ordinary processor cores it forecast 1,000 products in 12 to 24 seconds, on the firm's own computer, so no sales data left the building. That makes it a realistic second opinion for a firm with no analyst. The script that ran it here is about 20 lines long and is included in the download. As a replacement for smoothing it offered nothing here; as a partner it did.

**A trained model has to earn its upkeep.** It needs several hundred products, clean price and calendar data, refitting, and somebody who notices when it goes wrong; the previous paper of this series put numbers on that upkeep [@a8]. For a four-week horizon the gain in this test would rarely pay for it. For long horizons it might.

### 6.2 Where the judgement of people fits

None of the methods knows that a customer has won a contract or that a competitor has closed. A study of more than 60,000 forecasts in four companies found that larger adjustments by planners tended to help, that small ones often did harm, and that upward adjustments helped less often than downward ones [@fildes09]. A larger review of six such studies confirmed that upward changes are the likelier to do harm [@fva]. A practical rule follows: let the method make the thousand routine forecasts, and spend people's time on the few products where they know something it cannot.

### 6.3 Limitations

- **Supermarket sales.** The products are food, household and hobby goods sold to consumers. Business customers order less often and in larger lots. Error levels will differ; the ranking of methods may too.
- **Sales, not demand.** When a shelf was empty the data show low sales, and no method can tell the two apart [@fildes22].
- **One year, one country, three stores.** The scored weeks run over one year. The ranges in Table 2 do not cover another year with different shocks, and three stores are too few to say how much stores differ.
- **One model of each kind.** Other pretrained models exist and new ones appear often. The gradient boosting model was tuned lightly on purpose. Chronos-2 can also take prices and calendars as inputs, which was not tried. It is the average of the methods, not the order among them, that this test supports best.
- **Weekly totals.** Daily or monthly forecasts may rank the methods differently.
- **No new products.** Every product had at least a year of sales. A product launched last month has no history for any of these methods to use, and needs judgement or the sales of a similar item.

### 6.4 A practical sequence

- Export two or more years of weekly sales by product, and mark weeks when the product was out of stock.
- Hold back the last six months. Forecast them week by week with the method in use now, with exponential smoothing and with slow smoothing.
- Compare error and bias, for the horizon at which the firm orders. Keep the better method.
- Run a pretrained model on the same weeks, take its mean, and average it with smoothing. Adopt it only if it wins on the firm's own data.
- Consider a trained model if the firm has many hundreds of products, orders a quarter ahead, has prices and promotions on file, and has someone to look after it.
- Give planners a short list of products to review each week, not the whole range.

## Conclusions

On 3,000 products from three stores, forecast weekly for a year:

- Replacing a 13-week average with exponential smoothing cut the four-week error by {D_ma}.
- Gradient boosting and a pretrained model, used alone, were within about one percent of smoothing for four weeks ahead.
- Averaging smoothing with the pretrained model cut the error by a further {G_two}, and adding gradient boosting made it {G_combo}.
- Over 13 weeks gradient boosting was {D13} better than the usual smoothing and {D13s} better than an average of a fast and a slow one, the second with a wide range. Its average with the pretrained model did best.
- The trained model needed several hundred products and at least two years of history. With 100 products it was {M100} worse than smoothing, and with one year of history {Y1lo} to {Y1hi} worse.

Whether a few percent of accuracy matters depends on what the forecast is used for. The next paper puts these forecasts to work on orders and stock.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Three of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_p = lambda x, d=1: f"{100 * x:.{d}f}%".replace("-", "−")
_A = _R["all"]; _CL = _R["class"]; _g = lambda a, b, k="wape4": (_A[b][k] - _A[a][k]) / _A[b][k]
_NM = dict(snaive="Same week last year", naive="Last week", sba="Croston (SBA)", ma13="13-week average", ses10="Slow smoothing", ma4="4-week average", sess="Smoothing + season", ses="Exponential smoothing", tsb="TSB", c2="Chronos-2 (pretrained)", lgb="Gradient boosting", two="Average with pretrained", twol="Average with boosting", new2="Average of the two newer", combo="Average of all three")
_rg = lambda k: _Q["ranges"][k + "|ses|4"]; _mi = lambda x: x.replace("-", "−")
_ci = lambda k: "– | –" if k == "ses" else _mi(f"{100 * _rg(k)[0]:+.1f}% | {100 * _rg(k)[1]:.1f} to {100 * _rg(k)[2]:.1f}")
_T2 = "\n".join(f"| {n} | {_p(_A[k]['wape4'])} | {_p(_A[k]['wape13'])} | {_p(_A[k]['bias'])} | {_ci(k)} | {'–' if k == 'ses' else _p(_A[k]['beats_ses'], 0)} |" for k, n in _NM.items() if k != "new2" or not _A.setdefault(k, dict(wape4=_Q["test"][k]["e4"], wape13=_Q["test"][k]["e13"], bias=_Q["test"][k]["b4"], beats_ses=_Q["new2_beats"])) is None)
_rel = lambda r: r["lgb"] / r["ses"] - 1
_by = lambda n, y=9: [_rel(r) for r in _C if r["years"] == y and (r["n"] == n or (n == 0 and r["n"] > 2000))]
_md = lambda n, y=9: (lambda v: _p(abs(v), 0) if abs(v) >= .02 else _p(abs(v)))(float(np.median(_by(n, y))))
_y1 = sorted(_by(1000, 1)); _li = lambda n: [_rel(r) for r in _C3["light"] if r["n"] == n]; _r13 = lambda k: _Q["ranges"][k]
_pr = lambda v: f"{abs(100 * v[2]):.0f}% to {abs(100 * v[1]):.0f}%"
_sub = dict(T2=_T2, UNIQ=f"{_Q['products']:,}", PR3=_p(_Q["pre"]["combo"]), PRs=_p(_Q["pre"]["ses"]), PRn=_p(_Q["pre"]["new2"]), INc=_p(_CL["Intermittent"]["c2"], 0), INs=_p(_CL["Intermittent"]["ses"], 0), LUc=_p(_CL["Lumpy"]["c2"], 0), LU1=_p(_CL["Lumpy"]["ses"], 0),
    CRb=_p(_A["sba"]["bias"], 0), CPb="+" + _p(_Q["croston_plain"]["b4"], 0), CPe=_p(_Q["croston_plain"]["e4"], 0), R13=_pr(_r13("lgb|ses|13")), R13s=_pr(_r13("lgb|simple2|13")), E13_new=_p(_Q["test"]["new2"]["e13"]), E13_combo=_p(_A["combo"]["wape13"]), GB=_p(abs(_Q["drift"]["growth_before"]), 0), GW=_p(_Q["store_growth"]["WI_3"], 0),
    Y1lo=_p(_y1[0], 0), Y1hi=_p(_y1[-1], 0), L50=_p(float(np.median(_li(50))), 0), L100=_p(float(np.median(_li(100))), 0), LW=sum(x < 0 for x in _li(50) + _li(100)), TRIM="made no difference", IL=_p(_CL["Intermittent"]["sales"] + _CL["Lumpy"]["sales"], 0), E_ma13=_p(_A["ma13"]["wape4"]), E_ses=_p(_A["ses"]["wape4"]), E_lgb=_p(_A["lgb"]["wape4"]), E_c2=_p(_A["c2"]["wape4"]), E_two=_p(_A["two"]["wape4"]), E_combo=_p(_A["combo"]["wape4"]), E_c2med=_p(_A["c2med"]["wape4"]),
    D_ma=_p(_g("ses", "ma13"), 0), G_two=_p(_g("two", "ses"), 0), G_combo=_p(_g("combo", "ses"), 0), B_lgb=_p(_A["lgb"]["beats_ses"], 0), B_c2=_p(_A["c2"]["beats_ses"], 0), PT=f"{100 * (_A['ses']['wape4'] - _A['combo']['wape4']):.1f}", SM=_p(_CL["Smooth"]["ses"], 0), LU=_p(_CL["Lumpy"]["ses"], 0),
    E13_lgb=_p(_A["lgb"]["wape13"]), E13_ses=_p(_A["ses"]["wape13"]), E13_c2=_p(_A["c2"]["wape13"]), D13=_p(_g("lgb", "ses", "wape13"), 0), BI_lgb=_p(abs(_A["lgb"]["bias"]), 0), BI13_lgb=_p(abs(_A["lgb"]["bias13"]), 0), BI_c2med=_p(_A["c2med"]["bias"], 0), BI_c2=_p(_A["c2"]["bias"], 0), BIA=_p(abs(_A["c2med"]["bias"]), 0),
    M50=_md(50), M100=_md(100), M300=_md(300), M1000=_md(1000), MALL=_md(0), D_ma4=_p(_g("ses", "ma4"), 0), W_combo=int((np.array(_R["origin"]["combo"]) < np.array(_R["origin"]["ses"])).sum()), E_simple2=_p(_A["simple2"]["wape4"]), E13_ma13=_p(_A["ma13"]["wape13"]), E13_ses10=_p(_A["ses10"]["wape13"]), E13_simple2=_p(_A["simple2"]["wape13"]), D13s=_p(_g("lgb", "simple2", "wape13"), 0), ILN=_p((_CL["Intermittent"]["n"] + _CL["Lumpy"]["n"]) / 3000, 0), FLOOR=_p(_R["floor"], 0), WIb=_p(_R["store"]["WI_3"]["lgb"]), WIc=_p(_R["store"]["WI_3"]["c2"]), WIs=_p(_R["store"]["WI_3"]["ses"]), Y1=_md(1000, 1), Y2=_md(1000, 2), AB=_p((_AB["ses|13"] - _AB["nocal|13"]) / (_AB["ses|13"] - _AB["lgb|13"]), 0), E13_nc=_p(_AB["nocal|13"]), E4_nc=_p(_AB["nocal|4"]))

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "Small firms are offered two new ways to forecast demand: machine learning models trained on their own data, and pretrained models that need no training. "
    "This paper tests what either adds to methods a spreadsheet can run. Three stores of the public M5 sales data stand in for three firms with 1,000 products each. "
    "Every method forecast the next 13 weeks at the end of each of 52 weeks. "
    f"The largest gain was free: replacing a 13-week average with exponential smoothing cut the error of the four-week total by {_sub['D_ma']}. Used alone, gradient boosting and "
    f"the pretrained model Chronos-2 were within about one percent of smoothing. Averaging smoothing with the pretrained model cut the error by a further {_sub['G_two']}, and adding gradient boosting made it {_sub['G_combo']}. "
    f"For the total of 13 weeks, gradient boosting cut the error by {_sub['D13']}, but only by {_sub['D13s']} against a mix of fast and slow smoothing. Trained on 100 products instead of 1,000, gradient boosting was {_sub['M100']} worse than smoothing, and with a single year of history {_sub['Y1lo']} to {_sub['Y1hi']} worse. "
    "Error alone can mislead: the pretrained model's default output, the median, had the same error as its mean but ran low by "
    f"{_sub['BIA']}. For a small firm, exponential smoothing comes first, a pretrained model as a second opinion comes next, and a trained model comes last, mainly for long horizons.")
