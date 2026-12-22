"""Chmltech Online Journal, Vol. 106, Issue 42: Predictive Maintenance When Failures Are Rare
(Draft V2.1, Dec 22 2026). Paper A2 of the series "AI for smart manufacturing".

Five maintenance policies compared on cost on NASA's C-MAPSS run-to-failure data (FD001, FD003): run to failure, a fixed
overhaul interval, a health-indicator alarm with and without recorded failures, and a remaining-useful-life model. The
question for a small plant: how many recorded failures does condition-based maintenance need before it beats a fixed interval?
Model: models/pdm/ (pdm_V2.py, results_V2.json); figures: figure-scripts/pdm_figs.py (V2).

Changelog
  V1 (Dec 14 2026): first draft.
  V2 (Dec 14 2026): after the reference check and red team.
    - Figures renumbered in order of appearance (cost chart Figure 1, one machine Figure 2).
    - Label-free alarm level now set on healthy scores its baseline did not use (pdm_V2); all its numbers updated; its
      explanation now names the calibration problem; its lead-time trend reported.
    - Paired bootstrap 95% intervals for the headline savings; on FD001 the tuned alarm and the model are not clearly different.
    - Recommendation sequence now follows the learning curve (model pays from about 5 failures, tuned alarm from 12 to 20).
    - Censoring (fixed intervals prevent the failures a plant would learn from) discussed, with a limitation.
    - Untested claim about zero-history fixed intervals qualified; one cycle read as one operating week throughout; worked
      example redone for the first paper's fabricator; reconciled with its "a year or more".
    - Figure 4 left now shows the saving against the fixed interval (roughly flat), not against run to failure.
    - Monitoring-cost break-even added; best-case framing made two-sided; lead-time conclusion made conditional.
    - Minor: cost-optimized fixed interval; alarm vs maintenance times in Figure 2; held-out median wording; age-only
      benchmark baseline; lead-time noise; Table 3 note; download note; glosses and one callout; Eq. (3) wording.
    - References: C-MAPSS repository entry, Nowlan report details, Barlow initials, Heimes wording.
  V2.1 (Dec 22 2026): issue number removed from the Pedregosa et al. entry (the journal gives volume and pages only).
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "pdm")
_R = json.load(open(os.path.join(_M, "results_V2.json"), encoding="utf-8"))
_F1 = json.load(open(os.path.join(_M, "fig2_example_V2.json"), encoding="utf-8"))

SLUG = "predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=42,
    title='Predictive Maintenance When Failures Are Rare: Condition Alarms, Remaining-Life Models and Fixed Intervals Compared on Cost',
    short_title='Predictive Maintenance When Failures Are Rare',
    meta='How many recorded failures does predictive maintenance need before it beats a fixed overhaul interval? Five policies compared on cost on NASA run-to-failure data.',
    keywords=['predictive maintenance', 'condition-based maintenance', 'remaining useful life', 'health indicator',
              'preventive maintenance', 'C-MAPSS', 'small and medium-sized enterprises', 'maintenance cost'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

_m1, _m3 = _R["FD001"]["main"], _R["FD003"]["main"]
_DQ = _R["FD001"]["data_quantity"]
_ns = sorted(int(n) for n in _DQ)
_f = lambda x: f"{x:.1f}"
_pc = lambda a, b: f"{100 * (1 - a / b):.0f}"      # saving of a against b, %


def _first_n(policy, frac):
    """Smallest number of recorded failures at which `policy` beats the fixed interval in at least `frac` of paired runs."""
    for n in _ns:
        if _DQ[str(n)]["beats_fixed"][policy] >= frac: return n
    return None


ABSTRACT = "{ABS}"

REFS = {
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal</em>, 106(41).',
           'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'jardine': ('Jardine, A. K. S., Lin, D., &amp; Banjevic, D. (2006). A review on machinery diagnostics and prognostics implementing condition-based maintenance. <em>Mechanical Systems and Signal Processing, 20</em>(7), 1483–1510.',
                'https://doi.org/10.1016/j.ymssp.2005.09.012'),
    'nowlan': ('Nowlan, F. S., &amp; Heap, H. F. (1978). <em>Reliability-centered maintenance</em> (Report No. AD-A066579). United Airlines; U.S. Department of Defense.',
               'https://apps.dtic.mil/sti/citations/ADA066579'),
    'zonta': ('Zonta, T., da Costa, C. A., da Rosa Righi, R., de Lima, M. J., da Trindade, E. S., &amp; Li, G. P. (2020). Predictive maintenance in the Industry 4.0: A systematic literature review. <em>Computers &amp; Industrial Engineering, 150</em>, 106889.',
              'https://doi.org/10.1016/j.cie.2020.106889'),
    'carvalho': ('Carvalho, T. P., Soares, F. A. A. M. N., Vita, R., Francisco, R. da P., Basto, J. P., &amp; Alcalá, S. G. S. (2019). A systematic literature review of machine learning methods applied to predictive maintenance. <em>Computers &amp; Industrial Engineering, 137</em>, 106024.',
                 'https://doi.org/10.1016/j.cie.2019.106024'),
    'lei': ('Lei, Y., Li, N., Guo, L., Li, N., Yan, T., &amp; Lin, J. (2018). Machinery health prognostics: A systematic review from data acquisition to RUL prediction. <em>Mechanical Systems and Signal Processing, 104</em>, 799–834.',
            'https://doi.org/10.1016/j.ymssp.2017.11.016'),
    'saxena': ('Saxena, A., Goebel, K., Simon, D., &amp; Eklund, N. (2008). Damage propagation modeling for aircraft engine run-to-failure simulation. In <em>2008 International Conference on Prognostics and Health Management</em> (pp. 1–9). IEEE.',
               'https://doi.org/10.1109/PHM.2008.4711414'),
    'cmapss': ('Saxena, A., &amp; Goebel, K. (2008). <em>Turbofan engine degradation simulation data set</em> [Data set]. NASA Prognostics Data Repository, NASA Ames Research Center.',
               'https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/'),
    'ramasso': ('Ramasso, E., &amp; Saxena, A. (2014). Performance benchmarking and analysis of prognostic methods for CMAPSS datasets. <em>International Journal of Prognostics and Health Management, 5</em>(2).',
                'https://doi.org/10.36001/ijphm.2014.v5i2.2236'),
    'iso17359': ('International Organization for Standardization. (2018). <em>Condition monitoring and diagnostics of machines — General guidelines</em> (ISO Standard No. 17359:2018).',
                 'https://www.iso.org/standard/71194.html'),
    'barlow': ('Barlow, R. E., &amp; Hunter, L. C. (1960). Optimum preventive maintenance policies. <em>Operations Research, 8</em>(1), 90–100.',
               'https://doi.org/10.1287/opre.8.1.90'),
    'ledoit': ('Ledoit, O., &amp; Wolf, M. (2004). A well-conditioned estimator for large-dimensional covariance matrices. <em>Journal of Multivariate Analysis, 88</em>(2), 365–411.',
               'https://doi.org/10.1016/S0047-259X(03)00096-4'),
    'friedman': ('Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. <em>The Annals of Statistics, 29</em>(5), 1189–1232.',
                 'https://doi.org/10.1214/aos/1013203451'),
    'heimes': ('Heimes, F. O. (2008). Recurrent neural networks for remaining useful life estimation. In <em>2008 International Conference on Prognostics and Health Management</em> (pp. 1–6). IEEE.',
               'https://doi.org/10.1109/PHM.2008.4711422'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
                  'https://jmlr.org/papers/v12/pedregosa11a.html'),
}

DOWNLOADS = [
    dict(file='predictive_maintenance_policies.py', label='Policy comparison model', note='pdm_V2.py: the five policies, cost scoring and all experiments (Python 3 with numpy, pandas, scikit-learn). Needs the NASA C-MAPSS files, included in the package'),
    dict(file='chmltech-predictive-maintenance-model.zip', label='Model package', note='Model, results, README and the NASA C-MAPSS files used'),
]
DOWNLOADS_BOX = dict(title="Download the maintenance policy model", button="Model and results",
                     note="Free, no sign-up. Rerun the comparison, change the cost of a failure or the lead time, or adapt it to your own machine history.")

BODY = r"""
## Introduction

