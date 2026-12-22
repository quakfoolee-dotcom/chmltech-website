"""Chmltech Online Journal, Vol. 106, Issue 44: Soft Sensors When Lab Samples Are Few
(Draft V3, Dec 17 2026). Paper A4 of the series "AI for smart manufacturing".

A soft sensor estimates a composition from the flows, temperatures and pressures a plant already logs. Compared on the
Tennessee Eastman simulated chemical plant against acting on the last lab result: how many lab results it needs, which model,
and how to keep it right as an instrument drifts.
Model: models/softsensor/ (softsensor_V2.py, results_V2.json, tesim_src/); figures: figure-scripts/softsensor_figs.py (V2).

Changelog
  V1 (Dec 15 2026): first draft.
  V2 (Dec 17 2026): after the red team (model V2).
    - The 4-hour swing of the purge composition disclosed and explained (control-loop response to the feed variation; the
      2-hour turnaround and 8-hour interval work against the last lab result).
    - Fair baseline added: the mean of past lab results; all comparisons and the abstract now made against it.
    - Upset section replaced by high-loss periods over the whole test with false-alarm hours; IDV 2 described as acting on
      the same feed as IDV 8 and as too small to report separately.
    - Bias update weight 0.1 (0.3 as sensitivity); explanation of its no-drift cost corrected (no lab noise in the base case).
    - Lab-error check added; lab frequency compared at a fixed 90 results; Table 3 split into Tables 3 and 4.
    - CUSUM noise scale from cross-validated errors; false retrains without drift reported.
    - Target choice explained with the predictability of all compositions; callout made conditional; worst-case drifting
      input stated; catalyst ageing shown to be too small to test; neural-network gap quantified; glosses added.
    - Figure 1 adds the training mean; Figure 2 uses the mean of past lab results; Figure 3 rescaled and relabelled.
  V3 (Dec 17 2026): after the reference check.
    - Control structure credited to Lyman and Georgakis (1995), its code to Russell, Chiang and Braatz, the subroutine
      version to Xavier and de Seixas, and the Python wrapper to Câmara (tep2py); two references added.
    - Tennessee Eastman Company (not Eastman Chemical); 12 manipulated variables (11 valves and the agitator speed);
      Bathelt sentence reworded; scores described against the analyzer value, not the true composition.
    - PLS "standard method" also cited to Kadlec et al. (2009); bias update "a simple and widely used way", with Quelhas
      and Pinto (2009) cited for its added variance.
    - APA: journal volumes in italics for the self-citations; Page (1954) issue 1-2.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_RJ = json.load(open(os.path.join(_H, "models", "softsensor", "results_V2.json"), encoding="utf-8"))

SLUG = "soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=44,
    title='Soft Sensors When Lab Samples Are Few: How Many Lab Results a Model Needs, and When to Recalibrate It',
    short_title='Soft Sensors When Lab Samples Are Few',
    meta='How many lab results a soft sensor needs to beat the last lab result, and how to keep it right as instruments drift, tested on the Tennessee Eastman plant.',
    keywords=['soft sensor', 'inferential sensor', 'partial least squares', 'Tennessee Eastman process', 'process analytics',
              'model recalibration', 'small and medium-sized enterprises', 'process manufacturing'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal, 106</em>(41).',
           'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'a2': ('Lee, Q. F. (2026). Predictive maintenance when failures are rare: Condition alarms, remaining-life models and fixed intervals compared on cost. <em>Chmltech Online Journal, 106</em>(42).',
           'https://www.chmltech.com/post/predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost'),
    'a3': ('Lee, Q. F. (2026). Visual inspection with few defects: Golden images, anomaly detection and supervised classifiers compared on cost. <em>Chmltech Online Journal, 106</em>(43).',
           'https://www.chmltech.com/post/visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost'),
    'kadlec': ('Kadlec, P., Gabrys, B., &amp; Strandt, S. (2009). Data-driven soft sensors in the process industry. <em>Computers &amp; Chemical Engineering, 33</em>(4), 795–814.',
               'https://doi.org/10.1016/j.compchemeng.2008.12.012'),
    'kadlec2011': ('Kadlec, P., Grbić, R., &amp; Gabrys, B. (2011). Review of adaptation mechanisms for data-driven soft sensors. <em>Computers &amp; Chemical Engineering, 35</em>(1), 1–24.',
                   'https://doi.org/10.1016/j.compchemeng.2010.07.034'),
    'fortuna': ('Fortuna, L., Graziani, S., Rizzo, A., &amp; Xibilia, M. G. (2007). <em>Soft sensors for monitoring and control of industrial processes</em>. Springer.',
                'https://doi.org/10.1007/978-1-84628-480-9'),
    'ge': ('Ge, Z., Song, Z., Ding, S. X., &amp; Huang, B. (2017). Data mining and analytics in the process industry: The role of machine learning. <em>IEEE Access, 5</em>, 20590–20616.',
           'https://doi.org/10.1109/ACCESS.2017.2756872'),
    'downs': ('Downs, J. J., &amp; Vogel, E. F. (1993). A plant-wide industrial process control problem. <em>Computers &amp; Chemical Engineering, 17</em>(3), 245–255.',
              'https://doi.org/10.1016/0098-1354(93)80018-I'),
    'lyman': ('Lyman, P. R., &amp; Georgakis, C. (1995). Plant-wide control of the Tennessee Eastman problem. <em>Computers &amp; Chemical Engineering, 19</em>(3), 321–331.',
              'https://doi.org/10.1016/0098-1354(94)00057-U'),
    'russell': ('Russell, E. L., Chiang, L. H., &amp; Braatz, R. D. (2000). <em>Data-driven methods for fault detection and diagnosis in chemical processes</em>. Springer.',
                'https://doi.org/10.1007/978-1-4471-0409-4'),
    'xavier': ('Xavier, G. M., &amp; de Seixas, J. M. (2018). Fault detection and diagnosis in a chemical process using long short-term memory recurrent neural network. In <em>2018 International Joint Conference on Neural Networks (IJCNN)</em> (pp. 1–8). IEEE.',
               'https://doi.org/10.1109/IJCNN.2018.8489385'),
    'camara': ('Câmara, M. M. (2019). <em>tep2py</em> [Computer software]. GitHub.',
               'https://github.com/camaramm/tep2py'),
    'bathelt': ('Bathelt, A., Ricker, N. L., &amp; Jelali, M. (2015). Revision of the Tennessee Eastman process model. <em>IFAC-PapersOnLine, 48</em>(8), 309–314.',
                'https://doi.org/10.1016/j.ifacol.2015.08.199'),
    'wold': ('Wold, S., Sjöström, M., &amp; Eriksson, L. (2001). PLS-regression: A basic tool of chemometrics. <em>Chemometrics and Intelligent Laboratory Systems, 58</em>(2), 109–130.',
             'https://doi.org/10.1016/S0169-7439(01)00155-1'),
    'quelhas': ('Quelhas, A., &amp; Pinto, J. C. (2009). Soft sensor models: Bias updating revisited. <em>IFAC Proceedings Volumes, 42</em>(11), 679–684.',
                'https://doi.org/10.3182/20090712-4-TR-2008.00110'),
    'friedman': ('Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. <em>The Annals of Statistics, 29</em>(5), 1189–1232.',
                 'https://doi.org/10.1214/aos/1013203451'),
    'page': ('Page, E. S. (1954). Continuous inspection schemes. <em>Biometrika, 41</em>(1–2), 100–115.',
             'https://doi.org/10.1093/biomet/41.1-2.100'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
                  'https://jmlr.org/papers/v12/pedregosa11a.html'),
}

DOWNLOADS = [
    dict(file='soft_sensor_comparison.py', label='Soft sensor comparison model', note='softsensor_V2.py: plant histories, the four estimators, bias update, recalibration rules and all experiments (Python 3 with numpy, scikit-learn and the compiled simulator)'),
    dict(file='chmltech-soft-sensor-model.zip', label='Model package', note='Model, results, README and the Tennessee Eastman simulator source (Fortran, with its licences and the catalyst-ageing change) with build instructions'),
]
DOWNLOADS_BOX = dict(title="Download the soft sensor model", button="Model and simulator",
                     note="Free, no sign-up. Rerun the comparison, change the lab interval or turnaround, or swap in your own historian and lab data.")

BODY = r"""
## Introduction

