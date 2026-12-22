"""Chmltech Online Journal, Vol. 106, Issue 46: Bayesian Optimization or Designed Experiments?
(Draft V3, Dec 19 2026). Paper A5 of the series "AI for smart manufacturing".

Tuning a four-variable recipe for an exothermic batch reaction with limited cooling: one factor at a time, classical designed
experiments with a response surface, random search, and Bayesian optimization with and without a safety model, compared on
the share of the possible gain captured per trial batch and on unsafe batches run.
Model: models/recipeopt/ (recipeopt_V3.py, results_V3.json); figures: figure-scripts/recipeopt_figs.py (V3).

Changelog
  V1 (Dec 19 2026): first draft.
  V2 (Dec 19 2026): after the red team and the reference check (model V2).
    - Interlock trips a batch at setpoint + 10 K (no simulated runaway); "unsafe" becomes "tripped"; the safety model is
      described as a guide, not a protection layer.
    - Adoption needs a trial batch within 90% of cooling capacity and a thermal safety check (calorimetry stand-in); the
      best recipe obeys the same check and is scored on independent draws; the plant keeps its current recipe otherwise.
    - Every method watches the measured peak cooling use; the safe Bayesian method models it.
    - Three campaigns per plant with paired bootstrap intervals; OFAT factor order randomized; Bayesian methods all start
      near the current recipe, with full-range starts reported (new Section 5.3 and Figure 4); sequential designed
      experiments added; fractional factorial dropped; Evaluation Design section added (section numbering fixed).
    - Findings rewritten: the safe Bayesian method now leads clearly; one-factor and sequential methods are as safe but stall
      along the coupled cooling limit; plain Bayesian optimization trips many batches.
    - References: Box and Wilson pages 1-38 and description of their method; Shields et al. claim narrowed to their
      benchmark; Czitrom/Montgomery citations adjusted; Frey et al. (2003) added; Gelbart "adapted from", Sui for the
      filter; Jones cited at Eq. (2); limitation on many settings hedged and cited to Shahriari.
  V3 (Dec 19 2026): after the second red team (model V3).
    - No oracle: the keep-current decision uses the method's own estimate against the current recipe's known average;
      disclosed in Section 2 and Evaluation Design; share of campaigns ending below the current recipe reported.
    - Bayesian optimization with the 90% rule added (plain BO ignores the cooling readings, now said so); sequential
      designs with a cooling model added; full-range plain BO dropped; Table 2 note corrected.
    - Safety wording corrected: one factor at a time and sequential designs trip fewer batches than the safe Bayesian
      method; share of campaigns with any trip reported; "without stepping over it" and "kept the search safe" removed.
    - Current recipe no longer placed on the cooling limit (Section 2, Figure 1 with the limit at the current feed);
      best recipe at the top of the feed range on most plants; thermal check scoped to normal operation, with the
      loss-of-cooling limitation (adiabatic rise 114 to 183 K); planned interlock demands treated as a change.
    - Mean paired differences labelled as means; Evaluation Design wording fixed (expected profit, draws not used by any
      method, best recipe on the 90% line); cooling reading capped at 100%; garbled 5.1 sentence rewritten; Frey
      sentence qualified; trip cost scope stated; Figure 3 end values labelled.
  V3.1 (Dec 21 2026): renumbered Issue 46 (Issue 45 is the published model-families review); no content change.
  V3.2 (Dec 21 2026): after the V3 reference check. Myers, Montgomery and Anderson-Cook (2016) added for steepest ascent
      subject to a constraint (Table 2); Frey sentence reworded (strong interactions also favour adaptive OFAT; their
      evidence is unconstrained); loss-of-cooling wording made precise (MTSR against decomposition onset and its TMRad);
      note that Gelbart's incumbent is the best model mean.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_RJ = json.load(open(os.path.join(_H, "models", "recipeopt", "results_V3.json"), encoding="utf-8"))
_M = _RJ["methods"]

SLUG = "bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=46,
    title='Bayesian Optimization or Designed Experiments? Tuning a Batch Recipe with Few Trials and a Runaway Limit',
    short_title='Bayesian Optimization or Designed Experiments?',
    meta='How many trial batches each way of tuning a recipe needs, and how many it trips, on a simulated exothermic batch reactor with a cooling limit.',
    keywords=['Bayesian optimization', 'design of experiments', 'response surface', 'recipe optimization', 'batch reactor',
              'thermal runaway', 'Gaussian process', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal, 106</em>(41).',
           'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'a4': ('Lee, Q. F. (2026). Soft sensors when lab samples are few: How many lab results a model needs, and when to recalibrate it. <em>Chmltech Online Journal, 106</em>(44).',
           'https://www.chmltech.com/post/soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it'),
    'czitrom': ('Czitrom, V. (1999). One-factor-at-a-time versus designed experiments. <em>The American Statistician, 53</em>(2), 126–131.',
                'https://doi.org/10.1080/00031305.1999.10474445'),
    'box': ('Box, G. E. P., &amp; Wilson, K. B. (1951). On the experimental attainment of optimum conditions. <em>Journal of the Royal Statistical Society: Series B (Methodological), 13</em>(1), 1–38.',
            'https://doi.org/10.1111/j.2517-6161.1951.tb00067.x'),
    'montgomery': ('Montgomery, D. C. (2017). <em>Design and analysis of experiments</em> (9th ed.). Wiley.', ''),
    'frey': ('Frey, D. D., Engelhardt, F., &amp; Greitzer, E. M. (2003). A role for "one-factor-at-a-time" experimentation in parameter design. <em>Research in Engineering Design, 14</em>(2), 65–74.',
             'https://doi.org/10.1007/s00163-002-0026-9'),
    'jones': ('Jones, D. R., Schonlau, M., &amp; Welch, W. J. (1998). Efficient global optimization of expensive black-box functions. <em>Journal of Global Optimization, 13</em>(4), 455–492.',
              'https://doi.org/10.1023/A:1008306431147'),
    'shahriari': ('Shahriari, B., Swersky, K., Wang, Z., Adams, R. P., &amp; de Freitas, N. (2016). Taking the human out of the loop: A review of Bayesian optimization. <em>Proceedings of the IEEE, 104</em>(1), 148–175.',
                  'https://doi.org/10.1109/JPROC.2015.2494218'),
    'rasmussen': ('Rasmussen, C. E., &amp; Williams, C. K. I. (2006). <em>Gaussian processes for machine learning</em>. MIT Press.',
                  'https://gaussianprocess.org/gpml/'),
    'shields': ('Shields, B. J., Stevens, J., Li, J., Parasram, M., Damani, F., Alvarado, J. I. M., Janey, J. M., Adams, R. P., &amp; Doyle, A. G. (2021). Bayesian reaction optimization as a tool for chemical synthesis. <em>Nature, 590</em>(7844), 89–96.',
                'https://doi.org/10.1038/s41586-021-03213-y'),
    'gelbart': ('Gelbart, M. A., Snoek, J., &amp; Adams, R. P. (2014). Bayesian optimization with unknown constraints. In <em>Proceedings of the Thirtieth Conference on Uncertainty in Artificial Intelligence</em> (pp. 250–259). AUAI Press.',
                'https://arxiv.org/abs/1403.5607'),
    'sui': ('Sui, Y., Gotovos, A., Burdick, J., &amp; Krause, A. (2015). Safe exploration for optimization with Gaussian processes. In <em>Proceedings of the 32nd International Conference on Machine Learning</em> (pp. 997–1005). PMLR.',
            'https://proceedings.mlr.press/v37/sui15.html'),
    'stoessel': ('Stoessel, F. (2008). <em>Thermal safety of chemical processes: Risk assessment and process design</em>. Wiley-VCH.',
                 'https://doi.org/10.1002/9783527621606'),
    'fogler': ('Fogler, H. S. (2016). <em>Elements of chemical reaction engineering</em> (5th ed.). Prentice Hall.', ''),
    'myers': ('Myers, R. H., Montgomery, D. C., &amp; Anderson-Cook, C. M. (2016). <em>Response surface methodology: Process and product optimization using designed experiments</em> (4th ed.). Wiley.', ''),
    'mckay': ('McKay, M. D., Beckman, R. J., &amp; Conover, W. J. (1979). A comparison of three methods for selecting values of input variables in the analysis of output from a computer code. <em>Technometrics, 21</em>(2), 239–245.',
              'https://doi.org/10.2307/1268522'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
                  'https://jmlr.org/papers/v12/pedregosa11a.html'),
}

DOWNLOADS = [
    dict(file='recipe_tuning_comparison.py', label='Recipe tuning comparison model', note='recipeopt_V3.py: the batch reactor with its interlock and thermal check, the search methods, scoring and all experiments (Python 3 with numpy, scipy and scikit-learn)'),
    dict(file='chmltech-recipe-tuning-model.zip', label='Model package', note='Model, results and README'),
]
DOWNLOADS_BOX = dict(title="Download the recipe tuning model", button="Model and results",
                     note="Free, no sign-up. Change the reactor, the costs or the safety limit, or swap the simulator for your own trial results.")

BODY = r"""
## Introduction

