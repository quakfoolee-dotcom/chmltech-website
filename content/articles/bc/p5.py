"""Business Central series, Part 5: Power Automate, five flows every SME should build (ground rules, triggers, five flows step by
step for Coastline Supply and Harbourline Fabrication, error handling, ownership, limits, flow register, payback calculator,
PO approval swim lanes)."""
from bcommon import (Fig, callout, plink, cite, slider, calc, kpi, swimlane, svg_open, C, txt, rect, line, box, defs, path)

SLUG = "power-automate-business-central-five-flows"
TITLE = "Power Automate and Business Central: Five Flows Every SME Should Build, Step by Step"
DESC = ("Five Power Automate flows for Business Central, built step by step for a distributor and a manufacturer, with error "
        "handling, ownership and payback.")
TAGS = ["Business Central", "Power Automate", "approval workflow", "Microsoft Teams", "business events", "workflow automation", "SME automation"]
READ = 22

f = Fig()
SWIM = {}   # name -> svg (exported as PNG by bc_articles.py)


def po_before():
    return swimlane("p5a", "Purchase order approval before Part 2: the buyer chases the owner by email",
                    ["Buyer", "Owner", "Business|Central"],
                    {"b1": (0, 0, "Creates PO|over|CAD 5,000", ""), "b2": (0, 1, "Emails PDF,|asks for OK", ""),
                     "o1": (1, 2, "Sees email|days later", ""), "o2": (1, 3, "Replies|\u201cok\u201d", "human"),
                     "b3": (0, 4, "Finds reply,|releases PO", ""), "bc": (2, 5, "PO sent;|no approval|record", "sys")},
                    [("b1", "b2", ""), ("b2", "o1", ""), ("o1", "o2", ""), ("o2", "b3", ""), ("b3", "bc", "")], cols=6,
                    ai_label="Power Automate")


def po_after():
    return swimlane("p5b", "Purchase order approval after: a Power Automate approval flow sends the request to Teams and Outlook",
                    ["Buyer", "Power|Automate", "Owner", "Business|Central"],
                    {"b1": (0, 0, "Creates PO,|Send Approval|Request", ""), "p1": (1, 1, "Flow starts;|reads PO total|and vendor", "ai"),
                     "o1": (2, 2, "Approves in|Teams or|Outlook", "human"), "p2": (1, 3, "Writes the|outcome back|to the PO", "ai"),
                     "bc": (3, 4, "PO status|changes to|Released", "sys"), "b3": (0, 5, "Sends the|released PO", "")},
                    [("b1", "p1", ""), ("p1", "o1", ""), ("o1", "p2", ""), ("p2", "bc", ""), ("bc", "b3", "")], cols=6,
                    ai_label="Power Automate")


for _n, _fn in [("po-approval-before", po_before), ("po-approval-after", po_after)]:
    SWIM[_n] = _fn()


def fig_anatomy():
    """A robust flow: trigger, Try scope, Catch scope that runs only when Try fails."""
    u = "p5f"
    s = svg_open(760, 300, "Anatomy of a robust flow: trigger, a Try scope with the work, and a Catch scope that logs the error and alerts the owner") + defs(u)
    s += box(10, 40, 150, 64, "Trigger|record created, event,|schedule or button", "#eef3fb", C["blue"], 11.5, "600")
    s += rect(190, 18, 330, 112, "#f4fbf9", 8, f'stroke="{C["teal"]}" stroke-width="1.4"')
    s += txt(202, 38, "Try scope", 12.5, C["teal"], weight="700")
    s += box(202, 50, 94, 64, "Get record|(V3)", "#ffffff", C["navy"], 11.5)
    s += box(308, 50, 94, 64, "Condition|amount, status|or customer", "#fff7e6", C["amber"], 11)
    s += box(414, 50, 94, 64, "Action|Teams, approval,|email, update", "#e6f4f1", C["teal"], 11)
    s += path([(160, 72), (190, 72)], u)
    s += path([(296, 82), (308, 82)], u) + path([(402, 82), (414, 82)], u)
    s += rect(190, 170, 330, 100, "#fdf3f1", 8, f'stroke="{C["red"]}" stroke-width="1.4"')
    s += txt(202, 190, "Catch scope: runs after Try has failed or timed out", 12, C["red"], weight="700")
    s += box(202, 200, 146, 56, "Filter result() for|the failed action", "#ffffff", C["navy"], 11)
    s += box(360, 200, 148, 56, "Log to a list; post|alert to flow owners", "#ffffff", C["navy"], 11)
    s += path([(355, 130), (355, 170)], u, C["red"], 1.4, "5 4")
    s += txt(362, 155, "Configure run after: has failed, has timed out", 11, C["mute"], italic=True)
    s += box(560, 40, 190, 64, "Retry policy on each|Business Central action:|exponential", "#ffffff", C["mute"], 11, dash="4 3")
    s += box(560, 200, 190, 56, "Terminate: Failed,|with a plain message", "#ffffff", C["mute"], 11, dash="4 3")
    s += path([(508, 228), (560, 228)], u)
    s += txt(10, 292, "Pattern from Microsoft's Power Automate error-handling guidance; names are the designer's own.", 11, C["mute"])
    return s + "</svg>"


