"""Business Central series, Part 3 (Draft V3): Copilot in daily work. Ten production use cases at a distributor (Coastline
Supply) and a manufacturer (Harbourline Fabrication), a prompt library, admin setup, Canadian data settings and a time estimator
(assets/js/bc3.js)."""
from bcommon import (Fig, callout, plink, cite, slider, calc, kpi, svg_open, txt, C, defs, box, path)

SLUG = "copilot-in-business-central-what-saves-time"
TITLE = "Copilot in Business Central: Ten Real Use Cases for a Distributor and a Manufacturer"
DESC = ("Ten production use cases for Copilot in Business Central, at a distributor and a manufacturer: steps, prompts, "
        "checks, limits and Canadian data settings.")
TAGS = ["Business Central", "Copilot", "bank reconciliation", "analysis assist", "sales line suggestions", "manufacturing",
        "AI for finance", "SME AI adoption"]
READ = 21

f = Fig()


def fig_data():
    u = "p3d"
    s = svg_open(760, 256, "Where Copilot requests go for a Business Central environment hosted in Canada") + defs(u)
    s += box(20, 70, 200, 76, "Business Central online|environment in Canada|(Toronto or Québec City)", "#eef3fb", C["blue"], 12, "600")
    s += box(290, 70, 180, 76, "Copilot feature request|(prompt + the records|needed to answer)", "#ffffff", C["navy"], 12)
    s += box(540, 70, 200, 76, "Azure OpenAI Service|used by Copilot|(United States)", "#e6f4f1", C["teal"], 12, "600")
    s += path([(220, 108), (290, 108)], u) + path([(470, 108), (540, 108)], u)
    s += box(250, 176, 260, 56, "\u201cAllow data movement\u201d: on by default.|Off = Copilot features unavailable", "#fff7e6", C["amber"], 11.5, "600", dash="5 4")
    s += path([(380, 176), (380, 146)], u, C["amber"])
    s += txt(380, 40, "Data is stored in Canada; built-in Copilot features are processed in the US unless you switch data movement off",
             12, C["mute"], "middle")
    s += txt(380, 250, "Microsoft Copilot (version 29 and later) follows separate Microsoft 365 residency terms", 11.5, C["mute"], "middle", italic=True)
    return s + "</svg>"


def fig_map():
    """Which use case sits where in each company's month."""
    W, H = 760, 300
    s = svg_open(W, H, "Map of the ten Copilot use cases by company and by part of the business")
    cols = ["Sales and customers", "Purchasing and supply", "Finance", "Everyone"]
    x0, cw, top = 150, 150, 40
    for j, c in enumerate(cols):
        s += txt(x0 + j * cw + cw / 2, top - 12, c, 12.5, C["navy"], "middle", "700")
    rows = [("Coastline|(distributor)", [["2 Quote from email", "3 Shopify text", "4 Collections prep"], [], ["1 Bank reconciliation"], ["5 Owner's questions"]]),
            ("Harbourline|(manufacturer)", [[], ["6 Planner's questions", "7 Substitute items"], ["1 Bank reconciliation"], ["8 Output and scrap", "9 How-to and look-ups", "10 Leave for later (both)"]])]
    for i, (name, cells) in enumerate(rows):
        y = top + i * 125
        for k, t in enumerate(name.split("|")):
            s += txt(20, y + 50 + k * 16, t, 12.5, C["ink"], "start", "700" if k == 0 else "400")
        for j, items in enumerate(cells):
            for k, it in enumerate(items):
                fill, st = ("#e6f4f1", C["teal"]) if not it.startswith("10") else ("#f1f3f6", C["grey"])
                s += box(x0 + j * cw + 6, y + 8 + k * 38, cw - 12, 32, it, fill, st, 11.5, "600")
    return s + "</svg>"


def uc(n, title, company, feature, status, rows):
    """Use-case card. rows: list of (label, html)."""
    tr = "".join(f'<tr><th scope="row">{l}</th><td>{v}</td></tr>' for l, v in rows)
    return (f'<div class="uc" id="uc{n}"><div class="uc-h"><span class="uc-n">{n}</span><div><p class="uc-t">{title}</p>'
            f'<p class="uc-m">{company} · {feature} · <span class="uc-s">{status}</span></p></div></div>'
            f'<table class="uc-tb">{tr}</table></div>')


