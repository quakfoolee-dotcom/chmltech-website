"""Physical AI series, Part 5: Moving Material. The move list, the trip model and the 3D figure's data all come from this file."""
import json
import pcommon as P, pmodel as M

SOURCES = {
 "p5_mir": ("Mobile Industrial Robots: MiR250 specifications (data sheet, distributor copy)", "https://www.hartfiel.com/wp-content/uploads/2024/04/MiR250-Specs.pdf"),
 "p5_otto": ("OTTO Lifter autonomous forklift: specifications (data sheet, distributor copy)", "https://res.cloudinary.com/wernerelectric/image/upload/f_pdf,q_auto:good/Yaskawa/OTTO-LIFTER-SPEC.pdf"),
 "p5_volvo": ("Brorsson et al.: Infrastructure-based Autonomous Mobile Robots for Internal Logistics: Challenges and Future Perspectives (arXiv 2512.15215, December 2025)", "https://arxiv.org/html/2512.15215v1"),
 "p5_gxo": ("Agility Robotics: Digit moves over 100,000 totes in commercial deployment (November 2025)", "https://www.agilityrobotics.com/content/digit-moves-over-100k-totes"),
 "p5_trr": ("The Robot Report: Agility and GXO Logistics plan expanded deployment of Digit (2026)", "https://www.therobotreport.com/agility-gxo-logistics-plan-expanded-deployment-digit-humanoid/"),
}
META = dict(desc="Match each move in your shop to a cart, a mobile robot, an autonomous forklift, a humanoid or a conveyor, with trips and minutes worked out.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "Mobile robots", "AMR", "Autonomous forklift", "Humanoid robots", "Material handling", "SME manufacturing"],
            related=[4, 8, 9], journal=["j2"])

