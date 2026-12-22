"""Chmltech Online Journal, Vol. 106, Issue 48: Keeping Plant AI Alive (Draft V3, Dec 22 2026).
Paper A8 of the series "AI for smart manufacturing" (Track A capstone).

A three-year Monte Carlo of a small plant running the predictive maintenance model (A2), the visual inspection classifier
(A3) and the soft sensor (A4) under all 24 combinations of four kinds of upkeep and a policy with no repairs, with every
assumption varied together.
Model: models/lifecycle/ (lifecycle_V3.py, results_V3.json); figures: figure-scripts/lifecycle_figs.py (V3).

Changelog
  V1 (Dec 22 2026): first draft.
  V2 (Dec 22 2026): rewritten after the red team and the reference check (model V2).
    - Bias-update bug fixed, and the update given to every policy, as A4 recommends; every policy now notices consequences;
      the drop clock starts when a fault is noticed, with a severity limit and restarts; overlapping faults kept; upkeep
      stops when a model is dropped; label checks not applied to predictive maintenance.
    - Two policies added: home-made alarms, alone and with change control. They replace the monitoring tool as best value.
    - Results led by a joint test of 1,000 sets of assumptions; "95% intervals" (simulation error only) removed.
    - Withdrawn: monitoring adds C$24.8k; nearly all models abandoned; upkeep matters more than which model.
    - Table 1 marks each share as sourced or assumed; fix hours given; people cost stated as 120 hours a year; Eq. (1)
      example corrected (84 days to a review catch, not 45).
    - References: Zimelewicz, Kano, Moreira, Vela and JOLTS added; Gama dropped; Rabanser, Breck, Sculley, Kadlec and
      Paleyes cited only for what they support.
  V3 (Dec 22 2026): after the second red team (model V3).
    - Every combination of review, alarms or tool, change control and second person is tested, plus a policy with no repairs.
      Withdrawn: "alarms, review and change control pay best in 94% of runs" (true only among six chosen policies).
    - All 51 inputs varied, with ranges centred on the base case; alarm hours equal for home-made alarms and the tool;
      home-made alarms can lapse; only some announced changes allow a prepared refit.
    - "Not worth running" at C$5,000 corrected to "not worth repairing"; insurance shown by the worst 5% and 1%; joint
      medians and ranges given beside base values; repair days added; Eq. (1) example uses all routes by which a fault is
      noticed; hours doubled for every repair while the engineer's post is empty.
    - Advice added on safeguards, clamping the bias update, blanking stale outputs, and checking and rolling back refits.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_RJ = json.load(open(os.path.join(_H, "models", "lifecycle", "results_V3.json"), encoding="utf-8"))
_R = _RJ["results"]

SLUG = "keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=48,
    title='Keeping Plant AI Alive: What Upkeep Three Models Need Over Three Years, and What It Costs',
    short_title='Keeping Plant AI Alive',
    meta='Every combination of four kinds of upkeep for three plant models, over 1,000 sets of assumptions: alarms and change control usually earn their keep.',
    keywords=['MLOps', 'model monitoring', 'concept drift', 'model maintenance', 'predictive maintenance', 'soft sensor',
              'visual inspection', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

_J = lambda n, t, s: (f'Lee, Q. F. (2026). {t}. <em>Chmltech Online Journal, 106</em>({n}).', f'https://www.chmltech.com/post/{s}')
REFS = {
    'a1': _J(41, 'The smart manufacturing AI stack for SMEs: A reference architecture and value map', 'the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'a2': _J(42, 'Predictive maintenance when failures are rare: Condition alarms, remaining-life models and fixed intervals compared on cost', 'predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost'),
    'a3': _J(43, 'Visual inspection with few defects: Golden images, anomaly detection and supervised classifiers compared on cost', 'visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost'),
    'a4': _J(44, 'Soft sensors when lab samples are few: How many lab results a model needs, and when to recalibrate it', 'soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it'),
    'sculley': ('Sculley, D., Holt, G., Golovin, D., Davydov, E., Phillips, T., Ebner, D., Chaudhary, V., Young, M., Crespo, J.-F., &amp; Dennison, D. (2015). Hidden technical debt in machine learning systems. In <em>Advances in Neural Information Processing Systems 28</em> (pp. 2503–2511).',
                'https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems'),
    'breck': ('Breck, E., Cai, S., Nielsen, E., Salib, M., &amp; Sculley, D. (2017). The ML test score: A rubric for ML production readiness and technical debt reduction. In <em>2017 IEEE International Conference on Big Data</em> (pp. 1123–1132). IEEE.',
              'https://doi.org/10.1109/BigData.2017.8258038'),
    'paleyes': ('Paleyes, A., Urma, R.-G., &amp; Lawrence, N. D. (2022). Challenges in deploying machine learning: A survey of case studies. <em>ACM Computing Surveys, 55</em>(6), Article 114.',
                'https://doi.org/10.1145/3533378'),
    'shankar': ('Shankar, S., Garcia, R., Hellerstein, J. M., &amp; Parameswaran, A. G. (2024). "We have no idea how models will behave in production until production": How engineers operationalize machine learning. <em>Proceedings of the ACM on Human-Computer Interaction, 8</em>(CSCW1), Article 206.',
                'https://doi.org/10.1145/3653697'),
    'zimelewicz': ('Zimelewicz, E., Kalinowski, M., Mendez, D., Giray, G., Santos Alves, A. P., Lavesson, N., Azevedo, K., Villamizar, H., Escovedo, T., Lopes, H., Biffl, S., Musil, J., Felderer, M., Wagner, S., Baldassarre, T., &amp; Gorschek, T. (2024). ML-enabled systems model deployment and monitoring: Status quo and problems. In <em>Software quality as a foundation for security</em> (pp. 112–131). Springer.',
                   'https://doi.org/10.1007/978-3-031-56281-5_7'),
    'kano': ('Kano, M., &amp; Fujiwara, K. (2013). Virtual sensing technology in process industries: Trends and challenges revealed by recent industrial applications. <em>Journal of Chemical Engineering of Japan, 46</em>(1), 1–17.',
             'https://doi.org/10.1252/jcej.12we167'),
    'moreira': ('Moreira, I. S., Neumann, G. A., &amp; Oliveira, A. T. M. (2013). Why some APC applications lose performance over time and how you can avoid it. <em>IFAC Proceedings Volumes, 46</em>(32), 833–836.',
                'https://doi.org/10.3182/20131218-3-IN-2045.00161'),
    'vela': ('Vela, D., Sharp, A., Zhang, R., Nguyen, T., Hoang, A., &amp; Pianykh, O. S. (2022). Temporal quality degradation in AI models. <em>Scientific Reports, 12</em>, Article 11654.',
             'https://doi.org/10.1038/s41598-022-15245-z'),
    'jolts': ('U.S. Bureau of Labor Statistics. (2026). <em>Table 22. Annual average quits rates by industry and region, not seasonally adjusted</em>.',
              'https://www.bls.gov/news.release/jolts.t22.htm'),
    'ramuhalli': ('Ramuhalli, P., Muhlheim, M., Guler Yigitoglu, A., Huning, A., &amp; Saxena, A. (2022). A methodology for online sensor recalibration. In <em>Annual Conference of the Prognostics and Health Management Society 2022</em>.',
                  'https://www.osti.gov/servlets/purl/1899002'),
    'lu': ('Lu, J., Liu, A., Dong, F., Gu, F., Gama, J., &amp; Zhang, G. (2019). Learning under concept drift: A review. <em>IEEE Transactions on Knowledge and Data Engineering, 31</em>(12), 2346–2363.',
           'https://doi.org/10.1109/TKDE.2018.2876857'),
    'rabanser': ('Rabanser, S., Günnemann, S., &amp; Lipton, Z. C. (2019). Failing loudly: An empirical study of methods for detecting dataset shift. In <em>Advances in Neural Information Processing Systems 32</em>.',
                 'https://proceedings.neurips.cc/paper/2019/hash/846c260d715e5b854ffad5f70a516c88-Abstract.html'),
    'kreuzberger': ('Kreuzberger, D., Kühl, N., &amp; Hirschl, S. (2023). Machine learning operations (MLOps): Overview, definition, and architecture. <em>IEEE Access, 11</em>, 31866–31879.',
                    'https://doi.org/10.1109/ACCESS.2023.3262138'),
    'studer': ('Studer, S., Bui, T. B., Drescher, C., Hanuschkin, A., Winkler, L., Peters, S., &amp; Müller, K.-R. (2021). Towards CRISP-ML(Q): A machine learning process model with quality assurance methodology. <em>Machine Learning and Knowledge Extraction, 3</em>(2), 392–413.',
               'https://doi.org/10.3390/make3020020'),
    'kadlec': ('Kadlec, P., Grbić, R., &amp; Gabrys, B. (2011). Review of adaptation mechanisms for data-driven soft sensors. <em>Computers &amp; Chemical Engineering, 35</em>(1), 1–24.',
               'https://doi.org/10.1016/j.compchemeng.2010.07.034'),
    'airmf': ('National Institute of Standards and Technology. (2023). <em>Artificial intelligence risk management framework (AI RMF 1.0)</em> (NIST AI 100-1).',
              'https://doi.org/10.6028/NIST.AI.100-1'),
    'nist80082': ('Stouffer, K., Pease, M., Tang, C., Zimmerman, T., Pillitteri, V., Lightman, S., Hahn, A., Saravia, S., Sherule, A., &amp; Thompson, M. (2023). <em>Guide to operational technology (OT) security</em> (NIST Special Publication 800-82r3). National Institute of Standards and Technology.',
                  'https://doi.org/10.6028/NIST.SP.800-82r3'),
}

DOWNLOADS = [
    dict(file='plant_ai_upkeep_lifecycle.py', label='Lifecycle model', note='lifecycle_V3.py: three plant models, five kinds of fault and 25 upkeep policies over three years, with the joint test of all assumptions (Python 3 with numpy and numba; reads the A3 and A4 result files, included in the package)'),
    dict(file='chmltech-plant-ai-lifecycle-model.zip', label='Model package', note='Model, results, the A3 and A4 result files it reads, and README'),
]
DOWNLOADS_BOX = dict(title="Download the lifecycle model", button="Model and results",
                     note="Free, no sign-up. Put in your own models' value, your plant's fault rates and your engineer's rate.")

BODY = r"""
## Introduction