Most small plants maintain their machines in one of two ways. They run equipment until it breaks and then repair it, or they service it at fixed intervals set by the manufacturer's manual or by experience. Both have well-known costs. Running to failure turns every breakdown into an unplanned stop, often with secondary damage, overtime and rush shipping of parts. Fixed intervals avoid most failures but throw away the useful life left in parts that would have run much longer, and they still miss the machines that fail early. Reliability studies in airline maintenance found that most components did not show the steady wear-out with age on which fixed overhaul intervals depend [@nowlan].

Condition-based maintenance promises a third way: watch the machine and act when its condition says so. Its machinery, condition monitoring, diagnostics and prognostics, is well described in the research literature [@jardine, @lei], and machine learning has become a common way of turning sensor data into a maintenance decision [@carvalho, @zonta]. ISO 17359 sets out the general procedure for setting up a condition monitoring program [@iso17359]. What the literature rarely answers is the question a small plant must answer first: how much history does it need before a model does better than the fixed interval it already runs?

The first paper of this series scored predictive maintenance against the data a firm already has [@a1]. For its example metal fabricator the use case was blocked, because the shop had no condition data and no dated record of failures; for the other two firms it was not blocked but was not among the projects they should start with. This paper puts numbers on the fabricator's gap. It compares five maintenance policies on a public run-to-failure data set, scores every policy on maintenance cost rather than prediction accuracy, and asks how many recorded failures each policy needs before it pays.

The contributions are three. First, a like-for-like cost comparison of run to failure, a fixed interval, two forms of condition alarm and a remaining-useful-life model, under the same lead time and cost assumptions, with uncertainty intervals. Second, a learning curve that shows how the cost of each policy falls as recorded failures accumulate. Third, a downloadable model that a plant can rerun with its own cost of failure and lead time.

## Data

NASA's C-MAPSS data sets simulate a fleet of turbofan engines, each starting with a different amount of unknown wear and running until a fault grows to failure, with 21 sensor readings recorded every operating cycle [@saxena, @cmapss]. They are a standard benchmark for prognostics, used in more than seventy publications by 2014 [@ramasso]. This paper uses two of the four subsets: FD001, with one operating condition and one fault mode, and FD003, with one operating condition and two fault modes. Each training subset holds 100 engines run to failure. In FD001 the engines lasted from {L1MIN} to {L1MAX} cycles (median {L1MED}); in FD003 from {L3MIN} to {L3MAX} (median {L3MED}). That spread, a coefficient of variation (the spread of lives relative to their average) of {CV1}% and {CV3}%, is what makes a fixed interval costly: an interval short enough to catch the early failures retires most machines long before they need it.