UC_CSS = """<style>.ec .uc{border:1px solid #dfe5ee;border-radius:12px;margin:18px 0 22px;overflow:hidden;background:#fff}
.ec .uc-h{display:flex;gap:14px;align-items:center;background:#f3f7fb;padding:12px 16px;border-bottom:1px solid #dfe5ee}
.ec .uc-n{flex:0 0 34px;height:34px;border-radius:50%;background:#0b2545;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.ec .uc-t{margin:0;font-weight:700;font-size:17px;color:#0b2545}.ec .uc-m{margin:2px 0 0;font-size:13.5px;color:#5b6676}
.ec .uc-s{font-weight:600;color:#0e7f78}.ec table.uc-tb{width:100%;border-collapse:collapse;font-size:15px}
.ec table.uc-tb th{width:150px;text-align:left;vertical-align:top;padding:9px 12px 9px 16px;color:#0b2545;font-weight:600;border-top:1px solid #eef1f5}
.ec table.uc-tb td{padding:9px 16px 9px 0;border-top:1px solid #eef1f5}.prose .ec .uc table.uc-tb tr td{font-weight:400;background:#fff}.ec table.uc-tb th{background:#fafbfd}.ec table.uc-tb ol,.ec table.uc-tb ul{margin:0;padding-left:20px}
.ec table.uc-tb code{background:#f1f3f6;padding:1px 5px;border-radius:4px;font-size:13.5px}
@media(max-width:640px){.ec table.uc-tb th{width:96px;padding-left:10px}}</style>"""

UC1 = uc(1, "Month-end bank reconciliation", "Both companies", "Bank account reconciliation assist", "generally available (release plan, October 2024)", [
    ("Who and when", "The controller, at month-end and weekly for the main operating account."),
    ("Steps", "<ol><li>Open Bank Account Reconciliations and start a Copilot prompt with <b>Reconcile</b>, or use Copilot on a reconciliation card.</li>"
              "<li>Import the bank statement file if the account is not linked to an online bank feed, then select <b>Generate</b>.</li>"
              "<li>Business Central's own Match Automatically runs first; Copilot then proposes matches for the lines it missed.</li>"
              "<li>Review the <b>Auto-matched</b> and <b>Copilot matched</b> counts and each proposal; delete any you disagree with, then <b>Keep it</b> or <b>Discard it</b>.</li>"
              "<li>For lines that match nothing, select them and choose <b>Post difference to G/L account</b>. Copilot proposes accounts from the transaction text, you correct any, choose a journal template and batch, and keep the result.</li></ol>"),
    ("What you get", "Proposed matches, including one statement line matched to several invoices a customer paid in one transfer, and proposed G/L accounts for bank fees and card charges. Saving a proposal teaches Business Central the text-to-account mapping for next time."),
    ("What you check", "Every Copilot match against the remittance advice; every proposed G/L account; the statement ending balance. Leave <b>Post if fully applied</b> off until you trust the results."),
    ("Limits", "Roughly 3,000 open bank ledger entries in the statement's date range from 2025 release wave 2; validated only in some languages; an admin must activate the capability."),
    ("Time (estimate)", "At Coastline, about a day of matching falls to a couple of hours of review once the text-to-account mappings are built up. A Chmltech planning estimate, not a Microsoft figure.")])

