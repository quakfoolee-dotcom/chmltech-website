"""Chmltech Online Journal, Vol. 106, Issue 47: Cutting the Demand Charge at a Small Plant
(Draft V2, Dec 22 2026). Paper A7 of the series "AI for smart manufacturing" (energy management; paper A6, hybrid digital
twins, is the published Issue 23).

A year of 15-minute electricity data from a small steel plant (UCI dataset 851, CC BY 4.0), priced on BC Hydro's Large
General Service rate: day-ahead load forecasts (same day last week, weekday profile, gradient boosting, 90th-percentile
gradient boosting), battery dispatch rules (fixed threshold, forecast threshold, hourly re-planning, perfect foresight) at
eight battery sizes, battery economics, and power factor correction.
Model: models/peakshave/ (peakshave_V2.py, results_V2.json); figures: figure-scripts/peakshave_figs.py (V2).

Changelog
  V1 (Dec 21 2026): first draft.
  V2 (Dec 22 2026): after the red team and the reference check (model V2).
    - BC Hydro rates in force from 1 Apr 2026 ($13.83/kW, 6.79 cents/kWh, 29.99 cents/day), cited to the Electric Tariff;
      eligibility stated as 150 kW or 550,000 kWh a year; surcharge described as discretionary.
    - Power factor computed as the tariff defines it (monthly totals of kWh and lagging kVArh); surcharge $2,500 a year,
      not $5,500; per-interval and net-reactive conventions given as a sensitivity; leading kVArh reported; capacitor bank
      advice made conditional, with an automatically switched bank.
    - Safety-margin bug fixed (margin was added after the running-peak floor); margin now has mixed effects.
    - No-forecast running-peak rule added (matches the forecasts up to 150 kWh); the V1 fixed threshold kept as a
      reference; four-week maximum forecast added; month-level bootstrap intervals; rankings above 100 kWh called noise.
    - Bill and power factor over the actual 12 months; battery savings annualized from ten months, stated as such.
    - Break-even demand charge and installed cost given; battery costs stated in CAD and compared with NREL ATB 2024.
    - Neubauer and Simpson described correctly (perfect forecasts assumed); McLaren entry corrected; Eq. (1) illustration
      corrected (about 200 hours, not a working week); Figure 1 alt text corrected; renumbered paper A7.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_RJ = json.load(open(os.path.join(_H, "models", "peakshave", "results_V2.json"), encoding="utf-8"))
_R = _RJ["results"]

SLUG = "cutting-the-demand-charge-at-a-small-plant-load-forecasts-battery-peak-shaving-and-power-factor-correction-compared"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=47,
    title='Cutting the Demand Charge at a Small Plant: Load Forecasts, Battery Peak Shaving and Power Factor Correction Compared',
    short_title='Cutting the Demand Charge at a Small Plant',
    meta='A year of 15-minute data from a small steel plant: what a battery saves on the demand charge, whether a load forecast helps, and what the power factor costs.',
    keywords=['peak shaving', 'demand charge', 'battery energy storage', 'load forecasting', 'gradient boosting',
              'power factor correction', 'energy management', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal, 106</em>(41).',
           'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'uci': ('V E, S., Shin, C., &amp; Cho, Y. (2021). <em>Steel industry energy consumption</em> [Dataset]. UCI Machine Learning Repository.',
            'https://doi.org/10.24432/C52G8C'),
    've': ('V E, S., Shin, C., &amp; Cho, Y. (2021). Efficient energy consumption prediction model for a data analytic-enabled industry building in a smart city. <em>Building Research &amp; Information, 49</em>(1), 127–143.',
           'https://doi.org/10.1080/09613218.2020.1809983'),
    'bchrates': ('BC Hydro. (2026). <em>Electric tariff: Rate Schedules 1600, 1601, 1610, 1611 – Large General Service (150 kW and over)</em> (Revision 16, effective April 1, 2026; BCUC Order G-76-25).',
                 'https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf'),
    'bchpf': ('BC Hydro. (2026). <em>Power factor and your bill</em>. Retrieved December 21, 2026.',
              'https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/power-factor.html'),
    'neubauer': ('Neubauer, J., &amp; Simpson, M. (2015). <em>Deployment of behind-the-meter energy storage for demand charge reduction</em> (NREL/TP-5400-63162). National Renewable Energy Laboratory.',
                 'https://doi.org/10.2172/1168774'),
    'mclaren': ('McLaren, J., Gagnon, P., Anderson, K., Elgqvist, E., Fu, R., &amp; Remo, T. (2016). <em>Battery energy storage market: Commercial scale, lithium-ion projects in the U.S.</em> [Presentation slides] (NREL/PR-6A20-67235). National Renewable Energy Laboratory.',
                'https://www.osti.gov/biblio/1337480'),
    'oudalov': ('Oudalov, A., Cherkaoui, R., &amp; Beguin, A. (2007). Sizing and optimal operation of battery energy storage system for peak shaving application. In <em>2007 IEEE Lausanne Power Tech</em> (pp. 621–625). IEEE.',
                'https://doi.org/10.1109/PCT.2007.4538388'),
    'uddin': ('Uddin, M., Romlie, M. F., Abdullah, M. F., Abd Halim, S., Abu Bakar, A. H., &amp; Chia Kwang, T. (2018). A review on peak load shaving strategies. <em>Renewable and Sustainable Energy Reviews, 82</em>, 3323–3332.',
              'https://doi.org/10.1016/j.rser.2017.10.056'),
    'hong': ('Hong, T., &amp; Fan, S. (2016). Probabilistic electric load forecasting: A tutorial review. <em>International Journal of Forecasting, 32</em>(3), 914–938.',
             'https://doi.org/10.1016/j.ijforecast.2015.11.011'),
    'hyndman': ('Hyndman, R. J., &amp; Athanasopoulos, G. (2021). <em>Forecasting: Principles and practice</em> (3rd ed.). OTexts.',
                'https://otexts.com/fpp3/'),
    'friedman': ('Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. <em>Annals of Statistics, 29</em>(5), 1189–1232.',
                 'https://doi.org/10.1214/aos/1013203451'),
    'koenker': ('Koenker, R., &amp; Bassett, G. (1978). Regression quantiles. <em>Econometrica, 46</em>(1), 33–50.',
                'https://doi.org/10.2307/1913643'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
                  'https://jmlr.org/papers/v12/pedregosa11a.html'),
    'nrelatb': ('National Renewable Energy Laboratory. (2024). <em>Commercial battery storage</em>. Annual Technology Baseline 2024.',
                'https://atb.nrel.gov/electricity/2024/commercial_battery_storage'),
    'camacho': ('Camacho, E. F., &amp; Bordons, C. (2007). <em>Model predictive control</em> (2nd ed.). Springer.',
                'https://doi.org/10.1007/978-0-85729-398-5'),
}

DOWNLOADS = [
    dict(file='peak_shaving_comparison.py', label='Peak shaving model', note='peakshave_V2.py: forecasts, battery dispatch, bills and power factor check on the plant\'s 15-minute data (Python 3 with numpy, pandas, scikit-learn; numba optional)'),
    dict(file='chmltech-peak-shaving-model.zip', label='Model package', note='Model, data (CC BY 4.0), results and README'),
]
DOWNLOADS_BOX = dict(title="Download the peak shaving model", button="Model, data and results",
                     note="Free, no sign-up. Replace the data with your own interval meter export and the tariff with your own.")

BODY = r"""
## Introduction

