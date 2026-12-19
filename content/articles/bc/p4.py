"""Business Central series, Part 4: agents that take orders and pay bills (Sales Order, Payables, Expense agents; cost per task;
before/after swim lanes; agent cost calculator)."""
from bcommon import (Fig, callout, plink, cite, slider, calc, kpi, swimlane, svg_open, legend, C, txt, rect, line, box, defs, path)

SLUG = "business-central-agents-sales-order-and-payables"
TITLE = "Business Central Agents in Depth: Setting Up, Supervising and Paying for the Sales Order and Payables Agents"
DESC = ("How the Sales Order, Payables and Expense agents in Business Central work, what a task costs in Copilot Credits from "
        "2027, and how to test them.")
TAGS = ["Business Central", "Payables Agent", "Sales Order Agent", "Expense Agent", "AI agents", "Copilot Credits", "accounts payable automation"]
READ = 22

f = Fig()
SWIM = {}   # name -> svg (exported as PNG by bc_articles.py)


def key():
    s = svg_open(760, 22, "Legend for the swim lanes")
    lg, _ = legend([("#ffffff", C["navy"], "Person, manual"), ("#e6f4f1", C["teal"], "Agent"),
                    ("#fff7e6", C["amber"], "Person reviews or approves"), ("#eef3fb", C["blue"], "Business Central")], 4, 16)
    return s + lg + "</svg>"


def p2p_before():
    return swimlane("p4a", "Procure to pay before: vendor invoices keyed by hand",
                    ["Vendor", "AP clerk", "Approver", "Business|Central"],
                    {"v": (0, 0, "Emails PDF|invoice", ""), "a1": (1, 1, "Downloads|PDF, finds|vendor", ""),
                     "a2": (1, 2, "Keys header|and lines", ""), "a3": (1, 3, "Checks PO|and receipt|by hand", ""),
                     "ap": (2, 4, "Approves in|workflow", "human"), "bc": (3, 5, "Invoice|posted", "sys")},
                    [("v", "a1", ""), ("a1", "a2", ""), ("a2", "a3", ""), ("a3", "ap", ""), ("ap", "bc", "")], cols=6)


def p2p_after():
    return swimlane("p4b", "Procure to pay after: the Payables Agent drafts, people review, approve and post",
                    ["Vendor", "Payables|Agent", "AP clerk", "Approver", "Business|Central"],
                    {"v": (0, 0, "Emails PDF|to usual AP|address", ""), "f": (2, 1, "Forwards PDF|to agent's|mailbox", ""),
                     "g": (1, 2, "Reads PDF,|drafts invoice,|matches PO", "ai"), "r": (2, 3, "Reviews draft;|agent finalizes|unposted inv.", "human"),
                     "ap": (3, 4, "Approves in|workflow", "human"), "bc": (4, 5, "Invoice|posted by|staff", "sys")},
                    [("v", "f", ""), ("f", "g", ""), ("g", "r", ""), ("r", "ap", ""), ("ap", "bc", "")], cols=6)


def o2c_before():
    return swimlane("p4c", "Order to cash before: order emails retyped as quotes and orders",
                    ["Customer", "Inside|sales", "Business|Central"],
                    {"c1": (0, 0, "Emails order|request", ""), "s1": (1, 1, "Reads email,|checks stock", ""),
                     "s2": (1, 2, "Keys quote,|emails PDF", ""), "c2": (0, 3, "Confirms|by email", ""),
                     "s3": (1, 4, "Converts to|order, retypes|changes", ""), "bc": (2, 5, "Order|released", "sys")},
                    [("c1", "s1", ""), ("s1", "s2", ""), ("s2", "c2", ""), ("c2", "s3", ""), ("s3", "bc", "")], cols=6)


def o2c_after():
    return swimlane("p4d", "Order to cash after: the Sales Order Agent drafts, inside sales approves every outgoing email",
                    ["Customer", "Sales Order|Agent", "Inside|sales"],
                    {"c1": (0, 0, "Emails order|request", ""), "g1": (1, 1, "Reads email,|checks stock,|drafts quote", "ai"),
                     "r": (2, 2, "Approves|quote and|reply", "human"), "c2": (0, 3, "Confirms|by email", ""),
                     "g3": (1, 4, "Converts to|order, drafts|confirmation", "ai"), "r2": (2, 5, "Approves|email,|releases order", "human")},
                    [("c1", "g1", ""), ("g1", "r", ""), ("r", "c2", ""), ("c2", "g3", ""), ("g3", "r2", "")], cols=6)