The engines stand in for a small fleet of similar machines, such as a set of compressors, pumps or press brakes. This paper reads one cycle as about one operating week, so that a median life of about {L1MED} cycles is a little under four years, the five-cycle lead time below is five weeks and the longest lead time tested, 30 cycles, is about seven months. Only the ratios matter to the results; the mapping is there to make the examples concrete. The stand-in has limits that Section 6 discusses: the data are simulated, every engine fails in one or two well-defined ways, and degradation is gradual and recorded by sensors that already exist. Fourteen of the 21 sensors vary in these subsets and were used; the others are constant.

## Maintenance Policies

Table 1 summarizes the five policies. Each decides, at every cycle, using only data up to that cycle.

TABLE The five maintenance policies, the history each needs and its decision rule. || All condition policies act on a value that must stay past its threshold for three cycles in a row, to avoid acting on a single noisy reading.
| Policy | History needed | Decision rule |
| Run to failure | None | No maintenance until the machine fails |
| Fixed interval | Failure ages of similar machines | Overhaul at age T, with T chosen to minimize cost over the recorded failure ages |
| Health alarm, no failures used | Healthy data from commissioning only | Alarm when the health indicator passes the 99.5th percentile of its healthy values |
| Health alarm, tuned on failures | Healthy data and recorded failures | Alarm when the health indicator passes a level chosen to minimize cost on the recorded failures |
| Remaining-life model | Full sensor histories up to recorded failures | Act when the model's estimate of remaining life falls to a level chosen to minimize cost |

**Fixed interval.** The classical age-replacement policy overhauls a machine at age T or at failure, whichever comes first [@barlow]. With failure costing C<sub>f</sub> and a planned overhaul C<sub>p</sub>, the long-run cost per operating cycle for an interval T is

TEX g(T) = \frac{C_p\, P(L > T) + C_f\, P(L \le T)}{E[\min(L, T)]}

where L is a machine's life. T is chosen to minimize Eq. (1) over the failure ages in the training data, so the policy needs nothing but dates of past failures. It is a cost-optimized interval estimated from those failures, not the best interval in hindsight.

**Health indicator.** Each machine's sensors are smoothed over ten cycles and compared with the same machine's own first 30 cycles, treated as its healthy commissioning baseline. (C-MAPSS engines start with some unknown wear, so "healthy" here means "as commissioned".) The distance from that baseline is a Mahalanobis distance, a distance that allows for how much each sensor normally varies and how the sensors move together:

TEX h_t = \sqrt{(\mathbf{x}_t - \boldsymbol{\mu}_0)^\top \mathbf{S}^{-1} (\mathbf{x}_t - \boldsymbol{\mu}_0)}

Eq. (2) measures how far a machine has moved from its own healthy state: x<sub>t</sub> holds the smoothed, scaled sensor values at cycle t, μ<sub>0</sub> the machine's own baseline, and S the covariance of healthy deviations pooled over the training machines, estimated with Ledoit-Wolf shrinkage, a correction that keeps the estimate stable with few observations [@ledoit]. The indicator needs no failures at all. Its weak point is the alarm level. Without failures, the only defensible level is a statistical one, here the 99.5th percentile of healthy scores. Those scores must come from cycles that were not used to form the baseline, or the level comes out too low: here they are the 20 cycles after each reference machine's baseline, taken from every machine available, failed or not. With failures, the level can instead be tuned to minimize cost. Both versions are tested.

**Remaining-life model.** A gradient-boosted tree model [@friedman], implemented in scikit-learn [@pedregosa], estimates remaining useful life from the smoothed sensor values, their recent slopes and the machine's age. A gradient-boosted model adds up many small decision trees, each correcting the errors of the ones before. Following the capped target introduced for the PHM 2008 challenge version of these data [@heimes], remaining life is capped at 125 cycles, so that the model is not asked to tell a new machine from a nearly new one. The plant acts when the estimate falls to a threshold tuned to minimize cost. To keep the threshold honest, it is tuned on estimates made by models that did not see the machines being scored (out-of-fold estimates, made within the training set by models trained without those machines).

**Lead time and cost.** A condition alarm leads to maintenance five cycles later, the time to order parts and schedule the stop; if the machine fails first, the failure counts. A fixed overhaul is planned in advance and has no lead time. A planned job costs 1 unit and a failure 5 units in the base case, covering downtime, damage and expediting. Each policy is scored on its long-run cost per 1,000 operating cycles over the machines it did not see during set-up,

TEX \text{cost rate} = 1000 \times \frac{\sum_i c_i}{\sum_i \tau_i}

where c<sub>i</sub> is 1 for a planned job on machine i or the failure-cost ratio (5 in the base case) for a failure, and τ<sub>i</sub> the cycles it ran before maintenance or failure. Eq. (3) is the same long-run cost rate as Eq. (1), measured on machines the policy did not see. Cost per operating cycle, not the number of failures, is the fair score: a policy that overhauls every machine at half its life prevents all failures and still wastes half the fleet's life. The cost of monitoring itself is left out of Eq. (3) and taken up in Section 6.

## Evaluation Design

**Main comparison.** The 100 engines of each subset were split into five groups. Each policy was set up on four groups and scored on the fifth, in turn, so that every engine is scored once by a policy that never saw it. Uncertainty in the savings was estimated with a paired bootstrap: the scored engines were resampled with replacement 2,000 times, with every policy kept on the same resampled engines, and the 2.5th and 97.5th percentiles of each saving give a 95% interval.