A small plant on a commercial electricity rate pays twice for electricity: once for the energy it uses and once for the highest demand it reaches in the month. The demand charge is set by a single 15-minute interval. A furnace, a compressor and a crane starting together for a quarter of an hour can set the charge for the whole month, and a plant that runs its large loads in short bursts pays more for its peaks than for much of its energy.

There are three ways to lower that charge. The plant can change when its large loads run, so that they overlap less. It can install a battery that supplies part of the load during the peaks and recharges in between, which is called peak shaving [@oudalov, @uddin]. Or it can look for charges on the bill that are not about peaks at all. The battery is where AI usually enters the conversation: the battery must decide each day how low it can hold the demand, and that decision seems to call for a forecast of the next day's load [@hong]. A study of 98 commercial facilities by the U.S. National Renewable Energy Laboratory assumed perfect 48-hour load forecasts and warned that the savings could be highly sensitive to forecast errors, which it did not test; it also found that a controller looking only 24 hours ahead sometimes discharged too early and was left short for a later peak [@neubauer].

The first paper of this series ranked energy management among the projects a small process firm can start soonest, because it needs only a meter and a tariff [@a1]. This paper asks the questions a plant manager would ask before buying a battery. How much of the demand charge can a battery remove? How good does the load forecast that steers it need to be, and does machine learning help? Does it pay, and what else on the bill is worth fixing? It answers them on a year of real 15-minute electricity data from a small steel plant, priced on a Canadian commercial rate.

## The Plant and Its Bill

The data are a public record of the electricity used by a small steel plant in Gwangyang, South Korea, which makes coils, steel plates and iron plates, for every 15 minutes of 2018, with the lagging and leading reactive energy drawn in each interval [@uci, @ve]. The plant used {YEARMWH} MWh in the year, an average demand of {YEARKW} kW, and its monthly peak demand ranged from {PEAKMIN} to {PEAKMAX} kW. Its load is almost nothing at night, a working day from about 8:00 to 21:00 with a break at noon, light weekends, and sharp short peaks when several large machines run together. The daily peak averaged {MEANDAILYPEAK} kW, three times the average demand.

