"""Physical AI series, Part 6: inspection robots in process plants."""
import json
import pcommon as P, pmodel as M

SOURCES = {
 "p6_dow": ("Kas and co-authors, Dow: Using unmanned aerial vehicles and robotics in hazardous locations safely, Process Safety Progress (2019), abstract", "https://doi.org/10.1002/prs.12066"),
 "p6_cea": ("Seyssaud et al.: Indoor UAV for Nuclear Investigation: Experimental Qualification and Field Feedback, Journal of Field Robotics (2026), abstract", "https://doi.org/10.1002/rob.70357"),
 "p6_imp": ("BNN Bloomberg: Oil and gas industry players embracing AI and other tech (May 2025)", "https://www.bnnbloomberg.ca/business/technology/2025/05/11/take-it-to-the-next-level-oil-and-gas-industry-players-embracing-ai-and-other-tech/"),
 "p6_part9": ("British Columbia: Occupational Health and Safety Regulation, Part 9, Confined Spaces", "https://www.bclaws.gov.bc.ca/civix/document/id/lc/statreg/296_97_07"),
 "p6_tcwhere": ("Transport Canada: Where to fly your drone", "https://tc.canada.ca/en/aviation/drone-safety/learn-rules-you-fly-your-drone/where-fly-your-drone"),
 "p6_tcsafe": ("Transport Canada: Flying your drone safely and legally (modified November 4, 2025)", "https://tc.canada.ca/en/aviation/drone-safety/learn-rules-you-fly-your-drone/flying-your-drone-safely-legally"),
 "p6_tc2025": ("Transport Canada: 2025 summary of changes to Canada's drone regulations", "https://tc.canada.ca/en/aviation/drone-safety/2025-summary-changes-canada-drone-regulations"),
 "p6_cec": ("Burr, Electrical Industry Canada: Guide to the Canadian Electrical Code, 26th edition, Section 18, Hazardous locations (September 2024, modified October 2025)", "https://electricalindustry.ca/latest-articles/guide-to-the-canadian-electrical-code-part-1i-26th-edition-a-road-map-section-18-hazardous-locations"),
 "p6_exdog": ("World Pipelines: ANYbotics starts customer deliveries of ANYmal X (October 2026)", "https://www.worldpipelines.com/equipment-and-safety/27102026/anybotics-starts-customer-deliveries-of-anymal-x/"),
}
META = dict(desc="Drones, quadrupeds and crawlers in process plants: what each can inspect, where rules stop it, and which round or tank entry to hand over first.",
            cats=["process-engineering", "artificial-intelligence"],
            tags=["Physical AI", "Inspection Robots", "Drones", "Confined Space", "Hazardous Areas", "Process Safety", "Predictive Maintenance"],
            related=[7, 8, 9], journal=["j2"])

STOPS = ["Pump gauge", "Pump bearing", "Exchanger", "Classified area", "Pipe rack", "Inside Tank 1"]
# status y / p (part) / n, sensor, reading, explanation
Q = ["quad", "Four-legged robot", [
 ["y", "Camera", "410 kPa", "The camera reads the pressure gauge from the same spot on every round. The reading sits inside its limits of 350 to 450 kPa, so it goes to the trend and nobody is interrupted."],
 ["y", "Thermal camera", "82 °C, limit 75", "Finding: the bearing on the middle pump reads 82 °C. Its usual value is near 61 °C. The robot can photograph it and raise an alert. A person has to check it, decide whether to switch pumps and write the work order."],
 ["y", "Microphone", "No hiss", "An ultrasonic microphone listens along the exchanger flanges for the hiss of a leak. The robot stands clear of the hot end and hears nothing unusual."],
 ["p", "Gas sensor", "0% of LEL, outside", "This robot has no certificate for the classified area, so it samples from outside the boundary and turns back. LEL is the lower explosive limit. A clear reading here says little about the gas beside the vessel."],
 ["n", "None", "Not possible", "The pipes are more than four metres up. A camera on the ground sees the underside and misses the top of the insulation, where water gets in."],
 ["n", "None", "Not possible", "A walking robot does not suit a tank entry: the opening is tight, the floor may be slick, and it cannot see the upper wall up close."]]]