UC2 = uc(2, "A quote from a pasted customer email", "Coastline Supply", "Sales line suggestions", "production-ready preview", [
    ("Who and when", "Inside sales, many times a day, when a customer emails a list of products."),
    ("Steps", "<ol><li>Create a sales quote for the customer and choose <b>Suggest sales lines</b> on the Lines FastTab.</li>"
              "<li>In <b>Suggested sales lines</b>, type a prompt, pick one from the prompt guide, paste the customer's text, or attach a CSV file (CSV only, up to 10,000 characters; save Excel lists as CSV). Set <b>Matching</b> to Balanced to start.</li>"
              "<li>Review each line and its <b>Confidence</b> value; remove wrong ones with <b>Delete Line</b>, then choose <b>Insert</b>.</li></ol>"),
    ("Example prompts", "<code>Get products from order 103031</code> · <code>Need products from last invoice in August</code> · a pasted email: <code>12 boxes of 3-inch deck screws, 4 rolls of 6 mil poly, same caulking as last time</code>"),
    ("What you get", "Item lines with the item number, unit of measure and quantity, converted to the sales unit of measure. Microsoft says the variant code is not currently supported, so it is left blank. Copilot can search sales orders, blanket sales orders, quotes, invoices, posted invoices and posted shipments."),
    ("What you check", "Every item and quantity; add the variant (colour, size) yourself; units of measure. Prices and discounts still come from your price lists, not from Copilot."),
    ("Limits", "Fills item lines only; works best in English; item search depends on good descriptions."),
    ("Time (estimate)", "Two to four minutes saved on a 10–15 line quote. A planning estimate.")])

UC3 = uc(3, "Product descriptions for the Shopify store", "Coastline Supply", "Marketing text suggestions", "available in all Copilot countries", [
    ("Who and when", "The e-commerce coordinator, when new items are added or a catalogue is refreshed."),
    ("Steps", "<ol><li>Open the item card and select <b>Create draft</b> in the Marketing Text FactBox (or <b>Marketing Text</b> &gt; <b>Suggest marketing text</b>).</li>"
              "<li>Choose a tone (formal, casual, inspiring, upbeat or creative), a format (tagline, paragraph, tagline and paragraph, or brief) and what to emphasize, then <b>Generate</b>; <b>Regenerate</b> if needed and <b>Keep it</b>.</li>"
              "<li>Edit the draft and publish the item with <b>Add to Shopify</b> on the item card, with <b>Sync Item Marketing Text</b> turned on in the Shopify shop card.</li></ol>"),
    ("What you get", "A first draft built from the item's attributes, category and description."),
    ("What you check", "Every product claim (load rating, waterproof, food-safe) against the supplier's specification; brand voice; a separate French description if you sell in Quebec."),
    ("Limits", "Validated in specific languages, including English and Canadian French; Shopify receives marketing text in the primary language only; quality depends on filling in item attributes first."),
    ("Time (estimate)", "Ten to fifteen minutes saved per item description. A planning estimate.")])

UC4 = uc(4, "Preparing collections calls", "Coastline Supply", "Summarize", "production-ready preview", [
    ("Who and when", "The accounts receivable clerk, before the weekly round of overdue-account calls."),
    ("Steps", "<ol><li>Open the customer card; expand the Summary part at the top of the FactBox pane.</li>"
              "<li>Read the two or three points; follow the inline links to the details you need.</li>"
              "<li>Copy the summary into your call notes if useful; the paste includes a link back to the record.</li></ol>"),
    ("What you get", "A short summary built from the record's fields, its FactBoxes and related statistics, limited to data you can already access."),
    ("What you check", "Balances and overdue amounts against Customer Ledger Entries before you quote them to the customer."),
    ("Limits", "Validated in specific languages, including English and Canadian French; a summary, not an analysis; summaries about people may be limited."),
    ("Time (estimate)", "One to two minutes per account. A planning estimate.")])

UC5 = uc(5, "The owner's weekly questions", "Coastline Supply", "Analysis assist", "generally available since October 2025 (enhanced release)", [
    ("Who and when", "The owner and the controller, every Monday."),
    ("Steps", "<ol><li>Open a list such as Items, Customers or Customer Ledger Entries and choose <b>Copilot &gt; Analyze list</b>.</li>"
              "<li>Describe the view you want; refine with <b>Adjust</b>, or step back with <b>&lt; Back</b>.</li>"
              "<li>Select <b>Keep it</b> to save the analysis tab for next week.</li></ol>"),
    ("Example prompts", "Microsoft's own examples on the Items list: <code>Show low-stock items by category</code> · <code>Show total quantity per type per UoM</code> · <code>group items by vendor's country/region</code>. Coastline's: <code>Show remaining amount by customer, largest first</code> on Customer Ledger Entries."),
    ("What you get", "A grouped, filtered and totalled analysis view, including fields from related tables when you name them."),
    ("What you check", "Totals against a standard report the first few times; filters Copilot added that you did not ask for."),
    ("Limits", "Uses fields on the page or related pages only; an admin activates Analyze list and grants analysis-mode permission."),
    ("Time (estimate)", "Ten to twenty minutes saved per question that used to need an Excel export. A planning estimate.")])

