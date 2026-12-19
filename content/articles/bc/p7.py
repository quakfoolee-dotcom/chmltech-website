"""Business Central series, Part 7: integration patterns (connector apps, APIs and custom APIs, webhooks, Power Automate,
Dataverse virtual tables, file and EDI exchange, Power BI), applied to Shopify, WMS/3PL, CRM, EDI, banking and Power BI at
Coastline Supply and Harbourline Fabrication; limits, data ownership, monitoring, an API load check and a rollout."""
from bcommon import (Fig, callout, plink, cite, slider, calc, kpi, swimlane, svg_open, C, txt, rect, box, defs, path)

SLUG = "business-central-integration-patterns"
TITLE = "Business Central Integration Patterns: Shopify, WMS, CRM, EDI, Banking and Power BI for SMEs"
DESC = ("Which integration pattern to use for each system around Business Central, with limits, data ownership, monitoring and "
        "an API load check.")
TAGS = ["Business Central", "ERP integration", "Shopify connector", "EDI", "Power BI", "Business Central API", "webhooks"]
READ = 22

f = Fig()
SWIM = {}


def shop_before():
    return swimlane("p7a", "A Shopify order before: exported, fixed by hand, shipped, then reconciled by hand",
                    ["Office", "Warehouse", "Business|Central"],
                    {"o1": (0, 0, "Exports web|orders to CSV|each morning", ""), "o2": (0, 1, "Imports and|fixes them|by hand", ""),
                     "w1": (1, 2, "Picks and|ships", ""), "o3": (0, 3, "Emails|tracking to|the buyer", ""),
                     "bc": (2, 4, "Invoice|posted", "sys"), "o4": (0, 5, "Matches|payout by|spreadsheet", "")},
                    [("o1", "o2", ""), ("o2", "w1", ""), ("w1", "o3", ""), ("o3", "bc", ""), ("bc", "o4", "")], cols=6,
                    ai_label="Connector")


def shop_after():
    return swimlane("p7b", "A Shopify order after: the Shopify Connector imports orders and sends fulfilments back",
                    ["Office", "Connector|(job queue)", "Warehouse", "Business|Central"],
                    {"c1": (1, 0, "Imports|order on|schedule", "ai"), "bc1": (3, 1, "Sales order|created|automatically", "sys"),
                     "w1": (2, 2, "Picks and|ships", ""), "c2": (1, 3, "Sends|fulfilment and|tracking", "ai"),
                     "c3": (1, 4, "Imports|transactions|and payouts", "ai"), "o1": (0, 5, "Reviews|exceptions|only", "human")},
                    [("c1", "bc1", ""), ("bc1", "w1", ""), ("w1", "c2", ""), ("c2", "c3", ""), ("c3", "o1", "")], cols=6,
                    ai_label="Connector")


for _n, _fn in [("shopify-order-before", shop_before), ("shopify-order-after", shop_after)]:
    SWIM[_n] = _fn()


def fig_map():
    u = "p7m"
    s = svg_open(760, 360, "Coastline Supply's integration map: Business Central in the centre with Shopify, a 3PL, CRM, an EDI provider, the bank, Power BI and Teams around it, each labelled with its pattern") + defs(u)
    s += box(290, 140, 180, 76, "Business Central|system of record for|items, customers, money", "#eef3fb", C["blue"], 12, "700")
    spokes = [(20, 20, "Shopify store", "Connector app"), (540, 20, "3PL (Calgary overflow)", "API + 3PL portal files"),
              (20, 150, "CRM (HubSpot)", "AppSource connector"), (540, 150, "EDI provider", "Provider app (850/810/856)"),
              (20, 280, "Bank", "Payment files, statements"), (290, 280, "Power BI", "Power BI apps"),
              (540, 280, "Teams and Outlook", "Power Automate (Part 5)")]
    for x, y, a, b in spokes:
        s += box(x, y, 200, 58, f"{a}|{b}", "#ffffff", C["navy"], 11.5)
        cx, cy = x + 100, y + 29
        tx = 290 if cx < 290 else (470 if cx > 470 else 380)
        ty = 178 if abs(cy - 178) < 60 else (140 if cy < 140 else 216)
        if 290 <= cx <= 470:
            s += path([(cx, y), (cx, 216)], u)
        elif cy == 179:
            s += path([(x + 200 if cx < 290 else x, cy), (tx, cy)], u)
        else:
            sx = x + 200 if cx < 290 else x
            s += path([(sx, cy), ((sx + tx) / 2, cy), ((sx + tx) / 2, ty), (tx, ty)], u)
    s += txt(10, 352, "Coastline Supply (fictional). Each box names the pattern used; the ownership table gives the direction of each kind of data.", 11, C["mute"])
    return s + "</svg>"