**How many failures are needed.** For FD001, 20 engines were held out for scoring, and each policy was set up from n engines of the remaining 80, for n from 2 to 80. Each of these n engines is a full sensor history from commissioning to failure. Small n were drawn six times, and the whole procedure was repeated over four different held-out sets, giving {DQRUNS} runs for each n below 80. For every run, the fixed interval, the tuned health alarm and the remaining-life model were set up from the same n failures and scored on the same held-out engines, so that their costs can be compared run by run. The label-free alarm needs no failures, so its healthy data came from all 80 machines in every run, as a plant's would come from all its machines.

**Sensitivity.** The main comparison was repeated with the cost of a failure from 2 to 20 times a planned job, and with lead times from 0 to 30 cycles.

**Check on the model.** As a check that the remaining-life model is a reasonable one, it was trained on all 100 FD001 training engines and scored on the official FD001 test set, where each engine's record stops some time before failure.

## Results

### 5.1 The five policies compared

TABLE Cost of each policy with all training failures available (cost of failure = 5, lead time = 5 cycles). || Cost per 1,000 operating cycles, lower is better. Unused life: average cycles left on a machine maintained before failure. Five-fold cross-validation over 100 engines per subset.
| Policy | FD001 cost | FD001 failures prevented | FD001 unused life | FD003 cost | FD003 failures prevented | FD003 unused life |
{T2}

FIG fig1-cost-by-policy || Long-run cost of each maintenance policy on FD001 and FD003 with all training failures available, with the share of failures prevented and the average useful life left unused. || Two bar charts of cost per 1,000 operating cycles for five policies. In FD001: run to failure {C1RTF}, fixed interval {C1FIX}, health alarm with no failures used {C1HI0}, health alarm tuned on failures {C1HI}, remaining-life model {C1RUL}. In FD003: {C3RTF}, {C3FIX}, {C3HI0}, {C3HI} and {C3RUL}. Above each bar, the share of failures prevented and the average unused life. ||

With a full history of failures, condition-based maintenance won clearly (Table 2, Figure 1). On FD001 the remaining-life model cost {C1RUL} per 1,000 cycles, {S1RF}% less than the cost-optimized fixed interval (95% interval {B1RF}) and {S1RR}% less than running to failure. On FD003, with two fault modes, it cost {C3RUL} against {C3FIX}, {S3RF}% less (95% interval {B3RF}). The tuned health alarm also beat the fixed interval on both subsets, by {S1HF}% ({B1HF}) and {S3HF}% ({B3HF}).

Between the two condition policies the picture differs by subset. On FD001, with one fault mode, the tuned alarm cost {C1HI} against the model's {C1RUL}, and the interval for the model's saving over the alarm, {B1RH}, includes zero: on these data the two are not clearly different. On FD003, with two fault modes, the model was clearly better, {S3RH}% cheaper than the tuned alarm (95% interval {B3RH}). A single alarm level on a single indicator struggles when machines can fail in more than one way; a model that reads the sensors separately does not.

The difference from the fixed interval lies in the unused life, not in failures prevented. All three planned policies prevented nearly every failure. The fixed interval did so by overhauling machines a long way short of their lives, {U1FIX} cycles on average on FD001, because it had to cover the early failures. The remaining-life model acted on each machine close to its own end, leaving {U1RUL} cycles unused.

The health alarm set without any failures did worse than the fixed interval. It prevented every failure but left {U1HI0} cycles of unused life on FD001 and cost {C1HI0}, {S1H0F}% more than the fixed interval (95% interval {B1H0F} more). On FD003 it cost {C3HI0} against {C3FIX}, a smaller gap that the bootstrap cannot separate from zero ({B3H0F} more). Two things push it early. A level set from the healthy scatter answers the question "is this machine different from new?", which every machine soon is; the level that matters, "is this machine close to failing?", cannot be read from healthy data. And the level is sensitive to how it is calibrated: set on healthy scores that had also formed the baseline, the level comes out too low, and on FD001 that error alone raised the cost to 17.6. Raising the level from the 99.5th to the 99.9th percentile reduced the cost only to {C1HI0Q999}; a level of twice the 99.9th percentile brought it to {C1HI0Q2}, {HI0Q2CMP} the fixed interval. But that last level was picked after seeing the results, which no plant can do; it shows how arbitrary the choice is without failures to calibrate it.

### 5.2 One machine

FIG fig2-one-machine || One held-out FD001 engine, the median-life engine of a 20-engine held-out set ({F1LIFE} cycles), with the health indicator and its two alarm levels (top) and the remaining-life model's estimate (bottom). Vertical lines mark when the fixed overhaul is due, when each condition policy raises its alarm and when the machine fails; the condition policies' maintenance follows their alarms by the 5-cycle lead time. || Two line charts sharing an x-axis of machine age in cycles. The top chart shows the health indicator rising slowly and then steeply towards failure at cycle {F1LIFE}, with a dotted low alarm level from healthy data and a dashed higher level tuned on failures. The bottom chart shows the true remaining life (capped at 125) and the model's estimate, which follows it down to the action threshold. Vertical lines mark the fixed overhaul at cycle {F1FIX}, the untuned alarm at cycle {F1HI0}, the tuned alarm at cycle {F1HI} and the model's alarm at cycle {F1RUL}. ||

Figure 2 shows why. For this engine the untuned alarm fired at cycle {F1HI0}, when the indicator first rose clearly above its healthy scatter; the fixed interval overhauled the engine at cycle {F1FIX}; the tuned alarm fired at cycle {F1HI}; and the remaining-life model raised its alarm at cycle {F1RUL}, with maintenance five cycles later, before the failure at cycle {F1LIFE}. Across the FD001 fleet the untuned alarm fired at a median of {HI0MEDPCT}% of a machine's life. The indicator itself is informative. What the plant lacks without failures is a calibrated sense of how high is too high.