for _n, _fn in [("p2p-before", p2p_before), ("p2p-after", p2p_after), ("o2c-before", o2c_before), ("o2c-after", o2c_after)]:
    SWIM[_n] = _fn()

AGENTS = f.table(
    ["Agent", "Status (Dec 2026)", "What it does", "Canada"],
    [["Sales Order Agent", "Generally available since November 2025", "Reads customer emails, asks follow-up questions, checks stock, drafts quotes, orders and replies; a person approves every outgoing email", "Yes"],
     ["Payables Agent", "Generally available since November 2025", "Turns PDF vendor invoices into draft purchase invoices, with PO line matching; it never posts", "Yes, since January 2026"],
     ["Expense Agent", "Preview", "Turns receipts into expense entries and applies approval policies", "Listed for all countries; English (Canada) supported"]],
    "The three built-in Business Central agents", num_cols=[],
    foot="Sources: Microsoft Learn update 26.0, release plans and agent overviews " + cite("soa_ga", "soa_page", "pa_plan", "pa_canada", "ai_in_bc", "region") + ".")

NOW = f.table(
    ["Agent step", "Copilot Credits (to December 2026)"],
    [["Sales Order Agent: analyze an incoming email", "2"],
     ["Sales Order Agent: read an attachment with sales data (2 if none is found)", "5"],
     ["Sales Order Agent: check availability; create or update a quote; create or update an order", "5 each"],
     ["Sales Order Agent: write the reply email", "2"],
     ["Payables Agent: process an invoice", "50"],
     ["Payables Agent: each invoice line", "5"],
     ["Expense Agent: process an expense; apply an approval policy", "25; 15"]],
    "Fixed credits per action under the current billing table", num_cols=[1],
    foot="Source: Microsoft Learn, consumption billing for agent capabilities " + cite("billing") + ".")

NEXT = f.table(
    ["Agent", "Light task", "Medium task", "Heavy task", "Heavy task at US$0.01/credit"],
    [["Payables Agent (per invoice)", "70\u201375", "75\u2013150", "150\u2013300", "US$1.50\u20133.00"],
     ["Sales Order Agent (per request)", "30\u201350", "50\u2013120", "120\u2013250", "US$1.20\u20132.50"],
     ["Expense Agent (per expense)", "10\u201315", "15\u201320", "25\u201330", "US$0.25\u20130.30"]],
    "Estimated Copilot Credits per task from January 2027, when billing moves to task complexity", num_cols=[1, 2, 3, 4],
    foot="Credit ranges: Microsoft licensing update of 3 December 2026 " + cite("lic_news") + ". Price per credit: pay-as-you-go " + cite("cs_lic") + ".")

CHECK = f.table(
    ["Before you switch an agent on", "Why it matters"],
    [["Clean vendor and customer master data (names, emails, tax and payment terms)", "Agents identify the vendor or customer first; duplicates create wrong drafts"],
     ["Purchase orders for most spend; items with clear descriptions and units", "PO matching and stock checks depend on them"],
     ["A dedicated mailbox per agent; for the Payables Agent, internal-only and worked only from Business Central", "Keeps junk out, lets a person see each invoice first and gives a clean audit trail"],
     ["Named supervisors with time set aside to review", "Agents prepare; people still approve"],
     ["Billing set up in the Business Central admin center, with a capacity notification or Azure budget", "Without billing the agent does not run; without a budget, costs are unwatched"],
     ["For the Payables Agent, the free trial first; then a test company or sandbox with last month's real emails", "Measures the exception rate before it touches production"]],
    "Readiness checklist for the Sales Order and Payables agents", num_cols=[])