To put the plant in a Canadian setting, its load was priced on BC Hydro's Large General Service rate, which applies to business customers whose billing demand reaches 150 kW or who use more than 550,000 kWh in a year; the plant meets both tests [@bchrates]. The rate in effect since April 1, 2026 has a demand charge of ${DEMRATE} per kW of the highest demand in each billing month, measured over 15-minute intervals, an energy charge of {ENRATE}¢ per kWh and a small daily basic charge. When the average power factor in a billing period falls below 90%, BC Hydro can also increase all the other charges on the bill by a percentage that grows as the power factor falls, from 2% just below 90% to 9% between 80% and 85% [@bchpf]. The tariff computes that power factor from the month's total kWh and lagging kVArh. The monthly bill is

TEX \text{bill} = \left(c_D \max_{t} P_t + c_E \sum_t P_t\,\Delta t + c_B\,d\right)\left(1 + s(\text{PF})\right)

where P<sub>t</sub> is the demand in interval t, Δt a quarter of an hour, c<sub>D</sub>, c<sub>E</sub> and c<sub>B</sub> the demand, energy and daily basic charges, d the days in the month and s(PF) the surcharge for the month's power factor. Eq. (1) is why the peaks matter: a single interval of {PEAKMAX} kW costs as much in a month as running {PEAKMAX} kW for about {DEMHOURS} hours, more than a month of 40-hour working weeks, would cost in energy.

TABLE The plant's electricity bill for 2018 on BC Hydro's Large General Service rate. || All twelve months. The demand charge is set by one 15-minute interval per month; the power factor is computed as the tariff defines it.
{T1}

The demand charge was {DEMSHARE} of the bill before the surcharge, and the power factor was below 90% in {PFMONTHS} of the twelve months, adding ${PFSUR} in the year (Table 1).

## Methods

### 3.1 Load forecasts

Each forecast is made at midnight for the 96 intervals of the next day, using only the data up to midnight, and each was tested on every day from March to December [@hyndman]:

- **Same day last week.** The load in each interval seven days earlier.
- **Weekday profile.** The average of the same weekday over the previous four weeks, with public holidays treated as Sundays.
- **Four-week maximum.** The highest load in each interval on the same weekday over the previous four weeks.
- **Gradient boosting.** Gradient-boosted decision trees [@friedman], fitted with scikit-learn [@pedregosa] on the interval of the day, the weekday, a holiday flag, the month, the weekday profile, the load in the same interval one and seven days earlier, and the previous day's average and peak; retrained every Monday on all earlier days.
- **Gradient boosting, 90th percentile.** The same model trained to predict the 90th percentile of the load instead of its mean, using the quantile loss [@koenker], so that it errs towards higher loads.

### 3.2 Battery dispatch

The battery supplies the load when the demand would exceed a threshold and recharges below it, never raising the demand above the threshold (Figure 1). Its usable energy E ranges from 25 to 400 kWh; its power is E kW, so it can deliver its full energy in an hour; and 10% of the energy put in is lost on the round trip. In each interval,

TEX P^{\text{grid}}_t = \begin{cases} P_t - \min\left(P_{\max},\, P_t - T,\, \text{stored energy}/\Delta t\right) & P_t > T \\ P_t + \min\left(P_{\max},\, T - P_t,\, \text{room}/\Delta t\right) & P_t \le T \end{cases}

where T is the threshold and P<sub>max</sub> the battery's power. Once the month's peak has risen above the threshold, Eq. (2) uses that peak as the threshold, since holding the demand below a peak already set saves nothing. The rules differ only in how they choose the threshold:

- **No forecast.** Each month starts at half of last month's peak, and the threshold then rises with the month's running peak.
- **Last month's peak.** No forecast: last month's peak less three quarters of the battery's power, the baseline of the first draft of this paper, kept for comparison.
- **Forecast threshold.** Each midnight, the lowest threshold the battery could hold through the forecast day, from its state of charge at midnight, found by trial on the forecast, never below the month's peak so far; tested with each forecast, and with gradient boosting also with a margin of 25 or 50 kW added before that floor.
- **Hourly re-planning.** The forecast threshold recomputed every hour for the rest of the day, with the forecast shifted by the latest forecast error, a simple form of model predictive control [@camacho].
- **Perfect foresight.** The lowest monthly threshold the battery could hold, knowing the whole month's load in advance; no real controller can do better, and a linear program gave the same monthly peaks in a check.

### 3.3 Economics

The battery's installed cost was taken as C$450 per kWh of energy, C$550 per kW of power and C$40,000 fixed for design, connection and commissioning: C${CAP100} for a 100 kWh, 100 kW system, or C${CAPKW100} per kW. This is illustrative and, if anything, generous to the battery: NREL's 2024 Annual Technology Baseline puts a one-hour commercial battery at about US$1,260 per kW in 2024, about C$1,700 [@nrelatb], and small commercial projects carry a large fixed share of cost [@mclaren]. Its annual cost is

