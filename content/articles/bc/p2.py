"""Business Central series, Part 2 (Draft V3): the automation stack, layer by layer, with a configured example per layer,
failure modes, a governance matrix and an interactive layer chooser (assets/js/bc2.js)."""
from bcommon import (Fig, callout, plink, cite, svg_open, txt, rect, line, C, defs, box, path)

SLUG = "business-central-automation-stack-explained"
TITLE = "The Business Central Automation Stack: Which Layer to Use for Which Job"
DESC = ("Job queue, workflows, Power Automate, Copilot, agents and MCP in Business Central: configured examples, costs, "
        "failure modes and a layer chooser.")
TAGS = ["Business Central", "automation", "Power Automate", "approval workflows", "job queue", "Copilot", "AI agents", "MCP server"]
READ = 20

f = Fig()

LAYERS = [  # top to bottom on the figure
    ("6", "Your own AI agents", "Copilot Studio or other AI clients through the connector or the MCP server",
     "Studio licence, credits, build time", "#d7efe9", C["teal"]),
    ("5", "Built-in agents", "Sales Order, Payables and Expense agents prepare documents for a person to approve",
     "Copilot Credits per task", "#e2f2ee", C["teal"]),
    ("4", "Copilot features", "Chat, analysis assist, bank reconciliation, summaries, sales line suggestions",
     "Included today", "#eaf1fa", C["blue"]),
    ("3", "Power Automate flows", "Event and button flows across Business Central, Outlook, Teams, SharePoint",
     "Covered in app context", "#eef3fb", C["blue"]),
    ("2", "Workflows and approvals", "Approval chains and notifications from built-in templates",
     "Included", "#f3f5f8", C["grey"]),
    ("1", "Business Central core", "Posting rules, job queue, recurring journals, reminders, reports",
     "Included", "#f7f8fa", C["grey"]),
]


def fig_stack():
    u = "p2s"
    W, H = 760, 430
    s = svg_open(W, H, "Six automation layers in Business Central, from core to your own AI agents") + defs(u)
    x0, w, top, h, gap = 70, 640, 14, 58, 10
    for i, (n, name, what, cost, fill, stroke) in enumerate(LAYERS):
        y = top + i * (h + gap)
        s += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>'
        s += f'<circle cx="{x0+28}" cy="{y+h/2}" r="15" fill="#ffffff" stroke="{stroke}" stroke-width="1.5"/>'
        s += txt(x0 + 28, y + h / 2 + 5, n, 14, stroke, "middle", "700")
        s += txt(x0 + 56, y + 24, name, 14, C["navy"], "start", "700")
        s += txt(x0 + 56, y + 43, what, 11.5, C["mute"])
        s += txt(x0 + w - 14, y + 24, cost, 11.5, C["ink"], "end", "600")
    ytop, ybot = top + 6, top + 6 * (h + gap) - gap - 6
    s += path([(34, ybot), (34, ytop)], u, C["navy"], 2)
    s += f'<text transform="translate(22 {(ytop+ybot)/2:.0f}) rotate(-90)" font-size="12" fill="{C["navy"]}" text-anchor="middle" font-weight="700">More judgement, more cost, more oversight</text>'
    return s + "</svg>"


def fig_workflow():
    """Anatomy of an approval workflow: When event -> On condition -> Then responses, for vendor bank account changes."""
    u = "p2w"
    s = svg_open(760, 300, "Approval workflow for a change to a vendor's bank account: event, condition and responses") + defs(u)
    s += txt(20, 24, "WHEN EVENT", 12, C["mute"], "start", "700") + txt(290, 24, "ON CONDITION", 12, C["mute"], "start", "700") \
        + txt(530, 24, "THEN RESPONSE", 12, C["mute"], "start", "700")
    s += box(20, 40, 220, 70, "A vendor record|is changed", "#eef3fb", C["blue"], 13, "600")
    s += box(290, 40, 190, 70, "Field: bank field on|the vendor; Changed", "#fff7e6", C["amber"], 12.5, "600")
    resp = ["Revert field, hold new value", "Create an approval request",
            "Send the request and notify", "Approved (last): new value applied|Rejected: discard new values"]
    for i, r in enumerate(resp):
        s += box(530, 40 + i * 62, 210, 50, r, "#ffffff", C["navy"], 11.5)
    s += path([(240, 75), (290, 75)], u) + path([(480, 75), (530, 65)], u)
    for i in range(3):
        y = 40 + i * 62 + 50
        s += path([(635, y), (635, y + 12)], u)
    s += txt(20, 150, "Notifications go out through the job queue,", 12, C["mute"]) \
        + txt(20, 168, "and email must be set up for sender and receiver.", 12, C["mute"])
    s += txt(20, 205, "Approver Type: Approver; limit type: Direct Approver.", 12, C["mute"])
    return s + "</svg>"