UC6 = uc(6, "The planner's morning questions", "Harbourline Fabrication", "Analysis assist and Microsoft Copilot", "analysis assist generally available; Microsoft Copilot production-ready preview", [
    ("Who and when", "The production planner, every morning before the shop meeting."),
    ("Steps", "<ol><li>Open Released Production Orders, choose <b>Copilot &gt; Analyze list</b>, and ask for the view.</li>"
              "<li>For a quick look-up, open Microsoft Copilot from the Copilot button and ask in plain language; select a citation to jump to the record.</li></ol>"),
    ("Example prompts", "Analysis assist: <code>Group released production orders by due date and item</code>. Microsoft Copilot: <code>Show released production orders due this week</code>."),
    ("What you get", "A saved view of the week's work and quick answers with links to the orders."),
    ("What you check", "Due dates against the planning worksheet; capacity on the welding bay, which neither Copilot nor MRP checks."),
    ("Limits", "Microsoft Copilot is read-only and cannot change records. The plan itself still comes from MPS and MRP, which assume infinite capacity and are not AI features."),
    ("Time (estimate)", "Fifteen minutes a day saved on preparing the shop meeting. A planning estimate.")])

UC7 = uc(7, "Finding a substitute when a component is short", "Harbourline Fabrication", "Suggest item substitutions", "production-ready preview", [
    ("Who and when", "The buyer, with engineering, when a supplier is out of a fastener, bracket or bar size."),
    ("Steps", "<ol><li>Open the item, choose <b>Substitutions</b>, and on the Item Substitution Entry page choose <b>Suggest with Copilot</b>.</li>"
              "<li>Review the suggestions and keep the ones engineering approves.</li></ol>"),
    ("What you get", "Similar items already in your database, found from item descriptions, item references and attributes."),
    ("What you check", "Grade, finish, dimensions and any certification with engineering before anything is substituted on a production order."),
    ("Limits", "Suggests from items you already have; it does not know your customer's specification."),
    ("Time (estimate)", "Ten minutes saved per search. A planning estimate.")])

UC8 = uc(8, "Weekly output and scrap by work centre", "Harbourline Fabrication", "Analysis assist", "generally available since October 2025 (enhanced release)", [
    ("Who and when", "The production manager, every Friday, before the weekly operations review."),
    ("Steps", "<ol><li>Open Capacity Ledger Entries (or Item Ledger Entries for output by item) and choose <b>Copilot &gt; Analyze list</b>.</li>"
              "<li>Ask for the view; refine with <b>Adjust</b>, then <b>Keep it</b> so the tab is ready next week.</li></ol>"),
    ("Example prompts", "Harbourline's: <code>Show output quantity and scrap quantity by work center, by month</code> · <code>Show scrap quantity by item, largest first</code>."),
    ("What you get", "A saved view of output and scrap by work centre without an Excel export, as good as the output and scrap your operators post."),
    ("What you check", "Totals against the posted output journal the first few times; work centres with no postings, which usually mean output was not reported."),
    ("Limits", "Uses fields on the page or related pages only; it reports what was posted and does not measure machine time or OEE."),
    ("Time (estimate)", "Twenty to thirty minutes saved per weekly review. A planning estimate.")])

