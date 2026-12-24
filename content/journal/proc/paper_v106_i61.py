"""Chmltech Online Journal, Vol. 106, Issue 61: a picking robot trained in simulation, tested under conditions it did not see.
Experiment: models/simreal/ (pickcell.py, policy.py, run.py, where.py, moved.py, summarize.py, results.json); figures: figure-scripts/simreal_figs.py.

Changelog
  V2 (Dec 23 2026): after an independent review. A clean pick of a neighboring bracket now counts as held (V1 failed it); fourth robot retrained and all tests and site practice rerun;
     each robot also tested on its own kind of training scene; test with the place of grip fixed added; slow-lift test added; claims softened and the after-the-fact steps disclosed.
  V1 (Dec 23 2026): first draft.
"""
import json, os
import numpy as _np
_H = os.path.dirname(os.path.abspath(__file__)); _R = json.load(open(os.path.join(_H, "models", "simreal", "results.json"), encoding="utf-8")); _ev = json.load(open(os.path.join(_H, "models", "evidence", "results.json"), encoding="utf-8")); _E = _ev["all"]["items"]; _W7 = "none one two three four five six seven eight nine ten".split(); _S, _HM, _T, _D = _R["site"], _R["home"], _R["tune"], _R["diff"]
SLUG = 'trained-in-simulation-tested-elsewhere-how-a-picking-robot-loses-its-skill-and-what-wins-it-back'
PUBLISHED = "2026-12-23"
META = dict(volume=106, issue=61,
    title='Trained in Simulation, Tested Elsewhere: How a Picking Robot Loses Its Skill and What Wins It Back',
    short_title='Sim-to-Real: How a Picking Robot Loses Its Skill',
    meta='Four robots held every part in a tidy scene and 64% to 89% on an unfamiliar site. Where they gripped the part explained most of the gap.',
    keywords=['simulation to reality', 'domain randomization', 'robotic grasping', 'physical AI', 'bin picking', 'robot testing', 'model confidence'])