def fig_flow():
    """An instant Power Automate flow started from the Automate menu on a sales order."""
    u = "p2f"
    s = svg_open(760, 210, "Instant Power Automate flow: from a sales order to a Teams message for the warehouse") + defs(u)
    steps = [("Trigger", "For a selected|record (V3)", "#eef3fb", C["blue"]),
             ("Action", "Get record (V3):|the sales order", "#ffffff", C["navy"]),
             ("Action", "Post message in|Teams channel", "#ffffff", C["navy"]),
             ("Result", "Warehouse sees order,|ship date, address", "#e6f4f1", C["teal"])]
    for i, (k, t, fl, st) in enumerate(steps):
        x = 20 + i * 185
        s += txt(x + 75, 40, k.upper(), 11.5, C["mute"], "middle", "700")
        s += box(x, 52, 150, 70, t, fl, st, 12.5, "600")
        if i < 3:
            s += path([(x + 150, 87), (x + 185, 87)], u)
    s += txt(20, 160, "A user picks Automate on the sales order, chooses the flow, and Power Automate does the rest.", 12, C["mute"])
    s += txt(20, 180, "The connector is a Premium connector: licensing depends on staying in the app's context.", 12, C["mute"])
    return s + "</svg>"


JOBS = f.table(
    ["Job", "Lowest layer that does it well", "Why"],
    [["Approve any change to a vendor's bank account", "2 Workflows and approvals", "Fixed rule; must never be skipped"],
     ["Email the controller when a purchase order is over CAD 5,000", "2 Workflows and approvals", "Threshold rule with an audit trail"],
     ["Run the nightly cost adjustment and post inventory cost to the G/L", "1 Core (job queue)", "Scheduled system task, no judgement"],
     ["Tell the warehouse in Teams that a rush order is ready", "3 Power Automate", "Event in one app, action in another"],
     ["Alert the controller in Teams when a new vendor is created", "3 Power Automate", "Cross-app notification, rules only"],
     ["Match 400 bank lines at month-end", "1 Core (Match Automatically), then 4 Copilot assist for the leftovers", "Rules match the easy lines; AI proposes the rest for a person to check"],
     ["\u201cWhich customers bought less this quarter than last?\u201d", "4 Copilot analysis assist (check the totals)", "Ad hoc question on live data"],
     ["Turn PDF vendor invoices into draft purchase invoices", "5 Built-in agents", "Unstructured input, many steps, human approval"],
     ["Turn customer order emails into quotes and orders", "5 Built-in agents", "Reading free text and checking stock"],
     ["Let field reps ask, in plain language, for stock and order status from Teams", "6 Your own AI agents", "Only if the Business Central app for Teams (read-only lookups) is not enough"]],
    "Ten common SME jobs and the layer that should own each", num_cols=[])

JQ = f.table(
    ["Job queue entry", "Schedule", "Why", "Watch for"],
    [["Adjust Cost – Item Entries", "Nightly, after the last shipment is posted", "Keeps item costs and margins current", "Same job queue category; never at the same time as posting jobs"],
     ["Post Inventory Cost to G/L", "Nightly, after cost adjustment", "Keeps inventory value in the ledger in step with the item ledger", "Errors from missing posting setup"],
     ["Workflow notifications", "Every few minutes", "Approval requests and reminders are sent through the job queue", "Stopped queue = nobody gets approvals"],
     ["Agent and integration tasks your apps add", "As the app recommends", "Background processing for add-ons", "Status Error on the Job Queue Entries page"]],
    "Job queue entries a typical distributor or manufacturer should have", num_cols=[],
    foot="Sources: inventory cost scheduling " + cite("jq_cost", "track_cost") + "; workflow notifications " + cite("wf_notif") + ".")