A model that works on the day it goes live is the start of the job, not the end. Machine learning systems carry a hidden upkeep cost in their data pipelines and their dependence on inputs that change [@sculley], and they are hard to maintain once the person who knows them has left [@breck, @shankar]. Reviews of case studies and interviews with the engineers who run such models report the same troubles: inputs that drift away from the training data and data faults that go unnoticed [@paleyes, @shankar]. Many models are not watched at all: in an international survey of practitioners, about a third said that fewer than one in five of their deployed projects had their models monitored [@zimelewicz].

In plants, the inputs are physical. Catalysts lose activity, equipment fouls and feeds vary, and a soft sensor loses accuracy with them [@kano, @kadlec]; instruments are recalibrated or replaced, cameras are moved, lamps age and recipes change. Advanced process control, an older kind of plant model, shows where this can lead: without maintenance its applications gradually lose their benefit, and operators become reluctant to switch them back on when they do not know why they were turned off [@moreira]. A plant AI model can end the same way, not with a failure anyone reports but with a model that is no longer used.

The earlier papers of this series built three plant models and tested each on cost or error: predictive maintenance [@a2], visual inspection [@a3] and a soft sensor [@a4]. Two of them showed what a change in conditions does. The inspection classifier's cost at least doubled on two of four products when the lighting changed, and the soft sensor's error more than doubled when one instrument drifted without correction. The first paper named model upkeep as the cost that does not end when the model first works [@a1].