DIVISION = "Division of Artificial Intelligence and Machine Learning"
REFS = {
 'j1': ('Lee, Q. F. (2026). Physical AI: Foundations, architectures and the simulation-to-reality gap. <em>Chmltech Online Journal, 105</em>(1).', 'https://www.chmltech.com/post/physical-ai-foundations-architectures-and-the-sim-to-real-gap'),
 'p3': ('Lee, Q. F. (2026). <em>Train in simulation, work in reality: Why robot demos fail on site</em>. Chmltech Insights.', 'https://www.chmltech.com/post/train-in-simulation-work-in-reality-why-robot-demos-fail-on-site'),
 'j56': ('Lee, Q. F. (2026). Who checked the numbers? Grading the published evidence on 41 physical AI deployments. <em>Chmltech Online Journal, 106</em>(60).', 'https://www.chmltech.com/post/who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments'),
 'tobin': ('Tobin, J., Fong, R., Ray, A., Schneider, J., Zaremba, W., &amp; Abbeel, P. (2017). Domain randomization for transferring deep neural networks from simulation to the real world. <em>IEEE/RSJ International Conference on Intelligent Robots and Systems</em>, 23–30.', 'https://doi.org/10.1109/IROS.2017.8202133'),
 'peng': ('Peng, X. B., Andrychowicz, M., Zaremba, W., &amp; Abbeel, P. (2018). Sim-to-real transfer of robotic control with dynamics randomization. <em>IEEE International Conference on Robotics and Automation</em>, 3803–3810.', 'https://doi.org/10.1109/ICRA.2018.8460528'),
 'mahler': ('Mahler, J., Liang, J., Niyaz, S., Laskey, M., Doan, R., Liu, X., Aparicio Ojea, J., &amp; Goldberg, K. (2017). Dex-Net 2.0: Deep learning to plan robust grasps with synthetic point clouds and analytic grasp metrics. <em>Robotics: Science and Systems XIII</em>.', 'https://doi.org/10.15607/RSS.2017.XIII.058'),
 'bous': ('Bousmalis, K., Irpan, A., Wohlhart, P., Bai, Y., Kelcey, M., Kalakrishnan, M., et al. (2018). Using simulation and domain adaptation to improve efficiency of deep robotic grasping. <em>IEEE International Conference on Robotics and Automation</em>, 4243–4250.', 'https://doi.org/10.1109/ICRA.2018.8460875'),
 'pinto': ('Pinto, L., &amp; Gupta, A. (2016). Supersizing self-supervision: Learning to grasp from 50K tries and 700 robot hours. <em>IEEE International Conference on Robotics and Automation</em>, 3406–3413.', 'https://doi.org/10.1109/ICRA.2016.7487517'),
 'levine': ('Levine, S., Pastor, P., Krizhevsky, A., Ibarz, J., &amp; Quillen, D. (2018). Learning hand-eye coordination for robotic grasping with deep learning and large-scale data collection. <em>The International Journal of Robotics Research, 37</em>(4–5), 421–436.', 'https://doi.org/10.1177/0278364917710318'),
 'zhao': ('Zhao, W., Queralta, J. P., &amp; Westerlund, T. (2020). Sim-to-real transfer in deep reinforcement learning for robotics: A survey. <em>IEEE Symposium Series on Computational Intelligence</em>, 737–744.', 'https://doi.org/10.1109/SSCI47803.2020.9308468'),
 'mujoco': ('Todorov, E., Erez, T., &amp; Tassa, Y. (2012). MuJoCo: A physics engine for model-based control. <em>IEEE/RSJ International Conference on Intelligent Robots and Systems</em>, 5026–5033.', 'https://doi.org/10.1109/IROS.2012.6386109'),
 'otsu': ('Otsu, N. (1979). A threshold selection method from gray-level histograms. <em>IEEE Transactions on Systems, Man, and Cybernetics, 9</em>(1), 62–66.', 'https://doi.org/10.1109/TSMC.1979.4310076'),
 'wilson': ('Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. <em>Journal of the American Statistical Association, 22</em>(158), 209–212.', 'https://doi.org/10.1080/01621459.1927.10502953'),
 'kg': ('Kress-Gazit, H., Hashimoto, K., Kuppuswamy, N., Shah, P., Horgan, P., Richardson, G., Feng, S., &amp; Burchfiel, B. (2024). <em>Robot learning as an empirical science: Best practices for policy evaluation</em>. arXiv:2409.09491.', 'https://arxiv.org/abs/2409.09491'),
 'sure': ('Badithela, A., Snyder, D., Zha, L., Mikhail, J., O’Kelly, M., Dixit, A., &amp; Majumdar, A. (2025). <em>Reliable and scalable robot policy evaluation with imperfect simulators</em>. arXiv:2510.04354.', 'https://arxiv.org/abs/2510.04354'),
}
_up = lambda x: int(_np.floor(x + .5)); _p = lambda v: f"{_up(round(100 * v, 6))}"      # halves go up
_ci = lambda d: f"{_p(d['ci'][0])} to {_p(d['ci'][1])}"
_nm = {"clean": "Tidy scene only", "looks": "+ varied looks", "mech": "+ varied mechanics", "informed": "+ marks and neighbors", "rule": "Written rule", "rule2": "Written rule, grip moved", "perfect2": "Grip moved, pose known exactly"}
_OW = _R["own"]; _T2 = "\n".join(f"| {_nm[k]} | {_p(_HM[k]['m'])}% | " + (f"{_p(_OW[k]['m'])}%" if k in _OW else "n/a") + f" | {_p(_S[k]['m'])}% | {_ci(_S[k])}% | " + (f"{_p(_S[k]['conf'])}%" if k in ("clean", "looks", "mech", "informed") else "n/a") + " |" for k in _nm)
_SP = _R["split"]; _T3 = "\n".join(f"| {lab} | {_SP[g]['n']} | " + " | ".join(_p(_SP[g][k]) for k in ("clean", "mech", "informed", "rule", "rule2")) + " |" for g, lab in (("alone", "Part lies alone"), ("one", "One neighbor"), ("two", "Two neighbors"), ("slippery", "Friction under 0.26"), ("middling", "Friction 0.26 to 0.33"), ("grippy", "Friction above 0.33")))
_ref = _R["tune_ref"]; _rg = lambda k: f"{_p(_np.mean(_ref[k]))} ({_p(min(_ref[k]))} to {_p(max(_ref[k]))})"; _tm = {k: {n: 100 * _np.mean(v) for n, v in d.items()} for k, d in _T.items()}
_T4 = "\n".join(f"| {lab} | {b} | " + " | ".join(f"{_up(_tm[k][n])} ({_p(min(_T[k][n]))} to {_p(max(_T[k][n]))})" for n in ("50", "200", "800")) + " |" for k, lab, b in (("mech", "Varied looks and mechanics", _rg("mech_none")), ("clean", "Tidy scene only", _rg("clean_none")), ("scratch", "Nothing: site picks alone", "n/a")))
BODY = r"""
## Introduction

A robot that learned to pick parts in simulation works well in the simulation. The demonstration that follows is usually filmed there, or in a laboratory made to resemble it. What a plant wants to know is what happens on its own bench, with its own lamps, oil and clutter.

The drop between the two has a name, the simulation-to-reality gap, and an earlier issue of this journal set out its causes [@j1]. The common remedy is to vary the simulation during training, so that the real world looks like one more variation. Tobin and colleagues did this for pictures and located objects on a real table without any real training images [@tobin]. Peng and colleagues did it for mass, friction and delay [@peng]. A survey lists many descendants [@zhao]. The remedy works often enough to have become routine. How much of it a given job needs, and which part, is less often measured.

This paper measures it for one small job. Four versions of the same picking robot are trained in simulation, each with one more kind of variation than the last. They are compared with a rule written by hand, first in a tidy scene and then under conditions that differ from it. Four questions follow from what a buyer has to decide:

- Which changes on site hurt, and which do not?
- Does a perfect score in a tidy scene say anything about the site?
- Does the robot know when it is out of its depth?
- What do some practice picks at the site add?

**No real robot was used.** The "site" is a second simulation, harder than the training scenes and kept out of all training. That makes every condition controllable and every pick repeatable. It also means that the numbers describe a gap between two simulations. A real site holds effects that neither simulation has, so the size of the gap there may be quite different. Section 5 returns to this.

## The Job and the Robots

### 2.1 One pick

The part is an L-shaped steel bracket 70 mm long and about 186 g in weight, lying on a tray. A camera above takes one gray picture of 80 by 80 pixels, 2 mm to the pixel. The robot chooses a place and an angle, closes a two-finger gripper with 6 N on each finger, lifts the part 100 mm, moves it 100 mm sideways and back in about half a second, and has succeeded if exactly one bracket has come up and is still held and level. Where several brackets lie on the tray, any one of them will do. The physics and the pictures both come from the MuJoCo simulator [@mujoco]. Figure 1 shows one pick.

FIG s1-one-pick || One pick, from picture to outcome. || Diagram in four steps. A gray camera picture of an L-shaped bracket; a map of the tray in blue where darker places are more likely to hold, with a cross at the chosen place; a gripper that closes, lifts and moves sideways; and two outcomes, held or dropped. A bar below says that outcomes of 24,000 practice picks are used in training and nothing is fed back in testing. ||

### 2.2 Four learned robots

Each learned robot is a small neural network that looks at a window of the picture and estimates the chance that a grasp there will hold. At work it scores 7,938 places and angles and takes the best. This is the plan of Dex-Net and similar systems [@mahler], scaled down to train on an ordinary processor.

The four differ only in the scenes they practiced in. Each saw 6,000 pictures and made four practice picks on each, 24,000 in all, at places set by a script that knew where the part lay: half spread at random around it, half close to grips that make sense on one leg or the other. Between 23% and 32% of them held. Every version was trained three times from different starting values, because one training run can be lucky. The three share the same practice picks.

- **Tidy scene only.** The bracket anywhere on a clean dark tray under a steady lamp.
- **Plus varied looks.** The brightness and place of the lamp, shadows, shine, camera noise, and the gray of tray and part change from picture to picture.
- **Plus varied mechanics.** Also friction from 0.15 to 0.70, part size within 10%, grip force from 5 to 7 N, a camera up to 6 mm out of place and 12 mm too high or low, and a hand turned by up to 4 degrees.
- **Plus marks and neighbors.** Also scratches and stains on the tray, slight blur, and up to two other brackets close by. This is what a visit to the site would have shown.

Figure 2 gives examples.

FIG s2-what-each-robot-saw || What the robots saw in training, and the site they were tested on. The set with varied looks is drawn like the second row. || Grid of small gray pictures in four rows. Tidy scene: a light bracket on a uniform dark tray. Varied looks and mechanics: brightness and shadows differ from picture to picture. With marks and neighbors: stains, scratches and other brackets appear. The site: dim, stained trays with shadows and other brackets close by. ||

### 2.3 A rule written by hand

The comparison is what a careful engineer could write in a day or two. It splits the picture into light and dark at a level set from the picture itself [@otsu], slides the known outline of the bracket over it to find the best match, and grips the bracket at a place taught once: on the long leg, a little outside its middle. It has no training and one taught point.

A second benchmark is given the exact position of the part. It shows what is left when seeing is perfect, so that all remaining losses are losses of grip.

### 2.4 Tests

Every robot meets the same scenes and the same pictures. The tests are 600 picks in tidy scenes, 200 picks for each of {NC} single changes, and 600 picks at the site. For the learned robots each figure is the mean of the three networks. Intervals are 95%: Wilson's for a single robot [@wilson], and for the learned ones intervals found by redrawing networks and scenes at random. With three networks these are rough, and they leave out what a different set of practice picks would have changed.

At the site everything is a little off at once. Friction is between 0.19 and 0.40, grip force between 5 and 6.5 N, and part size within 4%. The tray has stains of the same kind as the fourth robot saw, though none of the same ones. The lamp stands to one side with shadows on. The camera has moved 3 mm sideways and up to 8 mm in height, its picture is slightly blurred, and the hand is turned by a degree or two. There are none, one or two neighbors.

A fourth test gives each learned robot 200 fresh scenes of the kind it was trained on.

## Results

### 3.1 The tidy score says nothing

In tidy scenes every robot held every part: 600 out of 600 for all twelve networks, and for the rule. Anyone shown only this test would call them equal.

At the site they held {S1}%, {S2}%, {S3}% and {S4}% (Table 1). The robot trained in the tidy scene dropped more than a third of its parts. Figure 3 shows the fall.

TABLE Parts held in the tidy scene, in each robot's own kind of training scene, and at the site. || 600 picks each for the tidy scene and the site, 200 for each network in its own training scenes. "How sure" is the network's own average estimate, at the site, that the grasp it chose would hold.
| Robot | Tidy scene | Own training scenes | Site | 95% interval, site | How sure, site |
{T2}

FIG fig1-the-gap || Parts held in the tidy test scene and at the site. || Chart with six columns. All six robots reach 100 percent in the tidy scene. At the site the tidy-trained robot falls to {S1} percent, the one with varied looks to {S2}, with varied mechanics to {S3}, with marks and neighbors to {S4}, the written rule to {S5}, and the rule with its grip moved to {S6}. A dashed line at {S7} percent marks the moved grip with the pose known exactly. ||

All of them met the same scenes, so the steps between them can be compared on the same picks. Varied looks added {D2} points (95% interval {D2C}). Varied mechanics added {D1} ({D1C}). Marks and neighbors added {D3} more ({D3C}).

The two better robots had harder lessons. In scenes of their own training kind they held {W3}% and {W4}%, partly because some parts there are too slippery for any grip. For the fourth robot the site was no harder than school.

### 3.2 Light did not matter; grip and camera did

Single changes show why. Figure 4 lists them. For light, lamp position, tray gray and tray marks it gives only the hardest level tried, because the easier ones were no different.

FIG fig2-success-by-condition || Parts held, in percent, after one change at a time. The last row changes everything at once. || Table drawn as a heat map with a row for each condition and a column for each robot. The rows for light, lamp, pale tray, marked tray and neighboring parts are at 98 to 100 percent for all robots. A camera knocked 9 mm lowers all that rely on the picture to between {K1} and {K2}. Friction of 0.22 and parts 20 percent larger bring the two robots without varied mechanics down to between 14 and 24 percent and leave most of the others above 95. At friction 0.19 every robot scores zero. ||

An eighth of the light, a lamp half a meter to one side, a pale tray, a stained tray and other brackets close by cost next to nothing, even to the robot that had seen only the tidy scene. The bracket stays the brightest thing in the picture, and each picture is brought to the same average and contrast before the network sees it. A shiny part on a shiny tray would be a different story. For this job, the variation most often recommended was the one least needed. It still gave {D2} points at the site. The place of grip does not explain them, and this study cannot say what does.

What did hurt was physical.

- **Oily parts.** At a friction of 0.25 the two robots without varied mechanics fell to {O1}% and {O2}%. The other two and the rule held everything. At 0.22 the rule began to slip as well, at {O3}%.
- **Larger parts.** A bracket 20% larger is 73% heavier. The same two robots held {Z1}% and {Z2}%, the others {Z3}% or more. No supplier's tolerance is that wide. The test stands for a wrong or heavier part in the tray.
- **A knocked camera.** At 9 mm every robot that relies on the picture lost roughly a third to a half of its picks. Training with a camera up to 6 mm out of place did not help. If anything it hurt: the robots that had it held {K3}% and {K1}%, the one with varied looks alone {K4}%. Recalibration is the cure.

At a friction of 0.19 every robot scored zero, including the one that knew the exact position. Two fingers at 6 N can then carry about 2.3 N. The bracket weighs 1.8 N, and lifting it at the speed used here adds about 0.5 N, which is already too much. No choice of grip helps. A gentler movement does: at half the speed the moved grip held 100 parts out of 100. (At a quarter of the speed the part crept out of the fingers again, which may be a quirk of the simulated contact.)

### 3.3 What the better robots had learned

The robot with varied mechanics took hold somewhere else.

In the tidy scene almost any grasp squarely on the bracket holds, so nothing in training favors one over another. The tidy robot gripped the short leg in {L1}% of its site picks. With friction and weight varied, poor grasps begin to slip in practice, and the network moved to the long leg in {L3}% of them, close to the point where the bracket balances. A part gripped there does not try to turn in the fingers.

That is only a pattern, so it was put to a test. Each network was run through the 600 site scenes again and allowed to choose only among grasps within 7 mm and 17 degrees of the balance grip on any bracket in view. (The simulation supplied the brackets' positions for this test only.) All four then held {M1}%. The {D1} points that varied mechanics had added shrank to {MG}. The place of grip is what it had taught.

It also suggested a check on the rule. Its one taught point was put by eye, 6 mm outside the middle of the long leg, which happens to be away from the balance point. Figure 5 shows what other points would have given at the site, measured on 300 separate scenes with the position known.

FIG fig3-where-to-hold || Parts held at the site by place of grip on the long leg, with the position of the part known exactly. || Line chart. The horizontal axis is the place of grip in millimeters from the balance point; the vertical axis is parts held. The line rises to about 92 percent close to the balance point and falls to 80 percent at the taught place 15 millimeters away and below 30 percent at 27 millimeters. ||

Moving the taught point by 12 mm, to the place on the leg nearest the balance point, took the rule from {S5}% to {S6}% on the test scenes, about two points ahead of the best learned robot ({RG}).

This should not be read as a defeat for learning. The new point came from 2,400 simulated picks at the site, made after the first results were in, and the rule is also told the outline of the part. The simulation is what showed where the point should be. But the lesson, once found, could be carried by either robot. The moved grip has a price too: with the camera knocked 9 mm it held {K5}% where the old one held {K2}%.

### 3.4 Sure and wrong

A robot that knows its limits could stop and call for help. Figure 6 compares how sure the networks were with how often they were right.

FIG fig4-sure-and-wrong || How sure each network was that its grasp would hold, and how often it held. || Bar chart with four groups. In the tidy scene success is 100 percent and confidence between 95 and 100 percent. At the site the first two networks are still about 100 percent sure while holding {S1} and {S2} percent. The last two are {C3} and {C4} percent sure while holding {S3} and {S4} percent. ||

At the site the tidy robot was on average {C1}% sure of its grasp and held {S1}%. Its confidence did not move when its performance fell by a third. A rule that stops the line when the network is unsure would almost never have stopped it.

The robots with varied mechanics were less extreme, at {C3}% and {C4}% sure, and still above what they achieved. That was not the site's doing: in their own training scenes they were as sure and did no better. Their estimates carry a weak signal. Given one pick that held and one that dropped, the network had rated the good one higher in {AU}% of the pairs, where guessing gives 50%. Picks they were at least 90% sure of held {K8}% and {K9}% of the time. The network's own estimate is no substitute for counting.

### 3.5 Where the site's losses come from

Table 2 splits the 600 site picks by what lay on the tray.

TABLE Parts held at the site, in percent, by scene. || Each group mixes all other site conditions. The first three rows and the last three rows each add up to 600 picks.
| Scenes | Picks | Tidy only | + mechanics | + marks, neighbors | Rule | Rule, grip moved |
{T3}

Friction does most of the damage. On the slipperiest third of the parts the tidy robot held {F1}% and the best learned robot {F4}%. On the least slippery third nearly every robot held 90% or more. Neighbors make little difference. With the grip moved and the position known exactly, {S7}% held. So about {G1} points of the best robot's shortfall is in what it sees and where it chooses to grip, and {G2} points in what this grip can hold at this force and speed.

### 3.6 Practice at the site

The usual next step is to let the robot practice where it will work. Each robot made up to 800 trial picks at the site, was trained further on the outcomes, and was then tested on 400 new site scenes. A third version skipped simulation and learned from site picks alone. Its picks were placed by the script of Section 2.2, which knows where the part lies, a help that no real site would give. Table 3 and Figure 7 give the results.

TABLE Parts held at the site after practice there, in percent. || Mean of three networks, with the lowest and highest in parentheses. Each of the three has its own 400 test scenes, the same for every cell of the table. They are not the scenes of Table 1, so the first column differs a little from it.
| Started from | No practice | 50 picks | 200 picks | 800 picks |
{T4}

FIG fig5-practice-at-the-site || Parts held at the site by number of practice picks made there. Small dots are single networks. || Line chart with none, 50, 200 and 800 practice picks on the horizontal axis and parts held at the site on the vertical axis. {ALT5} ||

{TUNE}

## Discussion

### 4.1 What this says about a demonstration

Here a perfect score in the tidy scene carried no information. Twelve networks had it, and at the site the best of them was {SP} points better than the worst. Published deployments seldom help: in a companion review of 41 of them, {OK7} gave a success rate and {OK2} said how many attempts it rests on [@j56]. The useful question to a supplier is not how often the robot succeeds. It is which conditions were changed on purpose, by how much, and what the score was then. The research community has begun to ask its own authors for the same [@kg].

None of these robots is ready to work alone, either. At 60 picks an hour, {S4}% held means six or seven parts an hour dropped or missed, and a person who has to stay close. Going from {S4}% to 99% is a matter of about ten times fewer failures. Better sight would not get there. Even with the position known exactly, this grip at this speed stops at {S7}%.

### 4.2 What to vary

The result does not say that looks never matter. In Tobin's work the real scenes held other objects and partly hidden ones, and the pose of the simulated camera was varied as well [@tobin]. There, variation in looks was what made the transfer work. It says that the variation has to match what will differ on site, and that guessing can go wrong. Here two cheap tests, a drop of oil and a heavier part, would have pointed to friction and weight as the things to vary.

A visit to the site before training is cheap too. The fourth robot differs from the third only by things a visitor with a phone camera would have noticed, and gained {D3} points. Fifty practice picks at the site gave the third robot about as much.

### 4.3 Fix the cell first

The largest losses found here have cures that involve no learning. A stiff camera mount and a weekly check should prevent the knocked camera. More grip force, a rubber pad or a slower lift should remove most of the slipping; of these only the slower lift was tried here. An article in our Insights series lists related measures, such as bolting down the camera and adding tray stops [@p3]. Learning earns its place on what remains.

CALLOUT Before accepting a robot trained in simulation, change five things on purpose: oil on the part, a heavier part, a second part close by, the lamp, and the camera by a few millimeters. Count 50 picks for each. The change that hurts is the one to fix or to train for.

### 4.4 How many picks a test needs

With 50 picks and 40 held, the 95% interval runs from about 67% to 89%. Fifty picks each will usually tell a 64% robot from an 89% one, in nearly nine tries out of ten. That is enough to find a change that ruins performance, which is the purpose of the five tests above. To tell 80% from 90% takes about 200 picks for each robot, and 80% from 85% about 900. Methods that pair a few real trials with many simulated ones can save part of the testing; one recent study reported about 20% to 25% [@sure].

## Limits

**The site is simulated.** Nothing here was run on a robot. Both sides of the comparison share the same contact model, the same rigid fingers and the same idea of what a camera is. Real fingers bend and wear, oil is uneven, and light reflects in ways this renderer does not draw. The ranking of the robots may survive on hardware; the percentages should not be expected to.

**The site was designed by the author.** Its friction range was set after pilot runs, so that the test was neither trivial nor hopeless, and before any of the reported networks were trained. The third and fourth robots practiced on ranges of friction, size, force and camera position that include the site's. That is what a well-informed builder would do, and it favors them.

**One part, one small network.** A bracket with an awkward balance point rewards a well-chosen grip. A cube would not. A larger network trained on many objects may carry over better, and large real data sets exist: 50,000 tries in one early study [@pinto] and more than 800,000 in another [@levine]. The rule needs an outline of the part, so it would have to be taught again for each new one. The learned robots would need new training as well.

**One movement.** Lift and swing always followed the same path at the same speed. At another speed the friction at which parts begin to slip would be different.

**Some steps came after the first results.** The moved grip, the test with the place of grip fixed, the gentler retraining and the slow lift were all added later, to explain what had been found. A first version of the study also counted a clean pick of a neighboring bracket as a failure. A review caught it, and everything the error touched was run again.

**Three networks per version is few.** The spread between them was small in the first tests and much larger after practice at the site. No correction was made for the number of comparisons. The step of {D1} points would survive one; the two steps of {D2} and {D3} are less certain.

## Conclusion

Four robots trained in simulation were equal at 100% in a tidy scene and held {S1}% to {S4}% of the parts at an unfamiliar, simulated site. Varied light and gray tones, the first thing usually tried, added little. Varied friction, size and camera position added {D1} points, and a test with the place of grip fixed showed why: they had taught the robot to hold the part near its balance point. A hand-written rule that was given the same point did as well.

The robots gave almost no useful warning of their own failure. Practice on site helped less than varying the right things beforehand. For one part in one simulated cell that is a small basis for advice. The author's own order for a plant would be to visit, fix what can be fixed, change conditions on purpose and count, and only then to train for what is left.
"""
_f = _p; _i2 = lambda a, b: f"{_sg(a)} to {_sg(b)}"; _sg = lambda x: ("−" if _up(round(100 * abs(x), 6)) and x < 0 else "") + f"{_up(round(100 * abs(x), 6))}"
_cnd = {c["label"]: c for c in _R["cond"]}; _oil, _big, _cam = _cnd["Oily parts: friction 0.25"], _cnd["Size off: 20% large"], _cnd["Camera knocked: 9 mm"]
_d = lambda k: _sg(_D[k][0]); _dc = lambda k: _i2(*_D[k][1:]); _g = _R["gain"]; _gg = lambda k: _sg(_g[k][0]); _gc = lambda k: _i2(*_g[k][1:])
TUNE = f"""Practice helped the weak robot most. The tidy robot gained {_gg('clean_800')} points from 800 picks (95% interval {_gc('clean_800')}), and at {_up(_tm['clean']['800'])}% was still behind where the robot with varied mechanics had started. That better robot gained {_gg('mech_50')} points after 50 picks ({_gc('mech_50')}) and showed no clear gain after 200 or 800. At one pick a minute, 800 picks take more than 13 hours of robot time, with a person to fetch the dropped parts.

Learning from the site alone reached {_up(_tm['scratch']['50'])}% with 50 picks and did not improve with 800. Bousmalis and colleagues found that simulation, combined with a method that makes its pictures look real, could cut the real picks needed for a given performance by up to 50 times [@bous]. That was not measured here, but within the 800 picks and the simple recipe tried, a well-chosen simulation was worth more than practice on site.

Why more practice did not help more is not settled. One possible reason is that the camera cannot see oil: the same good grasp holds a dry part and drops an oily one, and the two pictures look alike. Others are that the practice picks crowd around what the robot already prefers, and that the way of retraining was poor. In the runs above half of every training batch came from the site. A gentler mix, one in eight, gave the better robot {_gg('mech_gentle')} points from 800 picks ({_gc('mech_gentle')}): more dependable, and small."""
ALT5 = f"The robot started from varied mechanics goes from {_np.mean(_ref['mech_none']) * 100:.0f} percent to {_up(_tm['mech']['50'])}, {_up(_tm['mech']['200'])} and {_up(_tm['mech']['800'])}. The one started from the tidy scene goes from {_np.mean(_ref['clean_none']) * 100:.0f} to {_tm['clean']['50']:.0f}, {_tm['clean']['200']:.0f} and {_tm['clean']['800']:.0f}. Without simulation the result stays between 60 and 70."
_sub = dict(T2=_T2, T3=_T3, T4=_T4, TUNE=TUNE, ALT5=ALT5, NC=len(_R["cond"]) - 2, S1=_f(_S["clean"]["m"]), S2=_f(_S["looks"]["m"]), S3=_f(_S["mech"]["m"]), S4=_f(_S["informed"]["m"]), S5=_f(_S["rule"]["m"]), S6=_f(_S["rule2"]["m"]), S7=_f(_S["perfect2"]["m"]),
 D1=_d("mech-looks"), D1C=_dc("mech-looks"), D2=_d("looks-clean"), D2C=_dc("looks-clean"), D3=_d("informed-mech"), D3C=_dc("informed-mech"), O1=_f(_oil["clean"]), O2=_f(_oil["looks"]), Z1=_f(_big["clean"]), Z2=_f(_big["looks"]), Z3=_f(min(_big[k] for k in ("mech", "informed", "rule", "rule2"))), O3=_f(_cnd["Oily parts: 0.22"]["rule"]), W3=_f(_OW["mech"]["m"]), W4=_f(_OW["informed"]["m"]), K1=_f(_cam["informed"]), K2=_f(_cam["rule"]), K3=_f(_cam["mech"]), K4=_f(_cam["looks"]), K5=_f(_cam["rule2"]),
 L1=_f(_R["place"]["clean"][1]), L3=_f(_R["place"]["mech"][0]), M1=_f(_R["limited"]["clean"]), M2=_f(_R["limited"]["looks"]), M3=_f(_R["limited"]["mech"]), M4=_f(_R["limited"]["informed"]), MG=f"{100 * _R['limited_gap'][0]:.0f} ({_i2(*_R['limited_gap'][1:])})", RG="95% interval " + f"{100 * -_D['informed-rule2'][2]:.1f} to {100 * -_D['informed-rule2'][1]:.1f}", AU=_f(_R["auc"]), OK7=_W7[_E["ok"]], OK2=_W7[_ev["all"]["ok_tries"]],
 C1=_f(_S["clean"]["conf"]), C3=_f(_S["mech"]["conf"]), C4=_f(_S["informed"]["conf"]), K8=_f(_S["mech"]["sure_ok"]), K9=_f(_S["informed"]["sure_ok"]), F1=_f(_SP["slippery"]["clean"]), F4=_f(_SP["slippery"]["informed"]), G1=_f(_S["perfect2"]["m"] - _S["informed"]["m"]), G2=_f(1 - _S["perfect2"]["m"]), SP=f"{100 * (max(_S['informed']['seeds']) - min(_S['clean']['seeds'])):.0f}")