TEX C_{\text{year}} = C_{\text{installed}}\left(\frac{r(1+r)^n}{(1+r)^n - 1} + m\right)

with a discount rate r of 7%, a life n of 10 years and upkeep m of 2% of the installed cost a year. Eq. (3) gives an annual cost of {ANNFAC} of the installed cost. Energy lost in the battery was charged at the energy rate. The battery does not change the power factor in this model.

## Evaluation Design

The forecasts and dispatch rules were run on the ten months from March to December 2018; January and February trained the first forecasts and set the first month's starting threshold. Each rule was simulated interval by interval on the actual load, and each month's demand charge was computed from Eq. (1). Battery savings are given per year, scaled from the ten test months; the bill and the power factor in Table 1 use all twelve. Forecasts were scored by their mean absolute error over all intervals and by their error in each day's peak, which is what the battery needs to know. Because the data are one plant and one year, the uncertainty of each rule's share of the perfect-foresight saving was estimated by resampling the ten months with replacement (4,000 resamples), giving 95% intervals; the comparisons are paired, since every rule saw the same days.

## Results

### 5.1 How well the load can be forecast

TABLE Accuracy of the day-ahead load forecasts, March to December. || Mean absolute error over all 15-minute intervals, and error in each day's peak demand. Average demand {MEANLOAD} kW; average daily peak {MEANDAILYPEAK} kW.
| Forecast | Mean absolute error (kW) | Daily peak: mean absolute error (kW) | Daily peak: average bias (kW) | Days with peak under-forecast by more than 25 kW |
{T2}

The weekday profile and gradient boosting forecast the load equally well, with a mean absolute error of about {MAE_GBM} kW, against {MAE_NAIVE} kW for the same day last week (Table 2). None forecast the daily peak well. The error in the day's peak was {PKMAE_MIN} to {PKMAE_MAX} kW, about a third of the average daily peak; gradient boosting under-forecast it by {PKBIAS_GBM} kW on average, smoothing out the short bursts that set the peak (Figure 1), while the four-week maximum over-forecast it by {PKBIAS_MAX4} kW. The 90th-percentile model was nearly unbiased for the daily peak, at the cost of a larger error over the day. On this plant, the extra inputs that gradient boosting uses did not improve on a simple weekday profile.

FIG fig1-highest-load-day || The day of the highest demand in the test period: actual load, the day-ahead forecasts, and the grid demand with a 100 kWh battery steered by the gradient-boosting forecast. || A step chart of demand over 24 hours. The load is near zero overnight, rises at 8:00 to about 450 to 630 kW with short spikes until noon, falls at noon, and runs at 300 to 400 kW in the afternoon and evening until 21:00. The gradient-boosting forecast follows the shape but sits about 230 kW below the morning peak; the 90th-percentile forecast sits higher, near the morning load. With the battery, the grid demand is clipped up to 100 kW below the load spikes between 8:30 and 10:00, and rises up to 100 kW above the load between 10:15 and 11:45 while the battery recharges; it stays at the load the rest of the day. ||

### 5.2 What a battery saves, and when the forecast matters

TABLE Annual demand-charge saving by battery size and dispatch rule, and the battery's annual cost. || Thousand dollars a year, scaled from March to December 2018. Battery power in kW equals its energy in kWh. Share of the perfect-foresight saving in brackets.
| Rule | 25 kWh | 50 kWh | 100 kWh | 200 kWh | 400 kWh |
{T3}

A small battery needed no forecast at all (Table 3, Figure 2). Up to 100 kWh, the rule with no forecast, which starts each month at half of last month's peak and lets the month's running peak take over, captured {RAT100MIN} of the perfect-foresight saving, and so did most forecast rules. The battery's power, not its energy, was the limit: on the peak day of each month the battery simply took its full power off the peak for as long as the peak lasted, and any rule that kept the threshold low enough to use it did as well as perfect foresight. The four-week maximum, which over-forecast the peak, set its threshold too high and captured {MAX4_50} at 50 kWh. Last month's peak less three quarters of the battery's power did worst, {FIX50} at 50 kWh: when this month's peak was lower than last month's, the threshold sat above it and the battery never ran.

FIG fig2-saving-against-size || Annual demand-charge saving against battery size for each dispatch rule, with the battery's annual cost. || A line chart with battery energy from 25 to 400 kWh on the x-axis and thousand dollars a year on the y-axis. All rules but the four-week maximum rise together to about 17 thousand dollars at 100 kWh. Beyond 100 kWh, perfect foresight keeps rising to about 37 thousand dollars at 400 kWh, while the other rules level off between about 18 and 28 thousand, the four-week maximum highest. The battery's annual cost, a dotted line, rises from about 11 thousand dollars at 25 kWh to about 71 thousand at 400 kWh and lies above every saving curve. ||

