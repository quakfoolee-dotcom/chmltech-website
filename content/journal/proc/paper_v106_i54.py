"""Chmltech Online Journal, Vol. 106, Issue 54: Designing a lighter bracket with few simulations.
Paper B5 of the series "AI for smart manufacturing" (Track B). Model: models/bracket/ (fea.py, design_V1.py, topo_V1.py, checks_V2.py, checks_V3.py, calculix_V3.py and results); figures: figure-scripts/bracket_figs.py (V2).

Changelog
  V4 (Dec 26 2026): after a second independent red team, which confirmed the simulations with other software. No earlier number changed. Corrected: the thickness rule now names buckling, which it can break; the
    buckling factors with the pin held assumed a grip without tilt, and a pin held at one point is added; a simple search without a model does as well as the guided search with 25 runs, so the advantage claimed for the
    guided search now starts at about 40; the free form is lighter but needs more plate and has a shorter weld, so its saving in steel cost is withdrawn; a smallest thickness is no
    substitute for a buckling limit. Mesh, pin load and model details stated.
  V3 (Dec 22 2026): four schematics added (the bracket and its dimensions, three ways to search, where a model is hopeful, pin held and free); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. Buckling calculated for the finished designs (the lightest simple shape has a factor of only 1.4 when its tip
    is free sideways) and a braced or thicker design given; "safe" no longer used for designs that met only the two in-plane limits; random designs with the thickness rule added as
    the fair rival without AI; other starting sketches, plain margins and a control test added; mesh claim, stopping advice and three citations corrected.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_R = json.load(open(os.path.join(_H, "models", "bracket", "results_V1.json"), encoding="utf-8"))
_X = json.load(open(os.path.join(_H, "models", "bracket", "checks_V3.json"), encoding="utf-8"))

SLUG = 'designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads'
PUBLISHED = "2026-12-22"
REVISED = "2026-12-26"
META = dict(
    volume=106, issue=54,
    title='Designing a Lighter Bracket With Few Simulations: What AI-Assisted Design Adds and Where It Misleads',
    short_title='Designing a Lighter Bracket With Few Simulations',
    meta='Of 240 bracket designs that models promised would pass, two did. A thickness rule, a guided search and a buckling check do better.',
    revision_note="follows a second independent review. The simulation results first reported are unchanged. The thickness rule now comes with a warning and a term for buckling. A simple search without a model was added; it did as well as the guided search with 25 simulations and worse with 40 or more. Buckling was also calculated for a pin that can tilt in its fork. The free form's saving in steel cost was withdrawn, because it is cut from a larger plate.",
    keywords=['design optimization', 'surrogate model', 'Bayesian optimization', 'topology optimization', 'finite element analysis', 'generative design', 'lightweight design', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'forrester': ('Forrester, A. I. J., Sóbester, A., &amp; Keane, A. J. (2008). <em>Engineering design via surrogate modelling: A practical guide</em>. Wiley.',
        'https://doi.org/10.1002/9780470770801'),
    'queipo': ('Queipo, N. V., Haftka, R. T., Shyy, W., Goel, T., Vaidyanathan, R., &amp; Tucker, P. K. (2005). Surrogate-based analysis and optimization. <em>Progress in Aerospace Sciences, 41</em>(1), 1–28.',
        'https://doi.org/10.1016/j.paerosci.2005.02.001'),
    'simpson': ('Simpson, T. W., Poplinski, J. D., Koch, P. N., &amp; Allen, J. K. (2001). Metamodels for computer-based engineering design: Survey and recommendations. <em>Engineering with Computers, 17</em>(2), 129–150.',
        'https://doi.org/10.1007/PL00007198'),
    'viana': ('Viana, F. A. C., Simpson, T. W., Balabanov, V., &amp; Toropov, V. (2014). Metamodeling in multidisciplinary design optimization: How far have we really come? <em>AIAA Journal, 52</em>(4), 670–690.',
        'https://doi.org/10.2514/1.J052375'),
    'bendsoe': ('Bendsøe, M. P., &amp; Sigmund, O. (2004). <em>Topology optimization: Theory, methods, and applications</em> (2nd ed.). Springer.',
        'https://doi.org/10.1007/978-3-662-05086-6'),
    'regen': ('Regenwetter, L., Heyrani Nobari, A., &amp; Ahmed, F. (2022). Deep generative models in engineering design: A review. <em>Journal of Mechanical Design, 144</em>(7), 071704.',
        'https://doi.org/10.1115/1.4053859'),
    'woldseth': ('Woldseth, R. V., Aage, N., Bærentzen, J. A., &amp; Sigmund, O. (2022). On the use of artificial neural networks in topology optimisation. <em>Structural and Multidisciplinary Optimization, 65</em>(10), 294.',
        'https://doi.org/10.1007/s00158-022-03347-1'),
    'j25': ('Lee, Q. F. (2026). AI surrogate models for CFD: Answers in milliseconds instead of hours, and where they fail. <em>Chmltech Online Journal, 106</em>(25).',
        'https://www.chmltech.com/post/ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail'),
    'gmsh': ('Geuzaine, C., &amp; Remacle, J.-F. (2009). Gmsh: A 3-D finite element mesh generator with built-in pre- and post-processing facilities. <em>International Journal for Numerical Methods in Engineering, 79</em>(11), 1309–1331.',
        'https://doi.org/10.1002/nme.2579'),
    'skfem': ('Gustafsson, T., &amp; McBain, G. D. (2020). scikit-fem: A Python package for finite element assembly. <em>Journal of Open Source Software, 5</em>(52), 2369.',
        'https://doi.org/10.21105/joss.02369'),
    'ccx': ('Dhondt, G. (2004). <em>The finite element method for three-dimensional thermomechanical applications</em>. Wiley.',
        'https://doi.org/10.1002/0470021217'),
    'pilkey': ('Pilkey, W. D., &amp; Pilkey, D. F. (2008). <em>Peterson’s stress concentration factors</em> (3rd ed.). Wiley.',
        'https://doi.org/10.1002/9780470211106'),
    'mckay': ('McKay, M. D., Beckman, R. J., &amp; Conover, W. J. (1979). A comparison of three methods for selecting values of input variables in the analysis of output from a computer code. <em>Technometrics, 21</em>(2), 239–245.',
        'https://doi.org/10.1080/00401706.1979.10489755'),
    'jones': ('Jones, D. R., Schonlau, M., &amp; Welch, W. J. (1998). Efficient global optimization of expensive black-box functions. <em>Journal of Global Optimization, 13</em>(4), 455–492.',
        'https://doi.org/10.1023/A:1008306431147'),
    'schonlau': ('Schonlau, M., Welch, W. J., &amp; Jones, D. R. (1998). Global versus local search in constrained optimization of computer models. In <em>New developments and applications in experimental design</em> (IMS Lecture Notes–Monograph Series, Vol. 34, pp. 11–25). Institute of Mathematical Statistics.',
        'https://doi.org/10.1214/lnms/1215456182'),
    'shahriari': ('Shahriari, B., Swersky, K., Wang, Z., Adams, R. P., &amp; de Freitas, N. (2016). Taking the human out of the loop: A review of Bayesian optimization. <em>Proceedings of the IEEE, 104</em>(1), 148–175.',
        'https://doi.org/10.1109/JPROC.2015.2494218'),
    'a5': ('Lee, Q. F. (2026). Bayesian optimization or designed experiments? Tuning a batch recipe with few trials and a runaway limit. <em>Chmltech Online Journal, 106</em>(46).',
        'https://www.chmltech.com/post/bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit'),
    'lines88': ('Andreassen, E., Clausen, A., Schevenels, M., Lazarov, B. S., &amp; Sigmund, O. (2011). Efficient topology optimization in MATLAB using 88 lines of code. <em>Structural and Multidisciplinary Optimization, 43</em>(1), 1–16.',
        'https://doi.org/10.1007/s00158-010-0594-7'),
    'curse': ('Smith, J. E., &amp; Winkler, R. L. (2006). The optimizer’s curse: Skepticism and postdecision surprise in decision analysis. <em>Management Science, 52</em>(3), 311–322.',
        'https://doi.org/10.1287/mnsc.1050.0451'),
    'loeppky': ('Loeppky, J. L., Sacks, J., &amp; Welch, W. J. (2009). Choosing the sample size of a computer experiment: A practical guide. <em>Technometrics, 51</em>(4), 366–376.',
        'https://doi.org/10.1198/TECH.2009.08040'),
}

DOWNLOADS = [{'file': 'bracket_design_search.py',
  'label': 'Search methods',
  'note': 'design_V1.py: the methods and the count of simulations (Python 3 with numpy, scipy, scikit-learn, gmsh and scikit-fem; needs fea.py from the package)'},
 {'file': 'chmltech-bracket-design-model.zip', 'label': 'Model package', 'note': 'Finite element model, searches, free-form design, results and README'}]
DOWNLOADS_BOX = {'button': 'Model and results', 'note': 'Free, no sign-up. For study, not for certifying a real part.', 'title': 'Download the bracket model'}

BODY = r"""
## Introduction