PATTERNS = f.table(
    ["Pattern", "What it is", "Use it for", "Watch out for"],
    [["Connector app", "A ready-made app, from Microsoft or a partner, configured rather than coded", "Shopify, EDI providers, CRM, bank feeds", "Read the app's sync rules; one app per system"],
     ["Standard API v2.0", "Microsoft's REST APIs for common entities", "A system that already speaks to Business Central APIs", "Not every table is in v2.0; we found no production order API in it"],
     ["Custom API page", "An API page your partner writes for fields the standard API lacks", "Production orders, custom fields, job links", "Partner time, and upkeep at each upgrade"],
     ["Webhooks", "Business Central notifies a URL when an API entity changes", "Near-real-time sync to another system", "Only some entities support webhooks; subscriptions expire after three days unless renewed"],
     ["Power Automate", "Low-code flows on the Business Central connector", "Alerts, approvals, light syncs (Part 5)", "Not for high-volume data loads"],
     ["Dataverse virtual tables", "Business Central tables surfaced in Dataverse without copying", "Power Apps, Power Pages, Dynamics 365 Sales", "Users who reach Business Central data through virtual tables must also be Business Central users"],
     ["Files and e-documents", "CSV, XML, bank files, PEPPOL through the E-Documents framework", "Banks, some suppliers and customers", "Formats vary by bank and country"],
     ["Power BI apps", "Microsoft's semantic models and reports on Business Central", "Reporting across finance, sales, inventory, manufacturing", "Paid Power BI licences for users"]],
    "The integration patterns around Business Central", num_cols=[],
    foot="Sources: webhooks " + cite("webhooks") + "; virtual tables " + cite("vt_overview", "vt_faq") + "; e-documents " + cite("edoc_setup")
         + "; Power BI " + cite("pbi_apps", "pbi_faq") + "; Shopify " + cite("shopify") + "; flows " + cite("connector") + ".")

LIMITS = f.table(
    ["Limit (Business Central online)", "Value", "What it means"],
    [["OData and API requests per user", "6,000 per 5-minute sliding window; then HTTP 429", "An integration user sustaining more than 20 calls a second will be throttled"],
     ["Concurrent requests per user", "5; others queue and time out after 8 minutes", "Parallel loaders need several integration users or slower pacing"],
     ["Page size", "20,000 entities per response", "Page through large tables"],
     ["Batch", "100 operations per $batch request", "Group small writes to save calls"],
     ["Operation timeout", "8 minutes", "Long reports and loads belong in the job queue"],
     ["Webhook subscriptions", "200 per environment; each expires after three days unless renewed", "Renew on a schedule; monitor expiry"],
     ["Bulk changes and webhooks", "More than 1,000 records in 30 seconds sends one collection notification", "The subscriber must fetch the changes itself"],
     ["SOAP web services", "Same per-user rate; Microsoft says SOAP will be deprecated", "Move old integrations to APIs"]],
    "Limits every integration has to respect", num_cols=[],
    foot="Sources: operational limits " + cite("op_limits") + "; webhooks " + cite("webhooks") + ".")

OWNER = f.table(
    ["Data", "System of record at Coastline", "Flows to", "Direction"],
    [["Items, prices, stock", "Business Central", "Shopify, 3PL, EDI, Power BI", "Out"],
     ["Customers (trade)", "Business Central", "CRM, Shopify B2B", "Out; CRM may propose new prospects"],
     ["Prospects and opportunities", "CRM", "Business Central when an account is won", "In, once"],
     ["Web orders", "Shopify", "Business Central", "In"],
     ["Retail purchase orders (EDI 850)", "Retailer, through the EDI provider", "Business Central sales orders", "In"],
     ["Shipments and tracking", "Business Central or 3PL", "Shopify, retailer (EDI 856), customer", "Out"],
     ["Payments and bank lines", "Bank", "Business Central", "In"]],
    "Who owns which data: decide before you connect anything", num_cols=[],
    foot="Coastline's design (fictional). The rule is one system of record per data type, with every other system reading from it.")

