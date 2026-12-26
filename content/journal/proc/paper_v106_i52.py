"""Chmltech Online Journal, Vol. 106, Issue 52: Vehicle routing for a small delivery fleet.
Paper B3 of the series "AI for smart manufacturing" (Track B). Model: models/routing/ (routing_V3.py, extra_V3.py, stats_V3.py and results); figures: figure-scripts/routing_figs.py (V2).

Changelog
  V4 (published Dec 25 2026): after a second independent red team; every plan made and driven again (routing_V3.py). All plans now use the same driving times: in V2 and V3 the flat times and the rule of thumb came
    with slow driving, a hidden margin that made learned averages look useless. The dispatcher is judged by the same cost as the solver, and a stronger one with six areas is the yardstick: the solver's
    lead falls from 6% to 3%. A few stops handed over between trucks, a simple formula, and margins on stops or driving only added; Section 4.3 rewritten around closing times.
  V3 (Dec 22 2026): three schematics added (three ways to plan, plan then drive, how a delay travels); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. Trucks now leave when their plan says (V1 sent them all out early, which made the solver's trucks wait), and every
    plan was made and driven again; the careful dispatcher now parks a truck on light days; margins tested for the dispatcher too; meal breaks, shared bad days, a right-sized flat time,
    guaranteed pay and order-dependent stop times added; the claim that machine learning never helps limited to steady orders; five claims about references corrected.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_R = json.load(open(os.path.join(_H, "models", "routing", "results_V3.json"), encoding="utf-8"))

SLUG = 'vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times'
PUBLISHED = "2026-12-22"
REVISED = "2026-12-25"
META = dict(
    volume=106, issue=52,
    title='Vehicle Routing for a Small Delivery Fleet: A Better Solver or Better Stop Times?',
    short_title='Vehicle Routing for a Small Delivery Fleet',
    meta='A free solver beat a careful dispatcher by 3% to 6% on cost. Learned stop times with a 15% margin did more for on-time delivery.',
    revision_note="follows a second independent review, and every plan was made and driven again. Two conclusions changed: the solver's saving against the best dispatcher is 3%, not 6%, and averages learned from records do reduce late deliveries by themselves.",
    keywords=['vehicle routing', 'time windows', 'last-mile delivery', 'service time', 'telematics', 'machine learning', 'PyVRP', 'small and medium-sized enterprises'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'dantzig': ('Dantzig, G. B., &amp; Ramser, J. H. (1959). The truck dispatching problem. <em>Management Science, 6</em>(1), 80–91.',
        'https://doi.org/10.1287/mnsc.6.1.80'),
    'clarke': ('Clarke, G., &amp; Wright, J. W. (1964). Scheduling of vehicles from a central depot to a number of delivery points. <em>Operations Research, 12</em>(4), 568–581.',
        'https://doi.org/10.1287/opre.12.4.568'),
    'laporte': ('Laporte, G. (2009). Fifty years of vehicle routing. <em>Transportation Science, 43</em>(4), 408–416.',
        'https://doi.org/10.1287/trsc.1090.0301'),
    'pyvrp': ('Wouda, N. A., Lan, L., &amp; Kool, W. (2024). PyVRP: A high-performance VRP solver package. <em>INFORMS Journal on Computing, 36</em>(4), 943–955.',
        'https://doi.org/10.1287/ijoc.2023.0055'),
    'ortools': ('Google. (2026). <em>OR-Tools: Vehicle routing</em> (version 9.15) [Computer software].',
        'https://developers.google.com/optimization/routing'),
    'orion': ('Holland, C., Levis, J., Nuggehalli, R., Santilli, B., &amp; Winters, J. (2017). UPS optimizes delivery routes. <em>Interfaces, 47</em>(1), 8–23.',
        'https://doi.org/10.1287/inte.2016.0875'),
    'aptean': ('Endres, J. (2020, October 15). <em>Routing and scheduling software: Where the savings come from</em>. Aptean.',
        'https://www.aptean.com/en-US/resources/industry-insights/blog/routing-and-scheduling-software-cost-savings'),
    'zunic': ('Žunić, E., Kuric, A., &amp; Delalić, S. (2020). Improving unloading time prediction for Vehicle Routing Problem based on GPS data. <em>Annals of Computer Science and Information Systems, 22</em>, 45–49.',
        'https://doi.org/10.15439/2020F123'),
    'zhao': ('Zhao, Y., Luo, Z., Lim, S. F. W. T., Chen, C., &amp; Sim, M. (2026). Service-oriented considerate routing: Data, predictions, and robust decisions. <em>Management Science, 72</em>(12), 10665–10683.',
        'https://doi.org/10.1287/mnsc.2024.05530'),
    'kool': ('Kool, W., van Hoof, H., &amp; Welling, M. (2019). Attention, learn to solve routing problems! In <em>International Conference on Learning Representations</em>.',
        'https://doi.org/10.48550/arXiv.1803.08475'),
    'bengio': ('Bengio, Y., Lodi, A., &amp; Prouvost, A. (2021). Machine learning for combinatorial optimization: A methodological tour d’horizon. <em>European Journal of Operational Research, 290</em>(2), 405–421.',
        'https://doi.org/10.1016/j.ejor.2020.07.063'),
    'accorsi': ('Accorsi, L., Lodi, A., &amp; Vigo, D. (2022). Guidelines for the computational testing of machine learning approaches to vehicle routing problems. <em>Operations Research Letters, 50</em>(2), 229–234.',
        'https://doi.org/10.1016/j.orl.2022.01.018'),
    'vidal': ('Vidal, T. (2022). Hybrid genetic search for the CVRP: Open-source implementation and SWAP* neighborhood. <em>Computers &amp; Operations Research, 140</em>, 105643.',
        'https://doi.org/10.1016/j.cor.2021.105643'),
    'solomon': ('Solomon, M. M. (1987). Algorithms for the vehicle routing and scheduling problems with time window constraints. <em>Operations Research, 35</em>(2), 254–265.',
        'https://doi.org/10.1287/opre.35.2.254'),
    'groer': ('Groër, C., Golden, B., &amp; Wasil, E. (2009). The consistent vehicle routing problem. <em>Manufacturing &amp; Service Operations Management, 11</em>(4), 630–643.',
        'https://doi.org/10.1287/msom.1080.0243'),
    'kovacs': ('Kovacs, A. A., Parragh, S. N., &amp; Hartl, R. F. (2014). A template-based adaptive large neighborhood search for the consistent vehicle routing problem. <em>Networks, 63</em>(1), 60–81.',
        'https://doi.org/10.1002/net.21522'),
    'malandraki': ('Malandraki, C., &amp; Daskin, M. S. (1992). Time dependent vehicle routing problems: Formulations, properties and heuristic algorithms. <em>Transportation Science, 26</em>(3), 185–200.',
        'https://doi.org/10.1287/trsc.26.3.185'),
    'bcesa': ('Government of British Columbia. (2021). <em>Meal breaks: Employment Standards Act, Part 4, Section 32</em>. Interpretation guidelines manual.',
        'https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/igm/esa-part-4-section-32'),
    'dieter': ('Dieter, P., Caron, M., &amp; Schryen, G. (2023). Integrating driver behavior into last-mile delivery routing: Combining machine learning and optimization in a hybrid decision support framework. <em>European Journal of Operational Research, 311</em>(1), 283–300.',
        'https://doi.org/10.1016/j.ejor.2023.04.043'),
    'merchan': ('Merchán, D., Arora, J., Pachon, J., Konduri, K., Winkenbach, M., Parks, S., &amp; Noszek, J. (2024). 2021 Amazon Last Mile Routing Research Challenge: Data set. <em>Transportation Science, 58</em>(1), 8–11.',
        'https://doi.org/10.1287/trsc.2022.1173'),
    'zhong': ('Zhong, H., Hall, R. W., &amp; Dessouky, M. (2007). Territory planning and vehicle dispatching with driver learning. <em>Transportation Science, 41</em>(1), 74–89.',
        'https://doi.org/10.1287/trsc.1060.0167'),
    'zhang': ('Zhang, Y., Zhang, Z., Lim, A., &amp; Sim, M. (2021). Robust data-driven vehicle routing with time windows. <em>Operations Research, 69</em>(2), 469–485.',
        'https://doi.org/10.1287/opre.2020.2043'),
    'a8': ('Lee, Q. F. (2026). Keeping plant AI alive: What upkeep three models need over three years, and what it costs. <em>Chmltech Online Journal, 106</em>(48).',
        'https://www.chmltech.com/post/keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs'),
}

DOWNLOADS = [{'file': 'delivery_routing_comparison.py',
  'label': 'Routing model',
  'note': 'routing_V3.py: the city, the planners and the simulated days (Python 3 with numpy, numba, scikit-learn, pyvrp and ortools)'},
 {'file': 'chmltech-delivery-routing-model.zip', 'label': 'Model package', 'note': 'Model, results and README'}]
DOWNLOADS_BOX = {'button': 'Model and results', 'note': 'Free, no sign-up. Put in your own customers, windows and truck costs.', 'title': 'Download the routing model'}

BODY = r"""
## Introduction