UC9 = uc(9, "How-to questions and quick look-ups in the shop office", "Harbourline Fabrication", "Microsoft Copilot", "production-ready preview", [
    ("Who and when", "The shop office administrator and new staff, any time."),
    ("Steps", "<ol><li>Select the Copilot button near the top right of the page.</li><li>Ask a how-to question or ask to see records; select a citation to open the page.</li></ol>"),
    ("Example prompts", "Microsoft's examples: <code>How do I release a sales order?</code> · <code>Show the latest invoices</code>. Harbourline's: <code>How do I post output for a production order?</code>"),
    ("What you get", "Step-by-step help and lists of records with links."),
    ("What you check", "Counts and totals in answers; Microsoft Copilot is for finding and explaining, not reporting."),
    ("Limits", "Read-only; cannot invoke Business Central agents; using it with Microsoft 365 work data needs a Microsoft Copilot licence."),
    ("Time (estimate)", "Most valuable in a new employee's first months. A planning estimate.")])

UC10 = uc(10, "Two features to leave for later", "Both companies", "Autofill and number series suggestions", "production-ready preview", [
    ("Autofill", "Suggests values for blank editable fields on the FastTab you are on, on card and document pages. With Bing search enabled it can also use the web, but only from update 26.4, starting in sandbox environments. Microsoft labels it a production-ready preview. We would still wait: master data such as vendor and item cards is where a plausible wrong value does the most damage, and the time saved is small."),
    ("Number series suggestions", "Proposes prefixes, formats and lengths for document and record numbering. Useful once, during setup or when adding a company, not in daily work.")])

PROMPTS = f.table(
    ["Where", "Feature", "Prompt", "Who"],
    [["Items", "Analysis assist", "Show low-stock items by category", "Purchasing"],
     ["Items", "Analysis assist", "group items by vendor's country/region", "Purchasing (tariff exposure)"],
     ["Customer Ledger Entries", "Analysis assist", "Show remaining amount by customer, largest first", "Controller"],
     ["Released Production Orders", "Analysis assist", "Group released production orders by due date and item", "Planner"],
     ["Sales quote", "Sales line suggestions", "Get products from order 103031", "Inside sales"],
     ["Sales quote", "Sales line suggestions", "Need products from last invoice in August", "Inside sales"],
     ["Sales quote", "Sales line suggestions", "Paste the customer's email text", "Inside sales"],
     ["Any page", "Microsoft Copilot", "Show released production orders due this week", "Planner"],
     ["Any page", "Microsoft Copilot", "How do I post output for a production order?", "Shop office"],
     ["Any page", "Microsoft Copilot", "Show the latest invoices", "Anyone"]],
    "A starter prompt library for both companies", num_cols=[],
    foot="Microsoft's documented examples: analysis assist " + cite("analysis_doc") + ", sales line suggestions " + cite("sls_faq")
         + ", Microsoft Copilot " + cite("chat") + ". The rest are Chmltech's examples written in the same style.")

ADMIN = f.table(
    ["Capability to activate", "Used in", "Also needed"],
    [["Bank account reconciliation", "Use case 1", "Users who know standard bank reconciliation"],
     ["Sales Line Suggestions", "Use case 2", "Good item descriptions"],
     ["Marketing text suggestions", "Use case 3", "Item attributes filled in; Shopify connector with Sync Item Marketing Text"],
     ["Summarize", "Use case 4", "Users with access to the records"],
     ["Analyze list", "Use cases 5, 6 and 8", "Permission to use analysis mode"],
     ["Create product information", "Use case 7", "An engineering sign-off rule for substitutes"],
     ["Chat (Microsoft Copilot)", "Use cases 6 and 9", "Permission to use it"]],
    "What the administrator switches on in the Copilot & agent capabilities page", num_cols=[],
    foot="Sources: " + cite("bank_copilot", "sls_doc", "mkt_text", "summarize", "analysis_doc", "item_subst", "chat") + ".")

