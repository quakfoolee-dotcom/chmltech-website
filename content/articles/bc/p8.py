"""Business Central series, Part 8: governance, cost and ROI for AI and automation in Business Central: roles, a one-page AI
policy, admin controls, Canadian legal context, a whole-stack cost and benefit model for Coastline Supply and Harbourline
Fabrication, KPIs, a risk register and a 12-month roadmap."""
from bcommon import (Fig, callout, plink, cite, slider, calc, kpi, svg_open, C, txt, rect, line)

SLUG = "business-central-ai-governance-cost-roi"
TITLE = "Business Central AI Governance, Cost and ROI: Running Copilot, Agents and Automation in an SME"
DESC = ("How an SME governs Copilot, agents, flows and MCP agents in Business Central: roles, policy, controls, costs, "
        "ROI and a 12-month roadmap.")
TAGS = ["Business Central", "AI governance", "Copilot Credits", "ROI", "AI policy", "automation ROI", "Canadian SMEs"]
READ = 22

f = Fig()

# Monthly figures at 50% capture (CAD), from the model below
LAYERS = [("Copilot features", 698, 500), ("Built-in agents", 37, 71), ("Power Automate flows", 248, 175), ("Your own MCP agent", 1130, 333)]


def fig_layers():
    W, H, x0, y0, bw = 760, 330, 230, 30, 470
    s = svg_open(W, H, "Net monthly value by layer at a 50% capture rate, Coastline Supply versus Harbourline Fabrication (illustrative planning figures)")
    mx = 1600
    for i, (name, c, h) in enumerate(LAYERS):
        y = y0 + i * 66
        s += txt(x0 - 12, y + 26, name, 12.5, C["navy"], anchor="end", weight="600")
        for j, (v, col, lab) in enumerate([(c, C["blue"], "Coastline"), (h, C["teal"], "Harbourline")]):
            w = max(2, v / mx * bw)
            s += rect(x0, y + j * 22, w, 18, col, 3)
            s += txt(x0 + w + 6, y + j * 22 + 14, f"{lab}: CAD {v:,}", 11.5, C["navy"])
    s += line(x0, y0 - 6, x0, y0 + 4 * 66 - 10, C["mute"], 1)
    s += txt(x0, H - 36, "Captured value (50% of time saved \u00d7 labour rate) minus running cost, per month.", 11.5, C["mute"])
    s += txt(x0, H - 18, "Illustrative planning figures for two fictional companies; not measurements.", 11.5, C["mute"])
    return s + "</svg>"


RACI = f.table(
    ["Decision or task", "Owner", "Controller (AI and automation lead)", "Partner", "IT or Microsoft 365 admin"],
    [["Which jobs to automate, in what order", "Approves", "Proposes", "Advises", "Informed"],
     ["Copilot and agent capabilities on or off", "Approves", "Decides day to day", "Configures", "Informed"],
     ["Permission sets, MCP configurations, app consent", "Informed", "Approves", "Configures", "Configures Entra consent"],
     ["Credit budget and billing", "Approves", "Monitors monthly", "Sets up billing", "Informed"],
     ["Flow and integration register", "Informed", "Owns", "Updates", "Updates"],
     ["Monthly review of KPIs and incidents", "Attends quarterly", "Runs", "Attends", "Attends"]],
    "Who decides what: a simple model for a 30\u201340 person company", num_cols=[])

POLICY = f.table(
    ["Section of the one-page policy", "What Coastline wrote"],
    [["Purpose", "Use AI and automation in Business Central to remove repetitive work, with people accountable for every outcome"],
     ["Approved tools", "Copilot in Business Central; Microsoft's agents; Power Automate on the company account; the reps' and estimators' agents; no personal AI tools connected to company data"],
     ["Data", "No customer or employee personal data pasted into tools outside Microsoft 365; Copilot data movement setting reviewed yearly"],
     ["Human review", "People review every agent draft before posting or sending; every quote and order a person releases"],
     ["Permissions", "Agents get only what the job needs, through named configurations; quarterly review"],
     ["Accuracy", "Weekly sampling for the first two months of any new agent; wrong answers logged and fixed"],
     ["Cost", "Monthly credit budget approved by the owner; alert at 80%"],
     ["Incidents", "Report errors to the controller; switch the agent or flow off first, investigate second"],
     ["Review", "Policy reviewed every six months and when Microsoft changes features or pricing"]],
    "A one-page AI and automation policy", num_cols=[])