For larger batteries no rule came close to perfect foresight, and none was reliably better than the others. With perfect foresight the saving kept rising, to ${OPT400}k a year at 400 kWh, as the battery spent its energy on exactly the right intervals. The rules without perfect foresight captured {RANGE200} of that at 200 kWh and {RANGE400} at 400 kWh (Figure 3). The month-level intervals overlap: at 200 kWh the rule with no forecast captured {RAT200} ({RAT200CI}) and gradient boosting {GBM200} ({GBM200CI}). The simplest forecast that errs high, the four-week maximum, captured the most at 300 and 400 kWh, {MAX4_400} at 400 kWh ({MAX4_400CI}); re-planning hourly with the 90th-percentile forecast came close at 400 kWh. The failure was the same for every forecast: when the forecast peak was too low, the controller set an ambitious threshold, spent the battery on the morning's ordinary load and had nothing left for the spike that came later.

A margin added to the gradient-boosting threshold, which makes the battery more cautious, had mixed effects: 25 kW raised the 150 kWh saving from ${GBM150}k to ${GBM25_150}k a year but lowered it at 400 kWh, and 50 kW did the reverse. No single margin helped at every size.

FIG fig3-share-of-perfect-foresight || Share of the perfect-foresight saving captured by each rule, for a battery whose power equals its energy and for a slower one whose power is half its energy. The grey band is the 95% interval for the rule with no forecast, from resampling the ten months. || Two line charts with battery energy from 25 to 400 kWh. Left, power equal to energy: all rules but the four-week maximum capture nearly all of the possible saving up to 100 kWh, then fall to between about 50% and 75% by 400 kWh, all within or near the grey band of the rule with no forecast; the four-week maximum starts lower, near 90%, and ends highest, near 75%. Right, power half the energy: the rule with no forecast and the 90th-percentile forecast capture all of the saving up to 200 kWh and fall to about 66% and 79% at 400 kWh. ||

A slower battery, with power half its energy, was limited by its power up to 200 kWh, and there the rule with no forecast captured all of the possible saving (Figure 3, right). The forecast can matter only once the battery holds more energy than its power can deliver in a peak, and then the short, irregular peaks of a small plant are hard to anticipate a day ahead, with or without machine learning.

### 5.3 Does the battery pay?

No battery paid for itself at these costs and this rate (Figure 2). Even with perfect foresight, the saving was below the annual cost at every size: ${OPT50}k a year against ${COST50}k for 50 kWh, and ${OPT100}k against ${COST100}k for 100 kWh. With perfect dispatch, a 100 kWh battery would pay if it cost no more than about C${BE100}k installed instead of C${CAP100K}k, or if the demand charge were about ${BERATE100} per kW-month instead of ${DEMRATE}; the best case, at 100 to 200 kWh, needs a demand charge of about ${BERATEMIN}. The fixed cost of a small installation weighs most on the smallest batteries, which are the ones that need no forecast. A plant with a higher demand charge, a cheaper battery or a battery that earns from other services as well could find otherwise, and the model lets it test its own numbers.

### 5.4 The power factor

Under the tariff's definition, the plant's power factor was {PFMIN}% to {PFMAX}% month by month, and below 90% in {PFMONTHS} of the twelve months, costing ${PFSUR} in 2018. The answer depends on how reactive energy is counted (Table 4). The data also record {LEADK} thousand kVArh of leading reactive energy, {LEADPCT} of the lagging amount, mostly at the noon break and the ends of shifts. That pattern suggests capacitors that already over-correct when the load is light. The tariff counts only lagging kVArh, and the surcharge does not apply to a leading power factor, so on its definition leading kVArh does not count.

TABLE The power factor surcharge for 2018 under three ways of counting reactive energy. || The first is the tariff's definition. The others show how much the answer depends on the convention.
| Convention | Months below 90% | Lowest monthly power factor | Surcharge for the year |
{T4}

On the tariff's definition, a fixed bank of capacitors of {KVAR90} kVAr, in parallel with the plant's load, would have raised every month to at least 90% and removed the surcharge; {KVAR95} kVAr would have reached 95%. At ${PFSUR} a year, such a bank pays back within three years if it costs less than about ${PF3Y}. A fixed bank would push the plant to a leading power factor at night and at the noon break, when the load is light, which the tariff's power factor requirement also covers, so the bank should switch automatically with the load. Before buying one, a plant should check its bills for the surcharge, confirm with the utility how its meter counts reactive energy, and have an electrician look at any capacitors it already has.

## Discussion

### 6.1 What it means for a small plant

CALLOUT On this plant's load and BC Hydro's commercial rate, a battery of up to 100 kWh takes its full power off every monthly peak with no forecast at all, but at today's small-system costs it does not repay its cost. Larger batteries need to know when the daily peak will come, which no forecast tested here could tell reliably. The power factor surcharge is smaller, about ${PFSUR} a year, and a small, automatically switched capacitor bank removes it if the meter counts reactive energy as the tariff says.