SCRIPT = """
const presets={coast:{bank:6,quotes:300,qmin:3,aq:40,amin:15,rate:45},harb:{bank:4,quotes:0,qmin:2,aq:80,amin:12,rate:50}};
function update(){const h=val('bank')+val('quotes')*val('qmin')/60+val('aq')*val('amin')/60, w=val('rate');
 put('o_h',Math.round(h)+' h','');put('o_cad',fmt.money0(h*w),'');put('o_fte',(h/140*100).toFixed(0)+'%','');}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("bank", "Bank reconciliation hours saved per month", 0, 20, 1, 6)
          + slider("quotes", "Quotes built from emails per month", 0, 600, 10, 300)
          + slider("qmin", "Minutes saved per quote", 0, 10, 0.5, 3)
          + slider("aq", "Analysis questions per month", 0, 150, 5, 40)
          + slider("amin", "Minutes saved per question", 0, 30, 1, 15)
          + slider("rate", "Loaded labour cost (CAD per hour)", 25, 90, 1, 45))
    out = (kpi("o_h", "Hours freed per month") + kpi("o_cad", "Value of that time (CAD per month)", "only if the time is used elsewhere")
           + kpi("o_fte", "Share of one full-time person", "at 140 hours a month"))
    return calc("What Copilot could free up in your month", "Load an example, then use your own volumes. The defaults are planning estimates, not measured results.",
                [("coast", "Coastline (distributor)"), ("harb", "Harbourline (manufacturer)")], sl, out)


BODY = f"""{UC_CSS}
<p class="lead">Copilot comes with every Business Central online licence, so the question is not whether to buy it but which
features to put to work, by whom, and with what checks (Microsoft notes that fair-use limits or pricing could be added later) {cite("copilot_over")}.
This part skips the demo and goes straight to production use: ten use cases at two fictional Vancouver companies, Coastline
Supply, a 30-person distributor, and Harbourline Fabrication, a 40-person metal fabricator. Each one gives the steps in Business
Central, example prompts, what Copilot returns, what a person must still check, the limits, and a time estimate.</p>

<h2 id="what">Copilot is an assistant, not an agent</h2>
<p>In Business Central, Copilot features work when a person starts them: you ask, it suggests, you decide {cite("ai_in_bc")}.
That is the difference from the agents in {plink(4)}, which pick up work on their own. The pricing follows the same split: base
Copilot features are included with the Business Central licence at no extra cost {cite("copilot_over")}, while the agents draw paid
Copilot Credits {cite("ms_price")}.</p>
<p>Several features carry Microsoft's label "production-ready preview". That means you can use them in production, but they are
subject to supplemental terms of use and may change {cite("sls_faq")}. Today almost every built-in Copilot feature in Business
Central carries that label, so the label alone does not settle whether to switch a feature on. The deciding questions are who
checks the output and what happens if it is wrong. The cards below give each feature's status as Microsoft labels it today.</p>
{f.figure(fig_map(), "The ten use cases by company and by part of the business. Bank reconciliation pays off in both; the distributor gains most in sales, the manufacturer in purchasing, planning questions and shop-floor reporting.")}

<h2 id="coastline">Five use cases at Coastline Supply</h2>
<p>Coastline's day is orders in, goods out and cash to collect. Its biggest Copilot wins are in finance and sales.</p>
{UC1}
<p>Two facts make use case 1 dependable. Copilot runs only after Business Central's standard Match Automatically has done the
easy lines, then proposes matches for what is left, and nothing is saved until you keep it
{cite("bank_copilot")}. For lines that match nothing, it proposes G/L accounts by comparing the bank text with account names (Microsoft's
example maps "Fuel Stop 24" to Transportation), and saving a proposal stores the mapping for future matching {cite("bank_copilot")}.
The how-to page's title still carries a preview tag, but Microsoft's release plan lists general availability in October 2024
{cite("bank_copilot", "bank_rec")}.</p>
{UC2}
<p>Sales line suggestions fills only item lines: the item number, unit of measure and quantity, converting quantities to the
sales unit of measure; Microsoft says the variant code isn't currently supported {cite("sls_faq")}. It can search sales orders,
blanket sales orders, quotes and invoices, posted invoices and
posted shipments, works best in English, and when you attach a file Copilot first works out its format, such as separators and
which columns hold the product and quantity {cite("sls_faq")}. The feature is a production-ready preview {cite("sls_faq")}, and an
administrator must activate it {cite("sls_doc")}.</p>
{UC3}
<p>Drafts draw on the
item's attributes, category and description, with your choice of tone, format and emphasis {cite("mkt_text", "mkt_train")}, and the
text can be published with the item to Shopify {cite("mkt_text")}. Marketing text is supported in English and Canadian French
{cite("region")}, but the Shopify connector syncs it for the primary language only {cite("shop_sync")}, so a bilingual store still needs a
plan for its second language.</p>
{UC4}
<p>Summaries appear at the top of the FactBox pane on most cards and documents, typically as two or three points, and Copilot
can only use data the user can already access {cite("summarize", "summ_faq")}. Microsoft validates the feature in specific languages,
including English and Canadian French {cite("region")}, and labels it a production-ready preview {cite("summarize", "summ_faq")}.</p>
{UC5}
<p>Analysis assist turns a sentence into an analysis view with grouping, pivots, filters and totals, and can add fields from
related tables, working best when you name the related table {cite("analysis_doc")}. It can only use fields on the current page
or related pages, and an administrator must activate the Analyze list capability and grant analysis-mode permission
{cite("analysis_doc")}. Microsoft's enhanced version became generally available in October 2025 {cite("analysis")}.</p>