CONTROLS = f.table(
    ["Control", "Where", "What it does"],
    [["Copilot and agent capabilities", "Business Central, Copilot &amp; agent capabilities page", "Turns each Copilot feature and agent on or off"],
     ["Data movement across geographies", "Same page", "Allows Copilot to process data outside your geography; for Canadian environments, off means Copilot and agent features are unavailable"],
     ["Permission sets", "Business Central", "The real boundary for people, agents and MCP clients"],
     ["MCP configurations", "Business Central, MCP Server Configurations", "Which API objects each agent may read or change"],
     ["App consent", "Microsoft Entra admin center", "An administrator must consent before a new AI client can use the Business Central API; set user consent to require admin approval"],
     ["Credit capacity and budgets", "Power Platform admin center; Microsoft Cost Management", "Allocates prepaid capacity; sets pay-as-you-go budgets"],
     ["Telemetry", "Azure Application Insights", "Agent Lifecycle, AI Consumption, MCP Server, web service and permission signals"]],
    "The controls an SME actually uses", num_cols=[],
    foot="Sources: capabilities " + cite("enable_ai") + "; data movement " + cite("data_move") + "; MCP " + cite("mcp_cfg", "mcp_over")
         + "; billing " + cite("billing") + "; telemetry " + cite("telemetry") + "; Entra apps " + cite("mcp_nonms") + ".")

MODEL_C = f.table(
    ["Layer (part of the series)", "Hours saved per month", "Running cost per month (CAD)", "Source of the estimate"],
    [["Copilot features (Part 3)", "31", "0 (included)", "Part 3 time estimator, Coastline preset"],
     ["Payables Agent (Part 4)", "65", "1,426 credits", "Part 4 calculator, Coastline preset"],
     ["Flows 2 and 4 (Part 5)", "21", "225 upkeep", "Part 5: PO approvals and Monday digest"],
     ["Reps' MCP agent (Part 6)", "63", "288 (one capacity pack)", "1,890 questions a month \u00d7 2 minutes saved (our assumption)"],
     ["Governance time", "\u2014", "270 (6 hours a month)", "Controller's monthly review and sampling"],
     ["Total", "180", "2,209", ""]],
    "Coastline Supply: the AI and automation layer, per month", num_cols=[1, 2],
    foot="Planning estimates for a fictional company, built from the earlier parts' calculators (hours rounded). Credits are priced as in Parts 4 and 6 "
         "(Payables at pay-as-you-go, the reps' agent on one pack) at CAD 1.44 per US$; buying packs as in the credit budget below would cut about CAD 240 a month. "
         "Hours are valued at a blended CAD 45; Part 5 used CAD 55 for office staff. The Sales Order Agent is not switched on in this model; it would add about "
         "36,000 credits (US$360) a month. Copilot Studio and Power BI user licences, ERP licences and integration work are excluded.")

MODEL_H = f.table(
    ["Layer (part of the series)", "Hours saved per month", "Running cost per month (CAD)", "Source of the estimate"],
    [["Copilot features (Part 3)", "20", "0 (included)", "Part 3 time estimator, Harbourline preset"],
     ["Payables Agent (Part 4)", "25", "554 credits", "350 invoices a month with the Part 4 calculator's other Coastline inputs"],
     ["Flow 5 (Part 5)", "10", "75 upkeep", "Part 5: material-received flow; the PO approval flow is not counted"],
     ["Estimators' MCP agent (Part 6)", "20", "167", "Part 6: ten minutes saved on 120 quotes"],
     ["Governance time", "\u2014", "200 (4 hours a month)", "Monthly review"],
     ["Total", "75", "996", ""]],
    "Harbourline Fabrication: the AI and automation layer, per month", num_cols=[1, 2],
    foot="Planning estimates for a fictional company (hours rounded), valued at a blended CAD 50; exclusions as above.")