Three findings matter for a plant. First, for the battery sizes a small plant would consider, the forecast did not matter: a rule that simply starts low each month and follows the month's running peak captured nearly all of the possible saving, because the battery's power, not the timing, was the limit. Second, where the forecast could matter, the day-ahead forecasts tested here, machine learning among them, did not reliably beat a rule with no forecast; gradient boosting forecast the load no better than a four-week weekday profile, and none could time the 15-minute spikes that set the charge. A plant's load is driven by its production schedule, and a forecast that knows tomorrow's schedule would likely do better than one that knows only the past load. Third, the battery did not pay at this demand charge, and the power factor surcharge was small and depended on how the meter counts reactive energy.

The same logic applies to shifting loads, which needs no battery. Staggering the start of two large machines by a quarter of an hour, or interlocking them so that they cannot run together, takes kilowatts off the peak in the same way as a battery's power. On this plant, every 50 kW taken off every monthly peak is worth about ${SHIFT50}k a year, if the process can bear the delay.

### 6.2 Limitations

- **One plant, one year.** The data are one Korean steel plant in 2018, priced on a Canadian rate the plant was never on; battery savings are scaled from ten months to a year, and the intervals come from resampling only ten months. A plant with longer, steadier peaks, or with a peak set by one predictable process, would benefit more from a battery and from a forecast.
- **Simple dispatch.** The rules set a threshold and follow it greedily. An optimizing controller with probabilistic forecasts might recover more of the perfect-foresight saving for large batteries [@hong], though the gap here came from forecasts of the daily peak, not from the dispatch. Caution in the dispatch protects against forecast error but gives up savings [@neubauer], as the mixed results with a margin showed.
- **Illustrative costs.** The battery cost, discount rate and life are illustrative, and incentives, battery ageing, other services a battery can sell, a battery inverter's ability to supply reactive power, and the minimum charge in the tariff are not modelled.
- **Power factor convention.** The surcharge was computed as the tariff defines it, from the data's lagging reactive energy; how a real meter and BC Hydro would treat this plant's leading reactive energy should be confirmed before acting.
- **Forecast inputs.** The forecasts knew only the past load and the calendar, not the production schedule, the weather or the plant's own knowledge of its next day.

### 6.3 A practical sequence

- Get a year of interval data from the utility's meter, and price it on the plant's own tariff with Eq. (1), to see how much of the bill is the demand charge and whether a power factor surcharge applies.
- If a surcharge applies, confirm how the meter counts reactive energy and check existing capacitors before sizing a switched bank.
- Find out which machines set the monthly peaks, and whether their starts can be staggered or interlocked.
- Before buying a battery, simulate it on the plant's own data with the simple running-peak rule, and compare its saving with its annual cost from Eq. (3); a battery that pays only with perfect foresight will not pay.
- If a larger battery is bought, steer it with a forecast that errs high, and add the production schedule to the forecast before adding model complexity.

## Conclusions

This paper used a year of 15-minute data from a small steel plant, priced on BC Hydro's Large General Service rate, to test what a battery and a load forecast can do about the demand charge.

- The demand charge was {DEMSHARE} of the bill before the power factor surcharge.
- Up to 100 kWh, a battery steered by a rule with no forecast at all captured {RAT100MIN} of the perfect-foresight saving; forecasts added nothing, and a threshold set from last month's peak did worse.
- Gradient boosting forecast the load no better than a four-week weekday profile and under-forecast the daily peak by {PKBIAS_GBM} kW on average; for batteries of 200 kWh and more, every rule captured only {RANGELARGE} of the perfect-foresight saving, with overlapping month-level intervals.
- No battery repaid its annual cost at this rate, even with perfect foresight; a 100 kWh battery would need a demand charge of about ${BERATE100} per kW-month.
- The power factor was below 90% in {PFMONTHS} of twelve months on the tariff's definition, a ${PFSUR}-a-year surcharge that a small, automatically switched capacitor bank could remove; the amount depends on how reactive energy is counted.

The data are one plant and one year, so the numbers are indicative. The model is available for download so that a plant can replace the data with its own meter export and the tariff with its own.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. One of the references is the author's own paper in this journal.

<strong>Data.</strong> The electricity data are from the UCI Machine Learning Repository, dataset 851, licensed CC BY 4.0, and are included unchanged in the download.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""