A small fabrication shop designs brackets, frames and fixtures. One engineer sketches a part, checks it with a finite element run, thickens what looks weak and moves on. The part is safe and usually heavier than it needs to be. Trying fifty variants would find a lighter one, but each run takes setting up, waiting and reading.

Artificial intelligence offers two ways out. The first is a surrogate: a quick statistical model, trained on a few runs, that predicts the rest [@forrester, @queipo]. It has been used in engineering for more than twenty years [@simpson], and its limits have been studied as long [@viana]. The second is generative design, in which the computer proposes the shape itself. Its oldest and best-tested form is topology optimization, which removes material where it does little work [@bendsoe]. Neural networks that generate shapes directly are newer [@regen]. A critical review of their use in topology optimization found few real breakthroughs and a good deal of misplaced faith [@woldseth].

Issue 25 of this journal used surrogates to predict the flow in a stirred tank and found that they were useful inside the range they had seen and poor outside it [@j25]. Its optimum promised a 15% saving in power; the check found 5% to 11% more power than the starting design. This paper takes up that last point. When a surrogate is used to choose a design, the search looks for the place where the model promises most, and that is often where the model is most wrong.

The questions are practical. How many simulations does it take to find a light bracket, with and without AI? How often does a design that the model calls safe fail when it is checked? And how much is gained by letting the computer choose the shape freely? All are asked of one part, small enough that long searches can find the best design and use it as the yardstick.

## The Bracket

The part is a plate bracket cut from steel by laser and welded to a column along one edge (Figure 1). It reaches out 300 mm and carries 12 kN, about 1.2 tonnes, on a 24 mm pin near its tip. Six dimensions can change: the depth at the weld, at mid-reach and at the tip, the radii of two lightening holes, and the thickness of the plate. The holes are centred 75 and 175 mm from the weld and the pin 270 mm, each midway between the edges.