HARB = f.table(
    ["Integration", "Pattern", "Notes"],
    [["CAD/PLM bills of material", "Custom API page; engineers export BOMs as CSV until the API is built", "BOMs are certified in Business Central, not overwritten by the CAD system"],
     ["Shop-floor data capture", "Partner app or tablets on Business Central's own pages", "Operators need Device licences or full seats to post output (Part 1)"],
     ["Customer portals for large OEMs", "The OEM's supplier portal or EDI provider", "Often a manual upload at first; automate when volume justifies"],
     ["Steel price indexes", "Monthly CSV into a price worksheet", "Reviewed by purchasing before use in quotes"],
     ["Power BI Manufacturing app", "Power BI app", "Output, scrap and capacity reports without custom work"]],
    "Harbourline's integrations", num_cols=[],
    foot="Sources: Power BI apps " + cite("pbi_apps") + "; the rest is our design for the fictional company.")

FAIL = f.table(
    ["Failure", "How you find out", "Prevention"],
    [["Webhook subscription expired", "The other system silently stops updating", "Renew daily; alert if a subscription's expiry is within 24 hours"],
     ["Throttled integration user (HTTP 429)", "Errors in the middleware log", "Pace calls, batch writes, add an integration user per process"],
     ["Duplicate customers from two systems", "Credit limits and statements split", "One system of record; match on email and phone before create"],
     ["Shopify order imported with an unmapped product", "Order sits in the connector, not in Business Central", "Daily review of connector logs; map new products before launch"],
     ["Silent schema change after an upgrade", "Custom API returns blanks", "Test custom APIs in a sandbox on the preview version before each update"],
     ["Nobody owns the integration", "Errors pile up for weeks", "Name an owner per integration in the register"]],
    "Integration failures we plan for", num_cols=[],
    foot="Sources: " + cite("webhooks", "op_limits", "shopify") + "; the rest is Chmltech's planning experience, not Microsoft guidance.")

MIDDLE = f.table(
    ["Approach", "What it is", "Fits when", "Costs to expect"],
    [["Point-to-point app", "A connector app links two systems directly", "One or two integrations, each with a ready app", "App subscription; setup in days"],
     ["Power Automate", "Flows on the Business Central connector", "Light syncs and alerts, low volume", "Included with the licence in context; build hours"],
     ["Integration platform (iPaaS) or Azure Logic Apps", "A hub that maps data between many systems, with retries and logs", "Four or more integrations, or high volume, or many trading partners", "Platform subscription and an integrator; weeks, not days"],
     ["Custom code on the API", "Your developer calls the APIs directly", "A system with no app and unusual rules", "Developer time now and at every upgrade"]],
    "Point-to-point, flows or a hub?", num_cols=[],
    foot="Our planning guidance; check each vendor's current pricing.")

TEST = f.table(
    ["Test", "What to check"],
    [["Happy path", "A normal order, invoice or payment flows end to end with the right amounts, tax and dates"],
     ["Bad data", "An unknown product, a missing customer, a negative quantity: the record stops in a log, not in the books"],
     ["Volume", "A day's peak volume in one hour, in a sandbox, watching for HTTP 429 and timeouts"],
     ["Re-run", "Running the same sync twice creates no duplicates"],
     ["Outage", "The other system is down for an hour; nothing is lost and the backlog clears"],
     ["Month-end", "Totals in both systems match for a full test month before go-live"]],
    "The six tests before any integration goes live", num_cols=[])

EFFORT = f.table(
    ["Integration", "Partner effort (planning hours)", "Ongoing", "Main time sink"],
    [["Shopify Connector", "20\u201340", "Shopify plan; daily log check", "Item, location and customer rules"],
     ["EDI provider app, first retailer", "30\u201360", "Provider fee per trading partner", "Retailer testing and labels (856)"],
     ["Each further EDI retailer", "15\u201330", "Provider fee", "Retailer-specific rules"],
     ["CRM connector", "20\u201340", "App subscription", "Deciding customer ownership and field mapping"],
     ["Custom API page", "8\u201324 each", "Retest at major updates", "Agreeing exactly which fields"],
     ["Bank payment files and statement import", "8\u201320", "Bank-side changes", "The bank's test cycle"],
     ["Power BI apps", "8\u201316", "Power BI licences", "Mapping G/L categories and dimensions"]],
    "What each integration takes: planning ranges", num_cols=[],
    foot="Chmltech planning ranges for SMEs, not quotes; multiply by your partner's rate and add contingency for data clean-up.")