D = ["drone", "Drone", [
 ["n", "None", "Wrong tool", "A drone could photograph the gauge, but it would spend minutes of battery and fly close to people to do a job a walking robot, or a fixed transmitter, does better."],
 ["n", "None", "Wrong tool", "Hovering low beside running pumps puts the drone near people and pipework. A thermal camera on a ground robot, or a fixed sensor, is the better choice."],
 ["n", "None", "Wrong tool", "Rotor noise works against listening for leaks, and the exchanger is easy to reach from the ground."],
 ["n", "None", "Not allowed", "A drone is an energized device with motors and a lithium battery. Without certification for this area it stays out."],
 ["y", "Camera, close up", "Jacket open", "Finding: the metal jacket over the insulation has opened at a support, and water can get in. Nobody climbed to see it. A person still has to strip the insulation and look for corrosion on the pipe."],
 ["y", "Camera and lights", "No visible damage", "A small caged drone enters the emptied, isolated tank and films the wall and welds. Nobody goes inside. It shows the surface only; it does not measure how much steel is left."]]]
C = ["crawl", "Crawler", [
 ["n", "None", "Not possible", "A crawler holds to steel with magnets and works on the surface it is driving on. It is the wrong shape for a round."],
 ["n", "None", "Not possible", "The crawler cannot reach the bearing and has no reason to."],
 ["n", "None", "Not possible", "A different device, pushed through the tubes with the exchanger open, does tube inspection. That is a shutdown job."],
 ["n", "None", "Not allowed", "The same rule applies: no certificate for the area, no entry."],
 ["p", "Camera in the pipe", "Shutdown only", "A pipe crawler can film the inside of a line that is large enough, drained, isolated and opened. It cannot do this on a running line."],
 ["y", "Ultrasonic probe", "5.1 mm, was 6.4", "Finding: the wall measures 5.1 mm here, against 6.4 mm at the last survey. The crawler found the thin spot without anyone inside. An inspector has to judge whether the tank can go back into service."]]]
DATA = dict(stops=STOPS, robots=[dict(id=r[0], name=r[1], s=r[2]) for r in (Q, D, C)], find=dict(quad=1, drone=4, crawl=5))

def seen(p, n): return 1 - (1 - p) ** n
def pc(x): return "99.9%" if .995 <= x < 1 else f"{100 * x:.0f}%"
WEEKLY, DAILY, SHIFT = 2, 14, 42                                # a two-week fault: one round a week, a day, a shift (three shifts)
READS, FALSE = 40, 0.01