FIG s1-the-bracket || The bracket and the six dimensions that can change. || Drawing of a tapered plate, 300 mm long, welded to a column on its left edge. Numbered arrows mark the depth at the weld, at mid-reach and at the tip, the radii of two round holes, and, in a side view, the thickness. A pin near the tip carries a load of 12 kN downwards. ||

Table 1 gives their limits and the engineer's first sketch.

TABLE The six dimensions of the bracket. || All in mm. Holes must keep 12 mm of plate round them, and the pin hole 10 mm; between the two holes there must be 15 mm, and between the second hole and the pin hole 12 mm.
| Dimension | Smallest | Largest | First sketch |
{T1}

A design passes when two conditions hold. The highest stress must stay below 213 MPa, the yield strength of a common structural steel (355 MPa) divided by 1.67. And the pin must not move down by more than 0.30 mm. The aim is the lightest bracket that passes both.

These are limits in the plane of the plate. The pin is taken to be held sideways, as it is when a fork or a pair of brackets carries it. Section 4.4 shows why that matters: a thin plate can fail by folding sideways long before the steel yields. **A design called passing in this paper has passed the two limits above, and nothing more.**

The stress and deflection come from a finite element model in plane stress, built with free software [@gmsh, @skfem]. The mesh is fine round the holes, where stress peaks. The first 6 mm next to the weld are left out of the stress check, because a sharp corner there gives a value that depends on the mesh and not on the part. Weld strength needs its own check.

**Checking the simulation.** For a plate with a hole pulled at both ends, the model gave a stress concentration of 3.34 on the gross section, for a hole 0.3 of the plate's width; published solutions give 3.35 to 3.37 [@pilkey]. On the best bracket, a mesh twice as fine raised the peak stress by {ME1}, and one four times as fine by {ME2}. So on a fine mesh that bracket slightly exceeds the stress limit; the deflection changed by less than 0.1%. The peak sits at the edge of the pin hole and depends on how the pin is assumed to press, here hardest at its lowest point. With an even pressure over the lower half of the hole it would be {EVEN} higher. The stresses and deflections were confirmed with other software and another mesh [@ccx].

Each run takes a tenth of a second here, which makes the study possible. In a shop, with a three-dimensional model and an engineer's time, it may take an hour. So the methods are compared by the number of runs they use, not by computing time.

## The Methods

Weight is known from the drawing. Only stress and deflection need a run. Each method may use up to 80 runs, and its answer is the lightest design that **a run has shown to pass**. A promise by a model does not count. Figure 2 shows three of the methods.

- **One dimension at a time.** The engineer's way, made systematic. Starting from the first sketch, change one dimension in the direction that saves weight, keep the change if the design still passes, and halve the steps when nothing helps.
- **Spread at random.** Designs spread evenly over the whole space by Latin hypercube sampling [@mckay], keeping the lightest that passes.
- **Model once.** Spread all runs but one, fit a model, ask it for the lightest design that passes, and use the last run to check that design. Three models were tried: a quadratic formula, a Gaussian process and a small neural network (five networks averaged). A cautious version of the last two demands that the prediction passes with a margin of two standard errors; for the network, the spread of its five members stands in for the standard error.
- **Guided search.** Start with 12 spread runs, two for each dimension, and fit a Gaussian process. Then place each new run where the expected saving is largest, taking into account the chance that the design fails, add the result and refit. This is Bayesian optimization with constraints [@jones, @schonlau, @shahriari]. Issue 46 used the same idea for tuning a batch recipe [@a5].

FIG s2-three-ways-to-search || Three ways to spend the simulations. Grey boxes are simulations. || Three flow charts. One dimension at a time: take the current design, change one dimension, simulate, keep the change if it passes, and repeat until nothing helps. Model once: simulate a spread of designs, fit a model, ask it for the lightest design, simulate that once to see whether it passes. Guided search: simulate a few designs, fit a model, pick the most useful next run, and return to simulate it, until the runs are used up. ||

**The thickness rule.** One more idea needs no AI. In a flat plate loaded in its own plane, stress and deflection are both proportional to one over the thickness. A single run at any thickness therefore gives the exact thickness the shape needs:

TEX t_{\text{needed}} = t \, \max\!\left( \frac{\sigma}{\sigma_{\max}}, \frac{\delta}{\delta_{\max}} \right)

where σ and δ are the stress and deflection found by the run and the other two are the limits. With Eq. (1) every run yields a design that just passes, and one dimension drops out of the search. The rule says nothing about buckling, which Section 4.4 adds. The first, second and last methods were run with and without this rule; the guided search then has five dimensions and starts with 10 spread runs instead of 12.

- **Random steps.** A search without a model, always with the thickness rule. Start with 10 spread designs, then try random changes to the best one so far, and make the changes smaller after every six failures in a row.

Random steps were repeated 100 times, every other method 20 times, with different random starts. The yardstick is the best of three long searches of the same six dimensions, each with about {REFN} runs.


The free form came from topology optimization on the same weld line, pin and load, with the standard method and a density filter [@lines88]. It minimizes deflection for a given amount of steel. The method has to be told how much of the 300 × 240 mm field to fill; eight amounts from 20% to 50% were tried. Each result was cut out as a smooth outline, meshed again and checked like every other design, with its thickness set by Eq. (1). Each of the eight took 90 steps of the method, so this route is not counted in simulations like the others.

## Results