ROLL = f.table(
    ["Quarter", "Coastline Supply", "Harbourline Fabrication"],
    [["1", "Data ownership table; Shopify Connector in a sandbox, then live; Power BI Finance and Sales apps", "Power BI Manufacturing and Finance apps; BOM CSV import routine"],
     ["2", "EDI provider app for the big-box retailer; bank statement import and payment files", "Shop-floor data capture pilot; bank files"],
     ["3", "CRM connector, with customers owned by Business Central", "Extend the custom production-order API (Part 5) to routings and capacity"],
     ["4", "3PL integration for Calgary overflow stock", "OEM portal automation if volume justifies"]],
    "One integration at a time: a twelve-month plan", num_cols=[])

SCRIPT = """
const presets={coast:{od:60,cpo:12,other:3000,peak:4,users:1},harb:{od:40,cpo:20,other:1500,peak:3,users:1},grow:{od:2500,cpo:12,other:8000,peak:5,users:1}};
function update(){const od=val('od'),cpo=val('cpo'),oth=val('other'),pk=val('peak'),us=val('users');
 const day=od*cpo+oth, per5=day/288, peak5=per5*pk, cap=6000*us, use=peak5/cap;
 put('o_day',Math.round(day).toLocaleString('en-CA'),'');put('o_avg',Math.round(per5).toLocaleString('en-CA'),'');
 put('o_peak',Math.round(peak5).toLocaleString('en-CA'),'');put('o_use',(use*100).toFixed(1)+'%',use<0.25?'good':(use<0.7?'':'bad'));}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("od", "Orders or documents synced per day", 10, 5000, 10, 60)
          + slider("cpo", "API calls per document (read, create, lines, update)", 2, 50, 1, 12)
          + slider("other", "Other API calls per day (stock, prices, reports)", 0, 50000, 500, 3000)
          + slider("peak", "Peak hour vs average (multiplier)", 1, 10, 0.5, 4)
          + slider("users", "Integration users sharing the load", 1, 5, 1, 1))
    out = (kpi("o_day", "API calls per day")
           + kpi("o_avg", "Average per 5 minutes", "spread over 24 hours (288 windows)")
           + kpi("o_peak", "Peak per 5 minutes")
           + kpi("o_use", "Share of the per-user limit at peak", "6,000 per 5 minutes per user"))
    return calc("API load check", "A rough check of whether an integration will hit Business Central's per-user rate limit.",
                [("coast", "Coastline today"), ("harb", "Harbourline today"), ("grow", "A distributor at 2,500 orders a day")], sl, out)


BODY = f"""
<p class="lead">Business Central rarely works alone. A distributor sells through Shopify and to retailers that insist on EDI; a
manufacturer receives bills of material from a CAD system and wants output reports in Power BI; everyone pays suppliers through a
bank and keeps prospects in some CRM. This part sets out the integration patterns available around Business Central, when to use
each, the limits they must respect and how we would connect the six systems in the series plan: Shopify, a warehouse or 3PL, CRM,
EDI, banking and Power BI. As before, we follow two fictional Vancouver companies, Coastline Supply (a 30-person distributor on
Essentials) and Harbourline Fabrication (a 40-person metal fabricator on Premium).</p>

<h2 id="rule">The first rule: one system of record per data type</h2>
<p>Most integration trouble at small companies is not technical. It is two systems both believing they own the customer list, or a web
store and the ERP both editing prices. Before anyone installs a connector, write down which system owns each kind of data and which
systems only read it. Coastline's table is below. It took one meeting, and it settled three arguments that would otherwise have
surfaced as duplicate customers and wrong prices.</p>
{OWNER}
{f.figure(fig_map(), "Coastline Supply's integration map. Business Central owns items, customers and money; each other system connects through the simplest pattern that does the job.")}

