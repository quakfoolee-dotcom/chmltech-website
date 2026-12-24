"""Chmltech Online Journal, Vol. 106, Issue 62: fixed robot, mobile robot or leased humanoid for one tote-moving job.
Model: models/robotpay/ (model.py, whatif.py, results.json); figures: figure-scripts/robotpay_figs.py.

Changelog
  V2 (Dec 23 2026): after an independent review. Model revised (resale value for both purchases, conveyor share from walking and lifting, mobile pace and running time as inputs,
     one humanoid returned after a year if it loses money); worth of information recomputed and compared with price quotes; lease price needed to beat the other machines added; all numbers new.
  V1 (Dec 23 2026): first draft.
"""
import json, os
_H = os.path.dirname(os.path.abspath(__file__)); _R = json.load(open(os.path.join(_H, "models", "robotpay", "results.json"), encoding="utf-8")); _C = _R["cases"]
SLUG = 'fixed-robot-mobile-robot-or-leased-humanoid-payback-for-one-tote-moving-job-under-uncertainty'
PUBLISHED = "2026-12-23"
META = dict(volume=106, issue=62,
    title='Fixed Robot, Mobile Robot or Leased Humanoid? Payback for One Tote-Moving Job Under Uncertainty',
    short_title='Fixed Robot, Mobile Robot or Leased Humanoid?',
    meta='One tote-moving job, three machines, 200,000 draws of price and performance: the size of the job decides what pays, and a leased humanoid does not yet.',
    keywords=['automation economics', 'humanoid robots', 'autonomous mobile robots', 'robots as a service', 'Monte Carlo simulation', 'value of information', 'payback', 'small and medium-sized enterprises'])