SCRIPT = """
const presets={coast:{inv:900,man:8,rev:2.5,exc:15,cr:110,rate:45,fx:1.44},small:{inv:150,man:6,rev:3,exc:20,cr:90,rate:40,fx:1.44},heavy:{inv:600,man:15,rev:4,exc:25,cr:220,rate:50,fx:1.44}};
function update(){const n=val('inv'),m=val('man'),r=val('rev'),e=val('exc')/100,c=val('cr'),w=val('rate'),fx=val('fx');
 const credit=n*c*0.01*fx, now=n*m/60*w, after=n*(r+e*m)/60*w, net=now-after-credit, hrs=n*(m-r-e*m)/60;
 put('o_cred',fmt.money0(credit),'');put('o_lab',fmt.money0(now-after),'');
 put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');put('o_hrs',Math.round(hrs)+' h',hrs>0?'good':'bad');}
wireCalc(update,presets);
"""


def calculator():
    sl = (slider("inv", "Invoices per month", 50, 3000, 50, 900)
          + slider("man", "Manual minutes per invoice today", 2, 20, 0.5, 8)
          + slider("rev", "Review minutes per agent draft", 0.5, 10, 0.5, 2.5)
          + slider("exc", "Drafts needing full manual handling", 0, 50, 1, 15, "%")
          + slider("cr", "Copilot Credits per invoice", 70, 300, 5, 110)
          + slider("rate", "Loaded AP labour cost (CAD per hour)", 25, 90, 1, 45)
          + slider("fx", "CAD per US dollar", 1.30, 1.55, 0.01, 1.44))
    out = (kpi("o_cred", "Agent credits per month (CAD)", "credits × US$0.01 × exchange rate")
           + kpi("o_lab", "Labour cost removed per month (CAD)", "if the time is really redeployed")
           + kpi("o_net", "Net monthly saving (CAD)", "labour removed − credits")
           + kpi("o_hrs", "AP hours freed per month"))
    return calc("Payables Agent cost check", "Set your own volumes. Credits use the January 2027 ranges; pay-as-you-go price.",
                [("coast", "Coastline Supply"), ("small", "Small office, 150 invoices"), ("heavy", "Many-line invoices")], sl, out)




def fig_life():
    """Life of an agent task, from incoming email to a posted document."""
    u = "p4l"
    s = svg_open(760, 250, "Life of an agent task: email in, agent steps, needs attention, review and confirm, document ready, person posts") + defs(u)
    st = [("Email arrives in|the agent's mailbox", "#ffffff", C["navy"]), ("Agent creates a task|and works the steps", "#e6f4f1", C["teal"]),
          ("Step needs a person:|shown under Needs Attention", "#fff7e6", C["amber"]), ("Reviewer opens Review,|corrects, Confirms", "#fff7e6", C["amber"]),
          ("Draft document ready;|staff release or post", "#eef3fb", C["blue"])]
    for i, (t, fl, sc) in enumerate(st):
        x = 10 + i * 150
        s += box(x, 60, 132, 70, t, fl, sc, 11.5, "600")
        if i < 4:
            s += path([(x + 132, 95), (x + 150, 95)], u)
    s += path([(526, 130), (526, 175), (226, 175), (226, 130)], u, C["mute"], 1.3, "5 4")
    s += txt(376, 195, "Agent continues with your input", 11.5, C["mute"], "middle", italic=True)
    s += txt(10, 32, "Tasks pane: a red number on the agent icon shows how many tasks need attention", 12, C["mute"])
    s += txt(10, 238, "Agent-changed fields are also flagged on the document itself, with a Review button in the data review bar.", 11.5, C["mute"])
    return s + "</svg>"


def fig_kpi():
    """Illustrative 8-week monitoring view for the Payables Agent at Coastline."""
    W, H = 760, 320
    s = svg_open(W, H, "Illustrative eight-week monitoring of Payables Agent drafts: no edit, small fix, redone")
    data = [(52, 30, 18), (54, 29, 17), (55, 29, 16), (56, 28, 16), (64, 25, 11), (70, 22, 8), (72, 21, 7), (74, 20, 6)]
    x0, x1, top, bot = 70, 740, 40, 260
    Y = lambda v: bot - v / 100 * (bot - top)
    for v in range(0, 101, 25):
        s += line(x0, Y(v), x1, Y(v), C["light"])
        s += txt(x0 - 8, Y(v) + 4, f"{v}%", 11, C["mute"], "end")
    cols = [C["teal"], C["amber"], C["red"]]
    bw = (x1 - x0) / len(data) * 0.62
    for i, d in enumerate(data):
        cx = x0 + (i + 0.5) * (x1 - x0) / len(data)
        acc = 0
        for v, col in zip(d, cols):
            s += rect(cx - bw / 2, Y(acc + v), bw, Y(acc) - Y(acc + v), col, 0)
            acc += v
        s += txt(cx, 278, f"Week {i+1}", 11.5, C["ink"], "middle")
        s += txt(cx, Y(d[0]) + 16, f"{d[0]}%", 11.5, "#ffffff", "middle", "700")
    lg, _ = legend([(C["teal"], C["teal"], "Correct, no edit"), (C["amber"], C["amber"], "Small fix"), (C["red"], C["red"], "Redone by hand")], x0, 22, 11.5)
    s += lg
    s += txt(x0, 306, "Illustrative numbers, not measured data: vendor master data is cleaned in week 5.", 11.5, C["mute"], "start", italic=True)
    return s + "</svg>"