BUDGET = f.table(
    ["Item", "Credits per month", "Pay-as-you-go (US$)", "Note"],
    [["Payables Agent: 900 invoices \u00d7 110 credits", "99,000", "990", "Part 4, middle of the January 2027 range"],
     ["Reps' agent: 1,890 questions \u00d7 12.2 credits", "23,058", "231", "Part 6 assumption"],
     ["Total", "122,058", "1,221", ""],
     ["Option: 4 packs (100,000) + 22,058 pay-as-you-go", "122,058", "1,021", "Saves about US$200 a month if usage is steady; packs are billed annually, about US$9,600 a year"],
     ["Total credit budget", "\u2014", "1,350", "About 10% above all pay-as-you-go; with 4 packs, set the pay-as-you-go budget at about US$300; alert at 80%"]],
    "Coastline's credit budget, worked through", num_cols=[1, 2],
    foot="Credit price US$0.01 pay-as-you-go and US$200 per 25,000-credit pack " + cite("cs_lic") + "; prepaid capacity is used first " + cite("billing") + ". US$1 = CAD 1.44, the December 2026 assumption used in Part 4.")

TRAIN = f.table(
    ["Who", "What changes for them", "Training", "Time"],
    [["AP clerk", "Reviews agent drafts instead of keying invoices", "Reviewing drafts, the exceptions playbook, when to stop the agent", "2 hours, then weekly check-ins for a month"],
     ["Sales reps", "Ask the agent instead of inside sales", "What the agent knows and does not, how to check big orders", "45 minutes"],
     ["Inside sales", "Fewer interruptions; handles exceptions", "Owning the question log; spotting wrong answers", "1 hour"],
     ["Buyers and owner", "Approve in Teams and Outlook", "The approval card, delegation, what Released means", "30 minutes"],
     ["Controller", "Owns the layer", "Admin pages, billing, telemetry dashboard, the register", "1 day with the partner"]],
    "The people side: who needs what training at Coastline", num_cols=[])

PARTNER = f.table(
    ["Ask your partner for", "Why"],
    [["A written configuration record: capabilities on, permission sets, MCP configurations, flows, integrations", "So the next partner, or your own staff, can take over"],
     ["Service accounts and app registrations in your tenant, owned by you", "So nothing depends on the partner's logins"],
     ["A test plan and results for each agent, flow and integration", "So you can rerun the tests after updates"],
     ["Response times for failures in production", "Flows and integrations fail at month-end, not at convenient times"],
     ["A quarterly review in the contract", "Microsoft changes features and prices several times a year"],
     ["Clear separation of their licences and margins from Microsoft's list prices", "So you can compare offers fairly"]],
    "What to put in the partner agreement", num_cols=[])

KPIS = f.table(
    ["KPI", "Measured how", "Target after 90 days"],
    [["Hours freed and where they went", "Team leads' monthly estimate, plus what the freed time was used for", "At least half of freed time has a named new use"],
     ["Agent drafts accepted without edits", "Agent task history, weekly sample", "Above 70% for Payables Agent drafts"],
     ["Wrong answers from your own agent", "Weekly sample of 20 conversations", "Fewer than 1 in 20"],
     ["Credits used vs budget", "Power Platform admin center, AI Consumption telemetry", "Within budget, no month above 110%"],
     ["Flow and integration failures", "Flows channel, integration logs", "None unresolved after two working days"],
     ["Permission exceptions", "Quarterly review of agent and MCP access", "Zero access beyond the job"]],
    "The monthly scorecard", num_cols=[],
    foot="Sources for the measurement points: " + cite("billing", "telemetry") + "; targets are our planning suggestions.")