### 5.3 How many failures are needed

TABLE Cost of each policy by the number of machine histories run to failure, with condition data, used to set it up (FD001), and the share of paired runs in which each condition policy cost less than the fixed interval set up from the same failures. || Mean cost per 1,000 operating cycles; 24 runs per row (4 at 80 failures, where the whole pool is used). Run to failure costs {DQRTF} throughout; the health alarm with no failures used, set from the healthy data of all 80 pool machines, costs {DQHI0} on average.
| Recorded failures | Fixed interval | Health alarm, tuned | Remaining-life model | Tuned alarm beats fixed | Model beats fixed |
{T3}

FIG fig3-failures-needed || Cost of the fixed interval, the tuned health alarm and the remaining-life model as the number of machine histories run to failure used to set them up grows (FD001). Lines are means over the runs; bands span the 10th to 90th percentile across different training sets. || Line chart with a logarithmic x-axis of recorded failures from 2 to 80 and cost per 1,000 cycles on the y-axis. All three policies get cheaper and more consistent as failures accumulate. The remaining-life model falls from about {DQRUL2} at 2 failures to about {DQRUL20} at 20; the tuned alarm from about {DQHI2} to {DQHI20}; the fixed interval from about {DQFIX2} to {DQFIX20}. A dashed line at {DQRTF} marks run to failure. The bands are wide below 5 failures and narrow above 20. ||

The learning curves in Table 3 and Figure 3 answer the paper's question. Every policy that uses failures got cheaper as failures accumulated, the fixed interval included, because a fixed interval set from two failure ages is a guess too. With two or three failures the remaining-life model was cheaper than the fixed interval on average but not reliably: it beat the fixed interval set from the same failures in only {BRUL2}% of runs at two failures. From {NRUL80} recorded failures it beat the fixed interval in at least 80% of runs, and by about 20 failures it was within {GAP20}% of the cost it reached with 80. The tuned health alarm needed more. At three failures it was only marginally cheaper than the fixed interval on average and won in {BHI3}% of runs; it reached 80% of runs only between 12 and 20 failures ({BHI12}% at 12, {BHI20}% at 20), because its single alarm level is easily mis-set from a few examples. With 24 runs per row, these shares are themselves uncertain by several points. The label-free alarm cost between {DQHI0LO} and {DQHI0HI} whatever the count, since it uses no failures. That was slightly less than a fixed interval set from the same runs' two or three failures ({DQFIX2} and {DQFIX3}), but more than one set from five or more: with no failure history, a carefully calibrated label-free alarm is a fair alternative to a guessed interval, but not to an interval set from a real failure log.

Each "recorded failure" here is a machine followed from commissioning to failure with its condition data. A plant will collect these more slowly than the counts suggest, for two reasons. The first is fleet size. Take the fabricator of the first paper with three press brakes, and read a cycle as a working week, so that each machine lasts about four years if left to run. The three would fail about once every 16 months between them: five failures of one kind would take six to seven years and twenty more than 25. A plant with twelve similar pumps would reach five in under two years and twenty in about seven. The first paper's estimate that predictive maintenance needs a year or more of condition data and dated repairs was optimistic for a shop with only a few machines of one kind. The second reason is censoring. A plant that runs a fixed interval prevents most of the failures it would learn from: here the fixed interval prevented {P1FIX}% of them. Most of its records will be overhauls before failure, which reliability engineers count as suspensions, lives known only to exceed the overhaul age, rather than as failures. Suspensions still inform the interval through standard reliability fitting, and the as-found condition at each overhaul can help set an alarm level, but they do not give a remaining-life model the end-of-life histories it learns from. For most small plants, the practical routes to enough histories are pooling them across sites or with the equipment maker, and starting the record now.

### 5.4 Cost of failure and lead time

FIG fig4-cost-ratio-and-lead-time || Left: saving of the tuned health alarm and the remaining-life model against the fixed interval as the cost of a failure rises from 2 to 20 times a planned job (FD001). Right: cost of each policy as the lead time from alarm to maintenance rises from 0 to 30 cycles; the fixed interval is planned in advance and has no lead time. || Two line charts. Left: savings against the fixed interval for the tuned health alarm and the remaining-life model across failure-cost ratios of 2 to 20; the remaining-life model saves {RF2}% at a ratio of 2, {RF5}% at 5 and {RF20}% at 20. Right: costs against lead time for the label-free alarm, the fixed interval, the tuned alarm and the remaining-life model; the label-free alarm falls from {LEAD0HI0} to {LEAD30HI0} as lead time grows, and the tuned alarm and the model stay well below the fixed interval up to 30 cycles. ||

Against the fixed interval, the remaining-life model's saving stayed roughly constant as the cost of a failure changed (Figure 4, left): {RF2}% at a ratio of 2, {RF5}% at 5 and {RF20}% at 20. Against running to failure the saving rose from {RAT2}% to {RAT20}%, but that rise is mechanical, since the cost of running to failure grows in direct proportion to the cost of a failure. The ranking of the three planned policies did not change across the range.

Lead time cost little on these data (Figure 4, right): with 30 cycles between alarm and maintenance, about {LEADPCT}% of a median life, the remaining-life model cost {LEAD30RUL} against {LEAD0RUL} with no lead time, because its threshold was re-tuned for the longer lead and it simply acted earlier. Differences of up to about 0.3 between lead times are within run-to-run noise. This tolerance reflects the data: C-MAPSS engines give long, smooth warning before failure, and machines with short or abrupt warning would not allow it. The label-free alarm got cheaper as lead time grew, from {LEAD0HI0} with no lead time to {LEAD30HI0} at 30 cycles, a sign that it fires too early: delaying its maintenance only recovers life it had thrown away.