Every morning in thousands of small distributors a dispatcher turns a stack of orders into routes. The problem is one of the oldest in operations research. It was first posed for gasoline trucks in 1959 [@dantzig], and a good practical method followed a few years later [@clarke]. Fifty years of work have made the best solvers very good [@laporte], and two strong ones are now free [@pyvrp, @ortools].

Large carriers have gained from them. UPS expected its routing system to save US$300 to 400 million a year [@orion]. Vendors promise small fleets a lot as well: one claims savings of 10% to 30% of delivery cost [@aptean]. Such figures rarely say what the software was compared with. A dispatcher who knows the area, the customers and the trucks is not a random planner.

There is a second reason for doubt. A solver works with the times it is given. If it believes that every stop takes 15 minutes, it will build a plan that is perfect on paper and late by ten o'clock. The records that would correct this already exist in many trucks, as arrival and departure times from telematics. Learning from them is a modest use of machine learning, and it gets less attention than the solver. It has been done: a study at distribution companies used records of past stops to predict unloading times far better than the companies' own method [@zunic]. How much such predictions improve the plans is less clear. Recent work on food delivery found that distance alone predicts delivery times poorly, and that a routing model that keeps couriers in familiar areas improved on-time delivery [@zhao].

This paper separates the two. It asks how much a small fleet gains from a better solver, and how much from better stop times. A simulated distributor in Metro Vancouver is planned in several ways, each with several levels of knowledge, and every plan is then driven on the same simulated days.