RISKS = f.table(
    ["Risk", "Likelihood", "Impact", "Mitigation"],
    [["Freed time is not redeployed, so savings stay on paper", "High", "High", "Name the new use of freed time before go-live; track it monthly"],
     ["Credits run out and an agent stops mid-month", "Medium", "Medium", "Budget with headroom; Microsoft notifies users when quota is low; prepaid capacity used first"],
     ["Microsoft changes pricing or features", "High", "Medium", "Review the policy and model every six months; avoid long commitments on preview features"],
     ["An agent or flow posts a wrong transaction", "Low", "High", "Human review before posting; read-only own agents; switch off first, investigate second"],
     ["Data leaves the approved tools", "Medium", "High", "Policy, Entra app consent, training"],
     ["Key person leaves (flow owner, AI lead)", "Medium", "Medium", "Service accounts, co-owners, register, partner documentation"]],
    "Risk register for the AI and automation layer", num_cols=[],
    foot="Sources: quota behaviour " + cite("billing") + "; the rest is our assessment for the two fictional companies.")

ROAD = f.table(
    ["Months", "Coastline Supply", "Harbourline Fabrication"],
    [["1\u20132", "Policy, roles, controls; Copilot bank reconciliation and analysis assist (Part 3)", "Policy, roles, controls; Copilot bank reconciliation and analysis assist"],
     ["3\u20134", "Payables Agent trial, then live (Part 4); flows 1 and 2 (Part 5)", "Payables Agent trial for two steel suppliers; PO approval flow"],
     ["5\u20136", "Shopify Connector, Power BI (Part 7); Monday digest flow", "Power BI Manufacturing; material-received flow with custom API"],
     ["7\u20139", "Reps' MCP agent (Part 6); EDI retailer", "Estimators' agent, read only"],
     ["10\u201312", "Review: keep, change or stop each item; plan year two", "Review; decide on draft-quote access for the estimators' agent"]],
    "A 12-month roadmap that follows the series", num_cols=[])

SCRIPT = """
const presets={coast:{h:180,rate:45,cap:50,run:2209,setup:12000},harb:{h:75,rate:50,cap:50,run:996,setup:11500}};
function update(){const h=val('h'),r=val('rate'),cp=val('cap')/100,run=val('run'),su=val('setup');
 const ben=h*r*cp, net=ben-run, pay=net>0?su/net:Infinity, y1=12*net-su;
 put('o_ben',fmt.money0(ben),'');put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');
 put('o_pay',isFinite(pay)?pay.toFixed(1)+' months':'never',isFinite(pay)&&pay<=12?'good':'bad');
 put('o_y1',(y1>=0?'+':'')+fmt.money0(y1),y1>=0?'good':'bad');
 const be=run/(h*r); put('o_be',isFinite(be)?Math.min(100,be*100).toFixed(0)+'%':'\\u2014',be<=cp?'good':'bad');}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("h", "Hours saved per month across all layers", 0, 400, 5, 180)
          + slider("rate", "Blended loaded labour cost (CAD/h)", 25, 120, 1, 45)
          + slider("cap", "Capture rate: share of freed time turned into value (%)", 0, 100, 5, 50)
          + slider("run", "Running cost per month (CAD): credits, upkeep, governance", 0, 8000, 1, 2209)
          + slider("setup", "One-time setup (CAD): partner, builds, training", 0, 60000, 500, 12000))
    out = (kpi("o_ben", "Captured value per month (CAD)")
           + kpi("o_net", "Net per month (CAD)")
           + kpi("o_pay", "Payback on setup")
           + kpi("o_y1", "First-year net (CAD)")
           + kpi("o_be", "Capture rate needed to break even"))
    return calc("Whole-layer ROI check", "Totals from the tables above; change the capture rate to see what really decides the result.",
                [("coast", "Coastline Supply"), ("harb", "Harbourline Fabrication")], sl, out)


BODY = f"""
<p class="lead">The first seven parts of this series covered what Business Central can do with Copilot, built-in agents, Power Automate,
your own agents through MCP, and integrations. This last part is about running all of it: who decides, which controls to use, what
Canadian law expects, what the whole layer costs, and how to tell whether it is paying back. We close the series with full numbers
for our two fictional Vancouver companies, Coastline Supply (a 30-person distributor) and Harbourline Fabrication (a 40-person metal
fabricator), and the uncomfortable finding that the deciding number is not a Microsoft price at all.</p>

