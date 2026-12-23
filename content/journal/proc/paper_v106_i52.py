"""Chmltech Online Journal, Vol. 106, Issue 52: Vehicle routing for a small delivery fleet.
Paper B3 of the series "AI for smart manufacturing" (Track B). Model: models/routing/ (routing_V2.py, extra_V2.py and results); figures: figure-scripts/routing_figs.py (V2).

Changelog
  V3 (Dec 22 2026): three schematics added (three ways to plan, plan then drive, how a delay travels); figures renumbered. No result changed.
  V2 (Dec 22 2026): after an independent reference check and red team. Trucks now leave when their plan says (V1 sent them all out early, which made the solver's trucks wait), and every
    plan was made and driven again; the careful dispatcher now parks a truck on light days; margins tested for the dispatcher too; meal breaks, shared bad days, a right-sized flat time,
    guaranteed pay and order-dependent stop times added; the claim that machine learning never helps limited to steady orders; five claims about references corrected.
  V1 (Dec 22 2026): first draft.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_R = json.load(open(os.path.join(_H, "models", "routing", "results_V2.json"), encoding="utf-8"))

SLUG = 'vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times'
PUBLISHED = "2026-12-22"
META = dict(
    volume=106, issue=52,
    title='Vehicle Routing for a Small Delivery Fleet: A Better Solver or Better Stop Times?',
    short_title='Vehicle Routing for a Small Delivery Fleet',
    meta='A free solver beat a careful dispatcher by about 6% on cost. Learned stop times with a 15% margin did more for on-time delivery.',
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
  'note': 'routing_V2.py: the city, the planners and the simulated days (Python 3 with numpy, numba, scikit-learn, pyvrp and ortools)'},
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

The firm delivers food to 150 regular customers: cafés, restaurants, grocers and institutions. They are scattered around twelve centres from Vancouver to Langley and Maple Ridge, and served from a depot on Annacis Island. On an average day {NST} of them order. Customers accept deliveries only within a window, such as 7 to 11 for a grocer. Each truck carries 240 cases. The city, customers and orders are synthetic, and four such cities were drawn.

TABLE The fleet's costs and true times. || Costs and times are assumptions, chosen to be plausible for a small food distributor in the region. No planner sees the true times.
| Item | Value |
| Driver, with benefits | C$38 an hour, 1.5 times that after eight hours |
| Truck | C$95 a day when used, C$0.85 a km |
| Time at a stop | On average 9 minutes at a café, 14 at a restaurant, 26 at a grocer and 34 at an institution. Each customer has a habit of its own (parking, stairs, checks) that moves this up or down by nearly half; larger orders take longer; and no two days are the same |
| Driving | 22 km/h on short hops, rising towards 60 on long ones, slower by up to 45% in the morning peak and 55% in the afternoon |
| Distance | Straight line times 1.35 |

## What Is Varied

### 3.1 How the plan is made

- **Territories, next-nearest stop.** Each of five drivers has an area with about equal work. A driver goes from stop to stop, choosing the next one that can be served soonest. This stands for a fleet with little planning.
- **Territories, careful dispatcher.** The same areas, but the order of the stops is improved by hand-like changes: moving a stop, turning round a stretch. When an area has too much work for one truck, stops at its edge go to a neighbour with room, or a spare truck is called in. On a light day he empties one area into the others and parks its truck, if that is cheaper.
- **Territories, always five trucks.** The same dispatcher, who never parks a truck.
- **Territories, solver.** The same trucks and stops as the careful dispatcher, with the order of the stops chosen by the solver.
- **Solver, any truck.** The solver PyVRP, which builds on an algorithm that ranked first in academic competitions [@pyvrp, @vidal], is free to give any stop to any truck. It minimizes the costs of Table 1 within the time windows, truck capacity and driver hours. It made 3,000 improvement rounds for each plan, a few seconds of computing.

Figure 1 shows the main ways on a small invented example. Territories with four and six areas were also tried; five was cheapest, so the dispatcher is compared at his best.

FIG s1-three-ways-to-plan || Three ways to plan the same 24 invented stops with three trucks. Dots keep the colour of their home area; the square is the depot. || Three small route maps with the same stops. Left, each driver goes to the next-nearest stop in his own area; the routes are the longest. Middle, a careful dispatcher keeps the areas and improves the order of the stops. Right, the solver moves two stops to a truck from another area, and the routes are the shortest. ||


### 3.2 What the plan knows

- **Flat.** Every stop takes 15 minutes, and trucks drive at 32 km/h. The true average is a little over 17 minutes, so a flat time of the right size was tried as well.
- **Rule of thumb.** 10, 15, 25 or 30 minutes by type of customer, as an experienced dispatcher might say.
- **Learned averages.** From 60 days of telematics records: each customer's average time at the stop, pulled towards the average of its type when there are few records, and the average speed for each range of distance.
- **Machine learning.** Gradient boosting on the same records, which also uses the size of the order.
- **Truth.** The true expected time at each stop, which no firm has. It marks the limit.

A plan can also be made with a margin. All planned times were increased by 15% and by 30%, for the dispatcher and for the solver, so that a delay early in the day does not spoil every later stop.

### 3.3 The planning problem

For each day, every ordering customer must be visited once, by one truck. The planned arrival at a stop j that follows a stop i is

TEX a_j = \max\left( e_i,\, a_i \right) + s_i + t_{ij}

where e<sub>i</sub> is the time customer i opens its door, s<sub>i</sub> the planned time at the stop and t<sub>ij</sub> the planned driving time. The solver's plans must reach every customer before the window closes, overload no truck and keep each driver within ten and a half hours. That is a limit of the model, not advice. The dispatcher aims at the same and hands over work above nine hours. Each truck leaves at the time that makes its planned shift shortest. This is the vehicle routing problem with time windows [@solomon]. Eq. (1) shows how errors spread (Figure 2): a wrong s<sub>i</sub> shifts every later arrival on the route, unless a wait at some door absorbs it.

FIG s3-how-a-delay-travels || How a wrong stop time travels down a route. Four invented stops; pale boxes are planned, dark ones driven, red is late. With the right times the planner sees that stop 3 has to come before the slow stop 2. || Four time lines from 8:00 to 11:30. First pair: a plan with 15 minutes for every stop reaches stop 3 at 9:25, before it closes at 9:35; as driven, stop 2 takes 35 minutes and stop 3 is reached at 9:45, too late. Second pair: a plan with the right times plus 15% visits stops 1, 3, 2, 4; as driven, stop 3 is reached at 8:55 and nobody is served late. ||


### 3.4 How a plan is judged

Figure 3 sums up the test. Each plan was driven {REPS} times on each of {DAYS} days, with random times at the stops and on the road and with traffic that depends on the hour. A truck that arrives early waits. One that arrives late still delivers, and the stop counts as late. All plans for a day meet the same random conditions. The cost of a day is

TEX C = \sum_{\text{trucks}} \left( 38\, h + 19\, h_{>8} + 0.85\, d + 95 \right)

with h the hours worked, h<sub>&gt;8</sub> those beyond eight, and d the kilometres driven. In Eq. (2) lateness has no price; it is reported next to the cost.

FIG s2-plan-then-drive || The test in one picture. What the plan knows and who makes it are varied separately, and all plans meet the same days. || Diagram in three columns. What the plan knows: flat times, rule of thumb, learned averages, machine learning, truth, each with 0, 15 or 30% added. Who makes the plan: next-nearest stop, careful dispatcher, always five trucks, solver in territories, solver with any truck. How it is judged: each day's plan is driven 40 times with random stop and travel times and traffic, the same luck for every plan, giving cost per stop and stops late. ||



## Results

### 4.1 What a better plan saves

TABLE Cost and punctuality of each way of planning, when the plan uses learned average times. || Mean of {DAYS} days. Cost per stop from Eq. (2). Change: against the careful dispatcher. Late: stops served after their window closed. Usual driver: share of stops served by the driver of the customer's own territory, with trucks matched to drivers as well as possible.
| Plan | Cost per stop | Change | Km a day | Trucks | Late | Usual driver |
{T2}

FIG fig1-cost-and-punctuality || Cost per stop and punctuality of the ways of planning. Along each line the markers grow as the plan learns more: flat times, rule of thumb, learned averages, machine learning. || Scatter chart. The next-nearest stop fleet lies far right at about 33 dollars a stop and above 99.5% on time. The dispatcher who always uses five trucks lies near 29.5 dollars, the careful dispatcher near 29, the solver near 27. For these three the smallest marker, flat times, is lowest at 95% to 96% on time and the others lie near 98%. With 15% added to the times both the careful dispatcher and the solver rise above 99.6% with learned averages, at 29.2 and 27.4 dollars. ||

The solver, free to use any truck, cost {G_sol} less than the careful dispatcher (Table 2, Figure 4). Against a dispatcher who always sends out five trucks it cost {G_five} less, and against the fleet that drives to the next-nearest stop {G_plain}. These figures explain the gap between vendors' claims and dispatchers' doubts. A claim of 10% to 30% fits a fleet with little planning, not one with a good dispatcher.

The fleet with little planning is, however, the most punctual of all. Driving to whatever can be served soonest is slow in kilometres and safe in time. With a margin of 15% the solver is about as punctual, and still {G_plainpad} cheaper.

FIG fig2-one-day || The same day's stops planned in two ways, with learned average times. The square is the depot. || Two route maps of one day. Left, the careful dispatcher's territories, each truck in its own area, with loops from the depot. Right, the solver's routes, with fewer kilometres, some of which cross the areas of the left map. ||

**Where the saving comes from.** Three steps lead from five fixed territories to the solver. Letting the solver order the stops within each territory saved only {G_seq}: a careful person orders 12 to 15 stops nearly as well as a computer does. Parking a truck on a light day saved {G_park}, and that is a rule anyone can use. The rest, {G_sol}, came from giving stops freely to any truck (Figure 5), with {KM} fewer kilometres a day. That is the part a person cannot easily do, since moving one stop changes two routes.

**How steady it is.** The solver was cheaper on every one of the {DAYS} days. In the middle nine tenths of days its lead ran from {D5} to {D95}, and the average for the four cities ran from {C_lo} to {C_hi}. The saving depends on how drivers are paid. If five trucks cost their daily rate whether they leave or not, it is still {G_c5} against five fixed territories. If five drivers are paid for eight hours every day whatever the plan, it shrinks to {G_c5d}.

**What it costs.** The careful dispatcher kept the usual driver for {FAM_t} of stops. With the free solver it was {FAM_s}. A driver who knows the loading door, the dog and the receiver's coffee break is worth something that Eq. (2) leaves out. The simulation gives unfamiliar drivers no extra minutes, which flatters the solver. UPS had to build consistency from day to day into its routing system [@orion], and there is a branch of routing research on visits by the same driver at about the same time [@groer, @kovacs].

### 4.2 What better times are worth

FIG fig3-late-stops || Share of stops served late, by what the plan knows about times, without and with a margin of 15%. || Grouped bars. With flat times the careful dispatcher has 4.1% of stops late and the solver 4.8%. With a rule of thumb 2.1% and 2.3%, with learned averages 2.2% and 2.2%, with machine learning 2.4% and 2.3%. With 15% added to the times: rule of thumb 0.9% and 1.0%, learned averages 0.4% and 0.3%, and the solver with machine learning 0.3%. ||

Better times hardly changed the cost, but they changed who got the delivery on time. With one flat time of 15 minutes for every stop, the solver's plans were late at {L_flat} of stops. Part of that is simply too short a time: a flat time of the right size left {L_fr}. A rule of thumb by type of customer brought it to {L_rule} (Figure 6).

**Without a margin, records added almost nothing to the rule of thumb.** Learned averages left {L_avg} of the solver's stops late, no clear difference. They missed the true time by {M_avg} minutes on average where the rule of thumb missed by {M_rule}, and the plans were no more punctual. A tight plan uses up better knowledge by packing the day tighter.

**With a margin, records paid.** Adding 15% to the rule of thumb left {L_padrule} of the solver's stops late. Added to learned averages it left {L_pad}. A margin cannot tell a slow customer from a fast one; it works best when the times under it are right. The dispatcher's plans behaved in the same way.

**Machine learning was closer and changed nothing here.** Gradient boosting missed the true time by {M_boost} minutes, less than the averages did, and gave plans with the same lateness. That result follows from the city as built, in which a customer's orders are much the same size each time. In a second test the size of an order varied a good deal and set most of the time at the stop. There averages missed by {BA_m} minutes and boosting by {BB_m}, and with a 15% margin {BA_l} of stops were late with averages against {BB_l} with boosting. A firm whose stops take ten minutes one week and forty the next, depending on the load, should let the time depend on the load. A simple formula of minutes per case may be enough; that was not tested.

**A few weeks of records go most of the way.** With five days of records, about two visits per customer, the typical miss was {M5} minutes; with 20 days {M20} and with 120 days {M120}. The share of late stops, without a margin, was {LR5}, {LR20} and {LR120}. These come from {RD} days for each length, and the differences in lateness are small. They suggest that a firm need not wait a year.

### 4.3 How a day goes late

FIG fig4-how-a-day-goes-late || How far a truck runs behind its plan, and the share of stops served late, by the position of the stop in the route. Solver plans, {DAYS} days. || Two line charts against stop number 1 to 16. Left, minutes behind plan: with flat times it climbs to about 24 minutes by the eleventh stop and then falls a little; with learned averages it stays within about 6 minutes of zero; with 15% added it falls steadily to more than 40 minutes ahead by the fifteenth stop. Right, share late: flat times rise from zero to about 13% at the tenth stop and then falls; learned averages stay below 6%; with the margin it stays near 1% or below. ||

Lateness is not spread evenly over a route. It builds. Figure 7 follows the trucks through the day. With flat times, a truck was on average four minutes behind its plan at the third stop and more than 20 at the ninth. Almost nobody was late for the first five stops, and by the eleventh one stop in eight was. A truck planned with learned averages stayed within about six minutes of its plan on average, though any single day could go either way.

The first stops of a route are therefore safe with almost any plan, and the later ones are where a plan is tested. A dispatcher who wants to protect one important customer should put it early, whatever the software says about kilometres.

### 4.4 What a margin buys

Adding 15% to learned times cut the solver's late stops from {L_avg} to {L_pad} and raised its cost by {C_pad}. For the careful dispatcher the figures were {LP_avg} to {LP_pad}, for {CP_pad}. A margin of 30% removed almost all lateness and cost the solver {C_pad30} more than no margin. The extra cost is mostly more hours and kilometres, since a padded day holds fewer stops per truck.

Some of the lateness is not luck. When every random delay was switched off, the solver's plans with learned averages were still late at {Q_avg} of stops, and even plans with the true average times at {Q_true}. The reason is traffic. The plans use one average speed for the whole day, and the real morning is slower. A plan that knew the hours could remove part of this [@malandraki]; a margin removes it bluntly.

### 4.5 Harder days

The simulated delays so far are independent of each other. Two things in real life are not (Table 3). Rain or a snowfall slows every stop and every street at once. And drivers have to eat: in British Columbia nobody may work more than five hours in a row without a meal break of at least half an hour [@bcesa]. The plans did not know about either.

TABLE Share of stops served late on harder days, with learned average times. || The same plans as in Table 2, driven again. Bad days: all times of a day are longer or shorter together, with a typical swing of 10% or 15%. Meal break: half an hour after four and a half hours, unpaid and not planned.
| Plan | Base case | Unplanned meal break | Bad days, 10% | Bad days, 15% |
{T3}

A margin of 15% is cheap insurance, not a guarantee. On fleets that share their bad days it left up to one stop in 60 late. The meal break belongs in the plan from the start, as a stop of its own.

### 4.6 Checks on the solver

Two checks guard against blaming the method for a weak tool. On {NLONG} days the solver was given ten times as many rounds: the plans became less than {LONG} cheaper. A second free solver, Google's OR-Tools [@ortools], was run on every day with learned averages, with slightly different limits on working hours. It came within {ORT} of the first, on the dearer side.

## Discussion

### 5.1 What it means for a small fleet

CALLOUT For punctuality, plan with a time for each type of customer, then with averages from past stops, and add about 15%. For cost, park a truck on light days, and then test a free solver against your own dispatcher. Expect it to save about {G_sol} over a careful one and nearly three times that over a fleet that hardly plans.

**In dollars.** The simulated firm spends about C${YEAR} thousand a year on delivery with a careful dispatcher, at 250 days a year. A solver saves it about C${SAVE} thousand, or about C${SAVEH} thousand if five drivers are paid for full days in any case. The margin costs about C${PADK} thousand. So the order of the advice below follows punctuality and effort, not money: the solver is where the money is.

**Start with the times, because they are nearly free.** Correcting stop times needs no purchase and no change in how drivers work. A rule of thumb by type of customer halved late deliveries against one flat time, under both ways of planning. The records behind better averages have other uses: they show which customers take twice as long as their type, which is a reason to talk to them about their loading door, or to price the service. For a firm that charges a flat delivery fee, the customer whose stop takes 40 minutes costs about C$25 in driver time alone.

**The dispatcher is not replaced.** The solver knows only what it is told. The dispatcher knows that the hospital's elevator is broken this week and that one customer must never be last. The best use of the two is for the solver to propose and the dispatcher to change and approve. Research on parcel delivery points the same way: it tries to learn drivers' knowledge from past routes and use it in planning [@dieter, @merchan].

**When a solver is worth a trial.** The saving was largest where trucks and hours are paid only when used. From judgement and not from this study, two more signs are worth a look: areas that have drifted, so that one driver finishes at one o'clock and another at five, and customers who change so much from day to day that fixed areas make little sense.

**A middle way keeps the drivers.** A firm that values familiar faces can keep territories and let the solver move only a few stops at the edges, or charge a price for each stop given to a strange driver. Solvers accept such a price. Research on territories that share a flexible zone, with drivers who learn their area, points in this direction [@zhong]. How much of the saving would survive was not tested.

**What about newer AI?** Neural networks that build routes, and language models that talk to dispatchers, are both on offer. For a fleet of this size the first has little to add: ten times more computing hardly improved the free solver's plans, so there is little left to win on the same problem. What is left lies in better facts, such as traffic by the hour. A language model may help to read orders and explain a plan. It should not be left to compute one.

### 5.2 Limitations

- **A simulated city.** Customers, orders and times are synthetic. Distances are straight lines with a factor, without bridges, and in Metro Vancouver bridges matter a good deal.
- **One size of fleet.** With two trucks there is less to optimize; with fifty the solver's lead over a person should grow.
- **Plans use average driving speeds** and no meal break. Section 4.4 and 4.5 show what that costs. Loading at the depot is left out.
- **Unfamiliar drivers are as fast as familiar ones** in the model. If they are slower, the solver's saving is smaller than shown.
- **A plain margin** is the simplest protection. Methods that build the risk of delay into the plan exist [@zhang] and may do better.
- **The dispatcher is a program.** It is consistent, does not get tired and never has a bad Monday. Real dispatchers vary, some better and some worse.
- **No changes during the day.** Late orders, breakdowns and calls from customers are left out.
- **Times at stops have a stable average.** If a customer changes its habits, learned averages follow only as new records arrive, one more model that needs upkeep [@a8].

### 5.3 A practical sequence

- Write down a time for each type of customer, from the drivers' experience. Replace any single flat time with it today.
- Export the past month or two of stops from the telematics system: arrival, departure, customer, number of cases. Without telematics, let the drivers note times on paper for a month.
- Compute each customer's average time. Where there are fewer than about five visits, lean on the average for its type. Where the load varies a great deal, use minutes per case.
- Check that every customer's delivery window in the system is the real one, and plan the meal break as a stop.
- Add 15% to the times and watch the late stops for a month. Compare with the drivers' hours and the law.
- On light days, ask whether one truck can stay in the yard.
- Run a free solver on last month's orders and compare kilometres and hours with what was driven. Only a clear gap justifies buying software.
- If drivers' familiarity matters, set a limit on how many stops may change hands.

## Conclusions

A small delivery fleet was planned in several ways with different knowledge about stop times, and every plan was driven on the same {DAYS} simulated days.

- A free solver cut delivery cost by {G_sol} against a careful dispatcher who parks a truck on light days, by {G_five} against one who never does, and by {G_plain} against a fleet that drives to the next-nearest stop. A third of the stops went to an unfamiliar driver.
- A stop time for each type of customer halved late deliveries against a flat 15 minutes. Averages from records added little by themselves.
- Records paid together with a margin. Learned averages plus 15% left {L_pad} of stops late, for {C_pad} more cost.
- Machine learning improved the plans only when the time at a stop depended strongly on the size of the order.

The numbers belong to a simulated fleet. The steps are cheap to test on any fleet's own records.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. One of the references is the author's own paper in this journal, and one is a software vendor's web page, cited only for its claim.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the question and is responsible for the content.
"""


