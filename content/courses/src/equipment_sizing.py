"""Source for content/courses/equipment-sizing.json (run: python3 content/courses/src/equipment_sizing.py).

Equipment Sizing for Process Engineers. Level: Intermediate. V5.170 (Dec 2026).
Case company (fictional): Fraser Coatings, Vancouver. All worked numbers were recomputed in Python.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

S_DOE = '<li>U.S. Department of Energy (2006), <a href="https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf" rel="noopener">Improving Pumping System Performance: A Sourcebook for Industry</a>, 2nd edition</li>'
S_BC = '<li>Province of British Columbia, <a href="https://free.bcpublications.ca/civix/document/id/complete/statreg/104_2004" rel="noopener">Power Engineers, Boiler, Pressure Vessel and Refrigeration Safety Regulation</a>, B.C. Reg. 104/2004</li>'
S_SJ = '<li>Swamee, P. K. and Jain, A. K. (1976), <a href="https://trid.trb.org/view/46429" rel="noopener">Explicit equations for pipe-flow problems</a>, <em>Journal of the Hydraulics Division</em>, ASCE, 102(5), 657-664</li>'
S_HI = '<li>Hydraulic Institute (2025), <a href="https://www.pumps.org/2025/03/18/understanding-the-2024-updates-to-ansi-hi-9-6-1-rotodynamic-pumps-guideline-for-npsh-margin/" rel="noopener">Understanding the 2024 updates to ANSI/HI 9.6.1</a></li>'
S_IEC = '<li>IEC, <a href="https://webstore.iec.ch/en/publication/2461" rel="noopener">IEC 60534-2-1:2011, Industrial-process control valves, Part 2-1: Sizing equations for fluid flow under installed conditions</a></li>'
S_EMR = '<li>Emerson, <a href="https://d1-auth.emerson.com/documents/automation/control-valve-handbook-en-3661206.pdf" rel="noopener">Control Valve Handbook</a> (Fisher Controls International)</li>'
S_SUB = '<li>Subramanian, R. S., Clarkson University, <a href="https://lin-web.clarkson.edu/projects/subramanian/ch330/notes/Shell%20and%20Tube%20Heat%20Exchangers.pdf" rel="noopener">Shell-and-Tube Heat Exchangers</a> (course notes)</li>'
S_CSB = '<li>U.S. Chemical Safety Board, <a href="https://www.csb.gov/t2-laboratories-inc-reactive-chemical-explosion/" rel="noopener">T2 Laboratories Inc. Reactive Chemical Explosion</a> (final report approved September 2009)</li>'
S_DIC = '<li>Dickey, D. S. (2009), <a href="https://www.chemicalprocessing.com/processing-equipment/fluid-handling/article/11373993/chemicals-minimize-blending-time-chemical-processing" rel="noopener">Minimize blending time</a>, <em>Chemical Processing</em></li>'
S_FLU = '<li>Bell, C., <a href="https://fluids.readthedocs.io/_modules/fluids/mixing.html" rel="noopener">fluids: mixing module</a> (open-source code that documents the blend time equation and its regime limit, citing Paul, Atiemo-Obeng and Kresta (2004), <em>Handbook of Industrial Mixing</em>, Wiley)</li>'


def src(*items):
    return '<h3>Sources</h3><ul class="sources">' + "".join(items) + "</ul>"


M1 = [
step("The sizing basis: cases, properties and margins", 8, r"""
<p><strong>Equipment sizing</strong> turns a process requirement ("fill the reactor in 30 minutes") into a number a vendor can quote (a pump for 13.2 m³/h at 27.2 m). The arithmetic is short. Most sizing errors come from the inputs, so this lesson fixes the inputs first.</p>
<h3>The example used in this course</h3>
<p><strong>Fraser Coatings</strong> is a fictional Vancouver maker of water-based coatings. It is adding a batch line: feed tank T-201, transfer pump P-201, a 2-inch line with control valve FV-201, preheater E-201 and jacketed, agitated reactor R-201. Each batch needs 6.0 m³ of a water-based resin solution, three batches a day.</p>
<h3>Three kinds of input</h3>
<ul><li><strong>Design cases:</strong> the operating states the equipment must handle. Normal flow is 12.0 m³/h. At the end of a charge the flow drops to 5.0 m³/h to hit the target weight. The feed can be at 15 °C in winter and 35 °C in summer.</li>
<li><strong>Properties:</strong> at the temperature of each case. Here the density is 1,040 kg/m³, the viscosity 4 mPa·s at 15 °C (its thickest), the heat capacity 3.7 kJ/kg·K and the vapour pressure 5.6 kPa at 35 °C.</li>
<li><strong>Margins:</strong> extra capacity for what you do not know. Fraser uses 10% on flow, giving a <strong>rated flow</strong> of 13.2 m³/h.</li></ul>
<p>There is no single worst case. The warmest day is worst for the pump suction. The coldest is worst for the preheater. Name the <strong>governing case</strong> for each item.</p>
<h3>Where margins stack up</h3>
<p>Suppose the process, project and mechanical engineers each add 10% to the flow without telling each other:</p>
\[ 12.0 \times 1.10 \times 1.10 \times 1.10 = 16.0\ \text{m}^3/\text{h} \]
<p>That is 33% above normal. In turbulent flow, pipe friction rises with roughly the square of flow, so the friction estimate grows by about 77%. The U.S. Department of Energy's pumping sourcebook warns that this habit raises energy, noise and maintenance costs. Apply each margin once, write it in the design basis and show it on the datasheet. The article <a href="../post/the-design-basis-ten-decisions-to-fix-before-engineering-starts">The design basis: ten decisions</a> covers the wider document.</p>
<h3>What preliminary means</h3>
<p>All results in this course are <strong>preliminary sizing only</strong>. Final sizing needs vendor data, the applicable codes and a qualified engineer.</p>
""" + src(S_DOE),
 ["Most sizing errors come from the inputs: cases, properties and margins.",
  "Each item has its own governing case; there is no single worst case.",
  "Apply each margin once and record it in the design basis."],
 "Pick one pump or exchanger you know. Write its normal, minimum and rated flow, and the governing case for its size. Note who set each margin.",
 "Which feed temperature should Fraser use to check the suction of P-201?",
 ["The warmest, 35 °C", "The coldest, 15 °C, because the liquid is thickest", "The yearly average, about 25 °C", "The preheater outlet temperature, 55 °C"], 0,
 "Vapour pressure is highest when the liquid is warmest, so the suction margin is smallest. The preheater is downstream of the pump."),

step("Tanks: holdup and levels", 8, r"""
<p>A tank buys time. Its size depends on how much time you need and what must fit inside it, so start with those questions and not with a diameter.</p>
<h3>Holdup</h3>
<p><strong>Holdup</strong> is the liquid volume kept in a tank to cover a gap between supply and use. Fraser uses 6.0 m³ a batch and three batches a day, or 18 m³ a day. Management wants a full tank to last a day and a half:</p>
\[ V_{\text{working}} = q\,t = 18\ \text{m}^3/\text{d} \times 1.5\ \text{d} = 27\ \text{m}^3 \]
<p>Here \(q\) is the average use and \(t\) the holdup time. Not all of a tank is usable. If about 80% is, the total volume is \(27/0.8 = 33.8\) m³. With a diameter of 3.0 m (area 7.07 m²), the shell would be 4.8 m high, say 5.0 m.</p>
<h3>Levels need time too</h3>
<p>Each alarm must leave the operator time to act before the trip. Fraser's rule is at least 10 minutes. Between two levels the time is:</p>
\[ t = \frac{A\,\Delta h}{Q} \]
<p>with \(A\) the tank area (m²), \(\Delta h\) the gap (m) and \(Q\) the fastest flow in or out (m³/h), which gives \(t\) in hours. A tanker unloads at 20 m³/h, so a 0.5 m gap gives \(7.07 \times 0.5 / 20 = 0.177\) h, or 10.6 minutes.</p>
<table><thead><tr><th>Level</th><th>Height, m</th><th>Job</th></tr></thead><tbody>
<tr><td>High-high</td><td>5.10</td><td>Trip, on its own separate instrument: stop unloading</td></tr>
<tr><td>High</td><td>4.60</td><td>Alarm: top of the working range</td></tr>
<tr><td>Low</td><td>0.75</td><td>Alarm: bottom of the working range</td></tr>
<tr><td>Low-low</td><td>0.40</td><td>Trip: stop P-201</td></tr></tbody></table>
<p>The working range holds \(7.07 \times (4.60 - 0.75) = 27.2\) m³, enough. But these levels need a 5.5 m shell, not 5.0 m. The response time, not the 80% rule, sets the height.</p>
<h3>Check the delivery</h3>
<p>A 20 m³ delivery raises the level by 2.83 m, so it fits only when the level is at or below 1.77 m, and lower in practice so that a normal delivery does not set off the high alarm. That leaves only 7.2 m³ above the low alarm. If the tanker is then late, Fraser has about 10 hours, not a day and a half. More cover needs smaller loads or a bigger tank. Settle this before you order the tank.</p>
<h3>What this does not cover</h3>
<p>Wall thickness, venting, secondary containment and seismic design follow the applicable codes. The article <a href="../post/sizing-a-tank-holdup-levels-and-wall-thickness">Sizing a tank</a> works through a second example with wall thickness.</p>
""",
 ["Size a tank from the time and deliveries it must cover.",
  "Set alarm gaps from operator response time at the fastest flow.",
  "Check that a full delivery fits when you reorder."],
 "For a tank at your site, calculate the minutes between the high alarm and the high-high trip at the fastest filling rate. Is that enough time to act?",
 "A tank has an area of 5.0 m² and fills at 30 m³/h. The alarm is 0.6 m below the trip. How long does the operator have?",
 ["6 minutes", "3 minutes", "10 minutes", "36 minutes"], 0,
 "5.0 × 0.6 = 3.0 m³. At 30 m³/h that takes 0.1 h, or 6 minutes."),

step("Lines: velocity and pressure drop", 9, r"""
<p>Pipe comes in fixed sizes, so line sizing is a trial: pick a size, calculate the velocity and the pressure drop, and keep the smallest size that meets your limits.</p>
<h3>Velocity and flow regime</h3>
\[ v = \frac{4Q}{\pi D^2} \qquad Re = \frac{\rho\,v\,D}{\mu} \]
<p>\(v\) is velocity (m/s), \(Q\) flow (m³/s), \(D\) the <em>inside</em> diameter (m), \(\rho\) density (kg/m³) and \(\mu\) viscosity (Pa·s). The <strong>Reynolds number</strong> \(Re\) has no unit. Below about 2,100 the flow is laminar (smooth layers). Above about 4,000 it is turbulent.</p>
<h3>Pressure drop</h3>
<p>The <strong>Darcy-Weisbach</strong> equation gives the friction loss:</p>
\[ \Delta P = f\,\frac{L}{D}\,\frac{\rho v^2}{2} \]
<p>\(\Delta P\) is in Pa, \(L\) is the pipe length plus an <strong>equivalent length</strong> for fittings (m), and \(f\) is the Darcy friction factor. For turbulent flow, Swamee and Jain gave an explicit equation:</p>
\[ f = \frac{0.25}{\left[\log_{10}\!\left(\dfrac{\varepsilon}{3.7D} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2} \]
<p>\(\varepsilon\) is wall roughness, taken here as 0.045 mm. The usual range is \(Re\) from 5,000 to 10⁸ and \(\varepsilon/D\) from 10⁻⁶ to 10⁻². Do not use it for laminar flow, where \(f = 64/Re\), or for thick non-Newtonian paint.</p>
<h3>Fraser's discharge line at 13.2 m³/h</h3>
<table><thead><tr><th>Schedule 40</th><th>Bore, mm</th><th>v, m/s</th><th>Re</th><th>kPa per 100 m</th></tr></thead><tbody>
<tr><td>1½ in.</td><td>40.9</td><td>2.79</td><td>29,700</td><td>262</td></tr>
<tr><td>2 in.</td><td>52.5</td><td>1.69</td><td>23,100</td><td>77</td></tr>
<tr><td>2½ in.</td><td>62.7</td><td>1.19</td><td>19,400</td><td>32</td></tr>
<tr><td>3 in.</td><td>77.9</td><td>0.77</td><td>15,600</td><td>11</td></tr></tbody></table>
<p>Common starting limits for a thin liquid are about 1.5 to 3 m/s on pump discharge and about 0.5 to 1.5 m/s on suction, with a gentler pressure drop on suction. Your company's limits take priority. The 2-inch line fits: over 45 m of equivalent length it loses 35 kPa. The suction line is 3-inch, and its 8 m loses about 1 kPa.</p>
<p>One size smaller costs 3.4 times the pressure drop. In turbulent flow the loss varies with roughly the fifth power of diameter, so check the bore, not the nominal size. The article <a href="../post/sizing-a-line-velocity-pressure-drop-and-pipe-schedule">Sizing a line</a> adds fittings and pipe schedule.</p>
""" + src(S_SJ),
 ["Use the inside diameter, not the nominal size.",
  "Check velocity, Reynolds number and pressure drop for each size.",
  "One size too small multiplies the pressure drop several times."],
 "Take a line you know. Look up its real bore, then calculate velocity and Reynolds number at the highest flow. Is the flow turbulent?",
 "In fully turbulent flow, the bore is cut in half at the same flow. Roughly how much does the friction loss per metre rise?",
 ["About 32 times", "About 2 times", "About 4 times", "About 8 times"], 0,
 "The loss varies with roughly 1/D⁵, and 2⁵ = 32."),

step("Reading and writing a process datasheet", 7, r"""
<p>A <strong>process datasheet</strong> is the page that tells a vendor what the equipment must do. It is also the record of your sizing. If a number is not on the datasheet, assume the vendor will guess it.</p>
<h3>Who fills in what</h3>
<table><thead><tr><th>Part</th><th>Filled in by</th><th>P-201 example</th></tr></thead><tbody>
<tr><td>Service and fluid</td><td>Process engineer</td><td>Water-based resin solution, 1,040 kg/m³, 4 mPa·s at 15 °C, feed at 15 to 35 °C</td></tr>
<tr><td>Operating cases</td><td>Process engineer</td><td>Minimum 5.0, normal 12.0, rated 13.2 m³/h</td></tr>
<tr><td>Performance needed</td><td>Process engineer</td><td>Head at rated flow, suction margin available</td></tr>
<tr><td>Design conditions</td><td>Process and mechanical</td><td>Design pressure 500 kPa gauge, design temperature 65 °C</td></tr>
<tr><td>Materials and seals</td><td>Mechanical, with vendor</td><td>316L stainless wetted parts, mechanical seal</td></tr>
<tr><td>Performance offered</td><td>Vendor</td><td>Curve, efficiency, suction margin required, motor</td></tr></tbody></table>
<h3>Operating, rated and design are different words</h3>
<ul><li><strong>Operating (normal):</strong> what the plant runs at most days.</li>
<li><strong>Rated:</strong> the point the vendor guarantees, normal plus the agreed margin.</li>
<li><strong>Design:</strong> the pressure and temperature limits that the mechanical design is based on. They must cover upsets, such as a pump running against a closed valve.</li></ul>
<h3>Five habits of a good datasheet</h3>
<ol><li>Give units for every number, and say whether pressure is gauge or absolute.</li>
<li>State the temperature that goes with each property.</li>
<li>List the cases in columns, so the governing case is visible.</li>
<li>Show the margin: "13.2 m³/h rated (normal 12.0 + 10%)".</li>
<li>Mark open items as "hold" and give the sheet a revision number and a date.</li></ol>
<h3>Say what the fluid is really like</h3>
<p>Fraser's feed is thin and not damaged by a pump impeller. Many coatings are different. Finished paint is often <strong>shear-thinning</strong> (its viscosity falls as it is stirred or pumped faster), and some latex can form lumps under high shear. For those fluids a centrifugal pump and the equations in this course may be the wrong tools. Tell the vendor and ask for a test.</p>
<p>The free course <a href="../challenge-page/feed-and-process-design">FEED and Process Design Fundamentals</a> shows where datasheets fit in a project.</p>
""",
 ["The datasheet tells the vendor the duty and records your basis.",
  "Operating, rated and design values are three different things.",
  "Show units, temperatures, cases, margins and holds."],
 "Find a datasheet at work or online. Mark each number as process input, vendor output or missing. Which missing item could change the size?",
 "What does the rated flow on a pump datasheet mean?",
 ["Normal flow plus the agreed margin, guaranteed by the vendor", "The highest flow the pump can reach with its discharge valve fully open", "The average flow over a normal production day, including stops", "The flow at which the pump piping reaches its design pressure"], 0,
 "Rated is the guaranteed point: normal flow plus the margin fixed in the design basis."),
]

M2 = [
step("System head and the system curve", 8, r"""
<p>A pump does not decide its own flow. The piping system asks for a certain pressure at each flow, and the pump runs where its own curve meets that demand.</p>
<h3>Add up what the pump must provide</h3>
<p>Work out the pressure needed at the pump discharge at rated flow, 13.2 m³/h:</p>
<table><thead><tr><th>Discharge side</th><th>kPa</th><th>Changes with flow?</th></tr></thead><tbody>
<tr><td>Reactor R-201 pressure (nitrogen blanket)</td><td>30</td><td>No</td></tr>
<tr><td>Lift to the reactor nozzle, 9.0 m</td><td>92</td><td>No</td></tr>
<tr><td>Pipe friction, 2-inch line</td><td>35</td><td>Yes</td></tr>
<tr><td>Strainer and flow meter allowance</td><td>20</td><td>Yes</td></tr>
<tr><td>Preheater E-201 allowance</td><td>40</td><td>Yes</td></tr>
<tr><td>Control valve FV-201</td><td>70</td><td>Set by the valve</td></tr>
<tr><td><strong>Required discharge pressure</strong></td><td><strong>287</strong></td><td></td></tr></tbody></table>
<p>On the suction side, the tank is open to the air. At the low-low level the liquid surface is 1.0 m above the pump centreline (0.6 m of support plus 0.4 m of liquid). That gives 10.2 kPa, less 1.0 kPa of suction friction: 9.2 kPa gauge. The pump must add \(287 - 9.2 = 278\) kPa.</p>
<h3>Convert to head</h3>
\[ H = \frac{\Delta P}{\rho\,g} = \frac{277{,}800}{1{,}040 \times 9.81} = 27.2\ \text{m} \]
<p>\(H\) is the <strong>head</strong> (m), \(\Delta P\) the added pressure (Pa) and \(g\) = 9.81 m/s². Vendors use head because a centrifugal pump gives nearly the same head for any thin liquid, while its pressure rise depends on density.</p>
<h3>Draw the system curve</h3>
<p>Split the total into a fixed part and a part that grows with the square of flow. The fixed part is \(30 + 92 - 10 = 112\) kPa, or 11.0 m. The rest, 166 kPa, is friction and valve drop at rated flow. With the valve held at its rated opening:</p>
\[ H_{\text{sys}} = 11.0 + 16.3\left(\frac{Q}{13.2}\right)^2 \]
<p>with \(Q\) in m³/h. At half flow the system needs only \(11.0 + 4.1 = 15.1\) m. Closing the control valve makes the curve steeper, so the pump moves back to a lower flow. Opening it does the reverse.</p>
<p>Do this sum for each case, not only the rated one. The article <a href="../post/sizing-a-pump-head-npsh-and-power">Sizing a pump</a> plots both curves for a different service.</p>
""",
 ["The pump runs where its curve crosses the system curve.",
  "Separate fixed pressure and lift from losses that grow with flow.",
  "Convert pressure to head with the liquid's own density."],
 "Sketch a pumped line you know. List each item the pump must overcome and mark it fixed or flow-dependent. Which group is larger?",
 "What happens when an operator partly closes the discharge control valve?",
 ["The system curve gets steeper and the flow drops", "The pump curve drops, so the head falls at every flow", "The fixed lift increases and the flow stays the same", "The system curve gets flatter and the flow rises"], 0,
 "Closing the valve adds resistance. The pump curve does not change, so the crossing point moves to a lower flow."),

step("NPSH: protecting the suction", 8, r"""
<p>If the pressure at the pump inlet falls below the liquid's vapour pressure, the liquid starts to boil, even when it is cold. Bubbles form and then collapse inside the impeller. This is <strong>cavitation</strong>. It sounds like gravel, cuts the head and damages metal.</p>
<h3>Two numbers to compare</h3>
<ul><li><strong>NPSH available (NPSHa):</strong> net positive suction head available, the margin above boiling that your system provides. You calculate it.</li>
<li><strong>NPSH required (NPSHr):</strong> what the pump needs. The vendor measures it. It is often reported as <strong>NPSH3</strong>, the point where head has already dropped by 3%, so running right at it is not safe.</li></ul>
<h3>Calculate it for P-201</h3>
\[ \text{NPSHa} = \frac{P_{\text{surf}} - P_{\text{vap}} - \Delta P_{\text{suct}}}{\rho\,g} + z_s \]
<p>\(P_{\text{surf}}\) is the absolute pressure on the liquid surface (Pa), \(P_{\text{vap}}\) the absolute vapour pressure (Pa), \(\Delta P_{\text{suct}}\) the suction friction (Pa) and \(z_s\) the height of the liquid surface above the pump centreline (m).</p>
<p>Use the worst case: tank at low-low level (1.0 m), feed at 35 °C (5.6 kPa) and rated flow (1.0 kPa of friction):</p>
\[ \text{NPSHa} = \frac{101{,}300 - 5{,}600 - 1{,}000}{1{,}040 \times 9.81} + 1.0 = 10.3\ \text{m} \]
<p>A small pump of this type may need 2 to 3 m, so the margin is comfortable.</p>
<h3>What would change the answer</h3>
<table><thead><tr><th>Change</th><th>NPSHa, m</th></tr></thead><tbody>
<tr><td>Base case, 35 °C</td><td>10.3</td></tr>
<tr><td>Liquid at 60 °C (19.9 kPa, as for water)</td><td>8.9</td></tr>
<tr><td>Liquid at 80 °C (47.4 kPa, as for water)</td><td>6.2</td></tr></tbody></table>
<p>Density is held constant in this table, which is a small error. Site elevation also matters: air pressure in Calgary is roughly 12 kPa lower than in Vancouver, which takes about 1.2 m off the result. A blocked suction strainer takes more.</p>
<h3>How much margin is enough?</h3>
<p>There is no single number. The guideline ANSI/HI 9.6.1 (2024 edition) defines the margin as NPSHa minus the NPSHr that the vendor supplies, and lists what to consider when you choose it. Ask the vendor for NPSHr at rated <em>and</em> maximum flow, because it rises with flow while NPSHa falls. The article <a href="../post/sizing-a-pump-head-npsh-and-power">Sizing a pump</a> shows the same check on another liquid.</p>
""" + src(S_HI),
 ["NPSHa comes from your system; NPSHr comes from the vendor.",
  "Check the warmest liquid, the lowest level and the highest flow.",
  "NPSH3 already includes a 3% head loss, so keep a margin above it."],
 "Calculate NPSHa for a pump at your site using the lowest level and the warmest liquid. Then find NPSHr on its curve at the highest flow.",
 "Which change increases NPSHa?",
 ["Raising the feed tank", "Heating the liquid before it reaches the pump", "Fitting a longer and narrower suction pipe", "Raising the pump speed to move more liquid"], 0,
 "A higher tank adds static height. Heating raises the vapour pressure, and the other two add friction."),

step("Pump power and the motor", 7, r"""
<p>With flow and head fixed, power is one equation, one efficiency and one careful choice of motor.</p>
<h3>Hydraulic and shaft power</h3>
\[ P_{\text{hyd}} = \rho\,g\,Q\,H = Q\,\Delta P \qquad P_{\text{shaft}} = \frac{P_{\text{hyd}}}{\eta} \]
<p>\(P_{\text{hyd}}\) is the <strong>hydraulic power</strong> given to the liquid (W), \(Q\) the flow (m³/s), \(\Delta P\) the pressure added (Pa) and \(\eta\) the pump efficiency as a fraction. <strong>Shaft power</strong> is what the motor must deliver.</p>
<p>For P-201, \(13.2 / 3{,}600 = 0.003667\) m³/s, so:</p>
\[ P_{\text{hyd}} = 0.003667 \times 277{,}800 = 1{,}019\ \text{W} \approx 1.02\ \text{kW} \]
<p>Small centrifugal pumps are not very efficient. Until the vendor replies, Fraser assumes 50%:</p>
\[ P_{\text{shaft}} = \frac{1.02}{0.50} = 2.04\ \text{kW} \]
<h3>Choose the motor</h3>
<p>A motor must cover more than the rated point. If the control valve opens fully, flow and power usually rise. Fraser allows 25%, so the motor must give at least \(2.04 \times 1.25 = 2.55\) kW, or 3.4 hp. North American motors come in fixed sizes, such as 2, 3, 5 and 7.5 hp. A 3 hp motor (2.2 kW) is too small, so the choice is <strong>5 hp (3.7 kW)</strong>.</p>
<p>This is a separate margin for a separate reason, and it is written on the datasheet. When the vendor's curve arrives, replace the 25% with the real power at the end of the curve. Some companies size every motor for that point.</p>
<h3>Check shutoff pressure</h3>
<p>If a valve closes while the pump runs, the pump climbs to its <strong>shutoff head</strong>, the head at zero flow. Add the highest suction pressure, and compare the total with the design pressure of everything downstream. You will use this check in Module 4.</p>
<h3>Check your result with the calculator</h3>
<p>The lab after the next lesson, on control valves, uses the same inputs: 287 kPa discharge, 1.0 m level, 1.0 kPa suction friction, 5.6 kPa vapour pressure, 50% efficiency and 25% motor allowance. Try 40% efficiency and see which results move. For a second worked case, see <a href="../post/sizing-a-pump-head-npsh-and-power">Sizing a pump</a>.</p>
""" + src(S_DOE),
 ["Hydraulic power is flow times pressure rise.",
  "Divide by efficiency, then allow for the end of the curve.",
  "Choose the next standard motor and check shutoff pressure."],
 "Find the nameplate power of one pump motor. Calculate the hydraulic power at its normal flow and head. What share of the motor power is useful work?",
 "A pump moves 0.010 m³/s against 300 kPa at 60% efficiency. What is the shaft power?",
 ["5.0 kW", "3.0 kW", "1.8 kW", "50 kW"], 0,
 "0.010 × 300,000 = 3,000 W hydraulic. Divided by 0.60, that is 5.0 kW at the shaft."),

step("Sizing the control valve", 9, r"""
<p>A <strong>control valve</strong> sets the flow by wasting pressure on purpose. It needs enough pressure drop to work with, and it must behave well at every flow, not only the largest.</p>
<h3>The flow coefficient</h3>
<p><strong>Cv</strong> is the water flow in US gallons per minute at a drop of 1 psi. <strong>Kv</strong> is the metric version, in m³/h at 1 bar, and \(K_v = 0.865\,C_v\). For a thin liquid in turbulent flow, without choking:</p>
\[ C_v = \frac{Q}{0.865\sqrt{\Delta P/SG}} \]
<p>\(Q\) is in m³/h, \(\Delta P\) is the valve's pressure drop in bar and \(SG\) is specific gravity, here 1.04. The full method is in IEC 60534-2-1, which covers Newtonian fluids. It is not meant for slurries or paint-like liquids. At rated flow:</p>
\[ C_v = \frac{13.2}{0.865\sqrt{0.70/1.04}} = 18.6 \]
<h3>Check all three cases</h3>
<p>At lower flow the pump delivers more and the pipes need less, so the valve must absorb more. With an assumed pump curve \(H = 33 - 0.0331\,Q^2\):</p>
<table><thead><tr><th>Case</th><th>Q, m³/h</th><th>Valve ΔP, kPa</th><th>Cv</th><th>Travel</th></tr></thead><tbody>
<tr><td>Minimum</td><td>5.0</td><td>203</td><td>4.1</td><td>42%</td></tr>
<tr><td>Normal</td><td>12.0</td><td>97</td><td>14.4</td><td>74%</td></tr>
<tr><td>Rated</td><td>13.2</td><td>70</td><td>18.6</td><td>80%</td></tr></tbody></table>
<p>Travel is for an assumed valve with a rated Cv of 40 and an <strong>equal percentage</strong> trim, where equal steps of travel change Cv by equal percentages: \(C_v = 40 \times 50^{(x-1)}\), with \(x\) the travel fraction. A common aim is to stay between about 20% and 80% open. The rated case is right at the top. Ask the vendor to confirm it.</p>
<h3>Authority</h3>
<p>At rated flow the valve takes 70 of the 166 kPa that change with flow, about 42%. This share is often called <strong>authority</strong>. With this definition, many engineers look for roughly a quarter to a half. Others divide the drop at rated flow, or with the valve wide open, by the drop when it is shut. Those give smaller numbers here, so always state your definition. Too little, and moving the valve hardly changes the flow.</p>
<h3>Cavitation in words</h3>
<p>Liquid speeds up through the valve's narrow gap, so its pressure dips and then partly recovers. If the dip goes below the vapour pressure, bubbles form. If they collapse downstream, that is <strong>cavitation</strong>. If the outlet itself is below the vapour pressure, vapour remains, which is <strong>flashing</strong>. Cool feed well above its vapour pressure is low risk. Hot liquids and large drops are not. See <a href="../post/sizing-a-control-valve-cv-pressure-drop-and-cavitation">Sizing a control valve</a> for the calculation.</p>
""" + src(S_IEC, S_EMR),
 ["Size the valve at minimum, normal and rated flow.",
  "Give the valve a fair share of the changing pressure drop.",
  "Cavitation needs a dip below vapour pressure, then recovery."],
 "Find a control valve that usually sits below 20% or above 90% open. List two possible causes in the pump, the valve or the flow case.",
 "To save energy, a colleague cuts the FV-201 pressure drop from 70 to 10 kPa at rated flow. What is the main problem?",
 ["The valve would have little control over the flow", "The valve would cavitate badly at its rated flow", "The pump would need more head and a larger motor", "The preheater would lose most of its heat duty"], 0,
 "With a tiny share of the changing pressure drop, moving the valve hardly affects flow until it is almost shut."),
]

M3 = [
step("Heat duty and the temperature driving force", 8, r"""
<p>A heat exchanger is sized in three steps: how much heat, how strong the temperature difference, and how easily heat crosses the wall. This lesson covers the first two.</p>
<h3>Duty</h3>
\[ Q_h = \dot m\,c_p\,\Delta T \]
<p>\(Q_h\) is the <strong>duty</strong>, the heat per second (kW). \(\dot m\) is mass flow (kg/s), \(c_p\) heat capacity (kJ/kg·K) and \(\Delta T\) the temperature change (K).</p>
<p>E-201 warms the feed from 15 °C, its winter low, to 55 °C with hot water. At the rated 13.2 m³/h the mass flow is \(13.2 \times 1{,}040 / 3{,}600 = 3.81\) kg/s:</p>
\[ Q_h = 3.813 \times 3.7 \times 40 = 564\ \text{kW} \]
<p>The 10% margin is already in the flow. Do not add another 10% to the duty.</p>
<p>The hot water arrives at 80 °C and leaves at 65 °C. With a heat capacity of 4.19 kJ/kg·K it must flow at \(564 / (4.19 \times 15) = 8.98\) kg/s, about 33 m³/h. Check that the site's hot water system can supply that. Utilities are often forgotten until late.</p>
<h3>The mean temperature difference</h3>
<p>The difference between the two liquids changes along the exchanger, so use the <strong>log mean temperature difference (LMTD)</strong>:</p>
\[ \text{LMTD} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)} \]
<p>\(\Delta T_1\) and \(\Delta T_2\) are the differences at the two ends. In <strong>counter-current</strong> flow, where the liquids run in opposite directions, the ends are \(65 - 15 = 50\) K and \(80 - 55 = 25\) K:</p>
\[ \text{LMTD} = \frac{50 - 25}{\ln(50/25)} = 36.1\ \text{K} \]
<h3>The correction factor</h3>
<p>Many shell-and-tube units have one shell pass and two tube passes, so part of the flow is not counter-current. A factor \(F\), below 1, corrects for this. It comes from charts or equations using two ratios:</p>
\[ R = \frac{80-65}{55-15} = 0.375 \qquad P = \frac{55-15}{80-15} = 0.615 \]
<p>For these values \(F = 0.92\), so the effective difference is 33.0 K. Avoid the steep part of the \(F\) chart, where a small temperature error causes a large loss. If you land there, use more shell passes or true counter-current flow.</p>
<p>The article <a href="../post/sizing-a-heat-exchanger-duty-lmtd-and-area">Sizing a heat exchanger</a> shows a steam heater, where no correction is needed.</p>
""" + src(S_SUB),
 ["Duty is mass flow times heat capacity times temperature change.",
  "LMTD uses the temperature differences at the two ends.",
  "Correct LMTD with F when flow is not fully counter-current."],
 "Take a heater or cooler you know. Calculate its duty from the process side, then from the utility side. How close are they?",
 "A cooler takes hot liquid from 90 to 50 °C with water going from 20 to 40 °C, counter-current. What are the two end differences?",
 ["50 K and 30 K", "70 K and 10 K", "40 K and 20 K", "50 K and 10 K"], 0,
 "Counter-current ends: 90 − 40 = 50 K and 50 − 20 = 30 K. The pair 70 K and 10 K is for parallel flow."),

step("U values, fouling and area", 8, r"""
<p>Duty and LMTD are quite certain. The third number, how easily heat crosses the wall, is not. This is where judgement enters.</p>
<h3>The overall coefficient</h3>
<p>The <strong>overall heat transfer coefficient</strong> \(U\) (W/m²·K) combines every resistance between the two liquids. <strong>Fouling</strong> is the layer of scale or product that builds up on the surface. It adds a resistance \(R_f\) (m²·K/W):</p>
\[ \frac{1}{U} = \frac{1}{U_{\text{clean}}} + R_f \]
<p>For a preliminary size, take \(U_{\text{clean}}\) from published ranges for a similar service or, better, from an exchanger you already run. Fraser assumes 700 W/m²·K for hot water heating a thin resin solution, and a total fouling resistance of 0.0003 m²·K/W:</p>
\[ U = \frac{1}{1/700 + 0.0003} = 579\ \text{W/m}^2\!\cdot\!\text{K} \]
<h3>Area</h3>
\[ A = \frac{Q_h}{U\,F\,\text{LMTD}} = \frac{564{,}400}{579 \times 0.915 \times 36.07} = 29.5\ \text{m}^2 \]
<p>\(Q_h\) must be in W here. Fraser asks for quotes at <strong>about 30 m²</strong>.</p>
<h3>Fouling is a margin</h3>
<p>Without fouling the area would be 24.4 m². The fouling allowance has already added 21%. If someone now adds 10% on duty and 20% on area, the exchanger grows to 39 m² and nobody can say why. An oversized exchanger also runs with slower flow, and slow flow often fouls faster.</p>
<h3>Test the uncertain number</h3>
<table><thead><tr><th>Clean U, W/m²·K</th><th>Area with fouling, m²</th></tr></thead><tbody>
<tr><td>500</td><td>39.3</td></tr><tr><td>700</td><td>29.5</td></tr><tr><td>900</td><td>24.1</td></tr></tbody></table>
<p>The assumed \(U\) moves the area far more than any likely duty error. So the best next step is data, not extra margin: a vendor rating, or a test on a similar unit.</p>
<h3>What the vendor must confirm</h3>
<ul><li>The thermal rating for their own geometry, clean and fouled.</li>
<li>Pressure drop within the 40 kPa allowed on the feed side.</li>
<li>How the surface is cleaned. Resin can form a skin on a hot wall, so ask about the wall temperature too.</li></ul>
<p>Water-based liquids are also often heated in gasketed plate exchangers, which have different \(U\) values and much smaller fouling allowances. Do not carry shell-and-tube numbers across. For a steam-heated example with tube layout, see <a href="../post/sizing-a-heat-exchanger-duty-lmtd-and-area">Sizing a heat exchanger</a>.</p>
""" + src(S_SUB),
 ["U is the most uncertain number in exchanger sizing.",
  "A fouling resistance is a margin; do not add a hidden second one.",
  "Test the area over a range of U, then get vendor data."],
 "For an exchanger you run, calculate the present U from flows and temperatures. Compare it with the datasheet. What does the gap tell you?",
 "Clean U is 1,000 W/m²·K and the fouling resistance is 0.00025 m²·K/W. What is the fouled U?",
 ["800 W/m²·K", "750 W/m²·K", "975 W/m²·K", "1,250 W/m²·K"], 0,
 "1/1,000 + 0.00025 = 0.00125, and 1/0.00125 = 800 W/m²·K."),

step("The reactor jacket and cooling limits", 9, r"""
<p>A <strong>jacket</strong> is a second shell around a vessel that carries a heating or cooling fluid. In a reactor that gives off heat, the jacket often decides how fast you may run. A shortage of cooling is a safety problem, not only a production problem.</p>
<h3>Heat released</h3>
<p>R-201 makes 8.0 m³ (8,320 kg) a batch at 55 °C. Fraser's laboratory measured 110 kJ per kg of batch, released as an ingredient is dosed over 4 hours. If the release is even, the average rate is as below. Use the measured peak if it is higher, and add the agitator power (about 2 kW):</p>
\[ Q_{\text{gen}} = \frac{8{,}320 \times 110}{4 \times 3{,}600} = 63.6\ \text{kW} \]
<h3>Heat the jacket can remove</h3>
<p>The vessel is 2.2 m across, so the liquid is 2.10 m deep. The wetted wall is \(A = \pi \times 2.2 \times 2.10 = 14.5\) m². This treats the vessel as a flat-bottomed cylinder and counts no area for the bottom. If the real vessel has a dished bottom without a jacket, less wall is wetted and the jacket removes less, so repeat the sum with the vendor's drawing. The resistances add up:</p>
\[ \frac{1}{U} = \frac{1}{400} + \frac{0.008}{16} + 0.0005 + \frac{1}{1{,}000} \;\Rightarrow\; U = 222\ \text{W/m}^2\!\cdot\!\text{K} \]
<p>In order: the batch film, 8 mm of stainless steel (16 W/m·K), fouling, and the water film. The batch film is over half of the total, so even a much better jacket raises \(U\) by only about 20%. About 12.4 m³/h of cooling water enters at 25 °C and leaves at 31 °C, so the LMTD is 26.9 K:</p>
\[ Q = U\,A\,\text{LMTD} = 222 \times 14.5 \times 26.9 = 87\ \text{kW} \]
<h3>Look for the case that breaks it</h3>
<table><thead><tr><th>Case, same water flow</th><th>Removal, kW</th></tr></thead><tbody>
<tr><td>Full vessel, water at 25 °C</td><td>87</td></tr>
<tr><td>Full vessel, water at 30 °C</td><td>72</td></tr>
<tr><td>Start of dosing (6 m³), water at 25 °C</td><td>67</td></tr>
<tr><td>Start of dosing, water at 30 °C</td><td>56, less than 63.6</td></tr></tbody></table>
<p>So on a hot day the dose must run more slowly until the vessel holds about 6.9 m³, almost half of the dose. Cooling the finished batch can also set the pace: with 25 °C water, cooling from 55 to 40 °C takes about 2 hours, but to 30 °C over 5. With 30 °C water, even 40 °C takes about 2.7 hours, and the batch no longer fits in 8 hours.</p>
<h3>When cooling fails</h3>
<p>If all the ingredient were added at once and cooling stopped, 110 kJ/kg would warm the batch by about \(110 / 3.7 = 30\) K. Higher temperature can start other reactions. At T2 Laboratories in Florida in 2007, a cooling failure led to a runaway reaction and four deaths. Dosing is safe only if the ingredient reacts as it arrives. If the batch is too cold or the agitator stops, unreacted ingredient builds up (accumulation) and can release its heat later, all at once. So the feed must stop on high temperature, low temperature, loss of cooling and loss of agitation. These trips, relief and the hazard review need qualified people. Read <a href="../post/what-happens-if-the-cooling-fails-runaway-reactions">What happens if the cooling fails</a> and <a href="../post/sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity">Sizing a reactor jacket</a>.</p>
""" + src(S_CSB),
 ["Compare heat released with heat removed at every stage of the batch.",
  "Check warm water and a part-full vessel together.",
  "Loss of cooling needs a hazard review, not just more area."],
 "For a jacketed vessel you know, find the wetted wall area when it is half full. What does that do to the cooling rate?",
 "Why can a jacket fall short at the start of dosing but not at the end?",
 ["Less wall is wetted when the vessel is part full", "The cooling water is always warmer in the first hour", "The heat of reaction per kilogram is higher at the start", "The steel wall conducts better once it has warmed up"], 0,
 "The jacket works only where liquid touches the wall. Less liquid means less area."),

step("The agitator: power number and impeller choice", 8, r"""
<p>The <strong>agitator</strong> is the motor, shaft and impeller that stir a vessel. In R-201 it blends the dosed ingredient and keeps liquid moving past the cooled wall. Start with the job, then choose the impeller, then calculate power.</p>
<h3>Match the impeller to the job</h3>
<table><thead><tr><th>Impeller</th><th>Good at</th><th>Typical turbulent Np</th></tr></thead><tbody>
<tr><td>Hydrofoil</td><td>Moving thin liquid with little power</td><td>About 0.3</td></tr>
<tr><td>Pitched blade turbine</td><td>General blending, solids, wall flow</td><td>About 1.27 to 1.4</td></tr>
<tr><td>Rushton (flat blades on a disc)</td><td>Breaking up gas bubbles</td><td>About 5</td></tr>
<tr><td>Anchor or helical ribbon</td><td>Thick liquids, close to the wall</td><td>Not constant; depends on Re</td></tr></tbody></table>
<h3>Check the flow regime first</h3>
\[ Re = \frac{\rho\,N\,D^2}{\mu} \]
<p>\(N\) is speed in revolutions per <em>second</em> and \(D\) is now the impeller diameter (m). Fraser selects a pitched blade turbine of 0.75 m at 108 rpm (1.8 per second). The finished batch has a viscosity of 20 mPa·s, so \(Re = 1{,}040 \times 1.8 \times 0.75^2 / 0.020 = 52{,}700\). That is turbulent; common limits for a tank with baffles (flat plates on the wall that stop the liquid from spinning) are above about 10,000 to 20,000.</p>
<h3>Power</h3>
<p>In turbulent flow the <strong>power number</strong> \(N_p\) is nearly constant. With 1.27, the value used in our article:</p>
\[ P = N_p\,\rho\,N^3 D^5 = 1.27 \times 1{,}040 \times 1.8^3 \times 0.75^5 = 1{,}830\ \text{W} \]
<p>That is 0.23 kW per m³, a moderate level. With 85% drive efficiency and a 20% allowance, \(1.83 / 0.85 \times 1.2 = 2.58\) kW, so the next standard motor is 5 hp (3.7 kW). Power rises with the cube of speed: 20% faster needs 73% more power.</p>
<h3>Blend time</h3>
\[ N\,\theta = \frac{5.2}{N_p^{1/3}}\left(\frac{T}{D}\right)^2 \]
<p>\(\theta\) is the time to reach 95% uniformity (s) and \(T\) the tank diameter. Here \(\theta\) is about 23 seconds, short compared with a 4-hour dose. The equation applies to turbulent, baffled tanks, where \(N_p^{1/3} Re\) is above about 6,400. Treat it as an estimate.</p>
<h3>When the batch thickens</h3>
<p>At 2,000 mPa·s, \(Re\) falls to about 530. The turbine is no longer in turbulent flow, the power number changes and liquid near the wall may hardly move. Design for the thickest point of the batch and ask for a vendor test. The article <a href="../post/sizing-an-agitator-impeller-types-flow-patterns-and-power">Sizing an agitator</a> shows the flow patterns.</p>
""" + src(S_DIC, S_FLU),
 ["Choose the impeller from the job, then calculate power.",
  "Check the Reynolds number before using a constant Np.",
  "Power rises with the cube of speed and fifth power of diameter."],
 "Find the speed and impeller diameter of a mixer you know. Calculate its Reynolds number with the thickest liquid it handles.",
 "An operator wants to run a turbulent mixer 10% faster. About how much more power will it draw?",
 ["33% more", "10% more", "21% more", "61% more"], 0,
 "Power goes with the cube of speed: 1.1³ = 1.33."),
]

M4 = [
step("Checking a vendor quote", 8, r"""
<p>A quote is the vendor's answer to your datasheet. Before you compare prices, check that both vendors answered the question you asked.</p>
<h3>Two offers for P-201</h3>
<p>The duty is 13.2 m³/h at 27.2 m. Both offers are fictional.</p>
<table><thead><tr><th>Item</th><th>Offer A</th><th>Offer B</th></tr></thead><tbody>
<tr><td>Price, CA$</td><td>8,400</td><td>6,900</td></tr>
<tr><td>Head at 13.2 m³/h, m</td><td>27.2</td><td>48</td></tr>
<tr><td>Efficiency at 13.2 m³/h</td><td>55%</td><td>38%</td></tr>
<tr><td>Best efficiency flow, m³/h</td><td>14.5</td><td>28</td></tr>
<tr><td>NPSHr at 13.2 m³/h, m</td><td>1.9</td><td>3.1</td></tr>
<tr><td>Shutoff head, m</td><td>33</td><td>52</td></tr>
<tr><td>Motor</td><td>5 hp</td><td>10 hp</td></tr></tbody></table>
<h3>Check 1: does it meet the duty, and where?</h3>
<p>Both reach the duty. A runs at 91% of its <strong>best efficiency point (BEP)</strong>, the flow where the pump is most efficient. B runs at 47%. Far from BEP, pumps tend to vibrate more and seals wear faster. A common preference is roughly 70% to 120% of BEP. Check the low end too: the 5.0 m³/h at the end of a charge is only 34% of A's best efficiency flow and 18% of B's. Ask each vendor for the minimum continuous flow. If it is above 5.0 m³/h, the line needs a small return flow to the tank, or a shorter time at low flow.</p>
<h3>Check 2: shutoff pressure</h3>
<p>With the tank at its high-high level, the liquid is 5.7 m above the pump, which adds 58 kPa. Against a closed valve:</p>
\[ P_A = \frac{1{,}040 \times 9.81 \times 33}{1{,}000} + 58 = 395\ \text{kPa gauge} \]
<p>The same sum for B gives 589 kPa gauge. The design pressure downstream is 500 kPa gauge. <strong>Offer B fails.</strong> A cheap pump could force a new design pressure on the preheater, the valve and the line. Passing this check does not mean that no relief device is needed. For example, feed trapped in E-201 while hot water still flows will expand and can pass the design pressure. A qualified person must review every such case.</p>
<h3>Check 3: power, honestly</h3>
<p>Shaft power is 1.85 kW for A and 4.73 kW for B. But P-201 runs only 1.5 hours a day, about 375 hours a year. The difference is about 1,080 kWh, or CA$130 a year at an assumed CA$0.12 per kWh. Energy does not decide this case. On a pump that runs all year it often would.</p>
<h3>Check 4: exceptions</h3>
<p>Read the exceptions, curve tolerance, materials, seal, delivery time and what testing is included. Ask B whether a smaller impeller would meet the duty. That question may bring the shutoff pressure under the limit. Check the new curve again, because a heavily trimmed B would still run at only about 60% of its best efficiency flow.</p>
<p>In British Columbia, the designs of pressure vessels, such as an exchanger, generally need registration before construction starts, and the regulation adopts CSA B51. Some small piping is exempt from this step. Its limits and exemptions change, so ask the vendor for proof of registration and check with Technical Safety BC. See also <a href="../post/sizing-a-pump-head-npsh-and-power">Sizing a pump</a> and <a href="../post/pressure-relief-basics-what-a-psv-protects-against">Pressure relief basics</a>.</p>
""" + src(S_DOE, S_BC),
 ["Check the duty, BEP, NPSHr and shutoff pressure before price.",
  "Shutoff head plus maximum suction pressure must fit the design pressure.",
  "Use real running hours when you compare energy cost."],
 "Take an old quote for a pump or exchanger. List three items where the vendor's offer differs from the datasheet. Who accepted each one?",
 "A pump has a shutoff head of 60 m on water (1,000 kg/m³). Maximum suction pressure is 40 kPa gauge. What pressure can it reach against a closed valve?",
 ["About 629 kPa gauge", "About 589 kPa gauge", "About 549 kPa gauge", "About 100 kPa gauge"], 0,
 "1,000 × 9.81 × 60 = 589 kPa, plus 40 kPa of suction pressure gives 629 kPa gauge."),

step("Sizing under uncertainty", 8, r"""
<p>At the time you size a pump, you do not know the final pipe route, the exchanger's real pressure drop or the exact reactor pressure. Margin is how you pay for that uncertainty. This lesson shows how much to buy.</p>
<h3>From one number to a range</h3>
<p>Give each uncertain input a low, a most likely and a high value. For P-201 Fraser used:</p>
<table><thead><tr><th>Input</th><th>Low</th><th>Likely</th><th>High</th></tr></thead><tbody>
<tr><td>Flow, m³/h</td><td>11.0</td><td>12.0</td><td>13.2</td></tr>
<tr><td>Equivalent discharge length, m</td><td>35</td><td>45</td><td>65</td></tr>
<tr><td>Reactor pressure, kPa gauge</td><td>10</td><td>30</td><td>45</td></tr>
<tr><td>Preheater drop at rated flow, kPa</td><td>25</td><td>40</td><td>55</td></tr>
<tr><td>Strainer and meter at rated flow, kPa</td><td>15</td><td>20</td><td>35</td></tr>
<tr><td>Lift to the nozzle, m</td><td>8.5</td><td>9.0</td><td>9.5</td></tr>
<tr><td>Tank surface above the pump, m</td><td>1.0</td><td>any</td><td>5.2</td></tr></tbody></table>
<p>The control valve keeps its 70 kPa in every case.</p>
<h3>Simulate it</h3>
<p>A <strong>Monte Carlo simulation</strong> draws random values from these ranges many times and records the result each time. Here each range is a triangle that peaks at the likely value, and every tank level is equally likely. The preheater, strainer and pipe losses change with the flow drawn. For 20,000 draws, the head needed was:</p>
<ul><li>Middle of the results (P50): 23.9 m.</li>
<li>Enough for 95% of cases (P95): 26.7 m.</li>
<li>The calculation in Module 2: 27.2 m, which covers about 98%.</li>
<li>Every input at its worst: 33.6 m. With 10% added on top: 36.9 m.</li></ul>
<p>The stacked answer asks for 38% more head than P95. It describes a day when everything goes wrong at once, which did not occur in 20,000 draws. The simple Module 2 calculation is good because it used the worst tank level and the rated flow, but likely values for the rest.</p>
<h3>Find what matters</h3>
<p>The tank level moved the result most, then the reactor pressure and the flow. A better pipe estimate would help less than you might expect.</p>
<h3>Choose the margin on purpose</h3>
<ul><li>Where a shortfall costs a little time, P90 or P95 may be enough.</li>
<li>Where a shortfall is a <strong>safety</strong> issue, such as relief or emergency cooling, do not use a percentile to trim capacity. Use the credible worst case and the code.</li>
<li>Write the percentile and the ranges on the datasheet, so others do not add margin again.</li></ul>
<p>The result is only as good as the ranges, and these assume the inputs do not move together. The paper <a href="../post/sizing-pumps-and-control-valves-under-uncertainty-monte-carlo-design-points-for-chemical-plants">Sizing pumps and control valves under uncertainty</a> has a full method, a model and a template to download.</p>
""",
 ["Give uncertain inputs a range, not one worst value each.",
  "Worst case on every input describes a day that rarely happens.",
  "Never trim safety capacity with a percentile."],
 "Take one sizing calculation. List the five most uncertain inputs with low, likely and high values. Which one would you pay to know better?",
 "Fraser's simulation gives a P95 head of 26.7 m. What does that mean?",
 ["95% of simulated cases need 26.7 m or less", "The pump will run at 95% of 26.7 m most days", "26.7 m includes a safety margin of 95%", "The pump will fail in 95% of the simulated cases"], 0,
 "P95 is the value that covers 95% of the simulated cases."),

step("Common sizing mistakes", 7, r"""
<p>The same mistakes appear on project after project. Each one is easy to find if you know where to look. Use this lesson as a checklist when you review someone's sizing, including your own.</p>
<h3>Mistakes in the basis</h3>
<ul><li><strong>Hidden margins.</strong> Three people each add 10%. Ask for the normal value and every margin separately.</li>
<li><strong>One case only.</strong> The control valve suits rated flow but hunts (swings up and down without settling) at minimum flow. Ask for the minimum, normal and rated cases.</li>
<li><strong>Properties at the wrong temperature.</strong> Room-temperature viscosity used for cold feed. Ask what temperature each property belongs to.</li></ul>
<h3>Mistakes in the calculation</h3>
<table><thead><tr><th>Mistake</th><th>What it does</th><th>Quick check</th></tr></thead><tbody>
<tr><td>Gauge and absolute pressure mixed</td><td>NPSH wrong by about 10 m</td><td>Is atmospheric pressure in the sum once?</td></tr>
<tr><td>Nominal pipe size used as bore</td><td>Pressure drop off by up to about 40% on small pipe</td><td>Look up the inside diameter</td></tr>
<tr><td>Speed in rpm, not per second</td><td>Agitator power 216,000 times too high</td><td>Is kW per m³ sensible, often 0.1 to a few?</td></tr>
<tr><td>Minutes, hours and seconds mixed</td><td>Duty off by 60 or 3,600</td><td>Write units on every line</td></tr>
<tr><td>Turbulent formula in laminar flow</td><td>Friction or power badly wrong</td><td>Calculate Re first</td></tr></tbody></table>
<h3>Mistakes between the items</h3>
<p>Equipment is sized piece by piece but runs as one system. Fraser found three links in its own review:</p>
<ul><li>A cheaper pump offer with a higher shutoff head would have gone over the preheater's design pressure.</li>
<li>Cooling the batch to 30 °C before discharge would have broken the plan of three batches a day. Discharging at 40 °C fits within an 8-hour cycle with 25 °C water, but not on a hot day with 30 °C water.</li>
<li>The preheater needs 33 m³/h of hot water, which nobody had asked the utilities team about.</li></ul>
<h3>Mistakes after the calculation</h3>
<ul><li><strong>Treating a preliminary size as final.</strong> Put a revision and the word "preliminary" on the sheet.</li>
<li><strong>Not updating.</strong> When the pipe route or vendor data change, run the sums again.</li>
<li><strong>No independent check.</strong> A second person should repeat the key numbers by another route, not just read them.</li></ul>
<h3>A sense check takes one minute</h3>
<p>Before you issue a number, compare it with something real: a similar pump on site, a typical velocity, a sensible kW per m³. If it is ten times different, find out why. The article <a href="../post/sizing-a-line-velocity-pressure-drop-and-pipe-schedule">Sizing a line</a> lists more mistakes for pipes.</p>
""",
 ["Ask for each margin, case and property temperature separately.",
  "Calculate Re and check units before you trust a result.",
  "Review the links between items, not only each item."],
 "Review one old calculation with the table above. Repeat one key number by a different method. Do the two agree within 10%?",
 "An engineer uses gauge pressure (0 kPa) for the surface of an open tank in the NPSHa equation, with absolute vapour pressure. What happens?",
 ["NPSHa comes out about 10 m too low", "NPSHa comes out about 10 m too high", "Nothing, since the two pressures cancel out", "The pump head comes out about 10 m too low"], 0,
 "Atmospheric pressure, about 101 kPa or 10 m of water-like liquid, has been left out."),

step("Your one-page sizing plan", 7, r"""
<p>You now have the main sizing calculations and the checks that go with them. This last lesson puts them on one page that you can use on your next piece of equipment.</p>
<h3>Fill in the plan</h3>
<p>Copy the table. Replace the Fraser Coatings examples with your own values. Leave no blank: write "hold" and a name where you do not know yet.</p>
<table><thead><tr><th>Question</th><th>Fraser example, P-201</th><th>Yours</th></tr></thead><tbody>
<tr><td>1. What must it do?</td><td>Charge 6.0 m³ to R-201 in 30 minutes</td><td></td></tr>
<tr><td>2. Which cases?</td><td>5.0, 12.0 and 13.2 m³/h; 15 to 35 °C</td><td></td></tr>
<tr><td>3. Which case governs?</td><td>Rated flow, low-low level, 35 °C for NPSH</td><td></td></tr>
<tr><td>4. Properties and their source?</td><td>1,040 kg/m³, 4 mPa·s at 15 °C; plant laboratory</td><td></td></tr>
<tr><td>5. Which margin, once?</td><td>10% on flow; 25% on motor</td><td></td></tr>
<tr><td>6. Preliminary result?</td><td>27.2 m, 5 hp, NPSHa 10.3 m</td><td></td></tr>
<tr><td>7. Method and its limits?</td><td>Darcy-Weisbach; turbulent, Newtonian</td><td></td></tr>
<tr><td>8. What is most uncertain?</td><td>Tank level, reactor pressure</td><td></td></tr>
<tr><td>9. What does it affect?</td><td>Design pressure of E-201 and FV-201</td><td></td></tr>
<tr><td>10. Vendor data needed?</td><td>Curve, NPSHr, shutoff head, efficiency, minimum flow</td><td></td></tr>
<tr><td>11. Codes and approvals?</td><td>Piping code, electrical area; to verify</td><td></td></tr>
<tr><td>12. Who checks, by when?</td><td>Named qualified engineer, before the order</td><td></td></tr></tbody></table>
<h3>Before you issue it</h3>
<ul><li>Mark it "preliminary", with a revision and a date.</li>
<li>Have someone repeat the key number another way.</li>
<li>Tell the owners of the items named in row 9.</li>
<li>List every hold with a name and a due date.</li></ul>
<h3>What still needs a qualified engineer</h3>
<p>This course is introductory. Final sizing needs vendor data, the current applicable codes and a qualified engineer who takes responsibility for the design. For pressure equipment that can include CSA B51 and ASME codes, with registration through the provincial regulator. Relief devices, reaction hazards and electrical area classification each need their own specialist study.</p>
<h3>Where to go next</h3>
<ul><li><a href="../challenge-page/feed-and-process-design">FEED and Process Design Fundamentals</a>: where sizing fits in a project, from design basis to investment decision.</li>
<li><strong>Process Safety and HAZOP Fundamentals:</strong> what can go wrong with the equipment you sized, and how a team finds it.</li>
<li><a href="../challenge-page/oee-equipment-effectiveness">OEE: Measuring and Improving Equipment Effectiveness</a>: how well the equipment performs once it runs.</li></ul>
""" + src(S_BC),
 ["One page can hold the duty, cases, margin, result and holds.",
  "Every unknown gets a name and a date, not a blank.",
  "Preliminary sizing ends where vendor data and codes begin."],
 "Complete the plan for one real item this week. Ask a colleague to question rows 3, 5 and 9. Change what they cannot follow.",
 "You do not yet know a vendor value for row 10. What should you write in the plan?",
 ["\"Hold\", with a person and a due date", "A typical value, without marking it as assumed", "Nothing, so that the vendor will notice the gap", "The highest value found in any other catalogue"], 0,
 "A marked hold keeps the gap visible and gives someone the job of closing it."),
]

SCEN = dict(
 start="basis",
 curve_title="Projected readiness after equipment is ordered", curve_from_start=True, curve_start="order", curve_you="Your batch line's projected readiness", curve_ref="A well-checked design",
 outcome_label="Outcome · 12 weeks after ordering",
 meters=[dict(key="adoption", label="Design fitness", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "basis": dict(week="Week −10", title="Three different flows",
   text="Priya leads the new batch line at Fraser Coatings. The process sheet says 12.0 m³/h, the project sheet 13.2 and the pump inquiry 14.5. Nobody can explain the difference.",
   choices=[
    dict(label="Use 14.5 m³/h. The largest number is the safest one to buy.", next="head", fx=dict(adoption=-7, trust=-4),
         why="Margins have been stacked. The largest number oversizes the pump, the valve and the motor, and the confusion stays."),
    dict(label="Average the three numbers and move on, since the inquiry is already late.", next="head", fx=dict(adoption=-8, trust=-6),
         why="An average has no basis. It is not the normal flow, the rated flow or a margin anyone agreed."),
    dict(label="Meet for 30 minutes, agree 12.0 normal and 13.2 rated, and issue one design basis.", next="head", fx=dict(adoption=9, trust=9),
         why="One margin, applied once and written down. Everyone now sizes to the same number."),
   ]),
  "head": dict(week="Week −8", title="How much head?",
   text="Priya's calculation gives 27.2 m. A simulation says that covers about 98% of cases. A colleague wants every input at its worst plus 10%, which is 36.9 m.",
   choices=[
    dict(label="Issue 27.2 m, show the ranges on the datasheet and ask for the full pump curve.", next="jacket", fx=dict(adoption=9, trust=6),
         why="The number is covered by a stated basis, and the curve lets the team check every case."),
    dict(label="Issue 36.9 m, because nobody was ever blamed for a pump that was too big.", next="jacket", fx=dict(adoption=-9, trust=-3),
         why="It describes a day that almost never happens. The extra head goes into the valve and raises shutoff pressure."),
    dict(label="Issue 23.9 m, the middle of the simulated results, to keep the price down.", next="jacket", fx=dict(adoption=-10, trust=-5),
         why="Half of the simulated cases need more head than that. The charge would often run slow."),
   ]),
  "jacket": dict(week="Week −6", title="The jacket on a hot day",
   text="The jacket removes 87 kW and dosing releases 64 kW. A summer student finds that with 30 °C water and a part-full vessel it removes only 56 kW.",
   choices=[
    dict(label="Accept it. The average over the whole batch is still well above 64 kW.", next="quote", fx=dict(adoption=-10, trust=-8),
         why="Heat builds up when it is released, not on average. A shortfall early in the dose is a real hazard."),
    dict(label="Start the dose slowly, link it to temperature and send the case to the hazard review.", next="quote", fx=dict(adoption=10, trust=9),
         why="It matches heat released to heat removed and puts the loss-of-cooling case in front of qualified people."),
    dict(label="Specify a more expensive half-pipe jacket and keep the constant dose rate.", next="quote", fx=dict(adoption=-3, trust=1),
         why="On paper this lifts the worst case from 56 to about 67 kW, only 5% above the heat released. That is too thin for estimated coefficients, and loss of cooling still needs a review."),
   ]),
  "quote": dict(week="Week −3", title="The cheaper pump",
   text="Offer B is CA$1,500 cheaper than Offer A and meets the flow. Its shutoff pressure would reach 589 kPa gauge. The design pressure downstream is 500.",
   choices=[
    dict(label="Buy B and tell operators never to close the valve while it runs.", next="change", fx=dict(adoption=-11, trust=-7),
         why="A valve can fail closed or be shut by mistake. An instruction does not protect equipment from overpressure."),
    dict(label="Buy B and raise the design pressure on the drawings to 600 kPa gauge.", next="change", fx=dict(adoption=-6, trust=-4),
         why="Changing a number on a drawing does not change the equipment. The preheater, valve and line would need redesign and new prices."),
    dict(label="Ask B for a smaller impeller, and buy A if the new curve does not fit.", next="change", fx=dict(adoption=9, trust=6),
         why="One question gives B a fair chance, and the design pressure stays as the test."),
   ]),
  "change": dict(week="Week −1", title="A late change",
   text="The day before ordering, piping moves the reactor to a higher floor. The lift grows from 9.0 to 12.0 m.",
   choices=[
    dict(label="Order as planned. The 10% flow margin will cover the change.", next=None, fx=dict(adoption=-9, trust=-4),
         why="Three extra metres is 11% more head on a 27.2 m pump. The flow margin was for something else."),
    dict(label="Rerun the head, shutoff and valve checks, then revise the datasheet before ordering.", next=None, fx=dict(adoption=9, trust=7),
         why="It takes an hour, and the vendor quotes the right duty. The new head is 30.2 m."),
    dict(label="Add 25% to the head to cover this and any other late change.", next=None, fx=dict(adoption=-5, trust=-2),
         why="A known change should be calculated. A blanket margin brings back the oversizing the team removed."),
   ]),
 },
 endings=[
  dict(min=70, title="Right-sized and ready", text="The equipment fits the duty, the hot-day case has a control, and every margin has a reason. The final design now goes to vendors and a qualified engineer with few open questions."),
  dict(min=50, title="Workable, with loose ends", text="The line will probably run, but some choices rest on hidden margins or unchecked cases. Expect changes during commissioning."),
  dict(min=0, title="Expensive rework ahead", text="Wrong or oversized equipment is on order and an important case was missed. Try again and look for the choice that settles the basis first."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns in projects, not measured values.",
)

course = dict(
 id="equipment-sizing-for-process-engineers",
 title="Equipment Sizing for Process Engineers",
 tagline="Size tanks, lines, pumps, valves, exchangers, jackets and agitators, and check the numbers before you buy.",
 summary=("Learn to size a tank, line, pump, control valve, heat exchanger, reactor jacket and agitator with worked examples you can check. "
          "This intermediate course follows a new batch line at a fictional Vancouver coatings maker from the sizing basis to the vendor quote. "
          "You will set design cases and margins, calculate pressure drop, NPSH, power, Cv, LMTD and cooling capacity, and write a one-page "
          "sizing plan. Results are preliminary sizing only: final sizing needs vendor data, applicable codes and a qualified engineer."),
 audience=["Junior process and project engineers who prepare datasheets",
           "Chemical and mechanical engineering students",
           "Operations engineers who check vendor sizing",
           "Technologists and designers who work with process equipment"],
 outcomes=["Set design cases, properties and margins without stacking them",
           "Size a feed tank and a liquid line, and write a process datasheet",
           "Calculate pump head, NPSH available, power and motor size",
           "Size a control valve at minimum, normal and rated flow",
           "Estimate exchanger area, jacket cooling capacity and agitator power",
           "Check a vendor quote and record your sizing on one page"],
 modules=[
  dict(title="The Sizing Basis", summary="Design cases, properties and margins, then tanks, lines and the process datasheet.", steps=M1),
  dict(title="Moving Liquid", summary="System head, NPSH, pump power and motor, and control valve sizing.", steps=M2),
  dict(title="Heat and Mixing", summary="Heat duty and LMTD, U and fouling, the reactor jacket and the agitator.", steps=M3),
  dict(title="Check, Decide and Plan", summary="Vendor quotes, sizing under uncertainty, common mistakes and your one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="eqs-basis", type="classify", title="Sort the sizing basis", after_step=4,
       intro="Ten items from the P-201 file at Fraser Coatings, the course's fictional case company. Decide what kind of information each one is, then check your answers.",
       config=dict(categories=["Design case", "Fluid property", "Margin or allowance", "Vendor data"], items=[
        dict(text="Tank at its low-low level while the pump runs at rated flow.", answer=0, why="It describes an operating state the pump must handle."),
        dict(text="Viscosity of 4 mPa·s at 15 °C, measured by the plant laboratory.", answer=1, why="It describes the liquid itself."),
        dict(text="10% added to the normal flow of 12.0 m³/h.", answer=2, why="It is extra capacity for uncertainty, applied once and written down."),
        dict(text="NPSH required, read from the pump curve.", answer=3, why="The pump maker measures it and must supply it."),
        dict(text="Flow cut to 5.0 m³/h at the end of a charge.", answer=0, why="Minimum flow is an operating state. It matters most for the control valve."),
        dict(text="Vapour pressure of 5.6 kPa at 35 °C.", answer=1, why="It is a property, and it is correctly quoted with its temperature."),
        dict(text="1.5 mm of extra wall thickness for future corrosion.", answer=2, why="It is an allowance for metal expected to be lost over the equipment's life."),
        dict(text="Head at zero flow (shutoff head) for the selected impeller.", answer=3, why="It comes from the pump curve that the vendor provides."),
        dict(text="Winter start-up with feed at 15 °C.", answer=0, why="It is an operating state. It governs the preheater duty."),
        dict(text="Extra 25% on shaft power when choosing a motor.", answer=2, why="It allows for running past the rated point until the real curve is known."),
       ])),
  dict(id="eqs-pump", type="calc", title="Pump head, power and NPSH calculator", after_step=8,
       intro="The defaults are P-201 at Fraser Coatings, the fictional case company, and match the worked example in Module 2. Change one input at a time and watch which results move.",
       config=dict(calc="pump_power_npsh", note="Preliminary sizing only, for a thin liquid and an open tank at sea level (101.3 kPa). The discharge pressure and suction friction do not change by themselves when you change the flow, so update them too. Standard motors are North American horsepower sizes up to 200 hp. Confirm the final choice with the vendor's curve and a qualified engineer.")),
  dict(id="eqs-sim", type="scenario", title="Size the Fraser batch line", after_step=14,
       intro="You advise Priya, the project engineer at Fraser Coatings, a fictional Vancouver coatings maker. Make five decisions before the equipment is ordered and watch design fitness and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Same pump, two habits", title="Stacked margins or one margin", caption="Toggle between the two ways of reaching a rated flow from the same normal flow of 12.0 m³/h.",
       config=dict(left=dict(title="Stacked", points=["Process adds 10%: 13.2 m³/h", "Project adds 10%: 14.5 m³/h", "Mechanical adds 10%: 16.0 m³/h", "33% over normal, and nobody knows why"]),
                   right=dict(title="Agreed once", points=["Normal flow stated: 12.0 m³/h", "One margin of 10% in the design basis", "Rated flow: 13.2 m³/h", "Everyone can see and question it"]))),
  dict(step=2, type="stack", kicker="Levels in T-201", title="What each part of the tank is for", caption="Click each band, from the bottom of the tank to the top. The gaps between levels buy time.",
       config=dict(top_label="Top of shell, 5.5 m", layers=[
        dict(label="Dead volume", text="0 to 0.40 m. Not usable. At 0.40 m the low-low trip stops P-201 before it draws air."),
        dict(label="Low response", text="0.40 to 0.75 m. About 11 minutes at rated flow between the low alarm and the trip."),
        dict(label="Working range", text="0.75 to 4.60 m. Holds 27.2 m³, a day and a half of production."),
        dict(label="High response", text="4.60 to 5.10 m. About 11 minutes at the tanker's 20 m³/h between the high alarm and the trip."),
        dict(label="Freeboard", text="5.10 to 5.50 m. Space above the high-high trip, so that the tank does not overflow."),
       ])),
  dict(step=5, type="bars", kicker="Head build-up", title="Where the 287 kPa goes", caption="Required discharge pressure for P-201 at rated flow, by item.",
       config=dict(unit="kPa", items=[dict(label="Lift, 9.0 m", value=92), dict(label="Control valve", value=70, highlight=True), dict(label="Preheater", value=40),
                                      dict(label="Pipe friction", value=35), dict(label="Reactor pressure", value=30), dict(label="Strainer, meter", value=20)],
                   note="Lift and reactor pressure stay the same at any flow. The control valve's share is spent on purpose, so that it can control.")),
  dict(step=11, type="cycle", title="One batch in R-201", caption="Click each stage. The total must stay under 8 hours for three batches a day.",
       config=dict(center="7.6 hours", stages=[
        dict(label="Charge", text="0.5 h. P-201 sends 6.0 m³ through the preheater."),
        dict(label="Dose", text="4.0 h. The reaction releases 63.6 kW. The jacket must keep up at every moment."),
        dict(label="Cool", text="About 2.1 h from 55 to 40 °C with 25 °C water. With 30 °C water it takes about 2.7 h, and the cycle passes 8 hours."),
        dict(label="Empty, clean", text="1.0 h, assumed. Then the next batch starts."),
       ])),
  dict(step=13, type="flow", title="Checking a quote in order", caption="Click each step. Price comes last, because a low price on the wrong duty is not a bargain.",
       config=dict(steps=[
        dict(label="Duty", text="Does the curve pass through 13.2 m³/h at 27.2 m or a little above?"),
        dict(label="Best efficiency", text="Does the rated flow sit near the pump's best efficiency flow?"),
        dict(label="Suction", text="Is NPSHr at the highest flow well below the 10.3 m available?"),
        dict(label="Shutoff", text="Is shutoff head plus maximum suction pressure under the design pressure?"),
        dict(label="Exceptions", text="What did the vendor change, leave out or decline to guarantee?"),
        dict(label="Price", text="Compare total cost, with real running hours for energy."),
       ])),
  dict(step=16, type="timeline", kicker="From estimate to order", title="How a size becomes final", caption="Click each stage to see what is known and what to do next.",
       config=dict(phases=[
        dict(label="Stage 1", title="Preliminary", items=["Typical U, efficiency and lengths", "Margin stated once", "Marked preliminary"]),
        dict(label="Stage 2", title="Datasheet", items=["All cases listed", "Holds named", "Sent to vendors"]),
        dict(label="Stage 3", title="Vendor data", items=["Curves and ratings checked", "Real numbers replace assumed ones", "Links between items reviewed"]),
        dict(label="Stage 4", title="Final design", items=["Codes and approvals confirmed", "Qualified engineer takes responsibility", "Revised if anything changes"]),
       ])),
 ],
 exam=[
  E("Normal flow is 20 m³/h. Three departments each add 10% without telling each other. What flow reaches the vendor?", ["26.6 m³/h", "22.0 m³/h", "24.2 m³/h", "30.0 m³/h"], 0, "20 × 1.1 × 1.1 × 1.1 = 26.6 m³/h, or 33% over normal."),
  E("Which case governs the duty of a preheater that warms feed from an outdoor tank to a fixed temperature?", ["The coldest feed at rated flow", "The warmest feed at rated flow", "The coldest feed at minimum flow", "The warmest feed at normal flow"], 0, "The largest temperature rise and the largest flow give the largest duty."),
  E("A plant uses 40 m³ a day and wants two days of holdup. About 80% of the tank is usable. What total volume is needed?", ["100 m³", "64 m³", "80 m³", "96 m³"], 0, "40 × 2 = 80 m³ working, and 80 ÷ 0.8 = 100 m³ total."),
  E("Which diameter belongs in the Reynolds number for flow in a pipe?", ["The inside diameter", "The nominal pipe size", "The outside diameter", "The flange diameter"], 0, "The liquid sees only the bore. Nominal size is a name, not a measurement."),
  E("A pipe carries 0.002 m³/s through a bore area of 0.001 m². The density is 1,000 kg/m³, the viscosity 0.05 Pa·s and the bore 0.0357 m. What is the flow regime?", ["Laminar, with Re about 1,400", "Turbulent, with Re about 14,000", "Turbulent, with Re about 71,000", "Laminar, with Re about 140"], 0, "v = 2 m/s, so Re = 1,000 × 2 × 0.0357 ÷ 0.05 = 1,428, below about 2,100."),
  E("On a datasheet, why should the design pressure be higher than the normal operating pressure?", ["To cover upsets such as a closed valve", "To give the vendor room to raise the price", "To make the pump run nearer its best point", "To keep the fluid properties constant"], 0, "Design conditions must cover credible upsets, not only normal running."),
  E("A pump must add 196 kPa to water (1,000 kg/m³). What head is that?", ["About 20 m", "About 2 m", "About 196 m", "About 1.9 m"], 0, "196,000 ÷ (1,000 × 9.81) = 20 m."),
  E("Which part of the system head stays the same when the flow is cut in half?", ["The lift to a higher vessel", "The friction in the pipe", "The drop across the strainer", "The drop across the preheater"], 0, "Lift depends on height and density. The other three fall as the flow falls."),
  E("A pump that ran well in winter rattles like gravel on hot afternoons when the feed tank is low. What should you check first?", ["NPSH available against NPSH required", "Shutoff head against design pressure", "Motor size against the shaft power", "Cv against the control valve travel"], 0, "Warm liquid and low level both reduce NPSHa. The noise suggests cavitation."),
  E("NPSHa is 4.0 m and the vendor's NPSH3 is 3.9 m at rated flow. What is the best conclusion?", ["The margin is too thin; ask for changes", "The pump is safe, since 4.0 is over 3.9", "The pump needs a larger motor to be safe", "The margin does not matter below 5 m"], 0, "At NPSH3 the pump has already lost 3% of its head. A margin of 0.1 m is not enough."),
  E("A pump has 6.0 kW of hydraulic power and an efficiency of 75%. The motor allowance is 25%. What is the smallest motor rating needed?", ["10.0 kW", "7.5 kW", "8.0 kW", "5.6 kW"], 0, "6.0 ÷ 0.75 = 8.0 kW at the shaft, and 8.0 × 1.25 = 10.0 kW."),
  E("A control valve passes 17.3 m³/h of water (SG 1.0) at a drop of 1 bar. What Cv does it need?", ["20", "15", "17.3", "8.7"], 0, "Cv = 17.3 ÷ (0.865 × √1) = 20."),
  E("Bubbles form in a valve and are still present in the outlet pipe, where the pressure is below the vapour pressure. What is this called?", ["Flashing", "Cavitation", "Hunting", "Fouling"], 0, "In cavitation the bubbles collapse because the pressure recovers. In flashing the vapour remains."),
  E("A liquid flows at 2.0 kg/s with a heat capacity of 4.0 kJ/kg·K and is warmed by 30 K. What is the duty?", ["240 kW", "60 kW", "120 kW", "864 kW"], 0, "2.0 × 4.0 × 30 = 240 kW."),
  E("A designer already used a fouling resistance that added 20% to the area. A manager asks for another 25% 'for fouling'. What is the best reply?", ["Fouling is already covered; show where", "Agree, since more area is always safer", "Agree, but take the 25% off the duty", "Remove both, since vendors add their own"], 0, "It is the same margin twice. Show the allowance in the calculation, then get better data on U."),
  E("In a jacketed vessel, the batch-side film is over half of the total resistance. Which change would probably help cooling most?", ["Better mixing near the wall", "Doubling the jacket water flow", "A costlier type of jacket", "Thicker insulation outside"], 0, "Improve the largest resistance first. The other changes act on small ones or on none."),
  E("A reaction releases 90 kW while a jacket can remove 70 kW on the hottest day. What should the engineer do?", ["Slow the dose and refer it to hazard review", "Accept it if the yearly average is under 70 kW", "Turn off the high-temperature alarm on hot days", "Add 10% to the pump flow to make up for it"], 0, "Heat released must stay below heat removed at every moment, and loss of cooling needs a qualified review."),
  E("A mixer calculation gives 400,000 kW for a 10 m³ tank. What is the most likely mistake?", ["Speed was entered in rpm, not per second", "The power number for a hydrofoil was used", "The density of water was used for the batch", "The baffles were left out of the drawing"], 0, "Power goes with speed cubed, so using rpm makes the result 60³, or 216,000, times too high."),
  E("Offer B meets the duty and costs less, but its shutoff pressure is above the design pressure downstream. What is the best next step?", ["Ask whether a smaller impeller would fit", "Accept it and add a warning sign to the valve", "Accept it, since the pump rarely reaches shutoff", "Reject all offers and double the design pressure"], 0, "The offer fails as it stands. A trimmed impeller may lower shutoff head and still meet the duty."),
  E("When is it wrong to size to a P90 or P95 result from a simulation?", ["When sizing a relief device", "When choosing a transfer pump", "When estimating exchanger area", "When setting a pipe size"], 0, "Safety capacity must follow the credible worst case and the applicable code, not a percentile."),
 ],
)

if __name__ == "__main__":
    write(course, "equipment-sizing", __file__, lengths=True, shuffle_seed=1204, links=True)