When a process plant wants a better recipe, it runs trial batches. An engineer changes the temperature, the catalyst charge, the feed concentration or the batch time, runs the batch, waits for the lab, and decides what to try next. Each trial costs a batch of material and a slot of reactor time, and in an exothermic process a badly chosen trial can do worse than waste product: if the reaction releases heat faster than the jacket can remove it, the temperature runs away, and only an interlock or relief system stops it [@stoessel].

Many engineers still tune recipes one factor at a time, changing one setting while holding the others [@czitrom]. Statisticians have long argued for designed experiments instead, which change several factors together in a planned pattern and fit a model of the response [@czitrom, @montgomery]. The response-surface method of Box and Wilson climbs towards better conditions in steps, fitting simple models to small designs and moving uphill by steepest ascent, and fits a quadratic surface, using the composite designs they introduced, only near the optimum [@box]. Bayesian optimization is the newer alternative. It fits a statistical model, usually a Gaussian process [@rasmussen], to the trials so far and chooses each next trial to balance trying promising settings against learning about uncertain ones [@jones, @shahriari]. In a benchmark on a palladium-catalysed reaction, Shields and colleagues found that Bayesian optimization reached high-yielding conditions in fewer experiments on average than expert chemists and engineers, and more consistently [@shields]. Versions that model a safety constraint alongside the goal have been proposed [@gelbart, @sui].