<h2 id="roles">Who decides: governance sized for an SME</h2>
<p>A 30-person company does not need an AI committee. It needs one person who owns the AI and automation layer day to day, an owner who
approves priorities and budget, and a partner who configures. In both of our companies that day-to-day owner is the controller: they
already own the processes the agents touch, the approval rules and the month-end, and they are the person who notices when a number is
wrong. The table sets out the split.</p>
{RACI}

<h2 id="policy">A one-page AI and automation policy</h2>
<p>Most SMEs either have no policy or have a long one nobody reads. One page works: what tools are approved, what data stays where, where
a person must review, how access is granted, how cost is controlled and what to do when something goes wrong. Coastline's is below; we would expect
it to take two meetings to agree and to need revising whenever Microsoft changes a feature.</p>
{POLICY}

<h2 id="controls">The controls that matter in Business Central</h2>
<p>An administrator switches each Copilot feature and agent on or off on the Copilot &amp; agent capabilities page {cite("enable_ai")}. For Canadian environments the data movement setting matters too: Copilot features process data through Azure
OpenAI in the United States, the setting is on by default, and turning it off means Copilot and agent features are not available to
your organization ({plink(3)}) {cite("data_move")}. Beyond those two, the controls are the ones the earlier parts relied on:
permission sets, MCP configurations ({plink(6)}), Entra app consent and credit budgets.</p>
{CONTROLS}
<p><b>Billing and budgets.</b> Agent capabilities are billed through prepaid Copilot Credit packs or pay-as-you-go; both can be used in a
Business Central environment and prepaid capacity is consumed first {cite("billing")}. Usage shows in the Power Platform admin center,
pay-as-you-go budgets are set in Microsoft Cost Management, and Business Central notifies users when quota is low or used up
{cite("billing")}. When credits run out, agents stop working until capacity is added {cite("billing")}, so set budgets
with headroom and give the controller the alert, not just IT.</p>
<p><b>Telemetry.</b> Business Central sends signals to Azure Application Insights for agent lifecycle events, AI consumption in Copilot
Credits, MCP server tool calls, web service requests, job queue runs and permission changes {cite("telemetry")}. Application Insights is
billed on data ingested and retained {cite("telemetry")}; for an SME the cost is small, and it is the only place all of this comes
together.</p>

<h2 id="budget">Setting the credit budget</h2>
<p>Copilot features are included, but agents and your own Copilot Studio agents use credits, so someone has to set a number. Start from
the volumes in the earlier parts, price them both ways, and add headroom. Coastline's sum is below. Because unused pack credits do not
roll over ({plink(4)}), buy packs only for the steady base and let pay-as-you-go absorb the peaks.</p>
{BUDGET}
<ol>
<li>Estimate monthly volume per agent from last quarter's documents (invoices, order emails, questions).</li>
<li>Multiply by the credits per task from Microsoft's current rates; from January 2027 Microsoft moves its Dynamics 365 agents to
ranges by task complexity ({plink(4)}) {cite("lic_news")}, so use the middle of the range and watch the first month.</li>
<li>Buy packs for about 80% of the steady base; set the pay-as-you-go budget in Cost Management for the rest plus headroom
{cite("billing")}.</li>
<li>Give the controller the low-quota notifications and a monthly AI Consumption report from telemetry {cite("telemetry")}.</li>
<li>Re-price at every quarterly review.</li>
</ol>