FAIL = f.table(
    ["Layer", "Typical failure", "How you notice", "Owner"],
    [["1 Core", "A job queue entry stops after an error", "Margins look odd; status Error on the Job Queue Entries page", "Controller or admin"],
     ["2 Workflows", "Approver left the company; requests pile up", "Orders stuck in Pending Approval", "Controller"],
     ["3 Power Automate", "Flow owner's account disabled, or a connection expires", "Flow run history shows failures; Teams messages stop", "Flow owner and IT"],
     ["4 Copilot", "Plausible but wrong answer on numbers", "Spot checks against a standard report", "Each user"],
     ["5 Agents", "Exception rate rises after a vendor changes invoice layout", "More tasks under Needs Attention; credits per task rise", "Agent supervisor"],
     ["6 Own agents", "Write access broader than intended", "Unexpected records changed by an integration user", "IT and the business owner"]],
    "How each layer fails, and how you would notice", num_cols=[],
    foot="Chmltech's recommendations; agent review is covered in Part 4.")

GOV = f.table(
    ["Layer", "Who builds", "Who approves going live", "How it is tested", "How it is monitored"],
    [["1 Core", "Partner or admin", "Controller", "Sandbox run on copied data", "Weekly look at job queue status"],
     ["2 Workflows", "Admin", "Controller and owner", "Walk one document through each path", "Monthly list of open approvals"],
     ["3 Power Automate", "Power user or partner", "IT and the process owner", "Test with sample records in a sandbox", "Flow run history; named owner per flow"],
     ["4 Copilot", "Admin switches features on", "Owner (data movement decision)", "Two-week pilot with named users", "Users report wrong answers"],
     ["5 Agents", "Admin with partner", "Owner and controller", "Pilot on a sandbox or test company with a small volume, then production", "Weekly exception and credit report"],
     ["6 Own agents", "Partner or developer", "Owner, IT and privacy lead", "Read-only first; write access per API only after testing", "Audit of changes made by agent users"]],
    "A simple governance matrix for SME automation", num_cols=[],
    foot="Chmltech's recommendation for a company without an IT department.")

COAST = f.table(
    ["Coastline pain point", "Layer", "Part"],
    [["Owner approves POs by replying \u201cok\u201d to emails", "2 Approval workflow with a CAD 5,000 threshold, later moved to a Teams approval flow (3)", plink(5, "Part 5")],
     ["Anyone can change vendor bank details", "Permission sets on the Vendor Bank Account card, plus a vendor bank approval app (Layer 2 with an AppSource app)", "This part"],
     ["Margins wrong because cost adjustment is run by hand", "1 Job queue for cost adjustment and posting", "This part"],
     ["Warehouse learns about rush orders by phone", "3 Instant flow from the sales order to Teams", "This part"],
     ["Controller does not hear about new vendors", "3 Automated flow to Teams", plink(5, "Part 5")],
     ["900 vendor PDFs a month keyed by hand", "5 Payables Agent", plink(4, "Part 4")],
     ["Order emails retyped by two inside sales reps", "5 Sales Order Agent", plink(4, "Part 4")],
     ["Bank reconciliation takes two days", "1 Match Automatically, then 4 Copilot bank reconciliation assist", plink(3, "Part 3")],
     ["Shopify orders exported to CSV every morning", "Connector app (outside the six layers)", plink(7, "Part 7")],
     ["Reps phone the office to check stock", "Business Central app for Teams first; 6 Copilot Studio agent later if needed", plink(6, "Part 6")]],
    "How the distributor maps its pain points to layers", num_cols=[])

HARB = f.table(
    ["Harbourline pain point", "Layer", "Part"],
    [["Item costs drift because cost adjustment is run by hand", "1 Job queue for cost adjustment and posting", "This part"],
     ["Engineering changes a BOM without telling purchasing", "3 Power Automate: an instant flow on the Production BOM page that posts its link to the purchasing channel, run as part of certifying the BOM", plink(5, "Part 5")],
     ["Planner asks \u201cwhat's due this week?\u201d every morning", "4 Copilot analysis assist on released production orders", plink(3, "Part 3")],
     ["Steel supplier invoices keyed by hand", "5 Payables Agent with PO matching", plink(4, "Part 4")],
     ["Shop-floor supervisors want job status on a tablet", "Business Central app for Teams or a simple Power App; agent later", plink(6, "Part 6")]],
    "How the manufacturer maps its pain points to layers", num_cols=[])