Machine learning can also be used to build the routes themselves. Neural networks trained on many examples now find good routes for some standard problems [@kool, @bengio]. They were not tested here. Guidelines for judging them stress comparison with the best conventional solvers [@accorsi], and for a fleet of five trucks those solvers already need only seconds.

## The Fleet and Its Day

The firm delivers food to 150 regular customers: cafés, restaurants, grocers and institutions. They are scattered around twelve centres from Vancouver to Langley and Maple Ridge, and served from a depot on Annacis Island. On an average day {NST} of them order. Customers accept deliveries only within a window, such as 7 to 11 for a café. Each truck carries 240 cases. The city, customers and orders are synthetic, and four such cities were drawn.

TABLE The fleet's costs and true times. || Costs and times are assumptions, chosen to be plausible for a small food distributor in the region. No planner sees the true times.
| Item | Value |
| Driver, with benefits | C$38 an hour, 1.5 times that after eight hours |
| Truck | C$95 a day when used, C$0.85 a km |
| Time at a stop | On average 9 minutes at a café, 14 at a restaurant, 26 at a grocer and 34 at an institution. Each customer has a habit of its own (parking, stairs, checks) that moves this up or down by nearly half; larger orders take longer; and no two days are the same |
| Driving | 22 km/h on short hops, rising towards 60 on long ones, with driving times up to 45% longer in the morning peak and 55% longer in the afternoon |
| Distance | Straight line times 1.35 |

## What Is Varied

### 3.1 How the plan is made

- **Territories, next-nearest stop.** Each of five drivers has an area with about equal work. A driver goes from stop to stop, choosing the next one that can be served soonest. This stands for a fleet with little planning.
- **Territories, careful dispatcher.** The same areas, but the order of the stops is improved by hand-like changes: moving a stop, turning round a stretch. When an area has too much work for one truck, stops at its edge go to a neighbour with room, or a spare truck is called in. When it is cheaper, he empties an area into the others and parks its truck.
- **The same dispatcher with six smaller areas,** who on most days parks one or two of the six trucks. This was the cheapest dispatcher found, and he is the yardstick. Four and seven areas cost more.
- **The same with a few stops handed over.** After that he moves up to three single stops a day to another truck, where it saves most.
- **Territories, always five trucks.** The dispatcher with five areas, who never parks a truck.
- **Territories, solver.** The same five trucks and stops, with the order of the stops chosen by the solver.
- **Solver, any truck.** The solver PyVRP, which builds on an algorithm that ranked first in academic competitions [@pyvrp, @vidal], is free to give any stop to any truck. It minimizes the costs of Table 1 within the time windows, truck capacity and driver hours. Up to seven trucks may leave, from 6:30, and must be back by 18:00. The solver made 3,000 improvement rounds for each plan, a few seconds of computing.

Figure 1 shows the main ways on a small invented example. The dispatcher and the solver weigh the same costs: hours, overtime, kilometres and trucks.

FIG s1-three-ways-to-plan || Three ways to plan the same 24 invented stops with three trucks. Dots keep the colour of their home area; the square is the depot. || Three small route maps with the same stops. Left, each driver goes to the next-nearest stop in his own area; the routes are the longest. Middle, a careful dispatcher keeps the areas and improves the order of the stops. Right, the solver moves two stops to a truck from another area, and the routes are the shortest. ||


### 3.2 What the plan knows

- **Flat.** Every stop takes 15 minutes. The true average is a little over 17 minutes, so a flat time of the right size was tried as well.
- **Rule of thumb.** 10, 15, 25 or 30 minutes by type of customer, as an experienced dispatcher might say.
- **Learned averages.** From 60 days of telematics records: each customer's average time at the stop, pulled towards the average of its type when there are few records.
- **A formula.** The customer's average, raised or lowered with the size of the order by one line fitted to the records.
- **Machine learning.** Gradient boosting on the same records, which also uses the size of the order.
- **Truth.** The true expected time at each stop, which no firm has. It marks the limit.

Driving times are the same in all of these: the average speed for each range of distance in the records. A firm that assumes slower driving than it achieves has a margin without knowing it. That case is tested on its own in Section 4.2.

A plan can also be made with an open margin. All planned times, at the stops and on the road, were increased by 15% and by 30%, for the dispatcher and for the solver, so that a delay early in the day does not spoil every later stop.

### 3.3 The planning problem

For each day, every ordering customer must be visited once, by one truck. The planned arrival at a stop j that follows a stop i is

TEX a_j = \max\left( e_i,\, a_i \right) + s_i + t_{ij}