The first paper of this series scored process optimization as a valuable but data-hungry project for a small process firm [@a1], and the fourth showed that the data a plant already logs can estimate quality between lab samples [@a4]. This paper asks the question a small plant faces when it sets out to improve a recipe: how many trial batches does each way of searching need to get close to the best recipe, and how many batches does it trip on the way? It answers on a simulated exothermic batch reactor with a high-temperature interlock, over 40 simulated plants and three trial campaigns on each.

## The Simulated Reactor

The reactor is a 1 m<sup>3</sup> batch vessel in which a reactant A forms the product B, which reacts on to an unwanted by-product C, a classic series reaction [@fogler]. Both steps follow Arrhenius kinetics, and the second is more sensitive to temperature (activation energies 60 and 110 kJ/mol), so a hotter batch is faster but loses more product to C. Both steps release heat. The control system holds the temperature setpoint as long as the jacket can remove the heat of reaction; when the reaction releases heat faster, the temperature rises above the setpoint. A high-temperature interlock trips the batch, by quenching and dumping it, if the temperature exceeds the setpoint by 10 K. A tripped batch is lost and costs $1,000 for the material, clean-up and investigation. The interlock stops the batch before a runaway can develop, so the model does not simulate a runaway or what happens after a trip. No method needs a trip to learn where the limit is: the interlock is the plant's independent layer of protection, as process safety practice requires [@stoessel].

The cooling limit is what makes the problem hard. The heat released grows with the reaction rate, which rises exponentially with temperature and in proportion to the catalyst loading and the concentration of A; the heat the jacket can remove grows only in proportion to the difference between the reactor and coolant temperatures. The heat release is greatest at the start of the batch, when A is most concentrated. Every batch reports the peak share of the jacket's cooling capacity it used, which a plant reads from the jacket duty or the coolant valve opening; the reading cannot exceed 100%. As temperature or catalyst rises, that share approaches 100%, and beyond it the temperature climbs on its own. The settings that make a batch fast and profitable are the same ones that use up the cooling margin.

The recipe has four settings (Table 1). The goal is profit per reactor hour: the value of product B, less the cost of reactant A and catalyst, divided by the batch time plus one hour of turnaround,

TEX \text{profit rate} = \frac{100\,B - 30\,A_0 - 20\,c}{t_b + 1}

where B and A<sub>0</sub> are the final product and initial reactant concentrations (kmol/m<sup>3</sup>), c the catalyst loading and t<sub>b</sub> the batch time in hours; Eq. (1) is in dollars per reactor hour per cubic metre.

TABLE The recipe settings and their ranges. || The current recipe is the plant's starting point; its expected profit is {CURVAL} $ per reactor hour on average over the plants, against {OPTVAL} for the best adoptable recipe.
| Setting | Range | Current recipe |
| Temperature setpoint | 330 to 375 K | 345 K |
| Catalyst loading (relative) | 0.5 to 3 | 1.2 |
| Initial concentration of A | 1 to 4 kmol/m<sup>3</sup> | 2.5 kmol/m<sup>3</sup> |
| Batch time | 1 to 6 h | 2.5 h |

Three kinds of variation make the search realistic. Each of the 40 simulated plants has its own rate constants, drawn 15% either side of the nominal values and unknown to every method, so the best recipe differs from plant to plant. Every batch varies from the next (rate constants 3%), the lab measures B with a 1.5% error, and the cooling-use reading has a 2% error.

**Adopting a recipe.** A plant adopts a new recipe only if two conditions hold. Its trial batch must have used at most 90% of the cooling capacity, and a thermal safety check must confirm that the heat released at the start of the batch is at most 90% of what the jacket can remove at that setpoint. The check stands for the heat-removal part of a thermal safety assessment based on reaction calorimetry on the plant's own material [@stoessel]; it covers normal operation and does not consider a loss of cooling. Candidates are taken in order of their measured profit (for the Bayesian methods, the model's estimate). The first that passes is adopted only if that estimate beats the current recipe's long-run average profit, which the plant knows from its production records; otherwise the plant keeps its current recipe. No method ever sees the true expected profit of a recipe; that is used only to score the result. The best adoptable recipe is the one with the highest expected profit among recipes that pass the same check (Figure 1). It sits on the 90% cooling limit, which runs diagonally across the temperature and catalyst settings, and on 38 of the 40 plants it uses the richest feed allowed (4 kmol/m<sup>3</sup>). The current recipe starts its batch at a median 56% of the cooling capacity (44 to 82% across the plants), so raising any one setting soon uses up the margin; the best recipes spend it on a richer feed at a higher temperature with less catalyst, a combination that no change to a single setting reaches.

FIG fig1-landscape || Expected profit on the nominal plant as the temperature setpoint and catalyst loading change, with the initial concentration and batch time held at the best adoptable recipe's values (4.0 kmol/m<sup>3</sup>, 2.1 h). The dashed line is the 90% cooling limit at that feed; the dotted line is the same limit at the current recipe's feed (2.5 kmol/m<sup>3</sup>); the hatched region marks recipes in which some batches would trip at the richer feed. || A filled contour map with temperature setpoint from 330 to 375 K on the x-axis and catalyst loading from 0.5 to 3 on the y-axis. Profit rises towards the upper right until it meets a hatched trip region running diagonally from high catalyst at low temperature to low catalyst at high temperature. A dashed line, the 90% cooling limit at the richer feed, runs below the trip region; a dotted line, the 90% limit at the current feed, lies well above and to the right of it. The current recipe, at 345 K and loading 1.2, sits on the dashed line but well inside the dotted line that applies at its own feed; the best adoptable recipe sits on the dashed line at about 362 K and loading 0.6. ||