FIG fig1-three-brackets || Stress in three brackets under the same load. The bar on the left is the weld, the arrow the load. Titles give weight and plate thickness. The scale ends at the limit, so stress above it, as at the weld corners of the free form, looks the same as stress at the limit. || Three brackets side by side. The first sketch, 3.78 kg and 12 mm thick, is pale blue almost everywhere: lightly stressed. The best simple shape, 1.36 kg and 5 mm, has a large hole near the weld and a small one at mid-reach, with higher stress at the lower edge and near the holes. The free form, 1.21 kg and 9.5 mm, is an open truss of thin arms from two weld points to the pin. ||

The best simple shape weighs {M0} kg, against {MS} kg for the first sketch (Figure 3). It has a deep root, a large hole near the weld and the thinnest plate allowed. It is the lightest that three long searches found within the two limits, not a proven optimum. Both limits are reached at once: the stress and the deflection each stand at more than 99% of what is allowed. The three searches agreed to within a gram.

### 4.1 How many simulations it takes

TABLE Weight of the lightest proven design above the best simple shape, by number of simulations. || Middle of 20 repeats (100 for random steps), in brackets the worst. For the random designs and the models used once, each column is a fresh set of designs. A model's row counts its proposal only if that passed; otherwise the best of its training designs, which is why the rows of the models look alike.
| Method | 15 | 25 | 40 | 80 |
{T2}

FIG fig2-how-fast-each-search-closes-in || Weight of the lightest proven design against simulations used. Middle of 20 repeats; the shaded bands hold the middle 80% for two of the methods. || Line chart from 1 to 80 simulations. One dimension at a time levels off at about 56% above the best. Random spread falls slowly to 29%. Guided search stays near 58% during its first 12 runs, then falls to 14% at 20, 7% at 25 and 2% at 40. One dimension at a time with the thickness rule drops to 14% by the sixth run and ends at 11%. Guided search with the thickness rule falls from 18% at 10 runs to 8% at 25 and 1% at 80. Random steps with the thickness rule fall together with the guided searches and end a little above them: {L15} at 15 runs, {L25} at 25, {L40} at 40 and {L80} at 80. ||

**The engineer's way got stuck.** From this first sketch, changing one dimension at a time stopped at {H80} above the best, however many runs it was given (Table 2, Figure 4). A typical run ended with a shallow bracket and a 9 mm plate, right at the limit of deflection, with a fifth of its strength unused. From there a thinner plate bends too far, a deeper bracket is heavier, and no single change leads out. Even designs spread at random did better after about 12 runs.

The starting point decides how badly it goes. From a sketch with the greatest depth everywhere, the same procedure ended {HD} above the best. Reducing the thickness first, from the original sketch, gave {HT}. An experienced engineer who starts deep and thin will do better than the figure for the first sketch suggests.

**Guided search found the way.** It learned little from its first 12 runs, which are spread blindly. Then it closed in fast: {S25} above the best after 25 runs and {S40} after 40. By 40 runs {N5} of 20 repeats were within 5%. With 25 runs one repeat was still {W25} too heavy, so a firm that stops early takes a gamble. The scatter comes from the first, blind designs: if none of them is both light and within the limits, the search has to find the right region first. Stopping when nothing has improved for a while is no safe answer either: in two of the 20 repeats the search paused for ten runs while it was still more than 40% too heavy. A second search from new designs is a better test.

**The thickness rule was the best bargain.** A single run of the first sketch showed that it had {SK} times the strength it needed and more than twice the stiffness. Eq. (1) then gave a plate of 5.2 mm and a weight of {MSK} kg, {PSK} above the best. That is one simulation, one line of arithmetic and a second run to confirm. It is a first step, not a finished part: Section 4.4 shows that the thinner plate also needs a check for buckling. The size of the gain belongs to the sketch, which had a 12 mm plate; an 8 mm sketch would have saved {CUT8} instead of {CUT}. And plate comes in steps: rounded up to 6 mm, the part weighs {R6} more than the best.

The rule also turns random designs into a serious method. Every spread design can be scaled to the thickness it needs, and the lightest kept. That came within {RS25} with 25 runs and {RS80} with 80, with no model of any kind.

**A simple search kept up at first.** Random steps round the best design, each scaled by Eq. (1), use no model at all. With 25 runs they came within {L25} in the middle repeat, no worse than the guided search ({S25}) and with a milder worst case. From 40 runs on the guided search was better: {S40} against {L40}, and {S80} against {L80} after 80. It was also steadier. After 40 runs {G5} of its repeats were within 5%, against {L5} of the simple searches, which can settle in the wrong region and stay there. After 80 runs the worst simple search was still {LW80} too heavy, the worst guided one {GW80}. So the statistical model earns its place when a part deserves about 40 runs or more. A search of this kind is the fair rival for any AI, and a vendor's comparison should include it.

### 4.2 What the model promises and what the check finds

FIG fig3-promised-and-found || What the check found for the design that a model promised would just pass. Each dot is one repeat; the higher of stress and deflection is shown. || Dots for five models with 25 and 80 simulations each. The quadratic formula has a middle value of about 170% of the limit with 25 runs and 116% with 80; the Gaussian process 129% and 114%; the neural network 121% and 108%; the cautious Gaussian process 103% and 99%; the cautious neural network 109% and 101%. Single repeats with 25 runs go as high as 345%. Almost all dots of the first three models lie above the limit. ||

Three models were asked for the lightest design that just meets the limits, at four numbers of runs, 20 times each. That makes 240 designs, each promised to pass. The check passed {PASS} of them (Table 3, Figure 5).