<h2 id="patterns">The patterns, from simplest to most work</h2>
<p>Pick the simplest pattern that does the job reliably, the same rule as for automation in {plink(2)}. A connector app you configure
beats an integration you build; a built integration on standard APIs beats one that needs a custom API; and a file is fine when the
other side only takes files.</p>
{PATTERNS}
<p><b>APIs and custom APIs.</b> Microsoft's standard API v2.0 covers customers, vendors, items, sales and purchase documents,
journals and more, and Power Automate, the MCP server ({plink(6)}) and most connector apps are built on it. When a field or table is
missing, your partner can publish a custom API page; webhooks work for custom APIs too, on the custom API's own subscriptions endpoint
{cite("webhooks")}. Budget partner time for each custom API and a test at every major update.</p>
<p><b>Webhooks.</b> A subscriber registers a notification URL and must complete a handshake by returning a validation token; Business
Central then pushes a notification when the entity changes {cite("webhooks")}. Subscriptions expire after three days unless renewed with
a PATCH, which repeats the handshake {cite("webhooks")}. Business Central waits 30 seconds after the first change before notifying, and
if more than 1,000 records change in that window it sends a single collection notification instead {cite("webhooks")}. An environment
can hold 200 webhook subscriptions {cite("op_limits")}.</p>
<p><b>Dataverse virtual tables.</b> Business Central tables can appear in Dataverse as virtual tables, with create, read, update and
delete, while the data stays in Business Central {cite("vt_overview")}. They let Power Apps, Power Pages and Dynamics 365 apps work on
Business Central data without copying it; any Power Platform user who reaches Business Central data this way must also be a Business
Central user {cite("vt_faq")}.</p>

<h2 id="hub">Point-to-point, flows or a hub?</h2>
<p>With one or two systems to connect, point-to-point connector apps are cheapest and simplest. Each new connection adds its own
mappings, logins and failure points, and somewhere around the fourth integration a hub starts to pay for itself: an integration
platform or Azure Logic Apps that maps data once, retries failures and keeps one log. Coastline stays point-to-point for Shopify,
the EDI provider and the CRM, and will revisit the question when the 3PL arrives. Harbourline, with fewer systems, stays
point-to-point.</p>
{MIDDLE}
<p><b>Integration users and sign-in.</b> Background integrations should not run under a person's login, for the same reason flows
should not ({plink(5)}). Microsoft's own integrations, such as virtual tables, are enabled on Business Central's Microsoft Entra
Applications page {cite("vt_admin")}; in our experience partner integrations sign in the same way, as an Entra application with its own
permission sets in Business Central. Give each integration its own application and permission set, so you can see what it did and
switch it off without touching anything else.</p>

<h2 id="limits">Limits every integration has to respect</h2>
{LIMITS}
<p>The per-user rate limit is generous for an SME: 6,000 requests in any five minutes {cite("op_limits")}. Problems come from
concurrency (five requests at a time per user) and from bulk jobs written as loops of single calls. The calculator below checks a
design against the rate limit; if peak use is above about a quarter of the limit, or the design relies on many parallel calls, ask your integrator how the load is paced.</p>
{calculator()}
<p>Coastline's Shopify, EDI and stock syncs come to roughly 3,700 calls a day, about 50 per five minutes at peak, under 1% of one
user's limit. A distributor at 2,500 orders a day with the same design would use about 11% at peak: still comfortable for the rate
limit, but by then concurrency and bulk loops matter more, and batching and a second integration user become worth planning. These are planning figures for fictional companies, not measurements.</p>