This paper asks how a small plant should look after such models. Should it buy a monitoring tool, build a few alarms itself, review the models now and then, train a second person, or simply repair what breaks? Few of the numbers needed to answer are published, so the paper does not claim to predict what a plant will lose. It simulates every combination of four kinds of upkeep on three models over three years, varies every assumption, and reports which conclusions hold and which depend on the plant.

## The Plant, Its Models and Their Faults

The plant runs the three models of papers A2, A3 and A4, built by one engineer. Each is worth V a year when it works, compared with not having it. V is taken as C$40,000 for each model, an illustrative figure, and results are given for C$5,000 to C$80,000. The soft sensor is deployed as paper A4 recommends, with an automatic bias update from each lab result, so it corrects itself within days when an instrument is swapped and follows a slow drift almost without loss.

Five kinds of fault occur at random (Table 1). A data feed breaks when a tag is renamed, a network is changed or an update fails; half the time the output visibly stops, and half the time the model runs on stale data. An instrument or the camera is replaced or moved. An input drifts slowly, and the loss grows over 90 days. The process, product or station changes, so the model no longer fits. And the engineer leaves; a replacement needs six months to learn the models.

TABLE The faults, how often they occur and how much of a model's value is left while they last. || Base case. Rates per model per year, except the engineer leaving (per plant). A negative share means the plant does worse than without the model, because it acts on a wrong output. Shares marked * come from the results of papers A3 and A4; all others, and all the rates, are assumptions. Inspection: supervised classifier, mean of four products, value measured against no inspection; drift and station change both use A3's test with 20% brighter lighting, which left between {LMIN} and {LMAX} of the value depending on the product. Soft sensor: value taken as proportional to the reduction in error; the swap share is a worst case, the end of A4's drift on its most influential instrument, and lasts about 3 days.
| Fault | Rate | Predictive maintenance | Visual inspection | Soft sensor |
{T1}

A fault costs value until someone notices it and it is repaired. The loss from one fault is

TEX L = V \, (1 - f) \, \frac{t_{\text{notice}} + t_{\text{repair}}}{365}

where f is the share of value left (Table 1), t<sub>notice</sub> the days until the fault is noticed and t<sub>repair</sub> the days to repair it: 3 for a feed, 7 for a swap or drift and 30 for a refit after a change. Eq. (1) shows why noticing matters more than repairing. Take a predictive maintenance model whose instrument has been swapped, leaving {EXF} of its value. If a range alarm catches the swap in a week, the fault costs about C${EX_AL}. With a quarterly review, which sometimes misses it and is sometimes beaten by the consequences, it is noticed after about {DRV} days on average and costs about C${EX_RV}. If only the consequences reveal it, after about {DSIL} days, it costs about C${EX_FG}. The repair is the same in each case.

**When a model is dropped.** Once a serious fault has been noticed, one that takes at least half the model's value, operators wait 60 days for a repair and then stop using the model. In the base case that happens only while the engineer's post is empty, when a repair takes three times as long, and in 40% of cases must wait until the replacement has learned the models. Half of the dropped models are brought back after 180 days or more, with a refit; the rest never return.

## The Kinds of Upkeep