<h2 id="law">The Canadian legal context, briefly</h2>
<p>This is not legal advice; it is the context an owner should know when writing the policy. Canada has no federal AI statute. The
Artificial Intelligence and Data Act was part of Bill C-27 and died when Parliament was prorogued in January 2025 {cite("aida")}. The
federal AI strategy released in June 2026, AI for All, does not propose a replacement; AI-related obligations are expected to come through
targeted laws such as privacy reform {cite("ai_for_all", "ai_for_all_dla")}. That reform is Bill C-36, the Protecting Privacy and Consumer Data Act, tabled
on 15 June 2026 {cite("c36")}; in December 2026 it was at second reading in the House of Commons {cite("c36_status")}. Until it
passes, the current laws apply. For a Vancouver company, British Columbia's Personal Information Protection Act covers most personal
information it handles in the province, including employee information {cite("bc_pipa")}; Alberta has its own PIPA, and PIPEDA applies
in most other provinces and to information that crosses provincial or national borders. Quebec's Law 25 applies to personal
information of people in Quebec, including the assessment before information leaves Quebec discussed in {plink(3)} {cite("law25")}.
For a distributor or fabricator, the practical points are the same as for any software: know what personal information goes where,
limit access, and be ready to explain any decision about a person that a system makes on its own.</p>

<h2 id="cost">What the whole layer costs and saves</h2>
<p>Each earlier part had its own calculator. Put together, they give the monthly picture below. The figures are planning estimates for
two fictional companies, built from those calculators' presets, and they leave out ERP licences (Part 1), integration work (Part 7)
and Copilot Studio and Power BI user licences, which depend on your Microsoft agreement.</p>
{MODEL_C}
{MODEL_H}
<p>On these planning estimates, Coastline would free about 180 hours a month, roughly one full-time person, for about CAD 2,200 a month
in running costs, and Harbourline about 75 hours for about CAD 1,000. The earlier parts showed the full labour value and warned that it
counts only if the time is reused. Here we put a number on that warning: the <b>capture rate</b>, the share of freed time that actually
turns into value, through more sales calls, faster quotes, collections, or a hire not made. Capture rate is our planning term, not a
Microsoft metric. We use 50% as a cautious middle; test your own figure in the calculator.</p>
{f.figure(fig_layers(), "Net monthly value by layer at a 50% capture rate. Your own agents and Copilot features carry the result; the Payables Agent is close to break-even unless the AP time it frees is put to use.")}
<p>At a 50% capture rate the layers look very different from their individual calculators. Copilot features cost nothing extra, so any
captured time is profit. The reps' agent at Coastline is the largest contributor because it removes many small interruptions. The
Payables Agent, which looked strong in {plink(4)} at full labour value, is close to break-even here: it costs real credits every month,
and its value depends entirely on what the AP clerk does with the hours it frees. That is not a reason to avoid it. It is a reason to
decide, before go-live, what those hours are for.</p>
{calculator()}
<p>With Coastline's totals, one-time setup of about CAD 12,000 pays back in about six and a half months at a 50% capture rate, and the
first year nets about CAD 10,000. Harbourline's setup of about CAD 11,500 takes about thirteen months to pay back, and the first year is
slightly negative; the second year is not. The break-even capture rate is about 27% for both companies: below
that, the layer costs more than it returns. Every one of these figures moves with Microsoft's prices. If Payables Agent invoices land at 150 credits each in January 2027 instead
of 110, Coastline's credits rise by about CAD 520 a month, the break-even capture rate goes to about 34% and payback at 50% stretches to
about nine months. Rerun the model at each review.</p>

<h2 id="kpis">Measuring it: a monthly scorecard</h2>
{KPIS}
<p>The first KPI is the one most companies skip. "Hours saved" without "and used for" is how automation savings disappear. At Coastline,
the controller asks each team lead once a month where the freed time went, and writes one line per team. It takes ten minutes and keeps
the capture rate honest.</p>