TABLE Designs proposed by a model used once: how many passed the check, and by how much the rest missed. || 20 repeats. Found: the higher of stress and deflection as a share of its limit, middle repeat. After repair: weight above the best simple shape when the thickness is then set by Eq. (1), middle repeat. The runs with 15 and 40 simulations, not shown, are counted in the 240. The quadratic formula has 28 coefficients and too few designs to fix them at 25 simulations.
| Model | Simulations | Passed | Found | After repair |
{T3}

A design asked for exactly at the limit has no room for error, so many failures are to be expected. If the models erred evenly in both directions, about half should pass. A test showed where the rest went. The Gaussian process and the network were used on shapes picked at random, with the thickness set so that the model predicted exactly the limit. Of these, {CT} passed. Those models were not biased; the search was. It looks through thousands of designs for the lowest promised weight, and so it picks the places where the model errs on the hopeful side (Figure 6).

FIG s3-where-the-model-is-hopeful || Why the best promise is often broken. Invented curves. The model errs in both directions, but the search goes where it promises most. || Line chart of the load on the part, in percent of the limit, for designs of the same weight. A smooth model curve runs through six simulated designs and dips to about 95% in a wide gap between two of them. The true curve is a little below the model in some places but rises to about 115% in that gap. The search picks the lowest point of the model, promised as passing, and the check finds it overloaded. ||

The effect is general. In decision analysis it is called the optimizer's curse [@curse], and work on surrogates has long warned against trusting a model's optimum without regard to its uncertainty [@jones, @forrester]. It is not a matter of the kind of model: the neural network failed like the quadratic formula. A buyer of design software can ask for this in one question: of the designs that the tool proposed as its best, how many passed a full simulation afterwards?

More runs shrank the error and did not remove it. With 80 runs, more than the ten per dimension that a common rule of thumb suggests [@loeppky], the proposed designs were still overloaded by {OV80_nn} to {OV80_quad} in the middle repeat, and a few by half.

**Caution helps, at a price.** With a margin of two standard errors, {PGP2} of 80 designs from the Gaussian process passed, and {PNN2} of 80 from the neural network. A plain margin does as well for one of them. Asked to stay 10% inside the limits, with 80 runs, the network had {N10} of 20 designs pass and the Gaussian process {G10}. With 25 runs the same margin saved {N10a} design in 20 for each. No margin made the check unnecessary.

**A failed design is not a wasted one.** The check that rejects a design also gives its stress and deflection, and Eq. (1) turns these into the thickness it needs. Repaired in this way, the neural network's design with 80 runs was {RNN80} heavier than the best, and the Gaussian process's design with 25 runs {RGP25}. The repair costs no more than a second check. It is no proof that the model helped, though: random designs with the same rule did as well at 80 runs and better at 25.

### 4.3 Letting the computer choose the shape

The free form weighed {MF} kg on the fine mesh. The best simple shape, corrected for the same fine mesh, weighs {MFS} kg, so the free form is {FREE} lighter. It looks like a small truss (Figure 3, right), and engineers have drawn such brackets for a hundred years. The computer found it without being shown one.

**Lighter is not the same as cheaper or better.** The free form is cut from a rectangle of plate that weighs {BKF} kg, the best simple shape from one of {BKB} kg. Unless other parts can be cut from the offcuts, it needs more steel, not less. It meets the column along {WLF} mm of weld, against {WLB} mm, so each millimetre carries far more. In the strip of 6 mm next to the weld, which the search leaves out for every design, its stress was {CNF} MPa and rose as the mesh was refined. The welds were not designed or compared, and they could decide the matter.

The result depended on the amount of steel that it was told to use. With 22.5% of the field filled it gave the lightest design; with 30% it came out nearly as heavy as the simple shape, and with 50% a fifth heavier. With 20% it was heavier too, {MF20} kg, because of a stress peak that kept growing as the mesh was refined. The method minimizes deflection and does not look at stress, so each result had to be checked and thickened afterwards.

### 4.4 The check that the search did not know about

None of the searches was told about buckling. It was calculated afterwards for the finished designs (Table 4). The figure is the number of times the load could grow before a perfectly flat plate folds sideways (Figure 7). Real plates are not perfect, so the factor should be well above one. This paper takes 3 as its target, which is an assumption; codes set their own rules.

FIG s4-held-and-free || The bracket seen from above, with the pin held in a fork and with nothing to hold it. The bend is exaggerated. || Two sketches from above. Left, the plate runs straight from the column to a pin held between the two sides of a fork, and stays flat. Right, the pin is free and the plate has bent to one side under the load. ||

TABLE Buckling factor of the finished designs. || Linear buckling of a flat plate, clamped at the weld, under the design load. The model gives the textbook value for a square plate within 0.5%. Held flat: the whole edge of the pin hole stays in the plane. Held at one point: only the loaded lowest point does, so the plate can tilt. The arms of the free form are thick for their width; a solid model gave about 4.3 instead of 4.9 with the pin free.
| Design | Plate | Pin held flat | Pin held at one point | Pin free |
{T5}

With the pin held flat, all are above 3. That takes a snug fork that keeps the plate from tilting. If the plate can tilt on its pin, the best simple shape drops to {BT}. With the pin free it has a factor of only {BF}, less than the 1.67 that the paper demands for stress. **A bracket like this, used alone with nothing to hold its tip, should not be built.**