def flow():
    mk = f'<defs><marker id="p6ah" viewBox="0 0 10 10" refX="0" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{P.NAVY}"/></marker></defs>'
    H = 11.2
    def ln(pts):                                                 # last point is the box edge; the line stops at the arrowhead's back
        (x0, y0), (x1, y1) = pts[-2:]; L = abs(x1 - x0) + abs(y1 - y0)
        pts = pts[:-1] + [(x1 - (x1 - x0) / L * H, y1 - (y1 - y0) / L * H)]
        return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{P.NAVY}" stroke-width="1.6" marker-end="url(#p6ah)"/>'
    b = P.box
    s = mk + b(10, 24, 130, 60, ["Robot round", "takes a reading"]) + b(210, 24, 130, 60, ["Compare with", "limit and trend"]) \
        + b(440, 24, 130, 60, ["Person checks", "the finding"], fill="#FBEBD3", stroke=P.ORANGE) + b(620, 24, 130, 60, ["Work order", "with photo"], fill="#FBEBD3", stroke=P.ORANGE) \
        + b(210, 150, 130, 50, "Trend history") + b(620, 150, 130, 50, ["Person repairs"], fill="#FBEBD3", stroke=P.ORANGE)
    s += ln([(140, 54), (210, 54)]) + ln([(340, 54), (440, 54)]) + ln([(570, 54), (620, 54)]) + ln([(275, 84), (275, 150)]) + ln([(685, 84), (685, 150)])
    s += ln([(685, 200), (685, 232), (75, 232), (75, 84)])
    s += P.txt(390, 42, "outside limit", "middle", P.MUTED, 12.5) + P.txt(286, 121, "inside limit", "start", P.MUTED, 12.5) + P.txt(480, 222, "read again after the repair", "middle", P.MUTED, 12.5)
    return P.svg("Flow of an inspection reading. The robot reading is compared with a limit and trend. Inside the limit it goes to the trend history. Outside it, a person checks the finding, a work order is raised, a person repairs, and the robot reads again.", 760, 244, s)

def figure():
    rb = "".join(f'<button type="button" class="ph-btn" data-r="{i}" aria-pressed="false">{r["name"]}</button>' for i, r in enumerate(DATA["robots"]))
    sb = "".join(f'<button type="button" class="ph-btn ph6-stop" data-s="{i}" aria-pressed="false"><b>{i + 1}</b> {t}<i></i></button>' for i, t in enumerate(STOPS))
    return f"""<figure class="ph-fig ph6" id="ph6">
<div class="ph-box">
<div class="ph-stagebox" id="ph6-stage"><canvas id="ph6-cv" role="img" aria-label="3D model of a small process plant with two tanks, three pumps, a heat exchanger, a pipe rack and a classified area. The chosen robot follows its route and stops where it can take a reading."></canvas>
<p class="ph-nogl" id="ph6-nogl" hidden>This browser cannot show the 3D model. The buttons below still explain every stop.</p>
<div class="ph6-pop" id="ph6-pop" aria-hidden="true" hidden><b>Finding</b><span></span></div></div>
<div class="ph-panel">
<div class="ph-row" role="group" aria-label="Choose a robot">{rb}</div>
<div class="ph-row ph6-stops" role="group" aria-label="Choose a stop">{sb}</div>
<div class="ph-cells"><div class="ph-cell key"><span class="k">Can it do this stop?</span><strong id="ph6-can"></strong></div><div class="ph-cell"><span class="k">Sensor</span><strong id="ph6-sen"></strong></div><div class="ph-cell"><span class="k">Reading</span><strong id="ph6-val"></strong></div></div>
<p class="ph-say" id="ph6-say" aria-live="polite"></p>
</div></div>
<figcaption>Figure 1. The example plant, with one inspection route for each robot. Pick a robot, then a stop, including the stops it has to skip. Drag to turn the view. All readings are illustrative. One drone is drawn for both of its jobs; in practice the pipe rack and the tank call for different models.</figcaption>
<script type="application/json" id="ph6-data">{json.dumps(DATA, ensure_ascii=False)}</script>
</figure>"""

def body():
    rows = "".join(f"<tr><td>{pc(p)}</td><td>{pc(seen(p, WEEKLY))}</td><td>{pc(seen(p, DAILY))}</td><td>{pc(seen(p, SHIFT))}</td></tr>" for p in (0, .05, .15))
    false_n = READS * FALSE * DAILY
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys6.css">
<p>Tank 1 is due for an internal inspection. It has been emptied, washed and isolated. The permit is on the clipboard, a rescue team is on call, and someone is about to climb through a hole at the base to look at a wall with a flashlight.</p>
<p>That climb is the first thing to give a robot. A daily walk past the pumps comes second. By the end you will be able to check that order against your own plant: what each machine can read, where it has to stop, and what a person must still do.</p>
<p>Our example plant is small and in Vancouver: two tanks, a row of three pumps, a heat exchanger, an overhead pipe rack and one classified area, where flammable vapour may be present. It is made up, but most plant engineers will recognize it.</p>

<h2>What a round collects</h2>
<p>An operator round gathers more than the numbers on the sheet. The operator reads gauges, feels heat, hears a bearing change its tone, smells solvent and notices the hose left across the walkway. Then the operator does something about it: closes a valve, wipes up a drip, calls maintenance.</p>
<p>A robot takes the measurable part of that. A camera reads gauges and valve positions and records corrosion. A thermal camera finds hot bearings and electrical connections. An ultrasonic microphone hears leaks. A gas sensor samples the air. The robot does this from the same spot, at the same angle, every time, which makes its readings easy to compare. It cannot wipe up the drip, and it reports only what somebody set it up to look for.</p>
<h3>Does a robot that only looks count as Physical AI?</h3>
<p>It counts when a learned model decides the robot's own movement: how it places its feet, gets around a pallet or chooses where to stand. The robot is then acting in the real world, even though it never touches the process. A fixed camera does not count, however clever its software, and neither does a drone steered by a pilot. {P.link(1)} gives the full test. When you choose a tool, the label matters less than the job.</p>

<h2>Follow the route</h2>
<p>The figure puts three robots in the example plant. None of them can do all six stops.</p>
{figure()}

<h2>Match the machine to the job</h2>
{P.cap(1, "What each type suits, and where it stops.")}
<div class="tbl"><table><thead><tr><th>Robot</th><th>Suits</th><th>Cannot do</th></tr></thead><tbody>
<tr><td><strong>Four-legged (quadruped)</strong></td><td>Repeated rounds with stairs, curbs, grating and hoses</td><td>See the top of a pipe rack, open a closed door without added equipment, enter a classified area uncertified</td></tr>
<tr><td><strong>Wheeled or tracked</strong></td><td>Repeated rounds on flat, continuous floor; simpler than legs, so consider it first</td><td>Wheels stop at stairs and high curbs; tracks cope with more</td></tr>
<tr><td><strong>Outdoor drone</strong></td><td>Pipe racks, tank roofs, stacks and other work at height</td><td>Fly in any weather, stay up for a full round, find corrosion hidden under insulation</td></tr>
<tr><td><strong>Caged indoor drone</strong></td><td>A visual look at the inside of tanks, vessels and boilers</td><td>Clean the surface first, or see through scale and sludge; pictures alone give no thickness</td></tr>
<tr><td><strong>Crawler</strong></td><td>Wall and floor thickness on steel tanks, and video inside pipes</td><td>Do a round; magnetic types need clean steel, and the pipe usually has to be drained and open</td></tr>
</tbody></table></div>
<p>If your floor is flat and you want three gauges and a bearing temperature, ask a simpler question first: would fixed sensors do it? A transmitter reads all day and never needs charging. A mobile robot earns its place when there are many points, spread out, or when the point is hard for a person to reach.</p>

<h2>The strongest case is an entry that never happens</h2>
<p>Dow has published the clearest record we found. Its own engineers wrote in 2019 that drones and robots, first piloted in 2016, had avoided more than 1,000 confined-space entries and more than 2,200 inspections at height.{P.cite("p6_dow")} {P.ev("production", "user")} The badge says how far along a deployment is and who says so; {P.link(7)} explains it. Notice what Dow counted: people kept out. The summary makes no claim about finding more defects.</p>
<p>The same paper is frank about new hazards. A drone can hit equipment, shed material that contaminates the vessel, or lose power inside and need to be fetched. It can also ignite vapour.{P.cite("p6_dow")} The section on classified areas below deals with ignition, which comes first. Plan the recovery before the flight as well. If your only recovery plan is to send somebody in, you have not removed the entry.</p>
<p>Limits show up in other field reports too. At the French nuclear site of Marcoule, a team logged about 100 indoor flights, and 45 of them covered 2,500 square metres of cladding in six half-days. Battery life was 10 minutes, stirred-up dust could end a mission, and the radio link failed behind thick shielding.{P.cite("p6_cea")} {P.ev("pilot", "user")} Steel tanks deserve the same questions about dust and signal.</p>
<h3>What British Columbia asks of you</h3>
<p>Part 9 of the provincial Occupational Health and Safety Regulation, enforced by WorkSafeBC, tells employers to identify every confined space and decide whether anyone will have to enter it, including in an emergency. If nobody needs to, access must be blocked or signed and workers told to stay out.{P.cite("p6_part9")}</p>
<p>If somebody does enter, the duties grow quickly: a written program, a hazard assessment and procedures prepared by a qualified person, atmosphere testing, standby workers and rescue arrangements.{P.cite("p6_part9")} We found nothing in Part 9 about robots as a substitute. A robot can remove the need for a person to go in. It does not remove the work of isolating, cleaning, opening and testing the tank, or the hazards at the opening. Have your qualified person write the robot into the procedure.</p>

<h2>Classified areas decide the shortlist</h2>
<p>Robots carry batteries, motors and hot electronics, and any of these can ignite vapour. So find your area classification drawing before you look at a brochure.</p>
<p>Section 18 of the Canadian Electrical Code sorts gas areas into Zones 0, 1 and 2, by how often and how long an explosive mixture is present. Zone 0 is the most severe. Dust has its own Zones 20, 21 and 22. Equipment must be certified and marked for the atmosphere it will meet, and the classification itself must be done by qualified people. Older plants may still carry Class and Division labels, and the Code provides for additions to those installations.{P.cite("p6_cec")}</p>
<p><strong>The inside of a tank that held flammable liquid belongs in this check too.</strong> Unless the drone or crawler is certified for that atmosphere, do not send it in until a qualified person has tested the tank and confirmed in writing that it is free of flammable vapour, and will stay so during the job.</p>
<p>We found few robots that claim to pass this gate. One four-legged model built to the European ATEX and international IECEx standards began customer deliveries only in 2026.{P.cite("p6_exdog")} Our sources do not say that either mark settles the matter in Canada, so do not assume it. Ask the supplier for the certificate with its zone, gas group and temperature class, then have your electrical inspector confirm in writing that it is acceptable at your site.</p>
<p>The practical answer for the example plant is to draw the first route entirely outside the classified area. A robot reading gas at the boundary is a useful extra. It never replaces a fixed gas detector or a person's portable monitor.</p>

<h2>Drone rules: the roof makes the difference</h2>
<p>We checked Transport Canada's pages in December 2026. Part IX of the Canadian Aviation Regulations, which covers drones, does not apply to indoor or underground flight.{P.cite("p6_tcwhere")} We read a flight inside a closed tank as indoor. Ask Transport Canada if the vessel has no roof. Workplace safety law applies either way.</p>
<p>Outdoors, over the pipe rack, the aviation rules apply even on your own land. A drone of 250 grams or more must be registered and marked, and its pilot needs a certificate. For a corporation, flying an unregistered or unmarked drone can bring a penalty of up to $25,000.{P.cite("p6_tcsafe")}</p>
<p>The basic certificate is not enough in controlled airspace, or within 3 nautical miles of a certified airport. In controlled airspace the pilot needs at least the advanced certificate, a drone with the right safety declaration, and authorization from the air navigation service.{P.cite("p6_tcwhere")} Check the airspace at your address before you book anyone, especially near an airport. Since November 4, 2025, advanced pilots may also fly small drones out of sight close to a structure, within set distances and more than 30 metres from people who are not involved.{P.cite("p6_tc2025")} For one or two flights a year, hire a certified operator and ask to see the paperwork.</p>

<h2>Why an average robot can beat a good round</h2>
<p>Suppose a fault takes two weeks to go from first sign to failure, and one round has a chance <em>p</em> of catching it. If rounds are independent, the chance that you have caught it after <em>n</em> rounds is 1 − (1 − <em>p</em>)<sup><em>n</em></sup>. The companion paper, {P.journal("j2")}, derives and plots this.</p>
{P.cap(2, "Chance of catching a two-week fault, by how often you look.")}
<div class="tbl"><table><thead><tr><th>Chance per round</th><th>Weekly ({WEEKLY} rounds)</th><th>Daily ({DAILY} rounds)</th><th>Every shift ({SHIFT} rounds)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>At 15% per round, going from weekly to daily lifts the odds from {pc(seen(.15, WEEKLY))} to {pc(seen(.15, DAILY))}. The top row matters just as much. If the sensor cannot see the fault, no number of rounds will help. Real rounds are not fully independent either, since a robot that looks from a bad angle repeats the same mistake daily. Treat the table as a best case.</p>
<p>Frequency also multiplies false alarms. With {READS} readings a round and {pc(FALSE)} of them wrong, daily rounds produce about {false_n:.0f} false alarms in two weeks. People will soon stop looking.</p>

<h2>A finding is only a message</h2>
<p>The robot that finds a leak cannot isolate the line. Decide who gets the message before the first round.</p>
{P.fig(flow(), 2, "What happens to a reading. Orange boxes are work for a person.")}
<p>Set a limit for every point, using the equipment maker's figures and your own history. Trend each reading as well, because a bearing that climbs three degrees a week deserves attention before it reaches the limit. Send alerts into the maintenance system you already use, with the photo, the tag number and the normal value attached. Then name one person who reviews findings each day. If nobody has time for that, wait on the robot.</p>
<p>Critical alarms and shutdowns stay with the fixed instruments and safety system that already do the job.</p>
<h3>What a large operator reports</h3>
<p>Imperial Oil uses four-legged robots for routine inspections at Cold Lake, Alberta. In May 2025 a senior executive estimated that one robot could do almost 70% of some operator rounds, with two on site and two more on order.{P.cite("p6_imp")} {P.ev("pilot", "user")} We mark it as a pilot because the published figure is an estimate of what the robot can do. We found no count of rounds completed or faults found.</p>

<h2>Which job goes first</h2>
{P.cap(3, "The example plant's jobs, in the order we would hand them over.")}
<div class="tbl"><table><thead><tr><th>Order</th><th>Job</th><th>Start with</th><th>Why here</th></tr></thead><tbody>
<tr><td>1</td><td>Look inside Tank 1</td><td>Hired caged drone, then a crawler if thickness is needed</td><td>Can remove an entry; tank tested free of vapour first; nothing to buy or maintain</td></tr>
<tr><td>2</td><td>Look at the pipe rack</td><td>Hired outdoor drone</td><td>Removes work at height; check airspace first</td></tr>
<tr><td>3</td><td>Pumps and exchanger, daily</td><td>Fixed sensors, or a trial with a ground robot</td><td>Gains come from frequency; needs an owner for the data</td></tr>
<tr><td>4</td><td>Classified area</td><td>Fixed detectors and people, for now</td><td>Few certified robots; approval comes first</td></tr>
</tbody></table></div>
<p>A small plant with few points and no entries may stop after job 2, and that is a sound result. {P.link(9)} covers what these options cost, and {P.link(8)} covers safety and cybersecurity checks before a robot shares a walkway with your crew.</p>

<h2>What to do this month</h2>
<ol>
<li>List every confined-space entry and every inspection at height from the past two years. Mark the ones where somebody went only to look.</li>
<li>Take the next one on the calendar and ask two drone service firms for a proposal. Ask how they retrieve a drone that dies inside.</li>
<li>Pull out the area classification drawing and sketch a ground route that stays outside every zone.</li>
<li>Walk one round with an operator. Write down each check, its normal range and what the operator does when it is wrong.</li>
<li>Name the person who would receive a robot's findings, and agree how fast they must respond.</li>
</ol>
{P.takeaway("Start where a robot keeps a person out of a tank or off a height, and hire that service before you buy a machine. Move on to daily rounds only when you have a route outside the classified area, limits for each reading and a named person to act on what the robot finds.")}
{P.series_list(6)}
@@SOURCES@@
{P.NOTE}{P.js3d("phys6")}"""