Many process plants control product quality from the laboratory. A technician draws a sample once a shift, the lab reports a composition, a viscosity or a moisture content some hours later, and the operators adjust the plant on that result until the next one arrives. Between samples, quality is inferred from experience. Online analyzers remove the wait but are costly to buy and maintain, so a small plant has few or none.

A soft sensor, also called an inferential sensor, fills the gap with a model. It estimates the lab value continuously from the flows, temperatures, pressures and valve positions that the control system already logs [@fortuna, @kadlec]. Partial least squares (PLS) regression, which compresses many correlated signals into a few combinations before fitting [@wold], has long been a standard method [@kadlec], and machine-learning methods are now widely proposed [@ge]. Soft sensors also degrade: catalysts age, heat exchangers foul and instruments drift, so every soft sensor needs a rule for keeping it right [@kadlec2011].

The first paper of this series scored soft sensors as a strong first AI project for a process firm with a historian and a lab [@a1]. The second and third papers asked how many failures and how many defect pictures predictive maintenance and visual inspection need [@a2, @a3]. This paper asks the same of soft sensors: how many lab results does a soft sensor need before it beats what a plant can do with the lab alone, which kind of model should a small plant use, and how should the model be kept right as the plant drifts? It answers on a simulated chemical plant, scoring every method by its error against the plant's composition analyzer between lab samples, by how often it shows a period of high product loss, and by how it holds up when an instrument drifts.