where e<sub>i</sub> is the time customer i opens its door, s<sub>i</sub> the planned time at the stop and t<sub>ij</sub> the planned driving time. The solver's plans must reach every customer before the window closes, overload no truck and keep each driver within ten and a half hours. That is a limit of the model, not advice. The dispatcher aims at the same and hands over work above nine hours. Each truck leaves at the time that makes its planned shift shortest. This is the vehicle routing problem with time windows [@solomon]. Eq. (1) shows how errors spread (Figure 2): a wrong s<sub>i</sub> shifts every later arrival on the route, unless a wait at some door absorbs it.

FIG s3-how-a-delay-travels || How a wrong stop time travels down a route. Four invented stops; pale boxes are planned, dark ones driven, red is late. With the right times the planner sees that stop 3 has to come before the slow stop 2. || Four time lines from 8:00 to 11:30. First pair: a plan with 15 minutes for every stop reaches stop 3 at 9:25, before it closes at 9:35; as driven, stop 2 takes 35 minutes and stop 3 is reached at 9:45, too late. Second pair: a plan with the right times plus 15% visits stops 1, 3, 2, 4; as driven, stop 3 is reached at 8:55 and nobody is served late. ||


### 3.4 How a plan is judged

Figure 3 sums up the test. Each plan was driven {REPS} times on each of {DAYS} days, with random times at the stops and on the road and with traffic that depends on the hour. A truck that arrives early waits. One that arrives late still delivers, and the stop counts as late. All plans for a day meet the same random conditions. The cost of a day is

TEX C = \sum_{\text{trucks}} \left( 38\, h + 19\, h_{>8} + 0.85\, d + 95 \right)

with h the hours worked, h<sub>&gt;8</sub> those beyond eight, and d the kilometres driven. In Eq. (2) lateness has no price; it is reported next to the cost.

FIG s2-plan-then-drive || The test in one picture. What the plan knows and who makes it are varied separately, and all plans meet the same days. Not every combination was run. || Diagram in three columns. What the plan knows: flat times, rule of thumb, learned averages, machine learning, truth, each with 0, 15 or 30% added. Who makes the plan: next-nearest stop, careful dispatcher, always five trucks, solver in territories, solver with any truck. How it is judged: each day's plan is driven 40 times with random stop and travel times and traffic, the same luck for every plan, giving cost per stop and stops late. ||



## Results

### 4.1 What a better plan saves

TABLE Cost and punctuality of each way of planning, when the plan uses learned average times. || Mean of {DAYS} days. Cost per stop from Eq. (2). Change: against the dispatcher with six areas. Late: stops served after their window closed. Usual driver: share of stops served by the driver of the customer's own area under that plan, with trucks matched to drivers as well as possible; the solver is judged against the six areas.
| Plan | Cost per stop | Change | Km a day | Trucks | Late | Usual driver |
{T2}

FIG fig1-cost-and-punctuality || Cost per stop and punctuality of the ways of planning. Along each line the markers grow as the plan learns more: flat times, rule of thumb, learned averages, a formula with the size of the order. || Scatter chart. The fleet that drives to the next-nearest stop lies far right at 33 dollars a stop and above 99.5% on time. The dispatcher with five areas lies near 28.6 dollars, the one with six areas near 28, the solver near 27. For these the smallest marker, flat times, is lowest at about 95% on time, and the largest reaches 98%. With 15% added to the times the dispatcher with six areas and the solver rise above 99.6% with learned averages, at 28.5 and 27.4 dollars. ||

The solver, free to use any truck, cost {G_sol} less than the best dispatcher found, the one with six small areas (Table 2, Figure 4). Against the dispatcher with five areas it cost {G_p5} less, against one who always sends out five trucks {G_five}, and against the fleet that drives to the next-nearest stop {G_plain}. These figures explain the gap between vendors' claims and dispatchers' doubts. A claim of 10% to 30% fits a fleet with little planning, not one with a good dispatcher.

The fleet with little planning is, however, the most punctual of the plans without a margin. Driving to whatever can be served soonest is slow in kilometres and safe in time. With a margin of 15% the solver is about as punctual, and still {G_plainpad} cheaper.

FIG fig2-one-day || The same day's stops planned in two ways, with learned average times. The square is the depot. || Two route maps of one day. Left, the routes of the dispatcher with six areas, with loops from the depot. Right, the solver's routes, with fewer kilometres, some of which cross the areas of the left map. ||

**Where the saving comes from.** Most of the way from five fixed territories to the solver needs no solver. Parking a truck when the day allows it saved {G_park}. Six small areas instead of five, with one or two trucks parked, saved {G_six} more. Handing over at most three single stops a day saved another {G_hand}. Letting the solver order the stops within fixed territories saved only {G_seq}, because a careful person orders 12 to 15 stops nearly as well as a computer does. What is left for the solver after the handing over is {G_solh}. Against the plan with six areas it drove {KM} fewer kilometres a day (Figure 5).

These steps are rules that a program followed without a slip. A person with a map and an hour may not find all of them every morning, so the {G_p5} against the simpler dispatcher is as fair a figure as the {G_sol}.

**How steady it is.** The solver was cheaper than the best dispatcher on {DW} of the {DAYS} days. In the middle nine tenths of days its lead ran from {D5} to {D95}, and the average for the four cities ran from {C_lo} to {C_hi}. The saving depends on how drivers are paid. If five drivers are paid for eight hours every day whatever the plan, it shrinks to {G_c5d}.