_S = _R["summary"]; _D = _R["daily"]; _HD = _R["harder"]; _X = json.load(open(os.path.join(_H, 'models', 'routing', 'extra_V2.json'), encoding='utf-8'))
_p = lambda x, d=1: f"{100 * x:.{d}f}%".replace("-", "−")
_cs = lambda k: _S[k + ("" if "|" in k else "|average")]["cost_stop"]; _lt = lambda k: 1 - _S[k + ("" if "|" in k else "|average")]["ontime"]; _g = lambda b, a: 1 - _cs(b) / _cs(a)
_NM = [("terrplain5", "Territories, next-nearest stop"), ("terr5", "Territories, always five trucks"), ("terrsolver5", "Always five trucks, solver orders the stops"), ("park", "Territories, careful dispatcher"), ("park+15%", "Careful dispatcher, times + 15%"), ("solver", "Solver, any truck"), ("solver+15%", "Solver, any truck, times + 15%"), ("solver+30%", "Solver, any truck, times + 30%")]
_a = lambda k: _S[k + "|average"]
_T2 = "\n".join(f"| {n} | C${_cs(k):.2f} | " + ("–" if k == "park" else f"{100 * (_cs(k) / _cs('park') - 1):+.1f}%".replace("-", "−")) + f" | {_a(k)['km']:.0f} | {_a(k)['trucks']:.1f} | {_p(_lt(k))} | {_p(_a(k)['fam'], 0)} |" for k, n in _NM)
_hl = lambda c, k: _p(1 - _HD[f"{c}|{k}|average"]["ontime"])
_T3 = "\n".join(f"| {n} | " + " | ".join(_hl(c, k) for c in ("base", "breaks", "day10", "day15")) + " |" for k, n in (("park", "Careful dispatcher"), ("park+15%", "Careful dispatcher, times + 15%"), ("solver", "Solver"), ("solver+15%", "Solver, times + 15%")))
_lg = [x for x in _D if "solverlong|average" in x]; _day = lambda k: _a(k)["cost"] * 250 / 1000
_dr = 1 - np.array([x["solver|average"]["cost"] / x["park|average"]["cost"] for x in _D]); _ct = [1 - sum(x["solver|average"]["cost"] for x in _D[c * 18:c * 18 + 18]) / sum(x["park|average"]["cost"] for x in _D[c * 18:c * 18 + 18]) for c in range(4)]; assert (_dr > 0).all()
_c5 = lambda b, a, m: 1 - (_a(b)[m] / _a(b)["stops"]) / (_a(a)[m] / _a(a)["stops"]); _rc = _X["records"]; _bg = _X["big"]
_sub = dict(T2=_T2, T3=_T3, DAYS=_S["_meta"]["days"], REPS=_S["_meta"]["reps"], NST=f"{_a('solver')['stops']:.0f}", G_sol=_p(_g("solver", "park"), 0), G_five=_p(_g("solver", "terr5"), 0), G_plain=_p(_g("solver", "terrplain5"), 0), G_plainpad=_p(_g("solver+15%", "terrplain5"), 0), G_seq=_p(_g("terrsolver5", "terr5")), G_park=_p(_g("park", "terr5")), KM=f"{_a('park')['km'] - _a('solver')['km']:.0f}",
    D5=_p(np.percentile(_dr, 5), 0), D95=_p(np.percentile(_dr, 95), 0), C_lo=_p(min(_ct), 0), C_hi=_p(max(_ct), 0), G_c5=_p(_c5("solver", "terr5", "cost5"), 0), G_c5d=_p(_c5("solver", "terr5", "cost5day"), 0), FAM_t=_p(_a("park")["fam"], 0), FAM_s=_p(_a("solver")["fam"], 0),
    L_flat=_p(_lt("solver|flat")), L_fr=_p(_lt("solver|flatright")), L_rule=_p(_lt("solver|rule")), L_avg=_p(_lt("solver")), L_pad=_p(_lt("solver+15%")), L_padrule=_p(_lt("solver+15%|rule")), LP_avg=_p(_lt("park")), LP_pad=_p(_lt("park+15%")), M_boost=f"{_S['mae|boost']['mae']:.1f}", M_avg=f"{_S['mae|average']['mae']:.1f}", M_rule=f"{_S['mae|rule']['mae']:.1f}",
    C_pad=_p(-_g("solver+15%", "solver")), CP_pad=_p(-_g("park+15%", "park")), C_pad30=_p(-_g("solver+30%", "solver")), Q_avg=_hl("quiet", "solver"), Q_true=_p(1 - _HD["quiet|solver|true"]["ontime"]), NLONG=len(_lg), LONG="0.5%", ORT=_p(-_g("ortools", "solver"), 0), YEAR=f"{_day('park'):.0f}", SAVE=f"{_day('park') - _day('solver'):.0f}", SAVEH=f"{(_a('terr5')['cost5day'] - _a('solver')['cost5day']) * .25:.0f}", PADK=f"{_day('solver+15%') - _day('solver'):.0f}",
    BA_m=f"{_bg['average|1.0']['mae']:.1f}", BB_m=f"{_bg['boost|1.0']['mae']:.1f}", BA_l=_p(_bg["average|1.15"]["late"]), BB_l=_p(_bg["boost|1.15"]["late"]), RD=_rc["20"]["days"], **{k + d: (f"{_rc[d]['mae']:.1f}" if k == 'M' else _p(_rc[d]['late'])) for k in ('M', 'LR') for d in ('5', '20', '120')})