**The thickness rule can break this limit too.** Halve the thickness, and stress and deflection double, but the buckling factor falls to an eighth. The first sketch scaled by Eq. (1) has a factor of {BST} with a free pin. The thickness must therefore also satisfy

TEX t \ge t_0 \left( \frac{\lambda_{\text{needed}}}{\lambda_0} \right)^{1/3}

where λ<sub>0</sub> is the factor calculated at thickness t<sub>0</sub>. For a factor of 3 the sketch needs {T3K} mm and weighs {T3M} kg, so {CUT3} of its weight can go, not {CUT}.

A search that was told to keep a factor of 3 with a free pin ended at {MB3} kg with a plate of {TB3} mm, {PB3} heavier than the best without that limit. The free form, with its thicker plate, stays above 3 as it is. For an unbraced bracket it is {FREE3} lighter, not {FREE}, with the open questions of plate and weld.

The lesson is wider than this part. An optimizer removes everything that its limits do not protect. The first sketch had a buckling factor of {BSK} without anybody having asked for it, and nobody would have noticed its loss. The heavier the optimization, the more complete the list of limits has to be.

## Discussion

### 5.1 What it means for a small shop

CALLOUT Never build a design because a model says that it is safe. Run the full check on the final design, every time, and include what the search was not told: buckling, welds, fatigue. Before buying any AI, scale the thickness: one simulation and one buckling check show how much of a thick plate is needed. If a part deserves 30 to 40 runs, let a guided search choose them; with fewer, simple random steps do as well.

**What the weight is worth.** The step from the first sketch to the best simple shape saved {SAVEKG} kg of steel. At C$3 a kilogram, an assumed price, that is about C${SAVED} a piece. For ten brackets it does not pay for an afternoon of engineering. For five thousand a year it is about C${SAVEY} thousand. That compares finished weights; plate is bought by the rectangle, where the saving is about C${SAVEB}. The free form saves nothing on this count, since it is cut from a larger plate. Weight pays in other ways when the part moves, has to be lifted or flies.

**Which parts deserve it.** Parts made in numbers, parts that move, and parts for which a simulation model already exists. For a single fixture, a safe thick plate is the right answer.

**The setting up is the real cost.** A guided search needs a drawing that rebuilds itself when a dimension changes, a mesh that never fails, and limits written down as numbers. The search itself is short, about 30 lines of code around a free library. A shop that has its common parts as parametric drawings is most of the way there.

**Where language models and shape generators come in.** A language model can help to write the script that links the drawing to the simulation. Tools that propose shapes from a text or a picture can give ideas. Neither knows the stress. Their proposals belong at the start of the process, as one more first sketch, and go through the same check. The size of the misses in Table 3 comes from models that had been trained on this very part. A general tool has no such training.

**The check itself has limits.** A simulation answers the question it was given. It will not say that the load case is wrong, that the bolt was forgotten or that somebody will stand on the bracket. In Canada, as elsewhere, a structural part that affects safety needs a qualified engineer to take responsibility for it.

### 5.2 Limitations

- **One part, one load.** The numbers of runs belong to a flat bracket with six dimensions. More dimensions need more runs. The way in which models mislead may well carry over, but it was tested on this part only.
- **Loads in the plane only.** The thickness rule is exact for a flat plate loaded in its plane. A push from the side bends the plate, and a 5 mm plate has little to set against it. No side load was included.
- **No fatigue, weld or vibration.** Loads that repeat would set a lower stress limit, at the hole edges above all. The weld needs its own calculation.
- **Buckling is linear** and for a flat plate. Real plates, bent by welding, fold earlier. How well a fork holds the pin was assumed, not modelled.
- **The engineer is a program.** A real one would notice that a deep, thin bracket is lighter, and would change two dimensions at once. The {H80} belongs to one sketch and one habit, not to engineers.
- **Fast simulation.** Runs are counted as if each had the same cost. When one run takes a day, 25 is a lot; when it takes a second, brute force is best and no AI is needed.
- **Simple models.** Larger networks trained on thousands of brackets may promise better [@regen]. They would still need the check.

### 5.3 A practical sequence

- Write down the loads, side loads included, and every way in which the part could fail, before drawing. Decide how it is held sideways.
- Simulate the first sketch and compare stress and deflection with the limits. For a flat part, set the thickness by Eq. (1), or by Eq. (2) if that asks for more, and confirm with a second run.
- Check the mesh once: refine it and see whether the peak stress moves.
- If the part is made in numbers, make the drawing parametric with no more than about six dimensions.
- Put a buckling limit into the search itself. A smallest thickness is no substitute: this search had one, 5 mm.
- Run two spread designs per dimension, then let a guided search choose the next 20 to 30. Without one, take random steps round the best design, and repeat the search from new designs.
- Check the final design on a finer mesh, and for buckling, welds and fatigue.
- Round to stock sizes and check again.
- Try a free form only after this, and compare the price of the finished part, not its weight.

## Conclusions

A steel bracket with six dimensions was lightened in several ways, counting simulations.

- From the first sketch, changing one dimension at a time ended {H80} above the lightest design. A guided search came within {S40} in 40 simulations. A simple search without a model, with every design scaled to the thickness it needs, came within {L40}, and did no worse than the guided one with 25.
- Scaling the thickness after a single simulation removed {CUT} of the weight of a sketch that had started with a 12 mm plate, or {CUT3} when buckling is taken into account.
- Models trained once and then searched for their best design were wrong where it counted: {PASS} of 240 designs that they promised would pass did so.
- Topology optimization gave a truss-like shape {FREE} lighter than the best simple shape, after its own check and correction. It needs a larger plate to cut from and has a much shorter weld.
- The lightest simple shape would fold sideways at {BF} times the load if its tip were not held. No search had been told to look.