_ANN = 12 / _RJ["test_months"]
_k = lambda x: f"{x * _ANN / 1000:.1f}"
_B = _RJ["base_total"]; _BASE = _RJ["base"]; _A = _RJ["accuracy"]
_B12 = _RJ["base12_total"]; _M12 = _RJ["base12"]; _TF = _RJ["tariff"]
_sv = lambda pol, E: _R[f"{pol}|{E}"]["demand_saving"]
_sh = lambda pol, E: _sv(pol, E) / _sv("OPTIMAL", E)
_pc = lambda x: f"{100 * x:.0f}%"
_ci = lambda pol, E: f"{_pc(_RJ['bootstrap'][f'{pol}|{E}'][0])} to {_pc(_RJ['bootstrap'][f'{pol}|{E}'][1])}"
_tot = _B12["demand"] + _B12["energy"] + _B12["basic"] + _B12["pf_surcharge"]
_T1 = "\n".join([
    "| Item | Charge | Dollars a year | Share |",
    f"| Demand charge | ${_TF['demand']:.2f} per kW of the month's highest 15-minute demand | {_B12['demand']:,.0f} | {_pc(_B12['demand'] / _tot)} |",
    f"| Energy charge | {100 * _TF['energy']:.2f}¢ per kWh | {_B12['energy']:,.0f} | {_pc(_B12['energy'] / _tot)} |",
    f"| Basic charge | {100 * _TF['basic_per_day']:.2f}¢ per day | {_B12['basic']:,.0f} | under 1% |",
    f"| Power factor surcharge | 2% to 9% of the other charges in months below 90% | {_B12['pf_surcharge']:,.0f} | {_pc(_B12['pf_surcharge'] / _tot)} |",
    f"| Total | | {_tot:,.0f} | 100% |"])
_NMF = {"NAIVE": "Same day last week", "PROFILE": "Weekday profile", "MAX4": "Four-week maximum", "GBM": "Gradient boosting",
        "GBM-Q90": "Gradient boosting, 90th percentile"}
_T2 = "\n".join(f"| {_NMF[k]} | {_A[k]['mae']:.0f} | {_A[k]['daily_peak_mae']:.0f} | {_A[k]['daily_peak_bias']:+.0f} | {_pc(_A[k]['daily_peak_under_share'])} |"
                for k in ("NAIVE", "PROFILE", "MAX4", "GBM", "GBM-Q90"))
_SZ = (25, 50, 100, 200, 400)
_NMP = [("RATCHET", "No forecast (running monthly peak)"), ("FIXED", "Last month's peak less 75% of power"),
        ("FC-NAIVE", "Same day last week"), ("FC-PROFILE", "Weekday profile"), ("FC-MAX4", "Four-week maximum"),
        ("FC-GBM", "Gradient boosting"), ("FC-GBM+25", "Gradient boosting, 25 kW margin"), ("FC-GBM-Q90", "90th percentile"),
        ("MPC-GBM-Q90", "90th percentile, re-planned hourly"), ("OPTIMAL", "Perfect foresight")]
_rows = [f"| {lab} | " + " | ".join(f"{_k(_sv(p, E))} ({_pc(_sh(p, E))})" if p != "OPTIMAL" else _k(_sv(p, E)) for E in _SZ) + " |" for p, lab in _NMP]
_rows.append("| Battery's annual cost | " + " | ".join(_k(_R[f"OPTIMAL|{E}"]["annual_cost"]) for E in _SZ) + " |")
_T3 = "\n".join(_rows)
_PFC = _RJ["pf_conventions"]
_NMC = [("totals", "Monthly totals of kWh and lagging kVArh (tariff)"), ("interval", "Interval by interval, lagging kVArh only"),
        ("net", "Interval by interval, lagging less leading kVArh")]