DIVISION = "Division of Artificial Intelligence and Machine Learning"
REFS = {
 'j3': ('Lee, Q. F. (2026). Safety, reliability and economics of deploying physical AI. <em>Chmltech Online Journal, 105</em>(3).', 'https://www.chmltech.com/post/safety-reliability-and-economics-of-deploying-physical-ai'),
 'p9': ('Lee, Q. F. (2026). <em>Your first physical AI project: Cost, payback and a 90-day pilot</em>. Chmltech Insights.', 'https://www.chmltech.com/post/your-first-physical-ai-project-cost-payback-and-a-90-day-pilot'),
 'p5': ('Lee, Q. F. (2026). <em>Moving material: Mobile robots, forklifts or humanoids?</em> Chmltech Insights.', 'https://www.chmltech.com/post/mobile-robots-forklifts-or-humanoids-moving-material'),
 'j56': ('Lee, Q. F. (2026). Who checked the numbers? Grading the published evidence on 41 physical AI deployments. <em>Chmltech Online Journal, 106</em>(60).', 'https://www.chmltech.com/post/who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments'),
 'sec': ('Churchill Capital Corp XI and Agility Robotics. (2026, October 6). <em>Analyst &amp; investor day</em> [Presentation, Exhibit 99.1]. U.S. Securities and Exchange Commission.', 'https://www.sec.gov/Archives/edgar/data/2074973/000121390026107261/ea030784201ex99-1.htm'),
 'trr': ('The Robot Report. (2026, October). <em>Agility and GXO Logistics plan expanded deployment of Digit humanoid</em>.', 'https://www.therobotreport.com/agility-gxo-logistics-plan-expanded-deployment-digit-humanoid/'),
 'siemens': ('Siemens AG. (2026, April 16). <em>Siemens and Humanoid bring Physical AI to the factory floor</em> [Press release].', 'https://assets.new.siemens.com/siemens/assets/api/uuid:8aa36241-8a03-4966-aedc-cc0b4f04945d/HQDIPR202604157381EN.pdf'),
 'jobbank': ('Government of Canada, Job Bank. (2026). <em>Material handler in British Columbia: Wages</em>.', 'https://www.jobbank.gc.ca/marketreport/wages-occupation/16666/BC'),
 'boc': ('Bank of Canada. (2026). <em>Daily exchange rates</em>.', 'https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/'),
 'amr': ('Physical AI Lab. (2026). <em>How much does an AMR cost in 2026? Robot price, fleet software, integration and total cost</em>.', 'https://physicalailab.io/en/amr-cost-price-integration-tco-2026/'),
 'dij': ('Dijipedya. (2026, October). <em>AMR robot price and AGV cost 2026: Warehouse robots</em>.', 'https://dijipedya.com/en/amr-agv-robot-price/'),
 'conv': ('Bay Street Lending. (2026, September). <em>Conveyor system financing: What a conveyor system costs in 2026</em>.', 'https://www.baystreetlending.com/capital-solutions/equipment-financing/conveyor-systems'),
 'conv2': ('Yutuo Conveyor. (2026, July). <em>Conveyor system cost breakdown 2026: What you actually pay per foot</em>.', 'https://yutuokeji.com/conveyor-system-cost-breakdown-2026-what-you-actually-pay-per-foot/'),
 'beng': ('Bengtsson, J. (2001). Manufacturing flexibility and real options: A review. <em>International Journal of Production Economics, 74</em>(1–3), 213–224.', 'https://doi.org/10.1016/S0925-5273(01)00128-1'),
 'salt': ('Saltelli, A., Annoni, P., Azzini, I., Campolongo, F., Ratto, M., &amp; Tarantola, S. (2010). Variance based sensitivity analysis of model output. Design and estimator for the total sensitivity index. <em>Computer Physics Communications, 181</em>(2), 259–270.', 'https://doi.org/10.1016/j.cpc.2009.09.018'),
 'jansen': ('Jansen, M. J. W. (1999). Analysis of variance designs for model output. <em>Computer Physics Communications, 117</em>(1–2), 35–43.', 'https://doi.org/10.1016/S0010-4655(98)00154-4'),
 'howard': ('Howard, R. A. (1966). Information value theory. <em>IEEE Transactions on Systems Science and Cybernetics, 2</em>(1), 22–26.', 'https://doi.org/10.1109/TSSC.1966.300074'),
 'strong': ('Strong, M., Oakley, J. E., &amp; Brennan, A. (2014). Estimating multiparameter partial expected value of perfect information from a probabilistic sensitivity analysis sample: A nonparametric regression approach. <em>Medical Decision Making, 34</em>(3), 311–326.', 'https://doi.org/10.1177/0272989X13505910'),
}
_k = lambda x: f"{x / 1000:,.0f}".replace("-", "−"); _p = lambda x: "under 1%" if 0 < x < .005 else f"{100 * x:.0f}%"
_nm = dict(fixed="Conveyor and fixed arm", mobile="Mobile robot", humanoid="Leased humanoid"); _HR = {"1 shift, 1,250 h": "1,250 h, 1 shift", "2 shifts, 2,500 h": "2,500 h, 2 shifts", "2 shifts, 4,000 h": "4,000 h, 2 shifts", "3 shifts, 6,000 h": "6,000 h, 3 shifts", "3 shifts, 12,000 h": "12,000 h, 3 shifts"}
_pb = lambda v: f"{v['pb'][1]:.1f} years" if v["pb"][1] and v["pb"][1] < 15 else "never"
_T3 = "\n".join(f"| {_HR[c]} | " + " | ".join(f"**{_k(v[k]['npv'][3])}** ({_k(v[k]['npv'][1])} to {_k(v[k]['npv'][5])}); {_p(v[k]['pos'])}; {_pb(v[k])}" for k in _nm) + " |" for c, v in _C.items())
_T5 = "\n".join(f"| {n} | " + " | ".join(f"{_k(v[k][0])} ({_p(v[k][1])})" for k in _nm) + f" | {_p(v['fixed_beats_mobile'])} |" for n, v in _R["robust"].items())
_T4 = "\n".join(f"| {n} | {_k(x)} | {_k(y)} |" for n, x, y in [["The maker's assumptions in this model", *_R["maker"][0][1:]], *_R["maker"][1:]])
_f, _w, _e, _fm = _R["fee_even"], _R["fee_what_if"], _R["evppi"], _R["fee_match"]; _r = lambda x, n=-2: f"{round(x, n):,.0f}"
_c6 = _C["3 shifts, 6,000 h"]; _c4 = _C["2 shifts, 4,000 h"]; _c2 = _C["2 shifts, 2,500 h"]; _so = {k: dict(zip(_R["K"], v["T"])) for k, v in _R["sobol"].items()}
_v = lambda x: "0" if x < 50 else f"{round(x, -2):,.0f}"; _T6 = "\n".join(f"| {lab} | " + " | ".join(_v(_e[n][k]) for n in ("2 shifts, 2,500 h", "2 shifts, 4,000 h", "3 shifts, 6,000 h")) + " |" for k, lab in (("quotes", "Firm quotes for all the purchases"), ("split", "How the work splits between walking and lifting"), ("stop", "The yearly chance that the job moves or ends"), ("mobile", "The mobile robot's pace, running time and helper time"), ("robot", "The humanoid's pace, running time and helper time")))
BODY = r"""
## Introduction

A plant has a dull job: totes of parts have to be carried 60 meters from machining to the wash line and lifted onto a conveyor. A person does it now. Three machines could. A conveyor with a robot arm at the end is the oldest answer. A mobile robot that drives itself is the common one today. And since 2026 the makers of humanoids offer them by the month, and one has put an assumed price in a public filing.

The last fact makes a comparison possible that was guesswork a year ago. Agility Robotics, which went public in 2026, told investors that it assumes US$8,500 a month for one of its robots, with a one-time fee of about US$25,000 to deploy it [@sec]. Its illustration for a customer gives a payback of about 1.1 years if the robot is bought and calls it immediate if it is leased [@sec]. In August 2026 the chief executive of GXO, one of its first users, said his company had not yet earned a return on humanoids and expected to wait a couple of years [@trr].

An earlier issue of this journal set out the arithmetic of payback for a robot that learns and worked one example with fixed inputs [@j3]. Two of its conclusions carry over: hours of use dominate, and reliability is an economic quantity. Fixed inputs, though, hide how unsure each one is. Nobody can say today how fast a leased humanoid will work in a given plant, or whether the job will still be there in three years.

This paper treats every uncertain input as a range and asks four questions. Which of the three machines pays for this job, and how often? Which unknown matters most? What would a humanoid have to cost? And what is it worth to find out before signing?

## The Job and the Three Machines

The job is measured by the person-hours it takes in a year. That number, and not the count of robots, is what a machine can save. Figure 1 shows the job and what each machine takes over.

FIG s1-one-job-three-machines || One job, three machines. Dark bars show the part of the work each takes over; light bars show what stays with people. || Three rows. Each row shows the route from machining to the wash line, 60 meters. First row: a conveyor with an arm at the end takes over carrying and lifting off, a person sets totes on. Second row: a wheeled robot takes over carrying, people do most of the lifting at both ends. Third row: a humanoid does lifting and carrying, more slowly than a person and with some help. ||

- **Conveyor and fixed arm.** Powered roller conveyor for the whole distance, and a programmed arm in a guarded cell that sets totes on the wash line. It takes over nearly all the walking and about half of the lifting, because a person still puts totes on at the start. If the job moves, the conveyor is scrap and part of the arm cell can be used elsewhere.
- **Mobile robot.** One unit with a charger, fleet software and a top module, the rollers or lift on its back that take the tote. It takes over most of the walking and, depending on the module, a part of the lifting. If the job ends it can be sent to another.
- **Leased humanoid.** It does the lifting and the carrying, at its own pace, and people do what it cannot get to. The lease is paid whether it is fast or slow. The plant starts with one. After a year it knows what the robot earns. If it loses money the robot goes back; if it pays, as many are leased as earn the most.

If one mobile robot falls more than 5% short, another is added at 55% of the price of the first, because software and set-up are shared. One conveyor and arm are taken to be enough at every size.

## The Model

### 3.1 Benefit, cost and the life of the job

For each machine the yearly benefit is

EQ <i>B</i> = <i>J</i> <i>c</i> (1 − <i>h</i>) <i>w</i> − <i>R</i>

where <i>J</i> is the job in person-hours a year, <i>c</i> the share of those hours the machine takes over, <i>h</i> the helper time it needs for each hour it saves, <i>w</i> the loaded labor cost, which is the wage with benefits, holidays and overhead, and <i>R</i> the running cost, including the lease. For the humanoid, <i>c</i> is limited by its pace and by the share of the scheduled hours it is running.

Jobs do not last forever. Let <i>q</i> be the chance in any year that this one moves or ends. The net present value over <i>n</i> years at discount rate <i>i</i> is then

EQ NPV = −<i>I</i> + <i>B</i> Σ<sub><i>t</i>=1…<i>n</i></sub> [(1 − <i>q</i>) / (1 + <i>i</i>)]<sup><i>t</i></sup> + <i>S</i>

where <i>I</i> is the first cost and <i>S</i> the expected value of what can be used elsewhere. The horizon is seven years, the discount rate 10%, and the wage does not rise. In the year the job ends no benefit is counted.

Both purchases keep something. When new, about 40% of the price of the arm cell and 70% of the price of the mobile robot could be put to use on another job. That value falls evenly to nothing over the seven years. For the humanoid the lease simply stops. Payback is <i>I</i> divided by <i>B</i>. Eq. (1) and Eq. (2) are before tax; a fast write-off would help the two purchases and leaves a lease as it is.

### 3.2 The ranges

Table 1 lists the inputs. Prices come from published lists and a filing and, for the arm cell, from an example budget in an earlier article. The top of the conveyor range is a price per foot for which installation is not stated. Performance ranges are the author's judgment, set wide on purpose where the public record is thin, and the table says which is which. Amounts are in Canadian dollars at US$1 = CA$1.44, close to the rate in late December 2026 [@boc].

TABLE The uncertain inputs: low, most likely and high. || Triangular distributions. "Judgment" marks a range with no published source for this kind of job. Vancouver labor: the Job Bank median for a material handler is $22.20 an hour, low $18.25 and high $34.00 for the region [@jobbank], raised by about 40% for benefits, holidays and overhead and cut off at $42.
| Input | Low | Likely | High | Basis |
| Loaded labor cost, $ an hour | 26 | 31 | 42 | [@jobbank] |
| Share of the job that is walking | 0.45 | 0.58 | 0.70 | Judgment; see text |
| Chance a year that the job moves or ends | 0.02 | 0.10 | 0.25 | Judgment |
| Conveyor, US$ a foot, installed | 60 | 150 | 400 | [@conv, @conv2] |
| Fixed arm cell, $ thousand | 130 | 175 | 260 | From [@p9] |
| Fixed: share of walking taken over | 0.90 | 0.96 | 1.00 | Judgment |
| Fixed: share of lifting taken over | 0.35 | 0.50 | 0.60 | Judgment |
| Fixed: helper time | 0.02 | 0.05 | 0.12 | Judgment |
| Fixed: running cost, $ thousand a year | 8 | 13 | 22 | Judgment |
| Arm cell: share of its price usable elsewhere when new | 0.20 | 0.40 | 0.60 | Judgment |
| Mobile robot, first unit complete, $ thousand | 70 | 130 | 215 | [@amr, @dij] |
| Mobile: share of walking taken over | 0.80 | 0.92 | 0.98 | Judgment |
| Mobile: share of lifting taken over | 0 | 0.25 | 0.60 | Judgment |
| Mobile: pace against a person walking | 0.50 | 0.80 | 1.00 | Judgment |
| Mobile: share of scheduled hours running | 0.70 | 0.85 | 0.95 | Judgment |
| Mobile: helper time | 0.02 | 0.05 | 0.15 | Judgment |
| Mobile: running cost of each unit, $ thousand a year | 6 | 12 | 22 | Judgment |
| Mobile: share of its price usable elsewhere when new | 0.50 | 0.70 | 0.90 | Judgment |
| Humanoid lease, US$ a month | 6,500 | 8,500 | 10,000 | [@sec] |
| Humanoid deployment fee, US$ thousand each | 20 | 25 | 45 | [@sec] |
| Humanoid: site preparation, $ thousand | 10 | 30 | 70 | Judgment |
| Humanoid: pace against a person | 0.35 | 0.60 | 0.95 | Judgment; see text |
| Humanoid: share of scheduled hours running | 0.55 | 0.75 | 0.92 | Judgment |
| Humanoid: helper time | 0.04 | 0.12 | 0.35 | Judgment |

The share of walking assumes a cart. A person walks 120 meters out and back at 1.2 meters a second and spends about 24 seconds loading and unloading each tote [@p5]. With three totes on the cart that makes 58% walking, with two 68%, and with five 45%. Carried one at a time it would be 81%, a case that Section 4.7 tries.

The humanoid's pace deserves a word. Siemens reported 60 tote moves an hour in a test with a wheeled humanoid [@siemens]. A person setting totes from a stack onto a conveyor a few steps away should manage about twice that, by the author's estimate. On a long carry the gap depends on walking speed. No maker has published pace against a person over months of ordinary work, so the range runs from about a third to almost equal. The nearest check is BMW's first humanoid, which delivered about 56% of its maker's target rate over its running hours [@j56]. Pace and running time in Table 1 multiply to 45% at their likely values. Helper time is the thinnest of all: the few published figures are lower than 12%, and each covers a single shift or gives no period at all [@j56].

### 3.3 Method

The model draws all {NK} inputs at once, 200,000 times. A shift is eight hours on 250 days a year. For the sensitivity of the result to each input it uses total-effect indices: the share of the variation in the result that involves the input, alone or together with others [@salt, @jansen]. The worth of finding something out is computed as the gain in expected net present value from deciding after the answer is known instead of before [@howard, @strong]. Five sizes of job are tried, from 1,250 person-hours a year on one shift to 12,000 on three.

### 3.4 One case by hand

The likely values of Table 1 can be put through Eq. (1) with a pocket calculator. Take 4,000 person-hours a year on two shifts.

- **Mobile robot.** It takes over 92% of the walking and a quarter of the lifting, which is 64% of the hours, or 2,554. Less 5% for helping and at $31 an hour that is $75,200 a year. Running costs of $12,000 leave $63,200. On a first cost of $130,000 the payback is 2.1 years.
- **Leased humanoid.** Two shifts are 4,000 scheduled hours. Running for 75% of them at 60% of a person's pace, one robot does 1,800 person-hours of work. Less 12% for help and at $31 an hour that is $49,100. The lease costs $146,900. The plant is $97,800 worse off each year.

The rest of the paper asks how far those two answers move when the inputs are not the likely ones.

## Results

### 4.1 The size of the job decides whether anything pays

Table 2 gives the outcome. At 1,250 person-hours a year, a little over half of one person's time, nothing pays. At 2,500 the mobile robot is close to a coin toss: it comes out ahead in {M2P} of the draws, and doing nothing is the best choice in {N2}. At 4,000 hours the mobile robot is positive in {M4P} of the draws and the conveyor in {F4P}. From 6,000 hours both pay almost always. The median result of the mobile robot crosses zero at about {ZM} hours and that of the conveyor at about {ZF}.

TABLE Net present value over seven years, by size of job. || Each cell gives the median, the range that holds the middle 80% of 200,000 draws, the share of draws above zero, and the median payback. Thousands of Canadian dollars, before tax. "Never" means that the yearly benefit is negative or that payback takes longer than 15 years.
| Job | Conveyor and arm | Mobile robot | Leased humanoid |
{T3}

Figure 2 shows the same results as ranges. The leased humanoid is below zero at every size. Its loss stays between about $130,000 and $175,000, because the plant leases one, sees that it loses money, and returns it after a year.

FIG fig1-value-by-size-of-job || Net present value of each machine by size of job. The thick bar holds half of the draws and the thin line 80%; the dot is the median. || Range chart with five groups for job sizes of 1,250 to 12,000 person-hours a year. In each group three bars show the conveyor and arm, the mobile robot and the leased humanoid. The first two rise from below zero to well above it. The humanoid stays far below zero throughout. ||

### 4.2 Conveyor or mobile robot?

At 6,000 hours the conveyor has the larger yearly benefit, about ${FB},000 against ${MB},000, and the higher price, ${FI},000 against ${MI},000. The mobile robot is the best choice in {MB6} of the draws and the conveyor in {FB6}. At 12,000 hours it is the other way round: the conveyor wins in {F12}, since its cost hardly grows with the job while more mobile robots have to be bought.

Figure 3 maps the choice. If the job is certain to stay, the conveyor takes the lead at about 6,000 hours. With a 10% chance a year of a change it does so at about 7,000, and with 20% at nearly 8,000. A less certain job favors the machine that costs less and can be put to other work. The literature on manufacturing flexibility makes the same point in the language of options: the right to change use later has a value that a plain payback sum leaves out [@beng].

FIG fig2-which-machine-is-best || The choice with the highest expected value, by size of job and by the chance each year that the job moves or ends. The single dark cell at 4,500 hours marks where two shifts are full and a second mobile robot is often needed. || Map with person-hours a year from 1,000 to 9,000 across and yearly chance of change from 0 to 40 percent upward. Left of about 2,250 hours, widening to about 4,500 at the top, the best choice is no machine. A broad band to its right belongs to the mobile robot. The lower right, from about 6,000 hours with no chance of change and from about 7,750 with a 20 percent chance, belongs to the conveyor and fixed arm. The leased humanoid appears nowhere. ||

### 4.3 Why the humanoid's own sums look different

The maker's illustration is not wrong on its own terms. It assumes labor at US$30.50 an hour, about 120 hours of work a week in two ten-hour shifts, and, in effect, a robot that does what a person does in every one of those hours [@sec]. The wage is a United States figure with benefits and expected raises. On those terms this model also finds a clear profit, about $127,000 a year. The maker's own slide gives a rounder and larger one, about US$100,000 or CA$144,000. Table 3 replaces the assumptions, first one after another and then each on its own. Figure 4 draws the first column.

TABLE From the maker's illustration to a working plant: yearly gain or loss from one leased robot. || Thousands of Canadian dollars a year, after the lease of US$8,500 a month and before one-time costs. 120 hours a week is 6,240 hours a year.
| Assumption | With the changes above it | On its own |
{T4}

No single change makes a loss. Pace costs the most on its own, then the hours of a two-shift week, then the labor rate: US$30.50 is nearly $44 in Canadian money, while a material handler in Vancouver costs about $31 with benefits. Pace together with either the labor rate or the running time is enough to remove the gain. The changes describe what is known today and a plant that works two eight-hour shifts for five days.

FIG fig3-from-the-illustration-to-a-plant || The yearly result of one leased humanoid as the maker's assumptions are replaced one at a time. || Bar chart with six bars. The first, the maker's illustration, is about plus 127 thousand dollars a year. With Vancouver labor cost it is about plus 47. With 75 percent running time it is about minus 2. At 60 percent of a person's pace it is about minus 60. With helper time it is about minus 70. On two eight-hour shifts for five days it is about minus 98. ||

### 4.4 What a humanoid would have to cost

The lease price at which the median draw breaks even is about US${F4} a month for a job of 4,000 hours on two shifts and US${F6} for 6,000 hours on three. The price assumed in the filing is US$8,500.

Breaking even is not the right test for a plant that could buy something else. To be as good as the best other machine, on average, the lease would have to fall to about US${G4} a month at 4,000 hours and US${G6} at 6,000. Where the other two cannot be used, on stairs or where nothing may be fixed to the floor, the first pair of prices is the one that counts.

Performance would change that. With a person's pace and 90% running time the break-even price on three shifts rises to US${V6} a month, and with only 5% help as well to US${W6}, just under the filing. On two shifts the same robot breaks even at US${W4}. So the maker's price is not absurd. It is roughly the price of a machine that works like a person around the clock, and it leaves nothing over for the plant.

### 4.5 Which unknown matters most

For the conveyor and the mobile robot, the largest source of uncertainty is the same: the chance that the job moves or ends, with a total-effect index of {SF} and {SM} at 6,000 hours. Labor cost comes second. The price of the equipment comes well behind. These figures say what moves each machine's own result. They do not say what would change the choice, which is the subject of the next section.

For the humanoid the plant's loss is limited to a year, so the one-time costs weigh as much as the performance: site preparation has an index of {SS}, pace {SP} and the lease price {SL}. Figure 5 compares the three.

FIG fig4-what-drives-the-result || Total-effect indices at 6,000 person-hours a year: the share of the variation in net present value that each input is involved in. || Three groups of horizontal bars. {ALT5} ||

### 4.6 What it is worth to find out

Table 4 gives the worth, on average, of having the answer to a question before choosing.

TABLE What an answer is worth before the choice is made, in dollars, by size of job. || Gain in expected net present value over seven years. Zero means that no answer inside the range of Table 1 changes the choice.
| Answer | 2,500 h | 4,000 h | 6,000 h |
{T6}

Quotes are worth the most in this table, and they cost little. That holds above all at 2,500 hours, where the mobile robot is a coin toss and its price settles the matter. There the split between walking and lifting comes second, and a week with a stopwatch answers it. From 4,000 hours second place goes to the mobile robot's own performance, which a trial on the real route would show. The life of the job matters for the choice at 2,500 hours. At 4,000 and 6,000 the mobile robot is the better buy on average whatever the answer, so knowing it changes the value of the purchase and not the purchase.

Knowing exactly how a humanoid would perform is worth nothing here. That looks odd, since its performance is the great unknown. The reason is that no answer inside the range would make it the best choice at today's lease. Information has value only when it could lead to a different choice [@howard]. A pilot may still be worth running to learn how to work with such machines, or to be ready when the price falls. It should then be budgeted as training and not as a step in this purchase.

### 4.7 Does the answer survive other choices?

Table 5 repeats the 6,000-hour job with some of the paper's own choices changed. None of them makes the lease pay except the last.

TABLE The 6,000-hour job under other assumptions. || Median net present value in thousands of Canadian dollars, with the share of draws above zero in parentheses. The last column is the share of draws in which the conveyor beats the mobile robot.
| Change | Conveyor and arm | Mobile robot | Leased humanoid | Conveyor ahead |
{T5}

The order of the first two machines is less secure. It turns on what the mobile robot can do. If its top module does no lifting, or it moves at half a person's pace, the conveyor is ahead in most draws. If people now carry totes one at a time, so that nearly all the work is walking, the two are close to even. Resale values and the discount rate matter much less. A plant that has seen the mobile robot do its own route knows which row it is in.

For the humanoid, a person's pace alone is not enough. In the last row every one of its inputs is as good as the range allows, or better, at the same time: a person's pace, 92% running time, 4% help, and the lowest lease, fee and site cost. It then earns a clear profit, and still less than either of the other two at their ordinary values.

This is the pattern to expect of a new kind of machine sold at a price that assumes maturity.

CALLOUT Before asking for quotes, count the person-hours the job takes in a year. Under about 2,500 there is nothing here to buy. Above that, spend a week timing how much of the work is walking and how much is lifting, ask for firm prices, and have the mobile robot tried on the real route.

## Discussion

### 5.1 For a plant with a job like this

**Under about 2,500 person-hours a year,** improve the job before automating it. Shorten the route, use a bigger cart, or combine it with another. No machine in this comparison pays on the median.

**From 2,500 to about 6,000 hours,** price a mobile robot first, and look hard at its lifting module and its pace on the real route. Those two decide whether it stays ahead of a conveyor.

**Above that, with a route that will stay,** price a conveyor as well. It is the least exciting of the three and at 12,000 hours it wins in {F12} of the draws.

**For a humanoid,** ask the supplier for its pace against a person, its running time and its helper time from one site over at least three months. A companion paper found that none of 21 humanoid pilots and commercial uses on one public list had published how often people helped [@j56]. Then put the numbers in Eq. (1). A humanoid makes most sense to test where the other two cannot go.

**In every case,** measure the job for a week before asking for prices. Count totes, minutes walking and minutes lifting, on an ordinary week and not a busy one. The split between walking and lifting decides how much a mobile robot can take over, and most plants have never written it down. The same week gives the person-hours, which is the number that Figure 3 needs. A plant that finds 1,800 hours where it expected 4,000 has saved itself a purchase for the price of a stopwatch.

### 5.2 What the comparison leaves out

The humanoid is judged on one job. Its promise is to do several in a day, and a robot that fills its quiet hours with other work would be worth more than this model shows. No published deployment has shown that yet. If a plant has three such jobs side by side, a mobile robot or a humanoid can serve them together, and their hours can be added. A conveyor cannot: each route needs its own.

Safety is in the costs only as site preparation. Injuries avoided are not counted for any machine, though lifting totes all day is a cause of them, and that omission understates the benefit of all three. Nor does the model charge for floor space, although 60 meters of conveyor can cut a plant in two. Difficulty in hiring is not counted either: where the job cannot be filled, the comparison is with work that is not done, and the benefit is larger.

Every hour saved is counted as money. In a small plant part of an hour is worth something only if the person has other work to do. At 1,250 hours that is doubtful, since somebody still has to be there to load the machine.

## Limits

The results are only as good as Table 1, and {NJ} of its {NK} ranges are judgment. They were revised once, after a review of a first draft found that it treated the two purchases unequally: the arm cell had been given no resale value and the mobile robot a fixed pace. The change moved the choice at 6,000 hours from an even split to the mobile robot, which is a fair measure of how firm that part of the answer is. The humanoid's ranges were not touched. Prices were read from lists, a lender's guide, trade pages and a presentation to investors, not from quotes for this route. Several are from the United States or Europe, converted at one exchange rate, without duty. The inputs are drawn independently, although a supplier with a fast robot might also have one that needs little help.

The chance that the job ends is constant from year to year, and the model does not consider partial change, such as falling volume. Waiting is not modeled as a choice. If humanoid prices fall as makers expect, waiting has a value of its own. This paper gives two prices to wait for at 6,000 hours and today's performance: about US${F6} a month to break even, and about US${G6} to match the best other machine.

The study also has nothing to say about a robot that nobody leases yet. The same presentation expects the cost of parts to fall as production grows [@sec]. That is a plan. When a lease at half today's price can be signed, the model should be run again with that price and with whatever pace the first users have published by then.

One job in one city is not a survey. The model is available for download so that a reader can put in another.

## Conclusion

For a tote-moving job in a Vancouver plant, the size of the job decides more than the choice of robot. Below about 2,500 person-hours a year nothing pays. Above it a mobile robot is the first machine to pay, and a conveyor with a fixed arm overtakes it somewhere between 6,000 and 8,000 hours if the job is likely to stay. That second line moves with what the mobile robot can lift and how fast it goes. Firm quotes and a trial of the mobile robot are worth more to the decision than anything that could be learned about humanoids.

A humanoid leased at US$8,500 a month paid in fewer than one draw in a thousand at each of the five sizes tried. The maker's own illustration does show a profit, and it rests on labor at US$30.50, 120 hours a week and, in effect, a person's pace in every hour. With the performance assumed here the lease would have to fall to about US${F6} a month to break even on three shifts, and to about US${G6} to match the best other machine. The numbers to watch are published in neither price lists nor videos: pace, running time and help, at one site, over months.
"""
_n = lambda k: f"{_so[k[0]][k[1]]:.2f}"; _c12 = _C["3 shifts, 12,000 h"]
_alt = lambda k, q: ", ".join(f"{lab} {_so[k][x]:.2f}" for x, lab in q)
_sub = dict(NK=len(_R["K"]), NJ=len(_R["K"]) - 6, T3=_T3, T4=_T4, T5=_T5, T6=_T6, M2P=_p(_c2["mobile"]["pos"]), N2=_p(_c2["none"]), M4P=_p(_c4["mobile"]["pos"]), F4P=_p(_c4["fixed"]["pos"]), ZM=f"{_R['zero']['mobile']:,}", ZF=f"{_R['zero']['fixed']:,}", FB=_k(_c6["fixed"]["b"][1]), MB=_k(_c6["mobile"]["b"][1]), FI=_k(_c6["fixed"]["I"][1]), MI=_k(_c6["mobile"]["I"][1]),
 MB6=_p(_c6["mobile"]["best"]), FB6=_p(_c6["fixed"]["best"]), F12=_p(_c12["fixed"]["best"]), F4=_r(_f["2 shifts, 4,000 h"]), F6=_r(_f["3 shifts, 6,000 h"]), G4=_r(_fm["2 shifts, 4,000 h"]), G6=_r(_fm["3 shifts, 6,000 h"]), V6=_r(_w["pace and running 6000"]), W6=_r(_w["and 5% help 6000"]), W4=_r(_w["and 5% help 4000"]),
 SF=_n(("fixed", "stop")), SM=_n(("mobile", "stop")), SS=_n(("humanoid", "h_site")), SP=_n(("humanoid", "h_pace")), SL=_n(("humanoid", "h_fee")),
 ALT5="Conveyor and arm: " + _alt("fixed", (("stop", "chance the job ends"), ("wage", "labor cost"))) + ", others below 0.1. Mobile robot: " + _alt("mobile", (("stop", "chance the job ends"), ("wage", "labor cost"), ("m_lift", "share of lifting taken over"), ("m_pace", "pace"), ("m_inv", "price of the robot"))) + ". Humanoid: " + _alt("humanoid", (("h_site", "site preparation"), ("h_pace", "pace"), ("h_fee", "lease price"), ("h_dep", "deployment fee"), ("wage", "labor cost"))) + ".")
