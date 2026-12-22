"""Source for content/courses/erp-selection.json (run: python3 content/courses/src/erp_selection.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

from _diagrams import swimlane
import _illustrations as IL

Q2C_NOW = swimlane("q2cnow", "Cedar Ridge Foods: current quote-to-cash process, with six numbered pain points",
    ["Customer", "Sales desk", "Warehouse", "Accounts"], {
        "o1": (0, 0, "Sends order:|email, phone|or portal", "end"),
        "s1": (1, 1, "Types order|into a|spreadsheet", "", 1),
        "s2": (1, 2, "Phones the|warehouse to|check stock", "", 2),
        "w2": (2, 2, "Checks the|shelf and|calls back", ""),
        "s3": (1, 3, "Re-keys order|into accounting|package", "sys", 1),
        "w4": (2, 4, "Picks from a|printed list", "", 3),
        "w5": (2, 5, "Writes lot|numbers on the|packing slip", "", 4),
        "a6": (3, 6, "Keys invoice|from the|packing slip", "sys", 5),
        "o7": (0, 7, "Pays the|invoice", "end"),
        "a7": (3, 7, "Matches|payment, chases|from memory", "", 6)},
    [("o1", "s1", "order"), ("s1", "s2", ""), ("s2", "w2", "call"), ("w2", "s3", ""), ("s3", "w4", "list"),
     ("w4", "w5", ""), ("w5", "a6", "slip"), ("a6", "o7", "invoice"), ("o7", "a7", "payment")], 8,
    [("", "Person, manual"), ("sys", "Spreadsheet or accounting package"), ("end", "Customer")], min_w=980)

Q2C_FUTURE = swimlane("q2cnew", "Cedar Ridge Foods: future quote-to-cash process in the new system",
    ["Customer", "Sales desk", "New system", "Warehouse", "Accounts"], {
        "f0": (0, 0, "Orders by EDI,|web store or|email", "end"),
        "f1": (1, 1, "Reviews draft|of each|emailed order", "human"),
        "f2": (2, 1, "Imports EDI|and web orders;|checks stock", "sys"),
        "f3": (2, 2, "Confirms order,|reserves stock,|checks credit", "sys"),
        "f4": (3, 3, "Picks by|scanner; lots|captured", ""),
        "f5": (2, 4, "Posts shipment;|emails invoice|same day", "sys"),
        "f6": (0, 5, "Pays the|invoice", "end"),
        "f7": (4, 5, "Bank feed|matched; reviews|overdue alerts", "human")},
    [("f0", "f1", "email"), ("f0", "f2", "EDI, web"), ("f1", "f3", "approved", "start"), ("f2", "f3", ""), ("f3", "f4", ""),
     ("f4", "f5", "scans"), ("f5", "f6", "invoice"), ("f6", "f7", "payment")], 6,
    [("", "Person"), ("human", "Person reviews or approves"), ("sys", "New system, automatic"), ("end", "Customer")])

M1 = [
step("Signs you have outgrown your systems", 6, """
<p>Most SMEs start with accounting software, spreadsheets and email. That works until growth, complexity or customer expectations outpace it. Knowing the warning signs helps you decide when new software is worth the cost and disruption.</p>
<h3>Common signs</h3>
<ul><li><strong>Re-keying:</strong> the same order, customer or product is typed into several systems or spreadsheets.</li>
<li><strong>No single view:</strong> nobody can quickly say what is in stock, what is on order or what a customer owes.</li>
<li><strong>Reporting takes days:</strong> month-end and management reports are assembled by hand.</li>
<li><strong>Errors and rework:</strong> wrong prices, missed orders, shipping mistakes and inventory that never matches.</li>
<li><strong>Key-person dependence:</strong> critical processes live in one person's spreadsheet or head.</li>
<li><strong>Growth limits:</strong> new locations, product lines, e-commerce or customer requirements, such as lot traceability or EDI, can't be supported.</li>
<li><strong>Unsupported software:</strong> the current system is old, unsupported or no longer secure.</li></ul>
""" + IL.fig(IL.islands(), "Figure: the same order typed again and again between separate tools (left), against one shared system where it is entered once (right). Illustrative.") + """
<h3>Software is not always the answer</h3>
<p>Some problems come from unclear processes, untrained staff or poor data rather than the software itself. A new system on top of a broken process automates the mess. Before shopping, ask whether better use of current tools, cleaner data or a fixed process would solve the problem.</p>
<h3>What this course covers</h3>
<p>This course walks through the full path: understanding needs, building a business case, writing requirements, shortlisting, running scripted demonstrations, scoring, comparing total cost, negotiating contracts, choosing an implementation partner and preparing for a successful go-live. It applies to ERP and to other major business software, such as CRM and warehouse management systems. Module 5 covers the AI features, automation and integrations that now come with most business software. A fictional food distributor, Cedar Ridge Foods, is followed through every lesson, and lesson 19 pulls the pieces together.</p>
<p><strong>Read more:</strong> <a href="../post/the-ultimate-guide-to-choosing-the-right-erp-for-your-business.html">Choosing and implementing an ERP for a small or mid-sized business</a>.</p>
""", ["Re-keying, no single view, slow reporting and errors are signs of outgrown systems.", "Growth needs such as traceability or e-commerce can force a change.", "Check whether process, data or training fixes would solve the problem first."],
 "List the five biggest system frustrations in your business, with an example and an estimate of hours lost per week for each.",
 "Which is a strong sign a business has outgrown its systems?", ["Staff sometimes take a long lunch break on busy days", "The same order is re-keyed into several systems and spreadsheets", "The office Wi-Fi drops out for a few minutes now and then", "Managers review the sales report once a month with the team"], 1,
 "Re-keying shows systems aren't connected and creates errors and wasted time."),
step("Types of business software", 7, """
<p>Before choosing, understand what each type of system does and how they fit together.</p>
<table><thead><tr><th>System</th><th>Main job</th><th>Typical functions</th></tr></thead><tbody>
<tr><td>Accounting</td><td>Financial records</td><td>General ledger, invoicing, payables, receivables, bank reconciliation, financial statements</td></tr>
<tr><td>ERP (enterprise resource planning)</td><td>Run operations and finance on one database</td><td>Sales orders, purchasing, inventory, manufacturing, costing, plus accounting</td></tr>
<tr><td>CRM (customer relationship management)</td><td>Manage customers and sales</td><td>Contacts, leads, opportunities, quotes, activities, marketing, service cases</td></tr>
<tr><td>WMS (warehouse management system)</td><td>Run the warehouse in detail</td><td>Bin locations, directed picking, scanning, cycle counts, shipping</td></tr>
<tr><td>MES (manufacturing execution system)</td><td>Run the shop floor</td><td>Work orders, scheduling, machine data, quality and labour tracking</td></tr>
<tr><td>E-commerce and EDI</td><td>Online and electronic ordering</td><td>Web store, customer portals, electronic orders and invoices with large customers</td></tr>
</tbody></table>
<h3>Suite versus best of breed</h3>
<p>A <strong>suite</strong> offers many functions from one vendor on one database: fewer integrations and one source of truth, but some modules may be weaker than specialists. <strong>Best of breed</strong> combines specialist systems, such as an ERP with a separate CRM and WMS: deeper functions where you need them, but more integrations to build and maintain. Many SMEs choose an ERP suite and add one or two specialist systems where their needs are demanding.</p>
<h3>Cloud versus on-premises</h3>
<p>Most new SME software is cloud-based (software as a service): subscription pricing, vendor-managed updates and security, and access from anywhere. On-premises software runs on your own servers: more control and possibly lower long-term licence cost, but you handle hardware, updates and security. Cloud is the default for most SMEs today unless there is a specific reason otherwise.</p>
<h3>The AI and automation layer</h3>
<p>Most business software now adds a layer on top of its records: <strong>AI assistants</strong> that draft, summarize and answer questions; <strong>AI agents</strong> that carry out multi-step tasks such as turning an emailed order into a draft sales order; <strong>workflow tools</strong> for approvals and alerts; and <strong>integration tools</strong> that move data between systems. This layer only works as well as the data and processes underneath it, so it is part of the selection, not a substitute for it. Module 5 covers it in detail.</p>
<p>Examples of SME-focused systems include QuickBooks, Sage, Xero, Acumatica, Microsoft Dynamics 365 Business Central, Oracle NetSuite, Odoo and SAP Business One; there are many others, including industry-specific options. These are examples, not recommendations. Some Read-more links in this course use Microsoft Dynamics 365 Business Central as a worked example of one product, because Chmltech has written about it in depth. Chmltech is not a reseller or partner of any software vendor, and those examples are not recommendations. The lab after this lesson asks you to match functions to systems.</p>
<p><strong>Read more:</strong> <a href="../post/10-best-erp-systems-for-small-and-medium-sized-enterprises.html">10 ERP systems for small and mid-sized businesses</a> and <a href="../post/do-we-need-a-wms-yet-when-spreadsheets-stop-scaling.html">Do we need a WMS yet?</a></p>
""", ["Accounting, ERP, CRM, WMS, MES and e-commerce systems each have a distinct job.", "Suites reduce integrations; best of breed gives depth where you need it.", "Cloud is the usual default for SMEs; on-premises suits specific needs."],
 "Draw your current systems as boxes with arrows showing where data is passed by hand or by integration. Circle the biggest gap.",
 "What is the main advantage of an ERP suite over separate systems?", ["It is always cheaper than any mix of specialist systems", "Many functions share one database, reducing integrations and duplicate data", "It needs no training because every screen works the same way for every user", "It replaces the need for staff in finance and operations"], 1,
 "A shared database gives one source of truth with fewer integrations."),
step("Map your processes before shopping for software", 14, """
<p>The most common selection mistake is shopping for software before understanding the business's own processes. Vendors then lead the conversation with their features rather than your needs.</p>
<h3>Map the core processes</h3>
<p>Map the main end-to-end processes as they work today, with the people who do them:</p>
<ul><li><strong>Quote to cash:</strong> enquiry, quote, order, fulfilment, invoice, payment.</li>
<li><strong>Procure to pay:</strong> requisition, purchase order, receipt, supplier invoice, payment.</li>
<li><strong>Plan to produce</strong> (for manufacturers): forecast, plan, materials, production, quality.</li>
<li><strong>Inventory:</strong> receiving, put-away, storage, counting, picking, shipping.</li>
<li><strong>Record to report:</strong> month-end close and management reporting.</li></ul>
<h3>How to map a process, step by step</h3>
<ol><li><strong>Fix the start and the end.</strong> Quote to cash starts when a customer asks for a price or places an order, and ends when their payment is matched in the bank.</li>
<li><strong>Choose the lanes.</strong> One lane for each role or team that touches the process, including the customer. Systems and spreadsheets appear as steps, not lanes.</li>
<li><strong>Walk real work with the people who do it.</strong> Follow two or three recent orders from start to end, using sticky notes on a wall or a whiteboard. Map what actually happens, not what the procedure manual says.</li>
<li><strong>Record each step.</strong> Who does it, what they do, which system or spreadsheet they use, how long it takes and how often it happens.</li>
<li><strong>Number the pain points.</strong> Re-keying, waiting, phone calls for information, errors, workarounds and missing data each get a number on the map and a line in a table.</li>
<li><strong>Measure a few things.</strong> Volume per week, staff hours, error rates and the elapsed time from start to end. These become the baseline for your business case.</li>
<li><strong>Sketch the future state.</strong> Redraw the map as it should work, then turn each pain point into a requirement.</li></ol>
<p>Keep each map to one page, roughly 8 to 15 steps. List exceptions such as returns, backorders and credit holds separately rather than squeezing them onto the main map; they become test scenarios later.</p>
<h3>Case study: quote to cash at Cedar Ridge Foods</h3>
<p>Cedar Ridge Foods is the fictional food distributor followed through this course: 48 staff in the Fraser Valley, selling to grocery chains, restaurants and through a web store, about 180 orders a week. Its sales, warehouse and accounts staff mapped three recent orders in a two-hour session. This is the current process:</p>
<div style="overflow-x:auto;margin:16px 0 4px">""" + Q2C_NOW + """</div><p style="margin:0 0 16px;font-size:14px">Scroll sideways to see the whole process, or <a href="../assets/media/courses/erp-quote-to-cash-current.png">open the diagram full size</a>.</p>
<table><thead><tr><th>#</th><th>Pain point</th><th>What they measured</th></tr></thead><tbody>
<tr><td>1</td><td>Each order is typed twice: into a spreadsheet, then into the accounting package</td><td>About 14 hours a week across three people</td></tr>
<tr><td>2</td><td>No live stock figure; sales phones the warehouse</td><td>About 40 calls a day; customers wait for confirmation</td></tr>
<tr><td>3</td><td>Picking from a printed list, with no scan check</td><td>About 2% of order lines picked wrong</td></tr>
<tr><td>4</td><td>Lot numbers handwritten on packing slips</td><td>A mock recall took two days to trace</td></tr>
<tr><td>5</td><td>Invoices keyed from returned packing slips</td><td>Invoices go out 2 to 3 days after shipping</td></tr>
<tr><td>6</td><td>No overdue alerts; follow-up depends on memory</td><td>Customers pay 52 days after invoice on average</td></tr>
</tbody></table>
<p>From enquiry to invoice, an order took about three and a half days. Several problems could be fixed at once without new software: the team agreed a cut-off time for same-day picking and a weekly overdue list from the accounting package. The rest pointed to new software. The future process, as the team sketched it:</p>
<div style="overflow-x:auto;margin:16px 0 4px">""" + Q2C_FUTURE + """</div><p style="margin:0 0 16px;font-size:14px"><a href="../assets/media/courses/erp-quote-to-cash-future.png">Open the diagram full size</a></p>
<h3>From pain points to requirements</h3>
<table><thead><tr><th>Pain point</th><th>Requirement it produced</th></tr></thead><tbody>
<tr><td>1 Typed twice</td><td>EDI and web-store orders import automatically; emailed orders become drafts for review</td></tr>
<tr><td>2 No live stock</td><td>Available stock and credit status shown on the order screen</td></tr>
<tr><td>3 Picking errors</td><td>Scanner picking that checks item and quantity</td></tr>
<tr><td>4 Handwritten lots</td><td>Lot numbers captured at receiving and picking; trace forward and back in minutes</td></tr>
<tr><td>5 Late invoices</td><td>Invoice created and emailed when the shipment is posted</td></tr>
<tr><td>6 Late payments</td><td>Bank feed matching and overdue alerts</td></tr>
</tbody></table>
<p>Several of these became the must-haves in lesson 19, and the measures became the five goals in the business case (lesson 4): no re-keying of grocery-chain and web orders, any lot traced within two hours, close in 6 days, 97% stock accuracy and collections in 42 days.</p>
<h3>What makes you different</h3>
<p>Identify the few processes that are genuinely unusual or give you an advantage, such as complex product configuration, special pricing or unique compliance needs. These deserve the closest attention in selection. For standard processes like payables, adopting the software's standard way of working is usually cheaper and easier than customizing it.</p>
<p>Process maps also become the backbone of your requirements and the scripts for vendor demonstrations, covered later in the course.</p>
<p><strong>Read more:</strong> <a href="../post/essentials-of-effective-process-documentation.html">Process documentation people use: swim lanes and steps</a> and <a href="../post/how-to-perform-a-successful-business-process-optimization.html">Business process optimization: map, measure, redesign</a>.</p>
""", ["Map end-to-end processes before talking to vendors, walking real orders with the people who do the work.", "Number and measure each pain point, then sketch the future process.", "Turn pain points into requirements; adopt standard ways for standard processes."],
 "Map your quote-to-cash process as a swim lane with your team, following two or three real orders. Number every re-keying step, delay and spreadsheet, and measure the hours and errors for each.",
 "For a standard process such as paying supplier invoices, what is usually the best approach in a new system?", ["Customize the software so it matches your current way of working exactly", "Adopt the software's standard way of working", "Keep doing it in a spreadsheet alongside the new system", "Leave it out of the selection and decide after go-live"], 1,
 "Standard processes are usually best handled by the software's standard approach, avoiding costly customization."),
step("The business case and budget", 12, """
<p>New business software is a significant investment of money and staff time. A business case clarifies why you are doing it, what success looks like and what you can afford.</p>
<h3>What the business case covers</h3>
<table><thead><tr><th>Section</th><th>Content</th></tr></thead><tbody>
<tr><td>Problem and goals</td><td>The pain points and the measurable outcomes you want</td></tr>
<tr><td>Scope</td><td>Which processes, sites and users are included</td></tr>
<tr><td>Benefits</td><td>Hours saved, errors reduced, inventory lowered, faster close, growth enabled</td></tr>
<tr><td>Costs</td><td>Subscriptions or licences, implementation, data migration, integrations, training, internal time, hardware</td></tr>
<tr><td>Risks</td><td>Disruption at go-live, staff capacity, data quality, partner capability</td></tr>
<tr><td>Timeline</td><td>Selection, implementation and stabilization</td></tr>
</tbody></table>
<h3>Measurable goals</h3>
<p>Write goals you can check after go-live: "month-end close in 5 working days instead of 12", "inventory accuracy above 95%", "eliminate re-keying of orders", "same-day order confirmation". They guide every decision during selection and implementation.</p>
<h3>Budget realistically</h3>
<p>The subscription is often not the largest cost in the first years. Implementation services, data migration, integrations, training and the time your own staff spend can each be substantial. Internal time is the most underestimated cost: key users may spend a large share of their week on the project for several months.</p>
<h3>Building the case, step by step</h3>
<ol><li><strong>Start from the process maps.</strong> Each measured pain point is a possible benefit.</li>
<li><strong>Price the hours.</strong> Hours saved × loaded hourly cost (wages plus benefits and payroll costs) × working weeks. Count only time that can really be redeployed or that avoids a hire.</li>
<li><strong>Price errors and delays.</strong> Cost per error × errors avoided; cash released by invoicing and collecting faster or holding less stock.</li>
<li><strong>Keep cash release separate.</strong> Money freed from receivables or stock is a one-time gain in cash, not a yearly profit. Its yearly value is the interest you stop paying, or earn, on it; show the cash itself apart from the payback.</li>
<li><strong>Estimate the full cost range.</strong> Before vendors quote, use peer references and early conversations to set a five-year range: partner fees, internal time, hardware and a contingency, not only subscriptions. Replace it with real quotes after scoring.</li>
<li><strong>Assume a slow start.</strong> Count benefits only from go-live, at a reduced rate while people learn; then test what happens if benefits come in 30% lower.</li></ol>
<h3>Worked example: Cedar Ridge's one-page business case</h3>
<p>Cedar Ridge (lesson 3) has about $22 million in yearly sales, about $3.2 million of stock, about 180 orders a week averaging 12 lines, and a loaded staff cost of about $38 an hour. Its owner asked for one page, opening with the goals: no re-keying of grocery-chain and web orders, any lot traced within two hours, close in 6 days, 97% stock accuracy and collections in 42 days.</p>
<table><thead><tr><th>Benefit</th><th>How it was calculated</th><th>Per year</th></tr></thead><tbody>
<tr><td>Less re-keying</td><td>14 hours a week down to 3 (emailed orders still handled by hand or reviewed): 11 h × 48 weeks × $38</td><td>$20,064</td></tr>
<tr><td>No stock-check calls</td><td>40 calls a day × 3 minutes × 240 days = 480 h × $38</td><td>$18,240</td></tr>
<tr><td>Fewer picking errors</td><td>2,160 order lines a week (180 orders × about 12 lines); errors from 2% to 0.3% avoids about 37 a week × $20 each (re-delivery, credit note, admin) × 48 weeks</td><td>$35,520</td></tr>
<tr><td>Faster month-end</td><td>Close in 6 days instead of 12 saves the accounts team about 45 hours of work a month: 45 h × 12 × $38</td><td>$20,520</td></tr>
<tr><td>Less stock carried</td><td>Accuracy from 88% to 97% lets the buffer fall by $160,000; carrying cost (storage, insurance, spoilage and the cost of money tied up in stock) 20% a year</td><td>$32,000</td></tr>
<tr><td>Interest saved on cash released</td><td>Collecting in 42 days instead of 52 frees about $600,000 ($22 million ÷ 365 × 10 days), repaying the line of credit at 7%</td><td>$42,000</td></tr>
<tr><td><strong>Total yearly benefit</strong></td><td></td><td><strong>$168,344</strong></td></tr>
</tbody></table>
<p><strong>One-time cash release, kept out of the payback:</strong> about $600,000 from faster collection and $160,000 from the smaller stock buffer.</p>
<p><strong>Cost range before quotes:</strong> about $260,000 one-time (partner fees, internal time including a temporary clerk, scanners and label printers, and a 10% contingency) and $50,000 a year (subscriptions, connectors, support and AI usage): about $510,000 over five years.</p>
<table><thead><tr><th>Year</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody>
<tr><td>Benefit (a quarter in year 1: live from month 6, ramping up)</td><td>$42,086</td><td>$168,344</td><td>$168,344</td><td>$168,344</td><td>$168,344</td></tr>
<tr><td>Cost</td><td>$310,000</td><td>$50,000</td><td>$50,000</td><td>$50,000</td><td>$50,000</td></tr>
<tr><td>Cumulative net</td><td style="white-space:nowrap">−$267,914</td><td style="white-space:nowrap">−$149,570</td><td style="white-space:nowrap">−$31,226</td><td>$87,118</td><td>$205,462</td></tr>
</tbody></table>
""" + IL.fig(IL.payback_curve(), "Figure: Cedar Ridge&#39;s cumulative net cash, base case and benefits 30% lower. Points are year-end totals joined by straight lines; the base case crosses zero after about 39 months.") + """
<p>Payback comes in year 4, after about 39 months, with $205,462 net over five years. If benefits come in 30% lower, the project does not quite pay back within five years. So the case rested on three things together: the hours, errors and interest above; the $760,000 of cash released; and the recall risk: a two-day trace means recalling more product than needed and puts the grocery-chain contracts at risk.</p>
<h3>Funding</h3>
<p>Some government programs support technology adoption by SMEs, including planning and implementation. Check the <a href="../funding.html">Funding page</a> on this site, and confirm current eligibility and terms directly with each program before relying on them.</p>
<p><strong>Read more:</strong> <a href="../post/budgeting-for-ai-real-cost-and-payback-for-smes.html">Budgeting for AI: real cost and payback for SMEs</a>, which applies the same full-cost thinking to AI.</p>
""", ["Write a business case with goals, scope, benefits, costs, risks and timeline.", "Set measurable goals you can check after go-live.", "Budget for implementation, data, integration, training and internal time, not just subscriptions."],
 "Write three measurable goals for a new system and list every cost category you will need to estimate, including internal staff time.",
 "Which cost is most often underestimated in software projects?", ["Design work on the vendor's logo and brochures", "Internal staff time spent on the project", "Office rent for the room the project team uses", "The first month's subscription before discounts apply"], 1,
 "Key users spend significant time on design, testing, data and training."),
]

M2 = [
step("Writing requirements that matter", 8, """
<p>Requirements describe what the software must do for your business. Good requirements make vendors show what matters and make comparisons fair.</p>
<h3>Prioritize</h3>
<ul><li><strong>Must have:</strong> essential; a system without it is unacceptable (for example, lot traceability for a food distributor).</li>
<li><strong>Should have:</strong> important but workable without, or with a workaround.</li>
<li><strong>Could have:</strong> nice to have.</li></ul>
<p>Keep must-haves genuinely essential. A list of 300 must-haves makes every vendor look the same and hides the few requirements that decide success.</p>
<h3>Write scenarios, not just features</h3>
<p>A feature list ("supports units of measure: yes/no") invites every vendor to tick yes. A scenario shows how it really works:</p>
<p><em>"A customer orders 10 cases of product A. We buy it by the pallet of 40 cases and sell it by the case or by the each. Show how the order is entered, how inventory is reduced in the right unit, and how the invoice shows the correct unit price."</em></p>
<h3>Cover all requirement types</h3>
<table><thead><tr><th>Type</th><th>Examples</th></tr></thead><tbody>
<tr><td>Functional</td><td>Order entry, pricing rules, inventory, production, accounting</td></tr>
<tr><td>Reporting</td><td>Key reports and dashboards needed on day one</td></tr>
<tr><td>Integration</td><td>E-commerce, EDI, payroll, banking, shipping carriers, CRM; which system owns each type of data</td></tr>
<tr><td>AI and automation</td><td>Documents read into transactions, approval workflows, alerts, matching suggestions; who checks the output</td></tr>
<tr><td>Technical</td><td>Cloud hosting, security, multi-factor authentication, data residency, backups</td></tr>
<tr><td>Vendor and support</td><td>Local partner, support hours, upgrade approach, industry experience</td></tr>
<tr><td>Commercial</td><td>Pricing model, including AI usage charges; contract terms, exit and data ownership</td></tr>
</tbody></table>
<h3>AI requirements are scenarios too</h3>
<p>Write AI and automation needs the same way, tied to a pain point and a check: <em>"A supplier emails a PDF invoice. Show how it becomes a draft purchase invoice matched to the receipt, what happens when the price differs from the order, and who approves it before posting."</em> A requirement such as "has AI" tells you nothing.</p>
<p>Build requirements from your process maps and pain points, with input from each department.</p>
<p><strong>Read more:</strong> <a href="../post/choosing-the-right-crm-system-how-to-make-the-best-choice-for-your-business.html">Choosing a CRM for a small business</a> and <a href="../post/understanding-erp-vs-mrp-a-comprehensive-comparison-of-manufacturing-systems.html">ERP vs MRP</a>.</p>
""", ["Prioritize as must, should and could; keep must-haves few.", "Write scenarios that show how the system handles your real work.", "Cover functional, reporting, integration, AI and automation, technical, vendor and commercial needs."],
 "Write ten must-have requirements for your business, at least three of them as scenarios based on your process maps.",
 "Why are scenarios better than yes/no feature lists?", ["They are faster for vendors to complete, so more responses come back on time", "They show how the system handles your real situations, not just whether a feature exists", "Vendors prefer them because they leave room to describe future roadmap features", "They let you skip the demonstrations, since the written answers are enough"], 1,
 "Scenarios reveal how well a system actually fits your work."),
step("Finding and shortlisting vendors and partners", 10, """
<p>With requirements in hand, build a long list of possible systems and narrow it to a shortlist of three or four for detailed evaluation.</p>
<h3>Building the long list</h3>
<ul><li>Systems used by similar businesses in your industry and size range.</li>
<li>Recommendations from peers, industry associations, your accountant and advisers.</li>
<li>Industry-specific systems, which may fit unusual needs better than general ERPs.</li>
<li>Review sites and analyst reports, read with some skepticism.</li></ul>
<h3>Narrowing to a shortlist</h3>
<p>Screen the long list against a few knock-out criteria:</p>
<ul><li>Covers all must-have requirements, at least on paper.</li>
<li>Suits your size and complexity: neither too basic nor built for much larger companies.</li>
<li>Has a capable implementation partner or vendor team in your region or time zone.</li>
<li>Fits your budget range.</li>
<li>Has references in your industry.</li></ul>
<h3>The partner matters as much as the software</h3>
<p>Many ERP systems are sold and implemented by partners (resellers) rather than the vendor directly. The same software can succeed or fail depending on the partner's industry knowledge, team quality and approach. Evaluate the partner alongside the product, and meet the people who would actually work on your project, not only the sales team.</p>
<h3>Check references early</h3>
<p>Ask each shortlisted vendor or partner for two or three references from similar companies that went live in the past few years. Call them and ask what went well, what they would do differently, how the partner handled problems and whether the project stayed on budget.</p>
<h3>Worked example: Cedar Ridge's long list to shortlist</h3>
<p>Cedar Ridge built a long list of eight from two industry peers, its accountant, a food distributors' association and online research. It screened them on five knock-out criteria, pass or fail only, using a one-hour call with each vendor, its website and two quick reference checks:</p>
<ol><li>Lot tracing forward and back, as standard or through a supported add-on</li>
<li>EDI with its two grocery chains</li>
<li>Simple batch recipes that consume lots, for the sauce line</li>
<li>A Canadian partner with food or distribution customers</li>
<li>A five-year cost likely within the business case estimate plus 20%, about $610,000</li></ol>
<table><thead><tr><th>System (invented)</th><th>Result</th><th>Reason</th></tr></thead><tbody>
<tr><td>A: general cloud ERP, regional partner</td><td>Shortlist</td><td>Passed all five; EDI through a paid add-on</td></tr>
<tr><td>B: food-industry ERP</td><td>Shortlist</td><td>Passed all five; EDI certified with one chain, the second under way</td></tr>
<tr><td>C: lower-cost suite, partner in Ontario</td><td>Shortlist</td><td>Passed; lot recall through a third-party add-on</td></tr>
<tr><td>D: upgraded accounting package plus add-ons</td><td>Out</td><td>No batch recipes (criterion 3)</td></tr>
<tr><td>E: large enterprise ERP</td><td>Out</td><td>Five-year cost near $900,000 (criterion 5)</td></tr>
<tr><td>F: open-source suite, freelance implementer</td><td>Out</td><td>No food or distribution references (criterion 4)</td></tr>
<tr><td>G: food ERP sold only by a US partner</td><td>Out</td><td>No Canadian partner (criterion 4)</td></tr>
<tr><td>H: warehouse-focused distribution system</td><td>Out</td><td>No batch recipes (criterion 3)</td></tr>
</tbody></table>
""" + IL.fig(IL.funnel(), "Figure: Cedar Ridge&#39;s long list screened to a shortlist. Systems are invented.") + """
<p>The screen took about two weeks. Nothing was scored yet. The scoring weights were agreed before the demonstrations, and the systems were scored after them (lesson 9).</p>
<p><strong>Read more:</strong> Worked example, one product (Microsoft Dynamics 365 Business Central): <a href="../post/is-business-central-the-right-erp-for-your-sme.html">Is Business Central the right ERP for your SME?</a> checks one product against fit criteria like these.</p>
""", ["Build a long list from peers, industry systems and advisers.", "Shortlist three or four using knock-out criteria.", "Evaluate the implementation partner as carefully as the software, and call references."],
 "Build a long list of six to ten possible systems and screen them against five knock-out criteria to reach a shortlist of three or four.",
 "Why must the implementation partner be evaluated alongside the software?", ["Partners set the software's price list, so they decide most of the project's cost", "The same software can succeed or fail depending on the partner's knowledge, team and approach", "Partners write the software's source code, so its quality depends on them", "Partners are rarely involved after the contract is signed, so they matter less"], 1,
 "Partner capability strongly affects implementation success."),
step("Requests for information and proposals", 11, """
<p>A structured request helps you compare vendors on the same basis. For SMEs it should be proportionate: clear and focused rather than a hundred-page document.</p>
<h3>Request for information (RFI) or proposal (RFP)</h3>
<p>An <strong>RFI</strong> is a short questionnaire to narrow a long list. An <strong>RFP</strong> asks shortlisted vendors for a detailed proposal and price. Many SMEs combine them into one focused document.</p>
<h3>What to include</h3>
<ul><li>Company overview: what you do, size, sites, users, growth plans.</li>
<li>Current systems and the problems you want to solve.</li>
<li>Scope: processes, modules, integrations and data migration.</li>
<li>Requirements, with must-haves highlighted and key scenarios.</li>
<li>What you need back: how each requirement is met (standard, configuration, customization, add-on or not available), implementation approach, team, timeline, pricing for software and services, support model and references.</li>
<li>Your timeline and how you will evaluate responses.</li></ul>
<h3>Ask how, not just whether</h3>
<p>Ask vendors to classify each requirement as standard, configured, customized, third-party add-on or not met. A requirement met only through customization or an add-on carries more cost and risk than one met as standard.</p>
""" + IL.fig(IL.answer_scale(), "Figure: the five answers a vendor can give to a requirement. As a rule of thumb, cost and risk rise from left to right; an add-on can cost more or less than a customization.") + """
<h3>Pricing in a comparable format</h3>
<p>Give a pricing template: users by type, modules, subscription per year, implementation services by phase, data migration, integrations, training and support. Without a template, proposals price different scopes and can't be compared. Add a line for AI: which AI features are included in the subscription, which cost extra, and what usage at your expected volume would cost.</p>
<h3>Worked example: how Cedar Ridge's three finalists answered</h3>
<p>Cedar Ridge sent a 12-page RFP with 60 requirements, 15 of them must-haves, to its three shortlisted systems (lesson 6). Each vendor marked every requirement with one answer: standard, configured, customized, add-on or not met. Four of the answers:</p>
<table><thead><tr><th>Requirement</th><th>System A</th><th>System B</th><th>System C</th></tr></thead><tbody>
<tr><td>Trace a lot forward and back in minutes</td><td>Configured: lot tracking standard; recall report set up by the partner</td><td>Standard</td><td>Add-on: third-party recall module</td></tr>
<tr><td>EDI orders and invoices with two grocery chains</td><td>Add-on: paid EDI connector</td><td>Standard: certified with one chain; the second chain's certification under way</td><td>Add-on: EDI service provider</td></tr>
<tr><td>Buy by the pallet, sell by the case or each</td><td>Standard</td><td>Standard</td><td>Standard</td></tr>
<tr><td>Emailed orders become drafts for review</td><td>Standard: built-in AI agent</td><td>Add-on: document-capture partner</td><td>Not met</td></tr>
</tbody></table>
<p>Every "add-on" became a question for the demonstrations (who supports it, what it costs) and every "configured" a line in the partner's statement of work (its written list of what it will deliver). A "not met" on a must-have would have ended a vendor's run; C's "not met" was on a should-have.</p>
<h3>Worked example: a filled-in pricing template</h3>
<p>The template made the three proposals comparable. System B's, as returned:</p>
<table><thead><tr><th>Line</th><th>Amount</th></tr></thead><tbody>
<tr><td>Subscriptions: 22 full users × $140 a month</td><td>$36,960 a year</td></tr>
<tr><td>Partner: discovery and design</td><td>$30,000</td></tr>
<tr><td>Partner: configuration</td><td>$45,000</td></tr>
<tr><td>Partner: data migration</td><td>$20,000</td></tr>
<tr><td>Partner: integrations (EDI with two chains, web store, bank feed)</td><td>$25,000</td></tr>
<tr><td>Partner: training</td><td>$12,000</td></tr>
<tr><td>Partner: project management and go-live support</td><td>$18,000</td></tr>
<tr><td>Scanners and label printers (quoted separately, the same for every system)</td><td>$18,000</td></tr>
<tr><td>EDI service, web-store connector, support plan</td><td>$9,000 a year</td></tr>
<tr><td>AI usage at the expected volume (document capture)</td><td>$3,600 a year</td></tr>
</tbody></table>
<p>Partner fees total $150,000. Cedar Ridge added its own internal time, which no vendor prices for you: about 1,070 hours from the three key users ($40,700 at $38 an hour), about 500 hours from the controller as project manager ($27,500 at $55 an hour) and a six-month temporary clerk ($22,000), about $90,000 in all. With the hardware, B's one-time cost is $258,000. These numbers feed the five-year cost comparison in lesson 19.</p>
<p><strong>Read more:</strong> <a href="../post/choosing-ai-vendors-and-partners-for-smes.html">Choosing AI vendors and partners for SMEs</a> lists questions that also work in a software RFP.</p>
""", ["Use a focused RFI or RFP proportionate to the project.", "Ask how each requirement is met: standard, configured, customized, add-on or not.", "Provide a pricing template so proposals can be compared."],
 "Draft the outline of a focused RFP for your project using the headings in this lesson, including a pricing template.",
 "A vendor meets a key requirement only through customization. What does this usually mean?", ["No extra cost or risk, since the vendor will maintain it for you", "More cost and risk to build, test and maintain through upgrades", "The requirement must be unimportant if the software lacks it", "The vendor is probably the best choice because it is so flexible"], 1,
 "Customizations add build cost and can complicate future upgrades."),
step("Scripted demonstrations", 10, """
<p>A standard vendor demo shows the software's best features with perfect sample data. A <strong>scripted demonstration</strong> makes vendors show how their system handles your processes, using your scenarios and, ideally, your data.</p>
<h3>Preparing the script</h3>
<ul><li>Pick 6 to 10 key scenarios from your process maps and must-haves.</li>
<li>Provide sample data: a few real products, customers, prices and orders.</li>
<li>Specify what you want to see step by step, including reports and exceptions, such as a partial shipment, a return, a price change or a backorder.</li>
<li>Send the script two to three weeks ahead so vendors can prepare.</li></ul>
<h3>Running the demonstrations</h3>
<ul><li>Give each vendor the same script and time.</li>
<li>Involve the people who will use the system: sales, purchasing, warehouse, finance.</li>
<li>Ask "show me", not "can it?". If they say it can, ask them to show it now or in a follow-up.</li>
<li>Note whether each scenario was shown as standard, configured or "we would customize that".</li>
<li>Score each scenario immediately after it is shown, using a common scorecard.</li></ul>
<h3>Watch for</h3>
<ul><li>Screens that switch to different products or add-ons not in the proposal.</li>
<li>Workarounds that look simple in a demo but would be tedious daily.</li>
<li>How easily users could find their way: count the clicks for common tasks.</li></ul>
<h3>Worked example: one scenario from Cedar Ridge's script</h3>
<p><em>"Scenario 5, mock recall. Our supplier tells us that lot L2411 of chili paste may be contaminated. Starting from that lot number, show which batches of sauce used it, which customers received those batches and how many cases, and produce the list we would use to contact them. Time allowed: 15 minutes."</em></p>
<p>Each evaluator scored it on the spot. System B did it as standard in about three minutes (5). System A needed a report its partner had configured for the demonstration, about eleven minutes (4). System C used a separate add-on screen and a spreadsheet export, about fourteen minutes (2). One scenario like this tells you more than an hour of slides.</p>
""" + IL.fig(IL.recall_times(), "Figure: time each system took to run the mock recall in its demonstration, against the 15-minute limit.") + """
<h3>Script the AI features too</h3>
<ul><li>Give each vendor one or two AI scenarios on your sample data, such as an emailed order or a supplier invoice.</li>
<li>Ask to see the review step: what the user sees, what they can change and what is logged.</li>
<li>Ask to see a failure: an unclear document, a missing item, a price that doesn't match.</li>
<li>Ask whether the feature is available today in your edition and region, and what it costs at your volume.</li></ul>
<p>The lab after this lesson asks you to compare shortlisted options by fit and cost. Lesson 17 has a lab on judging AI claims made in demos.</p>
<p><strong>Read more:</strong> Worked example, one product (Microsoft Dynamics 365 Business Central): <a href="../post/copilot-in-business-central-what-saves-time.html">Copilot in Business Central: what saves time</a>, which tests AI features against daily work.</p>
""", ["Use scripted demonstrations with your scenarios and data.", "Involve real users, ask 'show me' and score each scenario immediately.", "Watch for add-ons, awkward workarounds and usability."],
 "Write a demonstration script with six scenarios from your process maps, including at least two exceptions such as a return or partial shipment.",
 "During a demo, a vendor says 'yes, it can do that'. What should you ask?", ["Nothing; accept it and mark it as met in the scorecard", "To show it now or in a follow-up session", "For a discount, since it wasn't in the standard demo", "To skip the next scenario to save time"], 1,
 "Seeing it done reveals how well it really works."),
]

M3 = [
step("Scoring and selecting", 11, """
<p>A structured scorecard turns many opinions into a defensible decision.</p>
<h3>A weighted scorecard</h3>
<p>Cedar Ridge's scorecard for its three finalists (each scored 1 to 5):</p>
<table><thead><tr><th>Criterion</th><th>Weight</th><th>System A</th><th>System B</th><th>System C</th></tr></thead><tbody>
<tr><td>Fit to must-have scenarios</td><td>35%</td><td>4</td><td>5</td><td>3</td></tr>
<tr><td>Usability for daily users</td><td>15%</td><td>4</td><td>3</td><td>4</td></tr>
<tr><td>Partner capability and references</td><td>20%</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>Total cost of ownership (5 years)</td><td>20%</td><td>3</td><td>4</td><td>5</td></tr>
<tr><td>Technology, integration, security and AI</td><td>10%</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td><strong>Weighted score</strong></td><td>100%</td><td><strong>3.80</strong></td><td><strong>3.90</strong></td><td><strong>3.55</strong></td></tr>
</tbody></table>
<p>Each score is a weight times a rating: for B, 0.35 × 5 + 0.15 × 3 + 0.20 × 3 + 0.20 × 4 + 0.10 × 3 = 3.90.</p>
""" + IL.fig(IL.heatmap(), "Figure: the same scorecard as a heat map. Darker cells are higher scores: B scores highest on fit, C on cost (5 means cheapest), and A on partner and technology.") + """
<p>Agree the criteria and weights before the demonstrations, so they are not adjusted to favour a preferred option afterwards.</p>
<h3>Who scores</h3>
<p>Each evaluation team member scores the areas they know. Discuss large differences between scorers: they often reveal a misunderstanding or an important concern.</p>
<h3>Beyond the numbers</h3>
<p>Use the scorecard to inform the decision, not to make it mechanically. Close scores call for a final round: a follow-up demonstration of the weakest areas, a site visit to a reference customer or a short paid workshop to test a critical scenario in more depth.</p>
<h3>Due diligence on the winner</h3>
<ul><li>Check the vendor's and partner's financial stability and how long they have supported the product.</li>
<li>Confirm the product roadmap and how upgrades work.</li>
<li>Review security certifications and where your data will be hosted.</li>
<li>Call at least two more references.</li></ul>
<h3>Running the scoring session</h3>
<ol><li><strong>Score alone first.</strong> Straight after each demonstration, each evaluator scores the scenarios they understand, 1 to 5, with a one-line reason.</li>
<li><strong>Collect before discussing.</strong> The project manager gathers the scores so nobody anchors on the most senior person's view.</li>
<li><strong>Discuss the gaps.</strong> Where scores differ by two points or more, the scorers explain. Change a score only for a new fact, not for persuasion.</li>
<li><strong>Calculate.</strong> Average each criterion, multiply by its weight, add up.</li>
<li><strong>Test the weights.</strong> Change the weights within reason and see whether the winner changes.</li>
<li><strong>Record the decision</strong> and the reasons in the decision log (lesson 13).</li></ol>
<h3>Worked example: does the winner survive a change of weights?</h3>
<p>With the agreed weights in the table above, B led narrowly. The agreed weights stay the basis of the decision; the test only shows how fragile the result is. The team tried two other reasonable sets:</p>
<table><thead><tr><th>Weights: fit / usability / partner / cost / technology</th><th>A</th><th>B</th><th>C</th><th>Leader</th></tr></thead><tbody>
<tr><td>Agreed: 35 / 15 / 20 / 20 / 10</td><td>3.80</td><td>3.90</td><td>3.55</td><td>B</td></tr>
<tr><td>Cost-led: 25 / 15 / 20 / 30 / 10</td><td>3.70</td><td>3.80</td><td>3.75</td><td>B, with C close</td></tr>
<tr><td>Partner-led: 25 / 15 / 30 / 20 / 10</td><td>3.80</td><td>3.70</td><td>3.55</td><td>A</td></tr>
</tbody></table>
<p>B survived a shift toward cost but lost when the partner counted for more, because B's partner scored only 3. That told the team exactly what to check next: they called two more of B's partner's references and ran a paid workshop before deciding. In the scoring session, the warehouse lead had scored B's usability 2 and the sales lead 4; after the warehouse lead showed the extra scans B needs for each pick, both settled on 3. A result that flips with small changes in weights is a signal to test the weak spot, not to pick a favourite. The lab after this lesson lets you change the weights yourself.</p>
<p>Score AI features inside the criteria you already have, mainly fit and technology, rather than as a separate prize. An impressive assistant should not outweigh a missing must-have.</p>
<p><strong>Read more:</strong> <a href="../post/physical-servers-vs-cloud-servers-which-is-better-for-digitizing-your-data.html">On-premises server or cloud?</a> for the hosting questions in due diligence.</p>
""", ["Use a weighted scorecard agreed before demonstrations.", "Have each person score what they know and discuss differences.", "Use scores to inform, not replace, judgment, and do due diligence on the winner."],
 "Draft your scorecard criteria and weights now, before any demonstrations, and agree them with the evaluation team.",
 "When should scorecard criteria and weights be agreed?", ["After seeing which vendor the team likes", "Before the demonstrations", "After signing the contract", "Never; scoring should be informal"], 1,
 "Agreeing first prevents bias toward a preferred option."),
step("Total cost of ownership", 7, """
<p>Comparing first-year subscription prices can mislead. <strong>Total cost of ownership (TCO)</strong> adds up every cost over a realistic period, usually five years.</p>
<h3>TCO components</h3>
<table><thead><tr><th>Category</th><th>Examples</th></tr></thead><tbody>
<tr><td>Software</td><td>Subscriptions or licences by user type and module; add-ons; annual price increases</td></tr>
<tr><td>Implementation</td><td>Partner services for design, configuration, project management</td></tr>
<tr><td>Data migration</td><td>Cleaning, mapping and loading data</td></tr>
<tr><td>Integrations</td><td>E-commerce, EDI, payroll, banking, carriers; build and ongoing maintenance</td></tr>
<tr><td>AI and automation</td><td>AI add-ons, usage credits, workflow tool licences, integration platform subscriptions</td></tr>
<tr><td>Customizations</td><td>Build, testing and maintenance through upgrades</td></tr>
<tr><td>Training</td><td>Initial and ongoing, including new hires</td></tr>
<tr><td>Internal time</td><td>Staff time on the project and backfill</td></tr>
<tr><td>Support and hosting</td><td>Support plans, any hosting, hardware such as scanners and printers</td></tr>
</tbody></table>
<h3>Example</h3>
<p>Twenty-five users at $110 per user per month is $33,000 a year. Add $60,000 of partner fees, $25,000 of internal time, $6,000 a year for add-ons and support, and $4,000 a year for AI add-ons and usage. Over five years, TCO is $300,000, or $200 per user per month: much more than the subscription alone suggests. The lab after this lesson calculates TCO for your options.</p>
<h3>Questions to ask about pricing</h3>
<ul><li>What are the user types, and which roles need full versus limited licences?</li>
<li>How much can the subscription rise at renewal?</li>
<li>What is included in support, and what costs extra?</li>
<li>What happens to price if users or modules are added or removed?</li>
<li>Which AI features are included, which are add-ons, and which are billed by usage? What would your expected usage cost, and can you set a monthly cap?</li></ul>
<p>AI pricing is still changing across vendors: some include basic features in the subscription and charge for heavier or premium use, often in usage credits (units the vendor uses to meter AI use), and the billing units themselves change. Price the volume you expect, not the demo.</p>
<p><strong>Read more:</strong> <a href="../post/budgeting-for-ai-real-cost-and-payback-for-smes.html">Budgeting for AI: the real cost and the payback test</a> and <a href="../post/the-economics-of-agentic-ai-cost-per-task-total-cost-and-payback.html">Economics of agentic AI: cost per task and payback</a>.</p>
""", ["Compare total cost over about five years, not first-year price.", "Include implementation, data, integrations, customization, AI usage, training and internal time.", "Ask about user types, renewal increases and what support includes."],
 "Build a five-year TCO table for your shortlisted options using the categories in this lesson.",
 "Why is comparing only first-year subscription prices misleading?", ["Subscriptions never change after the first year, so year one tells you everything", "Implementation, integration, training and internal time can exceed the subscription", "Most vendors don't charge subscriptions to small companies in their first years", "Year one is usually free, so the first-year price is always misleadingly low"], 1,
 "Total cost includes many costs beyond the subscription."),
step("Contracts and negotiation", 11, """
<p>The contract sets your rights for years. Review it carefully, ideally with a lawyer experienced in technology contracts.</p>
<h3>Software subscription terms</h3>
<ul><li><strong>Term and renewal:</strong> length, automatic renewal and notice periods.</li>
<li><strong>Price protection:</strong> caps on increases at renewal.</li>
<li><strong>Users and modules:</strong> how to add or reduce them, and minimums.</li>
<li><strong>Service levels:</strong> uptime commitments, support response times and remedies.</li>
<li><strong>Data:</strong> you own your data; where it is hosted; backups; security obligations and breach notification.</li>
<li><strong>Exit:</strong> how you get your data back in a usable format, and for how long after termination.</li>
<li><strong>AI and your data:</strong> whether your data is used to train the vendor's or a third party's AI models; which AI providers process it and in which country; whether AI features can be switched off; how AI usage is priced, capped and changed at renewal.</li></ul>
<h3>Implementation services terms</h3>
<ul><li><strong>Scope:</strong> a clear statement of work listing deliverables, assumptions and what is excluded.</li>
<li><strong>Pricing model:</strong> fixed price, time and materials, or a cap; how changes are priced.</li>
<li><strong>Team:</strong> named key people and how replacements are handled.</li>
<li><strong>Acceptance:</strong> how deliverables and go-live readiness are accepted.</li>
<li><strong>Payment milestones</strong> tied to delivered results, not just elapsed time.</li></ul>
<h3>Negotiating</h3>
<p>Leverage is highest before you sign. Common negotiable items include multi-year price caps, implementation discounts, extra training, a ramp-up of user licences during implementation, and favourable payment timing. Be wary of deep first-year discounts that disappear at renewal. A fair deal that keeps the partner motivated is worth more than squeezing the last dollar.</p>
<h3>Worked example: Cedar Ridge's negotiating table</h3>
<p>Before the draft contract arrived, Cedar Ridge wrote down three positions for each key term: what to ask for, what it could accept, and what would make it walk away. The last column shows what it agreed with System B and its partner.</p>
<table><thead><tr><th>Term</th><th>Ask for</th><th>Can accept</th><th>Walk away</th><th>Agreed</th></tr></thead><tbody>
<tr><td>Renewal price increase</td><td>Cap of 3% a year</td><td>Cap of 5%</td><td>No cap, or a cap above 5%</td><td>Prices fixed for the three-year term; increases at renewal capped at 4% a year</td></tr>
<tr><td>Term and notice</td><td>One year, renewing yearly</td><td>Three years at fixed prices</td><td>Five-year lock-in with long notice</td><td>Three years; 90 days' notice</td></tr>
<tr><td>Where data is held</td><td>Canada</td><td>Canada, with AI processing locations named</td><td>Locations not stated</td><td>Canada; AI processing locations listed in an appendix</td></tr>
<tr><td>AI training on your data</td><td>Not allowed</td><td>Written opt-out</td><td>Vendor free to use it</td><td>Excluded</td></tr>
<tr><td>Exit</td><td>Full export in 30 days, 90 days' read-only access</td><td>60 days' access</td><td>Under 60 days' access, or export only as a paid service</td><td>Full export as files and through the API (the system's door for other software); 90 days' access</td></tr>
<tr><td>Implementation price</td><td>Fixed price for design and configuration</td><td>Capped time and materials</td><td>Open-ended time and materials</td><td>Fixed $75,000 for design and configuration; later phases capped</td></tr>
<tr><td>Payment milestones</td><td>Tied to accepted deliverables</td><td>Mostly tied to deliverables</td><td>Paid by the month regardless</td><td>20% at design sign-off, 30% after configuration, 30% at go-live acceptance, 20% after 60 stable days</td></tr>
<tr><td>Team</td><td>Named project manager and lead consultant</td><td>Named project manager</td><td>Anyone available</td><td>Both named; replacements need Cedar Ridge's approval</td></tr>
</tbody></table>
""" + IL.fig(IL.negotiation(), "Figure: negotiating ranges for two of Cedar Ridge&#39;s contract terms, with what was agreed. Better terms are on the left in both bars.") + """
<p>Writing the walk-away line first kept the team calm in negotiation: it knew which points were worth losing the deal over and which were not.</p>
<p><strong>Read more:</strong> <a href="../post/ai-governance-for-small-businesses.html">AI governance for small businesses</a> for the data questions to settle before signing.</p>
""", ["Check term, renewal, price caps, service levels, data ownership and exit.", "Make implementation scope, team, acceptance and payment milestones clear.", "Negotiate before signing and watch for discounts that vanish at renewal."],
 "List the contract points in this lesson and note your position on each before you receive a draft contract.",
 "Why is an exit clause important in a software subscription?", ["It lets the vendor end the contract early without paying a penalty", "It ensures you can get your data back in a usable form if you leave", "It sets the price of training for new staff after go-live", "It is only needed by large companies with their own lawyers"], 1,
 "Exit terms protect access to your data when the relationship ends."),
step("Choosing the implementation approach and partner", 9, """
<p>How the system is implemented matters as much as which system you choose. Settle the approach and the partner's role before signing.</p>
<h3>Implementation approaches</h3>
<table><thead><tr><th>Approach</th><th>How it works</th><th>Suits</th></tr></thead><tbody>
<tr><td>Big bang</td><td>All modules and sites go live at once</td><td>Smaller, simpler businesses with good preparation</td></tr>
<tr><td>Phased</td><td>Modules or sites go live in stages, such as finance first, then operations</td><td>More complex businesses or several sites</td></tr>
<tr><td>Pilot</td><td>One site or business unit first, then roll out</td><td>Multi-site businesses with similar operations</td></tr>
</tbody></table>
<h3>Methodology</h3>
<p>Many partners use a structured method: discovery and design, configuration in iterations, testing, training, data migration, go-live and support. Ask to see the plan, the deliverables of each phase and how decisions are documented. Look for a method that shows you working software early, rather than only documents.</p>
<h3>What a good partner brings</h3>
<ul><li>Experience in your industry and with businesses your size.</li>
<li>A named, stable team including a project manager and functional consultants.</li>
<li>Willingness to challenge requests for customization and recommend standard practice.</li>
<li>Clear communication about risks and changes.</li>
<li>Post-go-live support and ongoing improvement.</li></ul>
<h3>Worked example: Cedar Ridge's approach and partner questions</h3>
<p>With one site, a pilot made no sense. Cedar Ridge put all its core functions live at once (finance, inventory, lots, EDI and the web store), a big bang for the core, and held AI features and advanced planning for a second phase. This mix is common for SMEs. Before signing, it asked the partner five questions:</p>
<ul><li>Who exactly will work on our project, and how many other projects will they be on at the same time?</li>
<li>Can we see the project plan from a similar food or distribution customer?</li>
<li>How many customizations did your last three projects end up with, and why?</li>
<li>What happens when we disagree about whether something is in scope?</li>
<li>Who supports us after go-live, and how fast do they respond?</li></ul>
<h3>Your side of the bargain</h3>
<p>Partners configure software; your team owns the processes, decisions, data and adoption. Projects fail most often on the customer side: key users without time, slow decisions and poor data. Commit your people before you start.</p>
<p><strong>Read more:</strong> <a href="../post/choosing-ai-vendors-and-partners-for-smes.html">Choosing AI vendors and partners: contracts, data ownership, lock-in and exit terms</a>; its partner questions apply to software partners too.</p>
""", ["Choose big bang, phased or pilot based on size and complexity.", "Look for a structured method that shows working software early.", "A good partner challenges customization; your team owns decisions, data and adoption."],
 "Decide whether a big-bang, phased or pilot approach suits your business and write down why. List the key users who must be freed up for the project.",
 "What is a common reason ERP projects fail on the customer's side?", ["The software has too many features for staff to learn in time", "Key users lack time, decisions are slow and data is poor", "The partner is too experienced and moves faster than the business", "The project starts too early, before the vendor's next release"], 1,
 "Customer commitment of people, decisions and data is critical."),
]

M4 = [
step("Project team and governance", 11, """
<p>A software implementation is a business change project, not an IT project. Its structure should reflect that.</p>
<h3>Key roles</h3>
<table><thead><tr><th>Role</th><th>Responsibility</th></tr></thead><tbody>
<tr><td>Executive sponsor</td><td>Owns the business case, makes final decisions, removes obstacles</td></tr>
<tr><td>Internal project manager</td><td>Coordinates your side: plan, people, decisions, issues</td></tr>
<tr><td>Key users (process owners)</td><td>Design processes for their area, test, train colleagues and champion adoption</td></tr>
<tr><td>Partner project manager and consultants</td><td>Configure, advise on best practice, manage their deliverables</td></tr>
<tr><td>IT or technical lead</td><td>Integrations, security, devices, data</td></tr>
</tbody></table>
<h3>Free up key users</h3>
<p>Key users are usually your most knowledgeable staff, which is exactly why they are busy. Plan backfill, temporary help or reduced responsibilities so they can spend real time on the project. Without them, the system is designed by people who don't do the work.</p>
<h3>Governance</h3>
<ul><li>Weekly project meetings with the partner: progress, issues, decisions.</li>
<li>A monthly steering meeting with the sponsor: budget, timeline, risks and major decisions.</li>
<li>A decision log and a change request process, so scope changes are deliberate and costed.</li>
<li>A risk and issue register with owners.</li></ul>
<h3>Resist customization creep</h3>
<p>Each request to make the new system work exactly like the old one adds cost and complexity. Ask "what business result does this deliver?" and prefer changing the process to changing the software, unless the requirement is truly what makes you different.</p>
<h3>Worked example: who does what at Cedar Ridge</h3>
<p>A RACI table names, for each activity, who is <strong>R</strong>esponsible for doing it, who is <strong>A</strong>ccountable for the result (one person only), who is <strong>C</strong>onsulted and who is <strong>I</strong>nformed. At Cedar Ridge the owner was sponsor, the controller was internal project manager, and the sales, warehouse and accounts leads were key users.</p>
<table><thead><tr><th>Activity</th><th>Owner (sponsor)</th><th>Controller (project manager)</th><th>Key users</th><th>Partner</th><th>IT provider</th></tr></thead><tbody>
<tr><td>Business case and budget</td><td>A</td><td>R</td><td>C</td><td>I</td><td>I</td></tr>
<tr><td>Process design for each area</td><td>I</td><td>A</td><td>R</td><td>C</td><td>I</td></tr>
<tr><td>Configuration</td><td>I</td><td>A</td><td>C</td><td>R</td><td>C</td></tr>
<tr><td>Data cleansing</td><td>I</td><td>A</td><td>R</td><td>C</td><td>I</td></tr>
<tr><td>Integrations: EDI, web store, bank feed</td><td>I</td><td>A</td><td>C</td><td>R</td><td>C</td></tr>
<tr><td>Testing and sign-off</td><td>I</td><td>A</td><td>R</td><td>C</td><td>C</td></tr>
<tr><td>Go/no-go decision</td><td>A</td><td>R</td><td>C</td><td>C</td><td>C</td></tr>
</tbody></table>
<p><strong>Key-user time:</strong> the sales lead and accounts lead gave about 40% of their week for six months, the warehouse lead about 30%. A temporary order-entry clerk covered part of the sales lead's work, paid from the internal-time budget in the business case.</p>
<p><strong>Weekly project meeting, 45 minutes:</strong> progress against plan; decisions needed this week; issues and risks, each with an owner and a date; change requests; next week's key-user time.</p>
<h3>Worked example: three entries from the decision log</h3>
<table><thead><tr><th>No.</th><th>Week</th><th>Decision</th><th>Decided by</th><th>Why</th></tr></thead><tbody>
<tr><td>D-07</td><td>6</td><td>Use the standard units (pallet, case, each); no custom conversion</td><td>Sponsor</td><td>The standard covers every item</td></tr>
<tr><td>D-12</td><td>9</td><td>Replace 14 one-customer price lists with restaurant price tiers</td><td>Sponsor and sales lead</td><td>Simpler pricing, fewer pricing errors</td></tr>
<tr><td>D-15</td><td>14</td><td>Switch on AI drafts of emailed orders in month 9, after go-live</td><td>Sponsor</td><td>Let the data settle and protect the go-live</td></tr>
</tbody></table>
<p><strong>Read more:</strong> <a href="../post/change-management-toolkit-the-top-10-models-and-how-to-choose-the-right-one-for-your-organization.html">10 change management models and how to choose</a>.</p>
""", ["Treat implementation as a business change project with a sponsor and key users.", "Free up key users with backfill or reduced duties.", "Govern with weekly meetings, a steering group, a decision log and change control."],
 "Name your executive sponsor, internal project manager and key users, and estimate how much of each key user's week the project will need.",
 "Who should design how each business area will work in the new system?", ["Only the software vendor, since it knows the settings best", "Key users who know the work, supported by the partner", "The newest employee, who has no habits from the old system", "Nobody; leave the software's default settings unchanged"], 1,
 "Key users bring process knowledge; the partner advises on how the software supports it."),
step("Data migration", 11, """
<p>Moving data from old systems into the new one is often underestimated. Bad data in a new system undermines trust from day one.</p>
<h3>What to migrate</h3>
<ul><li><strong>Master data:</strong> customers, suppliers, products, prices, bills of materials, chart of accounts.</li>
<li><strong>Open transactions:</strong> open sales and purchase orders, open invoices, inventory balances.</li>
<li><strong>History:</strong> decide how much is needed. Often summary balances or a few years of history are enough, with older data kept accessible in an archive.</li></ul>
<h3>The migration cycle</h3>
<ol><li><strong>Extract</strong> data from old systems and spreadsheets.</li>
<li><strong>Cleanse:</strong> remove duplicates and inactive records, fix errors, standardize formats.</li>
<li><strong>Map</strong> old fields and codes to the new system's structure.</li>
<li><strong>Load</strong> into a test environment.</li>
<li><strong>Validate:</strong> check record counts, totals and samples with key users.</li></ol>
<p>Repeat the cycle in two or three trial runs before the final load at go-live.</p>
<h3>Start cleansing early</h3>
<p>Data cleansing is business work, not IT work: someone must decide which customers are inactive, which products are obsolete and which prices are correct. Start months before go-live. It is the best time to clean up years of accumulated clutter. Clean data also decides how useful the AI features will be: an assistant that reads duplicate customers and obsolete prices gives confident wrong answers.</p>
<h3>Worked example: Cedar Ridge's migration in numbers</h3>
<p>Cleansing started four months before go-live, with one owner per data type: the sales lead for customers and prices, the accounts lead for suppliers and the warehouse lead for items.</p>
<table><thead><tr><th>Data</th><th>Before</th><th>Removed</th><th>Migrated</th></tr></thead><tbody>
<tr><td>Customers</td><td>2,400</td><td>1,110 with no order in 24 months; 140 duplicates</td><td>1,150</td></tr>
<tr><td>Items</td><td>3,800</td><td>1,520 obsolete; 180 duplicates</td><td>2,100</td></tr>
<tr><td>Suppliers</td><td>610</td><td>330 inactive; 40 duplicates</td><td>240</td></tr>
<tr><td>Price lists</td><td>26</td><td>14 one-customer lists, consolidated into 3 new restaurant price tiers</td><td>15 (12 kept plus 3 new tiers)</td></tr>
</tbody></table>
""" + IL.fig(IL.cleansing(), "Figure: records before cleansing and records migrated. Between 42% and 61% of each list was inactive, obsolete, duplicated or consolidated.") + """
<p>Open transactions were loaded at cut-over: about 60 open sales orders, all open invoices, and 1,900 lots on hand, counted on the cut-over weekend.</p>
<h3>Mapping: old codes to new fields</h3>
<table><thead><tr><th>Old system or spreadsheet</th><th>New system</th><th>Rule</th></tr></thead><tbody>
<tr><td>Unit "cs"</td><td>CASE</td><td>Base selling unit</td></tr>
<tr><td>Unit "pal"</td><td>PALLET</td><td>Cases per pallet set per item (40 for most)</td></tr>
<tr><td>Unit "ea"</td><td>EACH</td><td>Only for items sold singly</td></tr>
<tr><td>Payment terms "N30", "net 30", "30 days"</td><td>NET30</td><td>Three spellings merged into one code</td></tr>
<tr><td>Lot number written on the packing slip</td><td>Lot number from the supplier's label</td><td>Captured at receiving from go-live</td></tr>
</tbody></table>
<h3>Validation checks</h3>
<ul><li><strong>Counts:</strong> records loaded equal records approved for migration, by type.</li>
<li><strong>Totals:</strong> the receivables total, about $3.13 million, matches the old system to the cent; stock value within 0.5% after the count.</li>
<li><strong>Samples:</strong> the warehouse lead checks 50 items (units, pallet size, location); the sales lead checks prices for 20 customers.</li></ul>
<p>Three trial loads were run. In the first, 9% of items failed, mostly for missing units of measure; in the second, 0.8%; in the third, none that blocked trading.</p>
<h3>Reconcile at go-live</h3>
<p>Plan a cut-over: when old systems stop taking transactions, how final balances are loaded and how inventory is counted. Reconcile opening balances, open orders and inventory against the old system and have finance sign off before trading starts in the new one.</p>
<p><strong>Read more:</strong> <a href="../post/data-strategy-for-ai-building-the-foundation-for-scalable.html">Data strategy for AI</a>.</p>
""", ["Migrate master data and open transactions; limit history to what you need.", "Run extract, cleanse, map, load and validate cycles several times.", "Start cleansing early and reconcile balances at cut-over."],
 "List your master data types and estimate how many records of each are inactive or duplicated. Assign an owner to clean each type.",
 "Who should decide which old customer and product records are inactive before migration?", ["The software vendor's data migration team", "Business data owners in each area", "Nobody; migrate everything and sort it out after go-live", "A random sample chosen by the IT lead"], 1,
 "Cleansing requires business judgment from data owners."),
step("Testing, training and go-live", 13, """
<p>The weeks before go-live decide whether the first month is smooth or chaotic.</p>
<h3>Testing</h3>
<table><thead><tr><th>Test type</th><th>Purpose</th></tr></thead><tbody>
<tr><td>Unit or configuration testing</td><td>Each function works as configured</td></tr>
<tr><td>Integration testing</td><td>Data flows correctly between systems</td></tr>
<tr><td>End-to-end scenario testing</td><td>Complete processes work with realistic data: quote to cash, procure to pay</td></tr>
<tr><td>User acceptance testing</td><td>Key users confirm the system supports their work</td></tr>
<tr><td>Cut-over rehearsal</td><td>The go-live steps and data load work in the time available</td></tr>
</tbody></table>
<p>Test exceptions as well as the normal path: returns, credits, partial shipments, price overrides, month-end.</p>
<h3>Training</h3>
<ul><li>Train by role, using your processes and data, close to go-live.</li>
<li>Provide short reference guides and recorded walkthroughs for common tasks.</li>
<li>Have key users act as first-line support for their colleagues.</li></ul>
<h3>Go-live readiness</h3>
<p>Hold a go/no-go decision with the sponsor against clear criteria: critical tests passed, data validated, users trained, support in place, cut-over plan rehearsed. If key criteria aren't met, a short delay is usually cheaper than a failed go-live.</p>
<h3>Worked example: one end-to-end test</h3>
<p>Cedar Ridge wrote 24 end-to-end tests, each run by a key user on test data. One of them, quote to cash for a grocery-chain order:</p>
<table><thead><tr><th>Step</th><th>Action</th><th>Expected result</th></tr></thead><tbody>
<tr><td>1</td><td>The chain sends an EDI order for 12 cases of hot sauce from batch B-0917, made with chili paste lot L2411</td><td>Order created automatically at the chain's price; stock reserved</td></tr>
<tr><td>2</td><td>The customer is close to its credit limit</td><td>Order held; the accounts lead releases it</td></tr>
<tr><td>3</td><td>The picker scans the wrong item on purpose, then the right one</td><td>Wrong item rejected; the batch with the earliest best-before date suggested first</td></tr>
<tr><td>4</td><td>The shipment is posted</td><td>Invoice sent by EDI the same day; stock reduced in cases</td></tr>
<tr><td>5</td><td>Payment arrives in the bank feed</td><td>Matched to the invoice; receivable cleared</td></tr>
<tr><td>6</td><td>A trace is run on chili paste lot L2411</td><td>Supplier receipt, batch B-0917 and this customer shown within five minutes</td></tr>
</tbody></table>
<p>A test passes only if every step gives the expected result. Failures go into the issue log with an owner and a retest date.</p>
<h3>Worked example: the go/no-go scorecard</h3>
<p>Two weeks before the planned date, the sponsor met the team and the partner:</p>
<table><thead><tr><th>Criterion</th><th>Threshold</th><th>Status</th></tr></thead><tbody>
<tr><td>End-to-end tests</td><td>All 24 pass</td><td>23 of 24: invoices to the certified grocery chain failed its EDI format check</td></tr>
<tr><td>Data</td><td>Third trial load clean; totals reconcile</td><td>Met</td></tr>
<tr><td>Training</td><td>All system users and warehouse staff</td><td>31 of 34; three warehouse staff booked for the week before go-live</td></tr>
<tr><td>Integrations</td><td>Both chains and the web store tested</td><td>Web store and one chain passed; the second chain's certification will finish two weeks after go-live</td></tr>
<tr><td>Cut-over rehearsal</td><td>No more than 40 working hours between Friday 16:00 and Sunday 15:00</td><td>Met: 30 hours</td></tr>
<tr><td>Support</td><td>Partner consultants on site in week 1</td><td>Met</td></tr>
</tbody></table>
<p>Decision: <strong>go, with conditions.</strong> The invoice format was fixed and retested the following week. The second chain's orders were entered by hand for two weeks after go-live, with the order count checked daily.</p>
<h3>Worked example: the cut-over weekend</h3>
<table><thead><tr><th>When</th><th>What</th></tr></thead><tbody>
<tr><td>Friday 14:00</td><td>Order cut-off; last orders entered in the old system</td></tr>
<tr><td>Friday 16:00</td><td>Old system set to read-only; final invoices issued</td></tr>
<tr><td>Friday 18:00 to Saturday 12:00</td><td>Stock counted by lot in two shifts, about 1,900 lots</td></tr>
<tr><td>Saturday 12:00 to 20:00</td><td>Final data load; counts and totals reconciled</td></tr>
<tr><td>Sunday 09:00 to 13:00</td><td>Key users run five tests on live data; finance signs off opening balances</td></tr>
<tr><td>Sunday 15:00</td><td>Final go confirmation with the sponsor</td></tr>
<tr><td>Monday 06:00</td><td>Warehouse starts on scanners; partner on site; first issue meeting at 10:00</td></tr>
</tbody></table>
""" + IL.fig(IL.cutover(), "Figure: the cut-over weekend. Bars are work blocks; diamonds are milestones, with the go decision and go-live in amber.") + """
<p>The lab after this lesson asks you to judge ten go-live findings: ready, fix before go-live, or go live and watch closely.</p>
<h3>Hypercare</h3>
<p>Plan intensive support for the first weeks: partner consultants available, daily issue meetings, quick fixes and extra staff for slower processing. Expect productivity to dip temporarily while people learn.</p>
<p>Integrations and automated flows need the same discipline: test each one end to end, including what happens when it fails, and name the person who gets the alert.</p>
<p><strong>Read more:</strong> <a href="../post/decoding-the-mysteries-of-api-architecture-a-software-designer-s-guide.html">API architecture for small businesses: how to wire systems</a>.</p>
""", ["Test configuration, integrations, end-to-end scenarios and exceptions, then rehearse cut-over.", "Train by role with your own processes and data, close to go-live.", "Use a go/no-go decision and plan intensive support after go-live."],
 "Draft your go/no-go criteria and a list of ten end-to-end test scenarios, including at least three exceptions.",
 "What should happen if key go-live criteria aren't met?", ["Go live anyway to keep the date, and fix problems in the first month", "Consider a short delay; it is usually cheaper than a failed go-live", "Cancel the project and restart the selection with another vendor", "Skip training for the remaining users so the date can be met"], 1,
 "Going live unprepared risks disruption that costs far more than a short delay."),
step("After go-live, and your selection roadmap", 9, """
<p>Go-live is the start of getting value, not the end of the project.</p>
<h3>The first months after go-live</h3>
<ul><li><strong>Stabilize:</strong> resolve issues, fix data errors, refine reports.</li>
<li><strong>Measure:</strong> check results against the business case goals, such as close time, accuracy and order cycle time.</li>
<li><strong>Adopt:</strong> retire old spreadsheets and workarounds; check that people use the system as designed.</li>
<li><strong>Improve:</strong> plan a second phase for features deferred from the first, such as advanced planning, portals, automated flows and AI features. Turning these on once the basics are stable is usually safer than launching everything on day one.</li></ul>
<h3>Worked example: Cedar Ridge three months after go-live</h3>
<table><thead><tr><th>Goal</th><th>Before</th><th>Target</th><th>After three months</th><th>Next step</th></tr></thead><tbody>
<tr><td>Re-keying of grocery-chain and web orders</td><td>14 hours a week</td><td>None</td><td>None for chain and web orders; emailed restaurant orders still typed, about 3 hours a week</td><td>Switch on AI drafts of emailed orders now</td></tr>
<tr><td>Time to trace a lot</td><td>2 days</td><td>2 hours</td><td>25 minutes in a mock recall (3 in the demonstration: real data and the customer contact list take longer)</td><td>Repeat the mock recall every six months</td></tr>
<tr><td>Month-end close</td><td>12 days</td><td>6 days</td><td>7 days</td><td>Automate accruals (month-end entries for costs not yet invoiced)</td></tr>
<tr><td>Stock accuracy</td><td>88%</td><td>97%</td><td>96%</td><td>Weekly cycle counts on fast-moving items</td></tr>
<tr><td>Days to collect</td><td>52</td><td>42</td><td>45</td><td>Overdue alerts; review terms for slow payers</td></tr>
</tbody></table>
<p>Two goals were met and three were close. Reporting the near-misses honestly, with a next step for each, kept the sponsor's trust and set the phase-two plan. The same review runs again at six and twelve months.</p>
<h3>A typical SME roadmap</h3>
<table><thead><tr><th>Phase</th><th>Typical duration</th><th>Key outputs</th></tr></thead><tbody>
<tr><td>Prepare</td><td>1–2 months</td><td>Process maps, pain points, business case, requirements</td></tr>
<tr><td>Select</td><td>2–3 months</td><td>Shortlist, RFP, scripted demos, scoring, TCO, references, contract</td></tr>
<tr><td>Implement</td><td>4–9 months, depending on scope</td><td>Design, configuration, data migration, testing, training, go-live</td></tr>
<tr><td>Stabilize and improve</td><td>3–6 months</td><td>Hypercare, adoption, measured benefits, phase-two plan</td></tr>
</tbody></table>
<p>Durations vary widely with scope, complexity and how much time your team can commit.</p>
<h3>Selection checklist</h3>
<ul><li>Processes mapped and pain points agreed.</li>
<li>Business case with measurable goals and full-cost budget.</li>
<li>Prioritized requirements with scenarios.</li>
<li>Shortlist of three or four, with partners evaluated.</li>
<li>Scripted demos with users and a pre-agreed scorecard.</li>
<li>Five-year TCO, references called, contract reviewed.</li>
<li>AI features tested on your data and priced at your volume; integrations listed with an owner each.</li>
<li>Key users committed and project governance in place.</li></ul>
<p>Module 5 adds AI features, automation and integration, then pulls Cedar Ridge's work together. The Digital Automation for SMEs course helps place software selection within a wider digital plan, and Data and Dashboards for SMEs helps you get value from the data the new system collects.</p>
<p><strong>Read more:</strong> <a href="../post/ai-readiness-preparing-your-organization-for-successful-ai-adoption.html">AI readiness: preparing your organization for AI</a>, before switching on phase-two AI features.</p>
""", ["After go-live: stabilize, measure, adopt and improve.", "A typical roadmap runs prepare, select, implement, stabilize.", "Use the checklist to confirm each step before moving on."],
 "Put the four roadmap phases into a calendar for your business with realistic durations, and check your progress against the selection checklist.",
 "After go-live, how should success be judged?", ["By whether the system is switched on and staff can log in", "Against the measurable goals in the business case", "By the number of features used across all the modules", "By the partner's opinion in its project close-out report"], 1,
 "Measuring against business case goals shows whether the investment delivered."),
]

M5 = [
step("AI features in business software: what to believe", 9, """
<p>Every vendor now presents AI. Some features save real time today; others are early, narrow or still on a roadmap. Your job in selection is to find out which is which, at your volume and on your data.</p>
<h3>Three kinds of AI you will be shown</h3>
<table><thead><tr><th>Kind</th><th>What it does</th><th>Examples</th></tr></thead><tbody>
<tr><td>Assistants</td><td>Draft, summarize and answer questions inside the software</td><td>Product descriptions, email replies, "which customers are over their credit limit?"</td></tr>
<tr><td>Agents</td><td>Carry out a multi-step task, usually ending in a draft for a person to approve</td><td>Turn an emailed order into a draft sales order; prepare payment reminders</td></tr>
<tr><td>AI inside features</td><td>Make one feature smarter</td><td>Reading supplier invoices, suggesting bank matches, flagging unusual entries, forecasts</td></tr>
</tbody></table>
<h3>What usually works, and what to treat with care</h3>
<p>Features that tend to deliver for SMEs read documents into draft transactions, suggest matches for a person to confirm, draft text, and answer questions about data the user can already see. Treat with more care anything that decides on money or customer commitments without review, and forecasts built on short or messy history.</p>
<h3>How to test AI in a demonstration</h3>
<ol><li><strong>Your data:</strong> give the vendor two or three of your real documents, such as an emailed order and a supplier invoice.</li>
<li><strong>The review step:</strong> ask what the user sees, what they can change and what is recorded.</li>
<li><strong>A failure:</strong> a blurred scan, an unknown item, a price that doesn't match. Good software says it is unsure.</li>
<li><strong>Access:</strong> ask whether the AI can see only what the user is allowed to see.</li>
<li><strong>Availability:</strong> is it released today in your edition, language and region, or planned?</li>
<li><strong>Cost:</strong> is it included, a per-user add-on, or billed by usage? What would your monthly volume cost?</li></ol>
<h3>Keep AI in proportion</h3>
<p>Buy what ships today and treat the roadmap as a possible bonus. Core fit to your must-haves still decides most of the outcome. A strong assistant on a system that can't handle your lot tracing or pricing rules is a poor trade. The lab after this lesson asks you to sort AI claims from a demonstration.</p>
<p><strong>Read more:</strong> <a href="../post/levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents.html">AI agent autonomy levels and human-in-the-loop design</a>. Worked example, one product (Microsoft Dynamics 365 Business Central): <a href="../post/business-central-agents-sales-order-and-payables.html">Agents that take orders and pay bills</a>.</p>
""", ["Assistants, agents and AI inside features are different things; ask which you are seeing.", "Test AI on your own documents, including the review step and a failure.", "Check availability today and cost at your volume; don't trade must-haves for AI."],
 "Pick two documents your staff key in by hand every week. Write a demo scenario for each: what the AI should produce, what a person checks, and what counts as a failure.",
 "A vendor shows an AI agent creating sales orders using its own demo company. What should you ask next?", ["Whether the screen colours and the logo can be changed to match your own brand", "To see it on your own emailed orders, including the review step and a failure", "For a larger discount on the subscription if you sign this quarter", "Nothing more; a working demo already proves it will work for you"], 1,
 "Demo data is tidy. Your documents, the review step and a failure case show how it will really behave."),
step("Automation and integration patterns", 9, """
<p>A new system rarely stands alone. It exchanges data with your web store, bank, payroll, carriers and sometimes a CRM, warehouse system or large customers' EDI. How each link is built affects cost, reliability and who fixes it at 7 a.m. when it stops.</p>
<h3>Four ways to automate or connect, simplest first</h3>
<table><thead><tr><th>Approach</th><th>Use it for</th><th>Who maintains it</th></tr></thead><tbody>
<tr><td>Built-in features</td><td>Approvals, recurring documents, alerts, standard bank feeds</td><td>Vendor; you configure</td></tr>
<tr><td>Marketplace connectors</td><td>Common links such as e-commerce, shipping, payroll</td><td>Connector publisher; check support and pricing</td></tr>
<tr><td>Workflow and integration tools</td><td>Flows across systems: notifications, approvals, moving records</td><td>You or your partner; usually low-code (built by configuring rather than programming)</td></tr>
<tr><td>Custom integration through the system's API (application programming interface: the door other software uses to read and write its data)</td><td>Unusual links, high volumes, your own apps</td><td>Your developer or partner; needs documentation</td></tr>
</tbody></table>
<p>Start with the first row, the simplest, and move down the table only when the simpler option can't do the job. Each step down adds build cost and something to maintain through upgrades.</p>
<h3>Rules that prevent most integration problems</h3>
<ul><li><strong>One system of record per type of data:</strong> decide which system owns customers, items, prices, stock and invoices. Others read from it or receive copies.</li>
<li><strong>Direction and timing:</strong> one-way or two-way, real time or scheduled.</li>
<li><strong>Errors:</strong> what happens when a record fails, where it waits and who gets the alert.</li>
<li><strong>Limits:</strong> most cloud systems cap how many API requests an integration can make in a period or at the same time; ask what yours are.</li>
<li><strong>A register:</strong> list every integration with its owner, purpose, data, schedule and how to restart it.</li></ul>
<h3>Outside AI agents</h3>
<p>Vendors increasingly let outside AI tools read or act on business data through an open standard such as the Model Context Protocol (MCP), which lets AI tools connect to business systems. Treat each one as an integration: the least access that does the job, its own account and a log of what it did.</p>
<h3>Count the checking time</h3>
<p>Automation that needs a person to check its output still saves time, but less than the brochure says. The lab after this lesson calculates payback with review time included.</p>
<p><strong>Read more:</strong> <a href="../post/decoding-the-mysteries-of-api-architecture-a-software-designer-s-guide.html">API architecture for small businesses</a> and <a href="../post/agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems.html">AI agent interoperability: MCP, A2A, ERP and CRM</a>. Worked example, one product (Microsoft Dynamics 365 Business Central): <a href="../post/business-central-automation-stack-explained.html">The automation stack, layer by layer</a>.</p>
""", ["Use built-in features and standard connectors before custom integration.", "Name one system of record for each type of data, and an owner for each integration.", "Plan for errors, API limits and the time people spend checking automated output."],
 "List every system your business uses. For each type of data (customers, items, prices, stock, invoices), write which system should own it and which systems need a copy.",
 "Customer records exist in both the ERP and the CRM. What should be decided first?", ["Which system is the system of record for customers", "Which of the two systems has the nicer customer screen", "Whether to delete the CRM and keep only the ERP records", "How many users each system has and what each one costs"], 0,
 "Naming the owner of each type of data prevents conflicting copies and decides the direction of each integration."),
step("Worked example: one company through the method", 10, """
<p>Cedar Ridge Foods is a fictional distributor of specialty foods in the Fraser Valley, with 48 staff and a small sauce line. The numbers are illustrative; the steps are the ones in this course. Systems A, B and C are invented and are not modelled on any real product.</p>
<p>Earlier lessons each showed one piece of Cedar Ridge's work: the process maps (lesson 3), business case (4), shortlist (6), RFP answers and pricing (7), demonstration scenario (8), weights test (9), negotiating table (11), team and decision log (13), data migration (14), tests and go-live decision (15) and results (16). This lesson puts the pieces together.</p>
<h3>Lessons 1–4: the case for change</h3>
<p>Cedar Ridge runs on an accounting package, spreadsheets and a web store. Three people re-key about 180 orders a week from grocery chains, restaurants and the web store, around 14 hours. A mock recall took two days of spreadsheet work. Month-end takes 12 working days, stock accuracy is about 88% and customers pay in 52 days on average. Its goals: trace any lot within two hours, close in 6 days, stop re-keying grocery-chain and web orders (by moving the chains to EDI), reach 97% stock accuracy and collect in 42 days. The business case showed payback in about 39 months, plus about $760,000 of one-time cash from collecting faster and holding less stock.</p>
<h3>Lessons 5–8: requirements and demonstrations</h3>
<p>Five must-haves led the list: lot tracing forward and back; EDI with two grocery chains; web orders imported automatically; buying by the pallet and selling by the case or each; and simple batch recipes that consume lots. One AI scenario was added: turn a restaurant's emailed order into a draft sales order. Eight systems became a shortlist of three: System A, a general cloud ERP with a regional partner; System B, a food-industry ERP; System C, a lower-cost suite with a partner in another province. Each ran the same eight-scenario script, including a mock recall.</p>
<h3>Lessons 9–10: scoring and total cost</h3>
<table><thead><tr><th>Criterion</th><th>Weight</th><th>A</th><th>B</th><th>C</th></tr></thead><tbody>
<tr><td>Fit to must-have scenarios</td><td>35%</td><td>4</td><td>5</td><td>3</td></tr>
<tr><td>Usability</td><td>15%</td><td>4</td><td>3</td><td>4</td></tr>
<tr><td>Partner and references</td><td>20%</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>Five-year total cost</td><td>20%</td><td>3</td><td>4</td><td>5</td></tr>
<tr><td>Technology, integration, security and AI</td><td>10%</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td><strong>Weighted score</strong></td><td></td><td><strong>3.80</strong></td><td><strong>3.90</strong></td><td><strong>3.55</strong></td></tr>
</tbody></table>
<p>System A had the best AI order entry; System B traced a lot in minutes as standard; System C needed an add-on for recalls. B cost less than A over five years even though its price per user was higher. Each total is 22 users' subscriptions plus one-time costs (partner fees, about $90,000 of internal time and $18,000 of scanners and printers) plus five years of other annual costs (EDI, connectors, support and AI usage), at list prices before renewal increases:</p>
<ul><li><strong>A:</strong> $120 a user a month ($31,680 a year), $298,000 one-time (partner fees of $190,000 for more configuration), $14,400 a year including a paid EDI add-on: <strong>$528,400</strong>.</li>
<li><strong>B:</strong> $140 a user a month ($36,960 a year), $258,000 one-time (partner fees of $150,000), $12,600 a year: <strong>$505,800</strong>.</li>
<li><strong>C:</strong> $85 a user a month ($22,440 a year), $228,000 one-time (partner fees of $120,000), $14,200 a year including a recall add-on: <strong>$411,200</strong>.</li></ul>
<h3>Lessons 9 and 11–12: final round, contract and partner</h3>
<p>With A and B close, Cedar Ridge paid for a half-day workshop on the recall and EDI scenarios with each, and called two more references for B's partner. B was chosen: its fit on the must-haves mattered more than A's stronger AI, because EDI would carry most order volume anyway. The contract capped renewal increases, kept data hosted in Canada, named where the AI features process data, excluded use of its data to train AI models, and set an export format for exit.</p>
<h3>Lessons 13–16 and Module 5: implementation and AI</h3>
<p>Core functions (finance, inventory, lots, EDI and the web-store connector) went live together in month 6 after contract signing, a big bang for the core. AI supplier-invoice capture and the emailed-order agent were scheduled for month 9, after the data had settled, each with a review step and a monthly usage budget. Three months after go-live the team measured the five goals against the business case (lesson 16), then switched on the AI features.</p>
<p><strong>Read more:</strong> <a href="../post/the-ultimate-guide-to-choosing-the-right-erp-for-your-business.html">Choosing and implementing an ERP for a small or mid-sized business</a>.</p>
""", ["Goals and must-haves set early drove every later decision.", "Close scores called for a final round, not a coin toss.", "A higher price per user can still mean a lower five-year cost; AI came second to must-have fit."],
 "Write your own one-page version of this example: four or five measurable goals, five must-haves, one AI scenario and the criteria and weights you would score with.",
 "Cedar Ridge's top two systems scored 3.80 and 3.90. What did it do next?", ["Picked the higher score immediately and signed the contract within that week", "Ran a final round on the critical scenarios and called more references", "Chose the cheapest system instead, since the top scores were so close", "Restarted the whole selection with a new long list of vendors"], 1,
 "Close scores call for a deeper test of the scenarios that matter most before deciding."),
step("Running AI safely after go-live", 8, """
<p>Once AI features and automated flows are switched on, someone has to own them. Light, regular governance keeps them useful and avoids surprises in cost, errors or privacy.</p>
<h3>A one-page rule set</h3>
<table><thead><tr><th>Risk</th><th>Examples</th><th>Control</th></tr></thead><tbody>
<tr><td>Low</td><td>Drafting text, summaries, answering questions</td><td>User reads before using</td></tr>
<tr><td>Medium</td><td>Draft orders, invoices from documents, match suggestions</td><td>Person reviews before posting</td></tr>
<tr><td>High</td><td>Payments, credit limits, price changes, customer commitments</td><td>Approval by a named person, with a second check above a set amount</td></tr>
<tr><td>Not automated</td><td>Changing supplier bank details</td><td>Done by a person after a call-back to a known number</td></tr>
</tbody></table>
<h3>Access, logs and cost</h3>
<ul><li>AI features should see only what the user can see. Give each agent or integration its own account with the least access it needs, never a shared administrator login.</li>
<li>Keep the logs, and each month check a sample of AI-created records.</li>
<li>Set a monthly budget for AI usage, with an alert before it is reached.</li></ul>
<h3>Privacy in Canada</h3>
<p>This is general information, not legal advice. Which law applies depends on where you operate. In British Columbia, Alberta and Quebec, the provincial private-sector privacy law generally applies to business within the province. The federal Personal Information Protection and Electronic Documents Act (PIPEDA) applies in the other provinces, to federally regulated businesses, and to personal information that crosses provincial or national borders. Under all of them you remain accountable when a vendor processes personal information for you.</p>
<ul><li><strong>Ask where AI processing happens.</strong> It can differ from where the main system stores your data.</li>
<li><strong>British Columbia:</strong> no data-residency rule for private businesses, but you must make reasonable security arrangements, including with vendors.</li>
<li><strong>Alberta:</strong> you must tell people when a service provider outside Canada handles their information, and name the country in your privacy policy.</li>
<li><strong>Quebec:</strong> a privacy impact assessment is required before personal information is sent outside the province, including to a cloud or AI provider in another province or country. People must be told when a decision about them is made only by automated processing.</li>
<li><strong>Federal reform:</strong> Bill C-36, introduced in June 2026, would replace PIPEDA's private-sector privacy rules. It was still at second reading in the House of Commons in December 2026; check its status before relying on either.</li></ul>
<h3>A quarterly review</h3>
<ul><li>Usage and cost against budget.</li>
<li>Errors found in the samples, and incidents.</li>
<li>Who and what has access; remove what is no longer needed.</li>
<li>New AI features in vendor releases: switch them on deliberately, not by default.</li>
<li>Results against the business case goals.</li></ul>
<p><strong>Read more:</strong> <a href="../post/ai-governance-for-small-businesses.html">AI governance for small businesses</a> and <a href="../post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit.html">Agent security and identity</a>.</p>
""", ["Match controls to risk: review drafts, approve money, never automate bank-detail changes.", "Give agents their own least-access accounts, keep logs and budget AI usage.", "Know which Canadian privacy rules apply and where AI processing happens; review quarterly."],
 "Draft your one-page AI rule set: list the AI features you expect to use, place each in a risk level, and name who reviews or approves each one.",
 "An AI agent prepares supplier payments. What control fits?", ["Let it pay automatically to save time, since it always follows the rules it was given", "Approval by a named person before payment, with a second check above a set amount", "Give it the administrator's login so it is never blocked by permissions", "Review a summary of what it paid once a year, at the annual audit"], 1,
 "Payments are high risk: a named person approves, with a second check for larger amounts."),
]

course = dict(
 id="choosing-erp-and-business-software",
 title="Choosing ERP and Business Software",
 tagline="Select the right ERP, CRM or warehouse system with clear requirements, scripted demos, total cost comparisons, a realistic implementation plan and a clear view of AI, automation and integration.",
 summary="A practical course for owners, managers and project leads in small and mid-sized businesses who are choosing major business software. You will learn to recognize when you have outgrown your systems, understand the main types of software, map processes, build a business case, write scenario-based requirements, shortlist vendors and partners, run scripted demonstrations, score options, compare total cost of ownership and negotiate contracts. It covers implementation governance, data migration, testing, training, go-live and a selection roadmap, then closes with how to judge AI features, plan automation and integrations, and run AI safely after go-live, with one fictional company followed through the whole method.",
 audience=["Owners and general managers considering a new ERP or business system",
           "Finance, operations and IT leads running a software selection",
           "Key users who will help choose and implement a new system",
           "Advisers helping SMEs plan technology investments"],
 outcomes=["Recognize when systems are outgrown and understand ERP, CRM, WMS and MES",
           "Map processes and build a business case with measurable goals and full costs",
           "Write prioritized, scenario-based requirements and shortlist vendors and partners",
           "Run scripted demonstrations and score options with a weighted scorecard",
           "Compare five-year total cost of ownership and negotiate key contract terms",
           "Plan implementation governance, data migration, testing, training and go-live",
           "Test AI features on your own data, plan integrations and govern AI after go-live"],
 modules=[
  dict(title="Do You Need New Software?", summary="Signs you've outgrown your systems, types of business software, process mapping and the business case.", steps=M1),
  dict(title="Requirements and the Market", summary="Writing requirements, shortlisting vendors and partners, focused RFPs and scripted demonstrations.", steps=M2),
  dict(title="Decide and Contract", summary="Scoring and selection, total cost of ownership, contracts and negotiation, and the implementation approach and partner.", steps=M3),
  dict(title="Implement and Get Value", summary="Project team and governance, data migration, testing, training and go-live, and the roadmap after go-live.", steps=M4),
  dict(title="AI, Automation and Integration", summary="Judging AI features, automation and integration patterns, a worked example of the whole method, and running AI safely after go-live.", steps=M5)],
 labs=[
  dict(id="erp-which-system", type="classify", title="Which system usually handles it?", after_step=2,
       intro="Match twelve business functions to the type of system that usually handles them in an SME: accounting or ERP, CRM, or a warehouse management system. Then check your answers.",
       config=dict(categories=["Accounting or ERP", "CRM", "Warehouse management (WMS)"], items=[
        dict(text="Posting supplier invoices and paying them", answer=0, why="Payables are core accounting and ERP functions."),
        dict(text="Producing the monthly income statement", answer=0, why="Financial statements come from the general ledger in accounting or ERP."),
        dict(text="Calculating material requirements from a production plan", answer=0, why="MRP is an ERP manufacturing function."),
        dict(text="Entering and confirming sales orders with pricing", answer=0, why="Sales order processing is a core ERP function (some CRMs pass orders to the ERP)."),
        dict(text="Tracking leads and sales opportunities by stage", answer=1, why="Pipeline management is the core job of a CRM."),
        dict(text="Logging calls, emails and meetings with customers", answer=1, why="Activity history lives in the CRM."),
        dict(text="Running email marketing campaigns to segments", answer=1, why="Marketing automation is usually part of or linked to CRM."),
        dict(text="Managing customer service cases", answer=1, why="Service case management is a common CRM function."),
        dict(text="Directing pickers to bins in the most efficient sequence", answer=2, why="Directed picking is a WMS function."),
        dict(text="Scanning items at receiving and put-away into bin locations", answer=2, why="Detailed location control and scanning are WMS strengths."),
        dict(text="Planning wave picking across many orders", answer=2, why="Wave planning is a warehouse management function."),
        dict(text="Generating cycle counts by bin location", answer=2, why="Location-level counting is a WMS function (basic ERPs offer simpler counting)."),
       ])),
  dict(id="erp-option-matrix", type="matrix", title="Comparing shortlisted options", after_step=8,
       intro="Place seven options from a fictional software selection on a grid of fit to requirements against total cost, to see which deserve the final round.",
       config=dict(x="Five-year total cost", y="Fit to must-have scenarios", x_low="Lower cost", x_high="Higher cost", y_low="Poor fit", y_high="Strong fit",
        quadrants=dict(top_left="Best value: final round", top_right="Strong but costly: negotiate", bottom_left="Cheap but risky", bottom_right="Avoid"),
        items=[dict(name="Mid-market ERP with strong local partner", x=3, y=5),
               dict(name="Industry-specific system", x=2, y=4),
               dict(name="Large enterprise ERP", x=5, y=4),
               dict(name="Upgraded accounting package plus add-ons", x=1, y=2),
               dict(name="Heavily customized option", x=5, y=2),
               dict(name="Suite missing two must-haves", x=2, y=2),
               dict(name="Best-of-breed ERP + WMS combination", x=4, y=4)])),
  dict(id="erp-weights", type="calc", title="Does the winner survive a change of weights?", after_step=9,
       intro="Change the weights for Cedar Ridge's five criteria and watch whether the leader changes. The scores for Systems A, B and C stay as the team gave them in lesson 9.",
       config=dict(calc="erp_weights", note="Scores use your weights rescaled to 100%. Try moving just 5 points from fit to partner. If the leader changes with small, reasonable shifts, test the weak spot before you decide.")),
  dict(id="erp-tco-calculator", type="calc", title="Five-year total cost of ownership", after_step=10,
       intro="Enter users, subscription price, implementation fees, internal time, other annual costs and AI add-ons and usage to see one-time costs, recurring costs, year-1 cost and total cost of ownership.",
       config=dict(calc="tco", note="Ask each vendor for the same scope so totals are comparable. Add expected renewal increases to the subscription price if the contract allows them, and price AI usage at the volume you expect.")),
  dict(id="erp-golive-ready", type="classify", title="Go-live readiness: ready, fix first or watch?", after_step=15,
       intro="Two weeks before go-live, ten findings land on the sponsor's desk. Sort each one: ready, fix before go-live, or go live and watch closely. Then check your answers.",
       config=dict(categories=["Ready", "Fix before go-live", "Go live and watch closely"], items=[
        dict(text="Stock value is 0.3% below the count, inside the agreed 0.5%, and the difference is explained", answer=0, why="Within the tolerance set in the data checks (lesson 14) and explained: ready."),
        dict(text="Opening stock value is 4% below the count and nobody can explain why", answer=1, why="Unexplained gaps in opening balances undermine trust from day one; reconcile first."),
        dict(text="Three warehouse staff are untrained, with training booked for the week before go-live", answer=2, why="A plan exists; check attendance and support them closely in week 1."),
        dict(text="Invoices to one grocery chain fail its EDI format check", answer=1, why="A customer-facing failure: fix and retest, or agree and test a manual fallback, before go-live."),
        dict(text="Receivables in the new system match the old total to the cent", answer=0, why="The key financial reconciliation is met."),
        dict(text="A management report the controller wants for month-end is not built yet", answer=2, why="Not needed to trade on day one; schedule it before the first month-end."),
        dict(text="The cut-over rehearsal took 52 hours, but the weekend window is 40", answer=1, why="The plan doesn't fit the window; shorten it or change the date."),
        dict(text="Two screen-label issues are still open, logged with owners; neither affects orders, stock or invoices", answer=0, why="Minor, owned and harmless to trading: not a reason to wait."),
        dict(text="Users find the new order screen slower than the old spreadsheet in testing", answer=2, why="Common at first; track order-entry times and add shortcuts or training if it persists."),
        dict(text="Nobody is named to receive integration error alerts", answer=1, why="Failed orders would sit unseen; name an owner before go-live."),
       ])),
  dict(id="erp-ai-claims", type="classify", title="Judging AI claims in a demonstration", after_step=17,
       intro="Sort nine things a vendor showed or said about AI during a demonstration: count it, test it before you count it, or discount it. Then check your answers.",
       config=dict(categories=["Count it", "Test it first", "Discount it"], items=[
        dict(text="An agent turned one of your own emailed orders into a draft sales order, and a user corrected one line before approving it", answer=0, why="Your data, a visible review step and a correction: real evidence, ideally backed by seeing a failure case too."),
        dict(text="A demand forecast shown only on the vendor's demo company", answer=1, why="Forecasts depend on your history; ask for a test on your data before counting it."),
        dict(text="'That agent is coming in the next release'", answer=2, why="Roadmap items are not available to you yet; buy what ships today."),
        dict(text="Bank-matching suggestions on your sample statement, each showing why it matched", answer=0, why="Shown on your data, with explanations a person can check."),
        dict(text="'The AI cleans your data, so you can skip data cleansing'", answer=2, why="AI reads the data it is given; duplicates and wrong prices still need people to fix them."),
        dict(text="A chat answer about stock levels, but nobody could say which data it used or who can see it", answer=1, why="Useful only once you know its data source and that it respects user permissions."),
        dict(text="A slide claiming 80% less manual work, with no customer named", answer=2, why="Marketing claims without evidence don't count toward the decision."),
        dict(text="Product descriptions drafted from your own item data, edited before they were published", answer=0, why="Low risk, shown on your data, with a person in control."),
        dict(text="The agent read your invoice correctly, but the vendor declined to show what happens with a blurred scan", answer=1, why="A good start on your data, but lesson 17 also asks to see a failure; test it before you count it."),
       ])),
  dict(id="erp-automation-payback", type="calc", title="Automation payback with review time", after_step=18,
       intro="Enter the hours a task takes today, how much of it an AI feature or automated flow would handle, the time people still spend checking the output, and the costs, to see the hours freed, net yearly saving and payback.",
       config=dict(calc="ai_automation_payback", note="Review time is real work: if people must check every record, count it. Include licences, usage credits and connector subscriptions in the monthly cost.")),
 ],
 figures=[
  dict(step=2, type="compare", title="Suite vs best of breed", caption="Toggle between the two approaches and compare their trade-offs.",
       config=dict(left=dict(title="ERP suite", points=["One vendor, one database", "Fewer integrations to build and maintain", "One source of truth for reporting", "Some modules may be less deep than specialists"]),
                   right=dict(title="Best of breed", points=["Specialist systems for demanding areas", "Deeper functions where you need them", "More integrations and vendors to manage", "Data may need reconciling between systems"]))),
  dict(step=5, type="flow", title="The selection process", caption="Click each step to see its main output.",
       config=dict(steps=[
        dict(label="Map processes", text="Current processes, pain points and future state."),
        dict(label="Requirements", text="Must, should and could, with scenarios."),
        dict(label="Shortlist", text="Three or four systems and partners, references checked."),
        dict(label="Scripted demos", text="Your scenarios and data, scored immediately."),
        dict(label="Decide", text="Weighted score, five-year TCO, contract and due diligence.")])),
  dict(step=10, type="bars", title="Example: five-year TCO by category", caption="Illustrative 25-user cloud ERP. The subscription is the largest item, but one-time and other costs add about 80% more.",
       config=dict(unit="CA$", items=[dict(label="Subscriptions (5 years)", value=165000, highlight=True), dict(label="Implementation partner", value=60000), dict(label="Other annual costs (5 years)", value=30000), dict(label="Internal staff time", value=25000), dict(label="AI add-ons and usage (5 years)", value=20000)],
        note="Total $300,000, or $200 per user per month over five years.")),
  dict(step=13, type="stack", title="What makes an implementation succeed", caption="Click each layer, from the bottom up.",
       config=dict(top_label="A system people use", layers=[
        dict(label="Committed sponsor", text="Owns the business case and makes timely decisions."),
        dict(label="Key users with time", text="Design, test and champion their areas."),
        dict(label="Clean data", text="Master data cleansed and validated before go-live."),
        dict(label="Standard processes", text="Customize only what truly makes you different."),
        dict(label="Testing and training", text="End-to-end tests, role-based training, go/no-go decision.")])),
  dict(step=14, type="cycle", title="The data migration cycle", caption="Click each stage. Run the cycle two or three times before the final load.",
       config=dict(center="Trial runs", stages=[
        dict(label="Extract", text="Pull data from old systems and spreadsheets."),
        dict(label="Cleanse", text="Remove duplicates and inactive records; fix errors."),
        dict(label="Map", text="Match old fields and codes to the new structure."),
        dict(label="Load", text="Load into a test environment."),
        dict(label="Validate", text="Check counts, totals and samples with key users.")])),
  dict(step=16, type="timeline", title="A typical SME software roadmap", caption="Click each phase. Durations vary with scope and team time.",
       config=dict(phases=[
        dict(label="1–2 months", title="Prepare", items=["Process maps", "Business case", "Requirements"]),
        dict(label="2–3 months", title="Select", items=["Shortlist and RFP", "Scripted demos", "Scoring, TCO, contract"]),
        dict(label="4–9 months", title="Implement", items=["Design and configuration", "Data migration", "Testing, training, go-live"]),
        dict(label="3–6 months", title="Stabilize", items=["Hypercare", "Adoption", "Measured benefits", "Phase-two plan"])])),
  dict(step=18, type="stack", title="Ways to automate or connect", caption="Click each layer. Start at the bottom and move up only when the simpler option can't do the job.",
       config=dict(top_label="Each step up adds build cost and upkeep", layers=[
        dict(label="Built-in features", text="Approvals, recurring documents, alerts and standard bank feeds, configured in the system."),
        dict(label="Marketplace connectors", text="Ready-made links for e-commerce, shipping and payroll; check who supports them and what they cost."),
        dict(label="Workflow and integration tools", text="Low-code flows across systems: notifications, approvals, moving records."),
        dict(label="Custom API integration", text="For unusual links, high volumes or your own apps; needs a developer and documentation.")])),
  dict(step=19, type="bars", title="Cedar Ridge Foods: five-year total cost", caption="Fictional example. System B cost a little less than A over five years despite a higher price per user; C was cheapest but needed an add-on for recalls.",
       config=dict(unit="CA$", items=[dict(label="System A: general cloud ERP", value=528400), dict(label="System B: food-industry ERP (chosen)", value=505800, highlight=True), dict(label="System C: lower-cost suite", value=411200)],
        note="B won on fit to the must-have scenarios: weighted score 3.90 against 3.80 for A and 3.55 for C.")),
  dict(step=20, type="cycle", title="The quarterly AI review", caption="Click each stage. A short review every quarter keeps AI features useful, safe and on budget.",
       config=dict(center="Every quarter", stages=[
        dict(label="Usage and cost", text="Compare AI usage and spend with the budget."),
        dict(label="Quality", text="Review errors found in the monthly samples and any incidents."),
        dict(label="Access", text="Check who and what has access; remove what is no longer needed."),
        dict(label="New features", text="Decide which features from new releases to switch on."),
        dict(label="Results", text="Measure against the business case goals.")])),
 ],
 exam=[
  E("Which is a strong sign a business has outgrown its systems?", ["Orders are re-keyed into several systems and spreadsheets", "Staff use email to send quotes and order confirmations", "Reports are reviewed monthly at a management meeting", "The business has a website with a simple contact form"], 0, "Re-keying signals disconnected systems."),
  E("What does an ERP system mainly do?", ["Manage marketing campaigns and the email lists behind them", "Run operations and finance on one shared database", "Replace email and chat as the main way staff communicate", "Host the website and the online store's product pages"], 1, "ERP integrates operations and finance."),
  E("What is a key trade-off of a best-of-breed approach?", ["No integrations are needed because each system works on its own", "Less depth of function in every area than an all-in-one suite", "Deeper specialist functions but more integrations to manage", "Only one vendor to manage for support, contracts and upgrades"], 2, "Specialist systems bring depth and integration work."),
  E("Why map processes before talking to vendors?", ["Vendors require a full process map by law before they quote", "To make the vendor demonstrations shorter and cheaper to run", "To avoid buying any software until every process is perfect", "So your needs, not vendor features, lead the selection"], 3, "Process maps keep the selection focused on your needs."),
  E("For a standard process such as payables, what is usually best?", ["Adopt the software's standard way", "Customize to match the old system exactly", "Keep it in spreadsheets", "Outsource it"], 0, "Standard processes rarely justify customization."),
  E("Which goal is best for a business case?", ["Get better software that suits the business for the long term", "Close the books in 5 working days instead of 12", "Be more modern than our competitors within two years", "Make staff happier with the tools they use every day"], 1, "Measurable goals can be checked after go-live."),
  E("What makes a requirement a 'must have'?", ["Any feature a vendor mentions as a strength in its sales calls", "Anything that would be nice to have if the budget allows", "A system without it is unacceptable for the business", "It appears in every brochure, so every system will have it"], 2, "Must-haves are truly essential and should be few."),
  E("Why use scenarios in requirements?", ["They are shorter than feature lists and quicker for all to read", "Vendors cannot answer them, which keeps weak vendors out early", "They remove the need for demonstrations later in the selection", "They show how the system handles your real work"], 3, "Scenarios test real fit."),
  E("Why evaluate the implementation partner alongside the software?", ["Partner capability strongly affects success", "Partners write and set the software's code for each customer", "Partners are only involved in the sale, not the implementation", "It is a legal requirement for any software purchase in Canada"], 0, "The same software can succeed or fail depending on the partner."),
  E("A requirement is met only by customization. What does that imply?", ["No additional cost", "More build cost and upgrade risk", "The requirement is unimportant", "It will be free in the next version"], 1, "Customizations add cost and complicate upgrades."),
  E("What is the purpose of a scripted demonstration?", ["To see the vendor's best features presented by its top sales team", "To shorten the selection by skipping the written proposals", "To make vendors show how they handle your scenarios and data", "To negotiate a lower price while the vendor is in the room"], 2, "Scripts reveal real fit."),
  E("When should scorecard weights be agreed?", ["After choosing a favourite", "After the contract", "Never", "Before the demonstrations"], 3, "Agreeing first avoids bias."),
  E("Why compare five-year total cost of ownership?", ["Implementation, integrations, training and internal time add to the subscription", "Subscriptions never change, so the first year's price holds for all five years", "Year one is normally free, so a five-year view is the only fair comparison", "Vendors require a five-year figure before they will send a formal proposal"], 0, "TCO captures all costs."),
  E("25 users at $100 per user per month. What is the annual subscription?", ["$2,500", "$30,000", "$25,000", "$300,000"], 1, "25 × $100 × 12 = $30,000."),
  E("Which contract term protects access to your data if you leave?", ["Logo usage and publicity rights", "Training schedule and course fees", "Exit and data return terms", "Support office hours and contacts"], 2, "Exit terms set how you get your data back."),
  E("Which implementation approach puts all modules live at once?", ["Pilot", "Phased", "Hybrid only", "Big bang"], 3, "Big bang goes live all at once."),
  E("What is a common customer-side cause of failed implementations?", ["Key users without time, slow decisions and poor data", "Too much training for users before the system goes live", "Too few features in the new system compared with the old one", "An experienced partner who pushes back on customization requests"], 0, "Customer commitment is critical."),
  E("Who should decide which records are inactive before data migration?", ["The vendor's sales rep", "Business data owners", "Nobody; migrate everything", "The newest employee"], 1, "Cleansing needs business judgment."),
  E("What should happen if go-live criteria aren't met?", ["Go live anyway on the planned date", "Cancel the project and start again", "Consider a short delay", "Skip the remaining testing to save time"], 2, "A short delay is usually cheaper than a failed go-live."),
  E("After go-live, how should success be judged?", ["By the number of screens and reports now in use", "By the partner's opinion in its close-out report", "By whether the system is switched on and running without errors", "Against the measurable goals in the business case"], 3, "Business case goals define success."),
  E("What is the best evidence that an AI feature will work for you?", ["Seeing it on your own documents, including the review step and a failure", "A slide promising a large percentage saving, backed by a well-known analyst quote", "A promise from the sales team that it ships in the next release", "A polished demo that uses the vendor's own sample company and data"], 0, "Your data, the review step and a failure case show real behaviour."),
  E("What should you ask about AI pricing before signing?", ["Only the price per user per month for the core subscription", "What your expected usage would cost, and whether you can set a cap", "Nothing, because AI features are always included free of charge", "Which AI model the vendor uses and how many parameters that model has"], 1, "Usage-based AI charges vary; price your expected volume."),
  E("Which way to connect two systems should you consider first?", ["A custom integration written from scratch", "A nightly spreadsheet export and import done by staff", "A built-in feature or a standard connector", "Replacing both systems with a single new one"], 2, "Simpler options cost less to build and maintain."),
  E("What does 'system of record' mean for an integration?", ["The system with the most users, which should win any conflict", "The oldest system, since it holds the longest history of records", "The system with the best reports, so that managers trust it", "The one system that owns a type of data, such as customers"], 3, "Each type of data needs one owner; others read or copy it."),
  E("An automated flow handles 10 hours of work a week, but people spend 3 hours a week checking its output. What weekly saving should payback use?", ["7 hours a week", "10 hours a week", "13 hours a week", "3 hours a week"], 0, "Net saving is the hours freed minus the review time."),
  E("Where does cash freed by collecting from customers faster belong in a business case?", ["Shown as a one-time cash release, apart from the yearly payback", "Added to the yearly benefits, since it arrives in the first year", "Left out entirely, because it is not a profit or a saving", "Counted as a cost, because the customers pay less in total"], 0, "Freed cash is real but one-time; mixing it with yearly benefits flatters the payback."),
  E("The leading system changes when the partner criterion gets slightly more weight. What should you do?", ["Pick whichever result the sponsor prefers and record it", "Test the weak spot, such as by calling more partner references", "Go back to the original weights, since they were agreed first", "Drop the partner criterion, because it makes the result unstable"], 1, "Sensitivity shows where the decision is fragile; check that point with new evidence."),
  E("Which check best confirms that customer balances were migrated correctly?", ["The number of customers loaded looks about right", "A user can open a few customer records without errors", "The receivables total matches the old system to the cent", "The partner confirms that the load finished overnight"], 2, "Reconciling the total proves every open invoice was carried over."),
  E("In a RACI table, what does 'A' mean?", ["Anyone on the team who is assigned part of the work", "The adviser who is asked for an opinion before deciding", "The administrator who sets up the user accounts", "The one person accountable for the result"], 3, "Responsible people do the work; one accountable person owns the outcome."),
 E("Which task should not be automated by an AI agent?", ["Drafting a product description", "Changing a supplier's bank details", "Suggesting bank statement matches", "Summarizing a customer's order history"], 1, "Bank-detail changes are a common fraud route: a person does them after a call-back."),
 ],
)

if __name__ == "__main__":
    from _diagrams import export_png
    _media = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "media", "courses")
    os.makedirs(_media, exist_ok=True)
    export_png(Q2C_NOW, os.path.join(_media, "erp-quote-to-cash-current.png"))
    export_png(Q2C_FUTURE, os.path.join(_media, "erp-quote-to-cash-future.png"))
    write(course, "erp-selection", __file__, lengths=True, shuffle_seed=2201)