for _k in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _k + "}", str(_sub[_k]))
assert _HM["clean"]["m"] == _HM["informed"]["m"] == _HM["rule"]["m"] == 1 and _g["mech_800"][1] < 0 < _g["mech_800"][2] and _g["mech_200"][1] < 0 and _D["informed-rule2"][2] < 0 and all(_up(100 * v) == 91 for v in _R["limited"].values())
ABSTRACT = ("A robot that learns in simulation is usually shown working in tidy surroundings. This paper asks what is left elsewhere. Four versions of a robot that picks a steel bracket from a tray were trained in simulation, each on 24,000 practice picks with one more kind of variation than the last, and compared with a rule written by hand. "
 "No real robot was used: the unfamiliar site is a second, harder simulation kept out of training. All robots held every one of 600 parts in tidy scenes. "
 f"At the site they held {_sub['S1']}%, {_sub['S2']}%, {_sub['S3']}% and {_sub['S4']}%. Varied light and gray tones, the usual first step, added {_sub['D2']} points; varied friction, size and camera position added {_sub['D1']}. When every robot was made to grip near the balance point of the part, that advantage vanished and all held about 91%: where to hold is what the better robots had learned. "
 f"Moving the grip of the hand-written rule by 12 mm took it from {_sub['S5']}% to {_sub['S6']}%. The first robot was close to 100% sure of its picks while it dropped more than a third. Up to 800 practice picks at the site helped the weakest robot by {_gg('clean_800')} points and the better one little. "
 "One part in one simulated cell is a narrow basis. It suggests visiting first, fixing the cell, and changing conditions on purpose and counting before any more training.")
DOWNLOADS = [{'file': 'chmltech-sim-to-real-picking.zip', 'label': 'The experiment', 'note': 'Pick cell, robots, tests and results.json with every number in the paper (Python 3 with numpy, scipy, jax and mujoco)'}, {'file': 'pick_cell_v106_i61.py', 'label': 'The pick cell alone', 'note': 'pickcell.py: scenes, pictures and grasps in MuJoCo'}]
DOWNLOADS_BOX = {'button': 'Experiment code', 'note': 'Free, no sign-up. Try your own part, tray and friction.', 'title': 'Download the simulation'}