_lo = 1 - sum(x["solverlong|average"]["cost"] for x in _lg) / sum(x["solver|average"]["cost"] for x in _lg); assert -.002 < _lo < .005

for _kk in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _kk + "}", str(_sub[_kk]))

ABSTRACT = (
    "Small distributors are told that routing software will cut delivery cost by 10% to 30%. This paper asks what a small fleet gains from a better solver and what it gains from knowing how long its stops really take. "
    f"A simulated food distributor in Metro Vancouver, with 150 customers and about five trucks, was planned in several ways, and every plan was driven on the same {_sub['DAYS']} days with random service and travel times. "
    f"A free solver cut the cost by {_sub['G_sol']} against a careful dispatcher who parks a truck on light days, by {_sub['G_five']} against one who always uses five trucks, and by {_sub['G_plain']} against a fleet that drives to the next-nearest stop. It sent a third of the stops to an unfamiliar driver. "
    f"Better times hardly changed cost but decided punctuality: with one flat time per stop, {_sub['L_flat']} of the solver's stops were late, and with a time for each type of customer {_sub['L_rule']}. Averages learned from records added little by themselves. Together with a margin of 15% they cut late stops to {_sub['L_pad']}, for {_sub['C_pad']} more cost. "
    "Machine learning improved the plans only where the time at a stop depended strongly on the size of the order. A small fleet should correct its times and add a margin for punctuality, and judge a solver on cost, against its own dispatcher and not against a vendor's average.")