### 5.5 Check on the remaining-life model

On the official FD001 test set the model's estimates of remaining life had a root-mean-square error of {RMSE} cycles (mean absolute error {MAE}). A baseline that always predicts the average remaining life scored {RMSEC}, and one that predicts remaining life from the machine's age alone scored {RMSEA}. The model is clearly better than both and sits within the range of results reported for these data [@ramasso], but it was not tuned for this benchmark, and specialized prognostic methods may do better. The benchmark is a sanity check only: its error is dominated by early-life estimates that do not affect the maintenance decision. A better model would be expected to narrow the unused life further, but lower prediction error does not guarantee lower maintenance cost.

## Discussion

### 6.1 What it means for a small plant

The results support a staged approach. A condition alarm set without failures is not a substitute for a fixed interval; on these data it cost more. A fixed interval needs failure ages too, and one set from the manufacturer's manual or from experience, which this study did not evaluate, is the realistic starting point for a plant with no history. What a plant can do from day one is collect: the condition signals the machines already produce, and a dated record of every failure, overhaul and repair, with the failure mode and the as-found condition written down. That record is what turns a health indicator from "different from new" into "close to failing".

CALLOUT Start a failure log and keep condition data now. On these data a remaining-life model paid off against a fixed interval from about five recorded failures of one kind, a tuned health alarm from 12 to 20. An alarm set without failures did no better than a fixed interval set from two or three failures.

On these data the remaining-life model was the better choice from about five failures: it was cheaper than the tuned alarm on average at every count from three failures up and beat the fixed interval more often. The tuned health alarm still has a case for plants without data staff. It is simple to compute, needs no labels to build and is easy to explain, and on the one-fault-mode data its cost was not clearly different from the model's once 80 failures were available. A plant may reasonably choose it first for those reasons, accepting that it needs more failures to tune reliably and does worse when machines fail in more than one way.

The saving has to pay for the monitoring. On FD001 the remaining-life model saved {SAVE1} planned-job costs per 1,000 machine-cycles against the fixed interval. Read as weeks, that is about {SAVEYR} of a planned job per machine per year: if a planned overhaul costs $10,000, about ${SAVEUSD} per machine per year. Sensors, data storage and someone to keep the model running must cost less than that, per machine, before condition-based maintenance pays. Where the signals already exist in a controller or historian, that bar is easy to clear; where new sensors are needed on a few machines, it may not be.

### 6.2 Limitations

- **The data are simulated.** C-MAPSS engines degrade smoothly and monotonically along one or two fault paths that the sensors capture well, with long warning before failure. That favours condition-based policies, but it also favours the fixed interval, which works best when lives cluster around a predictable wear-out age; the reliability studies cited in the introduction found most real components do not behave that way [@nowlan]. Real machines have more failure modes, sudden failures with no warning, maintenance actions that reset wear part-way, and sensors that drift or drop out. The costs here are therefore best cases for both age-based and condition-based policies against random failure behaviour, and the learning curves are likely to need more failures in practice.
- **Complete run-to-failure histories.** Each failure in the learning curve comes with full condition data from commissioning. A plant running a fixed interval records mostly suspensions, which this study did not model.
- **Identical machines.** The 100 engines are of one type. A small plant's machines often differ in make, age and duty, which reduces how much one machine's failures tell about another's.
- **One cost model.** Failures and planned jobs have fixed costs here, and the cost of monitoring and model upkeep is excluded. In a plant, the cost of a failure depends on when it happens, on what the machine was making and on spares on hand.
- **Perfect maintenance.** A planned job or a repair is assumed to return the machine to new. Partial repairs may favour condition-based policies, since they track the machine's actual state, but they also disturb the health indicator's baseline.
- **Thresholds tuned on the training failures.** Tuning on few failures overfits, which is part of what the learning curves show. A plant should re-tune as failures accumulate and keep a fixed interval as a backstop until the condition policy has proved itself on its own machines.

### 6.3 A practical sequence

- Start a failure log now: date, machine, failure mode, parts replaced, as-found condition, hours or cycles since the last overhaul. Record overhauls before failure as well as failures.
- Collect the condition signals the machines already produce, at a steady rate, with each machine's first weeks after an overhaul kept as its healthy baseline.
- Set the fixed interval from the manufacturer's guidance and the failure log, using the cost of a failure against a planned job, and re-set it as the log grows.
- Once about five failures of one kind are recorded, with condition data, build a remaining-life model or, where simplicity matters more, a health indicator with a tuned alarm level; run it alongside the fixed interval and judge it on maintenance cost, not on prediction error.
- Where the plant's own machines will not produce enough failures, pool histories across sites or ask the equipment maker for theirs.

## Conclusions

This paper compared five maintenance policies on cost on NASA's C-MAPSS run-to-failure data and asked how many recorded failures condition-based maintenance needs before it beats a fixed interval.

