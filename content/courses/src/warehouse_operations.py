"""Source for content/courses/warehouse-operations.json (run: python3 content/courses/src/warehouse_operations.py).

Warehouse Operations and Layout. V5.170 (Dec 2026). Case company Burrard Outdoor Supply is fictional.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("From dock to dock: how a warehouse flows", 7, r"""
<p>A warehouse receives goods, keeps them safe, and sends the right ones out on time. Every hour spent on anything else is a cost you can question.</p>
<h3>The case company</h3>
<p>We follow <strong>Burrard Outdoor Supply</strong>, a fictional Vancouver distributor of camping and outdoor gear with 30 staff. Six of them run the warehouse floor. It stocks 1,400 <strong>SKUs</strong> (stock keeping units, meaning distinct products or sizes) and ships about 160 orders a day to stores and online customers, with 4 lines on an average order. A <strong>line</strong> is one product on an order, whatever the quantity. The owner, Priya, thinks she needs a bigger building. The warehouse lead, Tom, thinks he needs more people. The course tests both ideas with numbers.</p>
<h3>The steps</h3>
<ol><li><strong>Receiving:</strong> unload, check and record what arrived.</li>
<li><strong>Put-away:</strong> move it to a storage location and record where it is.</li>
<li><strong>Storage and replenishment:</strong> hold reserve stock, and refill the <strong>pick face</strong>, the location pickers take from.</li>
<li><strong>Picking:</strong> collect the lines for each order.</li>
<li><strong>Packing:</strong> check, protect and label.</li>
<li><strong>Shipping:</strong> stage by carrier and load.</li></ol>
<p>Returns run the other way and need their own space. Without it, returned goods pile up at the dock. Picking usually costs the most: a widely cited review puts it at up to 55% of warehouse operating expense.</p>
<h3>Measure the flow before changing it</h3>
<table><thead><tr><th>Measure</th><th>What it tells you</th></tr></thead><tbody>
<tr><td>Dock-to-stock time</td><td>Hours from arrival until goods can be picked</td></tr>
<tr><td>Lines per picker-hour</td><td>Picking productivity</td></tr>
<tr><td>Orders shipped on time</td><td>What the customer sees</td></tr>
<tr><td>Order accuracy</td><td>Share of orders with no error</td></tr>
<tr><td>Location accuracy</td><td>Whether the stock records can be trusted</td></tr>
<tr><td>Positions occupied</td><td>How full the storage is</td></tr>
</tbody></table>
<p>Record two weeks of these before you change anything. This starting point is your <strong>baseline</strong>. Without one, nobody can tell later whether a change helped.</p>
<h3>Sources</h3>
<ul class="sources">
<li>De Koster, R., Le-Duc, T. and Roodbergen, K. J. (2007), <a href="https://pure.eur.nl/ws/portalfiles/portal/46713708/DesignandControl_2007.pdf" rel="noopener">Design and control of warehouse order picking: a literature review</a>, <em>European Journal of Operational Research</em></li>
</ul>
""", ["Goods flow through receiving, put-away, storage, picking, packing and shipping, with returns running back.",
      "Picking is usually the most expensive step, so it deserves the closest look.",
      "Record a two-week baseline of six simple measures before you change anything."],
 "Walk your own warehouse from the receiving door to the shipping door. Write down each step, who does it, and one place where goods sit and wait.",
 "A customer orders 12 tents of one model and 1 lantern. How many lines is that?",
 ["2 lines", "13 lines", "12 lines", "1 line"], 0,
 "A line is one product on an order, whatever the quantity. Tents and lantern make two lines."),

step("Receiving and put-away", 7, r"""
<p>Stock that is in the building but not yet in a location cannot be sold with confidence. Good receiving makes that waiting time short and the record right.</p>
<h3>Three habits at the door</h3>
<ul><li><strong>Know what is coming.</strong> Ask suppliers for an <strong>advance ship notice</strong> (ASN), a message that lists what is on the truck before it arrives.</li>
<li><strong>Count what you received, not what the slip says.</strong> A record copied from the packing slip carries the supplier's mistakes into your system.</li>
<li><strong>Label and record at once.</strong> Each pallet or carton gets an identity before it leaves the dock.</li></ul>
<h3>Put-away rules</h3>
<p>If the driver simply uses the nearest empty hole, fast sellers end up far away. A written rule is better: fast movers near packing, heavy items low, reserve stock above or near its own pick face. The driver records the location when the pallet is placed, not at the end of the shift.</p>
<h3>How much staging space do you need?</h3>
<p><strong>Staging</strong> is the marked floor area where goods wait between steps. Little's law, a basic result about queues, links three averages:</p>
<p>\[\text{pallets waiting} = \text{pallets arriving per hour} \times \text{hours each one waits}\]</p>
<p>Burrard receives 42 pallets in an 8-hour day, or \(42 / 8 = 5.25\) an hour. Each waits about 3 hours for put-away:</p>
<p>\[5.25 \times 3 = 15.75 \approx 16 \text{ pallets}\]</p>
<p>The staging lanes have 12 spots. On average that is about four pallets too many, and more after a busy morning. Cut the wait to 2 hours and the average falls to 10.5, which fits. No floor space was added. These are averages, so leave a margin for the morning peak.</p>
<h3>Skip put-away when you can</h3>
<p><strong>Cross-docking</strong> sends goods that are already sold straight from the receiving door to shipping. It works for back orders and full pallets for one store. See <a href="../post/the-dock-door-bottleneck-receiving-put-away-and-cross-docking">The Dock Door Bottleneck</a> for a simulated receiving day.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Little, J. D. C. and Graves, S. C. (2008), <a href="https://link.springer.com/doi/10.1007/978-0-387-73699-0_5" rel="noopener">Little's Law</a>, in <em>Building Intuition</em>, Springer</li>
<li>Yale, <a href="https://www.yale.com/4a4034/globalassets/coms/yale/north-america/documents/white-papers/yal-1558_werc2026updates_improvingdcmetricswhitepaper.pdf" rel="noopener">Improving DC metrics</a> (reports WERC's 2026 benchmarks, including best-in-class dock-to-stock under 3.1 hours)</li>
</ul>
""", ["Count and label goods at the door; do not copy the packing slip into the system.",
      "Average pallets waiting = arrival rate × waiting time, so a shorter wait needs less floor.",
      "Cross-dock goods that are already sold instead of storing and picking them."],
 "For one day, note when each delivery arrives and when its last pallet is in a location. Work out your average dock-to-stock time.",
 "A warehouse receives 6 pallets an hour and each waits 2 hours in staging. On average, how many pallets are waiting?",
 ["12", "3", "8", "24"], 0,
 "6 pallets an hour × 2 hours = 12 pallets, on average."),

step("Space: full positions or full cube?", 7, r"""
<p>"We are out of space" can mean two different things. Every storage position may be taken, or the building may really be full of product. The first problem is much cheaper to fix.</p>
<h3>Two measures</h3>
<p>\[\text{Location utilization} = \frac{\text{positions occupied}}{\text{positions available}}\]</p>
<p>\[\text{Cube utilization} = \frac{\text{volume of the loads}}{\text{volume of the openings they sit in}}\]</p>
<p>A <strong>position</strong> is one place that can hold a pallet. <strong>Cube</strong> is the trade word for volume.</p>
<h3>Burrard's numbers</h3>
<p>The pallet racks have 768 positions and 714 hold a pallet: \(714 / 768 = 93\%\). A common guide is that 80 to 85% is comfortable. Above that, drivers hunt for empty spots, move one pallet to reach another, and leave goods in aisles. Some well-run sites do operate at 90% or more, but they need tight control.</p>
<p>Now the cube. Each opening is 1.35 m wide, 1.1 m deep and 1.6 m high. The average load is 1.2 × 1.0 m and only 0.95 m high.</p>
<p>\[\frac{1.2 \times 1.0 \times 0.95}{1.35 \times 1.1 \times 1.6} = \frac{1.14}{2.376} = 48\%\]</p>
<p>So the racks are 93% occupied and, inside those openings, about half air.</p>
<h3>Win space back in this order</h3>
<ol><li><strong>Remove dead stock.</strong> Sixty pallets had no sales in 12 months.</li>
<li><strong>Combine part pallets.</strong> Merging pallets of the same SKU frees 40 more positions.</li>
<li><strong>Match storage to the item.</strong> Slow, small items belong on shelving, not in pallet openings.</li>
<li><strong>Adjust beam heights</strong> to suit today's loads.</li></ol>
<p>The article linked below starts with beam heights, because its racks had large, regular gaps. Burrard starts with stock, because that needs no rack work or engineering. Use the order that frees the most positions for the least cost in your building.</p>
<p>The first two steps leave \(714 - 60 - 40 = 614\) pallets in 768 positions, or 80%. Burrard no longer needs a bigger building this year.</p>
<p>Moving beams changes a rack's design. In BC a qualified person must do it, following the specifications of the manufacturer or a professional engineer, and sprinkler clearance must be checked too. The article <a href="../post/were-out-of-space-or-are-we-warehouse-cube-utilization-and-slotting">We're Out of Space, or Are We?</a> works through a larger example in 3D.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Camcode, <a href="https://camcode.com/blog/how-to-calculate-warehouse-space-utilization/" rel="noopener">How to calculate warehouse space utilization</a> (80 to 85% range and congestion above it)</li>
<li>Yale, <a href="https://www.yale.com/4a4034/globalassets/coms/yale/north-america/documents/white-papers/yal-1558_werc2026updates_improvingdcmetricswhitepaper.pdf" rel="noopener">Improving DC metrics</a> (WERC 2026: best-in-class sites use 90% or more of capacity)</li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-04-general-conditions" rel="noopener">OHS Regulation, Part 4</a>, section 4.43.1, Storage racks</li>
</ul>
""", ["Location utilization shows how full it feels; cube utilization shows how full it is.",
      "Above about 85% of positions occupied, most warehouses start to slow down.",
      "Clear dead stock and combine part pallets before you change racks or buildings."],
 "Count occupied and total positions in one rack area. Then measure ten load heights against their openings. Which number is worse?",
 "Racks are 94% occupied, but loads fill 45% of their openings. What should the owner do first?",
 ["Clear dead stock and combine part pallets", "Sign a lease for a second building nearby", "Add a level to every rack this weekend", "Leave more pallets staged in the main aisle"], 0,
 "Positions are full but the openings are not. Clearing dead and part pallets is the cheapest first step."),

step("Layout patterns: U, straight-through and L", 7, r"""
<p>Layout decides how far everything travels, every day, for years. Three patterns cover most buildings, and the site often chooses for you.</p>
<h3>The three patterns</h3>
<table><thead><tr><th>Pattern</th><th>Doors</th><th>Often suits</th><th>Watch for</th></tr></thead><tbody>
<tr><td>U-shape</td><td>Receiving and shipping on the same wall</td><td>Small and mid-sized sites with one truck yard</td><td>Inbound and outbound goods mixing at the dock</td></tr>
<tr><td>Straight-through</td><td>Receiving on one wall, shipping on the opposite wall</td><td>High volume, much cross-docking, separate traffic</td><td>Needs two yards; forklifts may travel far</td></tr>
<tr><td>L-shape</td><td>Two walls that meet at a corner</td><td>Sites with yard room on two adjacent sides</td><td>Traffic meeting at the corner</td></tr>
</tbody></table>
<h3>The letter matters less than the distances</h3>
<p>A Chmltech simulation of one example building found picking hours within about 3% of each other for all three patterns, when each was laid out well. What moved the results was how close the receiving doors were to the fast-moving stock. Your building may differ, but the lesson is useful: fix the distances first.</p>
<h3>Five rules that work in any pattern</h3>
<ul><li>Put packing next to shipping.</li>
<li>Put the fastest movers closest to packing.</li>
<li>Give receiving and shipping separate, marked staging lanes.</li>
<li>Keep aisles open at both ends where you can.</li>
<li>Keep people on foot and forklifts apart.</li></ul>
<h3>Burrard's plan</h3>
<p>Both of its dock doors are on one wall, so it is a U-shape. Yet packing sits in the far corner, where there was a free power outlet years ago. Tom traces ten orders on a floor plan. This is a <strong>spaghetti diagram</strong>: a line for every trip. The average order takes a 180 m walk, much of it to and from the packing corner. Moving two benches beside shipping needs an electrician and a weekend, not a new building.</p>
<p>Try it yourself in the free <a href="../assets/sim/layout-lab">Warehouse Layout Lab</a>, which replays a shift in different layouts. The articles <a href="../post/good-layout-bad-layout-what-travel-and-congestion-cost-an-sme-warehouse">Good Layout, Bad Layout</a> and <a href="../post/u-shape-straight-through-or-l-shape-choosing-a-warehouse-flow-pattern">U-Shape, Straight-Through or L-Shape</a> explain what it shows.</p>
""", ["U-shape, straight-through and L-shape differ in where the dock doors are.",
      "Short distances for fast movers matter more than the name of the pattern.",
      "Packing beside shipping and separate staging lanes help in every pattern."],
 "Draw your floor to scale and trace ten real orders on it. Where do the lines cross most often, and what sits at that point?",
 "A site has room for trucks on one side only. Which flow pattern is the natural starting point?",
 ["U-shape", "Straight-through", "L-shape", "Two separate buildings"], 0,
 "With one truck yard, receiving and shipping share a wall: a U-shape."),
]

M2 = [
step("Picking by the numbers", 9, r"""
<p>Before you hire another picker, find out where a picker's time goes. In most warehouses a large part of it is walking.</p>
<h3>Time for one order at Burrard</h3>
<p>Today one picker takes one order at a time. Tom times twenty trips and finds these averages:</p>
<table><thead><tr><th>Part of the trip</th><th>Working</th><th>Seconds</th></tr></thead><tbody>
<tr><td>Set-up: list, cart, labels</td><td></td><td>75</td></tr>
<tr><td>Walking</td><td>180 m at 1.0 m/s</td><td>180</td></tr>
<tr><td>Finding and taking items</td><td>4 lines × 25 s</td><td>100</td></tr>
<tr><td><strong>Total</strong></td><td></td><td><strong>355</strong></td></tr>
</tbody></table>
<p>Walking is \(180 / 355 = 51\%\) of the time. For 160 orders a day:</p>
<p>\[\frac{160 \times 355}{3600} = 15.8 \text{ picker-hours a day}\]</p>
<p>The day has 640 lines, so the rate is \(640 / 15.8 \approx 41\) lines per picker-hour.</p>
<h3>Four ways to pick</h3>
<ul><li><strong>Discrete:</strong> one picker, one order at a time. Simple, with little sorting. Suits few or large orders.</li>
<li><strong>Batch:</strong> one trip collects several orders. Suits many small orders. Each line must go into the right order's tote.</li>
<li><strong>Zone:</strong> each picker stays in one area. The parts of an order are passed along or merged later. Suits larger floors and different types of stock.</li>
<li><strong>Wave:</strong> orders are released in timed groups, often by carrier pickup. It is combined with the other methods.</li></ul>
<h3>What batching does</h3>
<p>Suppose Burrard picks 4 orders per trip on a cart with four totes. A trip walks 400 m, picks 16 lines and needs 5 s a line to put each into the correct tote:</p>
<p>\[75 + 400 + (16 \times 25) + (16 \times 5) = 955 \text{ s}\]</p>
<p>Forty trips a day take \(40 \times 955 / 3600 = 10.6\) hours, not 15.8. The walk per trip is longer, but it is shared by four orders.</p>
<h3>Check before you copy</h3>
<p>Batching adds a new error: the right item in the wrong tote. Add a scan or a clear check at each put. Also sort every pick list by location along the route. More detail is in <a href="../post/pickers-walk-half-the-day-pick-methods-and-pick-paths">Pickers Walk Half the Day</a>.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Bartholdi, J. J. and Hackman, S. T. (2017), <a href="https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf" rel="noopener">Warehouse &amp; Distribution Science, release 0.98</a>, Georgia Tech (reports travel as about 55% of order-picking time)</li>
</ul>
""", ["Split picking time into set-up, walking, and finding and taking; then attack the largest part.",
      "Batch picking shares one walk across several small orders but needs a check at each put.",
      "Zone picking divides the floor; wave picking times the release of orders to pickups."],
 "Time five picking trips with a stopwatch. Split each into set-up, walking, and finding and taking. What share is walking?",
 "Many small online orders, two pickers, one compact floor. Which method should be tested first?",
 ["Batch picking with one tote per order", "Zone picking with one zone for each aisle", "Discrete picking with one more person", "Wave picking with a wave for every order"], 0,
 "Small orders on a compact floor share a walk well, so batching is the first test."),

step("Slotting: put fast movers close", 8, r"""
<p><strong>Slotting</strong> means choosing which product goes in which location. It is often the cheapest way to cut walking, because nothing needs to be built.</p>
<h3>Rank by picks, not by dollars</h3>
<p>Count how many order lines each SKU had in the last three months. This is its <strong>velocity</strong>. An expensive tent that sells twice a month is important for finance, but not for walking. At Burrard, 210 SKUs (15% of the range) make 68% of all picks. They are spread over the whole building.</p>
<h3>Slotting rules</h3>
<ul><li><strong>Class A, fastest:</strong> nearest to packing, between knee and shoulder height.</li>
<li><strong>Class B:</strong> next in distance, or just above and below.</li>
<li><strong>Class C, slowest:</strong> far, high or low positions.</li>
<li><strong>Heavy items</strong> stay between knee and waist height, whatever their class.</li>
<li><strong>Look-alike items</strong> never sit side by side.</li>
<li><strong>Items often ordered together</strong> go near each other.</li></ul>
<p>Do not put every fast mover in one aisle. Pickers will block each other.</p>
<h3>The payback at Burrard</h3>
<p>Tom tests a new slotting plan on paper with real orders. The average walk falls from 180 m to 120 m per order. At 1.0 m/s, that saves 60 seconds on each of 160 orders:</p>
<p>\[\frac{160 \times 60}{3600} = 2.67 \text{ hours a day}, \quad 2.67 \times 250 = 667 \text{ hours a year}\]</p>
<p>At a <strong>loaded labour cost</strong> (wages plus payroll costs) of $36 an hour, that is worth $24,000 a year. The work costs $18,000 once: 400 product moves at half an hour each ($7,200), plus shelving, labels and a new cart ($10,800).</p>
<p>\[\text{Payback} = \frac{18{,}000}{24{,}000} = 0.75 \text{ years} = 9 \text{ months}\]</p>
<p>Picking falls from 15.8 to 13.1 hours a day. With slotting <em>and</em> batches of four, where a trip walks 260 m, it falls to 9.1. If packing moves too, measure the walk again.</p>
<h3>Are saved hours real money?</h3>
<p>Only if you use them. They count when overtime falls, when a hire is avoided or when the time does other paid work. Say which one applies before you promise a saving.</p>
<p>The calculator after this module uses these same numbers. Slotting also drifts as seasons change, so review it every quarter.</p>
""", ["Slot by how often an item is picked, not by its value.",
      "Fast and heavy items get the easy positions; keep look-alikes apart.",
      "Saved hours become money only when overtime, hiring or idle work really falls."],
 "List your 20 most-picked items for the last three months. Mark each location on the floor plan. How many are in the third of the building nearest to packing?",
 "An item is worth a lot of money but is picked once a month. Where should it be slotted?",
 ["In a slower position, secured if it needs it", "Beside the packing bench, because it is costly", "In the middle of the busiest A-item aisle", "On the floor near the receiving door"], 0,
 "Slotting follows pick frequency. High value may call for security, not for a prime position."),

step("Aisles and racking: density against access", 7, r"""
<p>Narrow aisles store more in the same building. Wide aisles make each pallet easier to reach. Every storage choice is a trade between <strong>density</strong> (how much you fit) and <strong>access</strong> (how easily you reach any one item).</p>
<h3>Common storage types</h3>
<table><thead><tr><th>Type</th><th>Density</th><th>Access</th><th>Suits</th></tr></thead><tbody>
<tr><td>Selective pallet rack</td><td>Low to medium</td><td>Every pallet directly</td><td>Many SKUs, few pallets of each</td></tr>
<tr><td>Double-deep rack</td><td>Medium</td><td>Front pallet first</td><td>Several pallets per SKU</td></tr>
<tr><td>Drive-in rack</td><td>High</td><td>Last in, first out</td><td>Many pallets of a few SKUs</td></tr>
<tr><td>Carton flow rack</td><td>Medium</td><td>First in, first out</td><td>Fast items picked by the carton</td></tr>
<tr><td>Shelving and bins</td><td>Low</td><td>By hand</td><td>Small and slow items</td></tr>
</tbody></table>
<p>Drive-in racks look attractive because they hold so much. For 1,400 SKUs they are a poor fit. Tom would move three pallets to reach the fourth.</p>
<h3>What an aisle width is worth</h3>
<p>Burrard's rack zone is 36.4 m wide. A double row of racks takes 2.4 m, including the gap between the rows. Its counterbalance forklift, the common type that turns into the rack, needs a 3.6 m aisle. One set of double row plus aisle is 6.0 m, so \(36.4 / 6.0 = 6.07\), or 6 full sets. Each set holds 128 pallets, for 768 in total.</p>
<p>A <strong>reach truck</strong> can work in about 2.8 m here. One set is then 5.2 m, and \(36.4 / 5.2 = 7\) sets fit:</p>
<p>\[7 \times 128 = 896 \text{ positions}, \quad \text{a gain of } 128 \text{ or } 17\%\]</p>
<p>The fit is exact, with nothing spare. If the truck needs only 5 cm more aisle, seven sets need 36.75 m, just six fit, and the gain disappears.</p>
<p>This is a teaching example. A real layout also loses space to columns, cross aisles, end aisles, sprinkler clearances and exits.</p>
<h3>Is the gain worth buying?</h3>
<p>It needs a different truck, trained operators, moved racks and new engineering. After clearing dead stock, Burrard has 154 empty positions. It should wait. Extra density pays only when you would otherwise rent space for those pallets. Published prices and a payback comparison are in <a href="../post/wide-narrow-or-very-narrow-aisles-warehouse-density-against-access">Wide, Narrow or Very Narrow Aisles?</a></p>
<p>Always take the required aisle width from the truck maker's data for your truck and your longest load, then add clearance. Racks in BC also need attention to earthquake loads. Permit rules vary by city, so ask yours before you move or add racking.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Engineers and Geoscientists BC, <a href="https://www.egbc.ca/getmedia/6b0e5ae0-d009-4022-a13b-9808e2d85b3b/Practice-Advisory-New-Regulations-for-Steel-Storage-Racks.pdf.aspx" rel="noopener">Practice advisory: new regulations for steel storage racks</a> (seismic loads, permits, engineering)</li>
</ul>
""", ["More density usually means harder access to each pallet.",
      "Selective racks suit many SKUs; drive-in racks suit many pallets of a few SKUs.",
      "Narrower aisles pay only if you would otherwise rent the extra positions."],
 "For your main rack zone, write the width of one double row plus its aisle. How many sets would fit if the aisle were 0.8 m narrower?",
 "A distributor stores 1,400 SKUs with one or two pallets of each. Which racking fits best?",
 ["Selective pallet racking", "Drive-in racking, four pallets deep", "Double-deep racking in every aisle", "Floor stacking in long lanes"], 0,
 "Many SKUs with few pallets each need direct access to every pallet."),

step("Packing, shipping and the dock schedule", 7, r"""
<p>Fast picking is wasted if orders then wait for a packing bench or miss the truck. The last hours of the day need their own plan.</p>
<h3>Size packing from the work</h3>
<p>Burrard packs 160 orders a day at 3 minutes each, which is \(160 \times 3 / 60 = 8.0\) hours. One person gives about 6.5 <strong>productive hours</strong> in an 8-hour shift, after breaks, meetings and clean-up. So \(8.0 / 6.5 = 1.23\), and the business needs two packing stations.</p>
<p>Then check the rush. The courier comes at 15:30. If 70 orders are still open at 13:30, they need \(70 \times 3 = 210\) minutes of packing. The last carton must be staged by 15:15, so the window is 105 minutes. Two packers have exactly 210 minutes between them, with nothing spare. Burrard needs a third person for that rush, or fewer orders left open at 13:30. A daily average would have hidden this.</p>
<h3>A bench that works</h3>
<ul><li>Boxes, tape, labels and filler within arm's reach.</li>
<li>Four or five box sizes, chosen from real order data.</li>
<li>One order open on the bench at a time.</li>
<li>A check of item and quantity before the box is closed.</li></ul>
<h3>Book the dock doors</h3>
<p>Burrard has 2 doors open 8 hours a day: 16 door-hours. It uses 6 deliveries of 60 minutes and 4 pickups of 30 minutes, for a total of 8 door-hours. Half the capacity is free, yet trucks queue.</p>
<p>The reason is timing. Five of the six deliveries arrive between 08:30 and 10:00. They need 5 door-hours, and two doors offer only 3 in that window. An <strong>appointment schedule</strong> spreads them out:</p>
<table><thead><tr><th>Time</th><th>Door 1</th><th>Door 2</th></tr></thead><tbody>
<tr><td>08:00 to 11:00</td><td>3 deliveries</td><td>2 deliveries, 1 hour spare</td></tr>
<tr><td>11:00 to 13:00</td><td>1 delivery, 1 hour spare</td><td>Load store orders, 2 pickups</td></tr>
<tr><td>13:00 to 16:00</td><td>Outbound staging</td><td>2 courier pickups</td></tr>
</tbody></table>
<p>A shared calendar is enough to start. Give regular suppliers a fixed slot, and keep a spare hour for late trucks.</p>
<h3>Work back from the cut-off</h3>
<p>Set the times in reverse: truck leaves 15:30, last carton staged 15:15, last order picked 14:45, last order accepted for today 14:00. Print these times and tell sales. A promise the floor cannot see is a promise it cannot keep.</p>
""", ["Size packing from minutes of work, then test the last two hours before pickup.",
      "Dock queues often come from bunched arrivals, not from too few doors.",
      "Set the day's cut-off times by working backwards from the truck."],
 "Write down the arrival time of every truck for one week. In which hour do the doors need more time than they have?",
 "At 14:00, 50 orders remain. Each takes 3 minutes to pack, and all must be packed by 15:00. How many packers are needed?",
 ["3 packers", "1 packer", "2 packers", "5 packers"], 0,
 "50 × 3 = 150 minutes of work in 60 minutes is 2.5, so three packers."),
]

M3 = [
step("Inventory accuracy and cycle counting", 7, r"""
<p>If the system sends a picker to an empty shelf, every plan built on that system is in doubt. Accuracy is a daily floor routine, not a year-end event.</p>
<h3>Measure by location</h3>
<p>Tom counts 120 locations chosen at random. In 104 of them, both the item and the quantity match the system:</p>
<p>\[\text{Location accuracy} = \frac{104}{120} = 86.7\%\]</p>
<p>His first report showed 99.6%, because he compared total units. A location with 10 too many had cancelled another with 10 too few. Both records are wrong, and a picker will meet both.</p>
<h3>Where records go wrong</h3>
<ul><li>Receiving copied the packing slip instead of counting.</li>
<li>A pallet was put in one location and recorded in another.</li>
<li>Stock was moved "for now" with no record.</li>
<li>A picker took a case when the order said a single unit.</li>
<li>Damaged goods were thrown out without an adjustment.</li></ul>
<h3>A cycle counting plan</h3>
<p><strong>Cycle counting</strong> checks a few locations every day, with the busiest checked most often. Burrard has 2,000 locations:</p>
<table><thead><tr><th>Class</th><th>Locations</th><th>Counts a year each</th><th>Counts a year</th></tr></thead><tbody>
<tr><td>A, most picked</td><td>300</td><td>12</td><td>3,600</td></tr>
<tr><td>B</td><td>600</td><td>4</td><td>2,400</td></tr>
<tr><td>C, least picked</td><td>1,100</td><td>1</td><td>1,100</td></tr>
<tr><td><strong>Total</strong></td><td><strong>2,000</strong></td><td></td><td><strong>7,100</strong></td></tr>
</tbody></table>
<p>Over 250 working days, that is \(7{,}100 / 250 \approx 28\) counts a day. At 2.5 minutes each, it takes about 71 minutes, best done before picking starts.</p>
<h3>Rules that make counts useful</h3>
<ul><li>Count <strong>blind</strong>: the counter does not see the system quantity.</li>
<li>Have a second person recount before any adjustment.</li>
<li>Write a cause for each error. Fix the most common cause each month.</li></ul>
<p>Correcting the number without the cause means correcting it again next month. The free course <a href="../challenge-page/inventory-management-for-smes">Inventory Management for SMEs</a> covers how much stock to hold. This course is about knowing where it is. See also <a href="../post/phantom-stock-inventory-accuracy-and-cycle-counting">Phantom Stock</a>.</p>
""", ["Measure accuracy by location, because errors in totals cancel each other.",
      "Count busy locations often and slow ones rarely, a few every day.",
      "Record and fix the cause of each error, not only the number."],
 "Pick 30 locations at random and count them blind. What share match the system in both item and quantity?",
 "Two locations each show 50 units. One holds 40 and the other holds 60. What is the location accuracy?",
 ["0%, because both records are wrong", "100%, because the total of 100 is right", "90%, the average of the two counts", "50%, because the errors cancel out"], 0,
 "Neither location matches its record, so neither is accurate."),

step("Mis-picks and what they cost", 7, r"""
<p>A picking error takes seconds to make and most of an hour to repair. The later you find it, the more it costs.</p>
<h3>The cost of one error at the customer</h3>
<p>Burrard adds up what happens when a customer receives the wrong sleeping bag:</p>
<table><thead><tr><th>Item</th><th>Cost</th></tr></thead><tbody>
<tr><td>Return freight</td><td>$14</td></tr>
<tr><td>Second shipment</td><td>$14</td></tr>
<tr><td>25 minutes of staff time at $36 an hour</td><td>$15</td></tr>
<tr><td>Credit to the customer</td><td>$8</td></tr>
<tr><td>Expected loss of future sales</td><td>$14</td></tr>
<tr><td><strong>Total</strong></td><td><strong>$65</strong></td></tr>
</tbody></table>
<h3>The yearly bill</h3>
<p>The warehouse picks 640 lines a day, or 160,000 a year. With paper lists, 0.5% are wrong: 800 errors. The packer's visual check finds 60% of them. The other 320 reach customers.</p>
<p>\[320 \times \$65 = \$20{,}800 \text{ a year}\]</p>
<h3>Does scanning pay?</h3>
<p>With a barcode scan at the pick face and at packing, Tom assumes that 0.1% of lines are still wrong and that 80% of those are caught. That leaves 32 errors and $2,080 a year. Scanners and set-up cost $14,000 once and $4,500 a year to run:</p>
<p>\[20{,}800 - 2{,}080 - 4{,}500 = \$14{,}220 \text{ a year saved}\]</p>
<p>The payback is \(14{,}000 / 14{,}220 = 0.98\) years, about 12 months. These rates are his assumptions. A two-week trial on one aisle will test them.</p>
<h3>Fix causes before you blame people</h3>
<ul><li><strong>Look-alike items</strong> side by side: move them apart.</li>
<li><strong>Poor labels:</strong> replace faded or handwritten location labels.</li>
<li><strong>Unit confusion:</strong> show "1 case = 6 units" on the label and the list.</li>
<li><strong>Rush at the cut-off:</strong> release orders earlier in the day.</li>
<li><strong>Wrong records:</strong> see the last lesson.</li></ul>
<p>Keep a simple error log: date, item, location, type and cause. Never use it to rank people in public. If errors are punished, they are hidden, and you lose the information you need. The article <a href="../post/mis-picks-mis-ships-and-the-real-cost-of-an-error">Mis-Picks, Mis-Ships and the Real Cost of an Error</a> shows when to stop adding checks.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Yale, <a href="https://www.yale.com/4a4034/globalassets/coms/yale/north-america/documents/white-papers/yal-1558_werc2026updates_improvingdcmetricswhitepaper.pdf" rel="noopener">Improving DC metrics</a> (WERC 2026: best-in-class operations pick 99.7% or more of orders correctly. This counts orders, not lines: 0.5% of lines wrong is about 2% of four-line orders)</li>
</ul>
""", ["Work out your own cost per error before you buy any check or scanner.",
      "Scanning pays when the errors it prevents cost more than it costs to run.",
      "Most mis-picks trace back to labels, slotting, units and records."],
 "Take your last five customer errors. For each, add up freight, time and credits. What is your average cost per error?",
 "Two similar tent pegs are confused every week. They sit in neighbouring bins. What is the best first fix?",
 ["Move them apart and improve the labels", "Warn the picker who made the last error", "Add a second full check to every order", "Raise the stock level of both items"], 0,
 "The slotting causes the error, so change the slotting and the labels."),

step("Labour planning for peaks", 8, r"""
<p>Camping gear peaks every spring. A peak you can see coming is a planning task, not an emergency.</p>
<h3>Turn orders into hours</h3>
<p>A <strong>labour standard</strong> is the normal time for one unit of work, measured on your floor. After re-slotting, Burrard uses:</p>
<ul><li><strong>Per order:</strong> picking 4.9 min, packing 3.0 min, shipping 1.0 min, replenishment 0.6 min. Total 9.5 min.</li>
<li><strong>Per pallet received:</strong> 8 min for unloading, checking and put-away.</li>
<li><strong>Fixed each day:</strong> 5 hours for counting, returns and housekeeping.</li></ul>
<table><thead><tr><th></th><th>Normal day</th><th>Peak day</th></tr></thead><tbody>
<tr><td>Orders × 9.5 min</td><td>160 → 25.3 h</td><td>280 → 44.3 h</td></tr>
<tr><td>Pallets × 8 min</td><td>42 → 5.6 h</td><td>60 → 8.0 h</td></tr>
<tr><td>Fixed work</td><td>5.0 h</td><td>5.0 h</td></tr>
<tr><td><strong>Total</strong></td><td><strong>35.9 h</strong></td><td><strong>57.3 h</strong></td></tr>
<tr><td>People at 6.5 productive h</td><td>5.5, so 6</td><td>8.8, so 9</td></tr>
</tbody></table>
<p>The crew of 6 fits a normal day. At the peak it is short by \(57.3 - 39.0 = 18.3\) hours a day.</p>
<h3>Four ways to close the gap</h3>
<ol><li><strong>Remove work first.</strong> Batch picking after slotting saves about 91 seconds an order. At 280 orders that is 7.1 hours a day, more than one person. That cuts the gap from 18.3 to about 11.2 hours.</li>
<li><strong>Cross-train.</strong> Packers who can pick move to where the queue is.</li>
<li><strong>Book temporary staff early.</strong> Tom assumes they work at 70% speed for two weeks. Three new people then give \(3 \times 6.5 \times 0.7 = 13.7\) hours. Fully trained, they give 19.5. Two trained people would just cover the remaining gap; the third covers absence and slow days. So they start two weeks <em>before</em> the peak.</li>
<li><strong>Use overtime for short gaps.</strong> Most BC employees earn time and a half after 8 hours in a day or 40 in a week, and double time after 12 hours in a day. Weeks of long days also bring fatigue and errors.</li></ol>
<p>Use some of each. The first two also help after the peak. The article <a href="../post/peak-season-without-the-panic-warehouse-labour-planning">Peak Season Without the Panic</a> compares yearly costs.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Government of BC, <a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/hours/overtime-pay" rel="noopener">Overtime pay</a> (exceptions apply, including averaging agreements and managers)</li>
</ul>
""", ["Labour standards turn an order forecast into hours, and hours into people.",
      "Remove work first, then cross-train, then add trained temporary staff.",
      "New temporary staff are slower at first, so start them before the peak."],
 "Write a time per order for picking and packing in your business. How many hours would 50% more orders need?",
 "A peak day needs 52 hours of work. Each person gives 6.5 productive hours. How many people are needed?",
 ["8", "7", "6", "10"], 0,
 "52 ÷ 6.5 = 8 people, before any allowance for absence."),

step("Safety: forklifts, people, racks and lifting", 9, r"""
<p>A warehouse mixes heavy vehicles, people on foot, tall loads and repeated lifting. This lesson is an introduction only. Your own risk assessment, training and rack engineering need qualified people, the current regulations and your employer's procedures.</p>
<h3>Forklifts</h3>
<p>In BC, operators must be trained to the CSA B335 lift truck standard and pass a test before they drive. The regulation names the 2015 edition (B335-15). CSA published a newer edition in 2025, so check with WorkSafeBC which one applies. Refresher training is due at least every three years, and also after an accident or incident caused by operator error. Operators inspect the truck before first use on each shift and report defects. They wear the seat belt where one is fitted.</p>
<h3>People on foot</h3>
<p>The BC regulation asks for marked walkways or safe work areas that separate pedestrians from mobile equipment, where practical. Where it is not, at least one other control is needed, such as posted speed limits, or a rule that driver and pedestrian acknowledge each other before the person on foot goes ahead. Good layout does this best: separate doors for people, barriers at packing, and put-away done outside picking hours.</p>
<h3>At the dock</h3>
<p>A trailer can roll, tip or drive away while a forklift is inside. Before anyone enters, secure it with wheel chocks or a dock lock, agree with the driver that it stays until released, and check the trailer floor, the dock plate and the lighting. Protect people from falls at open dock edges, and close doors that are not in use.</p>
<h3>Racking</h3>
<p>For racks 2.4 m or taller, and lower ones loaded by machine, section 4.43.1 of the regulation requires, among other things:</p>
<ul><li>rated capacity posted near the rack where workers can see it;</li>
<li>installation and removal by a qualified person, and changes that follow the manufacturer's or a professional engineer's specifications, with safe loading instructions available to workers;</li>
<li>regular inspection by a qualified person, with results recorded;</li>
<li>repair or replacement of damaged parts to specification.</li></ul>
<p>CSA A344, <em>User guide for steel storage racks</em> (2024 edition), gives guidance on use, inspection and damage. It is guidance, not a replacement for the regulation. Most damage is low down, where forklifts hit. If an upright is bent, keep people and trucks away and stop using every bay it supports. An upright inside a row holds up the bays on both sides, so close both, and the aisle on each side if a load could fall there. Have a qualified person decide how to unload and repair the rack. Never straighten or weld it yourself.</p>
<h3>Manual handling</h3>
<p>Employers in BC must identify and assess the risk of <strong>musculoskeletal injury</strong> (MSI), meaning harm to muscles, tendons, joints and similar tissue. They must then eliminate it or, where that is not practicable, minimize it. They must also teach workers to recognize the risks and early signs of injury, consult the joint health and safety committee or worker representative and the workers who do the job, and review the controls at least once a year. Keep heavy items between knee and waist height, use carts and lift tables, reduce twisting and reaching, and rotate tasks. WorkSafeBC has a free lift/lower calculator.</p>
<h3>Dangerous goods</h3>
<p>Some outdoor goods are dangerous goods, such as fuel canisters, bear spray and lithium batteries. Storage limits and shipping rules apply. Ask your fire department, insurer and carrier before you choose where to store them.</p>
<h3>Outside BC</h3>
<p>Each province and territory has its own rules. OSHA is the US regulator and does not govern Canadian workplaces.</p>
<h3>Sources</h3>
<ul class="sources">
<li>WorkSafeBC, OHS Regulation, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-16-mobile-equipment" rel="noopener">Part 16, Mobile equipment</a> and <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-04-general-conditions" rel="noopener">Part 4, General conditions</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/health-safety/education-training-certification/forklift-operator" rel="noopener">Forklift operator training</a> and <a href="https://worksafebc.com/en/health-safety/hazards-exposures/lifting-handling" rel="noopener">Lifting and handling</a></li>
<li>CSA Group, <a href="https://store.csastandards.org/store/product/CSA_A344:24/" rel="noopener">CSA A344:24</a>; WSPS, <a href="https://www.wsps.ca/resource-hub/home/new-updated-csa-guideline-provides-step-by-step-process-for-effective-rack-inspections" rel="noopener">Rack inspection guideline article</a> and <a href="https://www.wsps.ca/resource-hub/articles/loading-and-unloading-trailers-safely" rel="noopener">Loading and unloading trailers safely</a></li>
</ul>
""", ["Forklift operators in BC need CSA B335 training, and a refresher every three years or after an incident they caused.",
      "Separate people and vehicles by layout first, then by rules and signals.",
      "Post rack capacity, inspect with a qualified person, and close every bay that a damaged upright supports."],
 "Walk one aisle today. Look for missing capacity signs, bent uprights and places where people and forklifts cross. Report what you find in writing.",
 "A forklift hits a rack upright and bends it. What should the supervisor do first?",
 ["Keep people away and close the bays on both sides", "Straighten the upright and keep picking", "Finish the shift and note it for next week", "Move the heaviest pallets to a higher beam"], 0,
 "A bent upright supports the bay on each side and may have lost strength. Close both and let a qualified person decide the next step."),
]

M4 = [
step("When does a WMS pay?", 8, r"""
<p>A <strong>warehouse management system</strong> (WMS) records what is in each location and tells people what to do next: where to put a pallet, what to pick, which route to take. It can pay well, but not at every size.</p>
<h3>Two realistic options</h3>
<ul><li><strong>ERP module plus scanners.</strong> An <strong>ERP</strong> is the system that runs orders, stock and accounting. Many have an inventory module with bin locations.</li>
<li><strong>Cloud WMS.</strong> A specialist system linked to the ERP, with directed put-away and batch or wave picking.</li></ul>
<h3>Burrard's comparison at 160 orders a day</h3>
<p>Tom starts from today's paper process, before any slotting or batching. His figures are estimates, to be replaced by quotes:</p>
<table><thead><tr><th></th><th>ERP module + scanners</th><th>Cloud WMS</th></tr></thead><tbody>
<tr><td>One-time cost</td><td>$22,000</td><td>$45,000</td></tr>
<tr><td>Running cost a year</td><td>$9,600</td><td>$38,400</td></tr>
<tr><td>Labour saved, hours a day</td><td>3.5</td><td>6.0</td></tr>
<tr><td>Labour saved a year at $36</td><td>$31,500</td><td>$54,000</td></tr>
<tr><td>Fewer errors, a year</td><td>$15,000</td><td>$18,700</td></tr>
<tr><td><strong>Net saving a year</strong></td><td><strong>$36,900</strong></td><td><strong>$34,300</strong></td></tr>
<tr><td><strong>Payback</strong></td><td><strong>7 months</strong></td><td><strong>16 months</strong></td></tr>
</tbody></table>
<p>Today the simpler option wins. If savings grow in step with orders and running costs stay the same, the picture changes at 300 orders a day: about $77,600 a year for the module and $97,900 for the WMS. Spread the one-time costs over five years and the two are equal at about 200 orders a day. Your break-even will differ. In our article <a href="../post/do-we-need-a-wms-yet-when-spreadsheets-stop-scaling">Do We Need a WMS Yet?</a>, a different example warehouse crosses over at about 135 orders a day, because its costs and savings are built up differently. It also finds the two options close in cost from about 100 to 250 orders a day. Burrard is inside that range, so treat any break-even as a band, not a line, and let fit decide within it.</p>
<p>Two cautions. More users raise the subscription, which moves the break-even up. And do not count a saving twice: slotting, batching and scanning from earlier lessons are part of these figures. If you make those changes first, compare the software with the improved process. Its saving will be smaller.</p>
<h3>Other reasons to move</h3>
<ul><li>Lot, serial or expiry dates must be traced.</li>
<li>Several sites, channels or clients share the stock.</li>
<li>Only one or two people know where things are.</li>
<li>Large customers demand electronic notices and labels.</li></ul>
<h3>Choose on your own work</h3>
<p>Fix the process and label every location first. Then write 10 to 15 real tasks, such as "receive a short delivery" or "pick four orders in one trip". Ask at least three vendors to show each task with your products. Check links to your ERP and couriers. Go live in a quiet month. See <a href="../post/do-we-need-a-wms-yet-when-spreadsheets-stop-scaling">Do We Need a WMS Yet?</a></p>
<p>To see what a WMS does, you can try the free <a href="../wms-demo">Chmltech WMS demo</a>. <strong>Disclosure:</strong> Chmltech built this demo, so treat it as a learning aid, not as a neutral recommendation. Compare any system against others.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Descartes (a WMS vendor), <a href="https://www.descartes.com/resources/knowledge-center/how-much-does-wms-software-cost" rel="noopener">How much does WMS software cost?</a> (cloud price ranges per user, base fees and set-up)</li>
</ul>
""", ["A WMS directs the work; it is more than a stock list.",
      "At lower volumes, an ERP module with scanners can beat a full WMS.",
      "Test vendors on your own tasks, and go live in a quiet month."],
 "List five tasks that go wrong in your warehouse each week. For each, note whether software, a label or a rule would fix it.",
 "A site ships 90 simple orders a day, has an ERP with a bin module, and still picks from paper. What is the sensible first step?",
 ["Test the ERP module with scanners", "Buy an enterprise WMS to be ready for growth", "Wait until the site reaches 500 orders a day", "Build a custom system before fixing labels"], 0,
 "At this volume, the module already owned plus scanners usually gives most of the benefit at low cost."),

step("When does automation pay?", 8, r"""
<p>Automation saves time on the work it touches, and only when there is enough of that work. The test is the same for a tape machine and a robot.</p>
<h3>The payback test</h3>
<p>\[\text{Payback (years)} = \frac{\text{one-time cost}}{\text{yearly saving} - \text{yearly running cost}}\]</p>
<p>Burrard compares two machines. The prices are illustrative.</p>
<table><thead><tr><th></th><th>Carton sealer</th><th>Vertical lift module</th></tr></thead><tbody>
<tr><td>What it does</td><td>Tapes each box</td><td>Brings trays of small items to the picker</td></tr>
<tr><td>One-time cost</td><td>$9,000</td><td>$160,000</td></tr>
<tr><td>Hours saved a day</td><td>0.89 (20 s an order)</td><td>2.2</td></tr>
<tr><td>Labour saved a year</td><td>$8,000</td><td>$19,800</td></tr>
<tr><td>Running cost a year</td><td>$800</td><td>$7,000</td></tr>
<tr><td><strong>Payback</strong></td><td><strong>1.25 years</strong></td><td><strong>12.5 years</strong></td></tr>
</tbody></table>
<p>The dull machine wins. The lift module would also free 70 m² of floor. If Burrard would otherwise rent that space at $280 a square metre a year, it is worth another $19,600, and the payback falls to 4.9 years. After its clean-up Burrard has space, so this value is not real today.</p>
<h3>What changes the answer</h3>
<ul><li><strong>Volume.</strong> At twice the lines, the lift module saves twice the labour, but costs about the same.</li>
<li><strong>Shifts.</strong> A machine used 16 hours a day earns more than one used 7.</li>
<li><strong>Space.</strong> Freed floor has value only if it avoids rent or a move.</li>
<li><strong>Safety.</strong> Less lifting and reaching can justify a machine that pays back slowly.</li></ul>
<h3>Before you sign</h3>
<ol><li>Fix slotting, batching and records first. They cost less, and they reduce the time a machine could save.</li>
<li>Test the payback at today's volume, not only at the volume in the growth plan.</li>
<li>Ask for a trial, or a rental such as robots as a service, with an exit date.</li>
<li>Ask who repairs it, how fast, and how you ship when it stops.</li>
<li>Get the link to your ERP or WMS priced in writing.</li></ol>
<p>Vendor claims such as "twice as productive" describe the step the machine touches, not the whole building. <a href="../post/automation-roi-for-sme-warehouses-robots-pick-to-light-and-vertical-lifts">Automation ROI for SME Warehouses</a> tests three options at several volumes.</p>
""", ["Payback = one-time cost ÷ (yearly saving − yearly running cost).",
      "Simple machines on frequent tasks often beat large systems at low volume.",
      "Count freed floor only when it avoids rent or a move."],
 "Name one repeated task in your warehouse. Estimate seconds saved per order by a simple machine, then its yearly value.",
 "A machine costs $30,000, saves $17,000 a year in labour and costs $2,000 a year to run. What is its payback?",
 ["2.0 years", "1.8 years", "1.6 years", "15 years"], 0,
 "30,000 ÷ (17,000 − 2,000) = 2.0 years."),

step("Common mistakes and keeping the gains", 7, r"""
<p>Most warehouse improvements work in the first month. Many are gone within a year. The difference is a short routine that somebody owns.</p>
<h3>Eight common mistakes</h3>
<ol><li><strong>Renting space before measuring it.</strong> Check positions and cube first.</li>
<li><strong>Hiring before timing.</strong> If half the trip is walking, a new person walks too.</li>
<li><strong>Slotting once.</strong> Last spring's fast movers are this winter's slow ones.</li>
<li><strong>Speeding up one step only.</strong> Faster unloading fills staging if put-away stays the same.</li>
<li><strong>Trusting totals.</strong> Stock errors cancel out in the sum and hide.</li>
<li><strong>Buying software to fix a messy process.</strong> The mess then runs faster.</li>
<li><strong>Training temporary staff in the busiest week.</strong></li>
<li><strong>Treating safety as separate from layout.</strong> Crossing points cost time and hurt people.</li></ol>
<h3>A routine that holds</h3>
<table><thead><tr><th>When</th><th>What</th><th>Who at Burrard</th></tr></thead><tbody>
<tr><td>Each day, 10 min</td><td>Stand-up: yesterday's late orders and errors, today's trucks, safety concerns</td><td>Tom and the crew</td></tr>
<tr><td>Each day, 71 min</td><td>Cycle counts</td><td>One trained counter</td></tr>
<tr><td>Each week</td><td>Six measures on one page; one cause to fix</td><td>Tom</td></tr>
<tr><td>Each quarter</td><td>Re-slot the top 50 items; review dead stock and labour standards</td><td>Tom and Priya</td></tr>
<tr><td>On a set schedule</td><td>Rack inspection, truck maintenance, training dates</td><td>Qualified people, tracked by Tom</td></tr>
</tbody></table>
<h3>Watch pairs of measures</h3>
<p>One measure alone can mislead. Track lines per hour <em>with</em> order accuracy, so that speed is not bought with errors. Track positions occupied <em>with</em> dock-to-stock time, so that a fuller rack does not slow the dock. If one improves while its partner gets worse, you have moved the problem, not solved it.</p>
<h3>Ask the people who do the work</h3>
<p>Pickers know which label is wrong and which aisle blocks. Ask one question each week: "What slowed you down?" Fix something small within days, and say who raised it. People stop reporting problems when nothing happens.</p>
<p>A layout change can also free cash tied up in stock. <a href="../post/from-layout-to-cash-inventory-turns-and-a-layout-payback-calculator">From Layout to Cash</a> includes a payback calculator.</p>
""", ["Measure space and time before you rent, hire or buy.",
      "Pair measures, such as speed with accuracy, so one is not won at the other's cost.",
      "Short daily, weekly and quarterly routines stop the gains from fading."],
 "Choose two measures that should be watched together in your warehouse. Write what you would do if one rises while the other falls.",
 "Lines per hour rose 15%, but customer errors doubled. What does this show?",
 ["Speed was gained at the cost of accuracy", "The pickers now need a higher speed target", "The error log should be stopped for a while", "Errors always double when volume increases"], 0,
 "The paired measure shows that the problem moved from time to quality."),

step("Your one-page warehouse improvement plan", 10, r"""
<p>A good plan fits on one page, starts with numbers and gives each action one owner. Copy the table below and fill in the last column.</p>
<h3>The plan</h3>
<table><thead><tr><th>Section</th><th>Burrard's example</th><th>Your warehouse</th></tr></thead><tbody>
<tr><td>Goal and date</td><td>Ship 280 orders a day by 1 May, in the same building</td><td></td></tr>
<tr><td>Baseline</td><td>41 lines per picker-hour; 86.7% location accuracy; 93% of positions occupied; 320 errors a year at customers</td><td></td></tr>
<tr><td>Main limit</td><td>Walking is 51% of picking time</td><td></td></tr>
<tr><td>First 30 days</td><td>Clear 60 dead pallets, merge part pallets, start daily counts, book dock slots</td><td></td></tr>
<tr><td>Days 31 to 60</td><td>Move packing beside shipping, re-slot the top 210 items, mark walkways</td><td></td></tr>
<tr><td>Days 61 to 90</td><td>Trial batch picking and scanning on one aisle; train temporary staff</td><td></td></tr>
<tr><td>Safety checks</td><td>Rack inspection by a qualified person; operator training dates; lifting risks reviewed with the safety committee</td><td></td></tr>
<tr><td>Cost and payback</td><td>Slotting: $18,000, 9 months</td><td></td></tr>
<tr><td>Targets</td><td>49 lines per picker-hour after slotting, 65 once batching covers the whole floor; 97% location accuracy; about 80% of positions occupied</td><td></td></tr>
<tr><td>Owner and review</td><td>Tom; every Friday, 15 minutes</td><td></td></tr>
</tbody></table>
<h3>Fill it in well</h3>
<ul><li><strong>Name one main limit.</strong> If everything is a priority, nothing is.</li>
<li><strong>Do the free things first.</strong> They show results early and pay for the next step.</li>
<li><strong>Change one thing at a time</strong> on a trial aisle, so you know what worked.</li>
<li><strong>Tell people why.</strong> Include the crew before the racks move, not after.</li></ul>
<p>Burrard's target of 65 lines an hour is below the 71 that the paper model predicts for slotting with batches of four. Real floors have interruptions, so leave a margin.</p>
<h3>Where to go next</h3>
<ul><li><a href="../challenge-page/inventory-management-for-smes">Inventory Management for SMEs</a>: how much to stock and when to order.</li>
<li><a href="../challenge-page/sales-and-operations-planning">Sales and Operations Planning (S&amp;OP) for SMEs</a>: agree on one demand plan, so peaks do not surprise the floor.</li>
<li><a href="../challenge-page/ac58bd83-591d-4c25-9aac-71755f469d3c">Workplace Transformation via 5S Mastery</a>: keep each area sorted, labelled and safe.</li></ul>
<p>Finish with the 20-question exam to earn your certificate.</p>
""", ["Start from a measured baseline and name one main limit.",
      "Do low-cost fixes first, then trial larger changes in one area.",
      "Give every action one owner, one date and a short weekly review."],
 "Complete the last column for your own warehouse. Show it to one person who works on the floor and one who pays the bills. Change it after both talks.",
 "What should come first in a warehouse improvement plan?",
 ["A measured baseline of today's performance", "A shortlist of software and robot vendors", "A drawing of the ideal future building", "A new bonus scheme for the fastest pickers"], 0,
 "Without a baseline you cannot choose the right action or prove that it worked."),
]

SCEN = dict(
 start="space",
 curve_title="Projected readiness for the spring peak", curve_from_start=True, curve_start="start", curve_you="Your projected readiness", curve_ref="A well-prepared warehouse",
 outcome_label="Outcome · 12 weeks later, at the spring peak",
 meters=[dict(key="adoption", label="Peak readiness", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=45)],
 nodes={
  "space": dict(week="Week 1", title="The racks are full",
   text="The spring peak is 12 weeks away. The racks are 93% occupied and pallets stand in the aisles. A landlord offers a small second building next door, with a decision needed this week.",
   choices=[
    dict(label="Sign the lease. Space is the problem, and the offer will not last.", next="picking", fx=dict(adoption=-6, trust=-3),
         why="You now pay rent and move stock between buildings, but the dead stock and the half-empty openings are still there."),
    dict(label="Stack the extra pallets in the main aisle until the peak has passed.", next="picking", fx=dict(adoption=-8, trust=-9),
         why="Forklifts and pickers squeeze past each other. Travel slows, and the crew sees a safety risk being accepted."),
    dict(label="Spend one week measuring positions and cube, then clear dead stock and merge part pallets.", next="picking", fx=dict(adoption=11, trust=6),
         why="About 100 positions come free at little cost, and occupancy falls to about 80%. The lease is not needed this year."),
   ]),
  "picking": dict(week="Week 3", title="Picking is slow",
   text="Orders are up 15% and pickers stay late three days a week. A sales manager says that they simply need to work faster.",
   choices=[
    dict(label="Set a higher lines-per-hour target and post each picker's result on the wall.", next="software", fx=dict(adoption=-6, trust=-10),
         why="Walking is half of the trip and nobody can walk much faster. Errors rise, and people feel blamed for the layout."),
    dict(label="Time some trips, then move the fastest items next to packing.", next="software", fx=dict(adoption=12, trust=8),
         why="The walk per order falls from 180 to 120 m. The crew saves over two and a half hours a day without rushing."),
    dict(label="Hire one more picker now and leave the slotting as it is.", next="software", fx=dict(adoption=2, trust=2),
         why="It gives some relief, but the new person spends half the day walking too, and the cost repeats every year."),
   ]),
  "software": dict(week="Week 5", title="The software offer",
   text="A vendor offers a discount on a full WMS if it goes live in week 11, one week before the peak. Location labels are still incomplete.",
   choices=[
    dict(label="Decline the date. Finish labels and records now, trial scanning on one aisle, and plan software for the autumn.", next="people", fx=dict(adoption=10, trust=8),
         why="Clean locations and a small scanning trial help this peak. The software choice can be made calmly in a quiet season."),
    dict(label="Accept. The discount is large and the system will force good habits.", next="people", fx=dict(adoption=-12, trust=-8),
         why="Go-live and training land on the busiest weeks. Missing labels stop the system from directing anyone."),
    dict(label="Drop all system work until next year, including the labels.", next="people", fx=dict(adoption=-4, trust=-3),
         why="Avoiding a risky go-live is wise, but pickers still lose time and make errors at unlabelled locations."),
   ]),
  "people": dict(week="Week 7", title="Three more people",
   text="The labour plan shows a gap of about 18 hours a day at the peak. An agency can send three people at any time.",
   choices=[
    dict(label="Ask for them on the first peak day, so that no wage is wasted.", next="rack", fx=dict(adoption=-7, trust=-6),
         why="They are slowest exactly when you need them most, and nobody has time to train them."),
    dict(label="Start them two weeks early, pair each with a trained person, and cross-train two packers.", next="rack", fx=dict(adoption=11, trust=7),
         why="By the peak they work at close to full speed, and the cross-trained packers can move to the longest queue."),
    dict(label="Skip the agency and plan daily overtime for the whole crew.", next="rack", fx=dict(adoption=-4, trust=-8),
         why="Overtime covers part of the gap at a higher hourly cost. After a few weeks of long days, errors and absence grow."),
   ]),
  "rack": dict(week="Week 10", title="A bent upright",
   text="Two weeks before the peak, a forklift bends a rack upright near the floor. The bay holds popular tents. The driver reports it at once.",
   choices=[
    dict(label="Thank the driver, close the bays on both sides of the upright, and call a qualified person. Pick the tents from stock elsewhere.", next=None, fx=dict(adoption=10, trust=10),
         why="Nobody is put at risk, the repair follows the maker's or an engineer's instructions, and people keep reporting damage."),
    dict(label="Keep using the bay, but ask everyone to be careful until after the peak.", next=None, fx=dict(adoption=-10, trust=-12),
         why="A damaged upright may have lost strength. Care does not restore it, and the crew learns that speed comes before safety."),
    dict(label="Have the maintenance helper hammer it straight tonight, and discipline the driver.", next=None, fx=dict(adoption=-8, trust=-14),
         why="A home-made repair does not meet the specification. Punishing an honest report means that the next hit stays hidden."),
   ]),
 },
 endings=[
  dict(min=75, title="Ready for the peak", text="Orders leave on time, the racks have room and the crew goes home at a normal hour. You fixed space, walking and people before the rush, and you kept the floor safe."),
  dict(min=55, title="You get through it, just", text="Most orders ship, but some days end late and the same problems will return next year. Look at the decisions where readiness fell."),
  dict(min=0, title="A hard spring", text="Late orders, tired people and avoidable risks. The peak was predictable, but the work to prepare for it came too late or in the wrong place. Try different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in small warehouses, not measured values.",
)

course = dict(
 id="warehouse-operations-and-layout",
 title="Warehouse Operations and Layout",
 tagline="Move goods with less walking, fewer errors and more usable space, using simple numbers from your own floor.",
 summary=("Learn to run a small warehouse well: receiving, space, layout, picking, slotting, cycle counting, labour and safety, with worked numbers. "
          "You will measure how full the building really is, find where picking time goes, slot fast movers, schedule the dock, "
          "plan people for a peak and judge when a WMS or automation pays. The course follows a fictional Vancouver distributor of outdoor gear "
          "and ends with a one-page improvement plan for your own warehouse. Safety content is introductory and refers to WorkSafeBC and CSA guidance."),
 audience=["Warehouse leads and supervisors in small and mid-sized businesses",
           "Owners and managers of distribution and online retail businesses",
           "Inventory, purchasing and logistics staff who depend on the warehouse",
           "Anyone moving into a warehouse role who wants the whole picture"],
 outcomes=["Map the flow from dock to dock and set a baseline with six measures",
           "Tell full positions from full cube, and win space back in the right order",
           "Calculate picking time, compare pick methods and slot by velocity",
           "Set up cycle counting and work out the cost of a picking error",
           "Turn an order forecast into labour hours and a safer floor plan",
           "Judge when a WMS or automation pays, and write a one-page plan"],
 modules=[
  dict(title="Flow, Space and Layout", summary="How goods move from dock to dock, how to measure space, and how to choose a layout pattern.", steps=M1),
  dict(title="Picking, Slotting and Shipping by the Numbers", summary="Travel time, pick methods, slotting, racking choices, packing and dock scheduling.", steps=M2),
  dict(title="Running the Warehouse Day to Day", summary="Accurate stock records, fewer errors, enough people at the peak and a safe floor.", steps=M3),
  dict(title="Investing Wisely and Keeping the Gains", summary="When a WMS or automation pays, common mistakes, and your one-page improvement plan.", steps=M4),
 ],
 labs=[
  dict(id="who-symptoms", type="classify", title="Symptom to cause: where would you look first?", after_step=4,
       intro="Nine things seen at Burrard Outdoor Supply, the course's fictional distributor. For each, choose the area to look at first, then check your answers.",
       config=dict(categories=["Receiving and put-away", "Space use", "Layout and flow", "Measurement"], items=[
        dict(text="Goods delivered yesterday are still in the staging lanes, so sales cannot promise them.", answer=0, why="Long dock-to-stock time is a receiving and put-away problem."),
        dict(text="Racks are 93% occupied, but the average load fills about half of its opening.", answer=1, why="Positions are full while the cube is not, so look at how the space is used."),
        dict(text="Packing is in the far corner, and every finished order crosses the building to reach shipping.", answer=2, why="Packing belongs beside shipping. This is a layout fault."),
        dict(text="The owner says that picking has improved, but nobody recorded lines per hour before the change.", answer=3, why="Without a baseline, no one can show whether the change helped."),
        dict(text="Sixty pallets have not sold in 12 months and still hold rack positions.", answer=1, why="Dead stock uses positions that live stock needs."),
        dict(text="Quantities are typed in from the supplier's packing slip without counting the goods.", answer=0, why="The error enters at the receiving door."),
        dict(text="Pickers walk into aisles that are closed at one end and have to come back the same way.", answer=2, why="Dead-end aisles add travel. Opening the far end or adding a cross-aisle is a layout fix."),
        dict(text="Four part pallets of the same stove take up four full positions.", answer=1, why="Merging part pallets frees positions at almost no cost."),
        dict(text="The weekly report shows only total units shipped, so late and wrong orders are never seen.", answer=3, why="The report needs on-time and accuracy measures as well as volume."),
       ])),
  dict(id="who-calc", type="calc", title="Picking hours and travel-saving payback", after_step=8,
       intro="Burrard's numbers from the slotting lesson are filled in. Replace them with your own timings to see what a shorter walk would be worth.",
       config=dict(calc="pick_travel_saving", note="Assumes 250 working days a year, one order per trip, and no change in time per order other than walking. For batch picking, enter the walk per order (trip distance ÷ orders in the trip) and allow separately for sorting time. The saving is real only if the hours freed reduce overtime, avoid hiring or do other useful work. Subtract any yearly running cost.")),
  dict(id="who-peak", type="scenario", title="Get Burrard ready for the spring peak", after_step=14,
       intro="You advise Tom, the warehouse lead at Burrard Outdoor Supply, a fictional Vancouver distributor. The spring camping peak is 12 weeks away. Make five decisions and watch their effect on readiness and on the team.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="flow", title="From dock to dock", caption="Click each step. Picking is marked because it usually takes the most labour.",
       config=dict(bottleneck=3, steps=[
        dict(label="Receive", text="Unload, count, label and record."),
        dict(label="Put away", text="Move to a location and record it at once."),
        dict(label="Store", text="Hold reserve stock and refill the pick faces."),
        dict(label="Pick", text="Collect the lines for each order. Often half of the time is walking."),
        dict(label="Pack", text="Check, protect and label."),
        dict(label="Ship", text="Stage by carrier and load before the cut-off.")])),
  dict(step=4, type="compare", kicker="Two patterns", title="U-shape and straight-through", caption="Switch between the two. An L-shape sits between them, with doors on two walls that meet.",
       config=dict(neutral=True, left=dict(title="U-shape", points=["Receiving and shipping on the same wall", "Needs only one truck yard", "Doors and dock staff can be shared", "Separate lanes are needed so that inbound and outbound do not mix"]),
                   right=dict(title="Straight-through", points=["Receiving and shipping on opposite walls", "Needs a yard on both sides", "Inbound and outbound trucks stay apart", "Fast movers can be near receiving or shipping, but not both"]))),
  dict(step=6, type="bars", title="Picking hours a day at Burrard", caption="The same 160 orders, picked four ways. Slotting and batching work best together.",
       config=dict(unit="hours", total=False, items=[
        dict(label="One order at a time, today", value=15.8),
        dict(label="One at a time, re-slotted", value=13.1),
        dict(label="Batches of 4, today", value=10.6),
        dict(label="Batches of 4, re-slotted", value=9.1, highlight=True)],
        note="Worked example with stated times: 1.0 m/s walking, 75 s set-up per trip, 25 s per line, plus 5 s per line to sort batches.")),
  dict(step=9, type="cycle", title="The cycle counting loop", caption="Click each stage. The loop is only useful if it reaches the cause.",
       config=dict(center="Every day", stages=[
        dict(label="Select", text="List today's locations, busy ones most often."),
        dict(label="Count blind", text="Count without seeing the system quantity."),
        dict(label="Recount", text="A second person checks any difference."),
        dict(label="Find cause", text="Check recent receipts, moves and picks."),
        dict(label="Fix", text="Correct the record, then the process that broke it.")])),
  dict(step=11, type="timeline", title="Preparing for a peak", caption="Click each phase. The dates count back from the first peak week.",
       config=dict(phases=[
        dict(label="12 weeks out", title="Plan the hours", items=["Agree on the forecast with sales", "Check labour standards", "Calculate the gap"]),
        dict(label="8 weeks out", title="Remove work", items=["Clear dead stock", "Re-slot peak items", "Trial batch picking"]),
        dict(label="4 weeks out", title="Prepare people", items=["Book temporary staff", "Cross-train packers and pickers", "Check trucks and scanners"]),
        dict(label="2 weeks out", title="Train early", items=["Temporary staff start", "Pair with trained staff", "Confirm carrier pickups"])])),
  dict(step=14, type="stack", title="What to have in place before automation", caption="Click each layer, from the bottom up.",
       config=dict(top_label="Automation that pays", layers=[
        dict(label="Safe, clear floor", text="Marked walkways, sound racks and no pallets in aisles."),
        dict(label="Accurate records", text="Labelled locations and stock records that people trust."),
        dict(label="Good slotting", text="Fast movers close to packing, reviewed each quarter."),
        dict(label="Steady process", text="Written methods for picking, packing and receiving."),
        dict(label="Enough volume", text="Enough work to keep the machine busy most of the day.")])),
 ],
 exam=[
  E("What does dock-to-stock time measure?", ["Hours from a delivery's arrival until its goods can be picked", "Hours that an average pallet stays in the rack before it is sold", "Hours needed to load an outbound truck at the shipping door", "Hours between a customer's order and the delivery to the customer"], 0, "It covers the whole inbound chain: waiting, unloading, checking and put-away."),
  E("Eight pallets arrive each hour and staging has 20 spots. What is the longest average wait that fits?", ["2.5 hours", "2.0 hours", "3.0 hours", "12 hours"], 0, "20 ÷ 8 = 2.5 hours, by Little's law. In practice, plan for less, because arrivals bunch."),
  E("Why should receiving staff count goods instead of copying the packing slip?", ["The slip may be wrong, and the error would enter your records", "The slip belongs to the driver and has to be handed back at the door", "Counting is always faster than reading the supplier's document", "The slip never shows the names of the products delivered"], 0, "Copying the slip carries any short or over shipment into the system."),
  E("A rack zone has 500 positions and 460 hold a pallet. What is its location utilization, and what does it suggest?", ["92%, so expect congestion", "92%, so there is plenty of room", "46%, so half the zone is empty", "80%, so it is in the usual range"], 0, "460 ÷ 500 = 92%, above the 80 to 85% range where most sites run comfortably."),
  E("Loads average 0.9 m³ and sit in openings of 1.8 m³. What does this tell you?", ["Half of the opening volume is air", "Half of the rack positions are empty", "The racks are overloaded by half", "The building is half its needed size"], 0, "Cube utilization is 0.9 ÷ 1.8 = 50%. It says nothing about how many positions are occupied."),
  E("Which change helps in every layout pattern?", ["Placing packing beside shipping", "Sharing one staging lane for all goods", "Closing one end of each aisle", "Putting slow movers beside packing"], 0, "It shortens the last move for every order, whatever the pattern."),
  E("A picker's trip takes 300 seconds: 60 for set-up, 150 for walking and 90 for taking items. What share is walking?", ["50%", "30%", "20%", "60%"], 0, "150 ÷ 300 = 50%."),
  E("What new type of error does batch picking bring?", ["The right item put into the wrong order's tote", "A pallet stored in a rack above its rated load", "A supplier's invoice paid twice by mistake", "A delivery that arrives without an appointment"], 0, "One trip holds several orders, so each put needs a check."),
  E("What is the main purpose of wave picking?", ["To release groups of orders to match pickup times", "To give each picker one aisle for the whole year", "To pick every order alone, from start to finish", "To store pallets two deep in every rack bay"], 0, "Waves are timed releases, often set by carrier departures."),
  E("A new slotting plan saves 45 seconds an order. The site ships 200 orders a day, 250 days a year. How many hours are saved a year?", ["625 hours", "150 hours", "2,500 hours", "37,500 hours"], 0, "45 × 200 ÷ 3,600 = 2.5 hours a day, and 2.5 × 250 = 625 hours."),
  E("Which figure should decide an item's slot?", ["How many order lines it appears on", "How much one unit costs to buy", "How long it has been in the range", "How large its supplier's company is"], 0, "Walking depends on how often a location is visited."),
  E("A supplier recommends drive-in racking to a business with 2,000 SKUs and one pallet of each. What is the main problem?", ["Pallets in front block access to those behind", "It stores fewer pallets than selective racking", "It can only be used in refrigerated buildings", "It needs a wider aisle beside every pallet"], 0, "Drive-in racking suits many pallets of a few SKUs."),
  E("Trucks queue every morning, yet the doors are used for only half of the day's hours. What should be tried first?", ["Give suppliers appointment times", "Build two more dock doors", "Ask pickers to unload the trucks", "Close the dock in the afternoon"], 0, "The doors have capacity. The arrivals are bunched, so spread them."),
  E("A site has 200 A locations counted 12 times a year and 800 others counted twice. How many counts a day over 250 days?", ["16", "4", "10", "40"], 0, "200 × 12 + 800 × 2 = 4,000 counts, and 4,000 ÷ 250 = 16 a day."),
  E("A counter finds 12 units where the system shows 20. What should happen next?", ["A second person recounts, then the cause is traced", "The record is changed to 12 and the matter is closed", "The difference is kept for the year-end count", "The counter is asked to count until 20 are found"], 0, "Recount before adjusting, then find out why the record was wrong."),
  E("A warehouse sends 400 wrong lines a year to customers at $60 each. Scanning would stop 90% of them and cost $6,000 a year. What is the net yearly saving?", ["$15,600", "$21,600", "$18,000", "$24,000"], 0, "400 × $60 × 90% = $21,600, less $6,000 to run it = $15,600."),
  E("When should temporary staff start, if they need two weeks to reach full speed?", ["About two weeks before the peak", "On the first day of the peak", "When overtime reaches its limit", "One week after the peak begins"], 0, "They are then trained when the work arrives."),
  E("Which statement about storage racks in BC is correct?", ["A qualified person must inspect them regularly, with results recorded", "Any worker may move a beam if the new level is lower than the old one", "Rated capacity needs to be known only by the manager and the installer", "CSA A344 replaces the provincial regulation for all steel pallet racks"], 0, "Section 4.43.1 requires regular inspection by a qualified person and a record of the results."),
  E("An owner wants a WMS because the warehouse is disorganized and locations have no labels. What is the best advice?", ["Fix labels and basic processes first, then test systems", "Buy the system now, because it will organize the floor", "Choose the vendor with the longest list of features", "Go live just before the peak to get the fastest return"], 0, "A WMS depends on clear locations and steady processes."),
  E("A vendor counts $30,000 a year for floor space that a machine would free. When is that value real?", ["When it avoids rent or a move you would otherwise pay for", "Whenever the machine is smaller than the shelving it replaces", "When the vendor's other customers reported the same value", "Whenever the freed area is larger than 50 square metres"], 0, "Empty floor that you do not need saves nothing."),
 ],
)

if __name__ == "__main__":
    write(course, "warehouse-operations", __file__, lengths=True, shuffle_seed=1205, links=True)