<h2 id="harbourline">Five use cases at Harbourline Fabrication</h2>
<p>Harbourline's day is quotes, materials and shop capacity. Copilot does less for it than for Coastline, and it is worth being
clear about why: Business Central's Copilot features today are mostly in finance, sales and purchasing, and Microsoft's overview of
Copilot in Business Central lists no feature specific to production; the only inventory-area feature it lists is greenhouse-gas
emission suggestions for sustainability journals {cite("ai_in_bc")}. The manufacturer's gains come from asking better
questions of its data and from purchasing, not from AI planning.</p>
{UC6}
<p>Microsoft Copilot replaced the earlier chat in version 29. It answers questions about your data, links to the records it cites
and explains how to do tasks; it is read-only and is labelled a production-ready preview {cite("chat")}. For planning, the MPS
and MRP runs in the planning worksheet assume infinite capacity {cite("mrp")}, and the planning system has no built-in capacity
levelling or fine scheduling {cite("plan_concepts")}. Copilot can tell the planner what is due; it cannot tell the planner whether
the welding bay can do it.</p>
{UC7}
<p>Item substitution suggestions search your existing items for similar ones, using descriptions, item references and attributes,
and add them on the Item Substitution Entry page; an administrator activates the Create product information capability, and the
feature is a production-ready preview available in all supported countries
{cite("item_subst")}.</p>
{UC8}
<p>Use case 8 is the same analysis assist as use cases 5 and 6, pointed at shop-floor postings {cite("analysis_doc")}. It is only as
good as the output and scrap your operators post, which makes it a useful nudge towards posting them on time. One feature we have
left out: Copilot matching of e-invoices to purchase order lines. Microsoft has deprecated that Copilot capability and replaced it with
the Payables Agent, although the actions still work in current versions {cite("edoc_faq")}. Supplier invoices belong in {plink(4)}.</p>
{UC9}
<p>Microsoft Copilot cannot invoke Business Central agents, and access to Microsoft 365 work data such as meetings, emails and
files needs a Microsoft Copilot licence {cite("chat")}.</p>
{UC10}
<p>Number series suggestions propose prefixes, formats and lengths for numbering documents and records {cite("ai_in_bc")}.
Autofill suggests values for blank fields on card and document pages and is labelled a production-ready preview
{cite("autofill_faq")}; we leave it for later because of where it works, on master data, not because of its label.</p>