COST_T = f.table(
    ["Layer", "Coastline's automations", "Setup effort", "Running cost"],
    [["1 Core", "Two cost jobs, workflow notifications", "Hours", "None beyond licences"],
     ["2 Workflows", "PO approval, vendor bank-detail approval", "One to two days", "None beyond licences"],
     ["3 Power Automate", "Rush-order and new-vendor alerts in Teams", "One day per flow", "Usually none in app context; check licences"],
     ["4 Copilot", "Bank reconciliation assist, analysis assist", "Hours to activate; weeks to adopt", "Included today; Microsoft may add limits later"],
     ["5 Agents", "Payables and Sales Order agents", "Weeks, mostly data clean-up", "Copilot Credits per task (Part 4)"],
     ["6 Own agents", "Stock look-up for reps, if the Teams app is not enough", "Days to weeks", "Copilot Studio licence and credits"]],
    "What each layer costs at the distributor: setup effort and running cost", num_cols=[],
    foot="Setup effort: Chmltech planning estimates. Running cost: see the sources cited in each layer's section.")

CHOOSER = """
<section class="calc lc" aria-label="Which layer should own this job?"><p class="calc-t">Which layer should own this job?</p>
<p class="calc-i">Answer five questions about one task. The answer follows the rule of this article: the lowest layer that does the job reliably.</p>
<div class="lc-q">
<fieldset><legend>1. Is it a person asking a question about your data?</legend><label><input type="radio" name="q1" value="y"> Yes</label><label><input type="radio" name="q1" value="n" checked> No</label></fieldset>
<fieldset><legend>2. Does it need to read emails, PDFs or images?</legend><label><input type="radio" name="q2" value="y"> Yes</label><label><input type="radio" name="q2" value="n" checked> No</label></fieldset>
<fieldset><legend>3. Is it someone approving or rejecting a change?</legend><label><input type="radio" name="q3" value="y"> Yes</label><label><input type="radio" name="q3" value="n" checked> No</label></fieldset>
<fieldset><legend>4. Should it run on a timetable inside Business Central?</legend><label><input type="radio" name="q4" value="y"> Yes</label><label><input type="radio" name="q4" value="n" checked> No</label></fieldset>
<fieldset><legend>5. Does it involve another app (Outlook, Teams, SharePoint, Excel)?</legend><label><input type="radio" name="q5" value="y"> Yes</label><label><input type="radio" name="q5" value="n" checked> No</label></fieldset>
</div>
<div class="lc-out" aria-live="polite"><p class="lc-layer" id="lc_layer">–</p><p class="lc-why" id="lc_why"></p></div>
</section>
<style>.ec .lc .lc-q{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin:10px 0}.ec .lc fieldset{border:1px solid #dfe5ee;border-radius:8px;padding:8px 12px;margin:0}
.ec .lc legend{font-size:14px;font-weight:600;padding:0 4px}.ec .lc label{margin-right:16px;font-size:14px}.ec .lc-out{background:#eef6f4;border-radius:10px;padding:12px 16px;margin-top:6px}
.ec .lc-layer{font-size:20px;font-weight:700;color:#0e7f78;margin:0 0 4px}.ec .lc-why{margin:0;font-size:15px}@media(max-width:700px){.ec .lc .lc-q{grid-template-columns:1fr}}</style>
"""