BEFORE = f.table(
    ["Ground rule", "What to do", "Why"],
    [["One connection identity", "Build business flows under a dedicated, licensed service account (or move them to one), not a person's own login", "A flow runs on its owner's connections; an orphaned flow can fail when the owner leaves"],
     ["Solution-aware flows", "Create flows inside a solution in the production Power Platform environment", "Only solution-aware flows can change owner in place; others must first be added to a solution, or be copied"],
     ["At least two owners", "Add the controller or IT lead as co-owner of every flow", "Co-owners see run history and can fix a broken connection"],
     ["Name the environment and company", "Pick the Business Central environment and company in every trigger and action", "Picking the wrong one, or leaving an optional company empty on business event and instant triggers, can run the flow against the wrong company or a sandbox"],
     ["Keep it in the app's context", "Build flows that start from or act on Business Central", "Business Central licences cover Power Automate use with Business Central data"],
     ["Error handling from day one", "Try and Catch scopes, retry policy, a failure alert", "A silent failure is worse than no flow"]],
    "Six ground rules before the first flow", num_cols=[],
    foot="Sources: ownership " + cite("pa_access", "pa_owner", "pa_orphan") + "; connector settings " + cite("connector") + "; licence "
         + cite("pa_flow_types", "pa_lic") + "; error handling " + cite("pa_errors") + ".")

TRIG = f.table(
    ["Trigger (Business Central connector)", "Fires when", "Good for", "Watch out for"],
    [["When a record is created (V3)", "A record is inserted in a chosen API table", "New vendor or customer alerts", "Fires once per record; read the full record with Get record (V3); a bulk import of over 1,000 records in 30 seconds does not trigger it"],
     ["When a record is modified (V3) / changed (V3) / deleted (V3)", "Modified: a record is updated. Changed: created, modified or deleted. Deleted: a record is deleted", "Status changes, master data watch", "Can fire many times while someone edits; add a condition"],
     ["When a business event occurs (V3)", "A catalog event, such as Sales invoice posted or Purchase receipt posted", "Reacting to posted transactions", "Preview; give the account the Ext. Events \u2013 Subscr permission set; fires only after the transaction commits"],
     ["When a purchase document approval is requested (V3), and the other approval triggers", "Someone chooses Send Approval Request", "Approvals in Teams and Outlook", "An alternative to the built-in workflow for that document"],
     ["For a selected record (V3)", "A user runs it from the Automate menu", "Instant flows on one record", "Leave environment and company empty only if the flow is meant for all; if you set a company, set the environment too"],
     ["Recurrence (Power Automate)", "On a schedule you set", "Digests and reports", "Set the time zone; Find records (V3) returns 1,000 rows unless you page"]],
    "Which trigger to start from", num_cols=[],
    foot="Sources: connector reference " + cite("connector") + "; bulk changes " + cite("flow_trouble") + "; business events " + cite("be_overview") + "; Automate menu " + cite("pa_flow_types") + ".")