## Plant and Data

The Tennessee Eastman process is a simulated chemical plant published by engineers of the Tennessee Eastman Company as a benchmark for process control and monitoring [@downs]. Four gaseous reactants form two liquid products in a reactor, followed by a condenser, a separator, a recycle compressor and a stripper. The simulator reports 41 measurements and 12 manipulated variables (11 valve positions and the agitator speed) and can switch on 20 kinds of disturbance. This study used the Fortran simulator under the multiloop plant-wide control structure of Lyman and Georgakis [@lyman], as implemented by Russell, Chiang and Braatz at the University of Illinois [@russell], in the subroutine version of Xavier and de Seixas [@xavier], called from Python through the open-source tep2py wrapper [@camara] and compiled on a two-core computer. A revised model also exists [@bathelt]; the original was used because a closed-loop version of it runs without MATLAB/Simulink and is distributed under permissive licences.

Three changes made the plant behave more like one that a soft sensor would serve. First, random variation in the composition of the A and C feed (disturbance IDV 8) was left on throughout, so that the plant never sits still. Second, the activity of the catalyst was made to fall slowly, by 3% over the 180 simulated days, a change added for this study; in practice it moved the target by only about {CATSHIFT} mol% between training and test, so it is not a real test of ageing. Third, five one-day steps in the inert content of the same feed (IDV 2) were added to each history, two during the 120 days available for training and three during the test. The simulated plant can shut itself down when pressure runs too high; {SKIPPED} of the {NTRIED} histories simulated did so and were replaced, so that {NHIST} complete 180-day histories were used, each from a different random seed.

The target, the "lab result", was the share of product G in the purge gas (measurement XMEAS 35). The purge vents inert gases and, with them, some product, so this composition is a direct measure of product lost. It was chosen because it is not itself under feedback control and because the plant's logged signals explain it well: a PLS model on all logged records explained {R2_35}% of its variation in the test period. The same check on the product compositions explained only {R2LO}% to {R2HI}% for most of them; the one exception, component E in the product ({R2_38}%), is already under automatic control from its own analyzer. In each history, one lab sample was taken every 8 hours, and its result was known 2 hours later. The inputs were the 22 continuous measurements and 11 valve positions, each averaged over the preceding hour, the kind of data a plant historian holds. The first 120 days of each history were available for training, and the last 60 days were the test.

## Methods

Table 1 lists the methods compared. All use only information available at the time of the estimate.

TABLE The methods compared. || All soft sensors use the hourly averages of 33 logged signals. Lab results arrive 2 hours after sampling.
| Method | What it needs | Estimate between lab results |
| Last lab result | The lab | The most recent lab result received, held until the next |
| Mean of past lab results | The lab | The average of all lab results received so far |
| Partial least squares (PLS) | Logged signals and past lab results | A linear model on a few combinations of the signals; the number of combinations chosen by cross-validation (repeatedly fitting on part of the data and testing on the rest) |
| Gradient-boosted trees | The same | Many small decision trees, each correcting the errors of the ones before [@friedman] |
| Small neural network | The same | One hidden layer of 16 units, with weight penalty |
| Any model with bias update | The same, plus each new lab result | The model's estimate plus a running average of its recent errors |

The models were implemented in scikit-learn [@pedregosa]. Each was trained on the most recent N lab results before the test, for N from 5 to 360. At one result per shift, 45 results are 15 days of history and 360 are 120 days.

**Bias update.** A simple and widely used way to keep a soft sensor right is to correct it each time a lab result arrives [@kadlec2011]. If e<sub>j</sub> is the difference between lab result j and the model's estimate for the same moment, the correction after that result is