SOA_CFG = f.table(
    ["Setting", "What it controls", "Coastline's choice"],
    [["Mailbox", "The shared inbox the agent monitors (Exchange)", "orders@ address; reps read it but answer only through the agent's review step"],
     ["Authorized users", "Who reviews and approves the agent's work", "The two inside sales reps and the sales manager"],
     ["Permissions and profile", "Which tables the agent can use, and which pages and actions", "Defaults, reviewed with the partner"],
     ["Send quotes for confirmation / Make orders from quotes", "Quote first, or straight to an order", "Quote first for new customers"],
     ["Capable-to-promise", "Delivery dates for items not in stock, from lead times and safety lead time", "On, once lead times are set on items"],
     ["Text search language (Advanced Settings)", "Language used for item search", "English"]],
    "Sales Order Agent settings, and the choices at the distributor", num_cols=[],
    foot="Settings: Microsoft Learn " + cite("soa_page") + "; mailbox type " + cite("soa_faq") + ". Choices: illustrative.")

PA_SETUP = f.table(
    ["Step", "What to do", "Watch for"],
    [["1 Prerequisites", "Supported country version, permission to configure, a Microsoft 365 mailbox, billing in the admin center", "Sandbox only: allow HttpClient requests for the extension"],
     ["2 Permissions", "Configure access per user, or give the Configure All Agents permission; add users under Manage user access", "The agent runs as PAYABLES AG. – RUN; copy it to narrow access"],
     ["3 Mailbox", "Full Access delegation for whoever activates the agent; optional folder; one mailbox per company or one with folders", "Permissions can take a few hours to apply"],
     ["4 Language", "Set under Agent User Settings", "Supported English locales are AU, UK, US and NZ; pick one"],
     ["5 PO matching", "Set E-Document Matching Difference % and Receipt on Invoice on vendors", "Matching applies to purchase invoices only"],
     ["6 Trial", "Up to 50 invoices free, in production, before activation", "Nothing posts; review drafts. After the 50th invoice the trial ends and the agent moves to full, paid mode on its own: have billing and a budget in place, or deactivate it, before then"],
     ["7 Activate", "Turn on Active and Update (or let the trial run out)", "From now on, credits are consumed"]],
    "Setting up the Payables Agent", num_cols=[],
    foot="Source: Microsoft Learn, Set up Payables Agent " + cite("pa_setup") + ".")

EXC = f.table(
    ["Exception", "Agent", "What the reviewer does", "Fix at the source"],
    [["Sender not found as a contact", "Sales Order", "Create a contact, use another once, or update a contact's email", "Keep contact emails current"],
     ["Forwarded email", "Sales Order", "Link the right customer by hand", "Ask customers to email orders@ directly"],
     ["Item needs a variant that was not given", "Sales Order", "Ask the customer or pick the variant", "Better item descriptions and attributes"],
     ["Out of stock", "Sales Order", "Check the promised date if capable-to-promise is on", "Maintain lead times on items"],
     ["Vendor not recognized", "Payables", "Pick or create the vendor", "Clean vendor names and emails"],
     ["Invoice lines do not match the PO", "Payables", "Resolve quantity, receipt, unit or price warnings", "Receive goods before invoices arrive; agree price changes"],
     ["Invoice arrives as an image file (JPG, PNG) or another non-PDF format, or the PDF is over 5 MB or 10 pages", "Payables", "The task shows as needing attention; process it by hand, or convert it to PDF and forward it again", "Ask vendors for one PDF per invoice; scan paper invoices to PDF"],
     ["Email with more than 10 attachments", "Payables", "Skipped entirely; split it and forward again", "Ask vendors to send one invoice per email"],
     ["Possible fake invoice or bank change", "Payables", "Stop; verify with the vendor on a known number", "Bank-detail approval workflow (Part 2)"]],
    "An exceptions playbook for both agents", num_cols=[],
    foot="Agent behaviour: Microsoft Learn " + cite("soa_page", "pa_faq") + ". Fixes: Chmltech's recommendations.")