FIVE = f.table(
    ["#", "Flow", "Type and trigger", "Built at", "Replaces"],
    [["1", "New vendor or customer alert", "Automated: When a record is created (V3)", "Coastline", "Controller finding new vendors at month-end"],
     ["2", "Purchase order approval in Teams and Outlook", "Approval: When a purchase document approval is requested (V3)", "Both", "Approval by reply-all email"],
     ["3", "Credit limit exceeded alert", "Automated: business event Sales credit limit exceeded", "Coastline", "Finding out at month-end which customers went over their limit"],
     ["4", "Monday overdue receivables digest", "Scheduled: Recurrence, then Find records (V3)", "Both", "A spreadsheet built by hand every Monday"],
     ["5", "Material received for a job", "Automated: business event Purchase receipt posted", "Harbourline", "Planners walking to receiving to ask what came in"]],
    "The five flows in this part", num_cols=[0])

LIMITS = f.table(
    ["Limit", "Value", "What it means for an SME"],
    [["Business Central connector calls", "300 per connection per 60 seconds", "Plenty for alerts; a bulk update loop needs batching or a delay"],
     ["Record size through the connector", "Under 8 MB", "Microsoft's own APIs fit; a partner API with large fields might not"],
     ["Find records (V3) default page", "1,000 records (Top Count)", "Turn on pagination or filter before you list"],
     ["OData filters in Find one record (V3)", "Case sensitive", "Filter on numbers and codes, not typed names"],
     ["Power Platform requests per user per 24 hours", "6,000 with Microsoft 365 or Team Member licences; 40,000 with Power Automate Premium or a full Dynamics 365 licence such as Business Central Essentials or Premium", "A few hundred runs a day of short flows is far inside this"],
     ["Requests in any five minutes", "100,000, whatever the licence", "Only a runaway loop gets near it"]],
    "Limits worth knowing before you build", num_cols=[],
    foot="Sources: connector " + cite("connector") + "; Power Platform request limits, updated November 2026 " + cite("pp_limits")
         + ". Until Microsoft's transition period ends (phased from April 2027), limits apply per flow rather than per user; check your licence with your partner.")

REG = f.table(
    ["Flow", "Owner (service account) and co-owner", "Connections", "Failure alert goes to", "Review"],
    [["COA-01 New vendor alert", "svc-automation; controller", "Business Central, Teams", "Flows channel", "Quarterly"],
     ["COA-02 PO approval over CAD 5,000", "svc-automation; controller", "Business Central, Approvals, Teams", "Flows channel and buyer", "Quarterly, and when approvers change"],
     ["COA-03 Credit limit alert", "svc-automation; controller", "Business Central, Teams", "Flows channel", "Quarterly"],
     ["COA-04 Monday overdue digest", "svc-automation; controller", "Business Central, Teams, Outlook", "Flows channel", "Monthly: is anyone reading it?"],
     ["HFL-02 PO approval", "svc-automation; owner's assistant", "Business Central, Approvals, Teams", "Flows channel and buyer", "Quarterly, and when approvers change"],
     ["HFL-04 Monday overdue digest", "svc-automation; office manager", "Business Central, Teams", "Flows channel", "Monthly"],
     ["HFL-05 Material received", "svc-automation; production manager", "Business Central, Teams, custom API", "Flows channel", "Quarterly, and after each Business Central update"]],
    "A one-page flow register (Coastline prefix COA, Harbourline HFL)", num_cols=[])

FAIL = f.table(
    ["What goes wrong", "How it shows", "Fix"],
    [["Owner's password changed or account disabled", "Flows fail with a connection error; owners get an email", "Run flows under a service account; update the connection"],
     ["Someone edits the trigger table's fields", "Flow runs but posts blanks", "Read fields with Get record (V3) after the trigger; test after each Business Central update"],
     ["Flow fires on every field change", "Ten Teams messages for one change", "Use When a record is created (V3), or add a condition on the field that matters"],
     ["Wrong company or a sandbox", "Alerts about records nobody recognizes", "Set environment and company explicitly; include them in the message"],
     ["Approval goes to someone who left", "Request sits unanswered", "Name two approvers with First to respond; review approvers quarterly and when anyone leaves"],
     ["Business event never arrives", "Posting succeeded but no alert", "Check the account's Ext. Events \u2013 Subscr permission set; remember the trigger is preview and fires only on commit"],
     ],
    "Failure modes we plan for", num_cols=[],
    foot="Sources: " + cite("pa_orphan", "connector", "be_overview", "pa_flow_types", "pa_errors") + "; the rest is Chmltech's planning experience of common flow mistakes, not Microsoft guidance.")

