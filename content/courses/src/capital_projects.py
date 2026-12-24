"""Source for content/courses/capital-projects.json (run: python3 content/courses/src/capital_projects.py).

Managing Capital and Equipment Projects (intermediate). Draft V4, deep version (Dec 2026).
Case numbers (all invented): approved 1,500,000 = work 1,350,000 + contingency 150,000; benefit 400,000 a year.
Bid A 700,000 comparable, 72,000 a year; Bid B 800,000 comparable (EUR 450,000 at 1.65), 49,000 a year; 10 years, 8%.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write
from capital_projects_deep import DEEP, PRACTICE, CASE, EXTRA, EXISTING_MODULE

PMF = '<a href="../challenge-page/project-management-fundamentals">Project Management Fundamentals</a>'
FEED = '<a href="../challenge-page/feed-and-process-design">FEED and Process Design Fundamentals</a>'
MNT = '<a href="../challenge-page/maintenance-and-reliability-basics">Maintenance and Reliability Basics</a>'
HAZ = '<a href="../challenge-page/process-safety-and-hazop-fundamentals">Process Safety and HAZOP Fundamentals</a>'
WCA = '<a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/19001_02" rel="noopener">Workers Compensation Act, Part 2</a>'
P20 = '<a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-20-construction-excavation-and-demolition" rel="noopener">OHS Regulation, Part 20</a>'
P4 = '<a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-04-general-conditions" rel="noopener">OHS Regulation, Part 4</a>'
P12 = '<a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-12-tools-machinery-and-equipment" rel="noopener">OHS Regulation, Part 12</a>'
BLA = '<a href="https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/97045_01" rel="noopener">Builders Lien Act</a>'

M1 = [
step("What makes capital projects different", 6, r"""
<p>A <strong>capital project</strong> buys or builds something that will serve the business for years: a machine, a production line, a building system. The money is large, most of it is spent once, and mistakes are bolted to the floor.</p>
<h3>Four differences that matter</h3>
<ul><li><strong>Hard to reverse.</strong> You can cancel a software trial. You cannot easily return a custom-built machine.</li>
<li><strong>Most of the cost is around the machine.</strong> Installation, power, building work, testing and training often cost as much as the machine itself.</li>
<li><strong>Many parties.</strong> A supplier, contractors, inspectors and your own crew must fit together.</li>
<li><strong>The cost continues.</strong> Energy, parts and repairs follow you for the life of the equipment.</li></ul>
<h3>Paper is cheap, steel is not</h3>
<p>Moving a filler two metres on a drawing takes minutes. Moving it after the drains are poured means breaking concrete. So the best time to argue about the design is before you order. This is why good capital projects look slow at the start and calm at the end.</p>
<h3>The case we will follow</h3>
<p><strong>Tansy Point Foods</strong> is a fictional maker of sauces and dressings near Vancouver, BC. Its old bottling line makes 3.9 million bottles a year. Customers want 5.2 million. Today an outside packer, called a <strong>co-packer</strong>, fills the other 1.3 million bottles at a higher cost. The company is considering a new filling, capping and labelling line.</p>
<p>Four people carry the project:</p>
<ul><li><strong>Renata</strong>, general manager. She is the sponsor and approves the money.</li>
<li><strong>Anton</strong>, process engineer and project lead.</li>
<li><strong>Mei</strong>, production manager. Her team will run the line.</li>
<li><strong>Devon</strong>, maintenance lead. His team will keep it running.</li></ul>
<h3>What this course covers</h3>
<p>You will follow the project from the first idea to one year after start-up. General skills, such as charters, work breakdowns and critical paths, are in """ + PMF + r""". Here we add what equipment projects need: estimates, bids, contracts, acceptance tests and a safe start.</p>
<p>This is general education, not engineering, legal, tax or financial advice. Real designs, contracts and start-ups need qualified people.</p>
""", ["Capital projects are hard to reverse, so decide carefully before you order.",
      "The machine is only part of the cost; installation, utilities and testing are the rest.",
      "Changes are cheapest on paper and most expensive after construction starts."],
 "Think of the last machine your company bought. List every cost apart from the purchase price: installation, power, training, lost production, spare parts. Which one surprised people?",
 "When is it cheapest to move the position of a machine?",
 ["While it is still a line on the layout drawing", "After delivery, when the crew can see the real machine", "During installation, while the riggers are on site", "After start-up, once operators have some experience"], 0,
 "A drawing changes in minutes. Later changes mean moving steel, drains and cables."),

step("Stage gates: spend a little, decide, then spend more", 7, r"""
<p>You do not need to decide on CA$1.5 million in one day. A <strong>stage-gate process</strong> splits the project into stages. At the end of each one is a <strong>gate</strong>: a planned meeting where named people decide whether to go on.</p>
<h3>Four gates for a mid-size project</h3>
<table><thead><tr><th>Gate</th><th>Question</th><th>What you bring</th></tr></thead><tbody>
<tr><td>1. Need</td><td>Is this problem worth studying?</td><td>The need, the size of the prize, a rough cost</td></tr>
<tr><td>2. Option</td><td>Which solution do we develop?</td><td>Options compared, including "do nothing" and "repair"</td></tr>
<tr><td>3. Money</td><td>Do we commit the full budget?</td><td>Signed design basis, firm quotes, estimate, schedule, risks</td></tr>
<tr><td>4. Ready to start</td><td>Is it safe and ready to run with product?</td><td>Test records, trained people, closed safety actions</td></tr>
</tbody></table>
<p>Our article <a href="../post/from-concept-to-construction-five-stages-of-a-process-plant-project.html">From Concept to Construction</a> describes five stages for a large process plant. Smaller projects can combine stages, but the questions stay in the same order.</p>
<h3>A gate is a decision, not a status meeting</h3>
<p>Each gate has four honest results: go, go with conditions, not ready yet, or stop. If nobody is allowed to say "stop", it is not a gate. Stopping at Gate 1 or 2 is a good result. It cost little and prevented a larger loss.</p>
<p>Agree on three things before each gate:</p>
<ul><li>Who decides, by name.</li>
<li>What must be on the table.</li>
<li>How much may be spent before the next gate.</li></ul>
<h3>What happened at Tansy Point</h3>
<p>At Gate 1, Renata released CA$15,000 for a study. At Gate 2, the team compared three options: repair the old line, keep using the co-packer, or buy a new line. Repair would not add enough speed. The co-packer stayed expensive. Renata chose the new line and released CA$45,000 for layouts, a specification and quotes. No equipment was ordered before Gate 3.</p>
<h3>The trap: a deposit before the gate</h3>
<p>A supplier may offer a discount for a deposit this week. After the deposit, the team starts to defend the purchase and stops testing it. Keep the order behind Gate 3.</p>
<h3>Sources</h3>
<ul class="sources"><li>Treasury Board of Canada Secretariat, <a href="https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/guide-project-gating.html" rel="noopener">Guide to Project Gating</a> (written for government projects; the idea applies widely)</li>
<li>Chmltech, <a href="../post/from-concept-to-construction-five-stages-of-a-process-plant-project.html">From Concept to Construction: Five Stages of a Process Plant Project</a></li></ul>
""", ["Each gate answers one question: need, option, money, ready to start.",
      "A real gate can end in go, go with conditions, not ready or stop.",
      "Do not order equipment or pay a deposit before the money gate."],
 "For a purchase you are considering, write the four gate questions. Put a name beside each decision and a spending limit before the next gate.",
 "At Gate 2 the study shows that a cheap repair would solve the problem. What should the team do?",
 ["Stop the new-line project and do the repair", "Continue, because the study money is already spent", "Continue to Gate 3 and let the finance team decide there", "Ask suppliers for a lower price to beat the repair cost"], 0,
 "Gate 2 compares options. Money already spent is not a reason to buy the wrong thing."),

step("The need, the requirements and the design basis", 7, r"""
<p>Suppliers sell machines. You are buying a result. Write the result down first, or the first sales brochure will write it for you.</p>
<h3>Three layers, in order</h3>
<ul><li><strong>The need:</strong> the business problem in one or two sentences, with a number. "We pay a co-packer to fill 1.3 million bottles a year because our line is too slow."</li>
<li><strong>The user requirement specification (URS):</strong> what the equipment must do, in words that you can test. It says what, not how.</li>
<li><strong>The design basis:</strong> the numbers and site facts that every design decision rests on, signed by the owner.</li></ul>
<p>The article <a href="../post/the-design-basis-ten-decisions-to-fix-before-engineering-starts.html">The Design Basis: Ten Decisions</a> gives a full list, from capacity to future expansion.</p>
<h3>Good requirements can be tested</h3>
<table><thead><tr><th>Weak</th><th>Testable</th></tr></thead><tbody>
<tr><td>High speed</td><td>75 bottles a minute, 500 mL bottle, our thickest sauce</td></tr>
<tr><td>Easy to clean</td><td>Full wash in 40 minutes by two people, no tools for daily parts</td></tr>
<tr><td>Safe</td><td>Opening any guard door stops the hazardous motion behind it</td></tr>
</tbody></table>
<p>Mark each requirement <strong>must</strong> or <strong>want</strong>. A bid that fails one "must" is out, whatever its price.</p>
<h3>Where 75 bottles a minute comes from</h3>
<p>The line will run 2,000 hours a year. No line runs perfectly, so Mei plans for an <strong>overall equipment effectiveness (OEE)</strong> of 65%. That means it will make 65% of what it could make at full speed with no stops and no rejects.</p>
\[ \text{Speed} = \frac{5{,}200{,}000}{2{,}000 \times 0.65} = 4{,}000 \text{ bottles/h} \approx 67 \text{ bottles/min} \]
<p>The team adds one visible margin of 12.5% and specifies 75 bottles a minute. If you forget OEE, you get 43 a minute and a line that is too small on day one. Learn more in <a href="../challenge-page/oee-equipment-effectiveness">OEE: Measuring and Improving Equipment Effectiveness</a>.</p>
<h3>Who must be in the room</h3>
<p>Mei asked for fast size changes. Devon asked for parts that he can buy in Canada. The food safety lead asked for surfaces that drain. None of these came from the sales brochure. Include operators and maintenance before the document is signed.</p>
<h3>Sources</h3>
<ul class="sources"><li>Chmltech, <a href="../post/the-design-basis-ten-decisions-to-fix-before-engineering-starts.html">The Design Basis: Ten Decisions to Fix Before Engineering Starts</a></li></ul>
""", ["Write the need, then testable requirements, then a signed design basis.",
      "Mark each requirement must or want; failing one must removes the bid.",
      "Size the machine for real running conditions, with one visible margin."],
 "Take one vague wish for your next machine, such as 'reliable' or 'easy to use'. Rewrite it so that two people would agree whether the machine passed.",
 "Which requirement could be tested before you accept a machine?",
 ["Change from 500 to 350 mL bottles in 30 minutes", "A modern design using the latest proven technology", "Good quality, built to a high industrial standard", "The best speed available for this type of product"], 0,
 "It has a number and a condition. The others depend on opinion."),

step("Total installed cost, estimate classes and approval", 8, r"""
<p>"How much is the machine?" is the wrong question. The right one is, "How much until it runs, safely, with trained people?" That is the <strong>total installed cost (TIC)</strong>.</p>
<h3>Tansy Point's estimate</h3>
<table><thead><tr><th>Item</th><th>CA$</th></tr></thead><tbody>
<tr><td>Line equipment, delivered and unloaded, with first spare parts</td><td>800,000</td></tr>
<tr><td>Installation and removal of the old line</td><td>120,000</td></tr>
<tr><td>Electrical, compressed air and controls tie-in</td><td>150,000</td></tr>
<tr><td>Floor, drains and other building work</td><td>90,000</td></tr>
<tr><td>Engineering and project management</td><td>100,000</td></tr>
<tr><td>Commissioning, training, temporary co-packing</td><td>90,000</td></tr>
<tr><td><strong>Work budget</strong></td><td><strong>1,350,000</strong></td></tr>
<tr><td>Contingency</td><td>150,000</td></tr>
<tr><td><strong>Total installed cost</strong></td><td><strong>1,500,000</strong></td></tr>
</tbody></table>
<p>The equipment is only 53% of the total. <strong>Contingency</strong> is money for risks inside the agreed scope. It is not for new ideas. Amounts are before sales taxes. BC has a provincial sales tax exemption for some production machinery, with conditions, so ask your accountant.</p>
<h3>Every estimate has a range</h3>
<p>AACE International sorts estimates into five classes by how completely the project is defined. Class 5 is the roughest. Class 1 is the most detailed. These are the widest typical ranges in its guide for process industries:</p>
<table><thead><tr><th>Class</th><th>Used for</th><th>Range</th><th>Tansy Point estimate</th></tr></thead><tbody>
<tr><td>5</td><td>Gate 1</td><td>−50% to +100%</td><td>1.10M: 0.55M to 2.20M</td></tr>
<tr><td>4</td><td>Gate 2</td><td>−30% to +50%</td><td>1.30M: 0.91M to 1.95M</td></tr>
<tr><td>3</td><td>Gate 3</td><td>−20% to +30%</td><td>1.50M: 1.20M to 1.95M</td></tr>
</tbody></table>
<p>The class comes from the state of the design, not from hope. The ranges are typical and not a promise. They describe about 80% of projects, after a suitable contingency is included, so some end outside them. The guide is for process plants and does not cover dry manufacturing or assembly. We borrow its ranges here only as a rough guide for a bottling line. A risk review should set the range for your own project. For all five classes, see """ + FEED + r""".</p>
<h3>Ask for approval honestly</h3>
<p>Expected benefit: CA$286,000 a year from filling 1.3 million bottles in-house (CA$0.22 saved on each, after the cost of running the new line) plus CA$114,000 from less waste and overtime. That is CA$400,000 a year.</p>
\[ \text{Payback} = \frac{1{,}500{,}000}{400{,}000} = 3.75 \text{ years} \]
<p>At the high end of the range, CA$1.95 million, payback is 4.9 years. Renata accepted both numbers and approved CA$1.5 million at Gate 3. Anton may approve changes inside the scope up to CA$5,000. Larger ones go to Renata.</p>
<h3>Sources</h3>
<ul class="sources"><li>AACE International (2020), <a href="https://web.aacei.org/docs/default-source/toc/toc_18r-97.pdf" rel="noopener">Recommended Practice 18R-97, Cost Estimate Classification System</a> (public preview)</li>
<li>Chmltech, <a href="../post/engineering-capex-and-opex-estimation-for-process-plants.html">Engineering CAPEX and OPEX Estimation for Process Plants</a></li>
<li>Province of BC, <a href="https://www2.gov.bc.ca/gov/content/taxes/tim/pst/psterr/pt-5" rel="noopener">PST Exemption and Refund Regulation, Part 5: Production Machinery and Equipment</a></li></ul>
""", ["Budget the total installed cost, not the price of the machine.",
      "State the class and range with every estimate; design definition sets the class.",
      "Check that the project still makes sense at the high end of the range."],
 "Take a quote you have for a machine. Add lines for freight, installation, power, building work, training and contingency. What share of the total is the machine?",
 "A first idea is priced at CA$1.1 million with almost no design done. What should Renata do with that number?",
 ["Use it to decide whether to study the project", "Set it as the budget and hold the team to it", "Add 10% and approve the order straight away", "Treat it as the highest amount it could cost"], 0,
 "A Class 5 number is for screening. It could end far higher or lower."),
]

M2 = [
step("The specification and the request for quotation", 7, r"""
<p>A <strong>request for quotation (RFQ)</strong> asks suppliers for a price on the same scope, in the same form. If each bidder prices something different, you cannot compare them.</p>
<h3>What goes in the package</h3>
<ul><li><strong>Specification:</strong> the user requirements, the design basis and the drawings of your space.</li>
<li><strong>Products:</strong> every bottle, cap and label, with samples. Include the most difficult sauce.</li>
<li><strong>Site facts:</strong> voltage, compressed air, ceiling height, door width, floor.</li>
<li><strong>Codes:</strong> the Canadian rules that the equipment must meet.</li>
<li><strong>Tests:</strong> what the supplier must prove at its factory and at your plant.</li>
<li><strong>Documents:</strong> manuals, drawings, parts lists and the date for each.</li>
<li><strong>Commercial form:</strong> price split, delivery, payment, warranty, validity.</li></ul>
<h3>Draw the line between their work and yours</h3>
<p>Most disputes live in the gap between two scopes. Use a <strong>scope matrix</strong>: one row per task, one name per row.</p>
<table><thead><tr><th>Task</th><th>Supplier</th><th>Tansy Point</th></tr></thead><tbody>
<tr><td>Line control panel</td><td>Yes</td><td></td></tr>
<tr><td>Power cable to that panel</td><td></td><td>Yes</td></tr>
<tr><td>Unloading at the dock</td><td></td><td>Yes</td></tr>
<tr><td>Supervising the installation</td><td>Yes</td><td></td></tr>
</tbody></table>
<h3>Put safety in the specification</h3>
<p>In BC, a supplier must make sure that equipment it supplies is safe when used as directed, and complies with the safety rules. You still have duties as the employer: machinery must be safeguarded before people use it. The OHS Regulation (section 12.3) names the 1994 edition of CSA Z432 for safeguarding. A newer edition, Z432:23, exists. Ask each bidder which edition it used, and ask a qualified safety professional to confirm that the design meets the regulation.</p>
<p>Electrical equipment in BC must also carry an accepted certification mark or approval label. A European CE mark alone does not meet that rule. Ask for the Canadian approval in writing before you order. A check after delivery can stop a project.</p>
<h3>Run a fair process</h3>
<p>Tansy Point sent the package to four suppliers and gave them four weeks. Every question went to Anton, and every answer went to all bidders. Two declined. Two sent full bids. Prices were never shared with a competitor.</p>
<h3>Sources</h3>
<ul class="sources"><li>Province of BC, """ + WCA + r""", section 26 (suppliers)</li>
<li>WorkSafeBC, """ + P12 + r""", sections 12.2 and 12.3</li>
<li>Technical Safety BC (2024), <a href="https://technicalsafetybc.ca/regulatory-resources/regulatory-notices/approved-certification-marks-electrical-products" rel="noopener">Approved Certification Marks for Electrical Products</a></li></ul>
""", ["Give every bidder the same scope, samples, site facts and form.",
      "Use a scope matrix so that every task has exactly one owner.",
      "Ask for safeguarding and Canadian electrical approval in writing before you order."],
 "Draw a scope matrix for your next purchase with ten rows. Circle any row where two names, or no name, could apply.",
 "A bidder asks Anton for the thickness of the sauce, which is missing from the package. What is the best reply?",
 ["Send the answer to all bidders in writing", "Tell only that bidder, since only it asked", "Ask the bidder to assume a normal value", "Say that questions are closed to be fair"], 0,
 "All bidders must price the same facts. A private answer or a guess breaks the comparison."),

step("Comparing bids: technical first, then price", 8, r"""
<p>Two prices on two pages are rarely comparable. One includes freight, the other does not. One is in euros. Do the comparison in a fixed order so that the price does not decide before you have read the bid.</p>
<h3>Step 1: check the musts</h3>
<p>Read each bid against the "must" list. Tansy Point's musts included 75 bottles a minute, safeguarding, Canadian electrical approval and food-contact materials. Both bids passed. Bid A needed one paid addition for electrical approval.</p>
<h3>Step 2: score the wants</h3>
<p>Agree the weights before you open the prices. Score each bid from 1 to 5.</p>
<table><thead><tr><th>Want</th><th>Weight</th><th>Bid A</th><th>Bid B</th></tr></thead><tbody>
<tr><td>Fast size change</td><td>30</td><td>3</td><td>4</td></tr>
<tr><td>Easy cleaning</td><td>25</td><td>4</td><td>4</td></tr>
<tr><td>Service and parts in Canada</td><td>25</td><td>5</td><td>3</td></tr>
<tr><td>Controls and documents</td><td>20</td><td>3</td><td>5</td></tr>
<tr><td><strong>Score out of 100</strong></td><td>100</td><td><strong>75</strong></td><td><strong>79</strong></td></tr>
</tbody></table>
<p>Multiply each score by its weight, add up, and divide by 5. Four points is a small gap. The scores are opinions with numbers on them, so treat this as close.</p>
<h3>Step 3: bring the prices to the same basis</h3>
<p>Add everything needed to have the machine on your floor, with first spare parts and the supplier's help at start-up.</p>
<table><thead><tr><th>CA$</th><th>Bid A (Ontario)</th><th>Bid B (Italy)</th></tr></thead><tbody>
<tr><td>Quoted price</td><td>655,000</td><td>€450,000 × 1.65 = 742,500</td></tr>
<tr><td>Freight and cargo insurance</td><td>Included</td><td>30,000</td></tr>
<tr><td>Customs broker and unloading</td><td>4,000 (unloading)</td><td>7,500</td></tr>
<tr><td>Canadian electrical approval</td><td>6,000</td><td>Included</td></tr>
<tr><td>Start-up assistance</td><td>20,000</td><td>Included</td></tr>
<tr><td>First spare parts</td><td>15,000</td><td>20,000</td></tr>
<tr><td><strong>Comparable price</strong></td><td><strong>700,000</strong></td><td><strong>800,000</strong></td></tr>
</tbody></table>
<p>The broker must confirm whether duty applies. The example assumes none.</p>
<h3>Step 4: test the exchange rate</h3>
<p>The rate of CA$1.65 per euro is a planning number, not a forecast. At CA$1.75, Bid B costs CA$45,000 more. If you buy in a foreign currency, ask your bank how to limit that risk before you sign.</p>
<h3>Do not negotiate against yourself</h3>
<p>A very low bid often means missing scope. Ask, "Show me where this is in your price." At this point A is CA$100,000 cheaper to buy. We have not yet asked what each one costs to run.</p>
""", ["Check the musts, score the wants, then compare the prices.",
      "Add freight, approval, start-up help and spare parts to every quoted price.",
      "Test a foreign-currency bid at a worse exchange rate before you decide."],
 "Take two quotes for the same item. List what one includes and the other does not. Put a price on each gap and see whether the order changes.",
 "A bid is €200,000. The planning rate is CA$1.65 per euro. Freight and unloading add CA$20,000. What is the comparable price?",
 ["CA$350,000", "CA$330,000", "CA$363,000", "CA$220,000"], 0,
 "200,000 × 1.65 = 330,000, plus 20,000 = CA$350,000. The other costs are already in Canadian dollars."),

step("Contract terms that protect the project", 8, r"""
<p>The price is one line of the contract. The other lines decide what happens when something goes wrong. This lesson helps you ask good questions. It is not legal advice, so have a lawyer read a contract of this size before you sign.</p>
<h3>Pay for proof, not for dates</h3>
<p>A <strong>payment milestone</strong> links money to a result that you can check. Before its final choice, Tansy Point negotiated these terms for Bid B's €450,000 supply price:</p>
<table><thead><tr><th>Milestone</th><th>Share</th><th>€</th></tr></thead><tbody>
<tr><td>Order signed, with security for the deposit</td><td>20%</td><td>90,000</td></tr>
<tr><td>Drawings approved, with security for this payment</td><td>20%</td><td>90,000</td></tr>
<tr><td>Factory acceptance test passed</td><td>35%</td><td>157,500</td></tr>
<tr><td>Site acceptance test passed</td><td>15%</td><td>67,500</td></tr>
<tr><td>Performance test passed, final documents received</td><td>10%</td><td>45,000</td></tr>
</tbody></table>
<p>One quarter of the price waits for tests at the plant, and the last 10% waits for proof with real product. The first two payments are secured by a bank guarantee, because the supplier could fail before it delivers anything. The contract also says when Tansy Point becomes the owner of the line, because 75% is paid before it ships. Ask your lawyer how to protect that money.</p>
<h3>Four more terms to settle</h3>
<ul><li><strong>Performance guarantee:</strong> the speed, reject rate and test method, in numbers.</li>
<li><strong>Delay:</strong> an agreed amount per week late, with a cap. Tansy Point agreed 0.5% a week, up to 5%. A court may not enforce an excessive amount, so let a lawyer set the wording.</li>
<li><strong>Warranty:</strong> length, start date, what is excluded, who pays for travel.</li>
<li><strong>Changes:</strong> no extra work without a signed price and date.</li></ul>
<h3>Delivery terms: Incoterms 2020</h3>
<p>These three-letter rules from the International Chamber of Commerce say who arranges transport and when the risk of damage passes to you. Always add the named place.</p>
<ul><li><strong>FCA (Free Carrier), supplier's factory:</strong> risk passes once the goods are loaded on your truck there. You arrange main transport and should insure it. This is Bid B.</li>
<li><strong>DAP (Delivered at Place), your plant:</strong> the seller carries the risk until the goods arrive, ready for you to unload. This is Bid A.</li></ul>
<p>The rules do not say when ownership passes, or when you pay. The contract must.</p>
<h3>BC holdback in brief</h3>
<p>For contracts where a builders lien may arise, the person who must pay generally has to keep back 10% (section 4). An owner generally also needs a separate holdback account for each such contract, unless the work and material total less than CA$100,000 (section 5). In December 2026 the holdback period was 55 days, counted from an event such as a certificate of completion (section 8). A new law has passed but was not yet in force. It will shorten the period and add payment deadlines.</p>
<p>The Act also says not to keep a holdback from a business that only supplies material. Whether a machine contract is covered, for example supply with installation, depends on the facts. The holdback is also separate from your own payment milestones. Ask a construction lawyer before you sign.</p>
<h3>Sources</h3>
<ul class="sources"><li>Province of BC, """ + BLA + r""", sections 4, 5 and 8, and <a href="https://www2.gov.bc.ca/gov/content/governments/infrastructure/prompt-payment-legislation" rel="noopener">Prompt payment legislation</a></li>
<li>BLG (2026), <a href="https://www.blg.com/en/insights/2026/ri/prompt-payment-in-british-columbia-construction" rel="noopener">Prompt payment in British Columbia construction</a></li>
<li>DHL, <a href="https://www.dhl.com/gb-en/home/freight/help-center-for-european-road-and-rail/incoterms-2020-rules.html" rel="noopener">Incoterms 2020 rules</a>; International Trade Administration, <a href="https://www.trade.gov/know-your-incoterms" rel="noopener">Know Your Incoterms</a> (overview; the rules do not cover ownership)</li></ul>
""", ["Link each payment to proof, and keep a real share until the line performs.",
      "Name the Incoterms rule and the place, and know when the risk becomes yours.",
      "Ask a construction lawyer about liens and holdbacks before signing, not at the end."],
 "Look at a past equipment contract. What percentage was still unpaid on the day the machine first ran? Was it enough to bring the supplier back?",
 "Tansy Point buys FCA at the supplier's factory. The crate is damaged at sea, after it was loaded on the buyer's truck. Whose risk was it?",
 ["Tansy Point's, so it needs cargo insurance", "The supplier's, until the line is installed", "The supplier's, until the crate is unloaded", "Shared equally between buyer and supplier"], 0,
 "Under FCA at the seller's premises, risk passes once the goods are loaded on the buyer's transport."),

step("Life-cycle cost: what each bid costs to own", 8, r"""
<p><strong>Life-cycle cost</strong> is the price plus what you pay to own and run the machine. The cheaper bid to buy is often not the cheaper bid to own.</p>
<h3>Costs per year</h3>
<table><thead><tr><th>CA$ a year</th><th>Bid A</th><th>Bid B</th></tr></thead><tbody>
<tr><td>Energy and supplies (power, air, water, cleaning, glue)</td><td>30,000</td><td>19,000</td></tr>
<tr><td>Maintenance and parts</td><td>42,000</td><td>30,000</td></tr>
<tr><td><strong>Total</strong></td><td><strong>72,000</strong></td><td><strong>49,000</strong></td></tr>
</tbody></table>
<p>Bid B costs CA$100,000 more to buy and saves CA$23,000 a year. The <strong>simple payback</strong> of the extra price is 100,000 ÷ 23,000 = 4.3 years.</p>
<h3>Money later is worth less than money now</h3>
<p>A dollar saved in year 10 is worth less than a dollar today, because today's dollar could earn something. <strong>Present value</strong> converts future money to today's money with a yearly <strong>discount rate</strong>. We use 8% as an example. Ask your finance team for your own rate.</p>
<p>When the cost is the same every year, one factor does all the work. For rate \(r\) and \(n\) years:</p>
\[ F = \frac{1-(1+r)^{-n}}{r} = \frac{1-1.08^{-10}}{0.08} = 6.710 \]
\[ \text{Life-cycle cost} = \text{Price} + \text{Yearly cost} \times F \]
<ul><li>Bid A: 700,000 + 72,000 × 6.710 = <strong>CA$1,183,126</strong></li>
<li>Bid B: 800,000 + 49,000 × 6.710 = <strong>CA$1,128,794</strong></li></ul>
<p>The totals use the unrounded factor. Over 10 years, Bid B is CA$54,332 cheaper to own, in today's money. With discounting, its extra price is paid back in 5.6 years.</p>
<h3>Try to break your own answer</h3>
<ul><li><strong>Shorter life:</strong> over 5 years, Bid A wins by about CA$8,200.</li>
<li><strong>Weaker dollar:</strong> at CA$1.75 per euro, Bid B still wins, but only by about CA$9,300. At about CA$1.77 the two are equal.</li>
<li><strong>More downtime:</strong> B's advantage is worth about CA$8,100 a year. A lost hour is 4,500 bottles at 75 a minute, or CA$990 at CA$0.22 extra for co-packing. About eight more stopped hours a year than Bid A would cancel it.</li></ul>
<h3>What the number leaves out</h3>
<p>Our simple model keeps yearly costs flat and counts them at the end of each year. It leaves out tax, inflation, resale value, downtime, and installation cost, which we assume is the same for both. Downtime can be the largest of these, so ask reference customers about it. Check labour too: both lines need the same crew here.</p>
<h3>The decision</h3>
<p>Bid B scored a little higher and costs less to own at the planning rate. Renata chose B on two conditions: the bank arranged the exchange risk before signing, and reference customers and a list of parts stocked in Canada showed that B would not stop for longer than A. Try the calculator next with your own numbers.</p>
<h3>Sources</h3>
<ul class="sources"><li>Hydraulic Institute, Europump and U.S. Department of Energy (2001), <a href="https://www.energy.gov/sites/prod/files/2014/05/f16/pumplcc_1001.pdf" rel="noopener">Pump Life Cycle Costs: A Guide to LCC Analysis for Pumping Systems</a> (the same cost elements apply to other equipment)</li></ul>
""", ["Compare price plus running cost over the years you expect to keep the machine.",
      "Discounting makes later savings count less, so payback takes longer.",
      "Change the life, the rate and the exchange rate to see whether the winner changes."],
 "For two options you know, estimate yearly energy and maintenance. Which assumption would you have to change to make the other option win?",
 "Machine Y costs CA$60,000 more than X and saves CA$15,000 a year. What is the simple payback of the extra price?",
 ["4.0 years", "2.5 years", "0.25 years", "6.0 years"], 0,
 "60,000 ÷ 15,000 = 4 years. With discounting it would be longer."),
]

M3 = [
step("Site readiness, permits and long-lead items", 7, r"""
<p>Many machines arrive on time and then sit in their crates, because the floor, the power or the permit is not ready. Your side of the project needs a plan as serious as the supplier's.</p>
<h3>Work back from the delivery date</h3>
<table><thead><tr><th>Weeks after order</th><th>What happens</th></tr></thead><tbody>
<tr><td>0 to 6</td><td>Order, drawings reviewed and approved</td></tr>
<tr><td>7 to 22</td><td>Fabrication; factory acceptance test in week 22</td></tr>
<tr><td>23 and 24</td><td>Two-week buffer for repairs; ship at the end of week 24</td></tr>
<tr><td>28 to 30</td><td>Old line removed; floor, drains and cables. Delivery in week 30</td></tr>
<tr><td>31 to 33</td><td>Installation, to mechanical completion</td></tr>
<tr><td>34 and 35</td><td>Commissioning, site acceptance test, safety review</td></tr>
<tr><td>36 to 40</td><td>Start-up, performance test in week 38, handover in week 40</td></tr>
</tbody></table>
<p>The old line stops for eight weeks, 28 to 35. Mei builds stock of 350,000 bottles and books 250,000 with the co-packer. That covers the eight weeks only, so she also keeps extra co-packer capacity on call until the performance test is passed. She does not remove the old line until the new one has passed its factory test and has shipped.</p>
<h3>Long-lead items</h3>
<p>A <strong>long-lead item</strong> takes so long to arrive that you must order it early. The new electrical switchboard takes 20 weeks and is needed in week 28. With a two-week buffer, order it by week 28 − 20 − 2 = week 6. Tansy Point waits until the line drawings confirm the electrical load, then orders the same week.</p>
<h3>Check utilities with numbers</h3>
<p>Compare what the line needs with what the plant really has spare at its busiest hour: electrical load, compressed air, water, drainage. Measure it. An old label on a compressor is not a measurement.</p>
<h3>Permits and licensed people</h3>
<ul><li><strong>Electrical and gas:</strong> regulated work must be done by licensed or authorized people and generally needs a permit first. Technical Safety BC issues permits in most of the province. Some cities, including Vancouver, issue their own.</li>
<li><strong>Boilers, pressure vessels and refrigeration:</strong> ask Technical Safety BC about design registration, installation and operating permits. The rules differ by equipment.</li>
<li><strong>Building, fire and trade permits:</strong> ask your city before the design is final.</li>
<li><strong>Engineering:</strong> some designs, such as structural supports, need a professional engineer registered in BC.</li></ul>
<p><strong>Food safety:</strong> ask your food safety lead early what must change in the food safety plan, including cleaning and allergens, before the first saleable bottle. In another industry, ask the same question about its own licences.</p>
<h3>Sources</h3>
<ul class="sources"><li>Technical Safety BC, <a href="https://www.technicalsafetybc.ca/permits/electrical-installation" rel="noopener">Electrical installation permits</a>, <a href="https://www.technicalsafetybc.ca/permits/gas-installation" rel="noopener">Gas installation permits</a> and <a href="https://technicalsafetybc.ca/about-us/jurisdiction" rel="noopener">Our jurisdiction</a></li>
<li>Technical Safety BC, <a href="https://www.technicalsafetybc.ca/technologies/boilers-pressure-vessels/installation-permits" rel="noopener">Boilers and pressure vessels installation permits</a></li></ul>
""", ["Plan your site work backward from the delivery date.",
      "Order date = date needed, minus delivery time, minus a buffer.",
      "Ask early which permits, licences and engineers each part of the work needs."],
 "List the five items in your project with the longest delivery. For each, calculate the latest safe order date. Is any date already in the past?",
 "A transformer takes 16 weeks to arrive and is needed in week 26. You want a 3-week buffer. By which week must you order it?",
 ["Week 7", "Week 10", "Week 13", "Week 19"], 0,
 "26 − 16 − 3 = week 7."),

step("Contractors and safety on site", 7, r"""
<p>During installation, several companies work in the same small space, often above or beside your own staff. In BC the law gives somebody the job of coordinating them. Find out who before work starts.</p>
<h3>Who is the prime contractor?</h3>
<p>When workers of two or more employers are working at the same time at a workplace, it has a <strong>prime contractor</strong>. Your own staff and one contractor are enough. If the owner has no written agreement naming another party, the prime contractor is the owner. "Owner" includes a tenant or occupier.</p>
<p>The prime contractor must make sure that health and safety activities are coordinated. It must also do everything reasonably practicable to run a system that keeps the workplace within the rules. A written agreement can give this role to a capable contractor. It does not remove your other duties as owner and employer, such as telling the contractor about hazards you know.</p>
<h3>Machine installation can be a "construction project"</h3>
<p>Part 20 of the OHS Regulation includes the installation of machinery in its definition of a construction project. Three rules to check:</p>
<ul><li><strong>Notice of project:</strong> the owner or prime contractor must make sure that WorkSafeBC receives it at least 24 hours before work begins in listed cases. Two examples are labour and materials estimated at more than CA$100,000, and work designed in part by a professional engineer, with some exceptions.</li>
<li><strong>Coordinator:</strong> when activities of two or more employers overlap and create a hazard, and the combined workforce is more than five, a qualified coordinator must be appointed.</li>
<li><strong>Hazardous materials:</strong> before you demolish or salvage machinery or renovate a building, a qualified person must inspect for materials such as asbestos or lead. Some work with these and similar hazards also needs a separate notice at least 48 hours before (section 20.2.1).</li></ul>
<p>This is a short summary. Read the full sections and ask WorkSafeBC if you are not sure.</p>
<h3>Before a contractor arrives</h3>
<ul><li>Check insurance and a WorkSafeBC <strong>clearance letter</strong>, which shows whether the firm is registered and up to date with its premiums.</li>
<li>Ask for its safe work plan for this job, not a general binder.</li>
<li>Give a site orientation: exits, first aid, traffic, food areas.</li>
<li>Agree on lockout, lifting and hot work rules. """ + MNT + r""" covers lockout in BC.</li></ul>
<h3>A morning at Tansy Point</h3>
<p>Tansy Point stayed prime contractor and appointed a qualified coordinator. Every morning, 10 minutes: what is each crew doing, where, and who is below it? On day two the riggers planned a lift over the electricians' work area. The coordinator moved the electrical work to the afternoon. Nobody lost a day.</p>
<h3>Sources</h3>
<ul class="sources"><li>Province of BC, """ + WCA + r""", sections 13, 24 and 25</li>
<li>WorkSafeBC, """ + P20 + r""", sections 20.1 to 20.3 and 20.112</li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/insurance/clearance-letters" rel="noopener">Clearance letters</a></li></ul>
""", ["Without a written agreement naming another party, the owner is the prime contractor.",
      "Installing machinery can count as construction, with notice and coordination rules.",
      "Coordinate overlapping work every day, before it starts."],
 "For your next installation, write one sentence: 'The prime contractor is ...'. Can you point to the document that says so?",
 "Three contractors will work at your plant at the same time. No written agreement names a prime contractor. Who has that role under BC law?",
 ["You, the owner of the workplace", "The contractor with the largest crew", "The contractor who arrives first", "Nobody, until WorkSafeBC names one"], 0,
 "With no written agreement, the owner is the prime contractor."),

step("Factory and site acceptance tests", 7, r"""
<p>Find problems where they are cheapest to fix: at the supplier's factory, with its tools and people nearby, and before you pay the largest milestone.</p>
<h3>FAT and SAT</h3>
<ul><li>A <strong>factory acceptance test (FAT)</strong> checks the equipment at the supplier's factory before shipping.</li>
<li>A <strong>site acceptance test (SAT)</strong> checks it again at your plant, installed and connected to your utilities.</li></ul>
<p>A pass at the factory does not replace the site test. The line is taken apart, shipped, rebuilt and connected to different power and air.</p>
<h3>Write the test before the order</h3>
<p>The test plan belongs in the RFQ. Tansy Point's FAT included:</p>
<ul><li>Documents: drawings, certificates and draft manuals.</li>
<li>Safety: every emergency stop, guard door and alarm, tested one by one.</li>
<li>Function: start, stop, power failure and recovery.</li>
<li>Running: two hours at 75 bottles a minute with Tansy Point's own bottles, caps and a safe test liquid as thick as its sauce.</li></ul>
<p>The pass mark uses <strong>test efficiency</strong>: good bottles divided by the bottles possible at full speed in the test time. In two hours, 75 × 120 = 9,000 bottles are possible. The contract asks for 85%, or 7,650 good bottles. This is higher than the 65% OEE planned for a whole year, because the test has no size changes, breaks or cleaning.</p>
<h3>What happened in week 22</h3>
<p>Anton, Mei's lead operator and Devon travelled to the test. The line made 6,930 good bottles: 77%, a fail. Worse, one guard door on the capper did not stop the machine when it was opened.</p>
<p>The supplier asked to ship anyway and "adjust on site". Anton said no. The supplier corrected the guard circuit and the cap feeder, then repeated the full safety test and the full run. The second run made 7,920 good bottles: 88%, a pass. It used the two-week buffer in the schedule, and nothing else.</p>
<h3>Three rules for the test day</h3>
<ul><li>Send the people who will run and repair the line, not only the buyer.</li>
<li>Write every fault on a <strong>punch list</strong>, a list of items to finish, with an owner and a date.</li>
<li>Do not accept a safety repair from a photo or a promise. Test it again.</li></ul>
<h3>Sources</h3>
<ul class="sources"><li>International Society of Automation, <a href="https://www.isa.org/standard/isa-62381" rel="noopener">ANSI/ISA-62381 (IEC 62381:2024)</a>, on FAT and SAT for automation systems in the process industry (summary page)</li>
<li>Niazi, M. A. (2020), <a href="https://control.com/technical-articles/how-to-perform-a-factory-acceptance-test/" rel="noopener">How to Perform a Factory Acceptance Test</a>, Control.com</li></ul>
""", ["Agree the tests and pass marks in writing before you order.",
      "Test with your own products, and send the people who will run the line.",
      "Do not ship after a failed safety test; repair it and test again."],
 "Write a one-page factory test for your next machine: five safety checks, five function checks, one running test with a pass mark.",
 "A line should run at 60 items a minute. In a one-hour test it makes 2,880 good items. What is the test efficiency?",
 ["80%", "48%", "85%", "125%"], 0,
 "60 × 60 = 3,600 possible. 2,880 ÷ 3,600 = 80%."),

step("From mechanical completion to the performance test", 8, r"""
<p>The machine is installed. It is not yet ready to run. The steps below prove it piece by piece, so that the first bottle of product is a quiet moment.</p>
<h3>The sequence</h3>
<ol><li><strong>Mechanical completion:</strong> the line is built to the drawings. Bolts, anchors, pipes and cables are checked and signed.</li>
<li><strong>First-run safety check:</strong> before any motor turns, qualified people confirm that electrical work is inspected as required, guards are on, emergency stop circuits are tested and lockout points are labelled, with written lockout procedures ready. Each stop is proven again in the first slow run.</li>
<li><strong>Commissioning:</strong> each part runs alone, then together, empty and then on water. Only trained people take part, everyone else stays clear, and one person controls each start. Stop and lock out the machine before anyone reaches in to clear a jam or adjust it. An emergency stop is not lockout.</li>
<li><strong>Site acceptance test:</strong> key factory checks are repeated, with your utilities and conveyors.</li>
<li><strong>Pre-start-up safety review (PSSR):</strong> a small team confirms that the line is safe to run with product. This is Gate 4.</li>
<li><strong>Start-up:</strong> product at low speed, then higher in steps.</li>
<li><strong>Performance test:</strong> the contract guarantee is proven.</li></ol>
<p>Moving machinery is dangerous from its first turn, even with no product. That is why step 2 exists. The OHS Regulation (section 4.11) says safeguards must be in place and working before equipment is put into operation. For plants with hazardous chemicals, read our <a href="../post/from-mechanical-completion-to-handover-the-commissioning-sequence.html">commissioning series</a> and take """ + HAZ + r""".</p>
<h3>Go, go with conditions, or no-go</h3>
<p>The PSSR team should include operations, maintenance and safety, not only the project lead. It asks five questions. Is it built as designed? Do all safeguards work? Are procedures ready? Is every operator trained? Is the line safe for food?</p>
<p>For a food line, the food safety lead answers the last question. The line has been cleaned and sanitized after the water runs, and the result has been checked. Cleaning between products with different allergens has been shown to work. The food safety plan covers the new line. Bottles from the first runs are held until quality releases them. Most businesses with a Safe Food for Canadians licence must keep and maintain a written preventive control plan (section 86). Ask your food safety lead which rules apply to you.</p>
<p>An open item that affects worker safety or food safety means no-go. A missing label on a spare part can wait, with a name and a date. A bypassed safeguard cannot. No delivery date changes this.</p>
<h3>Tansy Point's performance test</h3>
<p>The contract asks for four hours at 75 bottles a minute with real product, at 85% test efficiency or better. That means 15,300 good bottles from a possible 18,000. In week 38 the line made 14,940: 83%. Close, but a fail. Labels were jamming.</p>
<p>The supplier replaced a label sensor and repeated the full test in the same week. It made 15,840: 88%, a pass. The last 10% was still unpaid, so the supplier's technician was still on site.</p>
<h3>Sources</h3>
<ul class="sources"><li>WorkSafeBC, """ + P4 + r""", sections 4.3, 4.11 and 4.12, and <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-10-de-energization-and-lockout" rel="noopener">Part 10</a>, section 10.3 (lockout)</li>
<li>Justice Canada, <a href="https://laws-lois.justice.gc.ca/eng/regulations/SOR-2018-108/section-86.html" rel="noopener">Safe Food for Canadians Regulations, section 86</a></li>
<li>Chmltech, <a href="../post/the-pre-startup-safety-review-what-to-check-before-start-up.html">The Pre-Startup Safety Review</a> and <a href="../post/first-run-to-steady-state-start-up-punch-list-and-performance-test.html">First Run to Steady State</a></li></ul>
""", ["Check guards and test emergency stop circuits before any motor turns, not after.",
      "An open worker safety or food safety item at the review means no-go, whatever the date.",
      "Run the performance test exactly as the contract describes, and repeat it after a repair."],
 "Write your own no-go list: the items that would stop a start-up even if a customer were waiting. Ask your manager to sign it before the pressure starts.",
 "It is Friday. One guard switch fails its test. A large order is due on Monday. What is the right decision?",
 ["Do not start; repair it, test it again, then review", "Start at half speed until the new switch arrives", "Start with a supervisor standing beside the guard", "Bypass the switch for the weekend and record it"], 0,
 "A safeguard that does not work is a no-go item. Low speed, a watcher or a note does not replace it."),
]

M4 = [
step("Handover: give operations a line it can run", 7, r"""
<p>The project team leaves. Mei and Devon stay for ten years. <strong>Handover</strong> is the planned moment when they take responsibility, with everything they need to run and repair the line.</p>
<h3>The handover package</h3>
<table><thead><tr><th>Item</th><th>Ask</th></tr></thead><tbody>
<tr><td>As-built drawings</td><td>Do they show what is really installed?</td></tr>
<tr><td>Manuals</td><td>Are they in a language the crew reads, for this exact model?</td></tr>
<tr><td>Control program</td><td>Do we have a backup copy, and the passwords in a safe place?</td></tr>
<tr><td>Test and permit records</td><td>Are inspections closed and signed?</td></tr>
<tr><td>Procedures</td><td>Start, stop, cleaning, size change, lockout, emergency</td></tr>
<tr><td>Spare parts</td><td>Which part would stop us longest, and is it on the shelf?</td></tr>
<tr><td>Warranty</td><td>Start date, end date, who to call, what cancels it</td></tr>
</tbody></table>
<p>Collect these during the project. After the last payment, documents become very hard to get. That is why the last 10% depends on them.</p>
<h3>Training that works</h3>
<p>Watching a technician is not training. Each operator should do the task while someone checks: start, stop, clear a jam safely, change the bottle size. Train every shift, including the people who were away that week. Employers in BC must give workers the information, instruction, training and supervision they need to work safely.</p>
<h3>Maintenance starts on day one</h3>
<p>Devon enters the line in the maintenance system before start-up. He uses the supplier's list as a first version, then adjusts it with experience. He keeps a proof that each warranty task was done. For strategies, intervals and spare parts, see """ + MNT + r""".</p>
<h3>Open items need an owner</h3>
<p>Sort the punch list by when each item must be finished:</p>
<ul><li><strong>A:</strong> before start-up. Every safety item is here. Guards and stops come even earlier, before the first motion.</li>
<li><strong>B:</strong> before the performance test or handover.</li>
<li><strong>C:</strong> after handover, with a date.</li></ul>
<p>In week 40, Tansy Point had no A or B items and six C items, such as repainting a scratch. Mei and Devon signed. From that day, a stopped line was their call and not Anton's.</p>
<h3>Sources</h3>
<ul class="sources"><li>Province of BC, """ + WCA + r""", section 21 (employers)</li>
<li>Chmltech, <a href="../post/first-run-to-steady-state-start-up-punch-list-and-performance-test.html">First Run to Steady State: Start-Up, Punch List and Performance Test</a></li></ul>
""", ["Collect drawings, manuals, programs and records before the last payment.",
      "Operators are trained when they have done the task and someone has checked.",
      "Sort open items A, B or C; every safety item is an A."],
 "Pick a machine you bought in the last three years. Find its manual, control program backup, parts list and warranty date in ten minutes. What is missing?",
 "At handover, one punch list item says 'emergency stop label missing and stop not tested'. Which category is it?",
 ["A: close it before start-up", "B: close it before handover", "C: close it after handover", "None: note it in the manual"], 0,
 "It is a safety item, so it is an A. It should have been closed before the line ever ran."),

step("Change orders, cost and schedule control", 7, r"""
<p>After the order, money moves quickly and in several places at once. Control means knowing what you have promised to pay, not only what you have paid.</p>
<h3>Watch commitments, not invoices</h3>
<p>A <strong>commitment</strong> is money you have signed for, even if no invoice has arrived. A <strong>forecast</strong> is what you now expect each line to cost at the end. This was Tansy Point's report in week 30:</p>
<table><thead><tr><th>CA$</th><th>Budget</th><th>Forecast</th><th>Change</th></tr></thead><tbody>
<tr><td>Line equipment (freight, extra change parts)</td><td>800,000</td><td>812,000</td><td>+12,000</td></tr>
<tr><td>Installation (one more crane day)</td><td>120,000</td><td>126,000</td><td>+6,000</td></tr>
<tr><td>Electrical and controls (longer cable route)</td><td>150,000</td><td>158,000</td><td>+8,000</td></tr>
<tr><td>Building (old drain under the floor)</td><td>90,000</td><td>104,000</td><td>+14,000</td></tr>
<tr><td>Engineering and management</td><td>100,000</td><td>100,000</td><td>0</td></tr>
<tr><td>Commissioning, training, co-packing</td><td>90,000</td><td>90,000</td><td>0</td></tr>
<tr><td><strong>Work total</strong></td><td><strong>1,350,000</strong></td><td><strong>1,390,000</strong></td><td><strong>+40,000</strong></td></tr>
</tbody></table>
<p>Anton's full report also has a "committed" column: the total of all signed contracts and change orders.</p>
<p>The CA$40,000 comes from the contingency of CA$150,000, which leaves CA$110,000. The risks still open have an expected cost of CA$37,000, so the project is covered. Renata approved each increase, because all four were over Anton's limit of CA$5,000. The installation and electrical contracts were each above CA$100,000 from the start, so Anton had asked the lawyer about holdback accounts before the first payment. Now the building contract has passed CA$100,000 too, so he asks again at once.</p>
<h3>Change orders</h3>
<p>A <strong>change order</strong> is a signed change to a contract: what, how much, how long. Three rules keep it healthy:</p>
<ul><li>No signature, no work. If a site hazard cannot wait, make it safe first, then record it.</li>
<li>Ask for the price and the days together.</li>
<li>Know who pays. If the supplier's drawing was wrong, it is not your extra.</li></ul>
<h3>"While we are at it"</h3>
<p>In week 9, Mei asks for a third bottle size. The supplier wants €14,000, which is CA$23,100 at 1.65, and three more weeks. The drawings are already approved. This is new scope. It is not a risk, so contingency cannot pay for it. Renata can add money and move the dates, swap something out, or say "later". She says later. Three weeks would break the installation window.</p>
<p>For a full change process and progress tracking with earned value, see """ + PMF + r""".</p>
<h3>Make bad news normal</h3>
<p>Give Renata three things every week: one new risk, one date that moved, one decision needed. A report that is always green is usually not being read, or not being honest.</p>
""", ["Track commitments and forecasts, not only paid invoices.",
      "Use contingency for risks in the scope; new scope needs new money or a swap.",
      "No work on a change until the price, the days and the signature are there."],
 "Draw a table for your current project with budget, committed and forecast for each contract. How much contingency is left after the risks you already know?",
 "In week 30 the forecast is CA$40,000 above the work budget. Contingency was CA$150,000. Open risks have an expected cost of CA$37,000. What is true?",
 ["CA$110,000 is left, which covers the expected risks", "CA$40,000 is left, which only just covers the risks", "Nothing is wrong, since invoices are still below budget", "Contingency should now pay for Mei's third bottle size"], 0,
 "150,000 − 40,000 = 110,000, more than the 37,000 expected cost of open risks."),

step("Common mistakes, and looking back at the benefit", 7, r"""
<p>Most equipment projects that disappoint do so in familiar ways. You can check for them early.</p>
<h3>Eight mistakes to look for</h3>
<ol><li><strong>Falling in love with a machine</strong> at a trade show, then writing the need to fit it.</li>
<li><strong>Using the first rough number</strong> as the budget.</li>
<li><strong>Comparing quoted prices</strong> without the missing scope or the running cost.</li>
<li><strong>Paying almost everything</strong> before the machine works.</li>
<li><strong>Forgetting your own side:</strong> power, floor, permits, people.</li>
<li><strong>Skipping the factory test</strong> to save a trip.</li>
<li><strong>Letting the date win</strong> over a safety check.</li>
<li><strong>Never looking back</strong> to see whether the benefit arrived.</li></ol>
<h3>The look-back at 12 months</h3>
<p>Put the date in the calendar at Gate 3 and name the person. At Tansy Point it is Mei, not Anton, because a project lead should not be the only judge of the project.</p>
<table><thead><tr><th></th><th>Approved</th><th>Real</th></tr></thead><tbody>
<tr><td>Total installed cost</td><td>CA$1,500,000</td><td>CA$1,440,000</td></tr>
<tr><td>Benefit in a year</td><td>CA$400,000</td><td>CA$340,000 in year 1</td></tr>
<tr><td>Simple payback</td><td>3.75 years</td><td>4.2 years, if year 1 repeats</td></tr>
</tbody></table>
<p>The project cost less than approved: CA$90,000 of the contingency was used and CA$60,000 went back. The benefit was lower. The line filled 1.1 million of the 1.3 million outside bottles, saving CA$242,000, and other savings were CA$98,000.</p>
<h3>Ask why, not who</h3>
<p>Size changes took 50 minutes instead of the 30 in the requirements. The line passed its speed test, but nobody had written a size-change test into the contract. The fix was practice, better tools and a standard method. The lesson went into the company's RFQ template: <em>every "must" gets a test</em>.</p>
<h3>Be fair to the numbers</h3>
<p>Compare with the approved case, not with a story written later. Separate what the line changed from what the market changed. If sales fell for everyone, say so. A machine that reached 85% of its benefit in year 1 is not a failure. It is a list of things to improve in year 2.</p>
""", ["Check early for the eight common mistakes, above all letting the date beat safety.",
      "Set the look-back date and owner at the money gate, before the order.",
      "Turn each lesson into a change in a template or checklist."],
 "Choose a machine bought one to three years ago. Find the benefit that was promised and compare it with today. What would you change in the next request for quotation?",
 "A line cost CA$900,000 and was expected to save CA$300,000 a year. In year 1 it saved CA$225,000. What is the simple payback if year 1 repeats?",
 ["4.0 years", "3.0 years", "2.5 years", "5.3 years"], 0,
 "900,000 ÷ 225,000 = 4 years, against 3 years in the approved case."),

step("Your one-page capital project plan", 8, r"""
<p>You now have every part of a sound equipment project. Put them on one page that a busy owner will read, question and sign.</p>
<h3>Fill in the page</h3>
<p>Copy this table and complete the last column. Tansy Point's answers are examples. Every blank is a next action, not a failure.</p>
<table><thead><tr><th>Section</th><th>Tansy Point Foods</th><th>Your project</th></tr></thead><tbody>
<tr><td>1. Need</td><td>Co-packer fills 1.3 million bottles a year at extra cost</td><td></td></tr>
<tr><td>2. Must do</td><td>75 bottles a minute, 500 mL; safeguarded; Canadian electrical approval</td><td></td></tr>
<tr><td>3. Options compared</td><td>Repair; keep co-packing; new line (chosen)</td><td></td></tr>
<tr><td>4. Total installed cost</td><td>CA$1.35M work + CA$0.15M contingency = CA$1.5M; Class 3, CA$1.20M to CA$1.95M</td><td></td></tr>
<tr><td>5. Benefit and payback</td><td>CA$400,000 a year; 3.75 years, or 4.9 at the high cost</td><td></td></tr>
<tr><td>6. Bid choice</td><td>Bid B: CA$54,332 lower life-cycle cost over 10 years at 8%</td><td></td></tr>
<tr><td>7. Contract</td><td>20/20/35/15/10 payments; FCA; delay and performance terms; lawyer reviewed</td><td></td></tr>
<tr><td>8. Site and permits</td><td>Switchboard ordered by week 6; electrical and building permits</td><td></td></tr>
<tr><td>9. Safety on site</td><td>Tansy Point is prime contractor; qualified coordinator; notice of project</td><td></td></tr>
<tr><td>10. Tests</td><td>FAT week 22; SAT weeks 34 and 35; performance test week 38</td><td></td></tr>
<tr><td>11. No-go items</td><td>Any safeguard not working, any untrained person on the line, line not released by food safety, any A item open</td><td></td></tr>
<tr><td>12. Who decides</td><td>Renata: gates and money. Anton: up to CA$5,000. Safety review team: ready to start</td><td></td></tr>
<tr><td>13. Look-back</td><td>Mei, 12 months after start-up</td><td></td></tr>
</tbody></table>
<h3>Test it before the money gate</h3>
<ul><li>Does the project still make sense at the high end of the cost range?</li>
<li>Can each "must" be tested, and who will test it?</li>
<li>How much is unpaid on the day the machine first runs?</li>
<li>Have operators and maintenance read the page?</li></ul>
<h3>Your first week</h3>
<ol><li>Write the need in two sentences, with a number.</li>
<li>Walk the site with operations and maintenance.</li>
<li>List the musts and one test for each.</li>
<li>List the costs around the machine.</li>
<li>Book Gate 1, with the person who decides.</li></ol>
<h3>Where to go next</h3>
<ul><li><strong>Project Management Fundamentals:</strong> charters, schedules, critical path and progress tracking.</li>
<li><strong>FEED and Process Design Fundamentals:</strong> how a process plant is defined before the investment decision.</li>
<li><strong>Equipment Sizing for Process Engineers:</strong> check a vendor's numbers before you buy.</li>
<li><strong>Process Safety and HAZOP Fundamentals:</strong> for projects with hazardous materials.</li>
<li><strong>Maintenance and Reliability Basics:</strong> keep the new line running.</li></ul>
<p>This course is general education. Before you spend, sign or start, use qualified engineers, a construction lawyer, your accountant and the current rules from WorkSafeBC and Technical Safety BC.</p>
""", ["One page should show the need, cost range, tests, no-go items and who decides.",
      "Test the plan at the high end of the cost range before approval.",
      "Agree the no-go items and the look-back date before you order."],
 "Fill in the page for a real or possible project this week. Then ask an operator and a maintenance technician, 'What is missing?'",
 "Which question best tests a capital plan before the money gate?",
 ["Does it still pay back at the high end of the range?", "Is the total close to what the owner hoped to spend?", "Did the supplier agree to hold the price for a month?", "Is the machine newer than the one competitors use?"], 0,
 "The cost can end high in the range. A plan that works only at the best number is weak."),
]

SCEN = dict(
 start="drawings",
 curve_title="Projected line performance in the first 12 weeks of production", curve_from_start=True, curve_start="start-up",
 curve_you="Your line", curve_ref="A well-controlled project", outcome_label="Outcome · 12 weeks after start-up",
 meters=[dict(key="adoption", label="Project control", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=45)],
 nodes={
  "drawings": dict(week="Week 5", title="Sign the drawings today?",
   text="The supplier's layout drawings have arrived. The sales manager says you must approve them today or lose your place in the factory. Mei and Devon have not seen them. Approval is planned for the end of week 6.",
   choices=[
    dict(label="Approve today. A late start would hurt everything after it.", next="fat", fx=dict(adoption=-8, trust=-7),
         why="Your plan still has time. An error approved now becomes your change order later."),
    dict(label="Take two days: check the drawings against the requirements with Mei and Devon, then approve with written corrections.", next="fat", fx=dict(adoption=10, trust=9),
         why="Changes are cheapest on paper. The people who will run and repair the line find what others miss."),
    dict(label="Hold approval and ask for a price to add a third bottle size first.", next="fat", fx=dict(adoption=-5, trust=-2),
         why="This is new scope, with new cost and time. It needs a decision from Renata, not a pause in the approval."),
   ]),
  "fat": dict(week="Week 22", title="The factory test fails",
   text="The line reaches 77% test efficiency, not 85%. One guard door on the capper does not stop the machine. The supplier wants to ship on Friday. You have a two-week buffer.",
   choices=[
    dict(label="Refuse to ship. Have both faults repaired, then repeat the full safety and running tests.", next="site", fx=dict(adoption=11, trust=8),
         why="It uses the buffer for what it was made for. The factory has the tools, and the 35% payment is still in your hands."),
    dict(label="Accept the guard repair from a video, and check the speed at your plant.", next="site", fx=dict(adoption=-7, trust=-6),
         why="A video is not a test. You would also give up your strongest position before the speed is proven."),
    dict(label="Ship on Friday with a written promise that both will be fixed on site.", next="site", fx=dict(adoption=-10, trust=-8),
         why="Repairs at your plant are slower and cost more, and a machine with a failed guard would be on your floor."),
   ]),
  "site": dict(week="Week 31", title="Two crews, one space",
   text="Riggers are ready to lift the filler. Electricians are working below the lift path. Each foreman says the other crew should move. Tansy Point is the prime contractor.",
   choices=[
    dict(label="Let the foremen settle it. Each company is responsible for its own workers.", next="ready", fx=dict(adoption=-9, trust=-8),
         why="Each employer has duties, but the prime contractor must make sure that the work is coordinated. That is Tansy Point."),
    dict(label="Send both companies an email reminding them to work safely, and let the lift go ahead.", next="ready", fx=dict(adoption=-8, trust=-6),
         why="A reminder does not move anyone out from under the load."),
    dict(label="Hold the lift, clear the area, and have the coordinator set a new order of work with both foremen.", next="ready", fx=dict(adoption=9, trust=10),
         why="Overlapping work is separated before the hazard exists. It costs an hour or two."),
   ]),
  "ready": dict(week="Week 35", title="The big order",
   text="The pre-start-up safety review is this afternoon. One light curtain, a safety device that stops the machine when a person crosses it, keeps tripping. Somebody has bypassed it. A key customer expects bottles on Monday.",
   choices=[
    dict(label="Start on time, at half speed, with a supervisor watching that area.", next="test", fx=dict(adoption=-12, trust=-10),
         why="Speed and a watcher do not replace a safeguard. Bypassing it also breaks the OHS Regulation (section 4.12)."),
    dict(label="Record no-go. Stop and lock out the line, remove the bypass, repair and retest the light curtain, repeat the review, and ask the co-packer to cover Monday.", next="test", fx=dict(adoption=12, trust=11),
         why="An open safety item is always no-go. The customer problem is solved in a different way."),
    dict(label="Record go with conditions, and repair the light curtain within one week.", next="test", fx=dict(adoption=-11, trust=-9),
         why="Conditions are for items that do not affect safety. This one does."),
   ]),
  "test": dict(week="Week 38", title="83% is nearly 85%",
   text="The four-hour performance test gives 83%. The contract says 85%. The supplier's technician flies home tomorrow and asks you to sign the acceptance, which releases the last 10%.",
   choices=[
    dict(label="Do not sign. Record the result, agree a repair list and date, and repeat the full test before paying.", next=None, fx=dict(adoption=10, trust=7),
         why="The contract test is the agreed proof. The last payment is your reason for the supplier to stay."),
    dict(label="Sign, and ask for an email promising to fix the label jams.", next=None, fx=dict(adoption=-8, trust=-5),
         why="After acceptance you have a promise and no payment to hold. The jams stay with Mei."),
    dict(label="Reject the whole line and tell the technician to leave the site.", next=None, fx=dict(adoption=-6, trust=-7),
         why="The gap is small and can be repaired. The contract allows a repeat test, and you need the technician to do it."),
   ]),
 },
 endings=[
  dict(min=77, title="Proven and running", text="The line started safely, passed its tests and reached its planned output. Mei and Devon own it, and the last payment was made for a result."),
  dict(min=55, title="Running, with a tail", text="The line makes bottles, but open items and small stops keep costing time. Finish the list, then change your templates so that it does not happen again."),
  dict(min=0, title="Installed, not proven", text="The machine is on the floor, but the tests, safety steps or payments were given away too early. Look back at the choices that cost the most and try again."),
 ],
 note="A teaching simulation. The effects are illustrative, not measured. Never start real equipment until its safety checks are complete.",
)

course = dict(
 id="managing-capital-and-equipment-projects",
 title="Managing Capital and Equipment Projects",
 tagline="Buy, install and start a new machine or line with fewer surprises, from the first idea to the look-back at benefits.",
 summary=("Learn to run an equipment project: stage gates, total installed cost, comparing bids, contract terms, acceptance tests and a safe start-up. "
          "This free course is for plant and operations managers, engineers, maintenance leads and owners. You will follow a fictional sauce maker near Vancouver, BC "
          "as it buys a CA$1.5 million bottling line. You will compare two bids on life-cycle cost, practise hard decisions in a simulation, and finish with a "
          "one-page capital project plan. General education, not engineering, legal or financial advice."),
 audience=["Plant and operations managers who are buying a machine or a line",
           "Project and process engineers who lead equipment projects",
           "Maintenance leads who will have to keep the equipment running",
           "Owners and general managers who approve the spending"],
 outcomes=["Set up stage gates and say what each gate decides",
           "Write testable requirements and build a total installed cost with a range",
           "Compare bids on technical fit, comparable price and life-cycle cost",
           "Ask the right questions about payments, delivery terms, guarantees and BC holdbacks",
           "Plan site work, contractor safety, acceptance tests and a go or no-go review",
           "Control changes, hand over well and fill in a one-page capital project plan"],
 modules=[
  dict(title="Decide What You Need", summary="Why capital projects are different, stage gates, requirements and the full installed cost.", steps=M1),
  dict(title="Buy It Well, with Numbers", summary="The request for quotation, fair bid comparison, contract terms and life-cycle cost.", steps=M2),
  dict(title="Build It and Start It Safely", summary="Site readiness, contractors, factory and site tests, and the path to a proven line.", steps=M3),
  dict(title="Hand Over, Control and Learn", summary="Handover, change orders, common mistakes, the look-back and your one-page plan.", steps=M4),
 ],
 labs=[
  dict(id="cp-gates", type="classify", title="Which gate decides this?", after_step=4,
       intro="Nine questions came up at Tansy Point Foods, the course's fictional case company. Choose the gate where each one must be answered, then check your answers.",
       config=dict(categories=["1. Need", "2. Option", "3. Money", "4. Ready to start"], items=[
        dict(text="Is paying a co-packer to fill 1.3 million bottles a year a problem worth CA$15,000 of study?", answer=0, why="Gate 1 asks whether the problem is worth studying."),
        dict(text="Should we repair the old line, keep co-packing, or develop a new line?", answer=1, why="Gate 2 compares the options and picks one to develop."),
        dict(text="Do we commit CA$1.5 million, based on a Class 3 estimate and firm quotes?", answer=2, why="Gate 3 commits the full budget."),
        dict(text="Has every operator been trained and checked on the new procedures?", answer=3, why="Gate 4 confirms that people and equipment are ready to run with product."),
        dict(text="May we sign the equipment order and pay the deposit?", answer=2, why="Orders and deposits wait until the money gate is passed."),
        dict(text="Do all emergency stops and guard doors work, with test records?", answer=3, why="Gate 4 is the safety review before product. A failed safeguard means no-go."),
        dict(text="Which solution gives enough speed at a reasonable cost, using Class 4 estimates?", answer=1, why="A Class 4 estimate is good enough to compare options."),
        dict(text="Is the possible benefit large enough, looking only at a rough Class 5 cost?", answer=0, why="A rough number is enough to decide whether to study."),
        dict(text="Is the design basis signed, and does the project still pay back at the high end of the cost range?", answer=2, why="These must be settled before the full commitment."),
       ])),
  dict(id="cp-bids", type="calc", title="Compare two bids on life-cycle cost", after_step=8,
       intro="The first numbers are Tansy Point's two bids from Lessons 6 and 8. Change the years to 5, or raise the Bid B price by CA$45,000 for a weaker dollar, and watch the last line. Then try your own bids. The free workbook has the same comparison with more cost lines.",
       config=dict(calc="bid_compare", note="A simple model: yearly costs stay flat and are counted at the end of each year. It leaves out tax, inflation, downtime, resale value and installation cost. Use comparable prices from Lesson 6. This is a teaching tool, not financial advice.")),
  dict(id="cp-sim", type="scenario", title="From order to first bottles", after_step=14,
       intro="You are Anton, project lead at Tansy Point Foods, a fictional sauce maker near Vancouver. Make five decisions between the order and the performance test, and watch project control and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=2, type="timeline", kicker="Spend in stages", title="Four gates, four questions", caption="Click each gate to see its question and what Tansy Point brought.",
       config=dict(phases=[
        dict(label="Gate 1", title="Need", items=["Is it worth studying?", "Class 5 estimate: CA$1.1M", "Released: CA$15,000 for a study"]),
        dict(label="Gate 2", title="Option", items=["Which solution do we develop?", "Class 4 estimate: CA$1.3M", "Released: CA$45,000 for design and quotes"]),
        dict(label="Gate 3", title="Money", items=["Do we commit the full budget?", "Class 3 estimate: CA$1.5M", "Orders may be signed only after this gate"]),
        dict(label="Gate 4", title="Ready to start", items=["Is it safe to run with product?", "Safeguards tested, people trained", "Any open safety item means no-go"])])),
  dict(step=4, type="bars", kicker="CA$1.5 million", title="Where the money goes", caption="The machine is the largest bar, but almost half of the money goes elsewhere.",
       config=dict(unit="thousand dollars", items=[dict(label="Equipment", value=800, highlight=True), dict(label="Electrical", value=150), dict(label="Contingency", value=150),
                          dict(label="Installation", value=120), dict(label="Engineering", value=100), dict(label="Building", value=90), dict(label="Start-up", value=90)],
                   note="Total installed cost: CA$1,500,000. Equipment is 53%. Start-up includes training and temporary co-packing.")),
  dict(step=7, type="stack", kicker="Pay for proof", title="Five payments, five proofs", caption="Click each layer, from the first payment at the bottom to the last at the top.",
       config=dict(top_label="Supply price: €450,000", hint="Read from the bottom up. The top two layers, 25% of the price, wait for tests at the plant.",
                   layers=[dict(label="20% · Order", text="€90,000 at signing, secured by a bank guarantee."),
                           dict(label="20% · Drawings", text="€90,000 when Tansy Point has reviewed and approved the drawings, also secured by the bank guarantee."),
                           dict(label="35% · Factory test", text="€157,500 when the factory acceptance test is passed, before shipping."),
                           dict(label="15% · Site test", text="€67,500 when the site acceptance test is passed at Tansy Point."),
                           dict(label="10% · Performance", text="€45,000 when the performance test is passed and the final documents have arrived.")])),
  dict(step=11, type="compare", kicker="Test twice", title="Factory test and site test", caption="Switch between the two. One does not replace the other.",
       config=dict(neutral=True,
                   left=dict(title="Factory test (FAT)", points=["At the supplier's factory, before shipping", "Finds design and build faults", "Repairs are quick: tools and people are nearby", "Releases the 35% payment"]),
                   right=dict(title="Site test (SAT)", points=["At your plant, after installation", "Finds shipping, installation and connection faults", "Uses your power, air and conveyors", "Releases the 15% payment"]))),
  dict(step=12, type="flow", kicker="Prove, then run", title="From installed to proven", caption="Click each step. The safety check comes before the first motion, and the safety review comes before product.",
       config=dict(steps=[dict(label="Built", text="Mechanical completion: built to the drawings, checked and signed."),
                          dict(label="Safety check", text="Before any motor turns: electrical work inspected as required, guards on, emergency stop circuits tested."),
                          dict(label="Trial runs", text="Commissioning. " "Each part alone, then together, empty and then on water."),
                          dict(label="Site test", text="Key factory checks repeated with your utilities."),
                          dict(label="Gate 4", text="Pre-start-up safety review, including food safety: go, go with conditions, or no-go."),
                          dict(label="Start-up", text="Product at low speed, then higher in steps."),
                          dict(label="Final test", text="Performance test. " "Four hours at 75 bottles a minute, at least 15,300 good bottles.")])),
  dict(step=15, type="cycle", kicker="After start-up", title="The look-back loop", caption="Click each stage. One project's lesson becomes the next project's standard.",
       config=dict(center="12 months", stages=[
        dict(label="Measure", text="Real cost CA$1,440,000; benefit CA$340,000 in year 1."),
        dict(label="Compare", text="Against the approved case: CA$1,500,000 and CA$400,000 a year."),
        dict(label="Explain", text="Size changes took 50 minutes, not 30, and nobody had written a test for them."),
        dict(label="Improve", text="Practice, better tools and a standard method for size changes."),
        dict(label="Update", text="New line in the RFQ template: every must gets a test.")])),
 ],
 exam=[
  E("Why do capital projects put so much effort in before the order?",
    ["Changes on paper cost far less than changes in steel", "Suppliers will not quote until a design is complete", "The law requires a design study for every purchase", "It allows the team to skip the acceptance tests later"], 0,
    "Early changes are cheap. After the order they become change orders and rework."),
  E("A supplier offers 8% off for a deposit this week. The money gate is next month. What should the project lead do?",
    ["Keep to the gate and ask to extend the offer", "Pay it, because a deposit is not the full commitment", "Pay it and tell the sponsor at the next gate meeting", "Skip the gate, since the discount proves the case"], 0,
    "A deposit is a commitment. It belongs behind Gate 3."),
  E("Which statement is a testable requirement?",
    ["Two people finish the daily wash in 40 minutes", "The machine must be robust and simple to clean", "The supplier must be a leader in its own market", "The controls should be modern and user friendly"], 0,
    "It has a task, a number and a condition."),
  E("A line must make 2,400,000 packs a year in 2,000 hours at 60% OEE. What speed does it need?",
    ["2,000 packs an hour", "1,200 packs an hour", "720 packs an hour", "3,000 packs an hour"], 0,
    "2,400,000 ÷ (2,000 × 0.60) = 2,000 packs an hour."),
  E("What decides the class of a cost estimate in the AACE system?",
    ["How well the project has been defined", "How large the total cost of the project is", "How many quotes the buyer has collected", "How much accuracy the owner has asked for"], 0,
    "The class follows the maturity of the project definition. The accuracy range follows from it."),
  E("A Class 3 estimate is CA$2.0 million. Using the widest typical range of −20% to +30%, what range should you report?",
    ["CA$1.6 million to CA$2.6 million", "CA$1.8 million to CA$2.2 million", "CA$1.0 million to CA$4.0 million", "CA$1.4 million to CA$2.4 million"], 0,
    "2.0 × 0.80 = 1.6 and 2.0 × 1.30 = 2.6."),
  E("What does total installed cost include that a quoted machine price often leaves out?",
    ["Power, building work, testing and training", "The yearly energy and repair costs for ten years", "The profit that the new line will bring in", "Costs already spent on the previous machine"], 0,
    "TIC covers everything until the equipment runs. Running costs belong to life-cycle cost."),
  E("Two bids arrive. One includes installation supervision and the other does not mention it. What comes first?",
    ["Ask, then put both prices on the same basis", "Choose the lower price and negotiate it later", "Remove the bid that does not mention it", "Assume that both include it, as is normal"], 0,
    "Find the gap and price it before you compare."),
  E("A bid is €300,000. The rate moves from CA$1.60 to CA$1.70 per euro before you pay. What happens to the cost?",
    ["It rises by CA$30,000", "It falls by CA$30,000", "It rises by CA$3,000", "It stays the same"], 0,
    "300,000 × 0.10 = CA$30,000 more."),
  E("Machine X costs CA$200,000 and CA$30,000 a year to run. Machine Y costs CA$240,000 and CA$20,000 a year. Ignore discounting. Which costs less over 6 years?",
    ["Y, by CA$20,000", "X, by CA$20,000", "X, by CA$40,000", "They cost the same"], 0,
    "X: 200,000 + 180,000 = 380,000. Y: 240,000 + 120,000 = 360,000."),
  E("Bid B costs more to buy and less to run. The discount rate is raised and nothing else changes. What happens to B's advantage?",
    ["It shrinks: later savings count for less", "It grows, because later savings count for more", "It stays the same, because the prices are fixed", "It doubles, because both bids are discounted"], 0,
    "A higher rate reduces the present value of future savings."),
  E("Which payment plan gives the buyer the best protection if the line does not perform?",
    ["10% held until the performance test is passed", "All of it paid when the machine is delivered", "50% at order and 50% on the shipping date", "Equal monthly payments up to the delivery date"], 0,
    "Money linked to proof keeps the supplier interested in the result."),
  E("Under BC's Builders Lien Act, what is the usual holdback on a contract where a lien may arise?",
    ["10% of the greater of work value or payments", "5% of the final invoice once the work is done", "20% of the contract price, paid at the start", "Any amount that both parties decide to write in"], 0,
    "Section 4 sets 10% of the greater of the value provided and the payments made. Ask a construction lawyer how it applies to you."),
  E("A pump skid is needed on site in week 30. Delivery takes 18 weeks and you want a 2-week buffer. What is the latest order week?",
    ["Week 10", "Week 12", "Week 14", "Week 20"], 0,
    "30 − 18 − 2 = week 10."),
  E("The electrical contractor and the riggers will be on your site at the same time. When is another company, not you, the prime contractor?",
    ["When a written agreement with you says so", "When it has more workers on site than you do", "When its contract price is the highest one", "When it has offered by phone to coordinate"], 0,
    "In BC, without a written agreement, the owner of the workplace is the prime contractor."),
  E("At the factory test, speed is good but one emergency stop fails. The truck is booked for tomorrow. What is the right step?",
    ["Repair it and repeat the safety test before shipping", "Ship it and add the item to the site test list", "Ship it, since the stop will be rewired on site anyway", "Accept a photo of the repair and release the truck"], 0,
    "A failed safety test is repaired and tested again at the factory."),
  E("When must guards be in place and emergency stop circuits be tested on a newly installed packaging line?",
    ["Before the first motor turns", "Before the performance test", "Before the final payment", "Before product is sold"], 0,
    "Moving machinery is a hazard from its first turn, even when it is empty."),
  E("In the contract, a 4-hour test at 100 packs a minute needs 85% test efficiency. The line makes 20,160 good packs. What is the result?",
    ["84%: a fail, so repair and test again", "84%: a pass, because it rounds up to 85%", "88%: a pass, so release the last payment", "80%: a fail, so reject the complete line"], 0,
    "100 × 240 = 24,000 possible. 20,160 ÷ 24,000 = 84%, below the agreed 85%."),
  E("Halfway through, production asks for an extra product size that is not in the scope. How should it be paid for?",
    ["With new money or a swap, if the sponsor agrees", "From contingency, because contingency is unused", "By the supplier, as part of its normal warranty", "From the training budget, as it helps operators"], 0,
    "Contingency covers risks in the agreed scope. New scope is a new decision."),
  E("Who is the best person to check the benefit 12 months after start-up?",
    ["A user of the line, named at the money gate", "The project lead alone, as the best informed", "The equipment supplier, during its last visit", "Nobody, once the last payment has been made"], 0,
    "Name an owner and a date before you order, and do not let the project judge itself."),
 ],
)

# Deep version: second layer of each core lesson, practice problems, capstone case, question bank and workbook.
for _n, _s in enumerate([s for m in course["modules"] for s in m["steps"]], 1):
    if _n in DEEP:
        _s["deeper"] = dict(title=DEEP[_n][0], html=DEEP[_n][1].strip())
    if _n in PRACTICE:
        _s["practice"] = [list(p) for p in PRACTICE[_n]]
for _q, _m in zip(course["exam"], EXISTING_MODULE):
    _q["m"] = _m
for _m, _q in EXTRA:
    _q["m"] = _m
    course["exam"].append(_q)
course["exam_draw"] = 20
course["labs"].append(CASE)
course["time_text"] = "4 to 7 h"
course["workbook"] = dict(href="assets/downloads/Chmltech_Capital_Project_Workbook.xlsx", label="Capital Project Workbook")

if __name__ == "__main__":
    write(course, "capital-projects", __file__, lengths=True, shuffle_seed=2404, links=True)