## Methods Compared

Table 2 summarizes the methods. Each starts from nothing but the ranges and, where it says so, the current recipe; none knows the plant's rate constants. All except random search and the full-range design start at or around the current recipe, as an engineer would; the effect of starting over the full range is reported separately.

TABLE The search methods compared. || Every method adopts a recipe only by the rule in Section 2. One factor at a time, the designed experiments, and Bayesian optimization with the 90% rule or with the safety model also use the cooling reading to steer their trials; plain Bayesian optimization and random search do not.
| Method | How it chooses trials |
| One factor at a time | From the current recipe, try four levels of one setting, keep the best acceptable batch, move to the next setting (in a random order); narrow the steps after each round |
| Random search | Spread the trials evenly over the full ranges (Latin hypercube) [@mckay] |
| Central composite design | 16 corner, 8 axial and 3 centre batches, a quadratic response surface and a model of cooling use, then three confirmation batches at the predicted best (30 batches); over the full ranges, or in a cautious box around the current recipe (±20% of each range) |
| Sequential designed experiments | A half-fraction factorial and a centre batch (9 batches) in a ±15% box at the current recipe, a straight-line fit, steepest-ascent batches while profit improves and cooling use stays at or below 90%, then a new, smaller design at the best point [@box, @montgomery] |
| Sequential designs with cooling model | The same, also fitting a straight line to the cooling use from each design; when the uphill step would take predicted cooling use past 85%, climb along that limit instead (adapted from steepest ascent subject to a linear constraint [@myers]) |
| Bayesian optimization | Five batches near the current recipe, then each next batch where a Gaussian process model expects the most improvement [@jones]; ignores the cooling readings |
| Bayesian optimization with 90% rule | The same, treating a batch above 90% cooling use like a tripped batch |
| Bayesian optimization with safety model | The same, multiplying expected improvement by the probability, from a second Gaussian process, that the batch uses at most 90% of the cooling capacity, and choosing only where that probability is at least 0.9; adapted from [@gelbart], with the filter in the spirit of safe exploration [@sui] |

**Bayesian optimization.** A Gaussian process models the profit as a smooth function of the four settings, with a mean and an uncertainty at every recipe; it was fitted with scikit-learn [@pedregosa]. Expected improvement scores a candidate recipe x by how much it is expected to beat the best profit seen so far, f<sup>*</sup> [@jones]:

TEX \text{EI}(x) = (\mu(x) - f^*)\,\Phi(z) + \sigma(x)\,\phi(z), \qquad z = \frac{\mu(x) - f^*}{\sigma(x)}

where μ(x) and σ(x) are the model's mean and uncertainty and Φ and φ the standard normal distribution and density. Eq. (2) is large where the model expects a high profit and where it is unsure, so the method alternates between refining good recipes and checking unexplored ones. A tripped batch was entered into the profit model at the lowest acceptable profit seen, so that one penalty did not distort the whole surface; the version with the 90% rule does the same for batches above 90% cooling use. For the versions that use the cooling reading, f<sup>*</sup> is the best result among batches within the 90% limit (Gelbart and colleagues use the best model mean among recipes likely to satisfy the limit).

**Safety model.** The safe version fits a second Gaussian process to the measured peak cooling use u(x) and scores candidates by

TEX \text{score}(x) = \text{EI}(x) \cdot P\left(u(x) \le 0.9\right)

considering only candidates with a probability of at least 0.9; when none qualifies, it runs the candidate most likely to qualify. Eq. (3) steers the search along the cooling limit, where the best recipes are, while seldom stepping over it. The safety model is a guide for choosing trials, not a protection layer; the interlock remains the protection.

## Evaluation Design

On each of the 40 plants, every method ran three independent campaigns of up to 40 trial batches (30 for the central composite designs), each with its own batch-to-batch variation. After 5, 10, 15 and so on up to 40 batches, the recipe each method would adopt, by the rule above, was scored by its expected profit on the plant, over 256 batch-to-batch variations not used by any method, as a share of the gain available: 0 is the current recipe and 1 the best adoptable recipe. A method that adopted a recipe worse than the current one scores below 0. The best adoptable recipe was the better of an extensive search of the expected profit and every adoptable recipe any method tried. It lies on the 90% line, so a trial batch at it passes the 90% rule only about half the time, and a share of 1 is out of practical reach. Every method recommends its best acceptable batch by measured profit or, for the Bayesian methods, by the model's mean. Results are medians over the 120 campaigns; differences between methods are mean paired differences over plants, with the three campaigns averaged within each plant, and 95% intervals from a paired bootstrap over plants. The second score is the number of batches tripped by the interlock, with the share of campaigns that tripped at least once.

## Results

### 5.1 How many batches each method needs

FIG fig2-batches-needed || Share of the possible gain captured by the adopted recipe after each number of trial batches, median over 120 campaigns (40 plants, three campaigns each); the band spans the middle half of the campaigns for Bayesian optimization with the safety model. The central composite designs are shown at their completion. || A line chart with trial batches from 5 to 40 on the x-axis and the share of the possible gain on the y-axis, from zero to one. Bayesian optimization with the safety model rises steadily, to about {BOS10} after 10 batches, {BOS20} after 20 and {BOS40} after 40. One factor at a time, sequential designed experiments and Bayesian optimization with or without the 90% rule rise to about 0.35 by 15 batches and level off near 0.5 by 40; sequential designs with a cooling model start more slowly and end at {SEQC40}. Random search climbs slowly to {RA40}. The cautious-box central composite design reaches {BOX} at 30 batches; the full-range design {CCD}, because most of its campaigns ended by keeping the current recipe. ||