ROLL = f.table(
    ["Weeks", "Coastline Supply", "Harbourline Fabrication"],
    [["1\u20132", "Service account, solution, Flows Teams channel, register; flow 1", "Service account, solution, Flows channel, register"],
     ["3\u20134", "Flow 2 PO approval in a sandbox, then live; disable the built-in PO workflow", "Flow 2 PO approval for the owner, who is on the shop floor"],
     ["5\u20136", "Flow 4 Monday digest", "Flow 5 material received, pilot with one planner"],
     ["7\u20138", "Flow 3 credit limit alert (preview trigger: pilot, then decide)", "Flow 4 Monday digest for the owner"],
     ["9\u201312", "Review run history and failures; prune what nobody uses", "Same; extend flow 5 to the purchasing buyer if planners use it"]],
    "A twelve-week rollout", num_cols=[])

SCRIPT = """
const presets={po:{ev:60,min:15,rate:55,bh:12,br:150,up:1},ar:{ev:4,min:90,rate:55,bh:6,br:150,up:0.5},mat:{ev:120,min:5,rate:50,bh:8,br:150,up:0.5}};
function update(){const e=val('ev'),m=val('min'),r=val('rate'),bh=val('bh'),br=val('br'),up=val('up');
 const save=e*m/60*r, upk=up*br, net=save-upk, build=bh*br, pay=net>0?build/net:Infinity, y1=12*net-build;
 put('o_save',fmt.money0(save),'');put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');
 put('o_pay',isFinite(pay)?pay.toFixed(1)+' months':'never',isFinite(pay)&&pay<=12?'good':'bad');
 put('o_y1',(y1>=0?'+':'')+fmt.money0(y1),y1>=0?'good':'bad');}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("ev", "Times the task happens per month", 1, 500, 1, 60)
          + slider("min", "Minutes saved each time", 1, 180, 1, 15)
          + slider("rate", "Loaded cost of the people saving time (CAD/h)", 25, 120, 1, 55)
          + slider("bh", "Hours to build and test the flow", 2, 60, 1, 12)
          + slider("br", "Builder's rate (CAD/h)", 60, 220, 5, 150)
          + slider("up", "Upkeep hours per month", 0, 5, 0.5, 1))
    out = (kpi("o_save", "Time saved per month (CAD)", "events × minutes × rate")
           + kpi("o_net", "Net per month after upkeep (CAD)")
           + kpi("o_pay", "Payback on the build")
           + kpi("o_y1", "First-year net (CAD)", "12 × net − build cost"))
    return calc("Flow payback check", "Screen one flow at a time. Time saved is only money if the time is used elsewhere.",
                [("po", "Coastline: PO approvals"), ("ar", "Coastline: Monday digest"), ("mat", "Harbourline: material received")], sl, out)


BODY = f"""
<p class="lead">{plink(2)} put Power Automate in the middle of the automation stack: the layer for jobs that cross from Business
Central into Teams, Outlook, SharePoint or another app. This part builds five flows end to end, the ones we would start with at almost
any small distributor or manufacturer. We follow the same two fictional Vancouver companies: Coastline Supply, a 30-person
distributor on Business Central Essentials, and Harbourline Fabrication, a 40-person metal fabricator on Premium. For each flow you get
the trigger, the steps, what to check and what goes wrong, plus the ground rules that keep flows running after the person who built
them moves on.</p>

<h2 id="why">What Power Automate is for, and what it is not for</h2>
<p>A flow is a short chain of steps that starts on a trigger: a record is created, a document is posted, a schedule comes round, or
a person presses a button. Microsoft describes automated, scheduled and instant flows, with approval flows as a special kind of automated flow {cite("pa_flow_types")}. With a
Business Central licence you can use Power Automate with your Business Central data {cite("pa_flow_types")}, and flows that run in
the context of the Dynamics 365 application are covered by that licence {cite("pa_lic")}. Administrators can restrict access to
Power Automate, so if the Automate menu is missing, ask your admin first {cite("pa_flow_types")}.</p>
<p>The rule from {plink(2)} still applies: use the lowest layer that does the job reliably. Power Automate earns its place when the
job needs another app, a person who works mostly in Teams or Outlook, or a schedule that ends in a message.</p>
{FIVE}