<h2 id="review">Running the monthly review</h2>
<p>Thirty minutes, once a month, with the controller, the partner and whoever owns the busiest agent. A fixed agenda keeps it short:</p>
<ol>
<li>Scorecard: the six KPIs above, red items first.</li>
<li>Incidents: anything switched off, posted wrongly or escalated, and what changed as a result.</li>
<li>Cost: credits against budget, and the forecast for next month.</li>
<li>Requests: new jobs people have asked to automate, screened against the "which layer" rule from {plink(2)}.</li>
<li>Microsoft changes: new features, preview-to-GA moves, price changes since last month.</li>
<li>Decisions: one line each, with an owner and a date.</li>
</ol>
<p>Every quarter the owner joins, and the review also covers the capture rate and the roadmap. Twice a year, the policy.</p>

<h2 id="people">The people side</h2>
<p>Automation changes jobs, and people who were not told why tend to work around it. Tell each team what changes for them, what stays
the same and what the freed time is for, before go-live. At Coastline the AP clerk's role moved from keying invoices to reviewing drafts
and handling exceptions and vendor queries; agreeing that with them first is the main reason we expect their accepted-without-edit rate
to climb fastest. The training is short, but it is not optional.</p>
{TRAIN}

<h2 id="partner">Working with your partner</h2>
<p>Most SMEs rely on a Microsoft partner for configuration. Chmltech is not a Microsoft partner or reseller, which lets us say this
plainly: write down what you need from the partner before the work starts. The list below protects you whichever partner you choose.</p>
{PARTNER}

<h2 id="risks">Risk register</h2>
{RISKS}

<h2 id="roadmap">A 12-month roadmap</h2>
<p>The order follows the series, cheapest and safest first: included Copilot features, then built-in agents with human review, then flows,
then integrations, then your own agents. Each step builds the skills and data quality the next one needs.</p>
{ROAD}
{callout("Stop, change or keep", "<p>At the twelve-month review, every agent, flow and integration gets one of three verdicts: keep, change or stop. Stopping something that does not pay back is a success of governance, not a failure of the project.</p>", "info")}

<h2 id="series">The series in one page</h2>
<ul>
<li>{plink(1, "Part 1")}: decide whether Business Central fits, and what it costs over three years.</li>
<li>{plink(2, "Part 2")}: use the lowest automation layer that does the job reliably.</li>
<li>{plink(3, "Part 3")}: switch on the included Copilot features that remove the most repetitive work.</li>
<li>{plink(4, "Part 4")}: run built-in agents with people reviewing every draft, and budget their credits.</li>
<li>{plink(5, "Part 5")}: build a few well-owned flows for jobs that cross into Teams and Outlook.</li>
<li>{plink(6, "Part 6")}: connect your own agents through the MCP server, read-only first, under each user's permissions.</li>
<li>{plink(7, "Part 7")}: integrate one system at a time, with one system of record per data type.</li>
<li>Part 8: govern it with one owner, one page of policy, a monthly scorecard and an honest capture rate.</li>
</ul>

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Give the AI and automation layer one day-to-day owner, usually the controller, and one page of policy.</li>
<li>Use the controls Microsoft provides: capabilities, data movement, permissions, MCP configurations, app consent, budgets, telemetry.</li>
<li>Canada has no federal AI statute; privacy law (BC and Alberta PIPA, PIPEDA, Quebec's Law 25) is what applies today.</li>
<li>On our planning estimates, Coastline would free about 180 hours a month and Harbourline about 75, for about CAD 2,200 and CAD 1,000 a month to run.</li>
<li>The capture rate, not Microsoft's price list, decides the ROI. Decide what freed time is for before go-live.</li>
<li>Review every agent, flow and integration yearly: keep, change or stop.</li>
</ul>
"""