TEX b_j = (1 - \lambda)\, b_{j-1} + \lambda\, e_j

and every estimate until the next result is the model's estimate plus b<sub>j</sub>. Eq. (1) is an exponentially weighted average of past errors; λ, the weight given to the newest error, was 0.1, so roughly the last ten results contribute. It costs nothing to run and needs no retraining.

**Recalibration rules.** Two retraining rules were compared with the bias update. The first retrains the model every week on the 90 most recent lab results. The second retrains only when a CUSUM chart, a running sum of the model's standardized lab errors beyond a small allowance [@page], signals a persistent shift:

TEX S_j = \max\left(0,\; S_{j-1} + \frac{e_j}{s} - k\right)

with a matching sum for negative errors, s the standard deviation of the model's cross-validated errors on its training data, k = 0.5 and an alarm when either sum passes 5. Eq. (2) accumulates small errors of one sign and forgets errors that change sign, so it responds to persistent shifts more than to scatter. After an alarm the model is retrained on the 90 most recent lab results. Both retraining rules also keep the bias update.

**Scores.** The main score is the root-mean-square error (RMSE), the typical size of the error in mol%, of each estimate against the plant's analyzer value at every 3-minute record of the 60-day test,

TEX \text{RMSE} = \sqrt{\frac{1}{T}\sum_{t=1}^{T} (\hat{y}_t - y_t)^2}

where ŷ<sub>t</sub> is the estimate and y<sub>t</sub> the analyzer value. Eq. (3) counts every hour between lab samples, which is when a plant runs on an estimate. For product loss, a high-loss limit was set at the level exceeded 5% of the time in the training period (its 95th percentile). A high-loss period is one in which the true one-hour average stays above the limit for at least 30 minutes; each method was scored by the share of these periods its own one-hour average flagged while they lasted, and by its false-alarm hours per day, when it flagged high loss that was not there.

## Evaluation Design

**How many lab results.** For each of the {NHIST} histories, each model was trained on the N most recent lab results before the test, for N = 5, 10, 20, 45, 90, 180 and 360, and scored over the 60 test days, with and without the bias update.

**Lab frequency and lab error.** PLS with the bias update was trained on 90 lab results taken every 4, 8 or 24 hours (15, 30 or 90 days of history) and compared with the two lab-only baselines at the same frequency. In a second check, each lab result was given a random error with a standard deviation of 0.05 or 0.10 mol%, standing in for sampling and testing error.

**Instrument drift.** From day 10 of the test, the logged signal that moved the PLS estimate most per standard deviation, a worst case, was made to read progressively high, reaching three of its standard deviations by day 40 and staying there. That signal turned out to be the stripper pressure (XMEAS 16). The plant itself was unaffected; only the soft sensor's input was wrong, as with a gauge out of calibration. A PLS model trained on 90 lab results was then run with no correction, with the bias update, with weekly retraining and with CUSUM-triggered retraining. The CUSUM rule was also run on the undrifted signals, to count how often it retrains when nothing is wrong.

## Results

### 5.1 What the estimates look like

FIG fig1-one-week || The first week of the test period in one plant history: the analyzer value, the last lab result received, the mean of the training lab results, and the PLS soft sensor with bias update trained on 90 lab results. Dots mark when lab samples were taken; each result was received 2 hours later. || A line chart of product G in the purge gas over seven days. The analyzer value swings between about 4.0 and 5.7 mol% roughly every four hours. The orange step line of the last lab result changes every 8 hours and often sits on the wrong side of the swings. A dashed line marks the training mean, near 4.8. The navy soft-sensor line follows the analyzer closely throughout, including two peaks above the high-loss limit around day 2.6 that the lab result never shows. ||

In this simulated plant the purge composition swings with a period of about {PERIOD} hours (Figure 1). The swing appears only with the feed variation switched on, and its period is set by how the control loops respond to it; the plant runs far more steadily without that variation. Two features of the lab schedule then work against the last lab result. A 2-hour turnaround is about half the period, so a result often arrives when the composition has swung to the other side of its average; and 8 hours is about two periods, so successive samples catch the swing at unrelated points. Acting on the last lab result had an RMSE of {LAB} mol%, worse than using the mean of past lab results ({RUN}). The second baseline is the fair one, and the comparisons below are made against it. The soft sensor followed the swings, with an RMSE of {PLS90B} mol% after 90 lab results.

### 5.2 How many lab results are needed