KPI_T = f.table(
    ["Measure", "Definition", "Target after three months"],
    [["No-edit rate", "Drafts confirmed with no change ÷ all drafts", "Rising week on week"],
     ["Redone rate", "Drafts the reviewer had to redo by hand ÷ all drafts", "Under 10%"],
     ["Time to draft", "Email received to draft ready", "Same day"],
     ["Review time per draft", "Minutes a reviewer spends, from a two-week sample", "Falling"],
     ["Credits per task", "Credits used ÷ tasks, from the Cost section and billing reports", "Stable or falling"],
     ["Open tasks needing attention", "Tasks under Needs Attention at end of day", "Close to zero"]],
    "Six measures to report weekly for each agent", num_cols=[],
    foot="Chmltech's recommended measures; targets are illustrative.")

ROLL = f.table(
    ["When", "Payables Agent", "Sales Order Agent"],
    [["Days 1–30", "Clean vendor master data; set up the internal mailbox and forwarding; run the 50-invoice trial; set billing, budget and notifications before the 50th invoice; measure", "Clean contact emails and item descriptions; agree review rules"],
     ["Days 31–60", "Activate for the ten largest vendors; weekly exception review", "Activate for one product line or one order desk; quote-first mode"],
     ["Days 61–90", "Extend to all PDF vendors; set capacity notifications and Azure budget", "Extend to all customers; turn on capable-to-promise once lead times are reliable"],
     ["Ongoing", "Monthly cost and exception report to the owner", "Monthly cost and exception report to the owner"]],
    "A 90-day rollout for the distributor", num_cols=[])