The rule that follows is old and applies to every new design tool: the model may propose, and the simulation, with an engineer behind it, decides.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Two of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_p = lambda x, d=0: f"{100 * x:.{d}f}%".replace("-", "−")
_T = json.load(open(os.path.join(_H, "models", "bracket", "topo_V1.json"), encoding="utf-8")); _SM, _DM = 355 / 1.67, .30; _ref = min(_R["ref"], key=lambda a: a["y"][0]); _m0 = _ref["y"][0]; _st = _R["start"]["y"]
_q = lambda k, N=80: [a for a in _R["runs"] if a["kind"] == k and a["N"] == N]; _seq = ("hand", "handscale", "seq", "seqscale")
_at = lambda k, N: np.array([a["best"][N - 1] for a in _q(k, 80 if k in _seq else N)]) / _m0 - 1; _md = lambda k, N, d=0: _p(np.median(_at(k, N)), d)
_ov = lambda a: max(a["real"][0] / _SM, a["real"][1] / _DM); _ok = lambda k: sum(a["ok"] for a in _R["runs"] if a["kind"] == k); _rep = lambda k, N: _p(np.median([a["mass"] * _ov(a) / _m0 for a in _q(k, N)]) - 1)
_NM = [("hand", "One dimension at a time"), ("random", "Spread at random"), ("quad", "Quadratic formula, used once"), ("gp", "Gaussian process, used once"), ("nn", "Neural network, used once"), ("gp2", "Gaussian process, used once, cautious"), ("nn2", "Neural network, used once, cautious"), ("seq", "Guided search"), ("handscale", "One dimension at a time + thickness rule"), ("seqscale", "Guided search + thickness rule")]
_T2 = "\n".join(f"| {n} | " + " | ".join(f"{_md(k, N)} ({_p(_at(k, N).max())})" for N in (15, 25, 40, 80)) + " |" for k, n in _NM)
_T3 = "\n".join(f"| {n} | {N} | {sum(a['ok'] for a in _q(k, N))} of 20 | {_p(np.median([_ov(a) for a in _q(k, N)]))} | {_rep(k, N)} |" for k, n in (("quad", "Quadratic formula"), ("gp", "Gaussian process"), ("nn", "Neural network"), ("gp2", "Gaussian process, cautious"), ("nn2", "Neural network, cautious")) for N in (25, 80))
_f = max(_st[1] / _SM, _st[2] / _DM); _best = min(_T, key=lambda t: t["fine"]["mass"])["fine"]["mass"]; _fine = _ref["fine"][0] * max(_ref["fine"][1] / _SM, _ref["fine"][2] / _DM); _num = {0: "none", 1: "one", 2: "two", 3: "three"}
_DI = [("Depth at the weld", 120, 260, 200), ("Depth at mid-reach", 70, 200, 140), ("Depth at the tip", 50, 90, 75), ("Radius of the first hole", 8, 60, 15), ("Radius of the second hole", 8, 40, 12), ("Plate thickness", 5, 16, 12)]
_K = json.load(open(os.path.join(_H, "models", "bracket", "checks_V2.json"), encoding="utf-8")); _BU = _K["buckling"][0]; _mg = lambda N: [a for a in _K["margins"] if a["N"] == N]; _sc = lambda N: np.array([a["scaled"] for a in _mg(N)])
_st2 = lambda n: _p(np.median([a["over"] for a in _K["start"] if a["start"] == n])); _pa = lambda k, N: sum(a[k][0] <= 1 for a in _mg(N)); _ran = [v <= 1 for N in (25, 80) for a in _mg(N) for k in ("gp", "nn") for v in a[k + "|random"]]
_b3 = min((b for b in _K["braced"] if b["lam"] == 3.), key=lambda b: b["mass"]); _me = {m["h"]: m["y"][1] for m in _K["mesh"]}; _ff = _BU["free form"]; assert _ff["free"] >= 3
_T2 = _T2.replace("| Quadratic formula, used once", "| Spread at random + thickness rule | " + " | ".join(f"{_p(np.median(_sc(N)))} ({_p(_sc(N).max())})" for N in (15, 25, 40, 80)) + " |\n| Quadratic formula, used once", 1)
_FI = _X["finished"]; _LO = lambda N: np.array([a[N - 1] for a in _X["local"]]); assert len(_X["local"]) == 100 and all(abs(_FI[k]["free"] - _BU[k]["free"]) < .01 for k in _FI)
_T2 = _T2.replace("| Quadratic formula, used once", "| Random steps + thickness rule | " + " | ".join(f"{_p(np.median(_LO(N)))} ({_p(_LO(N).max())})" for N in (15, 25, 40, 80)) + " |\n| Quadratic formula, used once", 1)
_T5 = "\n".join(f"| {n} | {t:.1f} mm | {_BU[k]['held']:.1f} | {_FI[k]['tilt']:.1f} | {_BU[k]['free']:.1f} |" for k, n, t in (("sketch", "First sketch", 12.), ("sketch thin", "First sketch, scaled by Eq. (1)", _BU["sketch thin"]["d"][5]), ("best", "Best simple shape", _BU["best"]["d"][5]), ("best 6 mm", "Best simple shape, next stock size", 6.), ("free form", "Free form", _ff["t"])))
_sub = dict(L15=_p(np.median(_LO(15))), L25=_p(np.median(_LO(25))), L40=_p(np.median(_LO(40))), L80=_p(np.median(_LO(80))), L5=_p((_LO(40) <= .05).mean()), G5=_p((_at("seq", 40) <= .05).mean()), LW80=_p(_LO(80).max()), S80=_md("seq", 80), GW80=_p(_at("seq", 80).max()),
    EVEN=_p(_X["pin"]["even"][1] / _X["pin"]["cosine"][1] - 1), BKF=f"{_FI['free form']['blank']:.1f}", BKB=f"{_FI['best']['blank']:.1f}", WLF=f"{_FI['free form']['weld']:.0f}", WLB=f"{_FI['best']['weld']:.0f}", CNF=f"{_FI['free form']['corner'][0]:.0f}", BT=f"{_FI['best']['tilt']:.1f}", BST=f"{_BU['sketch thin']['free']:.1f}",
    T3K=f"{_X['third']['d'][5]:.1f}", T3M=f"{_X['third']['mass']:.2f}", CUT3=_p(1 - _X["third"]["mass"] / _st[0]), SAVEB=f"{3 * (_FI['sketch']['blank'] - _FI['best']['blank']):.0f}", T5=_T5, ME1=_p(_me[1.] / _me[2.2] - 1), ME2=_p(_me[.5] / _me[2.2] - 1), HD=_st2("deep"), HT=_st2("thickness first"), CUT8=_p(1 - _f * 12 / 8), R6=_p(_st[0] / 2 / _m0 - 1), RS25=_p(np.median(_sc(25))), RS40=_p(np.median(_sc(40))), RS80=_p(np.median(_sc(80))), CT=_p(np.mean(_ran)), N10=_pa("nn|0.10", 80), G10=_num.get(_pa("gp|0.10", 80), _pa("gp|0.10", 80)), N10a=_num.get(_pa("nn|0.10", 25), _pa("nn|0.10", 25)), G10a=_num.get(_pa("gp|0.10", 25), _pa("gp|0.10", 25)),
    MFS=f"{_fine:.2f}", BF=f"{_BU['best']['free']:.1f}", BFF=f"{_ff['free']:.1f}", BSK=f"{_BU['sketch']['free']:.0f}", MB3=f"{_b3['mass']:.2f}", TB3=f"{_b3['d'][5]:.1f}", PB3=_p(_b3["mass"] / _m0 - 1), FREE3=_p(1 - _best / _b3["mass"]), T1="\n".join("| " + " | ".join(map(str, r)) + " |" for r in _DI), T2=_T2, T3=_T3, REFN=f"{round(np.mean([a['runs'] for a in _R['ref']]), -2):,.0f}", M0=f"{_m0:.2f}", MS=f"{_st[0]:.2f}", H80=_md("hand", 80), S15=_md("seq", 15), S25=_md("seq", 25), S40=_md("seq", 40), N5=int((_at("seq", 40) < .05).sum()), W25=_p(_at("seq", 25).max()), HS15=_md("handscale", 15),
    SK=f"{1 / _f:.1f}", MSK=f"{_st[0] * _f:.2f}", PSK=_p(_st[0] * _f / _m0 - 1), CUT=_p(1 - _f), PASS=_num.get(_ok("quad") + _ok("gp") + _ok("nn"), _ok("quad") + _ok("gp") + _ok("nn")), PGP2=_ok("gp2"), PNN2=_ok("nn2"), OV80_nn=_p(np.median([_ov(a) for a in _q("nn")]) - 1), OV80_quad=_p(np.median([_ov(a) for a in _q("quad")]) - 1),
    MG80=_p(np.median([a["mass"] / _m0 for a in _q("gp2") + _q("nn2") if a["ok"]]) - 1), RNN80=_rep("nn", 80), RGP25=_rep("gp", 25), MF=f"{_best:.2f}", MF20=f"{_T[0]['fine']['mass']:.2f}", FREE=_p(1 - _best / _fine), FREEKG=f"{_fine - _best:.2f}", FREED=f"{3 * (_fine - _best):.2f}", SAVEKG=f"{_st[0] - _m0:.1f}", SAVED=f"{3 * (_st[0] - _m0):.0f}", SAVEY=f"{3 * (_st[0] - _m0) * 5:.0f}")

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "Design software promises lighter parts with the help of artificial intelligence. This paper counts how many simulations a small shop needs to find a light steel bracket with and without it, and how often a design that a model calls sound fails when it is checked. "
    f"The bracket has six dimensions and limits on stress and deflection. From the first sketch, changing one dimension at a time ended {_sub['H80']} above the lightest weight known. A guided search with a statistical model came within {_sub['S40']} after 40 simulations; "
    f"a simple search without any model, which scales each design to the plate thickness it needs, came within {_sub['L40']}, and with 25 simulations the two were level. Models trained once and then searched for their best design misled: of 240 designs promised to just meet the limits, {_sub['PASS']} passed the check. "
    "On shapes picked at random two of the three models were right about half the time, as they should be; it is the search that finds their hopeful errors. "
    f"Topology optimization gave a truss-like bracket {_sub['FREE']} lighter than the best simple shape, but cut from a larger plate and with a shorter weld. A check that no search had been told about mattered most: without sideways support, the lightest simple shape would buckle at {_sub['BF']} times its load. "
    "A shop should scale the thickness first, with buckling in mind, use a guided search for parts made in numbers, and check the final design for every way in which it can fail.")