Every fault is noticed in the end by its consequences: a visible stop after about 14 days, a silent fault after about {DSIL}. Upkeep adds faster ways of noticing, or shortens the repair (Table 2). The review, change control and second person can each be used or not, and the alarms can be home-made, a bought tool or absent, which gives 24 combinations. The barest, repairs only, is what "set and forget" usually means. One more policy makes no repairs at all: the model runs until a serious fault is noticed and is then switched off for good.

TABLE The kinds of upkeep. || Base case; times are means, drawn at random. Hours are per model, at C$100 an hour. The kinds of check follow published practice [@breck, @rabanser]; the times, catch rates, hours and prices are assumptions. A repair takes 4 hours for a feed, 12 for a swap or drift and 60 for a refit, and twice that while the engineer's post is empty.
| Kind | What it does | Upkeep |
| Quarterly review | Each model's results are reviewed every 91 days. A review catches a silent fault 70% of the time once a tenth of the value is lost, and finds alarms that have stopped working | 4 hours a quarter |
| Home-made alarms | A freshness alarm notices a broken feed in a day. A range alarm notices 70% of swaps and drifts, in about 7 days for a swap and 37 for a drift. The alarms themselves stop working unnoticed about once in five years | 16 hours to build, 1.5 hours a month |
| Monitoring tool | The same alarms, catching 85% and never lapsing, plus a check against labels that notices 85% of process changes in about 14 days. That check cannot work for predictive maintenance, whose labels (failures) are too rare | 40 hours to set up, 1.5 hours a month, C$1,200 a year |
| Change control | 70% of process changes are announced, so nobody has to notice them. For 40% of those, such as changes that can be trialled first, the refit is ready in advance and takes 5 days and half the hours | 6 hours a year |
| Second person | A runbook and a second trained person, so that repairs do not slow down when the engineer leaves | 40 hours a year |

The net value of a policy in a year is

TEX \text{net} = \sum_{\text{models}} V \, s \; - \; c_{\text{hour}} \, h \; - \; c_{\text{tool}}

where s is the share of each model's value delivered, h the engineer's hours, repairs included, and c<sub>hour</sub> and c<sub>tool</sub> their cost and the price of the tool. In Eq. (2), upkeep is charged only while a model is in use, and the cost of building the models is left out.

## Evaluation Design

The base case was run on {NRUN} simulated plants of three years. Every policy met the same faults on the same days, and the simulation error on the differences quoted below is under C${SEMAX} a year. Faults that overlap on one model are all kept, and the worst one sets that day's loss.

The base case is one guess among many, so the main results come from a joint test. In each of {NJ} runs, all {NIN} inputs of the model were drawn at random and all 25 policies were run on {NJR} plants. The ranges are centred on the base case, and most run from half to twice its value; the days until a silent fault shows run from 30 to 300, and the alarm hours of the home-made alarms and of the tool have the same range. The ranges are judgements too, so a phrase such as "in 80% of runs" describes the model, not the odds in a real plant.

Testing every combination matters. An earlier draft compared six chosen policies and found a clear winner; a simpler combination it had left out turned out to beat it more often than not.

## Results

### 5.1 No single policy wins

FIG fig1-value-over-time || Share of the three models' value delivered in each month after they went into use, for eight of the 25 policies, base case, mean over {NRUN} simulated plants. || A line chart with months 1 to 36 on the x-axis and the share of value delivered on the y-axis. With no repairs the share falls to 0.4 by month 6 and near zero by month 36. Repairs only levels off near 0.56 and change control alone near 0.61. The quarterly review moves in a saw-tooth between about 0.68 and 0.77. Alarms end near 0.72, alarms with change control near 0.79, and with a review as well near 0.83. The tool with change control, review and a second person stays near 0.93. ||

TABLE Value kept and net value of ten of the 25 policies. || Three models worth C$40,000 a year each. Base: the base case. Range: median, with the 5th to 95th percentile in brackets, over {NJ} sets of assumptions. Best: share of those sets in which the policy had the highest net value of all 25.
| Policy | Value kept, base | Value kept, range | Hours a year, base | Net value, base (C$ thousand) | Net value, range (C$ thousand) | Best |
{T3}

FIG fig2-range-over-all-assumptions || Value kept and net value of ten policies over {NJ} sets of assumptions, with the base case. || Two horizontal range charts with ten policies. Left, value kept: no repairs spans about 0.09 to 0.28, repairs only 0.29 to 0.81, alarms with change control 0.61 to 0.91, and the tool with change control, review and a second person 0.72 to 0.96. Right, net value in thousand dollars a year: the medians rise from 20 for no repairs and 54 for repairs only to 70 for alarms with change control and 71 with a review as well, and fall back to 57 for the policy with everything. The ranges overlap widely. ||

With repairs only, the models kept {V_0} of their value in the base case, and between {VL_0} and {VH_0} in the middle 90% of the joint runs (Table 3, Figure 2). Figure 1 shows how the share changes month by month. In the base case, {HID_0} of the loss came from silent faults that nobody had noticed yet. Doing more kept more value, as it must when each step only adds a way of noticing or repairing faults. Doing everything did not pay best: the policy with the tool, change control, a review and a second person kept the most value and was worth less, after its cost, than three simpler ones.