**What it costs.** The dispatcher with five areas kept the usual driver for {FAM_5} of stops, the one with six for {FAM_t}. With the free solver it was {FAM_s}. A driver who knows the loading door, the dog and the receiver's coffee break is worth something that Eq. (2) leaves out. The simulation gives unfamiliar drivers no extra minutes, which flatters the solver. UPS had to build consistency from day to day into its routing system [@orion], and there is a branch of routing research on visits by the same driver at about the same time [@groer, @kovacs].

### 4.2 What better times are worth

FIG fig3-late-stops || Share of stops served late, by what the plan knows about times, without and with a margin of 15%. || Grouped bars. With flat times the dispatcher has 5.2% of stops late and the solver 5.2%. With a rule of thumb 3.0% and 3.1%, with learned averages 2.6% and 2.2%, with the formula 2.1% and 2.0%, with machine learning 2.6% and 2.3%. With 15% added to the times: rule of thumb 1.1% and 1.2%, learned averages 0.4% and 0.3%, formula 0.2% and 0.2%, machine learning 0.3% and 0.3%. ||

Better times hardly changed the cost, but they changed who got the delivery on time. With one flat time of 15 minutes for every stop, the solver's plans were late at {L_flat} of stops. Much of that is simply too short a time: a flat time of the right size left {L_fr}. A rule of thumb by type of customer brought it to {L_rule} (Figure 6), which is not clearly better than the right flat time. So the first thing to get right is the average.

**Records helped on their own.** Learned averages left {L_avg} of the solver's stops late, {P_ar} points fewer than the rule of thumb (range {P_ar_lo} to {P_ar_hi} over redrawn days). They missed the true time by {M_avg} minutes on average where the rule of thumb missed by {M_rule}. For the dispatcher the gain was about half as large.

**A hidden margin can mislead.** Suppose a firm plans with a round driving speed of 32 km/h, about 19% slower than these trucks really drive. With it the rule of thumb left {L_r32} late, about as few as learned averages with the right speed. Slow driving times had covered for poor stop times. Such a firm would see almost no change in punctuality if it corrected its stop times and its speed together. With learned averages and the slow speed, {L_a32} were late.

**With a margin, records paid.** Adding 15% to the rule of thumb left {L_padrule} of the solver's stops late. Added to learned averages it left {L_pad}. A margin cannot tell a slow customer from a fast one; it works best when the times under it are right. The dispatcher's plans behaved in the same way. The margin belongs on both kinds of time: on the stops only it left {L_ps}, on driving only {L_pd}.

**The size of the order helped, and one line was enough.** Gradient boosting missed the true time by {M_boost} minutes and gave plans no more punctual than the averages did. The formula, a single line fitted to the same records, missed by {M_form} and left {L_form} late, a small but firm gain. Here a customer's orders are much the same size each time. In a second test, on {BD} days, the size of an order varied a good deal and set most of the time at the stop. There averages missed by {BA_m} minutes, boosting by {BB_m} and the formula by {BF_m}. With a 15% margin {BA_l} of stops were late with averages, {BB_l} with boosting and {BF_l} with the formula. The simulated stop times do follow a line, which favours the formula. The lesson for a firm whose stops take ten minutes one week and forty the next is to let the time depend on the load, and to try the simple way first.

**A few weeks of records go most of the way.** With five days of records, about two visits per customer, the typical miss was {M5} minutes; with 20 days {M20} and with 120 days {M120}. The share of late stops, without a margin, was {LR5}, {LR20} and {LR120}. These come from {RD} days for each length, and the differences in lateness are small. They suggest that a firm need not wait a year.

### 4.3 How a day goes late

FIG fig4-how-a-day-goes-late || How far a truck runs behind its plan, and the share of stops served late, by the position of the stop in the route. Solver plans, {DAYS} days. || Two line charts against stop number 1 to 16. Left, minutes behind plan: with flat times it climbs to about 29 minutes by the eleventh stop and then falls to about 21; with learned averages it stays within about 6 minutes of zero; with 15% added it falls steadily to more than 40 minutes ahead by the fifteenth stop. Right, share late: flat times rise from zero to about 16% at the tenth stop and then fall to 2%; learned averages stay below 6%; with the margin it stays near 1% or below. ||

With flat times, a truck was on average {B3F} minutes behind its plan at the third stop and {B9F} at the ninth (Figure 7). Late stops do not simply follow from that: their share rises to the tenth stop and then falls, although the trucks stay behind.

The reason is the closing time. About {CS} of the stops are at customers who close at 11:00 or 11:30, and with learned averages these were {CL} of the late ones. Among the first five stops of a route almost none of them was late. As the sixth to tenth stop, {C2} were, and later than that {C3}. Customers with longer hours were late in only {CO} of cases.

A dispatcher can use this without any software. A customer who closes at 11 belongs among the first five stops of a route. If that is not possible, he is the one to call.

### 4.4 What a margin buys