TABLE Share of the possible gain captured and batches tripped, by method. || Median share over 120 campaigns of the gain from the current recipe to the best adoptable recipe (1 = best); middle half of campaigns in brackets at the method's last batch. Tripped: mean number of batches tripped by the interlock per campaign, with the share of campaigns that tripped at least once in brackets.
| Method | After 10 batches | After 20 batches | After 40 batches (or at completion) | Tripped batches |
{T3}

Bayesian optimization with the safety model was clearly the best (Table 3, Figure 2). After 10 batches its adopted recipe captured a median {BOS10} of the possible gain, after 20 {BOS20} and after 40 {BOS40}, with the middle half of its campaigns between {BOS40LO} and {BOS40HI}. One factor at a time, both kinds of sequential designed experiments and Bayesian optimization without the safety model all levelled off at about half the gain ({OF40}, {SEQ40}, {SEQC40}, {BO40} and {BOR40} after 40 batches). On average over the plants, the safe Bayesian method led one factor at a time by {D_OF10} after 10 batches and {D_OF40} after 40 (95% intervals {D_OF10CI} and {D_OF40CI}), and sequential designed experiments by {D_SEQ40} after 40 ({D_SEQ40CI}). Without an oracle to stop it, a method could adopt a recipe worse than the current one; that happened in at most {BELOW_MAX} of campaigns for any method.

Figure 1 explains the plateau. Whichever setting a search raises first, usually the feed concentration or the catalyst, uses up the cooling margin, and the best recipes then lie along a limit that runs diagonally across temperature and catalyst. No change to a single setting moves along that diagonal: each one either crosses the limit or moves away from it. So a method that changes one setting at a time, or climbs by steepest ascent and stops at the limit, stalls there. Giving the sequential designs a straight-line model of cooling use, so that they could climb along the limit, helped only a little ({D_SEQC40} after 40 batches, {D_SEQC40CI}; a red-team check with a reading allowed above 100% gave more): a straight line fits a curved limit only locally, and each refit costs another nine-batch design. The safe Bayesian method models the cooling use over the whole range and places its batches along the limit, trading temperature against catalyst; it led the sequential designs with a cooling model by {D_SEQCB40} after 40 batches ({D_SEQCB40CI}). Bayesian optimization without the safety model, with or without the 90% rule, has the same profit model but no model of cooling use; many of its proposals failed the 90% rule or tripped, and its recommendations were limited to the acceptable ones.

The classical designs did worst. Over the full ranges, the central composite design tripped {UN_CCD} of its 30 batches on average, and in {CCD_KEPT} of campaigns none of its batches both met the adoption rule and measured better than the current recipe, so the plant kept its current recipe. Planned in a cautious box, it tripped fewer batches ({UN_BOX}) but captured {BOX}, because the best recipe lay outside the box. A quadratic surface does not follow a profit that rises to a cliff at the cooling limit well, and a design whose corners lie beyond the limit learns little from them.

### 5.2 Tripped batches

FIG fig3-tripped-batches || Mean number of batches tripped by the interlock per campaign as the trials proceed, with the value after 40 batches at the right; the central composite designs are shown at their completion. || A line chart with trial batches from 1 to 40 on the x-axis and the mean number of tripped batches so far on the y-axis. Random search climbs steadily to about {UN_RA}. Plain Bayesian optimization climbs to about {UN_BO}, and with the 90% rule to about {UN_BOR}. One factor at a time, both kinds of sequential designed experiments and Bayesian optimization with the safety model stay below one throughout, one factor at a time lowest. The central composite design over the full ranges trips {UN_CCD} batches in 30 and the cautious-box design {UN_BOX}. ||

The methods that steered by the cooling reading tripped few batches (Figure 3), and the simplest tripped fewest. Over 40 batches, one factor at a time tripped {UN_OF} per campaign on average, sequential designed experiments {UN_SEQ} and the safe Bayesian method {UN_BOS}. The safe Bayesian method tripped more than one factor at a time ({D_OFTRIPS} more per campaign, 95% interval {D_OFTRIPSCI}) because it worked closer to the limit, and {BOS_ANY} of its campaigns tripped the interlock at least once, against {OF_ANY} for one factor at a time and {SEQ_ANY} for sequential designs; nearly all its trips came in batches 6 to 10, just after the starting five, when its cooling model had little data. It tripped far fewer than plain Bayesian optimization ({UN_BO}), random search ({UN_RA}) or the full-range design ({UN_CCD} in 30). Most of the gap to plain Bayesian optimization came from using the cooling reading at all: with the 90% rule alone, Bayesian optimization tripped {UN_BOR} batches per campaign and captured the same share as without it. The safety model cut trips further, by {D_BORTRIPS} per campaign (95% interval {D_BORTRIPSCI}), and was what let the method follow the limit. The $1,000 trip cost enters only the count of what the trials cost; adopted recipes never tripped. A real quench or dump usually costs more, and each trip is a demand on a safety function.

### 5.3 Where the search starts