Those three were nearly level: home-made alarms with change control (C${N_AC}k a year in the base case), the same with a quarterly review (C${N_RAC}k), and the tool with change control (C${N_TC}k). None won consistently. The first was the best of all 25 policies in {B_AC}% of the joint runs, the second in {B_RAC}% and the third in {B_TC}%. When one of them was not the best, it was seldom far off: the first two fell short of the best policy by about C$5k a year on average.

### 5.2 Which kinds of upkeep earn their keep

The better question is which kinds of upkeep pay, whatever else the plant does. Table 4 gives the gain from adding each one, averaged over every combination of the others.

TABLE What each kind of upkeep adds to net value. || Gain in C$ thousand a year for three models worth C$40,000 a year each, averaged over all combinations of the other kinds. Pays: share of {NJ} sets of assumptions in which that average is above zero.
| Added | Base | Median (5th to 95th percentile) | Pays |
{T4}

- **Change control** paid in {P_C}% of runs, and in {A_C}% it paid whatever it was combined with. It costs a few hours a year. Its gain is modest, a median of C${M_C}k, and shrinks if few changes are announced.
- **Home-made alarms** paid in {P_A}% of runs and gained more, a median of C${M_A}k. How long silent faults would stay hidden and how often feeds break decided how much.
- **A quarterly review** was close to an even bet, paying in {P_R}% of runs. On its own it was worth having in {P_R0}%, but alarms do much of the same work.
- **The tool instead of home-made alarms** paid in {P_TA}% of runs. The difference was mostly its cost (Section 5.4).
- **A second person** paid on average in only {P_P}% of runs (Section 5.5).

### 5.3 When a review pays

FIG fig3-when-a-review-and-a-tool-pay || Two choices in every run of the joint test, for three models worth C$40,000 a year each. Left: the gain from adding a quarterly review to home-made alarms and change control, against the days a silent fault takes to show by itself. Right: the gain from a tool instead of home-made alarms, both with change control, against the tool's extra yearly cost in price and alarm hours. || Two scatter charts with one dot per run. Left: below about 60 days nearly all dots lie below zero; above 120 days most lie above zero, up to about 20 thousand dollars a year. Right: the dots fall from upper left to lower right; most lie above zero when the tool costs no more than home-made alarms and nearly all lie below zero when it costs over 10 thousand dollars a year more. ||

A plant with alarms and change control has to decide whether to review its models as well. The answer turned on how long a silent fault takes to show by itself (Figure 3, left). When that was under 60 days, adding a review paid in {RV1}% of runs; from 120 to 200 days it paid in {RV3}%, and above 200 days in {RV4}%. Home-made alarms that lapse more often also favour a review, because a review is how the lapse is found: if they stopped working once a year, instead of once in five, the review added C${LAPR}k a year (Table 5).

No published figure for this delay was found, and it surely differs between models. A soft sensor is contradicted by the next lab result, while a maintenance model that has gone blind may look healthy until a machine fails. A plant can judge it by asking, for each model, how it would find out.

### 5.4 Buy a tool or build alarms?

With equal alarm hours, the tool with change control was C${D_TC}k a year behind home-made alarms with change control in the base case and ahead in {P_TC}% of the joint runs. The two do nearly the same job, so cost decides (Figure 3, right). If the tool were free and as quick to set up, it would lead by C${FREE}k. A plant that already has a historian with alarm functions, or can spread a tool over many models, may already be there. A plant with three models and no such system can start with home-made alarms and lose little.

TABLE Net value under changed assumptions. || C$ thousand a year, base case with one change, {NRUN} plants, three models worth C$40,000 a year each. AC: home-made alarms and change control. R: quarterly review. P: second person.
| Case | Repairs only | Review only | Alarms only | AC | AC + R | Tool + change control | AC + P |
{T5}

### 5.5 A second person is insurance

In the base case, {DR_AC} of plants with alarms and change control dropped at least one model in three years, always while the engineer's post was empty. A runbook and a second trained person removed that risk in the model. They cost 40 hours a year per model, or 120 for the plant, and lowered the mean net value by C${D_P}k a year. What they buy is protection from a bad outcome. In the worst twentieth of plants, net value fell below C${P05_AC}k a year without them and C${P05_ACP}k with them; in the worst hundredth, below C${P01_AC}k and C${P01_ACP}k. Whether that is worth the premium depends on how badly the plant would be hurt by losing a model.

### 5.6 How much a model must be worth

FIG fig4-which-policy-pays-best || Share of {NJ} sets of assumptions in which each group of policies has the highest net value, by the value of each model. || Five stacked bars for models worth 5, 10, 20, 40 and 80 thousand dollars a year. At 5 thousand, making no repairs is best in 95% of runs, and at 10 thousand in 57%. At 20 thousand no group exceeds 27%: home-made alarms with change control 27%, change control without alarms 21%, upkeep without change control 18%, no repairs 11%, repairs only 11%, tool with change control 8%. At 40 thousand, home-made alarms with change control is best in 44%, the tool with change control in 17%, a policy with a second person in 14%. At 80 thousand these three have 38%, 23% and 33%. ||