TABLE Error of each soft sensor by the number of lab results used for training. || RMSE in mol%, mean over {NHIST} plant histories; the range across histories is shown in Figure 2. Mean of past lab results: {RUN}. Last lab result: {LAB}.
| Lab results | 5 | 10 | 20 | 45 | 90 | 180 | 360 |
{T2}

FIG fig2-lab-results-needed || Error of three soft sensors against the number of lab results used to train them, with acting on the last lab result and using the mean of past lab results for comparison. Bands span the plant histories. || A line chart with a logarithmic x-axis from 5 to 360 lab results and RMSE on the y-axis. A dashed orange line at {LAB} marks acting on the last lab result; a dotted line at about {MEAN90} marks using the mean of past lab results. Partial least squares falls from {PLS5} at 5 results to {PLS45} at 45 and {PLS360} at 360; the small neural network is a little higher throughout; gradient-boosted trees start at the mean line, {GBM5}, and reach {GBM360} at 360. ||

A few lab results were enough to do better than the lab alone (Table 2, Figure 2). With only five, PLS had an error of {PLS5} against {RUN} for the mean of past lab results, about {CUT5}% lower, and it was lower in every history, though in one it was only modestly so ({WORST5} against {WORST5M}). With 20 its error was {PLS20}, and from about 45, two weeks of shift samples, it was within {GAP45}% of its error with 360. The small neural network was {MLPLO}% to {MLPHI}% worse than PLS across the range. Gradient-boosted trees needed far more data: with five results they were no better than the mean, and even with 360 their error, {GBM360}, was larger than PLS's with 45.

The ranking follows from the plant. Within its normal operating range the relation between the logged signals and the purge composition is close to linear, which is what PLS assumes; trees approximate a smooth linear relation with many small steps and need many examples to do it well. Plants with strongly nonlinear behaviour, or with several operating modes, can favour the more flexible models [@ge], but a small plant should start with the simple one and ask the others to beat it.

With no drift, the bias update made almost no difference ({PLS90} without, {PLS90B} with, at 90 results). The errors it corrects are not persistent from one lab result to the next 8 hours later, so there is little to correct; with a larger weight (λ = 0.3) it added error ({LAM03}), because each correction then follows errors that have already passed, the added variance that bias updating is known to bring [@quelhas]. Its value appears when something drifts (Section 5.4).

### 5.3 High-loss periods, lab frequency and lab error

TABLE How often each method flagged the {NEXC} high-loss periods in the test periods, and its false alarms. || Soft sensors trained on 90 lab results. A high-loss period: the true one-hour average above the high-loss limit for at least 30 minutes.
| Method | High-loss periods flagged | False-alarm hours per day |
{T3}

The purge composition crossed the high-loss limit {EXCDAY} times a day on average, mostly at the peaks of the swing. The PLS soft sensor flagged {SEEN_PLS}% of these periods with {FA_PLS} false-alarm hours per day (Table 3). The last lab result flagged {SEEN_LAB}%, largely by chance, and raised more false alarms; the mean of past lab results, by its nature, never flagged one. Gradient-boosted trees flagged only about half, because their estimates were smoother than the swings. The one-day feed steps (IDV 2) raised the average loss only slightly, by less than one standard deviation of the swing, so they are not reported separately.

TABLE Error with lab results at different frequencies and with lab error. || RMSE in mol%, mean over {NHIST} plant histories. Frequency: PLS with bias update trained on 90 lab results at that frequency. Lab error: lab result = analyzer value plus random error of the stated standard deviation, at 8-hour sampling.
| Case | Last lab result | Mean of past lab results | PLS with bias update |
{T4}

Sampling more often did not rescue the last lab result (Table 4). Even every 4 hours its error was {F4L}, because the composition moves faster than a 2-hour turnaround plus a 4-hour interval. Trained on the same number of results, the soft sensor did about as well with daily samples as with samples every shift. Lab error raised the soft sensor's error only moderately: with a lab error of 0.10 mol%, a third of the swing's spread, PLS with the bias update had an error of {N10S} against {N10R} for the mean of past results.

### 5.4 When an instrument drifts

TABLE Error over the 60 test days when the stripper pressure reading drifted from day 10 to day 40. || RMSE in mol%, mean over {NHIST} plant histories; PLS trained on 90 lab results. CUSUM retraining fired {NRETRAIN} times per history on average with the drift, and {NFALSE} times without it.
| Rule | RMSE over the test |
{T5}