- With a full failure history, a remaining-life model cost {S1RF}% less than a cost-optimized fixed interval on FD001 (95% interval {B1RF}) and {S3RF}% less on FD003 ({B3RF}). The saving came from acting close to each machine's own end of life, not from preventing more failures.
- A health alarm tuned on recorded failures also beat the fixed interval. On one fault mode it was not clearly different from the model; on two fault modes the model was clearly better.
- A health alarm set without any failures cost more than a fixed interval set from the full history (clearly on FD001, marginally on FD003), because an alarm level read from healthy data fires as soon as a machine differs from new, and its cost depended heavily on how the level was calibrated. It matched only a fixed interval set from two or three failures.
- With two or three recorded failures, condition policies were unreliable. The remaining-life model beat a fixed interval set from the same failures in at least 80% of runs from {NRUL80} failures; the tuned alarm only between 12 and 20.
- Against the fixed interval the model's saving stayed roughly constant across failure costs, and on data with long, smooth warning periods, lead times of up to 30 cycles cost little.
- For a small plant, the first step is not a model but a record: dated failures and overhauls with their modes, and the condition signals the machines already produce. Few machines of one kind, and the failures a fixed interval prevents, make pooling histories the realistic route.

The data are simulated and favourable to both age-based and condition-based policies, so these numbers are best cases. The model is available for download so that a plant can rerun the comparison with its own costs and, in time, its own machines.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. One of the references is the author's own paper in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""


def _row(p, nm):
    a, b = _m1[p], _m3[p]
    return f"| {nm} | {a['rate']:.2f} | {100 * a['prevented']:.0f}% | {a['unused_mean']:.0f} | {b['rate']:.2f} | {100 * b['prevented']:.0f}% | {b['unused_mean']:.0f} |"


_T2 = "\n".join(_row(p, nm) for p, nm in (("RTF", "Run to failure"), ("FIXED", "Fixed interval"), ("HI-0", "Health alarm, no failures used"),
                                            ("HI", "Health alarm, tuned on failures"), ("RUL", "Remaining-life model")))
_T3 = "\n".join(f"| {n} | {_DQ[str(n)]['FIXED']['mean']:.2f} | {_DQ[str(n)]['HI']['mean']:.2f} | {_DQ[str(n)]['RUL']['mean']:.2f} | "
                f"{100 * _DQ[str(n)]['beats_fixed']['HI']:.0f}% | {100 * _DQ[str(n)]['beats_fixed']['RUL']:.0f}% |" for n in _ns)