What a model is worth decides how much upkeep it deserves (Figure 4). At C$5,000 a year each, repairs cost more than they returned: the best policy in {B5}% of runs was to make none and switch each model off when it failed. At C$10,000 that was still best in {B10}%. At C$20,000 the answer was open. At C$40,000 the best policy included change control in {H40C}% of runs and alarms, home-made or bought, in {H40A}%. At C$80,000 a second person began to pay for itself, and the best policy included one in {H80P}% of runs.

## Discussion

### 6.1 What it means for a small plant

CALLOUT For a plant model worth about C$40,000 a year or more, add it to change control and put freshness and range alarms on its inputs; in this simulation both usually earned their keep. Add a quarterly review if a silent fault could stay hidden for more than about four months. Choose between a tool and home-made alarms on cost. For a model worth C$5,000 a year, do not pay for repairs: use it until it fails, then switch it off.

Three points follow. First, look for the hidden fault. A feed that stops the output gets noticed; a model that keeps running on last week's data does not. Published guidance on production models recommends checks on whether input data is arriving and within its expected range [@breck]. Second, change control is a habit, not software. Most plants already review changes to equipment and recipes; the step is to add one question, which models does this touch? Third, stop looking for the best policy. Several sensible ones came within a few thousand dollars of each other, and the gap between them was smaller than the gap between any of them and repairs only.

### 6.2 Upkeep tasks by model

The predictive maintenance model learns from failures, which are rare, so its performance cannot be checked often against labels; its inputs must be watched instead, and every repair logged with its cause [@a2]. The inspection classifier is sensitive to the station: any change to lighting, camera, lens or fixture should be followed by a check of the false-reject rate on fresh good parts, and every reject photographed [@a3]. The soft sensor gets a new label with every lab result, so it can correct its own bias and flag a growing error [@a4, @kadlec]. The bias update hides a drifting instrument as well as correcting for it, so the correction needs a limit, and an alarm when the limit is reached should send someone to check the instrument.

### 6.3 A starting kit

These can be built in a historian's alarm system, a spreadsheet or a few lines of code:

- **Freshness.** An alarm when a model's newest input is older than it should be, and an output that is blanked or flagged until the input returns.
- **Range.** An alarm when an input leaves the range it had in training [@breck], or when its average over a day moves by more than its usual spread. Statistical tests that compare recent inputs with the training data are a fuller version [@rabanser].
- **Change control.** One line on the change form asking which models the change touches. Most models need data from after a change before they can be refitted, so plan to suspend the model, or run it beside the old method, from the day of the change until it has been refitted and checked.
- **Check and roll back.** Test every refit on recent data before it goes live, and keep the previous version.
- **Test the alarms.** Pull a feed on purpose now and then to see that the alarm still works. A home-made alarm that has quietly stopped is worse than none, because the plant relies on it.

Set the alarm limits with care: too many false alarms lead engineers to silence or ignore them [@shankar].

### 6.4 Safety, security and governance

None of these models should serve as a safeguard or stand in for an interlock, whatever its upkeep. This paper counts faults in dollars only; a wrong value can also harm quality or safety. A soft sensor used in closed-loop control needs limits on its output and a fallback, to the last good lab value or to manual, when its inputs are stale.

Models in a plant run on or beside operational technology, and their upkeep touches it: data feeds cross from the control network to wherever the model runs, and updates are one of the ways feeds break. The NIST guide to operational technology security recommends separating the control network from business networks, controlling remote access and testing changes before applying them [@nist80082]; a model's data path belongs under the same rules. The NIST AI Risk Management Framework asks that the risks of an AI system be mapped and managed in the context of its use, with someone accountable [@airmf]. For a small plant that can be one page for each model: what it does, who looks after it, what data it uses, how it is checked, and what the plant does if it fails. Process models such as CRISP-ML(Q) and descriptions of machine learning operations give fuller versions [@studer, @kreuzberger].

### 6.5 Limitations

- **Assumptions, not measurements.** The fault rates, delays, catch rates, hours and the rules for dropping a model are assumptions, and no published counts were found for most of them. A few can be compared with data. One departure in five years is close to the quit rate in US manufacturing, 1.6% of workers a month in 2024, or about 19% a year [@jolts]. In tests on 32 data sets, 91% of the pairings of model and data set lost accuracy over time [@vela], but on historical data, not in plants. More than 90% of nuclear plant sensors stay within calibration over about 18 months [@ramuhalli], which suggests that the base drift rate, one in two years, may be high for a model with few inputs.
- **Structure built in.** A check can only make a fault noticed sooner, so the order of value kept follows from the set-up. The findings are about whether that value exceeds its cost.
- **Policies on paper.** Reviews are assumed to happen, alarms to be answered and refits to succeed, even while the engineer's post is empty.
- **Simple effects.** All three models are worth the same and meet the same fault rates; faults on different models are independent, though one network change can break three feeds at once. The effects taken from papers A3 and A4 come from altered or simulated data. Alarm hours stand for false alarms, which real drift tests raise [@lu, @rabanser].
- **Illustrative costs.** Hours and prices are illustrative, and the cost of building the models is not counted.