Adding 15% to learned times cut the solver's late stops from {L_avg} to {L_pad} and raised its cost by {C_pad}. For the careful dispatcher the figures were {LP_avg} to {LP_pad}, for {CP_pad}. A margin of 30% removed almost all lateness and cost the solver {C_pad30} more than no margin. The extra cost is mostly hours, and most of those are spent waiting at doors after arriving early.

Some of the lateness is not luck. When every random delay was switched off, the solver's plans with learned averages were still late at {Q_avg} of stops, and even plans with the true average times at {Q_true}. The main reason is traffic, and small errors in the learned times add to it. The plans use one average speed for the whole day, and the real morning is slower. A plan that knew the hours could remove part of this [@malandraki]; a margin removes it bluntly.

### 4.5 Harder days

The simulated delays so far are independent of each other. Two things in real life are not (Table 3). Rain or a snowfall slows every stop and every street at once. And drivers have to eat: in British Columbia nobody may work more than five hours in a row without a meal break of at least half an hour [@bcesa]. The plans did not know about either.

TABLE Share of stops served late on harder days, with learned average times. || The same plans as in Table 2, driven again. Bad days: all times of a day are longer or shorter together, with a typical swing of 10% or 15%. Meal break: half an hour after four and a half hours, unpaid and not planned. It starts after the stop during which that time is reached, so some breaks begin later than the law allows.
| Plan | Base case | Unplanned meal break | Bad days, 10% | Bad days, 15% |
{T3}

A margin of 15% is cheap insurance, not a guarantee. On fleets that share their bad days it left up to one stop in 60 late. The meal break belongs in the plan from the start, as a stop of its own.

### 4.6 Checks on the solver

Two checks guard against blaming the method for a weak tool. On 20 days the solver was given ten times as many rounds: the plans became less than {LONG} cheaper. A second free solver, Google's OR-Tools [@ortools], was run on every day with learned averages, under the same costs and limits and with four seconds of computing. It came within {ORT} of the first, on the dearer side.

## Discussion

### 5.1 What it means for a small fleet

CALLOUT For punctuality, plan with a time for each type of customer, then with averages from past stops, and add about 15%. For cost, make the areas small, park the trucks that a day does not need, and then test a free solver against your own dispatcher. Expect it to save {G_sol} to {G_p5} over a careful one and far more over a fleet that hardly plans.

**In dollars.** The simulated firm spends about C${YEAR} thousand a year on delivery with the best dispatcher, at 250 days a year. A solver saves it about C${SAVE} thousand, C${SAVE5} thousand against the dispatcher with five areas, and only about C${SAVEH} thousand if five drivers are paid for full days in any case. The margin costs about C${PADK} thousand. Moving from five trucks every day to small areas and parked trucks saves C${SAVEP} thousand, and it needs no software.

**Start with the times, because they are nearly free.** Correcting stop times needs no purchase and no change in how drivers work. Going from a flat 15 minutes to a rule of thumb of the right average size cut late deliveries by about two fifths, under both ways of planning, and learned averages cut them again. The records behind better averages have other uses: they show which customers take twice as long as their type, which is a reason to talk to them about their loading door, or to price the service. For a firm that charges a flat delivery fee, the customer whose stop takes 40 minutes costs about C$25 in driver time alone.

**The dispatcher is not replaced.** The solver knows only what it is told. The dispatcher knows that the hospital's elevator is broken this week and that one customer must never be last. The best use of the two is for the solver to propose and the dispatcher to change and approve. Research on parcel delivery points the same way: it tries to learn drivers' knowledge from past routes and use it in planning [@dieter, @merchan].

**When a solver is worth a trial.** The saving was largest where trucks and hours are paid only when used. From judgement and not from this study, two more signs are worth a look: areas that have drifted, so that one driver finishes at one o'clock and another at five, and customers who change so much from day to day that fixed areas make little sense.

**A middle way keeps the drivers.** A firm that values familiar faces can keep territories and let the solver move only a few stops at the edges, or charge a price for each stop given to a strange driver. Solvers accept such a price. Research on territories that share a flexible zone, with drivers who learn their area, points in this direction [@zhong]. In this test three stops a day handed over by the dispatcher closed {HSH} of the gap between six areas and the solver.

**What about newer AI?** Neural networks that build routes, and language models that talk to dispatchers, are both on offer. For a fleet of this size the first has little to add: ten times more computing hardly improved the free solver's plans, a sign that little is left to win on the same problem. What is left lies in better facts, such as traffic by the hour. A language model may help to read orders and explain a plan. It should not be left to compute one.

### 5.2 Limitations

- **A simulated city.** Customers, orders and times are synthetic. Distances are straight lines with a factor, without bridges, and in Metro Vancouver bridges matter a good deal.
- **One size of fleet.** With two trucks there is less to optimize; with fifty the solver's lead over a person should grow.
- **Plans use average driving speeds** and no meal break. Section 4.4 and 4.5 show what that costs. Loading at the depot is left out.
- **Unfamiliar drivers are as fast as familiar ones** in the model. If they are slower, the solver's saving is smaller than shown.
- **A plain margin** is the simplest protection. Methods that build the risk of delay into the plan exist [@zhang] and may do better.
- **The dispatcher is a program.** It is consistent, does not get tired and never has a bad Monday. The six areas were chosen because they were cheapest on the tested days, which flatters him slightly. Real dispatchers vary.
- **No changes during the day.** Late orders, breakdowns and calls from customers are left out.
- **Times at stops have a stable average.** If a customer changes its habits, learned averages follow only as new records arrive, one more model that needs upkeep [@a8].