# ---- the trip model: minutes = out and back at an average speed, plus loading and unloading ----
SPEED = dict(walk=1.2, lift=2.0, amr=1.2, fork=1.0, hum=0.6)      # m/s, averages including slowing and turning
HANDLE = dict(tote=0.4, cart=0.6, pallet=1.5, amr=1.0, fork=2.0, hum=2 / 3)  # minutes a trip, both ends together
AVAIL = dict(amr=0.90, fork=0.90, hum=2 / 3)                       # share of a shift the machine can work, after charging
SHIFT = M.SHOP["hours_per_shift"] * 60
# key, what, kg, one way m, loads a shift, heights, who else, how today, best machine
MOVES = [
 ("tote", "Totes of machined parts, machining to finishing", 12, 60, 40, "Stand to stand, 0.75 m", "People cross all day", "walk", "tote", "amr"),
 ("cart", "Cut blanks on a cart, laser to bending", 180, 25, 24, "Cart, on wheels", "People and forklifts", "walk", "cart", "amr"),
 ("frame", "Welded frames on a trolley, welding to finishing", 220, 40, 10, "Trolley, on wheels", "People cross all day", "walk", "cart", "amr"),
 ("pallet", "Sheet and bar pallets, receiving to rack", 800, 45, 12, "Floor to a 0.9 m beam", "Forklifts, a few people", "lift", "pallet", "fork"),
 ("ship", "Finished pallets, packing to dock", 500, 50, 10, "Floor to floor", "Forklifts, truck drivers", "lift", "pallet", "fork"),
 ("shelf", "Totes from shelf to the wash-line conveyor", 10, 4, 120, "Shelf at 1.0 m to 0.9 m", "Nobody but the loader", "walk", "tote", "hum"),
]
def trip(d, v, h): return 2 * d / v / 60 + h
BY = {m[0]: m for m in MOVES}
def person(k): m = BY[k]; return trip(m[3], SPEED[m[7]], HANDLE[m[8]])
def mach(k, c): return trip(BY[k][3], SPEED[c], HANDLE[c])
def pshift(k): return person(k) * BY[k][4]
def mshift(k, c): return mach(k, c) * BY[k][4]
def busy(mins, c): return 100 * mins / (SHIFT * AVAIL[c])
LOADS = sum(m[4] for m in MOVES); PTOT = sum(pshift(m[0]) for m in MOVES)
AMRK, FORKK = ["tote", "cart", "frame"], ["pallet", "ship"]
AMRM, FORKM, HUMM = sum(mshift(k, "amr") for k in AMRK), sum(mshift(k, "fork") for k in FORKK), mshift("shelf", "hum")
AMRP, FORKP = sum(pshift(k) for k in AMRK), sum(pshift(k) for k in FORKK)
BATCH = 4; BT = BY["tote"][4] // BATCH * trip(60, SPEED["walk"], HANDLE["tote"] * BATCH)
AFTER = AMRM - mshift("tote", "amr") + BY["tote"][4] // BATCH * mach("tote", "amr")      # robot minutes once totes travel in fours
AFTERN = BY["tote"][4] // BATCH + BY["cart"][4] + BY["frame"][4]
walkmin = lambda k, n: 2 * BY[k][3] / SPEED["walk"] / 60 * n
WALK = sum(walkmin(k, BY[k][4]) for k in AMRK); WALK2 = WALK - walkmin("tote", BY["tote"][4]) + walkmin("tote", BY["tote"][4] // BATCH)
OLDKG = 22.7 / 1.4                                                # Digit 5 lifts 22.7 kg, stated as 40% more than the model before it
f0, f1 = (lambda x: f"{x:,.0f}"), (lambda x: f"{x:.1f}")

NAMES = dict(amr="Mobile robot", fork="Autonomous forklift", hum="Humanoid")
VERD = {
 "tote": {"amr": ("yes", "docks and rolls it on", "The tote rolls from the stand onto the robot's powered deck, because both are the same height. The robot waits at the crossing until the person is clear. Without matching stands at both ends, a person has to load and unload it."),
          "fork": ("no", "nothing for the forks", "Forks need a pallet. This is a single 12 kg tote on a stand, and a truck built for about a tonne would block the aisle to move it. If your totes already travel stacked on a pallet, use the pallet move instead."),
          "hum": ("if", "only in a closed aisle", "A humanoid can carry a 12 kg tote, but slowly, and this aisle is shared with people. There is no published safety standard yet for robots that must balance to stay up, so the aisle is fenced off here. That rules it out for this shop.")},
 "pallet": {"amr": ("no", "cannot lift from the floor", "A flat-deck robot carries what is put on top of it. It has no forks to go under a pallet on the floor and no mast to reach the 0.9 m beam. It could shuttle pallets between raised stands, with a forklift at each end."),
            "fork": ("yes", "forks under, up to 0.9 m", "The forks go into the pallet openings, lift it clear of the floor, reverse out, square up to the rack, raise, place and withdraw. It needs clear floor to turn, a known pallet type and a rack beam within its autonomous lift height."),
            "hum": ("no", "far too heavy", f"The pallet weighs 800 kg. The newest warehouse humanoid announced in 2026 is rated for about 23 kg. Breaking the pallet down by hand to suit the robot would add work, not remove it.")},
 "shelf": {"amr": ("no", "no arms", "A mobile robot can drive up to the shelf, but it cannot reach in and take a tote. A person, an arm or a gravity rack has to do the last metre at both ends."),
           "fork": ("no", "forks need a pallet", "The forks line up with a shelf of single totes and have nothing to go under. The truck is also too big for a four-metre move."),
           "hum": ("yes", "reach, turn, step, place", "This is the job humanoids do today: take a tote from a shelf or a robot, turn, take a few steps and set it on a conveyor, inside a separated cell. It works, but a gravity rack that feeds the conveyor would do most of it with no robot.")},
}
ALLSAY = {
 "tote": "Only the mobile robot suits this move. It shares the aisle and yields to people. The humanoid is slower and needs the aisle closed.",
 "pallet": "Only the forklift can get under the pallet and up to the beam. The other two stop at the pallet and leave empty.",
 "shelf": "Only the humanoid has arms to reach the shelf. Before you buy arms, ask whether a gravity rack could feed the conveyor.",
}
def data():
    ks = ["tote", "pallet", "shelf"]
    return json.dumps(dict(names=NAMES,
        moves={k: dict(n=BY[k][4], person=round(pshift(k), 3), ptrip=round(person(k), 4), all=ALLSAY[k]) for k in ks},
        v={k: {c: dict(v=v, s=s, why=w, trip=round(mach(k, c), 4), min=round(mshift(k, c), 3), busy=round(busy(mshift(k, c), c), 2)) for c, (v, s, w) in VERD[k].items()} for k in ks}), ensure_ascii=False)

def fig3d():
    mv = "".join(f'<button type="button" class="ph-btn" data-mv="{k}" aria-pressed="{"true" if k == "tote" else "false"}">{t}</button>' for k, t in (("tote", "Tote across the floor"), ("pallet", "Pallet to rack"), ("shelf", "Tote, shelf to conveyor")))
    mc = "".join(f'<button type="button" class="ph-btn" data-mc="{k}" aria-pressed="{"true" if k == "amr" else "false"}">{t}</button>' for k, t in list(NAMES.items()) + [("all", "Compare all")])
    cells = "".join(f'<div class="ph-cell{" key" if i == 0 else ""}"><span class="k">{t}</span><strong id="ph5-{k}"></strong></div>' for i, (k, t) in enumerate((("can", "Can it do it?"), ("n", "Trips a shift"), ("t", "One round trip"), ("m", "Robot time a shift"), ("b", "Share of its working time"), ("p", "A person today, a shift"))))
    return f"""<figure class="ph-fig ph5" id="ph5">
<div class="ph-box">
<div class="ph-stagebox" id="ph5-stage">
<canvas role="img" aria-label="3D model of a small shop floor: a machining area and a finishing area joined by a marked aisle, a pallet at a dock door, a pallet rack along the back wall, and a shelf beside a conveyor. A mobile robot, an autonomous forklift or a humanoid tries the chosen delivery. Machines that can do it carry the load; machines that cannot drive up, stop inside a red ring and leave empty."></canvas>
<p class="ph-nogl" id="ph5-nogl" hidden>This browser cannot show the 3D model. The buttons below still give each verdict, the numbers and the reason.</p>
</div>
<div class="ph-panel">
<div class="ph-row" role="group" aria-label="Move"><span class="ph5-lab">Move</span>{mv}</div>
<div class="ph-row" role="group" aria-label="Machine"><span class="ph5-lab">Machine</span>{mc}</div>
<div class="ph5-data"><div class="ph-cells" id="ph5-cells">{cells}</div><table class="ph5-cmp" id="ph5-cmp" hidden></table></div>
<p class="ph-say" id="ph5-say" aria-live="polite"></p>
</div>
</div>
<figcaption>Figure 1. One delivery, three machines. Pick a move and a machine, or compare all three. Drag to turn the view. Distances are shortened and speeds are 2.5 times the model's, so the machines keep their true order; the numbers use the full distances in Table&nbsp;1.</figcaption>
<script type="application/json" id="ph5-data">{data()}</script>
</figure>"""

def fig_busy():
    X0, W = 200, 430; X = lambda m: X0 + W * m / SHIFT; s = ""
    for h in range(0, 9, 2):
        x = X(h * 60); s += f'<line x1="{x:.1f}" y1="34" x2="{x:.1f}" y2="206" stroke="{P.LINE}"/>' + P.txt(f"{x:.1f}", 226, f"{h} h", "middle", P.MUTED, 12.5)
    s += P.txt(X0, 20, "Hours of an eight-hour shift", fill=P.MUTED, fs=12.5)
    for i, (n, sub, c, parts, col) in enumerate((("One mobile robot", "three wheeled moves", "amr", [mshift(k, "amr") for k in AMRK], P.BLUE), ("One autonomous forklift", "two pallet moves", "fork", [mshift(k, "fork") for k in FORKK], P.GREEND), ("One humanoid", "shelf to conveyor", "hum", [HUMM], P.PURPLE))):
        y = 44 + i * 56; x = X0; av = AVAIL[c] * SHIFT
        s += P.txt(10, y + 14, n, bold=True, fs=13.5) + P.txt(10, y + 31, sub, fill=P.MUTED, fs=12.5)
        s += f'<rect x="{X0}" y="{y}" width="{W * av / SHIFT:.1f}" height="36" fill="{P.SAND}" stroke="#A9A392" stroke-dasharray="4 3"/>'
        for m in parts: w = W * m / SHIFT; s += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="36" fill="{col}" stroke="#fff"/>'; x += w
        s += P.txt(f"{x + 8:.1f}", y + 23, f"{f0(sum(parts))} min, {f0(busy(sum(parts), c))}% of its time", bold=True, fs=13)
    return P.svg("Bar chart of how much of an eight-hour shift each machine would work in the example shop", 760, 236, s)

def body():
    sl = lambda c: f"{SPEED[c]:.1f}"
    rows = "".join(f'<tr><td>{m[1]}</td><td class="num">{m[2]}</td><td class="num">{m[3]}</td><td class="num">{m[4]}</td><td>{m[5]}</td><td>{m[6]}</td><td class="num">{f0(pshift(m[0]))}</td></tr>' for m in MOVES)
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys5.css">
<p>Count the loads that move through the example shop, a 45-person metal fabricator, in one eight-hour shift, and you get {LOADS}. Together they take about {f1(PTOT / 60)} hours of walking, pushing and driving. None of the three machines below can take all of them. Some moves need no machine.</p>
<p>This part lets you name the best carrier for each move in your building: a cart, a conveyor, a mobile robot, an autonomous forklift, a humanoid or the person who does it now.</p>

<h2>Write the move list first</h2>
<p>Five facts decide the answer: what the load weighs, how far it goes, how often, how high it is picked up and set down, and who else is in the aisle. Table&nbsp;1 is the list for the example shop.</p>
{P.cap(1, "The example shop's six regular moves, for one shift")}
<table><thead><tr><th>Move</th><th class="num">Load, kg</th><th class="num">One way, m</th><th class="num">Loads</th><th>Pick-up and drop-off</th><th>Who shares the aisle</th><th class="num">Person, min</th></tr></thead><tbody>{rows}<tr class="oee-total"><td>Total</td><td></td><td></td><td class="num">{LOADS}</td><td></td><td></td><td class="num">{f0(PTOT)}</td></tr></tbody></table>
<p>The minutes come from a simple model: out and back at an average speed, plus the time to load and unload. People walk at {sl("walk")} metres a second and drive a forklift at {sl("lift")}. Loading and unloading together take {f0(HANDLE["tote"] * 60)} seconds for a tote, {f0(HANDLE["cart"] * 60)} for a cart and {f0(HANDLE["pallet"] * 60)} for a pallet. These are planning assumptions. Replace them with your own timings.</p>
<p>The list often solves part of the problem by itself. The {BY["tote"][4]} tote trips to finishing take {f0(pshift("tote"))} minutes because each tote goes alone. Put {BATCH} on a cart and the same work takes {f0(BT)}. Moving two departments closer can do more still, so read <a href="good-layout-bad-layout-what-travel-and-congestion-cost-an-sme-warehouse.html">what travel and congestion cost</a> before you automate a long walk.</p>

<h2>Three machines, three kinds of move</h2>
<p>An <strong>autonomous mobile robot</strong> (AMR) is a low, wheeled platform that finds its own way. It carries what is placed on it. One common mid-size model carries up to 250&nbsp;kg at up to 2&nbsp;metres a second{P.cite("p5_mir")}. It suits frequent, medium-distance moves in aisles shared with people. Its weak point is the ends of the trip: a person, a matching roller stand or a cart has to handle the loading.</p>
<p>An <strong>autonomous forklift</strong> handles pallets from the floor or a low beam. Read the lift height twice. One published model lifts 1,200&nbsp;kg to 2.7&nbsp;m with a person at the controls, but only to 1.0&nbsp;m on its own{P.cite("p5_otto")}. Others may reach higher, so ask for the autonomous figure at your load, in writing. Ask as well about broken boards and crooked pallets.</p>
<p>A <strong>humanoid</strong>, with two arms and two legs, takes a tote from one place, turns, walks a few steps and sets it down. Of these three, only it can take a tote off a shelf. It is also the lightest lifter and, in our model, the slowest.</p>
<p>Try the three on the same deliveries. A green ring means the machine can do the move, orange means only under a condition, and red means it cannot.</p>
{fig3d()}
<p>The robot times assume average speeds of {sl("amr")}, {sl("fork")} and {sl("hum")} metres a second; real machines slow for corners, doors and people. Loading and unloading take {f0(HANDLE["amr"] * 60)} seconds a trip for the mobile robot, {f0(HANDLE["fork"] * 60)} for the forklift and {f0(HANDLE["hum"] * 60)} for the humanoid. The humanoid figures are our guess; we found no published walking speed or totes per hour from a working site.</p>

<h2>What each machine would do all shift</h2>
<p>A machine also needs enough of the work it can do. Figure&nbsp;2 gives each machine every move that suits it.</p>
{P.fig(fig_busy(), 2, "How much of a shift each machine would work in the example shop. The dashed outline is the time it is available after charging: our assumption of 90% for the wheeled machines and two-thirds for the humanoid, from the 2-to-1 run-to-charge ratio its maker gives for the present model" + P.cite("digit5") + ".")}
<p>One mobile robot could cover all three wheeled moves, {sum(BY[k][4] for k in AMRK)} trips, and still be busy only {f0(busy(AMRM, "amr"))}% of its time. It would save about {f0(WALK)} minutes of walking a shift. Batch the totes first and the robot has {AFTERN} trips, is busy about {f0(busy(AFTER, "amr"))}% of its time and saves {f0(WALK2)} minutes, little better than the forklift. For this shop the robot waits.</p>
<p>One robot also needs one way of carrying. Totes on a powered deck, a cart and a trolley must all suit the same attachment, and the weight limit includes the cart or trolley. A 220&nbsp;kg load on a 40&nbsp;kg trolley is already over 250&nbsp;kg.</p>
<p>The forklift would be busy {f0(busy(FORKM, "fork"))}% of the time. It would replace {f0(FORKP)} minutes, spread across the day, of a driver who also unloads trucks. Here, keep the driver. A shop with long, repeated pallet runs would answer differently.</p>
<p>The humanoid would work {f0(HUMM)} minutes a shift on a job that takes a person {f0(pshift("shelf"))}. The prices and payback behind these choices are in {P.link(9)}, and <a href="automation-roi-for-sme-warehouses-robots-pick-to-light-and-vertical-lifts.html">an earlier article</a> works out when robots pay in a warehouse.</p>

<h2>The humanoid question, answered straight</h2>
<p>The published examples of humanoids moving material are mostly one job: moving totes between a shelf, a robot or a tugger and a conveyor.</p>
<ul>
<li>At GXO's Flowery Branch site in Georgia, Digit takes items on and off a mobile robot and moves them to a conveyor. The maker counts more than 100,000 totes{P.cite("p5_gxo")}. {P.ev("production", "vendor")} GXO says humanoids have not yet paid back{P.cite("p5_trr")}; {P.link(7)} has the details.</li>
<li>At Toyota's plant in Woodstock, Ontario, the plan is for seven Digits to take empty totes off an automated tugger and load full ones. It follows a year-long trial with three{P.cite("tmmcams")}. The contract planned a start in April 2026; no results are published, and we could not confirm that the work has begun. {P.ev("pilot", "user")}</li>
</ul>
<p>Notice who does the long haul in both cases: a wheeled vehicle. The humanoid fills the gap of a few metres that wheels leave. The badges show how far along each project is and who says so; {P.link(7)} explains them.</p>
<p>Legs and arms are worth considering when all of these are true: the load is a tote or box that one person could lift; pick-up and drop-off heights vary; the walk is short; the volume runs for most of the shift; you cannot change the fixtures at either end; and the area can be separated from people. The load limit is real. The newest model announced this year is rated for 22.7&nbsp;kg, 40% more than its predecessor, which works out to about {f0(OLDKG)}&nbsp;kg for the machines now in service. It is due on general sale only by the end of 2027{P.cite("digit5")}.</p>
<p>A cart, gravity rack or conveyor wins when you <em>can</em> change the fixtures. In the example shop, a sloped rack beside the wash line would let totes roll to the conveyor by themselves. A fixed arm wins when the walk is one or two steps. On flat floor, wheels beat legs: they need no power to stay upright. Most small shops should change the fixtures.</p>
<p>Safety settles the rest. The standard for robots that must balance to stay up is still a committee draft{P.cite("iso25785")}. Plan on a barrier between a humanoid and your people. A published standard alone will not remove it; your risk assessment decides. {P.link(8)} covers what to ask.</p>

<h2>How much of it is really learned?</h2>
<p>Less than the brochures suggest. Most mobile robots build a map with a laser scanner, find themselves on it and plan a route with conventional software. Learned models sometimes sit on top, telling a person from a pallet or predicting where someone will step. A recent paper shows the pattern. At a Volvo truck factory, robots carry mufflers about 150&nbsp;metres to the assembly line, up to 130 trips a day. The paper gives the fleet as six in one place and three in another. Ceiling cameras watch the floor, but the routes are drawn by hand and the planning is a classic shortest-path method. The authors note that learned motion planners need a lot of data and are hard to verify{P.cite("p5_volvo")}. {P.ev("pilot", "user")} Volvo co-wrote and helped fund the paper, which does not say whether this is a trial or full production.</p>
<p>By the definition in {P.link(1)}, then, many mobile robots are good traditional automation. That counts in their favour: their behaviour is easier to predict and test. The humanoid leans hardest on learning, for grasping and often for walking, so it carries the most risk of the site problems described in {P.link(3)}.</p>
<p>Ask every supplier the same question: which parts of this machine are learned, and what does it do when that part is unsure? The answer you want is that it slows, stops and calls someone.</p>

<h2>What the building has to provide</h2>
<p>Walk the route with Table&nbsp;2 before you call a supplier. Its robot and forklift figures come from the two data sheets cited above, and the humanoid's charging time from its maker{P.cite("digit5")}. All vary by model.</p>
{P.cap(2, "What each machine needs from your building")}
<table><thead><tr><th>Need</th><th>Mobile robot</th><th>Autonomous forklift</th><th>Humanoid</th></tr></thead><tbody>
<tr><td>Floor</td><td>Dry and clean; gaps and steps up to 20 mm; ramps up to 5%</td><td>Almost level: slope under 1.7%; low clearance, 45 mm</td><td>Flat, dry, clear of cables and offcuts; ask for tested limits</td></tr>
<tr><td>Aisle and doors</td><td>1.45 m corridor and 1.5 m doorway as standard; a 0.8 m doorway only with its safety fields muted</td><td>About 3.2 m one way at full speed, 2.3 m at reduced speed</td><td>Room for a separated cell</td></tr>
<tr><td>Pick-up and drop-off</td><td>Stands or carts at the deck's height</td><td>Known, sound pallets, set down square</td><td>Totes with a known grip, within reach</td></tr>
<tr><td>Wi-Fi</td><td>Coverage along the whole route, tested with the doors shut</td><td>Same, including the rack aisles and dock</td><td>Coverage in the cell</td></tr>
<tr><td>Charging</td><td>A clear spot for the dock near the route; about an hour</td><td>Charger and ventilation; about 1 hour (lithium) or 6 hours (lead-acid)</td><td>Dock inside the cell; about 1 hour for every 2 worked</td></tr>
<tr><td>Traffic rules</td><td>Right of way, crossings, and no parking on the route</td><td>The same, plus zones that manual forklifts stay out of</td><td>Nobody enters while it runs</td></tr>
</tbody></table>
<p>Then there is the software link. An enterprise resource planning (ERP) system or warehouse management system (WMS) can send the robot its jobs, and an autonomous forklift needs rack locations from one. For a mobile robot, begin with a call button at each stand and connect the systems once it has run for a month without help.</p>

<h2>The decision table</h2>
<p>Read Table&nbsp;3 from the top and stop at the first row that fits the move.</p>
{P.cap(3, "Match the move to the carrier, with the example shop's answers")}
<table><thead><tr><th>If the move is…</th><th>Use</th><th>In the example shop</th></tr></thead><tbody>
<tr><td>Avoidable, by moving a stand or a department</td><td>No carrier</td><td>Ask this of all six</td></tr>
<tr><td>Small, and can wait to be combined</td><td>A bigger batch on a cart</td><td>Totes to finishing: {f0(pshift("tote"))} down to {f0(BT)} minutes</td></tr>
<tr><td>Always between the same two points, a few metres apart</td><td>Gravity rack or conveyor</td><td>Shelf to wash line</td></tr>
<tr><td>On wheels or a stand, frequent, and in a shared aisle</td><td>Mobile robot</td><td>Blanks and frames, once there are more trips</td></tr>
<tr><td>On sound pallets, repeated for most of the shift, with room to turn</td><td>Autonomous forklift</td><td>None yet: only {f0(busy(FORKM, "fork"))}% busy</td></tr>
<tr><td>Totes at varied heights, a short walk, fixtures you cannot change, space you can close off</td><td>Humanoid, as a trial</td><td>None: the fixtures can change</td></tr>
<tr><td>Rare, varied or urgent</td><td>The person who does it now</td><td>Pallets in and out</td></tr>
</tbody></table>
<p>For this shop, the outcome is a cart and a sloped rack. A mobile robot can wait until there are more trips. The cart can start on Monday.</p>

<h2>What to do this month</h2>
<ol>
<li>Watch one shift and fill in the columns of Table&nbsp;1 for your five busiest moves. Time ten trips of each.</li>
<li>Remove, shorten or batch what you can. Recount the minutes.</li>
<li>Walk the route of the best remaining move with a tape measure. Record the narrowest point, the worst floor joint, the doors and the Wi-Fi signal.</li>
<li>Ask two suppliers to run your actual load on your route, with your people around, and to say which parts of the machine are learned.</li>
<li>Take the surviving move to the gates in {P.link(9)} before you sign anything.</li>
</ol>
{P.takeaway("Choose by the move. Wheels carry, forks lift pallets, and arms bridge short gaps. List the moves, remove what you can, and automate only one that keeps a machine busy on a floor that is ready for it.")}
{P.series_list(5)}
@@SOURCES@@
{P.NOTE}
{P.js3d("phys5")}"""