### 6.6 A practical sequence

- Write down what each model is worth a year. If it is a few thousand dollars, use it until it fails.
- For each model, ask how the plant would find out if it were wrong, and how long that would take.
- Add the models to change control.
- Build the freshness alarm, then the range alarm, starting with the model that would stay wrong longest.
- Review models quarterly where a silent fault could stay hidden for months.
- Decide whether losing a model for months would hurt enough to pay for a runbook and a second trained person.
- Log every fault: when it began, when it was noticed and what it cost. After a year, replace the assumptions in this paper with the plant's own numbers.

## Conclusions

This paper simulated 25 ways of looking after three plant models over three years and varied all {NIN} of its inputs together.

- No single policy won. For models worth C$40,000 a year each, home-made alarms with change control, the same with a quarterly review, and a monitoring tool with change control were nearly level.
- Two kinds of upkeep usually paid whatever they were combined with: change control, in {P_C}% of runs, and home-made alarms, in {P_A}%.
- A quarterly review on top of them paid mainly when silent faults would otherwise stay hidden for more than about four months. A tool instead of home-made alarms was a question of cost.
- A second trained person lowered the average net value and protected against the worst outcomes: insurance, not profit.
- A model worth C$5,000 a year was not worth repairing.

These results describe the model and its assumptions, not measured plants. The model is available for download so that a plant can enter its own values.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Four of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""

_B = {k: v[0] for k, v in _RJ["inputs"].items()}; _SH = _RJ["shares"]; _Jt = _RJ["joint"]; _PR = _RJ["pairs"]; _BL = _RJ["blocks"]; _VR = _RJ["variants"]
_f2 = lambda x: f"{x:.2f}".replace("-", "−")
_n0 = lambda x: f"{100 * x:.0f}"
_pc = lambda x: _n0(x) + "%"
_k1 = lambda x: f"{x / 1000:.1f}".replace("-", "−")
_k0 = lambda x: f"{x / 1000:.0f}".replace("-", "−")
_slow = "Slower repairs for 180 days"
_T1 = "\n".join([
    f"| Data feed breaks, output stops | {_B['rate_feed'] * _B['loud_share']:.1f} | 0 | 0 | 0 |",
    f"| Data feed breaks, model runs on stale data | {_B['rate_feed'] * (1 - _B['loud_share']):.1f} | {_f2(_B['stale'])} | {_f2(_B['ins_stale'])} | {_f2(_B['stale'])} |",
    f"| Instrument or camera swapped or moved | {_B['rate_swap']:.1f} | {_f2(_B['pdm_swap'])} | {_f2(_B['ins_moved'])}* | {_f2(_B['soft_swap'])}* |",
    f"| Input drifts slowly (share after 90 days) | {_B['rate_drift']:.1f} | {_f2(_B['pdm_drift'])} | {_f2(_B['ins_light'])}* | {_f2(_B['soft_drift'])}* |",
    f"| Process, product or station changes | {_B['rate_change']:.1f} | {_f2(_B['pdm_change'])} | {_f2(_B['ins_light'])}* | {_f2(_B['soft_change'])} |",
    f"| Engineer leaves | {_B['rate_leave']:.1f} (plant) | {_slow} | {_slow} | {_slow} |"])
_NM = {"RETIRE": "No repairs, switch off when it fails", "0": "Repairs only", "R": "Review", "C": "Change control", "A": "Home-made alarms", "AC": "Home-made alarms, change control",
       "RAC": "Home-made alarms, change control, review", "TC": "Tool, change control", "ACP": "Home-made alarms, change control, second person", "RTCP": "Tool, change control, review, second person"}
_T3 = "\n".join(f"| {lab} | {_pc(_R[p]['value'])} | {_pc(_Jt['value'][p][1])} ({_n0(_Jt['value'][p][0])} to {_pc(_Jt['value'][p][2])}) | {_R[p]['hours']:.0f} | {_k1(_R[p]['net'])} | {_k0(_Jt['net'][p][1])} ({_k0(_Jt['net'][p][0])} to {_k0(_Jt['net'][p][2])}) | {'under 1%' if _Jt['best']['40000'][p] < .005 else _pc(_Jt['best']['40000'][p])} |" for p, lab in _NM.items())
_T4 = "\n".join(f"| {lab} | {_k1(_BL[b]['base'])} | {_k1(_BL[b]['q'][1])} ({_k1(_BL[b]['q'][0])} to {_k1(_BL[b]['q'][2])}) | {_pc(_BL[b]['positive'])} |" for b, lab in (
    ("alarms", "Home-made alarms, against none"), ("tool", "Tool, against no alarms"), ("tool_over_alarms", "Tool, against home-made alarms"), ("change", "Change control"), ("review", "Quarterly review"), ("person", "Second person")))
