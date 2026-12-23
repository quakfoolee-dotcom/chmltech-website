"""Source for content/courses/process-safety-hazop.json (run: python3 content/courses/src/process_safety_hazop.py).

Process Safety and HAZOP Fundamentals. V5.170 (Dec 2026).
Worked example (fictional): Inlet Solvents, feed tank T-201, pump P-201, steam-heated preheater E-201.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("Process safety and personal safety", 7, r"""
<p>Hard hats, gloves and handrails prevent many injuries. They do not stop a tank from overflowing or a vessel from bursting. This course is about that second kind of danger.</p>
<h3>Two kinds of safety</h3>
<p><strong>Personal safety</strong> deals with events that usually hurt one person: a slip, a cut, a fall. They are fairly frequent, so a site can count them and learn from the trend. <strong>Process safety</strong> deals with keeping hazardous materials and energy inside the equipment. When that fails, the result can be a fire, an explosion or a toxic release. Such events are rare, but one can harm many people, the plant and the neighbours.</p>
<p>A site needs both. A good record in one says little about the other.</p>
<h3>What Texas City showed</h3>
<p>On March 23, 2005, a distillation tower at the BP refinery in Texas City was overfilled during start-up. Flammable liquid escaped and ignited. The accident killed 15 people and injured 180. The U.S. Chemical Safety Board found that the tower's level transmitter gave a wrong reading, and that a separate high-level alarm did not sound. It also found that managers had relied on a low personal injury rate as a sign that the site was safe.</p>
<h3>Signs of process safety health</h3>
<p>Useful signs look at the equipment and the safeguards. Examples are leaks, overdue relief valve tests, alarms that nobody answers, trips left bypassed, and safety actions past their due date. None of these appears in an injury rate.</p>
<h3>The example used in this course</h3>
<p>We follow <strong>Inlet Solvents</strong>, a fictional solvent recovery plant in the Vancouver area with 22 staff. It buys used solvent, mostly toluene, and distills it for resale. Toluene catches fire easily: its flash point, the lowest temperature at which it gives off enough vapour to ignite, is about 4 °C. The company is adding a feed tank, a pump and a steam-heated feed preheater. Dana, the operations manager, must get the design reviewed.</p>
<p><strong>Know the limits of this course.</strong> It is an introduction. It does not qualify you to lead a HAZOP or a LOPA, or to approve a design. Real studies need trained, experienced people, the applicable codes and your employer's procedures.</p>
<h3>Sources</h3>
<ul class="sources">
<li>U.S. Chemical Safety Board (2007), <a href="https://www.csb.gov/assets/1/20/CSBFinalReportBP.pdf?13841" rel="noopener">Investigation Report: Refinery Explosion and Fire, BP Texas City</a></li>
<li>NOAA CAMEO Chemicals, <a href="https://cameochemicals.noaa.gov/chemical/4654" rel="noopener">Toluene datasheet</a></li>
</ul>
""", ["Process safety keeps hazardous materials and energy inside the equipment.",
      "A low injury rate does not show that the process is safe.",
      "This course is introductory and does not qualify anyone to lead a HAZOP or LOPA."],
 "List five numbers your site reports for safety. Mark each one as personal safety or process safety. If all five are personal safety, write down one process safety number you could add.",
 "A solvent plant has had no lost-time injuries for three years. What does this tell you about its risk of a major fire?",
 ["Very little; major fires need their own indicators", "The risk is low, because injuries and fires share the same causes", "The risk is falling a little with every year without an injury", "The risk is zero as long as the injury rate stays at zero"], 0,
 "Injury rates measure frequent, smaller events. They do not show the condition of the safeguards against rare, severe ones."),

step("Hazard, scenario, risk and layers of protection", 7, r"""
<p>People often use "hazard" and "risk" as if they meant the same thing. A hazard review needs them kept apart, because each one leads to a different action.</p>
<h3>Three terms</h3>
<ul><li>A <strong>hazard</strong> is a material or condition with the potential to cause harm. At Inlet Solvents, 30 m³ of toluene is a hazard. So is steam at 3 barg (gauge pressure, above atmospheric).</li>
<li>A <strong>scenario</strong> is one specific chain of events, from a cause to a consequence. "The level transmitter reads low, the tank overflows, the vapour ignites and an operator is burned" is a scenario.</li>
<li><strong>Risk</strong> combines how severe the consequence is with how likely the scenario is.</li></ul>
<p>You cannot judge the risk of "toluene". You can judge the risk of a scenario. That is why hazard reviews spend most of their time writing scenarios clearly.</p>
<h3>Layers of protection</h3>
<p>Plants use several safeguards, one behind another. The first and best is <strong>inherently safer design</strong>: remove or reduce the hazard itself, for example with a smaller tank. Next come the control system, alarms with an operator response, automatic trips, relief devices and overflows, containment, and emergency response. The figure below shows them in order.</p>
<h3>The Swiss cheese idea</h3>
<p>James Reason, a psychologist who studied accidents, compared safeguards to slices of Swiss cheese. Every slice has holes, and the holes move and change size. Most days one slice covers the holes in another. An accident happens when the holes line up.</p>
<p>Reason described two sources of holes. <strong>Active failures</strong> are unsafe acts close to the event, such as opening the wrong valve. <strong>Latent conditions</strong> are weaknesses built in earlier, such as an alarm that cannot be heard or a procedure nobody can follow. Latent conditions can wait for years. A hazard review can find them before the event does.</p>
<h3>One warning about slices</h3>
<p>Two slices with the same hole are really one slice. If a controller and an alarm both read the same failed transmitter, one fault removes both. We return to this point, called <strong>independence</strong>, in Module 3.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Reason, J. (2000), <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC1117770" rel="noopener">Human error: models and management</a>, <em>BMJ</em>, 320, 768–770</li>
</ul>
""", ["A hazard is a potential for harm; a scenario is one chain from cause to consequence.",
      "Risk combines the severity and the likelihood of a scenario.",
      "Every layer has weaknesses, so layers must not share the same one."],
 "Choose one hazardous material at your site. Write one full scenario for it in a single sentence: cause, loss of control, consequence and who is harmed.",
 "Which of these is a scenario, rather than a hazard or a risk?",
 ["A hose fails, solvent sprays out and ignites", "Thirty cubic metres of toluene stored beside the loading bay", "A high chance of serious harm in the tank farm area", "Steam at 144 °C in the supply line to the preheater"], 0,
 "A scenario is a chain of events with a cause and a consequence. The toluene and the steam are hazards."),

step("Choosing a hazard identification method", 8, r"""
<p>HAZOP is well known, but it is not the only method and it is not always the right one. The choice depends on how much of the design exists and what question you need answered.</p>
<h3>Five methods</h3>
<table><thead><tr><th>Method</th><th>How it works</th><th>Best used when</th></tr></thead><tbody>
<tr><td>HAZID (hazard identification)</td><td>A team works through a checklist of site-wide hazards: materials, layout, weather, traffic, neighbours</td><td>Early, when there is only a concept and a plot plan</td></tr>
<tr><td>What-If</td><td>A team asks "what if…?" questions, often with a checklist</td><td>Simple systems, procedures and lower-risk changes</td></tr>
<tr><td>HAZOP (hazard and operability study)</td><td>A team applies guidewords to each section of the P&amp;ID</td><td>Flowing processes with a firm P&amp;ID</td></tr>
<tr><td>FMEA (failure modes and effects analysis)</td><td>For each component, list how it can fail and what follows</td><td>Machines, control panels and equipment packages</td></tr>
<tr><td>LOPA (layer of protection analysis)</td><td>A simple calculation for one scenario: are the independent layers enough?</td><td>After a HAZOP, for the most severe scenarios</td></tr>
</tbody></table>
<p>A <strong>P&amp;ID</strong> is a piping and instrumentation diagram. It shows every line, valve and instrument.</p>
<h3>Identify first, then analyze</h3>
<p>The first four methods find scenarios. LOPA does not. It takes a scenario that someone has already found and tests its safeguards. If the HAZOP missed the scenario, LOPA will miss it too.</p>
<h3>Match the effort to the hazard</h3>
<p>Doing a HAZOP on a concept sketch wastes time, because the details it needs do not exist yet. Using only a What-If for a new flammable liquid process can miss combinations that a more systematic method would find. A written procedure can also be studied, step by step, with What-If or with HAZOP guidewords.</p>
<h3>What Inlet Solvents chose</h3>
<p>Dana ran a one-day HAZID when the project was a sketch. It moved the new tank away from the truck gate. Now the P&amp;IDs are firm, so the company plans a HAZOP. The most severe scenarios will go on to LOPA. The nitrogen compressor package came with an FMEA from its supplier.</p>
<h3>Sources</h3>
<ul class="sources">
<li>CCPS (2008), <a href="https://ccps.aiche.org/publications/books/guidelines-hazard-evaluation-procedures-3rd-edition" rel="noopener">Guidelines for Hazard Evaluation Procedures</a>, 3rd edition, Wiley and AIChE</li>
<li>IEC (2016), <a href="https://webstore.iec.ch/publication/24321" rel="noopener">IEC 61882:2016, Hazard and operability studies (HAZOP studies): Application guide</a>, edition 2.0</li>
</ul>
""", ["HAZID suits a concept; HAZOP needs a firm P&ID.",
      "What-If suits simple systems; FMEA suits components and packages.",
      "LOPA tests scenarios already found; it does not find new ones."],
 "Pick three pieces of work at your site: one new project, one small change and one machine. Choose a method for each and write one sentence to say why.",
 "A project has only a concept sketch and a plot plan. Which review fits best now?",
 ["HAZID", "HAZOP, because the project handles flammable solvent", "LOPA, so that the trips are fixed early", "FMEA of every valve that may be needed"], 0,
 "HAZID works with early information. HAZOP, LOPA and FMEA need detail that does not exist yet."),

step("The Canadian context", 7, r"""
<p>Much of the process safety material online is written for the United States. In British Columbia, different bodies set the rules. You need to know which ones to ask.</p>
<h3>CSA Z767: the management system</h3>
<p>CSA Z767, <em>Process safety management</em>, is a National Standard of Canada. It covers facilities that handle or store potentially hazardous materials, from concept design to closure. The current edition when this course was written is <strong>CSA Z767:24</strong>, published in April 2024. It replaced the 2017 edition. <strong>Process safety management (PSM)</strong> means a set of connected practices: leadership, hazard studies, operating procedures, training, equipment integrity, management of change, investigation and audits.</p>
<p>A standard is not a law by itself. It becomes binding when a regulation, permit or contract calls for it. Many sites also adopt it by choice.</p>
<h3>Who does what in BC</h3>
<ul><li><strong>WorkSafeBC</strong> administers workplace health and safety law, including the Occupational Health and Safety Regulation. It runs a process safety inspection initiative for higher-hazard industries, including chemical processing. New rules on emergency planning for hazardous substances (sections 5.97 to 5.104) took effect on February 3, 2025. They include a documented risk assessment.</li>
<li><strong>Technical Safety BC</strong> oversees boilers, pressure vessels and pressure piping. BC adopts codes such as CSA B51 through its regulations. The 2024 edition of B51 took effect there on December 31, 2024.</li>
<li><strong>Local government</strong> applies fire and building rules, which cover flammable liquid storage.</li>
<li><strong>The BC environment ministry</strong> applies the Hazardous Waste Regulation. Used solvent can be hazardous waste, and sites that store or recycle more than set quantities must register.</li>
<li><strong>Engineers and Geoscientists BC</strong> regulates the practice of engineering in the province.</li></ul>
<p>This list is not complete. Electrical rules for areas with flammable vapour, federal environmental emergency rules and local air permits may also apply.</p>
<h3>Verify before you rely on it</h3>
<p>Editions change, and other provinces and federally regulated sites have other regulators. Check the current edition and what applies to your site. The U.S. OSHA rule for process safety management is often quoted. Here it is only a reference, not Canadian law.</p>
<h3>At Inlet Solvents</h3>
<p>Dana lists each requirement beside the equipment it touches. The preheater E-201 and its steam piping need a check with Technical Safety BC. The tank needs a fire code review. The used solvent needs a check against the Hazardous Waste Regulation. The emergency plan and its risk assessment must be updated before solvent arrives. The company also decides to use CSA Z767 as its guide.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Standards Council of Canada, <a href="https://ccn-scc.ca/standardsdb/standards/4033372" rel="noopener">CSA Z767:24, Process safety management</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/about-us/what-we-do/worksafebc-planned-inspectional-initiatives/process-safety" rel="noopener">Process safety initiative</a> and <a href="https://www.worksafebc.com/en/about-us/news-events/worksafe-magazine/articles/2025/spring/emergency-planning-for-hazardous-substances" rel="noopener">Emergency planning for hazardous substances</a> (2025)</li>
<li>Technical Safety BC, <a href="https://www.technicalsafetybc.ca/regulatory-resources/regulatory-notices/information-bulletin-adoption-of-boiler-pressure-vessel-and-refrigeration-codes" rel="noopener">Adoption of boiler, pressure vessel, and refrigeration codes</a></li>
<li>Government of British Columbia, <a href="https://www2.gov.bc.ca/gov/content/environment/waste-management/hazardous-waste/registration-of-hazardous-waste-generators-and-facilities" rel="noopener">Registration of hazardous waste generators and facilities</a></li>
</ul>
""", ["CSA Z767 is Canada's process safety management standard; the 2024 edition was current when this was written.",
      "WorkSafeBC, Technical Safety BC and local fire authorities each cover different parts.",
      "Check the current edition and what is legally binding for your site."],
 "Make a one-page list for your site: each regulator, what it covers, and the edition of each code you use. Mark any edition you have not checked this year.",
 "A BC plant is adding a steam-heated exchanger. Which body oversees its pressure equipment requirements?",
 ["Technical Safety BC", "The U.S. Occupational Safety and Health Administration", "CSA Group, because it publishes the B51 code", "The Standards Council of Canada, through its database"], 0,
 "Technical Safety BC oversees boilers, pressure vessels and pressure piping in BC. CSA writes codes but does not enforce them."),
]

M2 = [
step("Preparing for a HAZOP", 7, r"""
<p>A HAZOP is only as good as the information on the table. Most weak studies were weak before the first meeting started.</p>
<h3>Agree on the scope</h3>
<p>Write one page of <strong>terms of reference</strong>. It says what will be studied, which drawing revisions will be used, which guidewords and risk matrix apply, who attends, and who will act on the results. It also says what is outside the study, so that gaps are chosen and not accidental.</p>
<h3>Collect the documents</h3>
<ul><li>P&amp;IDs, checked and frozen at one revision. For an existing plant, someone walks the lines first to confirm that the drawing matches.</li>
<li>Process flow diagram, with the mass and energy balance.</li>
<li>Safety data sheets, and a table of what must not be mixed.</li>
<li>Design pressures and temperatures, and the relief study.</li>
<li>Cause-and-effect chart: which signal trips which device.</li>
<li>Operating procedures, at least in draft.</li>
<li>Past incidents and earlier hazard studies on similar equipment.</li></ul>
<h3>Plan enough time</h3>
<p>Tired people stop seeing problems. The IChemE Safety Centre advises that virtual HAZOP meetings run no longer than five hours a day, with breaks. Inlet Solvents plans half-day sessions in the plant meeting room. It marks four nodes (sections of the drawing) and allows about 3 hours for each:</p>
\[ 4 \text{ nodes} \times 3 \text{ h} = 12 \text{ h} \qquad \frac{12 \text{ h}}{4 \text{ h per session}} = 3 \text{ sessions} \]
<p>The 3 hours is the facilitator's estimate for this simple system. A complex node can take far longer. Add time for preparation before and for the report after.</p>
<h3>Test readiness</h3>
<p>One week before, the facilitator asks a simple question: "If we started today, which document would we miss?" At Inlet Solvents the answer was the relief study for the preheater. The contractor had not finished it. Dana moved the preheater node to the third session and asked the contractor for a date. That was cheaper than having six people wait in a room.</p>
<h3>Sources</h3>
<ul class="sources">
<li>IChemE Safety Centre (2021), <a href="https://www.icheme.org/media/16259/good-practice-in-virtual-hazop.pdf" rel="noopener">Good practice in virtual HAZOP</a></li>
<li>IEC 61882:2016, <a href="https://webstore.iec.ch/publication/24321" rel="noopener">Hazard and operability studies (HAZOP studies): Application guide</a></li>
</ul>
""", ["Fix the scope, the drawing revision and the risk matrix before the first session.",
      "Walk the lines so that the drawing matches the real plant.",
      "Plan short sessions, and postpone a node if its documents are missing."],
 "Take the seven documents in the list above. For one unit at your site, write the date and revision of each. Circle the ones you could not find in ten minutes.",
 "The team meets for a HAZOP of an existing unit. An operator says the drawing does not show a bypass line added last year. What should happen first?",
 ["Correct and recheck the drawing, then study that node", "Continue, and add the bypass line to the report afterwards", "Study the drawing as issued, since it is the approved revision", "Ask the operator to describe the bypass while the team continues"], 0,
 "Studying a drawing that does not match the plant produces results for a plant that does not exist."),

step("Nodes, design intent and guidewords", 8, r"""
<p>A HAZOP works by asking the same small set of questions about one small part of the plant at a time. This lesson covers the parts and the questions.</p>
<h3>Nodes</h3>
<p>A <strong>node</strong> is a section of the process with one clear purpose. Good places to end a node are where the purpose changes: at a vessel, a pump or a change of pressure or temperature. If a node is too large, causes get lost. If it is too small, the team repeats itself. Inlet Solvents marks four nodes in different colours on the P&amp;ID, as the figure shows.</p>
<h3>Design intent</h3>
<p>The <strong>design intent</strong> says what the node should do, with numbers. "Feed the column" is too vague, because nobody can say when flow is too high. Here is the intent for Node 2:</p>
<p><em>Pump 4 m³/h of solvent from tank T-201 through the tubes of preheater E-201, heating it from 20 °C to 85 °C with 3 barg steam, and deliver it to column C-201.</em></p>
<h3>Guidewords and parameters</h3>
<p>A <strong>parameter</strong> is something you can measure or describe: flow, pressure, temperature, level, composition. A <strong>guideword</strong> is a short prompt. Together they make a <strong>deviation</strong> from the intent.</p>
<table><thead><tr><th>Guideword</th><th>Meaning</th><th>Example in Node 2</th></tr></thead><tbody>
<tr><td>No</td><td>None of the intent happens</td><td>No flow to the column</td></tr>
<tr><td>More</td><td>Too much of a quantity</td><td>Solvent leaves hotter than 85 °C</td></tr>
<tr><td>Less</td><td>Too little of a quantity</td><td>Low suction pressure at the pump</td></tr>
<tr><td>Reverse</td><td>The opposite direction</td><td>Column liquid flows back</td></tr>
<tr><td>As well as</td><td>Something extra</td><td>Water carried with the solvent</td></tr>
<tr><td>Part of</td><td>Something missing</td><td>One solvent in the blend is missing</td></tr>
<tr><td>Other than</td><td>Something different instead</td><td>Acetone delivered as toluene</td></tr>
</tbody></table>
<p>For batch steps and procedures, add words about time and order, such as early, late, before and after.</p>
<h3>Which pairs to discuss</h3>
<p>Not every pair has a meaning. "Reverse temperature" does not. Skip such pairs, and record that the team considered them. Do not skip a pair because someone says "that never happens here". That is a statement about likelihood, and it comes later.</p>
<h3>Sources</h3>
<ul class="sources">
<li>IEC 61882:2016, <a href="https://webstore.iec.ch/publication/24321" rel="noopener">Hazard and operability studies (HAZOP studies): Application guide</a></li>
</ul>
""", ["A node is a section of the process with one clear purpose.",
      "Write the design intent with numbers, so the team can recognize a deviation.",
      "Guideword plus parameter gives a deviation; skip only pairs with no meaning."],
 "Choose one pump and its lines. Write the design intent in one sentence with at least three numbers. Then write one deviation for No, More, Less, Reverse and Other than.",
 "Which is the best design intent for a cooling water node?",
 ["Supply 20 m³/h of water at 15 °C to cooler E-5", "Keep cooler E-5 properly supplied with cold water at all times", "Cool the product as much as the season and weather allow", "Prevent the product from overheating in cooler E-5 or later"], 0,
 "It states the flow, temperature and destination, so the team can recognize too much, too little or none."),

step("From causes to recommendations", 8, r"""
<p>Once the team has a deviation, it follows the same path every time: causes, consequences, safeguards and, if needed, a recommendation. The order matters.</p>
<h3>Causes: be specific</h3>
<p>Write the failure that starts the chain. "High level" is a deviation, not a cause. "Level transmitter LT-201 reads low" is a cause. So is "operator opens the bypass and is called away". List each cause on its own line, because each may have different safeguards. Common practice is to look for causes inside the node.</p>
<h3>Consequences: assume the safeguards fail</h3>
<p>Next, ask what would happen <strong>if no safeguard worked</strong>. This feels pessimistic, but it is essential. If the team writes "nothing, the alarm would sound", it has hidden the real severity and given credit to an alarm nobody has checked. Follow the consequence as far as it goes, even into another node, and say who could be hurt.</p>
<h3>Safeguards: only what exists</h3>
<p>Now list what would prevent the event or reduce the harm. Include only things that exist or are shown on the drawing. For each one ask:</p>
<ul><li>Does it act on this scenario, and in time?</li>
<li>Does it still work if this cause has happened?</li>
<li>Is it tested and maintained?</li></ul>
<p>Training and general procedures help, but they are weak answers to a scenario that starts with human error.</p>
<h3>Recommendations: write them to be closed</h3>
<p>If the safeguards are not enough, write a recommendation. A person who was not in the room must be able to act on it. State what, where and why. Compare:</p>
<ul><li>Weak: "Consider improving level protection."</li>
<li>Clear: "Add a high-level alarm on T-201 with its own transmitter and annunciator, because LT-201 can fail low and cause an overfill."</li></ul>
<p>If the team does not know the answer, a study action is fine, if it states the question. "Confirm that relief valve PSV-201 can handle liquid expansion and boiling in blocked-in tubes, and discharges to a safe place" can be closed. "Review relief" cannot.</p>
<h3>Finding, not designing</h3>
<p>When a problem needs more than a few minutes of design, record it and move on. The meeting's job is to find problems. The solution can be worked out later by the right people.</p>
""", ["Write a specific failure as the cause, one per line.",
      "Judge consequences as if no safeguard worked, then list the real safeguards.",
      "A good recommendation says what, where and why, and can be closed."],
 "Find an old action from any safety review at your site. Rewrite it so that a new employee could complete it without asking a question.",
 "A team records this consequence for tank overfill: \"None, the operator would hear the alarm.\" What is wrong?",
 ["It credits a safeguard before judging the consequence", "It should name the operator who would hear the alarm", "It should list the alarm as a cause of the overfill", "It is correct if the alarm was tested in the last year"], 0,
 "Consequences are judged first as if no safeguard works. Safeguards are listed and tested afterwards."),

step("Ranking risk, and a first LOPA calculation", 9, r"""
<p>A HAZOP can produce dozens of scenarios. Ranking shows which ones need attention first. For the most severe ones, a simple calculation goes further.</p>
<h3>The risk matrix</h3>
<p>A <strong>risk matrix</strong> combines severity and likelihood. Inlet Solvents uses an <strong>illustrative</strong> 5 × 5 matrix. A real one must be approved by your company.</p>
<table><thead><tr><th>Level</th><th>Severity</th><th>Likelihood</th></tr></thead><tbody>
<tr><td>1</td><td>Process upset only</td><td>Less than once in 10,000 years</td></tr>
<tr><td>2</td><td>First aid</td><td>Once in 1,000 to 10,000 years</td></tr>
<tr><td>3</td><td>Lost-time injury</td><td>Once in 100 to 1,000 years</td></tr>
<tr><td>4</td><td>Permanent injury or one death</td><td>Once in 10 to 100 years</td></tr>
<tr><td>5</td><td>Several deaths</td><td>More than once in 10 years</td></tr>
</tbody></table>
<p>Choose the severity and the likelihood separately. The team then multiplies the two levels: 1 to 4 is low, 5 to 9 is medium, 10 or more is high. The score only sorts scenarios. A score of 8 is not "twice" a 4.</p>
<h3>When the matrix is too coarse</h3>
<p>For a severe scenario, <strong>layer of protection analysis (LOPA)</strong> estimates the frequency:</p>
\[ f = f_{\text{IE}} \times P_{\text{mod}} \times \text{PFD}_1 \times \text{PFD}_2 \]
<p>Here \( f_{\text{IE}} \) is how often the first failure happens per year, and \( P_{\text{mod}} \) is the chance that it leads to the harm, such as the chance of ignition. <strong>PFD</strong> is the probability of failure on demand: the chance that a layer does not work when needed.</p>
<h3>The overfill at Inlet Solvents</h3>
<p>The tank level control fails and T-201 overflows. The team uses these <strong>illustrative</strong> values: control loop failure 0.1 per year; ignition 0.3; a person exposed 1; planned independent alarm with operator response, PFD 0.1; overflow line to a closed drain tank, PFD 0.1.</p>
\[ f = 0.1 \times 0.3 \times 1 \times 0.1 \times 0.1 = 3 \times 10^{-4} \text{ per year} \]
<p>That is about once in 3,333 years. It sounds rare. But the company's illustrative target for a possible death is once in 100,000 years, or \( 1 \times 10^{-5} \) per year:</p>
\[ \frac{3 \times 10^{-4}}{1 \times 10^{-5}} = 30 \]
<p>The scenario needs about 30 times more risk reduction, even with the planned alarm. Compare the matrix. Today only the overflow line counts, so the event is expected about once in 333 years: 4 × 3 = 12, high. With the planned alarm it becomes 4 × 2 = 8, medium. Medium may look good enough, but the calculation still shows a gap of 30. This matrix is also less strict than the LOPA target: one death less than once in 10,000 years scores only 4, low. A company must set its matrix and its LOPA targets so that they agree. Module 3 shows how to close the gap. Try the numbers in the lab after this lesson.</p>
""", ["A matrix sorts scenarios; it does not prove that a risk is acceptable.",
      "LOPA multiplies the starting frequency by the chance that each layer fails.",
      "Compare the result with a target your company has set and approved."],
 "Find your company's risk matrix. Check whether each likelihood level is defined with a frequency. If it only uses words such as \"unlikely\", ask two colleagues what the word means and compare.",
 "A control failure happens 0.1 times a year. One independent layer has a PFD of 0.1, and no other factor applies. What is the event frequency?",
 ["0.01 per year", "0.2 per year, because the two values are added", "0.1 per year, because the layer has no effect", "1 per year, because the values cancel out"], 0,
 "Multiply: 0.1 × 0.1 = 0.01 per year, or about once in 100 years."),
]

M3 = [
step("Worked node 1: the new feed tank", 8, r"""
<p>Now we put the method to work. The Inlet Solvents team starts with Node 1, the new feed tank T-201.</p>
<h3>Design intent</h3>
<p><em>Receive up to 12 m³/h of used solvent from the crude tank through valve LV-201, and hold it in T-201 between 1.0 m and 3.0 m deep, at close to atmospheric pressure, under nitrogen.</em> The nitrogen keeps air out, so that there is too little oxygen for the vapour space to burn. Transmitter LT-201 measures the level, and controller LIC-201 moves the valve. The tank is 3.5 m in diameter, with an overflow line 3.8 m above the floor. A liquid seal in that line keeps the nitrogen in.</p>
<h3>Part of the worksheet</h3>
<table><thead><tr><th>Deviation and cause</th><th>Consequence</th><th>Safeguards</th><th>Action</th></tr></thead><tbody>
<tr><td>More level: LT-201 reads low, so LV-201 stays open</td><td>Tank overfills, solvent spills and ignites, possible death</td><td>Overflow line to closed drain. Alarm LAH-201: no credit, same transmitter</td><td>1: add alarm LAH-202 with its own transmitter and annunciator. 2: send to LOPA</td></tr>
<tr><td>Less level: supply stops while P-201 runs</td><td>Pump runs dry, seal fails, leak and fire</td><td>Low-level alarm LAL-201</td><td>3: stop P-201 automatically on low level</td></tr>
<tr><td>Less pressure: nitrogen regulator fails closed during pump-out</td><td>Vacuum damages the tank; air enters and the vapour space can burn</td><td>Pressure-vacuum vent: prevents collapse, but lets air in</td><td>4: confirm vent size for the highest pump-out rate, and add a low-pressure alarm and pump stop to keep air out</td></tr>
<tr><td>Other than: acetone delivered as toluene</td><td>Lower-boiling solvent reaches the hot preheater</td><td>Supplier paperwork</td><td>5: test a sample before unloading</td></tr>
</tbody></table>
<h3>Is there time to act?</h3>
<p>An alarm helps only if the operator has time to respond. LAH-202 is set at 3.2 m, which is 0.6 m below the overflow. The team assumes full inflow and nothing pumped out, the cautious case:</p>
\[ V = \frac{\pi \times 3.5^2}{4} \times 0.6 = 5.8 \text{ m}^3 \qquad t = \frac{5.8}{12} \times 60 = 29 \text{ minutes} \]
<p>The operator must notice the alarm, understand it, walk to the tank and close a hand valve. In a timed walk this took 9 minutes. One LOPA training guide asks for about 20 minutes, so 29 minutes looks workable. Your company's rule may differ, so check it.</p>
<h3>What the node teaches</h3>
<p>Both level alarms show the same tank. Only LAH-202 helps when LT-201 has failed. But LAL-201 does count in the second row, because the cause there is lost supply, not a bad transmitter. <strong>Judge each safeguard against each cause.</strong></p>
<h3>What this short table leaves out</h3>
<p>A real study would cover many more scenarios. Three are too serious to leave unnamed:</p>
<ul><li><strong>Static electricity.</strong> Flowing toluene builds up charge, and a spark can ignite vapour. Bonding and grounding may not be enough. Filling speed, no splashing and nitrogen also matter.</li>
<li><strong>Nitrogen.</strong> It has no smell, and it can kill a person who leans into an opening or enters the tank. Follow confined space rules and procedures.</li>
<li><strong>More pressure.</strong> The nitrogen regulator fails open or the vent blocks, and the tank can rupture.</li></ul>
<h3>Sources</h3>
<ul class="sources">
<li>Kenexis, <a href="https://engineering.purdue.edu/P2SAC/presentations/documents/12.23.lopa" rel="noopener">Layer of Protection Analysis (LOPA) Participant Training</a>, hosted by Purdue University (alarm response time guide)</li>
<li>U.S. Chemical Safety Board (2008), <a href="https://www.csb.gov/assets/1/20/CSB_Study_Barton_Final.pdf?13738" rel="noopener">Static Spark Ignites Explosion Inside Flammable Liquid Storage Tank (Barton Solvents)</a></li>
<li>U.S. Chemical Safety Board (2003), <a href="https://www.csb.gov/assets/1/20/sb-nitrogen-6-11-03.pdf?13883" rel="noopener">Hazards of Nitrogen Asphyxiation</a></li>
</ul>
""", ["One device can be a good safeguard for one cause and useless for another.",
      "Calculate the time between the alarm and the event, using the cautious case.",
      "Record the safeguards you reject, with the reason."],
 "Pick one tank with a high-level alarm. Calculate the minutes from the alarm to overflow at full inflow with no outflow. Then time a walk from the control room to the valve.",
 "In row 1, why does the team give no credit to alarm LAH-201?",
 ["It reads LT-201, the transmitter whose failure starts the event", "It is set too close to the overflow line to give enough time", "Alarms may never be counted as safeguards in a HAZOP", "The operator has not yet been trained to respond to it"], 0,
 "If LT-201 reads low, the controller and LAH-201 are both misled. One fault removes both."),

step("Worked node 2: the pump and preheater", 8, r"""
<p>Node 2 adds pressure, heat and a hot column downstream. The questions are the same, but the answers are less obvious.</p>
<h3>Design intent</h3>
<p><em>Pump 4 m³/h of solvent from T-201 through the tubes of E-201, heat it from 20 °C to 85 °C with 3 barg steam, and deliver it through flow valve FV-201 to column C-201.</em> Two facts matter. Steam at 3 barg condenses at about 144 °C. Pure toluene boils at about 111 °C at atmospheric pressure; used solvent with lighter liquids in it can boil sooner. So the steam is hot enough to boil the solvent if the flow stops.</p>
<h3>Part of the worksheet</h3>
<table><thead><tr><th>Deviation and cause</th><th>Consequence</th><th>Safeguards</th><th>Action</th></tr></thead><tbody>
<tr><td>No flow: FV-201 fails closed; pump and steam stay on</td><td>Pump overheats and its seal leaks; trapped solvent expands, then can boil; pressure rises quickly</td><td>Low-flow alarm FAL-201; relief valve PSV-201, size not confirmed</td><td>6: trip the pump and steam on low flow. 7: confirm PSV-201 for heated, blocked-in liquid and for boiling, and that it discharges to a safe place</td></tr>
<tr><td>More temperature: steam valve TV-201 sticks open</td><td>Solvent boils, pressure surge in the column</td><td>High-temperature alarm TAH-201: useful, no LOPA credit</td><td>8: add an independent high-temperature trip that closes a separate steam valve</td></tr>
<tr><td>Reverse flow: P-201 trips</td><td>Hot column liquid flows back and warms T-201</td><td>One check valve, not in any inspection plan</td><td>9: add the check valve to the inspection plan and study a reverse-flow trip</td></tr>
<tr><td>As well as: water layer in T-201 reaches the pump</td><td>Water meets hot liquid in the column and flashes to steam; pressure surge</td><td>Column relief valve</td><td>10: drain and check for water before each start; confirm the column relief covers this case</td></tr>
</tbody></table>
<h3>A closer look at TAH-201</h3>
<p>TV-201 is stuck, but the temperature transmitter works. So TAH-201 will sound, and it is a real safeguard. The team records it. Still, the alarm uses the same transmitter and control system as the temperature loop. The team therefore claims no LOPA credit without a detailed review. This is the cautious choice.</p>
<h3>"As well as" earned its place</h3>
<p>Nobody expected to discuss water. The guideword raised it, and a senior operator remembered a water slug that shook the old column. That memory was in no document. This is why experienced operators must be in the room.</p>
<h3>Compare with another heater</h3>
<p>The Chmltech article <a href="../post/a-worked-hazop-the-feed-heater-node-by-node.html">A worked HAZOP: the feed heater, node by node</a> studies a different heater, which feeds a reactor. The method is the same, but the hazards are not.</p>
<p>These tables are shortened teaching examples. One missing row matters for every steam heater: a <strong>tube leak</strong>. If the steam pressure is higher, steam and water enter the solvent and the hot column. If the solvent pressure is higher, flammable solvent enters the condensate and can travel to the boiler. A real study covers this, more causes and all equipment, including where each relief valve discharges.</p>
""", ["Compare the hottest utility with the boiling point of the process fluid.",
      "Record a useful safeguard even when it earns no LOPA credit.",
      "Guidewords such as As well as bring out what experienced operators know."],
 "For one heater at your site, write the highest temperature its heating side can reach and the boiling point of its process fluid. What happens if the process flow stops?",
 "Flow through E-201 stops while 3 barg steam stays on. Why is this serious?",
 ["Steam at 144 °C can boil the trapped solvent and raise the pressure", "The steam cools to 85 °C and then condenses inside the tubes", "The solvent freezes when it stops moving through the tubes", "The column loses feed, which is the most dangerous outcome"], 0,
 "The steam is hotter than the boiling point of toluene. Trapped solvent expands and can boil, so pressure rises. Less feed to the column is mainly an operating problem."),

step("Independent layers and closing the LOPA gap", 9, r"""
<p>Lesson 8 found that the overfill scenario needs 30 times more risk reduction. This lesson explains which layers may be counted and how the team closes the gap.</p>
<h3>What earns credit</h3>
<p>A safeguard is anything that helps. An <strong>independent protection layer (IPL)</strong> must pass a harder test:</p>
<ul><li><strong>Effective:</strong> it can stop this scenario by itself, and in time.</li>
<li><strong>Independent:</strong> it does not depend on the cause or on any other layer you count.</li>
<li><strong>Auditable:</strong> it can be tested, and there are records to prove it.</li></ul>
<p>Every IPL is a safeguard. Many safeguards are not IPLs. Do not claim too much. An alarm with an operator, or a layer in the ordinary control system, is normally given a PFD no better than 0.1. A control loop that starts the event earns nothing in that scenario.</p>
<h3>Testing the overfill layers</h3>
<table><thead><tr><th>Safeguard</th><th>Counted?</th><th>Reason</th></tr></thead><tbody>
<tr><td>LAH-201</td><td>No</td><td>Same transmitter as the cause</td></tr>
<tr><td>LAH-202 and operator</td><td>Yes, PFD 0.1</td><td>Own transmitter and annunciator in a control room that is always staffed, 29 minutes, written response, tested</td></tr>
<tr><td>Overflow line</td><td>Yes, PFD 0.1</td><td>Sized for full inflow; checked for blockage; the drain tank can hold all the solvent left in the supply batch, so nobody has to act</td></tr>
<tr><td>Dike</td><td>No</td><td>Limits the spill, but does not prevent a fire inside it</td></tr>
</tbody></table>
<p>The drain tank matters. If it could fill before someone stopped the flow, the overflow line would only buy time. It would then depend on the same operator as LAH-202 and earn no credit of its own.</p>
<p>The team also set the chance that a person is exposed at 1. The alarm sends an operator to the tank, so someone probably will be there.</p>
<h3>Closing the gap</h3>
<p>One option is an automatic trip, called a <strong>safety instrumented function (SIF)</strong>. It has its own level sensor, logic and shutoff valve. A gap of 30 means its PFD must be 1/30 = 0.033 or lower. A <strong>safety integrity level (SIL)</strong> is a band of performance. For functions needed once a year or less, SIL 1 covers risk reduction above 10 and up to 100 times, and SIL 2 above 100 and up to 1,000.</p>
<p>So the trip falls in the SIL 1 band. But "SIL 1" alone is not enough: a SIL 1 trip that reduces risk 12 times would leave a gap. The specification must say <strong>at least 30</strong>. With an illustrative PFD of 0.02 (50 times):</p>
\[ f = 3 \times 10^{-4} \times 0.02 = 6 \times 10^{-6} \text{ per year} \]
<p>This is below the target of \( 1 \times 10^{-5} \). First, though, ask whether design can remove the scenario, for example with a supply batch too small to overfill the tank.</p>
<h3>Handle the numbers with care</h3>
<p>All values here are illustrative. Published guides give similar round numbers, but your company must justify its own. Qualified people must do a real LOPA and design a SIF, commonly to IEC 61511, which also has a Canadian adoption.</p>
<h3>Sources</h3>
<ul class="sources">
<li>CCPS (2015), <a href="https://www.wiley-vch.de/en/areas-interest/engineering/guidelines-for-initiating-events-and-independent-protection-layers-in-layer-of-protection-analysis-978-0-470-34385-2" rel="noopener">Guidelines for Initiating Events and Independent Protection Layers in Layer of Protection Analysis</a>, Wiley</li>
<li>University of Michigan, <a href="https://safeche.engin.umich.edu/tutorials/lopa-tutorial" rel="noopener">Layers of Protection (LOPA) tutorial</a></li>
<li>IEC, <a href="https://webstore.iec.ch/publication/61289" rel="noopener">IEC 61511-1:2016+AMD1:2017, Safety instrumented systems for the process industry sector</a></li>
<li>PR electronics, <a href="https://www.prelectronics.com/media/vzfoubbd/sil-poster-a1-2307.pdf" rel="noopener">SIL poster</a> (PFD and risk reduction bands)</li>
</ul>
""", ["An independent protection layer must be effective, independent and auditable.",
      "State the risk reduction needed, not only the SIL band.",
      "Look for a design change that removes the scenario before adding a trip."],
 "Choose one severe scenario. List its safeguards and test each one with the three questions: effective, independent, auditable. How many pass all three?",
 "A LOPA shows a gap of 30. A supplier offers a \"SIL 1\" trip with a PFD of 0.08. Is it enough?",
 ["No; it reduces risk only 12.5 times", "Yes; any SIL 1 trip covers every gap up to 100 times", "Yes; 0.08 is lower than 0.1, so the target is met", "No; only a SIL 3 trip may be used with flammable liquids"], 0,
 "1 ÷ 0.08 = 12.5, which is less than 30. The PFD must be 0.033 or lower."),

step("Roles and running a good session", 7, r"""
<p>A HAZOP is teamwork on a schedule. The method gives structure, but the people in the room decide whether it finds anything.</p>
<h3>Who should be there</h3>
<table><thead><tr><th>Role</th><th>What they bring</th></tr></thead><tbody>
<tr><td>Facilitator (study leader)</td><td>Knows the method, controls the pace, stays neutral. Trained, experienced and not the designer</td></tr>
<tr><td>Scribe (recorder)</td><td>Writes the worksheet live, where everyone can see it</td></tr>
<tr><td>Process engineer</td><td>Design intent, limits and calculations</td></tr>
<tr><td>Operator</td><td>How the plant really runs, by day and by night</td></tr>
<tr><td>Instrument and control engineer</td><td>How valves, transmitters and trips fail</td></tr>
<tr><td>Maintenance or mechanical</td><td>Equipment limits, isolation, inspection</td></tr>
</tbody></table>
<p>Bring in specialists, such as a relief or corrosion expert, when a node needs them. One article on common mistakes suggests about five to seven members, plus the facilitator and scribe. In a small company one person may cover two technical roles. The facilitator should not also be the scribe, the designer or the person who will pay for the actions.</p>
<h3>A good rhythm</h3>
<ol><li>The process engineer explains the node and its design intent.</li>
<li>The facilitator names a deviation.</li>
<li>The team lists causes, then consequences, then safeguards.</li>
<li>The team ranks the risk and agrees on an action, if one is needed.</li>
<li>The scribe reads the line back before the team moves on.</li></ol>
<h3>Keep the discussion open</h3>
<p>Ask the operator first and the manager last. People rarely contradict their boss. Watch for phrases such as "that can't happen" and "we have always done it this way". Reply with a question: "What stops it?"</p>
<p>Stop when the team is tired. If the schedule slips, add a session. Do not skip the last node.</p>
<h3>At Inlet Solvents</h3>
<p>The company hired an outside facilitator, because nobody on staff was qualified. In the first hour, the design contractor answered every question. The facilitator turned to Marco, the night operator, and asked how he would know that LV-201 was stuck. Marco said he would not, because the tank gauge cannot be seen from the control room. That answer became part of action 1.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Trujillo, A., Kessler, W. S. and Gaither, R. L. (2015), <a href="https://www.chemengonline.com/common-mistakes-conducting-hazop-avoid/" rel="noopener">Common mistakes when conducting a HAZOP and how to avoid them</a>, <em>Chemical Engineering</em></li>
</ul>
""", ["The facilitator must know the method and must not be the designer.",
      "An experienced operator is essential; ask them first.",
      "Read each line back, and add a session if time runs short."],
 "Write the names of the people you would invite to a HAZOP of one unit at your site, one for each role. Mark any role you cannot fill from your own staff.",
 "Two hours from the end of the last session, one node remains and the team is tired. What should the facilitator do?",
 ["Schedule another session for the node", "Finish it quickly, using the main guidewords only", "Ask the designer to complete that node alone overnight", "Copy the lines from a similar node and adjust the tags"], 0,
 "A rushed or copied node gives false confidence. Another session costs less than a missed hazard."),
]

M4 = [
step("Closing out the actions", 7, r"""
<p>The HAZOP report does not make the plant safer. The completed actions do. This lesson covers the months after the meeting.</p>
<h3>Give every action four things</h3>
<ul><li>One named <strong>owner</strong>, not a department.</li>
<li>A <strong>due date</strong>, tied to a project step such as "before solvent is introduced".</li>
<li>A <strong>priority</strong>, based on the risk.</li>
<li>The <strong>proof</strong> needed to close it: a drawing, a calculation, a test record.</li></ul>
<h3>Three honest ways to close</h3>
<ol><li><strong>Done as written</strong>, with proof attached.</li>
<li><strong>Done another way</strong> that gives equal or better protection. A competent reviewer agrees in writing.</li>
<li><strong>Rejected</strong>, with a technical reason, approved by someone with the authority to accept the risk.</li></ol>
<p>"Too expensive" is not a technical reason. "The hazard was removed by a design change" is. Silence is not a way to close an action. "Planned" and "ordered" are not closed either.</p>
<h3>Check that the fix is not a new problem</h3>
<p>Action 6 at Inlet Solvents trips the pump and the steam on low flow. How does the pump start, when the flow is zero? The control engineer added a short start-up timer, and the team reviewed the start-up steps again. Changes made after a HAZOP need a review of their own.</p>
<h3>Ready to start?</h3>
<p>Before hazardous material enters, do a <strong>pre-startup safety review</strong>. It checks that the equipment was built as designed, procedures are ready, people are trained and the required actions are closed. If an action is still open, a manager with the authority must decide in writing whether starting is safe, and with what temporary protection. If the answer is unclear, do not start.</p>
<p>At Inlet Solvents, 10 actions came from the two worked nodes. Dana lists 8 as "before start-up" and 2 as follow-up. Every Monday she asks three questions: What closed? What is late? What is blocked?</p>
<h3>Sources</h3>
<ul class="sources">
<li>U.S. OSHA, <a href="https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119" rel="noopener">29 CFR 1910.119, Process safety management</a> (a U.S. rule, used here only as a reference for tracking actions and pre-startup review)</li>
</ul>
""", ["Each action needs one owner, a due date, a priority and proof of completion.",
      "Reject an action only with a technical reason and the right approval.",
      "Do a pre-startup safety review before hazardous material enters."],
 "Open the action list from your last safety review. Count the actions with a named owner, a date and proof. Choose the oldest open one and decide its next step today.",
 "A trip valve recommended by the HAZOP is on order and will arrive after start-up. How should the action be recorded?",
 ["Open, with a decision on whether start-up is safe", "Closed, because the purchase order has been issued", "Closed, with a note to install the valve when it arrives", "Rejected, because the valve will miss the start-up date"], 0,
 "An order is not protection. The action stays open, and the right manager must decide in writing about starting."),

step("Management of change and revalidation", 8, r"""
<p>A HAZOP describes the plant on one date. After that date the plant changes. Two habits keep the study true: management of change and revalidation.</p>
<h3>Flixborough, 1974</h3>
<p>At Flixborough in England, a cracked reactor was removed and a temporary bypass pipe was fitted so that production could go on. Nobody made a full assessment or a drawing of the bypass. On June 1, 1974 it ruptured. The cloud of cyclohexane exploded, and 28 workers were killed. The case is still a standard lesson about temporary changes.</p>
<h3>What management of change does</h3>
<p><strong>Management of change (MOC)</strong> is a review <em>before</em> a change is made. The key test is whether it is a <strong>replacement in kind</strong>: the new item meets the same design specification as the old one. If yes, normal maintenance applies. If not, use MOC. Common examples:</p>
<ul><li>A larger pump impeller or a different valve type.</li>
<li>A new alarm or trip setting.</li>
<li>A different solvent, supplier grade or cleaning chemical.</li>
<li>Any bypass of a safety device, even for one shift.</li>
<li>Fewer operators on a shift.</li></ul>
<h3>Link the MOC to the HAZOP</h3>
<p>For each change, ask: which node is affected? Which causes, consequences or safeguards change? Six months after start-up, Inlet Solvents wants to raise the fill rate from 12 to 20 m³/h. The review recalculates the time between the alarm and overflow:</p>
\[ t = \frac{5.8 \text{ m}^3}{20 \text{ m}^3/\text{h}} \times 60 = 17 \text{ minutes} \]
<p>The operator now has 17 minutes instead of 29, and the overflow line was sized for 12 m³/h. One small request weakens two layers. The company keeps 12 m³/h until it has a better design. Temporary changes also need an end date and a person who will remove them.</p>
<h3>Revalidation</h3>
<p>Many small changes can add up. <strong>Revalidation</strong> is a planned review of the whole study against the current plant, its incidents and its MOC records. The U.S. OSHA rule requires it at least every five years for the plants it covers. In Canada, check CSA Z767, your permits and your company standard for the interval that applies. Do it sooner after a serious incident or a large change.</p>
<p>For a one-page MOC form, read <a href="../post/management-of-change-for-small-plants.html">Management of change for small plants</a>.</p>
<h3>Sources</h3>
<ul class="sources">
<li>UK Health and Safety Executive, <a href="https://www.hse.gov.uk/Comah/sragtech/caseflixboroug74.htm" rel="noopener">Flixborough (Nypro UK) Explosion 1st June 1974</a></li>
<li>U.S. OSHA, <a href="https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119" rel="noopener">29 CFR 1910.119</a> (U.S. reference only)</li>
</ul>
""", ["Anything that is not a replacement in kind needs a review before the change.",
      "Ask which causes, consequences and safeguards in the HAZOP the change affects.",
      "Revalidate the whole study at a set interval, and sooner after a serious event."],
 "Think of the last three changes made in your plant. For each, decide whether it was a replacement in kind. If not, find the MOC record.",
 "Which of these is a replacement in kind?",
 ["A valve that meets the same specification, from a new batch", "A pump of the same make with a larger impeller for more flow", "A temporary hose fitted for one shift while a pipe is repaired", "A higher alarm setting, chosen to stop nuisance alarms at night"], 0,
 "It meets the same design specification. The other three change capacity, equipment or a safeguard."),

step("Common HAZOP mistakes", 7, r"""
<p>Most HAZOP mistakes are ordinary: too little time, old drawings, vague words. Knowing them helps you to notice them in the room.</p>
<h3>Before the meeting</h3>
<ul><li><strong>Old drawings.</strong> The team studies a plant that no longer exists. Walk the lines first.</li>
<li><strong>The wrong people.</strong> No operator, or six people from one discipline.</li>
<li><strong>Starting too early.</strong> The design is still moving, so the study is out of date before it is finished.</li>
<li><strong>Starting too late.</strong> The equipment is bought, and nobody wants to hear about a design change.</li></ul>
<h3>During the meeting</h3>
<ul><li><strong>Counting the same thing twice.</strong> A control loop and its own alarm are listed as two protections against a failed transmitter.</li>
<li><strong>Hiding the severity.</strong> The team records the consequence with the safeguards already working.</li>
<li><strong>Dismissing with experience.</strong> "It has never happened in 20 years" sounds convincing. But an event with a frequency of once in 100 years has about an 82% chance of not happening in any 20-year period. Twenty quiet years prove little.</li>
<li><strong>Copying.</strong> Text from an older study is pasted in without discussion.</li>
<li><strong>Designing in the room.</strong> Two engineers sketch a new trip while five people wait.</li>
<li><strong>Studying only normal operation.</strong> Start-up, shutdown, cleaning and loss of power need their own questions.</li></ul>
<h3>After the meeting</h3>
<ul><li><strong>Vague actions</strong> that begin with "consider" or "review" and never say what for.</li>
<li><strong>Too many actions.</strong> If every line has an action, the important ones get lost.</li>
<li><strong>Filing the report.</strong> The operators never hear what was found.</li></ul>
<h3>A quick quality check</h3>
<p>Take five lines from the worksheet at random and ask:</p>
<ol><li>Is the cause a specific failure?</li>
<li>Does the consequence say who could be hurt, with no safeguard working?</li>
<li>Does each safeguard still work after that cause?</li>
<li>Could a stranger complete the action?</li></ol>
<p>Dana did this with the first draft from session 1. Two of the five lines failed question 3. The facilitator took both back to the team, and the worksheet was corrected.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Trujillo, A., Kessler, W. S. and Gaither, R. L. (2015), <a href="https://www.chemengonline.com/common-mistakes-conducting-hazop-avoid/" rel="noopener">Common mistakes when conducting a HAZOP and how to avoid them</a>, <em>Chemical Engineering</em></li>
</ul>
""", ["Old drawings and missing operators weaken a study before it starts.",
      "Years without an event do not prove that a severe event is unlikely enough.",
      "Check a random sample of lines with four simple questions."],
 "Take five lines from any hazard study at your site and apply the four questions. Note which question fails most often and share it with the team.",
 "A manager says, \"We have run 20 years without an overfill, so remove the scenario.\" What is the best reply?",
 ["Keep it; 20 quiet years say little about a rare event", "Remove it, but raise the likelihood of the similar scenarios", "Remove it; local experience is better than a guideword list", "Keep it only if another plant has had the same event recently"], 0,
 "Rare events are usually absent from one site's history. Judge the causes and safeguards instead."),

step("Your one-page HAZOP preparation plan", 7, r"""
<p>This last lesson turns the course into one page that you can use. Fill it in for a real unit, then review it with a qualified facilitator.</p>
<h3>The plan</h3>
<table><thead><tr><th>Item</th><th>Inlet Solvents example</th><th>Your unit</th></tr></thead><tbody>
<tr><td>Unit and reason for the study</td><td>New feed tank, pump and preheater, before start-up</td><td>&nbsp;</td></tr>
<tr><td>Method, and why</td><td>HAZOP: flammable liquid, firm P&amp;IDs. LOPA for severe scenarios</td><td>&nbsp;</td></tr>
<tr><td>Scope and what is excluded</td><td>T-201 to column inlet. Existing column internals excluded</td><td>&nbsp;</td></tr>
<tr><td>Drawings and revision; who walked the lines</td><td>Two P&amp;IDs, Rev B; Marco and the contractor</td><td>&nbsp;</td></tr>
<tr><td>Missing documents and dates</td><td>Preheater relief study, due before session 3</td><td>&nbsp;</td></tr>
<tr><td>Nodes and design intent</td><td>4 nodes, each with flows, pressures and temperatures</td><td>&nbsp;</td></tr>
<tr><td>Team and facilitator</td><td>Outside facilitator, scribe, process, controls, maintenance, night operator</td><td>&nbsp;</td></tr>
<tr><td>Risk matrix and LOPA target; who approved them</td><td>Company 5 × 5 matrix, signed by the owner</td><td>&nbsp;</td></tr>
<tr><td>Sessions</td><td>3 half days of 4 hours</td><td>&nbsp;</td></tr>
<tr><td>Codes and regulators to check</td><td>CSA Z767, WorkSafeBC, Technical Safety BC, fire code</td><td>&nbsp;</td></tr>
<tr><td>Action tracking and start-up decision</td><td>Dana tracks weekly; the owner signs the start-up decision</td><td>&nbsp;</td></tr>
</tbody></table>
<h3>How to use it</h3>
<p>Fill in what you know in 30 minutes. The empty boxes are your to-do list. Start with the drawings and the facilitator, because both take the longest to arrange. Do not set a date for the first session until the drawings are checked.</p>
<h3>What this course does not do</h3>
<p>You can now prepare for a HAZOP, take part in one and ask better questions about safeguards. <strong>This course does not qualify you, or anyone, to lead a HAZOP or a LOPA, to set a SIL or to approve a design.</strong> Use a trained and experienced facilitator, qualified engineers, the codes that apply and your employer's procedures. All failure rates and probabilities in the example were illustrative. Do not copy them into a real study.</p>
<h3>Where to go next</h3>
<ul><li><strong>FEED and Process Design Fundamentals:</strong> how the P&amp;IDs and design basis are created.</li>
<li><strong>Equipment Sizing for Process Engineers:</strong> how pumps, exchangers and vessels are sized.</li>
<li><strong>Root Cause Analysis and Problem Solving:</strong> how to learn from an event after it happens.</li></ul>
<p>The free <a href="../exams/process-chemeng/HAZOP_Analysis_150Q_Exam.html">HAZOP Analysis practice exam</a> gives you 150 more questions.</p>
""", ["One page can show whether you are ready to start a HAZOP.",
      "The empty boxes are your to-do list; begin with drawings and the facilitator.",
      "Real studies need qualified people, current codes and your own justified data."],
 "Fill in the third column for one real unit. Then ask an operator and an engineer to each find one thing you missed.",
 "You have filled in the plan for your unit. What is the right next step?",
 ["Review it with a qualified facilitator and fill the gaps", "Lead the HAZOP yourself, using the plan as the worksheet", "Send the plan to the regulator as the completed hazard study", "Start the sessions now, and check the drawings as you go"], 0,
 "The plan prepares a study. A trained, experienced facilitator should lead it, with checked drawings."),
]

SCEN = dict(
 start="drawings",
 curve_title="Projected risk control after start-up", curve_from_start=True, curve_start="start", curve_you="Your projected risk control", curve_ref="A well-run study and close-out",
 outcome_label="Outcome · 12 weeks after start-up",
 meters=[dict(key="adoption", label="Risk control", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "drawings": dict(week="Week −10", title="The drawings are not ready",
   text="The HAZOP starts on Monday. On Friday, Marco, the night operator, walks the lines and finds two valves that are not on the P&ID. The facilitator is booked and paid for.",
   choices=[
    dict(label="Start on Monday. Give the team Marco's notes and correct the drawing after the study.", next="team", fx=dict(adoption=-7, trust=-4),
         why="The team keeps switching between the drawing and the notes. It misses that one of the valves can isolate the relief valve."),
    dict(label="Move the first session by three days, correct the P&ID and issue it as a new revision.", next="team", fx=dict(adoption=10, trust=7),
         why="Three days are lost, but everyone studies the real plant. The hidden valve is found and discussed."),
    dict(label="Start on Monday, but leave the two valves out of scope because they are small.", next="team", fx=dict(adoption=-10, trust=-6),
         why="Small valves can isolate large safeguards. Leaving them out hides the hazard, and Marco stops reporting differences."),
   ]),
  "team": dict(week="Week −9", title="Who is in the room",
   text="Production is short of people. The shift supervisor asks whether Marco really needs to attend three half-day sessions.",
   choices=[
    dict(label="Pay overtime to cover Marco's shifts so that he attends all three sessions.", next="alarm", fx=dict(adoption=10, trust=9),
         why="Marco raises the water slug and the gauge nobody can see from the control room. Neither was in a document."),
    dict(label="Let Marco send his comments by email before each session.", next="alarm", fx=dict(adoption=-5, trust=-5),
         why="Comments on paper cannot answer follow-up questions. The team guesses how the night shift works."),
    dict(label="Ask the design contractor to represent operations as well, since they wrote the procedure.", next="alarm", fx=dict(adoption=-9, trust=-7),
         why="The designer describes how the plant should run, not how it does run, and is also defending the design."),
   ]),
  "alarm": dict(week="Week −8", title="Two alarms on one tank",
   text="For the overfill of T-201, the worksheet lists the level controller, alarm LAH-201 on the same transmitter, and the overflow line. The cause is a failed transmitter. The contractor says three safeguards are plenty.",
   choices=[
    dict(label="Accept the three safeguards. The scenario has never happened at this site.", next="actions", fx=dict(adoption=-10, trust=-5),
         why="The failed transmitter defeats both the controller and the alarm. Only the overflow line is left, and the record hides it."),
    dict(label="Keep the alarm, but ask for it to be tested twice as often.", next="actions", fx=dict(adoption=-4, trust=0),
         why="More tests find failures sooner, but the alarm still fails at the same moment as the controller."),
    dict(label="Give no credit to LAH-201, recommend an independent alarm, and send the scenario to LOPA.", next="actions", fx=dict(adoption=11, trust=6),
         why="The record now shows the real protection. The LOPA finds the gap of 30, and an independent trip is specified."),
   ]),
  "actions": dict(week="Week −1", title="Start-up is next week",
   text="Eight actions are marked \"before start-up\". Seven are closed with proof. The last is the LOPA action: its high-level trip has arrived but is not yet tested. A customer is waiting for product.",
   choices=[
    dict(label="Start up on time, and test the trip in the first week of operation.", next="bypass", fx=dict(adoption=-10, trust=-7),
         why="An untested trip earns no credit. The plant starts with the gap that the LOPA found."),
    dict(label="Delay by four days, test the trip from sensor to valve, and then sign the pre-startup review.", next="bypass", fx=dict(adoption=11, trust=8),
         why="The test finds the shutoff valve wired the wrong way. It is corrected before solvent enters, and the customer accepts the new date."),
    dict(label="Mark the action closed, because the trip is installed, and start up on time.", next="bypass", fx=dict(adoption=-12, trust=-10),
         why="Installed is not the same as working. The false record also tells the team that closing actions is only paperwork."),
   ]),
  "bypass": dict(week="Week +6", title="A trip that annoys everyone",
   text="The low-flow trip has stopped the pump four times this week. No real low flow was found. The supervisor wants to bypass it until the technician returns in ten days.",
   choices=[
    dict(label="Use the MOC process: stop the feed or set approved temporary protection, and call in a technician now.", next=None, fx=dict(adoption=10, trust=7),
         why="The change is reviewed, has an end date and keeps protection in place. The technician finds a loose connection the next day."),
    dict(label="Allow the bypass, and tell operators to watch the flow closely.", next=None, fx=dict(adoption=-10, trust=-5),
         why="Watching a screen for ten days is not a tested layer. The scenario that the trip covers is now open."),
    dict(label="Lower the trip setting a little so that it stops tripping.", next=None, fx=dict(adoption=-6, trust=-3),
         why="A new trip setting is a change too. Without a review, nobody knows whether the trip still acts in time."),
   ]),
 },
 endings=[
  dict(min=80, title="Risks found and controlled", text="The study matched the real plant, the overfill gap was closed before start-up, and changes now go through review. Inlet Solvents has a HAZOP that people use."),
  dict(min=55, title="Useful, with holes left", text="Several real hazards were found, but at least one layer is weaker than the records say. Look again at the choices that lowered risk control, and correct them before they line up."),
  dict(min=0, title="A report, not protection", text="There is a HAZOP report on the shelf, but the plant runs with protection that is missing, untested or shared. Try again with different choices."),
 ],
 note="A teaching simulation. The effects are illustrative, not measured, and it does not replace a real study, a qualified facilitator or your own procedures.",
)

course = dict(
 id="process-safety-and-hazop-fundamentals",
 title="Process Safety and HAZOP Fundamentals",
 tagline="An introduction: prepare for a HAZOP, take a useful part, question the safeguards and follow up the actions.",
 summary=("Learn how a HAZOP works, from nodes and guidewords to safeguards, risk ranking, a simple LOPA and closing actions, with Canadian context. "
          "This free introductory course is for engineers, supervisors and new HAZOP team members. It covers process safety and personal safety, "
          "layers of protection, how to choose a hazard identification method, HAZOP preparation, two worked nodes, independent safeguards, "
          "management of change and common mistakes. A fictional solvent recovery plant in the Vancouver area runs through every module. "
          "The course does not qualify anyone to lead a HAZOP or LOPA."),
 audience=["Process and project engineers preparing for a hazard review",
           "Operations engineers who own the safeguards after start-up",
           "Plant supervisors and operators invited to a HAZOP",
           "New HAZOP team members and scribes"],
 outcomes=["Explain hazard, scenario, risk and layers of protection",
           "Choose between HAZID, What-If, HAZOP, FMEA and LOPA",
           "Prepare documents, nodes and design intents for a HAZOP",
           "Work through a node from deviation to a clear recommendation",
           "Ask whether safeguards are independent and follow a simple LOPA example",
           "Track actions, manage changes and write a one-page HAZOP preparation plan"],
 modules=[
  dict(title="Process Safety Foundations", summary="Process and personal safety, hazard and risk, layers of protection, choosing a method and the Canadian context.", steps=M1),
  dict(title="The HAZOP Method", summary="Preparation, nodes and design intent, guidewords, causes to recommendations, and ranking risk with a matrix and a first LOPA calculation.", steps=M2),
  dict(title="Applying It to a Real System", summary="Two worked nodes, independent layers and the LOPA gap, and how to run a good session.", steps=M3),
  dict(title="Keep It Working", summary="Closing actions, management of change and revalidation, common mistakes and your one-page preparation plan.", steps=M4),
 ],
 labs=[
  dict(id="psh-which-method", type="classify", title="Which method fits?", after_step=4,
       intro="Ten situations at Inlet Solvents, the course's fictional case company. Choose the method that fits each one best, then check your answers.",
       config=dict(categories=["HAZID", "What-If", "HAZOP", "FMEA", "LOPA"], items=[
        dict(text="The new unit is only a concept. The owner wants a site-wide look at fire, traffic, neighbours and earthquake hazards.", answer=0, why="A HAZID looks at the whole site early, when there is little detail."),
        dict(text="The P&IDs for the new feed system are firm. The team wants to test every line and vessel for deviations.", answer=2, why="HAZOP applies guidewords to a firm P&ID, node by node."),
        dict(text="The HAZOP found an overfill that could kill someone. The team must decide whether the independent layers are enough.", answer=4, why="LOPA tests the protection for one severe scenario that is already identified."),
        dict(text="A supplier must show how each part of a nitrogen compressor package can fail and what happens next.", answer=3, why="FMEA works through components and their failure modes."),
        dict(text="Operators want a quick, structured review of a simple, low-risk change: moving a water hose station.", answer=1, why="What-If suits simple systems and lower-risk changes."),
        dict(text="Two possible sites for a new tank are being compared, before any piping has been designed.", answer=0, why="Site and layout choices are HAZID questions."),
        dict(text="The team needs to know what happens in the preheater circuit with no flow, reverse flow or too much heat.", answer=2, why="Guidewords applied to flow and temperature are the core of HAZOP."),
        dict(text="An engineer must work out how much risk reduction a new high-level trip has to provide.", answer=4, why="LOPA gives the risk reduction needed, which sets the target for the trip."),
        dict(text="Maintenance wants to know which parts of the control panel can fail silently, and how each failure would be noticed.", answer=3, why="Component failure modes, effects and detection are FMEA topics."),
        dict(text="A small team brainstorms questions about hand-filling drums of non-hazardous wash water: \"What if the drum tips?\"", answer=1, why="A What-If review is enough for a simple, lower-hazard task."),
       ])),
  dict(id="psh-lopa", type="calc", title="Simple LOPA calculator", after_step=8,
       intro="The starting values are the T-201 overfill from lesson 8: a mitigated frequency of 3 × 10⁻⁴ per year and a gap of 30 times. Change one value at a time. Then set the PFD of layer 3, the new trip, to 0.02 and see what happens.",
       config=dict(calc="lopa_simple", note="For learning only. All starting values are illustrative, not data for a real plant. A layer may be counted only if it is effective, independent and auditable; enter 1 for any layer that is not. A probability of 0 is counted as 1 (no credit), because no layer is perfect. The risk reduction shown is in addition to the layers you entered, and the band assumes a function needed once a year or less. Qualified people must do a real LOPA with justified data.")),
  dict(id="psh-run-study", type="scenario", title="Run the Inlet Solvents HAZOP", after_step=14,
       intro="You support Dana, the operations manager at Inlet Solvents, a fictional solvent recovery plant in the Vancouver area. Make five decisions, from the drawings to six weeks after start-up, and watch their effect on risk control and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Two kinds of safety", title="Personal safety and process safety", caption="Switch between the two sides. A site needs both, and each needs its own measures.",
       config=dict(neutral=True, left=dict(title="Personal safety", points=["Slips, cuts, falls and strains", "More frequent, usually one person hurt", "Protection: guards, gloves, safe work practices", "Measured by injury rates"]),
                   right=dict(title="Process safety", points=["Fires, explosions and toxic releases", "Rare, but many people can be hurt", "Protection: design, trips, relief, maintenance", "Measured by leaks, overdue tests and open actions"]))),
  dict(step=2, type="stack", title="Layers of protection", caption="Click each layer. Prevention comes first; the last layers only limit the harm.",
       config=dict(top_label="Harm prevented or limited", hint="Each layer should work even if the others fail.", layers=[
        dict(label="Safer design", text="Remove or reduce the hazard: a smaller tank, a less flammable solvent."),
        dict(label="Process control", text="LIC-201 keeps the tank level in its normal range."),
        dict(label="Alarm and operator", text="An alarm with a clear response and enough time to act."),
        dict(label="Automatic trip", text="A separate sensor and valve stop the feed without a person."),
        dict(label="Relief and overflow", text="A relief valve or overflow line sends material to a safe place."),
        dict(label="Containment", text="A dike limits how far a spill can spread."),
        dict(label="Emergency response", text="Alarm, evacuation, fire service and plans with neighbours.")])),
  dict(step=6, type="flow", kicker="Four nodes", title="The new feed system, divided into nodes", caption="Click each node to see its purpose. The arrows show the order of review, not the flow of liquid.",
       config=dict(steps=[dict(label="Feed tank", text="T-201 receives up to 12 m³/h of used solvent and holds it under nitrogen."),
                          dict(label="Pump and preheater", text="P-201 sends 4 m³/h through E-201, heated from 20 °C to 85 °C, to the column inlet."),
                          dict(label="Overflow and drains", text="The overflow line and drains go to a closed drain tank."),
                          dict(label="Utilities", text="Supply of steam, nitrogen, instrument air and power to the new equipment.")])),
  dict(step=7, type="cycle", title="The HAZOP loop", caption="The team repeats this loop for every deviation in a node, then moves to the next node.",
       config=dict(center="One node", stages=[
        dict(label="Deviation", text="Guideword plus parameter: more level in T-201."),
        dict(label="Causes", text="A specific failure: LT-201 reads low."),
        dict(label="Consequences", text="With no safeguard working: overflow, fire, possible death."),
        dict(label="Safeguards", text="Only what exists, and only what still works after this cause."),
        dict(label="Action", text="If protection is not enough: what, where, why and who.")])),
  dict(step=11, type="bars", title="How much risk reduction each layer gives", caption="Overfill of T-201. Total needed to reach the target: 0.03 ÷ 0.00001 = 3,000 times, or 3.5 powers of ten.",
       config=dict(unit="powers of ten", unit_one="power of ten", total=False, items=[
        dict(label="Total needed", value=3.5), dict(label="Alarm LAH-202", value=1), dict(label="Overflow line", value=1), dict(label="Gap for the trip", value=1.5, highlight=True)],
        note="Each power of ten means 10 times less often. The gap of 1.5 powers of ten is the factor of 30 in the lesson. Illustrative values, rounded.")),
  dict(step=13, type="timeline", title="From HAZOP report to start-up", caption="Click each phase. The times are an example for a small project, not a rule.",
       config=dict(phases=[dict(label="Week 1", title="Assign", items=["One owner per action", "Due date and priority", "Proof needed to close"]),
                           dict(label="Weeks 2 to 8", title="Resolve", items=["Do the design work", "Review the changes", "Update the drawings"]),
                           dict(label="Week 9", title="Verify", items=["Test alarms and trips", "Check proof for each action", "Train the operators"]),
                           dict(label="Week 10", title="Decide", items=["Pre-startup safety review", "Written decision on open actions", "Sign, then introduce solvent"])])),
 ],
 exam=[
  E("What is the main aim of process safety?", ["Keep hazardous materials and energy contained", "Reduce the number of slips, trips and falls on site", "Make sure every worker has the right protective equipment", "Keep the process running at its full design capacity"], 0, "Process safety prevents loss of containment and the fires, explosions and toxic releases that follow."),
  E("A site has a very low injury rate, but 14 relief valve tests are overdue and two trips are bypassed. What is the best conclusion?", ["Process safety may be weak despite the injury rate", "The site is safe, because injuries are the final measure", "The overdue tests matter only after a relief valve fails", "The injury rate must be wrong and should be recalculated"], 0, "Overdue tests and bypassed trips are holes in the process safety layers, and injury rates do not show them."),
  E("In the Swiss cheese idea, what is a latent condition?", ["A weakness built in earlier, waiting to matter", "A mistake made by an operator during the event", "The last safeguard that stops an accident", "A hazard that has been removed by design"], 0, "Latent conditions, such as an alarm nobody can hear, can lie hidden for years."),
  E("Which layer of protection is usually best to consider first?", ["Remove or reduce the hazard by design", "Add one more alarm for the operator", "Build a higher dike around the tank", "Improve the site's emergency response plan"], 0, "A hazard that is not there cannot fail. Inherently safer design comes first."),
  E("Why can LOPA not replace a HAZOP?", ["It tests scenarios; it does not find them", "It can be used only for pressure vessels", "It is not accepted anywhere in Canada", "It needs a larger team and more meetings than a HAZOP"], 0, "LOPA starts from a scenario that another method has already identified."),
  E("A contractor tells a BC client that a design \"meets OSHA, so nothing else is needed\". What is the best reply?", ["OSHA is a U.S. rule; check the BC requirements", "That is enough, because the OSHA rule is stricter", "That is enough if the contractor is a U.S. company", "OSHA applies in Canada to all flammable liquids"], 0, "BC sites answer to WorkSafeBC, Technical Safety BC, fire authorities and the codes adopted there."),
  E("When does a CSA standard become legally binding?", ["When a law, permit or contract requires it", "On the day that CSA Group publishes it", "When most companies in the industry use it", "Five years after its first edition is issued"], 0, "A standard is not a law by itself. A regulation, permit or contract makes it binding."),
  E("A HAZOP has 5 nodes at about 4 hours each. Sessions last 4 hours. How many sessions should be planned?", ["5", "4", "9", "20"], 0, "5 × 4 = 20 hours; 20 ÷ 4 = 5 sessions."),
  E("Which deviation comes from the guideword \"Reverse\"?", ["Column liquid flows back towards the feed tank", "The feed pump delivers twice its normal flow", "Water is carried into the column with the feed", "The wrong solvent is delivered to the tank"], 0, "Reverse means the opposite direction. The others are More, As well as and Other than."),
  E("Which entry belongs in the cause column of a worksheet?", ["Valve FV-201 fails closed", "No flow to the column", "The pump seal leaks and the solvent burns", "Low-flow alarm FAL-201"], 0, "A cause is a specific failure. The others are a deviation, a consequence and a safeguard."),
  E("Which recommendation is written best?", ["Add a low-flow trip on P-201 to prevent overheating", "Consider improvements to the feed pump protection", "Operations to be more careful when starting the pump", "Review the pump and take any action that is necessary"], 0, "It says what, where and why, so an owner can complete it and prove it."),
  E("On the course's illustrative matrix, a scenario has severity 4 and likelihood 3. What is its rank?", ["High, score 12", "Medium, score 7", "Medium, score 12", "Low, score 1"], 0, "4 × 3 = 12, and 10 or more is high."),
  E("A tank has 5 m³ of space between the alarm level and the overflow. It fills at 10 m³/h with no outflow. How long does the operator have?", ["30 minutes", "50 minutes", "2 hours", "15 minutes"], 0, "5 ÷ 10 = 0.5 hours, or 30 minutes."),
  E("An initiating event happens 0.05 times a year. Two independent layers each have a PFD of 0.1, and no other factor applies. The target is 0.00001 per year. How much more risk reduction is needed?", ["50 times", "5 times", "500 times", "None; the target is met"], 0, "0.05 × 0.1 × 0.1 = 0.0005 per year; 0.0005 ÷ 0.00001 = 50."),
  E("A trip has a PFD of 0.02. By what factor does it reduce the event frequency?", ["50 times", "20 times", "2 times", "200 times"], 0, "Risk reduction is 1 ÷ PFD = 1 ÷ 0.02 = 50."),
  E("A steam valve sticks open. The temperature alarm uses the control loop's own transmitter, which still works. How should a careful team treat the alarm?", ["Record it, but claim no LOPA credit without review", "Leave it out of the worksheet, as it can never sound", "Count it as two layers, one for alarm and one for control", "Count it as a SIL 1 trip, because the transmitter works"], 0, "The alarm can still warn, so it is recorded. It shares equipment with the loop, so credit needs justification."),
  E("In a HAZOP, the designer answers every question and the operator is silent. What should the facilitator do?", ["Ask the operator direct questions first", "Continue, since the designer knows the system best", "Ask the operator to leave and return for the last node", "Let the designer run the meeting to save time"], 0, "The operator knows how the plant really runs. Direct questions bring that knowledge out."),
  E("A project manager wants to reject a HAZOP action because it costs too much. What is needed?", ["A technical reason and approval from the right authority", "A note that the project budget has already been spent", "The agreement of the contractor who will install the item", "Nothing; recommendations from a HAZOP are optional"], 0, "Rejection needs a documented technical reason, approved by someone who may accept the risk."),
  E("A plant raises its tank fill rate from 10 to 20 m³/h without a review. The alarm setting stays the same. What happens to the operator's response time?", ["It is cut in half", "It stays the same, because the alarm has not moved", "It doubles, because the tank fills more evenly", "It is cut to one quarter of the earlier time"], 0, "The same volume fills twice as fast. This is why a rate change needs management of change."),
  E("A supervisor wants to bypass a trip for one shift during a repair. Which statement is right?", ["It is a change and needs review and approval first", "It is a replacement in kind, so no review is needed", "It needs a review only if it lasts more than 24 hours", "It is acceptable if the operators are told to be careful"], 0, "A bypass removes a safeguard, even for one shift. It needs MOC, temporary protection and an end time."),
 ],
)

if __name__ == "__main__":
    write(course, "process-safety-hazop", __file__, lengths=True, shuffle_seed=1202, links=True)