<h2 id="ground">Before the first flow: six ground rules</h2>
<p>Most flow failures we see in small companies are not logic errors. They are ownership problems: a flow built under one
person's login stops when that person leaves or changes a password. Microsoft calls these orphaned flows: they can fail when their
connections belong to the person who left {cite("pa_orphan")}. Flows can be owned by a user account or by a service principal
{cite("pa_access")}, and only solution-aware flows can have their owner changed in place; other flows must first be added to a
solution, or be copied with export and import, Save as or Send a copy {cite("pa_owner")}. So the first hour goes on setup, not on the first flow.</p>
{BEFORE}
<p>Every Business Central trigger and action asks for an environment, a company and, for record operations, an API category and
table {cite("connector")}. Use the standard API category (v2.0) unless your partner has published a custom API. The business event
trigger is the exception: its company field is optional, and leaving it empty subscribes to events from all companies
{cite("connector")}. For a single-company SME that is harmless; with a test company alongside production, set it.</p>
{TRIG}

<h2 id="pattern">The pattern every flow should follow</h2>
{f.figure(fig_anatomy(), "Anatomy of a robust flow. The work sits in a Try scope; a Catch scope runs only when Try fails or times out, finds the failed step and alerts the owners.")}
<p>Microsoft's own guidance for error handling is simple. Each action has run-after settings for four outcomes: is successful, has
failed, is skipped and has timed out. Put the main actions in a Try scope and the error handling in a Catch scope set to run when
Try fails {cite("pa_errors")}. Inside Catch, filter the output of the result() function to find the failed action's error, log it
and tell someone; use Terminate with a Failed status and a plain message for critical errors; and prefer an exponential retry
policy on actions that call other services {cite("pa_errors")}. The flow service also emails owners about common failures such as
broken connections {cite("pa_errors")}, but those emails go to the owners' mailboxes, and a service account's
mailbox is one nobody reads. We post failures to a Flows channel in Teams that the
controller and the builder both watch.</p>

<h2 id="flow1">Flow 1: new vendor or customer alert</h2>
<p><b>The problem.</b> At Coastline, anyone with the right permissions can create a vendor. {plink(2)} locked down vendor bank
details; this flow closes the other half of the gap by telling the controller the moment a new vendor appears, so a fake vendor is
questioned on day one, not at month-end. The same flow, pointed at customers, tells the credit manager to set a credit limit before
the first order ships.</p>
<h3 id="flow1-steps">Build it</h3>
<ol>
<li>In Power Automate, inside your solution, create an automated cloud flow with the Business Central trigger When a record is
created (V3). Set the environment, the company, API category v2.0 and the table vendors {cite("connector")}.</li>
<li>Add Get record (V3) for the same table, with the row ID from the trigger, so the flow has the vendor's number, name, city and
contact details {cite("connector")}. The standard API does not say who created the record, so the message asks.</li>
<li>Add Get url (V3) with page 26 (Vendor Card), or page 21 (Customer Card) for the customer variant, and the row ID, to build a
link that opens the card in Business Central {cite("connector", "pa_auto")}. To confirm a page number, open the card and use Help &gt;
About this page.</li>
<li>Add the Teams action that posts a message or card to the Finance channel: vendor number, name, city, the time the flow ran,
the link, and the question "Who set this vendor up, and for which purchase?" Keep it short; the card is a prompt to look, not a
report.</li>
<li>Wrap steps 2 to 4 in a Try scope and add the Catch scope from the pattern above.</li>
<li>Test in a sandbox environment first: create a vendor, check the card, then change the environment to production. Note that a
bulk import of more than 1,000 records within 30 seconds does not trigger the flow {cite("flow_trouble")}. A fast data migration will neither flood the channel nor
be announced, but a slower import posts one message per record, so turn the flow off during migrations.</li>
</ol>
<p><b>What the controller checks.</b> Does the vendor match a purchase request or a contract? Is the address real? Has anyone asked
for a bank account yet? The answer is usually yes, which is the point: the check takes a minute while the context is fresh.</p>
<p><b>Variant for customers.</b> Coastline runs a copy on the customers table that posts to the credit manager with the customer's
credit limit and payment terms (read the terms code from the paymentTerms table, since the customer record holds only its ID), so a blank limit is visible the day the customer is created.</p>
<p><b>Variant for Harbourline: BOM changes.</b> {plink(2)} gave Harbourline a button-started flow for engineering changes. It is the
same pattern as an instant flow: the trigger For a selected record (V3) on the Production BOM page, which puts the flow on the
Automate menu {cite("connector", "pa_flow_types")}. When engineering certifies a BOM, they run it from that menu, and it posts the BOM
number, description and link to the Purchasing channel.</p>