BODY = f"""
<p class="lead">Copilot helps a person who is already working. Agents do the work first and hand a person a draft. Business
Central now ships three ready-made agents: one takes sales orders from email, one turns vendor invoices into purchase invoices and
one handles expense receipts. As in earlier parts, we follow two fictional Vancouver companies: Coastline Supply, a 30-person
distributor with about 900 vendor invoices and 600 order emails a month, and Harbourline Fabrication, a 40-person metal fabricator
that starts with the Payables Agent only. This part goes deep on the two that matter most to SMEs: how to set them up, how people supervise
them, what goes wrong and how to fix it, how to keep them safe, and what a task costs as billing changes in January 2027.</p>

<h2 id="what">What an agent is in Business Central</h2>
<p>An agent watches a mailbox or queue, reads what arrives, takes several steps in Business Central and stops where a person
must check or approve. Industry commentary on the 2026 wave 2 release sums up the design as agents proposing and people deciding
{cite("stoneridge")}. The Payables Agent, for example, works under its own user identity, so every action it takes is recorded
against that agent user and can be traced {cite("pa_faq")}, and Microsoft added a way to stop all active tasks for a selected agent {cite("plan_feat")}.</p>
{AGENTS}

<h2 id="supervise">How people supervise an agent</h2>
{f.figure(fig_life(), "The life of an agent task. The agent works until it needs a person, waits under Needs Attention, and continues once the reviewer confirms.")}
<p>Agent work is reviewed in the Tasks pane. It lists the selected agent's tasks by status, with those needing attention at the
top; opening one shows a timeline of the steps the agent completed and the step waiting for you, and Review opens the content for
you to correct and confirm {cite("supervise")}. A red number on the agent's icon shows how many tasks need attention
{cite("supervise")}. Since 2026 there is also a dedicated pane that collects tasks from all agents in one place {cite("task_pane")},
and documents changed by an agent carry a data review bar so you can see which fields the agent set {cite("supervise")}.</p>
<p>Decide up front who supervises which agent, and give them time for it. An agent with nobody watching the Needs Attention list
simply stops moving.</p>

<h2 id="soa">The Sales Order Agent in depth</h2>
<p>The Sales Order Agent monitors a mailbox for customer requests, creates a sales quote first even when the customer asks for
an order, and converts the quote to an order when the customer confirms by email; replies go out with the document as a PDF
{cite("soa_page")}. It reached Canada as a preview in update 26.0 in spring 2025 {cite("soa_26")} and has been generally available
since November 2025 {cite("soa_ga")}. Since July 2026 a company can run several Sales Order Agents, each with its own mailbox,
folders, email signature and processing rules {cite("plan_feat", "soa_multi")}, which suits businesses with separate order desks
or brands.</p>
{SOA_CFG}
<p><b>How it finds items.</b> Item search works in three layers: an exact identifier match (item number, vendor item number,
GTIN or reference), then AI-ranked matching on attributes, then a broader search; together they cover items, variants, item
references, attributes, categories, translations and extended text; availability checks cover
quantity, location, delivery date and scheduled receipts {cite("soa_page")}. Search quality therefore depends on your item data,
and newly entered data can take up to 15 minutes to become searchable {cite("soa_page")}.</p>
<p><b>What people review.</b> Designated users review and approve every outgoing message before it is sent, such as the quote
email and PDF and the order confirmation {cite("soa_page")}; the agent also shows them the incoming request for review
{cite("soa_ga")}. When no contact matches the sender, the reviewer creates a new contact,
uses another contact once, or updates an existing contact's email {cite("soa_page")}. Reviewers can also add discounts or shipping
costs before anything goes out.</p>
<p><b>Limits.</b> The agent identifies customers only by matching the sender's address to the email on contact cards, so a
forwarded email is matched to the forwarder and must be linked by hand {cite("soa_page")}. It reads PDF, PNG and JPG
attachments {cite("soa_page")}; PDFs must be 20 MB or smaller and at most 50 pages, it handles up to 15 item lines per sales document,
and it reads email only from a shared Exchange inbox {cite("soa_faq")}. Whoever configures email monitoring needs Full Access and
Send As on that mailbox {cite("soa_faq")}. A relevance model filters out offers to sell, discount requests and attempts to get internal data
{cite("soa_page")}.</p>
{f.figure(o2c_before(), "Order to cash before the agent: inside sales reads each email, checks stock, keys the quote and retypes changes into the order. <a href=\"../assets/media/bc/part4-o2c-before.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
{f.figure(o2c_after(), "Order to cash with the Sales Order Agent: the agent reads, checks and drafts; inside sales approves the quote and reply; when the customer confirms, the agent converts the quote to an order and inside sales approves the confirmation and releases the order. <a href=\"../assets/media/bc/part4-o2c-after.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}

<h2 id="pa">The Payables Agent in depth</h2>
<p>The Payables Agent processes vendor invoices that arrive by email as PDF files {cite("pa_setup")}. It reads the PDF with Azure
Document Intelligence, identifies the vendor in Business Central and prepares a draft purchase invoice {cite("pa_plan", "pa_over")}.
It does not post: a person reviews the draft, and posting stays with your team {cite("pa_faq")}. Three 2026 additions matter for
SMEs: it became available in Canada on 9 January 2026 {cite("pa_canada")}; it gained a confidence level that shows reviewers which
suggested details in a draft to check first (January 2026); and it gained matching of invoice lines to purchase-order lines
(February 2026), where Business Central's own checks on quantity, receipt, unit and price raise the warnings
{cite("plan_w2", "pa_faq")}. It also handles vendor credit memos; PDFs over 5 MB or 10 pages, and emails with more than 10
attachments, are skipped; and any vendor the agent creates stays blocked until a person unblocks it {cite("pa_over", "pa_faq")}.</p>
{PA_SETUP}
<p>Two details in that setup are easy to miss. The setup guide lists English for Australia, the UK, the US and New Zealand as the
validated locales {cite("pa_setup")}, although Microsoft's language-availability page also lists English (Canada) {cite("region")}.
Until the two agree, pick a validated locale and test with your own invoices. And when Copilot Credits run out, the agent stops
but stays active; when credits return it processes every unread invoice email that piled up, which can use credits quickly, so
Microsoft suggests deactivating it before credits run out and clearing stale emails before reactivating {cite("pa_setup")}.</p>
<p>Microsoft recommends an internal-only shared mailbox that vendors never see and that is worked only from inside Business
Central, not opened in Outlook {cite("pa_over")}. One way to run it: vendors keep sending to your usual AP address and AP staff
forward invoices to the agent's mailbox. In our view that gives a person a first look at every invoice, which is a useful fraud
check. Companies with
several legal entities can give each its own mailbox or share one mailbox with a folder per company {cite("pa_setup")}.</p>
{f.figure(p2p_before(), "Procure to pay before the agent: every invoice is downloaded, keyed and checked by hand before approval. <a href=\"../assets/media/bc/part4-p2p-before.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
{f.figure(p2p_after(), "Procure to pay with the Payables Agent: AP forwards each invoice to the agent\u2019s internal mailbox, the agent reads and drafts, the AP clerk reviews the draft and the agent finalizes it as an unposted invoice, and the approval workflow and posting stay with your team. <a href=\"../assets/media/bc/part4-p2p-after.png\" target=\"_blank\" rel=\"noopener\">Open full size (PNG)</a>")}
{callout("Keep the approval workflow", "<p>The agent replaces keying, not control. Leave your purchase invoice approval workflow from " + plink(2, "Part 2") + " in place, and keep the vendor bank-detail approval switched on: an agent that reads email is exactly where a fake invoice would try to get in.</p>", "warn")}

<h2 id="expense">The Expense Agent</h2>
<p>The Expense Agent, still in preview, turns receipts into expense entries and checks them against policy. Staff without a
Business Central licence can submit receipts to it from the web app, by email or through Copilot chat {cite("ai_in_bc")}, which
makes it attractive for staff who are rarely at a desk, such as Harbourline's site installers. Treat it as a pilot until it is generally available in your
country version.</p>

<h2 id="exceptions">An exceptions playbook</h2>
{EXC}
<p>Every exception has two fixes: the one the reviewer makes today and the one that stops it coming back. Track which exceptions
recur; most of them point to master data, and cleaning that data is cheaper than reviewing the same problem every week.</p>

<h2 id="security">Keeping agents safe</h2>
<p>An agent that reads email is exposed to whatever arrives in that mailbox, including text written to manipulate it. Microsoft
calls this indirect (or cross-) prompt injection: instructions hidden in emails or documents that try to make an AI system do
something it should not. Its published defences combine classifiers that detect such attacks with the user's explicit consent for
risky actions; in Copilot in Outlook, for example, the person approves the text and sends the email themselves {cite("msrc_xpia")}. Business Central's agents follow the same pattern: a person
approves every message the Sales Order Agent sends, and its relevance model filters attempts to reach internal data
{cite("soa_page")}.</p>
<p>Defence in depth for an SME means five things:</p>
<ol>
<li><b>Narrow the agent's permissions.</b> The agent's permission sets and profile limit what it can see and do
{cite("soa_page", "pa_setup")}; copy and narrow them rather than widening a person's.</li>
<li><b>Keep the Payables Agent's mailbox internal</b>, with AP forwarding invoices from known vendors {cite("pa_over")}.</li>
<li><b>Keep the bank-detail approval workflow on</b> and verify every bank change by phone on a number already on file.</li>
<li><b>Filter email before it arrives.</b> Microsoft Defender for Office 365 is previewing a feature (public preview since July
2026) that detects emails carrying prompt injection and quarantines them before delivery; for eligible customers it is on by
default {cite("defender_pi")}. Check with your partner whether your plan qualifies.</li>
<li><b>Review the agent's work weekly</b> using the measures below; a sudden change in what the agent does is a signal.</li>
</ol>

<h2 id="cost">What a task costs</h2>
<p>Agents are not part of the bundled Copilot features: they draw Copilot Credits {cite("billing")}, bought either pay-as-you-go
at US$0.01 per credit, billed monthly in arrears, or in capacity packs of 25,000 credits a month for US$200 per pack, billed
annually, with unused credits not rolling over {cite("cs_lic")}. A third option, a one-year pre-purchase plan paid upfront, earns a
discount {cite("cs_lic")}. Until now each agent step has used a fixed number of credits:</p>
{NOW}
<p>That changes in January 2027. Microsoft announced on 3 December 2026 that Business Central agents will draw credits according
to how complex each task is, with Payables, Sales Order and Expense agents in the first group {cite("lic_news")}. Its estimates:</p>
{NEXT}
<p>A simple invoice of one or two lines from a known vendor with no PO to match sits at the light end; long invoices, several
POs, missing PO numbers or competing item matches push it to the heavy end {cite("lic_news")}. Clean data therefore lowers the bill
as well as the review time. Billing is linked in the Business Central admin center {cite("billing")}, and administrators can get a
notification as prepaid capacity runs low and set pay-as-you-go budgets in Azure Cost Management {cite("billing", "cc_packs")}: set
both before the first agent goes live.</p>
<p><b>Packs or pay-as-you-go?</b> Suppose Coastline runs both agents: 900 invoices at about 110 credits and 600 order emails at
about 60 credits, roughly 135,000 credits a month. Pay-as-you-go costs about US$1,350 a month. Five capacity packs (125,000
credits, US$1,000) plus 10,000 pay-as-you-go credits (US$100) cost about US$1,100. Packs are cheaper only when you use most of
them every month, because unused credits are lost, and a pack commits you for a year. Start on pay-as-you-go, measure three months,
then size packs to your steady volume.</p>

<h3 id="calc">Check the numbers for your own invoices</h3>
{calculator()}
<p>With Coastline's settings (900 invoices a month, 8 minutes each by hand, 2.5 minutes to review a draft, 15% needing full
handling, 110 credits per invoice), credits cost about CAD 1,426 a month and about 65 hours of AP time are freed. On paper that is
CAD 2,903 of labour against CAD 1,426 of credits, a net CAD 1,477 a month. The calculator counts a draft that needs full handling
as review time plus the full manual time, and prices credits at pay-as-you-go; a fully used capacity pack is about 20% cheaper. The exchange rate (1.44) is assumed for December 2026, and the calculator leaves
out licences and partner setup. Coastline's 15% full handling is a first-month assumption; the weekly target below is under 10%.
Whether that is a saving depends on what those hours do next. If nobody's work changes, the agent is a cost; if the AP clerk takes
on collections or vendor statement reconciliation, it pays. Try the small-office example: at 150 invoices a month at 90 credits
each, the agent roughly breaks even (about CAD 14 a month below zero), so the case rests on volume and on the hours being put to
other work.</p>

<h2 id="measure">What to measure every week</h2>
{KPI_T}
{f.figure(fig_kpi(), "An illustrative weekly view of Payables Agent drafts at Coastline (fictional example). The redone share barely moves until vendor master data is cleaned in week 5, then falls week by week.")}

<h2 id="ready">Before you switch an agent on</h2>
{CHECK}
<p>For the Payables Agent, start with Microsoft's free trial mode: the first 50 invoices are processed free, after which the agent
moves to paid mode on its own {cite("pa_setup")}. Then test
in a test company or sandbox, where your setup supports it, with last month's real emails and count three things: drafts correct
with no edit, drafts needing a small fix, and drafts that had to be redone. That exception rate is the number that decides the
business case, and it is mostly in your control through data quality.</p>
{ROLL}
<p>Harbourline follows the same plan for the Payables Agent, starting with its two steel suppliers, which send most of its
invoices, and leaves the Sales Order Agent aside: its custom, engineered orders need an estimator, not an email parser.</p>

<h2 id="takeaways">Key takeaways</h2>
<ul>
<li>Business Central's agents prepare quotes, orders, purchase invoices and expenses; people review, approve and post.</li>
<li>The Sales Order and Payables agents are generally available and work in Canada; the Expense Agent is in preview.</li>
<li>Set up with narrow permissions, an internal mailbox for invoices, named supervisors and the 50-invoice trial.</li>
<li>Run an exceptions playbook and fix recurring exceptions at the source, usually master data.</li>
<li>From January 2027 an agent task costs about 10 to 300 credits depending on the agent and complexity, roughly US$0.10 to US$3.00 pay-as-you-go; start on pay-as-you-go, then size capacity packs.</li>
<li>Measure no-edit rate, redone rate and credits per task every week.</li>
</ul>
<p>Next, Part 5 builds five Power Automate flows around Business Central, from purchase order approvals in Teams to a Monday overdue receivables digest.</p>
"""