### 5.3 A practical sequence

- Write down a time for each type of customer, from the drivers' experience. Replace any single flat time with it today.
- Export the past month or two of stops from the telematics system: arrival, departure, customer, number of cases. Without telematics, let the drivers note times on paper for a month.
- Compute each customer's average time. Where there are fewer than about five visits, lean on the average for its type. Where the load varies, fit a line of minutes against cases.
- Check that every customer's delivery window in the system is the real one, and plan the meal break as a stop.
- Check the driving speed in the system against the records.
- Add 15% to the times at stops and on the road, and watch the late stops for a month. Compare with the drivers' hours and the law.
- Put customers who close early among the first five stops.
- Try smaller areas, and ask each morning which truck can stay in the yard.
- Run a free solver on last month's orders and compare kilometres and hours with what was driven. Only a clear gap justifies buying software.
- If drivers' familiarity matters, set a limit on how many stops may change hands.

## Conclusions

A small delivery fleet was planned in several ways with different knowledge about stop times, and every plan was driven on the same {DAYS} simulated days.

- A free solver cut delivery cost by {G_sol} against the best dispatcher found, who parks the trucks he does not need, by {G_p5} against a simpler one, and by {G_plain} against a fleet that drives to the next-nearest stop. Nearly two fifths of the stops went to an unfamiliar driver, against a quarter with that dispatcher.
- Getting the average stop time right cut the solver's late stops from {L_flat} to {L_fr}. Averages from records cut them to {L_avg}.
- Learned averages plus a margin of 15% left {L_pad} of stops late, for {C_pad} more cost.
- Nearly all late stops were customers who close before noon and were placed after the fifth stop.
- Where the size of the order matters, a one-line formula did as well as machine learning or better.