FIG fig3-drift || Daily error of a PLS soft sensor under four recalibration rules while the stripper pressure reading drifts upward from day 10 to day 40 of the test and then stays off. The last lab result, at about {LAB} throughout, is off the scale. || A line chart of daily RMSE over 60 days. The soft sensor that is never updated starts near 0.07 and climbs steadily from about day 15 to about 0.26 by day 40, where it stays. The bias update, weekly retraining and CUSUM-triggered retraining stay between about 0.07 and 0.09 throughout, with one brief rise of the weekly retraining near day 29. ||

A soft sensor left alone degraded steadily as the instrument drifted (Table 5, Figure 3). By day 40, when the pressure reading was three standard deviations off, its daily error had risen from about {NONE0} to about {NONE40}; over the whole test its RMSE was {DNONE}, against {DBIAS} with the bias update. All three correction rules held the error near its drift-free level. The bias update alone did almost as well as weekly retraining ({DWIN}) and CUSUM-triggered retraining ({DCUSUM}): a slow, steady drift in one input shifts the estimate by a slowly changing offset, which is what a bias update removes. Even the uncorrected soft sensor remained well below the lab-only baselines, because the drift was in one input of 33.

The CUSUM rule retrained about {NRETRAIN} times per history under drift and {NFALSE} times when nothing drifted, so its alarms were mostly genuine once its noise scale came from cross-validated errors rather than from the errors on the training data, which are smaller. Retraining has its place: a bias update corrects an offset but not a change in how the inputs relate to the composition, such as a new catalyst charge, a different feed or a new operating point. Weekly retraining worked equally well here but changes the model every week, which makes its behaviour harder to audit.

## Discussion

### 6.1 What it means for a small plant

CALLOUT If the plant's logged signals carry information about the lab value, a process plant with a historian and a shift lab can build a useful soft sensor from two weeks of lab results. Check that first. Then start with partial least squares, add a bias update from every new lab result, and watch the lab-minus-model errors with a CUSUM chart. Try a more flexible model only when it beats PLS on lab results it has not seen.

The results favour a simple start. A plant that already logs its process signals and samples its product once a shift has, within two or three weeks, enough lab results to train a PLS soft sensor that estimates quality between samples far better than the lab alone can. The model can live in a spreadsheet or a historian's calculation engine; it is a weighted sum of signals. The bias update makes it robust to slow offsets such as an instrument drifting, and it uses the lab results the plant collects anyway.

The comparison with the earlier papers is instructive. Predictive maintenance needed failures that a well-run plant rarely has [@a2], and visual inspection needed pictures of defects [@a3]. A soft sensor's training data, lab results, are produced every shift as part of normal operation. That is why soft sensors are among the AI projects a small process plant can start soonest [@a1], provided the signals explain the quality: here they explained the purge composition well but most product compositions poorly, and that check comes before any model is chosen.

The lab does not go away. It trains the model, corrects it, and is the reference that tells the plant when the model is wrong. What changes is what the lab result is used for: not as the plant's only view of quality for eight hours, but as a check on a continuous estimate.

### 6.2 Limitations

- **A simulated plant with a fast swing.** In this plant the purge composition swings every four hours or so, from the control loops' response to the feed variation. That makes every lab-only method poor and the soft sensor's advantage large. On a plant whose quality changes slowly over days, the lab baselines would do much better and the advantage would be smaller.
- **A target chosen because it is predictable.** The purge composition was chosen because the logged signals explain it; most product compositions in the same plant were explained poorly. The results say what a soft sensor can do when the information is there, not that it usually is.
- **Clean signals and a perfect lab.** The simulator's measurements have small noise and no missing data, and the lab result was the analyzer's value; the lab-error check adds random error but not sampling mistakes or mislabelled times.
- **One kind of drift, and little ageing.** The drift tested was a steady offset in the most influential input, which a bias update handles well. The catalyst ageing moved the target too little to test. Drifts that change the relation between inputs and quality, and sudden changes such as a catalyst change-out, need retraining, which was tested only under the instrument drift.
- **Five histories of one plant.** All results come from five simulated histories of one plant, and two other histories that ended in a shutdown were replaced.

### 6.3 A practical sequence