<h2 id="shopify">Shopify: the connector app</h2>
<p>Microsoft's Shopify Connector links a Shopify store with Business Central and synchronizes products, inventory, prices, customers and
companies, imports orders and sends fulfilments back, and imports transactions and payouts from Shopify Payments {cite("shopify")}.
Synchronization can run in the background through the job queue {cite("shopify")}. Using it requires both a Business Central licence
and a Shopify licence, and the extension's source code is open for community contributions {cite("shopify_faq")}.</p>
{f.figure(SWIM["shopify-order-before"], "A Shopify order before: the office retypes web orders, emails tracking and matches payouts in a spreadsheet. <a href=\"../assets/media/bc/part7-shopify-order-before.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
{f.figure(SWIM["shopify-order-after"], "A Shopify order after: the connector imports orders on a schedule, creates sales orders, sends fulfilments back and imports payouts; the office reviews exceptions. <a href=\"../assets/media/bc/part7-shopify-order-after.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
<h3 id="shopify-steps">How Coastline set it up</h3>
<ol>
<li>Installed the Shopify Connector and connected a test store first, then the live store; Microsoft's getting-started guide covers test strategies {cite("shopify_start")}.</li>
<li>Decided item rules: Business Central owns items and prices; the connector may update existing products but not create new ones
automatically, so a new product is a deliberate decision {cite("shopify")}.</li>
<li>Mapped locations so only the Vancouver warehouse's stock is offered online {cite("shopify", "shopify_orders")}.</li>
<li>Chose customer handling: trade customers are matched to existing Business Central customers; one-off retail buyers go to a default
customer {cite("shopify")}.</li>
<li>Turned on Auto Create Sales Documents so imported orders become sales documents, and set the default location in the Shopify location mapping {cite("shopify_orders")}.</li>
<li>Scheduled order, inventory and payout syncs in the job queue, and set a daily check of the connector's logs for orders that did not
import.</li>
</ol>

<h2 id="wms">Warehouse and 3PL</h2>
<p>Coastline runs its Vancouver warehouse in Business Central's own warehouse functions (Part 1). In year two it adds overflow stock at a
Calgary 3PL. That is a common shape: the 3PL has its own warehouse system and accepts orders through its portal, files or an API. The
pattern we use is a location in Business Central for the 3PL, transfer orders to move stock there, and sales orders shipped from that
location sent to the 3PL; the 3PL's shipment confirmations post the shipments back. Whether that runs on the 3PL's API, EDI documents
or files depends on the 3PL; ask for their integration guide before you sign the contract, not after. If you outgrow Business Central's
warehouse functions and buy a separate WMS, the same rule applies: decide which system owns bins and stock by location.</p>
<p>Three questions settle most 3PL integrations: who is the system of record for stock at the 3PL's site (usually the 3PL, with a daily
stock file to reconcile against Business Central); how returns come back (a separate document, often forgotten until the first one
arrives); and who fixes a shipment confirmation that does not match the order (name a person on both sides). Coastline reconciles the
3PL's daily stock file against the Calgary location every morning for the first two months, then weekly.</p>

<h2 id="crm">CRM</h2>
<p>There are two routes. Microsoft's own route is Dynamics 365 Sales, which runs on Dataverse; Microsoft offers a standard
integration between Business Central and Dynamics 365 Sales, and Business Central data can also be surfaced in Dataverse through
virtual tables {cite("vt_overview")}. For CRMs such as HubSpot or Salesforce, partner connector apps on AppSource do the sync. Either
way, follow the ownership table: prospects and opportunities live in the CRM; once an account is won, the customer is created in
Business Central, which owns credit limits, terms and balances, and the CRM reads them. Two-way editing of customer records is the single
most common cause of duplicates we see.</p>
<p>Decide three more things before you install a connector: which fields sync (most SMEs need only name, address, contacts,
salesperson, balance and credit status in the CRM, not the whole customer card); how often (hourly is plenty for balances; nobody
needs real-time credit status in a CRM); and what happens to a prospect that never buys (it stays in the CRM and never reaches
Business Central). Coastline's sales team also wanted open orders and last-invoice date in the CRM; the connector reads both, and
neither can be edited there.</p>

<h2 id="edi">EDI and e-documents</h2>
<p>Coastline's largest new account, a home-improvement chain, requires EDI: purchase orders (850), invoices (810) and advance ship
notices (856). We found no built-in X12 EDI in Business Central's documentation; SMEs use an EDI provider with a Business Central app
that turns the retailer's documents into sales orders and sends invoices and ship notices back. Budget for the provider's subscription
per trading partner and for testing with each retailer, which often takes longer than the build. Ask the retailer for its EDI
implementation guide early: it sets the label format for the ship notice, the item identifiers it expects and the chargebacks for
late or wrong documents, and those rules drive the setup more than the software does.</p>
<p>Separately, Business Central's E-Documents framework handles electronic invoices such as PEPPOL; Microsoft describes the core module
as a framework, with formats and service integrations supplied by localization or partner apps {cite("edoc_setup")}. Microsoft's list of
supported e-invoicing localizations covers several European and Asia-Pacific countries and Mexico {cite("edoc_over")}; we did not find Canada on it
in December 2026, so for Canadian customers EDI through a provider remains the practical route.</p>

<h2 id="banking">Banking</h2>
<p>The Canadian version of Business Central includes electronic payments and bank deposits {cite("ca_local")}. In practice that means
exporting payment files in your bank's format and importing bank statements for reconciliation, where automatic matching and Copilot's
reconciliation assist ({plink(3)}) take over {cite("bank_doc")}. Confirm your bank's file formats with your partner early:
banks differ in the formats and options they accept, and the test cycle with the bank sets the timeline. Some partners and banks offer direct bank-feed apps
that remove the file step; treat them like any connector app, with an owner and a daily check.</p>
<p>Two controls matter more than the format. First, payment files should leave Business Central only after an approved payment
journal, never edited by hand on the way to the bank; ask the partner how the file is protected between export and upload. Second,
pair the payment file with the vendor bank-account control from {plink(2)}: a fraudster who changes a vendor's bank details is
counting on the payment file going out unchecked.</p>

<h2 id="powerbi">Power BI</h2>
<p>Microsoft publishes Power BI apps for Business Central for finance, sales, purchasing, inventory, inventory valuation,
manufacturing, projects and other areas {cite("pbi_apps")}. They are free to install and use, but users need a paid Power BI licence
{cite("pbi_faq")}. For most SMEs this replaces the first year of custom reporting work: Coastline uses the Finance, Sales and Inventory
apps; Harbourline uses Finance and Manufacturing. Build custom reports only for the questions these apps do not answer, and if an
agent is answering the same question every week ({plink(6)}), that question probably deserves a report instead.</p>

<h2 id="harbourline">Harbourline's integrations</h2>
{HARB}
<p>Harbourline's hardest integration is the bill of material. Engineering designs in CAD and the bill of material starts there, but
Business Central must own the certified version used for costing and planning. Until the partner's custom API is in place, engineers
export the BOM as a CSV and a planner imports it into a new BOM version, which is certified before use; the BOM-change alert from
{plink(5)} tells purchasing when that happens.</p>

<h2 id="effort">What it takes</h2>
<p>Partners quote integrations very differently, so it helps to know the usual size of each job before the conversation. The ranges
below are our planning figures for an SME with clean data. The hours are rarely the problem; the calendar is, because EDI retailers and
banks run their own test cycles and will not be rushed. Coastline's year-one list (Shopify, the first EDI retailer, the CRM connector,
bank files and Power BI) comes to roughly 85 to 175 partner hours, spread over three quarters.</p>
{EFFORT}

<h2 id="ops">Running integrations: register, monitoring, failures</h2>
<p>Keep a register like the flow register in {plink(5)}: for each integration, its owner, pattern, integration user, the data it moves,
and who is told when it fails. Business Central telemetry in Application Insights includes incoming and outgoing web service requests
{cite("telemetry")}, which is where throttling and slow calls show up.</p>
{FAIL}

<h2 id="testing">Testing before go-live</h2>
<p>Integrations fail at the edges: the unmapped product, the customer created twice, the day the other system is down. We run six tests
in a sandbox before any integration touches production, and repeat the volume and month-end tests after any major change on either
side.</p>
{TEST}
<p>Keep integration separate from data migration. Moving five years of history into Business Central at go-live is a one-time
migration with its own tools and checks (Part 1 covered the QuickBooks route); an integration moves today's transactions every day. A
connector used to load history usually ends up loading duplicates.</p>

<h2 id="rollout">One integration at a time</h2>
{ROLL}
{callout("Integrate in the order of pain, not of excitement", "<p>Connect first the integration that removes the most retyping or the most errors, and finish it, logs and owner included, before starting the next. Two half-finished integrations cost more than one finished one and one not yet started.</p>", "info")}

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Decide one system of record per data type before connecting anything.</li>
<li>Use the simplest pattern: connector app, then standard API, then custom API, then files.</li>
<li>Respect the limits: 6,000 requests per user per five minutes, five at a time, webhooks renewed within three days.</li>
<li>Shopify and Power BI have Microsoft apps; EDI and most CRMs need a partner or provider app.</li>
<li>Give every integration an owner, a log and a daily check.</li>
</ul>
<p>Next, {plink(8, "Part 8")} brings the series together: governance, cost and ROI for AI and automation in Business Central.</p>
"""