The numbers belong to a simulated fleet. The steps are cheap to test on any fleet's own records.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. One of the references is the author's own paper in this journal, and one is a software vendor's web page, cited only for its claim.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_S = _R["summary"]; _D = _R["daily"]; _HD = _R["harder"]; _X = json.load(open(os.path.join(_H, 'models', 'routing', 'extra_V3.json'), encoding='utf-8')); _ST = json.load(open(os.path.join(_H, 'models', 'routing', 'stats_V3.json'), encoding='utf-8'))
_p = lambda x, d=1: f"{100 * x:.{d}f}%".replace("-", "−")
_cs = lambda k: _S[k + ("" if "|" in k else "|average")]["cost_stop"]; _lt = lambda k: 1 - _S[k + ("" if "|" in k else "|average")]["ontime"]; _g = lambda b, a: 1 - _cs(b) / _cs(a)
_NM = [("terrplain5", "Five areas, next-nearest stop"), ("terr5", "Five areas, always five trucks"), ("terrsolver5", "Always five trucks, solver orders the stops"), ("park5", "Dispatcher, five areas"), ("park6", "Dispatcher, six areas"), ("hand6", "Six areas, up to three stops handed over"), ("park6+15%", "Dispatcher, six areas, times + 15%"), ("solver", "Solver, any truck"), ("solver+15%", "Solver, any truck, times + 15%"), ("solver+30%", "Solver, any truck, times + 30%")]
_a = lambda k: _S[k + "|average"]
_T2 = "\n".join(f"| {n} | C${_cs(k):.2f} | " + ("–" if k == "park6" else f"{100 * (_cs(k) / _cs('park6') - 1):+.1f}%".replace("-", "−")) + f" | {_a(k)['km']:.0f} | {_a(k)['trucks']:.1f} | {_p(_lt(k))} | {_p(_a(k)['fam'], 0)} |" for k, n in _NM)
_hl = lambda c, k: _p(1 - _HD[f"{c}|{k}|average"]["ontime"])
_T3 = "\n".join(f"| {n} | " + " | ".join(_hl(c, k) for c in ("base", "breaks", "day10", "day15")) + " |" for k, n in (("park6", "Dispatcher, six areas"), ("park6+15%", "Dispatcher, times + 15%"), ("solver", "Solver"), ("solver+15%", "Solver, times + 15%")))
_day = lambda k: _a(k)["cost"] * 250 / 1000; _sv = _ST["save|park6"]; _al = _X["along"]["flat"]; _cl = _X["closing"]["average"]; _pt = lambda v: f"{abs(v):.1f}"
_c5 = lambda b, a, m: 1 - (_a(b)[m] / _a(b)["stops"]) / (_a(a)[m] / _a(a)["stops"]); _rc = _X["records"]; _bg = _X["big"]
_sub = dict(T2=_T2, T3=_T3, DAYS=_S["_meta"]["days"], REPS=_S["_meta"]["reps"], NST=f"{_a('solver')['stops']:.0f}", G_sol=_p(_g("solver", "park6"), 0), G_p5=_p(_g("solver", "park5"), 0), G_six=_p(_g("park6", "park5")), G_hand=_p(_g("hand6", "park6")), G_solh=_p(_g("solver", "hand6")), DW=_sv["days"], FAM_5=_p(_a("park5")["fam"], 0), G_five=_p(_g("solver", "terr5"), 0), G_plain=_p(_g("solver", "terrplain5"), 0), G_plainpad=_p(_g("solver+15%", "terrplain5"), 0), G_seq=_p(_g("terrsolver5", "terr5")), G_park=_p(_g("park5", "terr5")), KM=f"{_a('park6')['km'] - _a('solver')['km']:.0f}",
    D5=_p(_sv["p5"], 0), D95=_p(_sv["p95"], 0), C_lo=_p(min(_sv["city"])), C_hi=_p(max(_sv["city"])), G_c5d=_p(_sv["pay"], 0), FAM_t=_p(_a("park6")["fam"], 0), FAM_s=_p(_a("solver")["fam"], 0),
    L_flat=_p(_lt("solver|flat")), L_fr=_p(_lt("solver|flatright")), L_rule=_p(_lt("solver|rule")), L_avg=_p(_lt("solver")), L_pad=_p(_lt("solver+15%")), L_padrule=_p(_lt("solver+15%|rule")), LP_avg=_p(_lt("park6")), LP_pad=_p(_lt("park6+15%")), L_r32=_p(_lt("solver@32|rule")), L_a32=_p(_lt("solver@32|average")), L_ps=_p(_lt("solver+stops")), L_pd=_p(_lt("solver+driving")), L_form=_p(_lt("solver|formula")), M_form=f"{_S['mae|formula']['mae']:.1f}", P_ar=_pt(_ST["avg-rule"][0]), P_ar_lo=_pt(_ST["avg-rule"][2]), P_ar_hi=_pt(_ST["avg-rule"][1]), M_boost=f"{_S['mae|boost']['mae']:.1f}", M_avg=f"{_S['mae|average']['mae']:.1f}", M_rule=f"{_S['mae|rule']['mae']:.1f}",
    C_pad=_p(-_g("solver+15%", "solver")), CP_pad=_p(-_g("park6+15%", "park6")), C_pad30=_p(-_g("solver+30%", "solver")), Q_avg=_hl("quiet", "solver"), Q_true=_p(1 - _HD["quiet|solver|true"]["ontime"]), LONG="0.5%", ORT=_p(-_g("ortools", "solver"), 0), YEAR=f"{_day('park6'):.0f}", SAVE=f"{_day('park6') - _day('solver'):.0f}", SAVE5=f"{_day('park5') - _day('solver'):.0f}", SAVEP=f"{_day('terr5') - _day('park6'):.0f}", SAVEH=f"{(_a('park6')['cost5day'] - _a('solver')['cost5day']) * .25:.0f}", HSH="about a fifth", B3F=f"{_al[2][1]:.0f}", B9F=f"{_al[8][1]:.0f}", CS=_p(_cl["share_of_stops"], 0), CL=_p(_cl["share_of_late"], 0), C2=_p(_cl["early"][1], 0), C3=_p(_cl["early"][2], 0), CO=_p(_cl["other"]), BD=len(_bg["average|1.0"]["byday"]), BF_m=f"{_bg['formula|1.0']['mae']:.1f}", BF_l=_p(_bg["formula|1.15"]["late"]), PADK=f"{_day('solver+15%') - _day('solver'):.0f}",
    BA_m=f"{_bg['average|1.0']['mae']:.1f}", BB_m=f"{_bg['boost|1.0']['mae']:.1f}", BA_l=_p(_bg["average|1.15"]["late"]), BB_l=_p(_bg["boost|1.15"]["late"]), RD=_rc["20"]["days"], **{k + d: (f"{_rc[d]['mae']:.1f}" if k == 'M' else _p(_rc[d]['late'])) for k in ('M', 'LR') for d in ('5', '20', '120')})
assert .15 < (_cs("park6") - _cs("hand6")) / (_cs("park6") - _cs("solver")) < .25

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "Small distributors are told that routing software will cut delivery cost by 10% to 30%. This paper asks what a small fleet gains from a better solver and what it gains from knowing how long its stops really take. "
    f"A simulated food distributor in Metro Vancouver, with 150 customers and about five trucks, was planned in several ways, and every plan was driven on the same {_sub['DAYS']} days with random service and travel times. "
    f"A free solver cut the cost by {_sub['G_sol']} against the best dispatcher found, who uses small areas and parks the trucks he does not need, by {_sub['G_p5']} against a simpler one, and by {_sub['G_plain']} against a fleet that drives to the next-nearest stop. "
    f"Better times hardly changed cost but decided punctuality. With 15 minutes for every stop, {_sub['L_flat']} of the solver's stops were late; with a time for each type of customer {_sub['L_rule']}, and with averages learned from records {_sub['L_avg']}. A margin of 15% on top cut that to {_sub['L_pad']}, for {_sub['C_pad']} more cost. Nearly all late stops were customers who close before noon and came late in a route. "
    "Using the size of the order helped, and a one-line formula did that as well as machine learning. A small fleet should correct its times and add a margin for punctuality, and judge a solver on cost, against its own dispatcher and not against a vendor's average.")