SCRIPT = """
const OUT={
 q1:['Layer 4: Copilot features','Use analysis assist on the list, or ask Microsoft Copilot. Check totals against a standard report the first few times.'],
 q2:['Layer 5 or 6: an agent','If it is vendor invoices, customer order emails or expense receipts, use the built-in agent (Layer 5). Anything else that must read documents needs a custom agent: the agent designer (Layer 5, in preview) or your own agent (Layer 6), with a person approving the result.'],
 q3x:['Layer 2: a built-in approval workflow','Built-in workflows already email approvers, so Outlook is covered. If approvers must act from Teams or the Power Automate approvals centre, use a Power Automate approval flow (Layer 3) instead; Business Central lists it alongside its own workflows.'],
 q3:['Layer 2: a built-in approval workflow','Copy a Microsoft template (names start with MS-), set the approver on the Approval User Setup page, and make sure the job queue and email are running.'],
 q4:['Layer 1: a job queue entry','Schedule it as a job queue entry and avoid running it at the same time as posting jobs.'],
 q4x:['Layer 3: a scheduled Power Automate flow','A job queue entry cannot reach Teams or SharePoint. Use a scheduled flow with the Business Central connector, kept in the app\\u2019s context for licensing.'],
 q5:['Layer 3: a Power Automate flow','Use the Business Central connector: an automated flow for events, or an instant flow from the Automate menu. Keep it in the app\\u2019s context for licensing.'],
 none:['Start with standard features','Check whether a standard report, a recurring journal or a saved analysis view already does it before you automate.']};
function ans(q){const e=document.querySelector('input[name='+q+']:checked');return e&&e.value==='y';}
function upd(){let k='none';if(ans('q1')&&!ans('q2'))k='q1';else if(ans('q2'))k='q2';else if(ans('q3'))k=ans('q5')?'q3x':'q3';else if(ans('q4'))k=ans('q5')?'q4x':'q4';else if(ans('q5'))k='q5';
 document.getElementById('lc_layer').textContent=OUT[k][0];document.getElementById('lc_why').textContent=OUT[k][1];}
document.querySelectorAll('.lc input').forEach(i=>i.addEventListener('change',upd));upd();
"""