FIG fig4-start-and-safety-model || Median share of the possible gain for Bayesian optimization without and with the 90% rule and with the safety model, started from five batches near the current recipe, and with the safety model started from five batches spread over the full ranges (dotted). || A line chart with trial batches from 5 to 40 on the x-axis. The safe Bayesian method started near the current recipe rises fastest, to about {BOS40} at 40 batches; started over the full range it captures little for the first 10 batches, then rises to about {BOSL40}. Plain Bayesian optimization and the version with the 90% rule both end near 0.5. ||

Part of the safe Bayesian method's early lead came from where it started (Figure 4). Started from five batches spread over the full ranges, it captured {BOSL10} after 10 batches, because the spread-out batches were poor or failed the cooling rule, and {BOSL40} after 40; started near the current recipe it captured {BOS10} and {BOS40}. The mean difference was {D_START10} after 10 batches and {D_START40} after 40 (95% intervals {D_START10CI} and {D_START40CI}), and starting over the full range also tripped {D_STARTTRIPS} more batches per campaign. The safety model, by contrast, mattered throughout: with the same start near the current recipe, it added {D_BOR40} to the share after 40 batches over Bayesian optimization with the 90% rule ({D_BOR40CI}), while the rule alone added nothing to the share ({D_RULE40}, {D_RULE40CI}). An engineer using Bayesian optimization should start it near a recipe known to be safe and give it a model of the safety measure.

### 5.4 What the trials cost

A trial batch occupies the reactor for a day or more once preparation, analysis and the decision on the next batch are counted, so 40 batches take six weeks or more of a reactor's time, and 20 batches about a month. Over the 40 plants, the gain from the current recipe to the best adoptable recipe averaged about {GAIN} dollars per reactor hour, or roughly ${GAINYR} a year for one reactor running 8,000 hours. On these numbers, capturing {BOS20} rather than {OF20} of that gain after 20 batches is worth about ${DIFFYR} a year, far more than the cost of the trial batches themselves.

## Discussion

### 6.1 What it means for a small plant

CALLOUT For a recipe with a few settings and a cooling or other safety limit, measure how close every batch comes to the limit, start the search near a recipe known to be safe, and use Bayesian optimization with a model of that safety measure. On this simulated reactor it captured about 90% of the possible gain in 40 trials, tripping the interlock in about two campaigns in five ({UN_BOS} batches per campaign); one-factor searches and sequential designs tripped fewer batches but stalled at about half the gain. Keep an independent interlock, and confirm any new recipe with a full thermal safety assessment, including loss of cooling, before adopting it.

Three findings matter for a plant. First, measuring the safety margin on every batch helped every method. Reading the peak cooling use from the jacket costs almost nothing, and it let the one-factor and sequential methods stop short of the limit and the safe Bayesian method work along it. Second, the shape of the safe region decided which methods did well. When the best recipes lie along a limit that couples two settings, methods that move one setting at a time, or climb straight uphill, stall at the limit; a straight-line model of the limit helped sequential designs only a little, while a method that models the limit over the whole range could follow it. Third, Bayesian optimization without a safety model was no better than the simple methods; using the 90% rule cut its trips but not its plateau, and the safety model, with a start near the current recipe, made the difference.

Bayesian optimization is no longer exotic software. The model fits in a few dozen lines of Python, and open-source libraries offer it ready-made. What it needs from the plant is the same discipline as any good trial programme: each batch's settings, its measured result and its safety reading, recorded the same way every time. The engineer remains in the loop: the method proposes the next batch, and the engineer checks that it is sensible and safe before running it.

### 6.2 Choosing a method

One factor at a time remains a reasonable choice for one or two settings, a good starting recipe and a wide safety margin, where its simplicity outweighs its inefficiency; adaptive one-factor searches can do well when experimental error is small or interactions are strong [@frey], but that evidence comes from unconstrained problems; here a cooling limit running diagonally across the settings stalled them. Sequential designed experiments, modelling the safety reading as well as the response, fit a smooth response inside a region known to be safe, especially where the plant wants a model of how each setting matters, for example to set a control strategy or justify a process change to a customer. Bayesian optimization with a safety model fits several settings, expensive trials and a safety limit that is measured on every batch and couples the settings. Whichever method is chosen, two practices matter more than the choice: measure what determines safety on every batch, not only whether the batch passed, and treat a recipe found by any search as a candidate to be confirmed, not a result to be adopted.

### 6.3 Limitations

- **A simulated reactor.** The reactor is a textbook series reaction with a simple cooling limit, and its safe region has a particular diagonal shape. Real recipes have more settings, discrete choices such as raw-material grade, quality constraints as well as safety, and larger batch-to-batch variation. Standard Gaussian-process methods become harder to use as the number of settings grows [@shahriari], and with a differently shaped safe region the simpler methods could do better.
- **An idealized safety check and interlock.** The thermal safety check is perfect, standing for calorimetry, and the interlock always works. Real assessments carry uncertainty, and the costs of a trip here are illustrative; a real runaway can cost far more.
- **Normal operation only.** The check covers heat removal in normal operation. The best recipes use a richer feed, which raises the adiabatic temperature rise of the batch from about 114 K to about 183 K; a real assessment of a loss of cooling, which compares the maximum temperature the synthesis reaction could reach with the onset of decomposition and its time to maximum rate, could rule them out or require semi-batch dosing of the feed to limit accumulation [@stoessel].
- **Ranges and limits are choices.** On 38 of the 40 plants the best recipe used the richest feed allowed, so the gain depends on the range permitted. The 90% limit is also a policy choice; a red-team check of the previous model version with an 80% limit gave the same ranking (0.89 for the safe Bayesian method against 0.39 for one factor at a time after 40 batches).
- **One implementation of each method.** Each method was implemented one way, with one variant of the sequential design and of Bayesian optimization that uses the cooling reading; a better-tuned sequential design or one-factor search, or a Bayesian method with a different model, could change the margins.
- **Cooling use as the safety measure.** The safe Bayesian method relied on a measured signal that warns before a batch becomes unsafe. A limit that is only detected when crossed, or that depends on quantities not measured, would be harder to learn.