_RS = _R["FD001"]["ratio_sweep"]; _LS = _R["FD001"]["lead_sweep"]; _b = _R["benchmark_FD001"]
_l1, _l3 = _R["FD001"]["life"], _R["FD003"]["life"]
_sub = dict(
    T2=_T2, T3=_T3,
    L1MIN=str(_l1["min"]), L1MAX=str(_l1["max"]), L1MED=f"{_l1['median']:.0f}", L3MIN=str(_l3["min"]), L3MAX=str(_l3["max"]), L3MED=f"{_l3['median']:.0f}",
    CV1=f"{100 * _l1['cv']:.0f}", CV3=f"{100 * _l3['cv']:.0f}",
    C1RTF=_f(_m1["RTF"]["rate"]), C1FIX=_f(_m1["FIXED"]["rate"]), C1HI0=_f(_m1["HI-0"]["rate"]), C1HI=_f(_m1["HI"]["rate"]), C1RUL=_f(_m1["RUL"]["rate"]),
    C3RTF=_f(_m3["RTF"]["rate"]), C3FIX=_f(_m3["FIXED"]["rate"]), C3HI0=_f(_m3["HI-0"]["rate"]), C3HI=_f(_m3["HI"]["rate"]), C3RUL=_f(_m3["RUL"]["rate"]),
    C1HI0Q999=_f(_m1["HI-0 q0.999"]["rate"]), C1HI0Q2=_f(_m1["HI-0 q2"]["rate"]),
    S1RF=_pc(_m1["RUL"]["rate"], _m1["FIXED"]["rate"]), S1RR=_pc(_m1["RUL"]["rate"], _m1["RTF"]["rate"]), S3RF=_pc(_m3["RUL"]["rate"], _m3["FIXED"]["rate"]),
    U1FIX=f"{_m1['FIXED']['unused_mean']:.0f}", U1RUL=f"{_m1['RUL']['unused_mean']:.0f}", U1HI0=f"{_m1['HI-0']['unused_mean']:.0f}",
    HIGAP=f"{100 * (_m1['HI']['rate'] / _m1['RUL']['rate'] - 1):.0f}",
    F1LIFE=str(_F1["life"]), F1FIX=f"{_F1['fixed']:.0f}", F1HI0=f"{_F1['hi0']:.0f}", F1HI=f"{_F1['hi']:.0f}", F1RUL=f"{_F1['rul']:.0f}",
    DQRUNS=str(_DQ[str(_ns[0])]["FIXED"]["runs"]), DQRTF=_f(_DQ[str(_ns[0])]["RTF"]["mean"]),
    DQHI0A=_f(_DQ["2"]["HI-0"]["mean"]), DQHI0B=_f(_DQ["80"]["HI-0"]["mean"]),
    DQRUL2=_f(_DQ["2"]["RUL"]["mean"]), DQRUL20=_f(_DQ["20"]["RUL"]["mean"]), DQHI2=_f(_DQ["2"]["HI"]["mean"]), DQHI20=_f(_DQ["20"]["HI"]["mean"]),
    DQFIX2=_f(_DQ["2"]["FIXED"]["mean"]), DQFIX20=_f(_DQ["20"]["FIXED"]["mean"]),
    BRUL2=f"{100 * _DQ['2']['beats_fixed']['RUL']:.0f}",
    NRUL80=str(_first_n("RUL", 0.8)), NHI80=str(_first_n("HI", 0.8)),
    GAP20=f"{100 * (_DQ['20']['RUL']['mean'] / _DQ['80']['RUL']['mean'] - 1):.0f}",
    RAT2=_pc(_RS["2"]["RUL"], _RS["2"]["RTF"]), RAT20=_pc(_RS["20"]["RUL"], _RS["20"]["RTF"]),
    LEAD30RUL=f"{_LS['30']['RUL']:.2f}", LEAD0RUL=f"{_LS['0']['RUL']:.2f}", LEADPCT=f"{100 * 30 / _l1['median']:.0f}",
    RMSE=f"{_b['rmse']:.1f}", MAE=f"{_b['mae']:.1f}", RMSEC=f"{_b['rmse_constant_baseline']:.1f}",
)
_bs1, _bs3 = _m1["bootstrap"], _m3["bootstrap"]
_ci = lambda d, k: f"{100 * d[k]['lo']:.0f}% to {100 * d[k]['hi']:.0f}%"
_pt = lambda d, k: f"{100 * d[k]['point']:.0f}"
_save1 = _m1["FIXED"]["rate"] - _m1["RUL"]["rate"]
_sub.update(
    B1RF=_ci(_bs1, "RUL_vs_FIXED"), B3RF=_ci(_bs3, "RUL_vs_FIXED"), B1HF=_ci(_bs1, "HI_vs_FIXED"), B3HF=_ci(_bs3, "HI_vs_FIXED"),
    B1RH=_ci(_bs1, "RUL_vs_HI"), B3RH=_ci(_bs3, "RUL_vs_HI"),
    S1HF=_pt(_bs1, "HI_vs_FIXED"), S3HF=_pt(_bs3, "HI_vs_FIXED"), S3RH=_pt(_bs3, "RUL_vs_HI"),
    S1H0F=f"{100 * (_m1['HI-0']['rate'] / _m1['FIXED']['rate'] - 1):.0f}",
    HI0Q2CMP=("below" if _m1["HI-0 q2"]["rate"] < _m1["FIXED"]["rate"] - 0.2 else "close to"),
    HI0MEDPCT=f"{100 * _F1['hi0_median_frac']:.0f}",
    P1FIX=f"{100 * _m1['FIXED']['prevented']:.0f}",
    DQHI0=_f(sum(_DQ[str(n)]["HI-0"]["mean"] for n in _ns) / len(_ns)),
    BHI3=f"{100 * _DQ['3']['beats_fixed']['HI']:.0f}", BHI12=f"{100 * _DQ['12']['beats_fixed']['HI']:.0f}", BHI20=f"{100 * _DQ['20']['beats_fixed']['HI']:.0f}",
    RF2=_pc(_RS["2"]["RUL"], _RS["2"]["FIXED"]), RF5=_pc(_RS["5"]["RUL"], _RS["5"]["FIXED"]), RF20=_pc(_RS["20"]["RUL"], _RS["20"]["FIXED"]),
    LEAD0HI0=_f(_LS["0"]["HI-0"]), LEAD30HI0=_f(_LS["30"]["HI-0"]),
    RMSEA=f"{_b['rmse_age_only_baseline']:.1f}", DQFIX3=_f(_DQ["3"]["FIXED"]["mean"]),
    DQHI0LO=_f(min(_DQ[str(n)]["HI-0"]["mean"] for n in _ns)), DQHI0HI=_f(max(_DQ[str(n)]["HI-0"]["mean"] for n in _ns)),
    B1H0F=f"{-100 * _bs1['HI-0_vs_FIXED']['hi']:.0f}% to {-100 * _bs1['HI-0_vs_FIXED']['lo']:.0f}%",
    B3H0F=f"{-100 * _bs3['HI-0_vs_FIXED']['hi']:.0f}% to {-100 * _bs3['HI-0_vs_FIXED']['lo']:.0f}%",
    SAVE1=f"{_save1:.2f}", SAVEYR=f"{_save1 * 52 / 1000:.2f}", SAVEUSD=f"{round(_save1 * 52 / 1000 * 10000, -2):,.0f}",
)
for _k, _v in _sub.items(): BODY = BODY.replace("{" + _k + "}", _v)

ABSTRACT = (
    "Small plants usually maintain machines at fixed intervals or run them to failure, and predictive maintenance "
    "needs a failure history that most of them lack. This paper compares five maintenance policies on cost rather than prediction accuracy, using NASA's "
    "simulated C-MAPSS turbofan run-to-failure data (FD001 and FD003, 100 engines each): run to failure, a fixed "
    "interval set from recorded failure ages, a health-indicator alarm set without failures, the same alarm tuned on recorded "
    "failures, and a gradient-boosted remaining-useful-life model. With a planned job costing 1, a failure 5 and a five-cycle "
    f"lead time from alarm to maintenance, the remaining-life model cost {_sub['S1RF']}% less than a cost-optimized fixed interval on FD001 "
    f"and {_sub['S3RF']}% less on FD003, by acting close to each machine's own end of life. The alarm set without failures cost more "
    "than the fixed interval (clearly on FD001, marginally on FD003), because an alarm level read from healthy data fires as soon as a machine differs from new. A learning "
    "curve over 2 to 80 recorded failures showed the remaining-life model beating a fixed interval set from the same failures in "
    f"at least 80% of runs from {_sub['NRUL80']} failures, and the tuned alarm only from 12 to 20. Few machines of one kind, and the "
    "failures a fixed interval prevents, mean most small plants will collect such histories slowly. The first step is a dated "
    "failure log and the condition signals the machines already produce. The data are simulated and favourable to prediction, so "
    "the savings are best cases.")