_T4 = "\n".join(f"| {lab} | {_PFC[c]['months_below']} of 12 | {min(_PFC[c]['pf'].values()):.0f}% | ${_PFC[c]['surcharge']:,.0f} |" for c, lab in _NMC)
_all = [p for p, _ in _NMP if p not in ("OPTIMAL",)] + ["FC-PROFILE", "FC-GBM+50", "MPC-GBM", "FC-NAIVE"]
_all = sorted(set(_all))
_rng = lambda E: f"{_pc(min(_sh(p, E) for p in _all))} to {_pc(max(_sh(p, E) for p in _all))}"
_crf = _RJ["cost"]["crf"] + _RJ["cost"]["om"]
_pf12 = {m: v["pf"] for m, v in _M12.items()}
_peaks = _RJ["load_peak"]
_BE = _RJ["breakeven"]
_sub = dict(
    T1=_T1, T2=_T2, T3=_T3, T4=_T4,
    YEARMWH=f"{_RJ['year_mwh']:,.0f}", YEARKW=f"{_RJ['year_mean_kw']:.0f}", MEANLOAD=f"{_A['mean_load']:.0f}", MEANDAILYPEAK=f"{_A['mean_daily_peak']:.0f}",
    PEAKMIN=f"{min(_peaks.values()):.0f}", PEAKMAX=f"{max(_peaks.values()):.0f}",
    DEMRATE=f"{_TF['demand']:.2f}", ENRATE=f"{100 * _TF['energy']:.2f}", DEMHOURS=f"{_TF['demand'] / _TF['energy']:.0f}",
    DEMSHARE=_pc(_B12["demand"] / (_B12["demand"] + _B12["energy"] + _B12["basic"])),
    PFMONTHS=str(sum(1 for v in _pf12.values() if v < 90)), PFSUR=f"{round(_B12['pf_surcharge'], -2):,.0f}",
    PFMIN=f"{min(_pf12.values()):.0f}", PFMAX=f"{max(_pf12.values()):.0f}", PF3Y=f"{round(3 * _B12['pf_surcharge'], -3):,.0f}",
    KVAR90=str(_RJ["pf_bank_kvar"]["90"]), KVAR95=str(_RJ["pf_bank_kvar"]["95"]),
    LEADK=f"{_RJ['lead_kvarh'] / 1000:.0f}", LEADPCT=_pc(_RJ["lead_kvarh"] / _RJ["lag_kvarh"]),
    CAP100=f"{_R['OPTIMAL|100']['capital']:,.0f}", CAP100K=f"{_R['OPTIMAL|100']['capital'] / 1000:.0f}", CAPKW100=f"{_R['OPTIMAL|100']['capital'] / 100:,.0f}",
    ANNFAC=_pc(_crf),
    MAE_GBM=f"{_A['GBM']['mae']:.0f}", MAE_NAIVE=f"{_A['NAIVE']['mae']:.0f}",
    PKMAE_MIN=f"{min(_A[k]['daily_peak_mae'] for k in _NMF):.0f}", PKMAE_MAX=f"{max(_A[k]['daily_peak_mae'] for k in _NMF):.0f}",
    PKBIAS_GBM=f"{-_A['GBM']['daily_peak_bias']:.0f}", PKBIAS_MAX4=f"{_A['MAX4']['daily_peak_bias']:.0f}",
    RAT100MIN=_pc(min(_sh("RATCHET", E) for E in (25, 50, 75, 100))), MAX4_50=_pc(_sh("FC-MAX4", 50)), FIX50=_pc(_sh("FIXED", 50)),
    OPT400=_k(_sv("OPTIMAL", 400)), RANGE200=_rng(200), RANGE400=_rng(400),
    RANGELARGE=f"{_pc(min(_sh(p, E) for p in _all for E in (200, 300, 400)))} to {_pc(max(_sh(p, E) for p in _all for E in (200, 300, 400)))}",
    RAT200=_pc(_sh("RATCHET", 200)), RAT200CI=_ci("RATCHET", 200), GBM200=_pc(_sh("FC-GBM", 200)), GBM200CI=_ci("FC-GBM", 200),
    MAX4_400=_pc(_sh("FC-MAX4", 400)), MAX4_400CI=_ci("FC-MAX4", 400),
    GBM150=_k(_sv("FC-GBM", 150)), GBM25_150=_k(_sv("FC-GBM+25", 150)),
    OPT50=_k(_sv("OPTIMAL", 50)), COST50=_k(_R["OPTIMAL|50"]["annual_cost"]), OPT100=_k(_sv("OPTIMAL", 100)), COST100=_k(_R["OPTIMAL|100"]["annual_cost"]),
    BE100=f"{_BE['100']['capital_max'] / 1000:.0f}", BERATE100=f"{_BE['100']['demand_rate_needed']:.0f}",
    BERATEMIN=f"{min(_BE[str(E)]['demand_rate_needed'] for E in (100, 150, 200)):.0f}",
    SHIFT50=_k(_sv("OPTIMAL", 50)),
)
for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", _sub[_kk])

ABSTRACT = (
    "A small plant on a commercial electricity rate pays a monthly demand charge on its highest 15-minute demand, and a battery steered by a "
    "load forecast is often proposed to cut it. This paper tests that proposal on a public year of 15-minute electricity data from a small steel "
    f"plant, priced on BC Hydro's Large General Service rate (${_sub['DEMRATE']} per kW-month). Five day-ahead forecasts, from the same day last week to "
    "gradient-boosted trees, steered a battery of 25 to 400 kWh through threshold rules, compared with a rule that uses no forecast and with "
    f"perfect foresight. Up to 100 kWh, the rule with no forecast captured {_sub['RAT100MIN']} of the perfect-foresight saving, because the battery's power, "
    "not the timing, was the limit. Gradient boosting forecast the load no better than a four-week weekday profile and under-forecast the daily "
    f"peak; for batteries of 200 kWh and more, every rule captured only {_sub['RANGELARGE']} of the perfect-foresight saving, with overlapping "
    "intervals from resampling the months. No battery repaid its annual cost at this rate, even with perfect foresight; a 100 kWh battery would "
    f"need a demand charge of about ${_sub['BERATE100']} per kW-month. On the tariff's definition the power factor was below 90% in {_sub['PFMONTHS']} of "
    f"twelve months, a ${_sub['PFSUR']}-a-year surcharge that depends on how reactive energy is counted. The data are one plant and one year, so the "
    "numbers are indicative.")