### 6.4 A practical sequence

- Define the goal in money per reactor hour, not yield alone, write down the safety limits, and make sure each is measured on every batch, for example the peak jacket duty or coolant valve opening.
- Keep the interlocks and relief systems independent of the search; no search method is a protection layer.
- Start from the current recipe and record every trial batch's settings, measured result and safety reading.
- With a few settings and a measured safety limit, use Bayesian optimization with a model of that limit, starting near the current recipe; have an engineer review each proposed batch.
- Treat a trial programme near a safety limit as a change to be reviewed: expect some demands on the interlock, and consider smaller batches or extra safeguards for the first trials beyond the current recipe's range.
- If designed experiments are used, run them sequentially from the current recipe and keep each design inside a region known to be safe.
- Confirm any recipe found near a safety limit with replicate batches and a full thermal safety assessment, including loss of cooling, before adopting it.

## Conclusions

This paper compared ways to tune a four-setting recipe for an exothermic batch reaction with a cooling limit and a high-temperature interlock, over 40 simulated plants and three campaigns on each.

- Bayesian optimization with a model of the cooling use, started near the current recipe, captured a median {BOS10} of the possible gain after 10 trial batches, {BOS20} after 20 and {BOS40} after 40, and tripped {UN_BOS} batches per campaign.
- One factor at a time and sequential designed experiments tripped fewer batches ({UN_OF} and {UN_SEQ}) but stalled at about half the gain ({OF40} and {SEQ40}), because the best recipes lie along a limit that couples temperature and catalyst; a straight-line cooling model lifted the sequential designs only to {SEQC40}.
- Bayesian optimization without the safety model did no better than the simple methods and tripped {UN_BO} batches per campaign, or {UN_BOR} when it obeyed the 90% rule; a central composite design over the full ranges tripped {UN_CCD} of 30 and rarely improved on the current recipe.
- Starting the search near the current recipe, rather than over the full range, gave the safe Bayesian method a faster start and fewer trips.
- Measuring how close each batch comes to the safety limit helped every method; an independent interlock and a full thermal safety assessment before adopting a recipe remain essential.

The reactor is simulated and the methods were implemented one way each, so the numbers are indicative. The model is available for download so that a plant can change the reactor, the costs or the safety limit, or replace the simulator with its own trial results.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Two of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""

_md = lambda k, n: _M[k]["median"][str(n)]
_f = lambda x: f"{x:.2f}"
_NM = {"OFAT": "One factor at a time", "RANDOM": "Random search", "DOE-seq": "Sequential designed experiments",
       "DOE-ccd": "Central composite, full ranges (30 batches)", "DOE-box": "Central composite, cautious box (30 batches)",
       "BO": "Bayesian optimization", "BO-S": "Bayesian optimization with safety model",
       "BO-R": "Bayesian optimization with 90% rule", "DOE-seq-C": "Sequential designs with cooling model",
       "BO-S-LHS": "With safety model, started over full range"}
def _row(k):
    doe = k in ("DOE-ccd", "DOE-box"); last = "30" if doe else "40"
    a = "–" if doe else _f(_md(k, 10)); b = "–" if doe else _f(_md(k, 20))
    return f"| {_NM[k]} | {a} | {b} | {_f(_md(k, last))} ({_f(_M[k]['p25'][last])} to {_f(_M[k]['p75'][last])}) | {_M[k]['trips_mean']:.2f} ({100 * _M[k]['any_trip_share']:.0f}%) |"