<h2 id="flow2">Flow 2: purchase order approval in Teams and Outlook</h2>
<p><b>The problem.</b> Coastline's owner approved purchase orders over CAD 5,000 by replying to emails, which left no record in
Business Central and stalled whenever the owner travelled. Harbourline's owner spends most of the day on the shop floor and approves from
a phone. {plink(2)} set up Coastline's threshold as a built-in approval workflow; both owners preferred to approve in Teams and
Outlook, so both companies moved purchase order approval to a Power Automate approval flow and kept the same threshold.</p>
{f.figure(SWIM["po-approval-before"], "Purchase order approval before Part 2, as it still is at many SMEs: the buyer emails the PDF and waits for a reply; Business Central keeps no approval record. <a href=\"../assets/media/bc/part5-po-approval-before.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
{f.figure(SWIM["po-approval-after"], "Purchase order approval after: Send Approval Request starts the flow, the owner approves in Teams or Outlook, and the PO changes to Released in Business Central; the approver's name and comment are kept in full in the Power Automate approvals history. <a href=\"../assets/media/bc/part5-po-approval-after.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
<p>Power Automate approval flows and Business Central's own workflows are separate systems, but any approval flow you create in
Power Automate is added to the list of workflows in Business Central {cite("po_walk", "pa_flow_types")}. On card and document
pages, the Automate menu has a Create approval flow action {cite("pa_flow_types")}, and Microsoft publishes templates such as
Request approval for Dynamics 365 Business Central purchase order {cite("pa_train_doc")}. With the approval type Approve/Reject
\u2013 First to respond, an approval or rejection by any approver completes the request {cite("pa_approvals")}.</p>
<h3 id="flow2-steps">Build it</h3>
<ol>
<li>If a built-in purchase order approval workflow is enabled, disable it first, so one system owns purchase order approvals.</li>
<li>Open a purchase order and choose Automate &gt; Create approval flow, or search the Power Automate templates for Business Central
and pick the purchase order template {cite("pa_flow_types", "pa_train_appr")}.</li>
<li>Confirm the connections (use the service account), then set the environment and company. The trigger is When a purchase
document approval is requested (V3) {cite("connector")}.</li>
<li>In the trigger, set Header first condition to the order's amount field and Header first condition is to &gt;=5000, so the
flow runs only for orders that need a decision {cite("connector", "pa_train_appr")}. The amount is in the order's currency: if you
buy in US dollars, add a condition on the currency code or set a threshold per currency. Tell buyers to release smaller orders directly, and test what Business Central does if a buyer
sends a small order for approval anyway.</li>
<li>In the approval step, set the approvers. Use Approve/Reject \u2013 First to respond if two people can approve
{cite("pa_approvals")}. Put the vendor, the total, the expected receipt date and the three largest lines in the details (add Find
records (V3) on the workflow purchase document lines for this document, sorted by amount, Top Count 3), and the
Business Central link in the item link, so the approver can decide without opening anything else.</li>
<li>Keep the template's approved and rejected branches, which record the outcome back in Business Central, and add a Teams message
to the buyer in each.</li>
<li>Test both outcomes and a cancellation in a sandbox. Then send a real request with the owner beside you, once.</li>
</ol>
<p><b>What changes for people.</b> The buyer still chooses Send Approval Request on the purchase order, as before; the request now
arrives as a Power Automate approval, which approvers can answer in Teams, in Outlook {cite("pa_approvals")} or in the Power Automate mobile app
{cite("pa_mobile")}. When the request is approved, the order's status in Business Central moves from Pending Approval to Released
{cite("wf_use")}; test this with the template's approved branch in your sandbox. Business Central also records each request a flow
sends and its status in a Flow entries list {cite("manage_flows")}, but the approver's name, time and comment are kept in full only
in the Power Automate approvals history, because the answer comes back through the flow's service-account connection. An auditor or a new controller will look for that, so add a step
to each branch that writes the approver, date and comment to a SharePoint list, or export the history monthly.</p>
{callout("One approval system per document type", "<p>Do not run the built-in purchase order approval workflow and a Power Automate approval flow on the same document type. Pick one. If your approvers live in Business Central, the built-in workflow from Part&nbsp;2 is simpler and needs no extra connections; if they live in Teams and Outlook, use the flow.</p>", "warn")}

<h2 id="flow3">Flow 3: credit limit exceeded alert</h2>
<p><b>The problem.</b> Coastline has a few large trade customers who order in bursts. Business Central can warn the person entering
an order when a customer is over its credit limit or has an overdue balance (the Credit Warnings setting) {cite("credit_warn")}, but
the warning stays on that person's screen. The catalog of business events has an event for the moment a posted sales invoice or a
changed credit limit takes a customer over its limit: Sales credit limit exceeded {cite("be_overview")}. It does not stop an order,
and at a distributor the invoice is usually posted at shipment, so keep the order-entry warning on. The flow's job is to make sure
the controller knows the same day, not at month-end.</p>
<h3 id="flow3-steps">Build it</h3>
<ol>
<li>Microsoft's business events documentation says subscribers need the Ext. Events \u2013 Subscr permission set and read access to
the business event definitions in each subscribed company {cite("be_overview")}. Give both to the service account.</li>
<li>Create an automated flow with the trigger When a business event occurs (V3) and the event Sales credit limit exceeded, one of the
Accounts Receivable events in Microsoft's catalog {cite("connector", "be_overview")}. Set the company explicitly.</li>
<li>Post a test invoice in a sandbox and look at the trigger's output to see which IDs the event carries, before you add the next
step.</li>
<li>Read the customer with Get record (V3) from the customers table, which gives the credit limit, the balance due and the
salesperson code. If you want the ageing, add Find records (V3) on agedAccountsReceivables and keep the row for that customer
{cite("api_aged")}.</li>
<li>Post to the controller in Teams: customer, credit limit, balance due, the oldest overdue amount and a link to the customer
card. To mention the salesperson too, keep a small table mapping salesperson codes to Microsoft 365 email addresses.</li>
<li>Add the Catch scope, and a weekly check in the register that the flow has run at least once in the period.</li>
</ol>
<p><b>A caution.</b> Because the trigger is preview {cite("connector")} and fires only after the posting is committed, never on a
rolled-back posting {cite("be_overview")}, we pilot it with the weekly digest (flow 4) already live as a backstop.</p>

<h2 id="flow4">Flow 4: Monday overdue receivables digest</h2>
<p><b>The problem.</b> Every Monday, someone at Coastline exported the aged receivables, sorted it, deleted the current balances and
emailed the list to sales. It took about an hour and a half, and on busy weeks it did not happen. Harbourline's owner wanted the
same list, shorter, on a phone.</p>
<h3 id="flow4-steps">Build it</h3>
<ol>
<li>Create a scheduled flow with a Recurrence trigger: weekly, Monday, 7:00, time zone Pacific Time.</li>
<li>Add Find records (V3) on the agedAccountsReceivables table, API category v2.0 {cite("connector", "api_aged")}. The resource
returns per customer the balance due, the current amount and three aged periods with their labels {cite("api_aged")}.</li>
<li>Filter the array to customers with an amount in the older periods, sort by the oldest period, and keep the top 20. Find records
(V3) returns 1,000 records by default unless you page {cite("connector")}; a 30-person distributor is well inside that, but turn on
pagination anyway so the flow does not quietly truncate as the business grows.</li>
<li>Build an HTML table (customer, balance due, oldest period amount, and the salesperson looked up from the customer's
salesperson code) and post it to the Sales channel; email the same
table to the controller.</li>
<li>Add a last line with the run date and the as-of date the API returned, so nobody acts on a stale list.</li>
</ol>
<p>The digest makes the list arrive every week; chasing customers is still a person's job ({plink(3)}).</p>

<h2 id="flow5">Flow 5: material received for a job (Harbourline)</h2>
<p><b>The problem.</b> Harbourline buys steel plate, tube and fasteners against specific jobs. When a delivery is received, the
planner needs to know so the production order can be released and the job scheduled. Today planners walk to receiving to ask.</p>
<p>The business event Purchase receipt posted is raised when goods on a purchase order are received {cite("be_overview")}, which
is exactly the moment the planner cares about.</p>
<h3 id="flow5-steps">Build it</h3>
<ol>
<li>Create an automated flow with When a business event occurs (V3) and the event Purchase receipt posted, one of the Accounts
Payable events in Microsoft's catalog {cite("connector", "be_overview")}. Post a test receipt and look at the trigger's output first.</li>
<li>If the event output carries the receipt's ID, read the receipt with Get record (V3) on purchaseReceipts and its lines with
Find records (V3) on purchaseReceiptLines, filtered to documentId equal to that ID {cite("api_rcpt")}; if it carries the receipt
number, find the receipt by number first. Read the receipt, not the order: order lines only hold the total received so far, while receipt lines show what
arrived this time.</li>
<li>Link each line to its job. Harbourline buys against production orders and links each purchase line to a production order (which field holds the link depends on your setup, so ask the partner), but the standard API v2.0 does not expose that link on purchase or receipt lines, so Harbourline's partner published a small
custom API page that adds it. Budget a few hours of partner time for that before you build this flow.</li>
<li>Post a Teams message to the Planning channel, one message per receipt: vendor, PO, items and quantities received, and the
production orders they belong to, with a link to the purchase order.</li>
<li>Optionally, mention the planner who owns the job, so the message reaches the right person's activity feed.</li>
<li>Pilot with one planner for two weeks, then decide whether purchasing also wants the message.</li>
</ol>
<p><b>Why not an agent?</b> Nothing here needs judgment. The receipt is posted by a person; the flow only tells the next person.
That is a job for the cheapest reliable layer, not for an agent billed per task ({plink(4)}).</p>

<h2 id="limits">Limits, failure modes and keeping flows alive</h2>
{LIMITS}
<p>None of these limits trouble the five flows above; a flow that loops through thousands of records usually belongs in an
integration (Part&nbsp;7).</p>
{FAIL}
<p>Keep a one-page register for every flow that matters. It answers the three questions people ask when something stops: who owns
it, what it connects to, and who gets told when it fails.</p>
{REG}

<h2 id="payback">Is a flow worth building?</h2>
<p>Most of these flows take a day or two to build and test properly, including the error handling. The calculator below screens one
flow at a time. With Coastline's purchase order approvals (about 60 a month over the threshold, about 15 minutes of chasing saved
each), a 12-hour build at CAD 150 an hour pays back in under three months. The Monday digest saves less per month but costs less
to build, and pays back in about three and a half months. Harbourline's material-received flow pays back in about three. The
numbers are planning estimates for fictional companies, not measurements.</p>
{calculator()}

<h2 id="rollout">Rollout: twelve weeks, one flow at a time</h2>
{ROLL}
<p>Build in a sandbox environment, move to production once both outcomes have been tested, and add each flow to the register the day
it goes live. Review the run history monthly for the first quarter. A flow nobody reads is a cost, however cheap; switch it off.</p>

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Use Power Automate when a Business Central job needs Teams, Outlook, SharePoint or a schedule that ends in a message; keep
in-system jobs in the job queue and the built-in workflow.</li>
<li>Set up a service account, a solution and a Flows channel before the first flow; in our experience, orphaned flows are the most common failure.</li>
<li>Pick the trigger with care: record triggers for master data, business events (preview) for postings, Recurrence for digests.</li>
<li>Build every flow with Try and Catch scopes and a failure alert.</li>
<li>Run one approval system per document type.</li>
<li>Five small flows can save Coastline several hours a week and give Harbourline's planners a reason to stop walking to receiving.</li>
</ul>
<p>Next, {plink(6, "Part 6")} looks at connecting your own AI agents to Business Central through MCP.</p>
"""