_T5 = "\n".join(f"| {lab} | " + " | ".join(_k1(v[p]) for p in ("0", "R", "A", "AC", "RAC", "TC", "ACP")) + " |" for lab, v in _VR.items())
def _drv():                                               # mean days until a swap is noticed with a review: the earlier of a review that catches it and its consequences
    g = np.random.default_rng(1); n = 400000
    return float(np.minimum(g.uniform(0, 91, n) + 91.0 * (g.geometric(_B["review_catch"], n) - 1), g.exponential(_B["det_silent"], n)).mean())
_ex = lambda d: f"{round(40000 * (1 - _B['pdm_swap']) * (d + 7) / 365, -2):,.0f}"
_nb = lambda p: _k1(_R[p]["net"]); _best = lambda v, p: _n0(_Jt["best"][str(v)][p])
_sub = dict(
    T1=_T1, T3=_T3, T4=_T4, T5=_T5, NRUN=f"{_RJ['runs']:,}", NJ=f"{_Jt['draws']:,}", NJR=str(_Jt["plants"]), NIN=str(_Jt["inputs"]), SEMAX=f"{int(np.ceil(_RJ['max_se'] / 50) * 50)}",
    LMIN=_pc(min(_SH["ins_light_each"])), LMAX=_pc(max(_SH["ins_light_each"])), EXF=_pc(_B["pdm_swap"]), EX_AL=_ex(7), DRV=f"{_drv():.0f}", EX_RV=_ex(_drv()), DSIL=f"{_B['det_silent']:.0f}", EX_FG=_ex(_B["det_silent"]),
    V_0=_pc(_R["0"]["value"]), VL_0=_pc(_Jt["value"]["0"][0]), VH_0=_pc(_Jt["value"]["0"][2]), HID_0=_pc(_R["0"]["hidden_share"]),
    N_AC=_nb("AC"), N_RAC=_nb("RAC"), N_TC=_nb("TC"), B_AC=_best(40000, "AC"), B_RAC=_best(40000, "RAC"), B_TC=_best(40000, "TC"),
    P_C=_n0(_BL["change"]["positive"]), A_C=_n0(_BL["change"]["always"]), M_C=_k1(_BL["change"]["q"][1]), P_A=_n0(_BL["alarms"]["positive"]), M_A=_k1(_BL["alarms"]["q"][1]),
    P_R=_n0(_BL["review"]["positive"]), P_R0=_n0(_PR["R - 0"]["positive"]), P_TA=_n0(_BL["tool_over_alarms"]["positive"]), P_P=_n0(_BL["person"]["positive"]),
    RV1=_n0(_Jt["review_by_delay"][0][2]), RV3=_n0(_Jt["review_by_delay"][2][2]), RV4=_n0(_Jt["review_by_delay"][3][2]),
    LAPR=_k1(_VR["Home-made alarms lapse once a year"]["RAC"] - _VR["Home-made alarms lapse once a year"]["AC"]), D_TC=_k1(-_PR["TC - AC"]["base"]), P_TC=_n0(_PR["TC - AC"]["positive"]),
    FREE=_k1(_VR["Tool is free, equal set-up"]["TC"] - _VR["Tool is free, equal set-up"]["AC"]), DR_AC=_pc(_R["AC"]["dropped"]), D_P=_k1(-_PR["ACP - AC"]["base"]),
    P05_AC=_k0(_R["AC"]["p05"]), P05_ACP=_k0(_R["ACP"]["p05"]), P01_AC=_k0(_R["AC"]["p01"]), P01_ACP=_k0(_R["ACP"]["p01"]),
    B5=_best(5000, "RETIRE"), B10=_best(10000, "RETIRE"), H40C=_n0(_Jt["has"]["40000"]["C"]), H40A=_n0(_Jt["has"]["40000"]["A"] + _Jt["has"]["40000"]["T"]), H80P=_n0(_Jt["has"]["80000"]["P"]),
)
for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", _sub[_kk])

ABSTRACT = (
    "Plant AI models can quietly stop helping as data feeds break, instruments are swapped, the process changes and the person who "
    "built them leaves. This paper asks which kinds of upkeep are worth paying for in a small plant. It simulates three years of a plant "
    "running the predictive maintenance, visual inspection and soft sensor models of earlier papers in this series, under every combination "
    "of a quarterly review, home-made alarms or a bought monitoring tool, change control and a second trained person. Few of the needed "
    f"numbers are published, so all {_sub['NIN']} inputs are varied together over {_sub['NJ']} runs. No single policy won. With models worth C$40,000 a year "
    f"each, change control paid in {_sub['P_C']}% of runs and home-made alarms in {_sub['P_A']}%, averaged over whatever else the plant did. Adding a quarterly review "
    "paid mainly when silent faults would otherwise stay hidden for more than about four months. A tool instead of home-made alarms was a "
    "question of cost. A second person lowered the average net value but protected against the worst outcomes. Models worth C$5,000 a year were "
    "not worth repairing: the best policy was to use them until they failed. The results describe the model's assumptions, not "
    "measured plants, and a plant should first ask how it would find out that a model was wrong.")