BODY = f"""
<p class="lead">"Automate it with AI" is the wrong first instinct for most Business Central work. The system already holds four
layers of automation that cost little or nothing beyond your Business Central licences, as long as flows stay within the
licensing rules, and AI agents earn their place only on the jobs those layers cannot do. This part maps the six layers, shows
one configured example for each, explains how each one fails, and ends with a simple chooser you can use on your own tasks.</p>

<h2 id="stack">Six layers, one rule</h2>
{f.figure(fig_stack(), "The automation stack in Business Central online. Lower layers follow fixed rules and are covered by the licence in most cases; higher layers handle judgement and unstructured input but cost credits and need more oversight.")}
<p>The rule: <b>use the lowest layer that does the job reliably</b>. Rules that must always run the same way (an approval
threshold, a nightly job) belong low in the stack, where they are cheap, predictable and easy to audit. Work that needs reading
and judgement (a PDF invoice in a new layout, a customer email that says "same as last time but double the blue ones") is where
Copilot and agents pay off.</p>
<p>The rule matters more than it sounds. Every layer up the stack adds a cost (credits, licences or build time), a new way to
fail and a new thing someone has to watch. An approval threshold built as an agent would work most of the time; built as a
workflow it works every time and leaves an audit trail your accountant can read.</p>

<h2 id="core">Layer 1: the core and the job queue</h2>
<p>The bottom layer is Business Central doing its own work in the background. The job queue runs scheduled tasks so people do
not have to. Two entries matter to every company that holds stock: the cost adjustment batch job and Post Inventory Cost to G/L.
Microsoft provides an assisted setup guide, Schedule Cost Adjustment and Posting, to create these entries, and warns not to
schedule cost adjustment, inventory cost posting and posting of sales or purchase transactions at the same time, to avoid
locking {cite("jq_cost")}. The Post Inventory Cost to G/L job queue entry posts adjusted costs to the general ledger on a
schedule {cite("track_cost")}. The assisted setup creates both entries. If you set them up by hand, Microsoft's guide uses report
795 for cost adjustment and codeunit 2846 for posting inventory cost to the G/L, and both entries should share one job queue
category {cite("jq_cost")}.</p>
{JQ}
<p>In Harbourline's first months on Business Central, nobody ran cost adjustment for weeks, so finished-goods costs lagged behind real steel prices.
Two nightly job queue entries fixed it, at no cost.</p>

<h2 id="wf">Layer 2: built-in workflows and approvals</h2>
<p>Business Central's own workflow engine connects tasks done by different people, and can include system steps such as
automatic posting before or after a person's step {cite("wf")}. A workflow has three parts: the event that triggers it, optional
conditions, and the responses {cite("wf_create")}. Microsoft ships ready-made templates, whose names start with "MS-", that you
copy and adjust {cite("wf", "wf_create")}. When the trigger is a change to one field, an event condition names the field and whether
it increased, decreased or changed {cite("wf_create")}.</p>
{f.figure(fig_workflow(), "Anatomy of a standard approval workflow for a field on the vendor card, such as the preferred bank account. The new value is held until the approver accepts it; approval apps for the Vendor Bank Account card follow the same pattern.")}
<p>Typical uses are approving new customers, vendors or items, and approving changes to sensitive fields such as a vendor's bank
account or a customer's credit limit {cite("wf_use")}. For a field change, the workflow can keep the old value and hold the new
one until the last approval is given {cite("wf_use")}, which is exactly what you want for bank details.</p>
<p>Workflow notifications go out through the job queue, and email notifications also need email set up for both sender and
receiver {cite("wf_notif")}. If "nobody got the approval request", check those two things first.</p>
<p><b>A gap to know about.</b> A vendor's account number, transit and institution numbers, IBAN and SWIFT code are stored on
a separate Vendor Bank Account card, not on the vendor card. We found no standard Business Central workflow template for that card.
Microsoft's built-in approval for bank-account changes belongs to a different product, Dynamics 365 Finance {cite("fo_vba")}, and
several AppSource publishers sell Business Central apps that add exactly this approval, for example one listed at about US$266 a
year per company {cite("vba_app")}. So the bank-detail control has three parts: permissions, an approval app, and a call-back
rule.</p>
<h3 id="wf-steps">Step by step: the bank-detail control</h3>
<ol>
<li><b>Lock the card.</b> Give edit rights on vendor bank accounts only to the controller and the owner, through a permission
set; everyone else gets read access. This costs nothing and works on day one.</li>
<li><b>Add an approval app.</b> Shortlist two vendor bank approval apps on AppSource {cite("vba_app")} and ask your partner to
install one in a sandbox first. Look for: approval on new accounts and on changes to the account fields, a status that blocks an
unapproved account from payment journals and payment files, and a change log.</li>
<li><b>Set up the workflow the app provides.</b> Business Central apps add their approvals to the standard Workflows page, so the
pattern is the same as any approval: copy the template, since templates are read-only {cite("wf_create")}; then set Approver Type
to Approver and Approver Limit Type to Direct Approver in the Create an approval request response, and on the Approval User Setup
page make the controller the approver for the AP clerk and the owner the approver for the controller {cite("wf_notif")}. Make sure
the person who edits workflows and approval users is not also the only approver.</li>
<li><b>Turn on notifications.</b> Check that the job queue entry for workflow notifications is running and that email is set up for
sender and receiver {cite("wf_notif")}, then enable the workflow.</li>
<li><b>Prove it before go-live.</b> As the clerk, try to edit an account number; approve one change and reject another; try to pay
an unapproved account. Your partner runs this test in the sandbox as part of the app's installation.</li>
<li><b>Cover the vendor card too.</b> For fields that do sit on the vendor card, such as Preferred Bank Account Code or payment
terms, the standard field-change approval works: event A vendor record is changed, the field and the operator Changed on the
Event Conditions page, responses that hold the new value and create and send the request, and a rejected step that discards the
new values {cite("wf_create", "wf_use")}.</li>
</ol>
{callout("Fraud control first", "<p>If you set up only one workflow this year, make it approval of changes to vendor bank details. A fake \u201cwe have a new bank account\u201d email is a well-known way to redirect supplier payments, and the whole control costs a permission set and an app of a few hundred dollars a year. Pair it with a rule that the approver phones the vendor on a number already on file, never one from the email.</p>", "warn")}

<h2 id="pa">Layer 3: Power Automate</h2>
<p>Power Automate, Power Apps, Copilot Studio and Azure Logic Apps all reach Business Central through one Microsoft connector
built on its APIs {cite("pp_int")}. Flows come in four shapes: automated, instant, scheduled and approval {cite("pa_flow_types")}. Scheduled flows run on a timetable,
the Power Automate answer when a timed job must reach Teams or SharePoint. The other three matter most here:</p>
<ul>
<li><b>Automated flows</b> start when something happens in Business Central, such as a record being created; the connector's
triggers include When a record is created (V3) {cite("pa_auto")}, and a trigger for business events,
When a business event occurs (V3), still marked preview in the connector reference {cite("pa_over2", "connector")}.</li>
<li><b>Instant flows</b> start from a button. A flow built on the For a selected record (V3) trigger appears in the Automate menu
on Business Central pages, so it runs in the context of the record on screen {cite("connector")}.</li>
<li><b>Approval flows</b> are an alternative to built-in workflows, and an approval workflow template made in Power Automate is
added to Business Central's list of workflows {cite("pa_flow_types", "pa_over2")}.</li>
</ul>
{f.figure(fig_flow(), "An instant flow at Coastline. Inside sales picks Automate on a rush sales order; the flow reads the order and posts a message to the warehouse channel in Teams.")}
<h3 id="pa-steps">Step by step: the rush-order flow</h3>
<ol>
<li>In Power Automate, create an instant flow and choose the Business Central trigger For a selected record (V3); set the
environment, the company and the sales order page and table it should appear on {cite("connector")}.</li>
<li>Add Get record (V3), with API category v2.0, table salesOrders and Row id set to the trigger's System Id, so the flow has the
customer, ship date and address {cite("connector")}.</li>
<li>Add the Teams action Post message in a chat or channel, to the warehouse channel, with the order number, ship date and the
trigger's Web Client URL back to the order.</li>
<li>Save and test it on a sandbox order. The flow then appears in the Automate menu on the sales order page {cite("connector")}.</li>
<li>Name an owner for the flow and check its run history weekly; flows stop quietly when a connection expires.</li>
</ol>
<p><b>Licensing.</b> To use Power Automate with Business Central you need a valid Power Automate account {cite("pa_auto")}, and the
Business Central connector is classed as a Premium connector {cite("connector")}. An automated flow that belongs to a Dynamics 365
app context can run under the flow owner's Dynamics 365 licence, and a Business Central licence counts, as long as the flow runs
within the context of the Dynamics 365 application {cite("pa_lic")}. Microsoft's own page on automating workflows also mentions a
Power Automate premium licence {cite("pa_auto")}, so confirm your case with your partner. Flows that
mostly serve other systems, or that use premium connectors outside that context, may need Power Automate licences; check before
you build widely. {plink(5, "Part 5")} walks through five flows step by step.</p>

<h2 id="copilot">Layer 4: Copilot features</h2>
<p>Copilot features are assistants you start yourself: chat to find records, analysis assist to pivot a list, bank
reconciliation to propose matches, summaries of a customer or order {cite("ai_in_bc")}. Microsoft includes Copilot in Essentials
and Premium at no extra cost today, though it notes that fair-use limits or pricing could come later {cite("copilot_over", "ms_lic")}.
They help a person work faster; they do not run on their own. An administrator switches each one on in the Copilot & agent capabilities page (Copilot & AI capabilities in
older versions) {cite("copilot_over")}. {plink(3)} walks through ten real use cases at a distributor and a manufacturer.</p>

<h2 id="agents">Layer 5: built-in agents</h2>
<p>Agents are different in kind: they pick up work from a mailbox or a queue, take several steps and hand a draft to a person.
The Sales Order, Payables and Expense agents need a Business Central licence, and the work they do is paid in Copilot Credits,
bought separately {cite("ms_price", "lic_news")}. Microsoft is also opening the same agent runtime to custom agents through an agent designer. As of
December 2026 it is in public preview for prototyping, and custom agents use the same runtime and Copilot Credits
{cite("agent_design")}; general availability is planned for April 2027 {cite("rm_designer")}. {plink(4)} covers setup, review, exceptions, security and cost.</p>

<h2 id="mcp">Layer 6: your own AI agents</h2>
<p>At the top, your own agents reach Business Central from outside. Microsoft documents two routes from Copilot Studio: the
Power Platform connector and the Business Central MCP server, used alone or together {cite("cs_agent")}. The MCP server lets
MCP-compliant AI clients, including Copilot Studio, GitHub Copilot, Claude and ChatGPT, work with Business Central data
{cite("mcp_over")}.</p>
<p>Setting it up is an admin task. Someone with at least the MCP - Admin permission set opens the Model Context Protocol (MCP)
Server Configurations page, creates a configuration and adds the API pages that agents may use {cite("mcp_cfg")}. It gives
read-only access by default. Creating, changing or deleting records has to be switched on in a configuration and then allowed
for each API, and every call runs with the signed-in user's own permissions {cite("mcp_cfg", "mcp_over")}. Once a configuration
exists, agent makers can pick it in Copilot Studio {cite("mcp_cfg")}.</p>
<h3 id="mcp-steps">Step by step: a read-only stock look-up for reps</h3>
<ol>
<li>Give the administrator the MCP - Admin permission set {cite("mcp_cfg")}.</li>
<li>On the Model Context Protocol (MCP) Server Configurations page, choose New, name it for its purpose, such as "Reps: stock
and order status", and leave Active and Unblock Edit Tools off while you work {cite("mcp_cfg")}.</li>
<li>Activate the API Tools feature. Add only the items and sales orders API pages, with read access only. If you turn on Dynamic
Tool Mode, leave Discover Read-Only Objects off, or agents can read every API the user can {cite("mcp_cfg")}.</li>
<li>Turn on Active {cite("mcp_cfg")}. In Copilot Studio, add the Business Central MCP server as a tool and select this
configuration by name; if the field is left blank, the default configuration applies, which can read all eligible APIs
{cite("cs_agent", "mcp_cfg")}. Publish to Teams for the sales team only.</li>
<li>Because every call runs with the signed-in rep's permissions {cite("mcp_over")}, check the reps' own Business Central
permissions before launch: the agent can never see more than they can.</li>
</ol>
<p>Agents built in Copilot Studio need a Copilot Studio user licence with credits {cite("cs_agent")}. Microsoft says MCP tool calls
in Business Central move to usage-based billing in early 2027, at a fixed 0.1 Copilot Credits per call {cite("lic_news")}: small per
call, but it adds up with busy agents. Check first
whether the Business Central app for Teams covers the need: Microsoft 365 users get read-only Business Central data there at no
extra cost {cite("ms_lic")}. Part 6 shows how to set this up safely.</p>

<h2 id="jobs">Which layer for which job</h2>
{JOBS}
<p>Five of these ten jobs need no AI, and bank matching needs only a little on top of rules. In our view most of the useful
automation in a typical SME sits in layers 1 to 3, and those are the layers to finish before paying for agents. Agents then work
on cleaner data and clearer rules, which is exactly what keeps their exception rate (and your review time) down.</p>

<h3 id="chooser">Try it on your own task</h3>
{CHOOSER}

<h2 id="cost">What each layer costs Coastline</h2>
{COST_T}
<p>The table makes the rule concrete. The first three layers add hours of setup but almost nothing per month; the top two add a
monthly bill that grows with volume. That is why the order of work runs from the bottom up.</p>

<h2 id="fail">How each layer fails</h2>
{FAIL}
<p>The pattern is the same at every layer: automation fails quietly. A job queue entry in Error, an expired connection or a
departed approver does not ring an alarm. Give every automation a named owner and a place to look, and look there on a schedule.</p>

<h2 id="gov">Who builds, approves and watches</h2>
{GOV}

<h2 id="examples">The two examples</h2>
<h3 id="coastline">Coastline Supply (distributor)</h3>
{COAST}
<p>Coastline ends up with two job queue cost entries, two approval workflows, two flows, two Copilot features, two agents and
one connector app, and starts reps on the
Business Central app for Teams before considering a custom agent. The order matters: approvals and the bank-detail control go
in during implementation; Copilot bank reconciliation in the first month; the two agents once purchase orders and item data are
clean; the Teams agent last.</p>
<h3 id="harbourline">Harbourline Fabrication (manufacturer)</h3>
{HARB}
<p>Harbourline's list is shorter on AI and longer on plumbing. Its biggest wins are two job queue entries and one button-started flow that tells
purchasing when engineering changes a bill of material. A button only helps if pressing it is part of the routine, so Harbourline
makes it a step in certifying a BOM. Copilot helps the planner ask questions of production orders, but the
plan itself still comes from MRP, which is not an AI feature.</p>

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Business Central has six automation layers; the bottom four are covered by the licence in most cases, with flows kept in the app's context and Copilot included today, though Microsoft may add limits or pricing later.</li>
<li>Use the lowest layer that does the job reliably: rules low, judgement high.</li>
<li>Schedule cost adjustment and inventory cost posting in the job queue, and keep the queue healthy; approval notifications depend on it.</li>
<li>Build the vendor bank-detail approval first.</li>
<li>Give every flow and agent a named owner, a test routine and a place to check for failures.</li>
<li>Agents and external AI cost credits and need oversight, so give them only the work that needs reading and judgement.</li>
</ul>
<p>Next, {plink(3)} goes inside Copilot with ten real use cases at the distributor and the manufacturer.</p>
"""