- Check that the historian logs the relevant signals at a steady rate, and that every lab result has the exact time the sample was drawn.
- Take two to three weeks of lab results and their matching hourly signal averages; fit a PLS model and test it on the following week of lab results before trusting it. If it does not clearly beat the mean of past lab results, the signals do not carry enough information, and a better instrument or analyzer is the answer, not a better model.
- Add a bias update from every new lab result, with a small weight, and plot the lab-minus-model errors on a CUSUM chart; retrain when it signals.
- Keep the lab schedule until the soft sensor has proved itself over a few months, then consider sampling less often.
- Before trying gradient-boosted trees or a neural network, require them to beat PLS on lab results they were not trained on.

## Conclusions

This paper compared soft sensors with lab-only estimates on the Tennessee Eastman simulated plant, with one lab result per shift and a 2-hour turnaround.

- On this plant, whose purge composition swings every four hours or so, acting on the last lab result was worse than using the mean of past lab results, because the result was often out of phase with the swing by the time it arrived.
- A PLS soft sensor trained on five lab results cut the error of the mean of past lab results by about {CUT5}%; from about 45 results, two weeks of shift samples, its error was about a quarter of it.
- PLS beat a small neural network modestly and gradient-boosted trees clearly at every amount of data.
- The soft sensor flagged {SEEN_PLS}% of the high-loss periods with few false alarms; the lab-only methods flagged almost none.
- A slow drift in one instrument raised the daily error of a soft sensor left alone more than threefold; a bias update from each new lab result removed most of the effect, about as well as weekly or CUSUM-triggered retraining.
- For a small process plant whose logged signals explain the lab value, a PLS soft sensor with a bias update and a CUSUM check is a low-cost first AI project, built from data the plant already collects.

The plant is simulated, swings faster than many real ones and was chosen where a soft sensor can work, so these results are a best case. The model and the simulator source are available for download so that a plant can rerun the comparison with its own lab interval and, in time, its own data.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Three of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""

_L = _RJ["learning"]; _NS = _RJ["ns"]
_g = lambda m, n: _L[m][str(n)]["mean"]
_f = lambda x: f"{x:.3f}"
_f2 = lambda x: f"{x:.2f}"
_T2 = "\n".join(f"| {lab} | " + " | ".join(_f(_g(m, n)) for n in _NS) + " |"
                for m, lab in (("PLS", "Partial least squares"), ("PLS+bias", "PLS with bias update"), ("MLP", "Small neural network"),
                               ("GBM", "Gradient-boosted trees")))
_HL = _RJ["high_loss"]
_T3 = "\n".join(f"| {lab} | {100 * _HL[k]['seen_share']:.0f}% | {_HL[k]['false_alarm_h_per_day']:.2f} |"
                for k, lab in (("LAB", "Last lab result"), ("RUNMEAN", "Mean of past lab results"), ("PLS", "PLS"), ("PLS+bias", "PLS with bias update"),
                               ("MLP+bias", "Small neural network with bias update"), ("GBM+bias", "Gradient-boosted trees with bias update")))
_FQ = _RJ["freq"]; _LN = _RJ["lab_noise"]
_T4 = "\n".join([f"| Lab every {h} h | {_f(_FQ[h]['LAB'])} | {_f(_FQ[h]['RUNMEAN'])} | {_f(_FQ[h]['PLS+bias'])} |" for h in ("4", "8", "24")] +
                [f"| Lab error {lab} mol% | {_f(_LN[s]['LAB'])} | {_f(_LN[s]['RUNMEAN'])} | {_f(_LN[s]['PLS+bias'])} |" for s, lab in (("0.05", "0.05"), ("0.1", "0.10"))])
_D = _RJ["drift"]; _DR = _D["rules"]
_T5 = "\n".join(f"| {lab} | {_f(_DR[k])} |" for k, lab in (("LAB", "Last lab result"), ("none", "Soft sensor, never updated"), ("bias", "Bias update after each lab result"),
                                                         ("window", "Weekly retrain on the 90 most recent lab results, with bias update"),
                                                         ("cusum", "Retrain when the CUSUM chart signals, with bias update")))