_T3 = "\n".join(_row(k) for k in ("BO-S", "BO-S-LHS", "BO", "BO-R", "DOE-seq", "DOE-seq-C", "OFAT", "RANDOM", "DOE-box", "DOE-ccd"))
_P = _RJ["paired"]
_d = lambda key, n: _f(_P[key][n]["mean"])
_ci = lambda key, n: f"{_P[key][n]['lo']:.2f} to {_P[key][n]['hi']:.2f}"
_PI = _RJ["plants_info"]
_gain = np.mean([i["optimum"] - i["current"] for i in _PI])
_sub = dict(T3=_T3, CURVAL=f"{np.mean([i['current'] for i in _PI]):.0f}", OPTVAL=f"{np.mean([i['optimum'] for i in _PI]):.0f}",
            BOS10=_f(_md("BO-S", 10)), BOS20=_f(_md("BO-S", 20)), BOS40=_f(_md("BO-S", 40)),
            BOS40LO=_f(_M["BO-S"]["p25"]["40"]), BOS40HI=_f(_M["BO-S"]["p75"]["40"]), BOSL40=_f(_md("BO-S-LHS", 40)),
            OF20=_f(_md("OFAT", 20)), OF40=_f(_md("OFAT", 40)), SEQ40=_f(_md("DOE-seq", 40)), BO40=_f(_md("BO", 40)),
            RA40=_f(_md("RANDOM", 40)), CCD=_f(_md("DOE-ccd", 30)), BOX=_f(_md("DOE-box", 30)),
            CCD_KEPT=f"{100 * _M['DOE-ccd']['kept_current_share']['30']:.0f}%",
            UN_RA=f"{_M['RANDOM']['trips_mean']:.1f}", UN_BO=f"{_M['BO']['trips_mean']:.1f}", UN_OF=f"{_M['OFAT']['trips_mean']:.2f}",
            UN_BOS=f"{_M['BO-S']['trips_mean']:.2f}", UN_SEQ=f"{_M['DOE-seq']['trips_mean']:.2f}", UN_CCD=f"{_M['DOE-ccd']['trips_mean']:.1f}",
            UN_BOX=f"{_M['DOE-box']['trips_mean']:.1f}",
            D_OF10=_d("BO-S - OFAT", "10"), D_OF40=_d("BO-S - OFAT", "40"), D_OF10CI=_ci("BO-S - OFAT", "10"), D_OF40CI=_ci("BO-S - OFAT", "40"),
            D_SEQ40=_d("BO-S - DOE-seq", "40"), D_SEQ40CI=_ci("BO-S - DOE-seq", "40"),
            D_OFTRIPS=f"{_P['BO-S - OFAT']['trips']['mean']:.2f}", D_OFTRIPSCI=f"{_P['BO-S - OFAT']['trips']['lo']:.2f} to {_P['BO-S - OFAT']['trips']['hi']:.2f}",
            D_START10=_d("BO-S - BO-S-LHS", "10"), D_START40=_d("BO-S - BO-S-LHS", "40"), D_START10CI=_ci("BO-S - BO-S-LHS", "10"),
            D_START40CI=_ci("BO-S - BO-S-LHS", "40"), D_STARTTRIPS=f"{-_P['BO-S - BO-S-LHS']['trips']['mean']:.1f}",
            D_BOR40=_d("BO-S - BO-R", "40"), D_BOR40CI=_ci("BO-S - BO-R", "40"), D_BORTRIPS=f"{-_P['BO-S - BO-R']['trips']['mean']:.1f}",
            D_BORTRIPSCI=f"{-_P['BO-S - BO-R']['trips']['hi']:.1f} to {-_P['BO-S - BO-R']['trips']['lo']:.1f}",
            D_RULE40=_d("BO-R - BO", "40"), D_RULE40CI=_ci("BO-R - BO", "40"),
            D_SEQC40=_d("DOE-seq-C - DOE-seq", "40"), D_SEQC40CI=_ci("DOE-seq-C - DOE-seq", "40"),
            D_SEQCB40=_d("BO-S - DOE-seq-C", "40"), D_SEQCB40CI=_ci("BO-S - DOE-seq-C", "40"),
            SEQC40=_f(_md("DOE-seq-C", 40)), BOR40=_f(_md("BO-R", 40)), BOSL10=_f(_md("BO-S-LHS", 10)),
            UN_BOR=f"{_M['BO-R']['trips_mean']:.1f}",
            BOS_ANY=f"{100 * _M['BO-S']['any_trip_share']:.0f}%", OF_ANY=f"{100 * _M['OFAT']['any_trip_share']:.0f}%",
            SEQ_ANY=f"{100 * _M['DOE-seq']['any_trip_share']:.0f}%",
            BELOW_MAX=f"{100 * max(m['below_current_share']['30' if k in ('DOE-ccd', 'DOE-box') else '40'] for k, m in _M.items()):.0f}%",
            GAIN=f"{_gain:.0f}", GAINYR=f"{round(_gain * 8000, -3):,.0f}",
            DIFFYR=f"{round((_md('BO-S', 20) - _md('OFAT', 20)) * _gain * 8000, -3):,.0f}")
for _k in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _k + "}", _sub[_k])

ABSTRACT = (
    "Process plants improve recipes by running trial batches, and in an exothermic process a badly chosen trial can run away. "
    "This paper compares ways to tune a four-setting recipe (temperature, catalyst, feed concentration, batch time) for a simulated "
    "exothermic batch reaction with limited cooling and a high-temperature interlock, over 40 simulated plants with three campaigns each: "
    "one factor at a time, random search, central composite designs with a response surface, sequential designed experiments, and Gaussian-"
    "process Bayesian optimization with and without a model of the jacket's cooling use. A recipe is adopted only if its trial batch used at "
    "most 90% of the cooling capacity, it passes a thermal safety check, and its measured or modelled profit beats the current recipe. Bayesian optimization with the "
    f"safety model, started near the current recipe, captured a median {_sub['BOS20']} of the possible gain after 20 trial batches and {_sub['BOS40']} after 40, "
    f"tripping {_sub['UN_BOS']} batches per campaign, more than one factor at a time ({_sub['UN_OF']}). One factor at a time and sequential designs tripped "
    f"fewer batches but stalled near half the gain ({_sub['OF40']} and {_sub['SEQ40']}), because the best recipes lie along a cooling limit that couples "
    f"temperature and catalyst. Without the safety model, Bayesian optimization was no better than the simple methods and tripped {_sub['UN_BO']} batches, "
    f"or {_sub['UN_BOR']} when it obeyed the 90% rule. Measuring each batch's cooling margin helped every method. "
    "The reactor is simulated, so the numbers are indicative.")