<h2 id="prompts">A starter prompt library</h2>
{PROMPTS}
<p>Two habits make prompts work better. Name the field or the related table you mean ("vendor's country/region", not "where it
comes from"), and ask for one view at a time. If Copilot cannot match a word to a field, it asks you to rephrase
{cite("analysis_doc")}.</p>

{callout("Check before you trust", "<p>Microsoft's own notes warn that AI-generated content might be incorrect " + cite("analysis") + ". Treat Copilot output on numbers as a draft: a reconciliation still needs a person to accept matches, and an analysis view should be spot-checked against a standard report the first few times.</p>", "warn")}

<h2 id="estimate">What it could free up</h2>
{calculator()}
<p>With Coastline's planning estimates the calculator shows about 31 hours a month; with Harbourline's, about 20. Both are
estimates to test against your own measurements, not promises. The hours only become savings if the controller, inside sales
and the planner spend them on work that was not getting done. The calculator covers only the three use cases with the most volume
(bank reconciliation, quotes from emails, and analysis questions, including the planner's and production manager's views); 140 hours
is about 32 hours a week less holidays. Harbourline's preset has no email quotes, because its quotes start from drawings, not
product lists.</p>

<h2 id="admin">Admin setup</h2>
{ADMIN}
<p>Switch features on for the named users who will use them first, not for everyone. Each feature you activate is one more thing
to explain and support.</p>

<h2 id="canada">What happens to your data in Canada</h2>
{f.figure(fig_data(), "Copilot data path for a Business Central environment hosted in Canada, as Microsoft's data-movement page described it in November 2026. Microsoft Copilot (version 29 and later) falls under Microsoft 365 residency terms instead.")}
<p>For environments in Canada Central or Canada East, Microsoft lists the Azure OpenAI Service used by Copilot in the United
States and requires consent for that data movement; the toggle is on by default, and switching it off makes Copilot features
unavailable {cite("data_move")}. Microsoft's page also says it does not cover the newer Microsoft Copilot in version 29 and later,
which has its own data residency commitments {cite("data_move")}. Feature and language availability also varies by country version
{cite("region")}.</p>
<p>Microsoft announced in November 2025 that it would offer in-country processing of Microsoft 365 Copilot interactions in more
countries; an April 2026 update to that announcement moved Canada to 2027 {cite("m365_incountry")}. As of December 2026, Business
Central's own data-movement page still lists the US for the built-in Copilot features in Canadian environments {cite("data_move")}.
Recheck both with each update.</p>
<p>For many SMEs this is a manageable decision, but it is a privacy decision, not just a setting. Check your privacy notice,
customer contracts and any sector rules. If you hold personal information about people in Quebec, the province's private-sector
privacy law requires a privacy impact assessment before that information is communicated outside Quebec, including to a service
provider {cite("law25")}. A Business Central environment hosted in Toronto is already outside Quebec, so the assessment covers
Business Central online itself, not only Copilot's US processing. Record the decision and
the reasons. This is not legal advice; confirm with your privacy adviser.</p>

<h2 id="rollout">A practical rollout order</h2>
<ol>
<li><b>Month one:</b> bank reconciliation assist for the controller and analysis assist for the owner, the planner and the production manager. Both are low
risk and easy to check.</li>
<li><b>Month two:</b> summaries for collections and sales line suggestions for inside sales, after item descriptions are tidied.</li>
<li><b>Month three:</b> marketing text for new items, Microsoft Copilot for how-to questions, and item substitutions at the manufacturer.</li>
<li><b>Later:</b> the Payables Agent ({plink(4)}) for supplier invoices; autofill once you have clean master-data rules.</li>
</ol>

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Copilot features are included with the licence; put them to work by role, with a named check for each.</li>
<li>Bank reconciliation assist and analysis assist pay off at both a distributor and a manufacturer.</li>
<li>At a distributor, sales line suggestions, summaries and marketing text save time in sales; at a manufacturer, Copilot helps with questions, shop-floor reporting and purchasing, not with planning capacity.</li>
<li>Read each feature's status, but decide on the check, not the label: most features are production-ready previews, usable under supplemental terms.</li>
<li>In Canadian environments, the built-in Copilot features are processed in the United States unless you switch data movement off; Microsoft Copilot (version 29 and later) follows separate Microsoft 365 terms. Check both, then decide and record it.</li>
</ul>
<p>Next, {plink(4)} moves from assistants to agents: the Sales Order Agent and Payables Agent in depth, from setup to exceptions,
security and cost.</p>
"""