_tl = _D["timeline"]["none"]
_R2 = _RJ["r2_compositions"]; _r2o = [_R2[k] for k in ("XMEAS37", "XMEAS39", "XMEAS40", "XMEAS41")]
_p5 = _L["PLS"]["5"]["each"]; _m5 = _L["RUNMEAN"]["5"]["each"]; _wi = int(np.argmax(np.array(_p5) / np.array(_m5)))
_words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}
_sub = dict(T2=_T2, T3=_T3, T4=_T4, T5=_T5, NHIST=_words.get(_RJ["histories"], str(_RJ["histories"])),
            SKIPPED=_words.get(_RJ["histories_skipped_shutdown"], str(_RJ["histories_skipped_shutdown"])),
            NTRIED=_words.get(_RJ["histories"] + _RJ["histories_skipped_shutdown"], str(_RJ["histories"] + _RJ["histories_skipped_shutdown"])),
            LAB=_f2(_g("LAB", 90)), RUN=_f2(_g("RUNMEAN", 90)), MEAN90=_f2(_g("MEAN", 90)),
            PERIOD=f"{np.mean(_RJ['period_h']):.1f}", CATSHIFT=f"{abs(np.mean(_RJ['catalyst_shift'])):.2f}",
            R2_35=f"{100 * _R2['XMEAS35']:.0f}", R2_38=f"{100 * _R2['XMEAS38']:.0f}", R2LO=f"{100 * min(_r2o):.0f}", R2HI=f"{100 * max(_r2o):.0f}",
            PLS5=_f(_g("PLS", 5)), PLS20=_f(_g("PLS", 20)), PLS45=_f(_g("PLS", 45)), PLS360=_f(_g("PLS", 360)), PLS90=_f(_g("PLS", 90)),
            PLS90B=_f(_g("PLS+bias", 90)), GBM5=_f(_g("GBM", 5)), GBM360=_f(_g("GBM", 360)),
            CUT5=f"{100 * (1 - _g('PLS', 5) / _g('RUNMEAN', 90)):.0f}", WORST5=_f2(_p5[_wi]), WORST5M=_f2(_m5[_wi]),
            GAP45=f"{100 * (_g('PLS', 45) / _g('PLS', 360) - 1):.0f}",
            MLPLO=f"{min(100 * (_g('MLP', n) / _g('PLS', n) - 1) for n in _NS):.0f}", MLPHI=f"{max(100 * (_g('MLP', n) / _g('PLS', n) - 1) for n in _NS):.0f}",
            LAM03=_f(_LN["0.0"]["PLS+bias0.3"]),
            NEXC=str(_HL["PLS"]["excursions"]), EXCDAY=f"{_HL['PLS']['excursions'] / _RJ['histories'] / _RJ['test_days']:.1f}",
            SEEN_PLS=f"{100 * _HL['PLS']['seen_share']:.0f}", FA_PLS=f"{_HL['PLS']['false_alarm_h_per_day']:.2f}", SEEN_LAB=f"{100 * _HL['LAB']['seen_share']:.0f}",
            F4L=_f(_FQ["4"]["LAB"]), N10S=_f(_LN["0.1"]["PLS+bias"]), N10R=_f(_LN["0.1"]["RUNMEAN"]),
            NONE0=_f2(np.mean(_tl[:10])), NONE40=_f2(np.mean(_tl[38:42])), DNONE=_f(_DR["none"]), DBIAS=_f(_DR["bias"]),
            DWIN=_f(_DR["window"]), DCUSUM=_f(_DR["cusum"]), NRETRAIN=f"{_D['cusum_retrains_mean']:.1f}", NFALSE=f"{_D['cusum_retrains_no_drift_mean']:.1f}")
for _k in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _k + "}", _sub[_k])

ABSTRACT = (
    "Many process plants control quality from a lab sample taken once a shift. A soft sensor estimates the lab value "
    "continuously from the flows, temperatures and pressures the plant already logs. This paper asks how many lab results a "
    "soft sensor needs, which model a small plant should use, and how to keep it right as instruments drift. It uses the "
    "Tennessee Eastman simulated chemical plant with feed variation, a lab result every 8 hours with a 2-hour turnaround, and "
    "the share of product in the purge gas as the target, which the logged signals explain well. The purge composition swings "
    f"every four hours or so, and acting on the last lab result had an error of {_sub['LAB']} mol%, worse than the mean of past lab "
    f"results ({_sub['RUN']}). A partial least squares soft sensor cut the error to {_sub['PLS5']} with five lab results and to "
    f"{_sub['PLS45']} with 45, two weeks of shift samples; a small neural network was modestly worse and gradient-boosted trees "
    f"clearly worse at every amount of data. The soft sensor flagged {_sub['SEEN_PLS']}% of the periods of high product loss with few "
    f"false alarms. When one instrument drifted, an uncorrected soft sensor's error rose to {_sub['DNONE']}, and a simple bias update "
    f"from each new lab result held it at {_sub['DBIAS']}, about as well as retraining. The plant is simulated, swings fast and was "
    "chosen where a soft sensor can work, so these are best cases.")