for _q in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _q + "}", str(_sub[_q]))
assert max(v["humanoid"]["pos"] for v in _C.values()) < .001 and _w["and 5% help 6000"] < 8500 and _e["3 shifts, 6,000 h"]["robot"] < 1
ABSTRACT = ("Three machines can now take over the carrying of totes in a small plant: a conveyor with a fixed robot arm, a mobile robot, and a humanoid leased by the month. This paper compares them for one job, 60 meters from machining to a wash line in Vancouver, with every uncertain input given as a range and 200,000 draws. "
 f"The size of the job decides whether anything pays. At 1,250 person-hours a year nothing does; at 2,500 a mobile robot comes out ahead in {_sub['M2P']} of the draws; at 6,000 both it and the conveyor nearly always pay. The conveyor overtakes the mobile robot between 6,000 and 8,000 hours if the job is likely to stay. "
 f"A humanoid at the US$8,500 a month assumed in its maker's filing lost money at every size, even when it could be returned after a year. The maker's illustration of a quick payback assumes a US$30.50 wage, 120 hours a week and, in effect, a person's pace throughout. With the performance assumed here the lease would have to fall to about US${_sub['F6']} a month to break even on three shifts, and to about US${_sub['G6']} to match the best other machine. "
 "Before a choice, firm quotes and a trial of the mobile robot are worth more than knowing how a humanoid would perform. Most performance ranges are judgment, and the model can be downloaded and refilled.")
DOWNLOADS = [{'file': 'robot_payback_model.py', 'label': 'Payback model', 'note': 'model.py: inputs, model, sensitivity and value of information (Python 3 with numpy)'}, {'file': 'chmltech-robot-payback-model.zip', 'label': 'Model package', 'note': 'Model, what-if script, results and README'}]
DOWNLOADS_BOX = {'button': 'Model and results', 'note': 'Free, no sign-up. For study, not a quotation.', 'title': 'Download the payback model'}
