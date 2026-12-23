"""AI Readiness series, Part 7: a one-page, one-hour risk check for a single AI use case (pre-mortem, ratings, controls, law pointers, stop conditions)."""
from aircommon import Fig, callout, plink, cite, svg_open, txt, rect, line, circle, C, CASE

TITLE = "Before You Commit: A Risk Check for Your Chosen AI Use Case"
DESC = "A one-hour, one-page AI risk check for small businesses: pre-mortem, risk ratings, human approval, Canadian privacy law and pilot stop conditions."
TAGS = ["AI risk assessment", "AI readiness", "pre-mortem", "human in the loop", "prompt injection", "PIPEDA", "Quebec Law 25", "AI pilot"]

SRC = {
    "klein": ("Gary Klein, Psychology Today: The Pre-Mortem Method (14 January 2021)",
              "https://www.psychologytoday.com/ie/blog/seeing-what-others-dont/202101/the-pre-mortem-method"),
    "owasp01": ("OWASP Gen AI Security Project: LLM01:2025 Prompt Injection (2025)",
                "https://genai.owasp.org/llmrisk/llm01-prompt-injection/"),
    "cccs10": ("Canadian Centre for Cyber Security: Top 10 artificial intelligence security actions, a primer, ITSAP.10.049 (May 2026)",
               "https://cyber.gc.ca/en/guidance/top-10-artificial-intelligence-security-actions-primer-itsap10049"),
    "rcmp_bec": ("RCMP: Business email compromise (modified 6 November 2025)",
                 "https://rcmp.ca/en/federal-policing/cybercrime/cyber-features/business-email-compromise"),
    "cafc_h1": ("Canadian Anti-Fraud Centre: Fraud trends, first 6 months of 2026 (August 2026)",
                "https://antifraudcentre-centreantifraude.ca/features-vedette/2026/08/fraud-trends-tendances-matiere-fraude-eng.htm"),
    "opc_brief": ("Office of the Privacy Commissioner of Canada: PIPEDA requirements in brief",
                  "https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda_brief/"),
    "opc_breach": ("Office of the Privacy Commissioner of Canada: What you need to know about mandatory reporting of breaches of security safeguards",
                   "https://www.priv.gc.ca/en/privacy-topics/privacy-for-businesses/privacy-breaches-at-your-business/gd_pb_201810/"),
    "oipc_pipa": ("Office of the Information and Privacy Commissioner for BC: A Guide for Businesses and Organizations to British Columbia's Personal Information Protection Act (October 2015)",
                  "https://oipc.bc.ca/guidance-documents/1438"),
    "oipc_breach": ("Office of the Information and Privacy Commissioner for BC: Breach notification, representatives of organizations and public bodies",
                    "https://www.oipc.bc.ca/resources/breach-notification-representatives-of-organizations-and-public-bodies/"),
    "on_ai": ("Government of Ontario, Your guide to the Employment Standards Act: Requirements related to publicly advertised job postings",
              "https://www.ontario.ca/document/your-guide-employment-standards-act-0/requirements-related-publicly-advertised-job"),
    "qc_p391": ("LégisQuébec: Act respecting the protection of personal information in the private sector, CQLR c P-39.1, ss. 1, 3.3, 3.5, 12.1, 17 (updated to 15 October 2026)",
                "https://www.legisquebec.gouv.qc.ca/en/pdf/cs/P-39.1.pdf"),
    "leg_c36": ("Parliament of Canada, LEGISinfo: Bill C-36, 45th Parliament, 1st session (checked 23 December 2026)",
                "https://www.parl.ca/legisinfo/en/bill/45-1/c-36"),
    "lop_c36": ("Library of Parliament: Legislative Summary of Bill C-36, publication 45-1-C36-E (6 July 2026)",
                "https://lop.parl.ca/sites/default/files/researchpublications/legislativesummaries/pdf/45-1/pv_45-1-c36-e.pdf"),
}

f = Fig()

# (number, short name for the figure, risk text, likelihood, impact, control, owner)
RISKS = [
    (1, "Wrong item, quantity or date released", "A wrong item, quantity or date is released to production", 3, 2,
     "The screen shows the PO beside the draft; the person checks six named fields on every order", "Operations manager"),
    (2, "Checker approves without reading", "The checker trusts the draft and approves without reading", 3, 2,
     "Two planted errors a week; the results are reviewed every Friday", "Operations manager"),
    (3, "Fake delivery or bank details", "A fake or hijacked email changes the delivery address or bank details", 2, 3,
     "The AI cannot edit customer records; any difference is flagged and confirmed by phone on the number already on file", "Controller"),
    (4, "Hidden instruction in a PO", "Hidden text in a PO tells the AI to do something else", 1, 3,
     "The AI can only read and draft; the IT provider tests it with planted instructions before launch and each month", "Operations manager"),
    (5, "Supplier keeps or reuses our data", "The AI supplier keeps, reuses or exposes customer data", 2, 2,
     "Written terms: no training on our data, where it is stored, when it is deleted, how fast we are told of a breach", "Controller"),
    (6, "Supplier outage or closure", "The service goes down, doubles its price or closes", 2, 1,
     "Staff can still key an order by hand, and do so for a few orders each month", "Operations manager"),
    (7, "A PO is never read", "A PO is missed because it sits in an odd attachment or a junk folder", 2, 2,
     "Count POs received against drafts created at the end of each day", "Sales manager"),
    (8, "Duplicate or damaged ERP orders", "The link to the 2014 ERP creates duplicate or damaged orders", 2, 2,
     "Try it on a copy first; block a repeated PO number; confirm that backups can be restored", "Operations manager"),
    (9, "Only one person can run it", "Only one person understands the tool, or staff avoid it", 2, 2,
     "Train two people; the owner explains that saved hours go to quoting", "Dana (owner)"),
    (10, "Customer terms go unread", "A PO carries terms that nobody read before the order was accepted", 3, 1,
     "The AI flags wording that looks like terms; a person reads it; no automatic order confirmation", "Sales manager"),
]


def level(l, i):
    s = l * i
    return "High" if s >= 6 else "Medium" if s >= 3 else "Low"


T_HOUR = f.table(
    ["Minutes", "Step", "What you write down"],
    [["0 to 5", "Say what the AI will do", "One sentence: what goes in, what comes out, who acts on it"],
     ["5 to 25", "Pre-mortem", "Every way it could fail, in plain words"],
     ["25 to 40", "Rate each risk", "Likelihood and impact, 1 to 3 each"],
     ["40 to 50", "Choose controls", "One control and one named owner for each risk"],
     ["50 to 60", "Agree when to stop", "Stop conditions, the person who can call a stop, and the decision"]],
    "The hour, step by step. Invite the person who will own the tool, someone who does the work today, whoever looks after money and whoever looks after IT.", num_cols=[], cls="prose")

TAG = {"High": "bad", "Medium": "mid", "Low": "good"}
T_RISK = f.table(
    ["#", "What could go wrong", "L", "I", "Level", "Control", "Owner"],
    [[str(n), t, str(l), str(i), f'<span class="ds-tag {TAG[level(l, i)]}">{level(l, i)}</span>', c, o] for n, _s, t, l, i, c, o in RISKS],
    f"Alderlight's risk table for order entry from emailed POs. L is likelihood and I is impact, each rated before any control is in place. The ratings are this part's example.",
    num_cols=[], cls="prose air7-risk")

T_LAW = f.table(
    ["Law", "Which businesses", "What it means for an AI use case"],
    [["<b>BC Personal Information Protection Act (PIPA)</b>",
      f"Most private organizations in BC, from corporations and partnerships to charities, but not federally regulated firms such as banks and airlines{cite('oipc_pipa')}. Alderlight is one.",
      f"Name a privacy officer. Tell people why you collect their information, get consent where it is required and protect it with reasonable security. You stay accountable when a contractor holds it{cite('oipc_pipa')}. An AI supplier is one such contractor. The BC Act does not itself require you to report a breach, but the BC regulator strongly recommends it{cite('oipc_breach')}."],
     ["<b>PIPEDA</b>, the federal private-sector law",
      f"Private businesses that handle personal information in commercial activity. BC, Alberta and Quebec have similar laws of their own that generally apply inside those provinces. PIPEDA still covers information that crosses a provincial or national border, and federally regulated firms such as banks and airlines{cite('opc_brief')}.",
      f"If a breach creates a real risk of significant harm, report it to the federal Privacy Commissioner and tell the people affected as soon as feasible, along with any organization that could reduce the harm. That is normally your job even if the breach happened at your supplier. Keep a record of every breach, even minor ones, for at least two years{cite('opc_breach')}."],
     ["<b>Quebec's private-sector privacy Act</b>, as amended by Law 25",
      f"Enterprises that collect, hold, use or share personal information while carrying on business{cite('qc_p391')}. Get advice if you have customers or staff in Quebec, even from outside.",
      f"Do a privacy impact assessment before you buy, build or overhaul a system that handles personal information, and before that information leaves Quebec, including when a supplier outside Quebec handles it for you. Report a breach that carries a risk of serious injury promptly to Quebec's privacy regulator and to the people affected. When a decision about a person is made only by automated processing, tell them so by the time they get the decision. Give them the chance to put their case to someone able to review it, whether or not they ask. If they ask, tell them what information was used and the main reasons, and let them correct it{cite('qc_p391')}."],
     ["<b>Bill C-36</b> (federal, proposed)",
      f"Not law. It was introduced on 15 June 2026 and is at second reading in the House of Commons, where it was last debated on 30 November 2026{cite('leg_c36')}.",
      f"It would replace PIPEDA's privacy rules. Businesses would have to explain, on request, automated decisions, recommendations or predictions with a legal or significant effect on a person. It sets no start date; cabinet would choose one, and PIPEDA stays in force until then{cite('lop_c36')}."]],
    "Three privacy laws and one bill to know about, checked 23 December 2026. General information, not legal advice.", num_cols=[], cls="prose")

T_STOP = f.table(
    ["Type", "What triggers it", "What happens"],
    [["<b>Stop today</b>", "An order is released without a person's approval", "Switch the tool off. Key orders by hand. Dana decides whether it restarts."],
     ["<b>Stop today</b>", "Text inside a document changes what the AI does, or the AI does anything outside its written job", "Switch off, keep the email as evidence, call the IT provider"],
     ["<b>Stop today</b>", "Customer or personal information reaches the wrong person, or the supplier reports a breach", "Switch off; the controller starts the breach steps"],
     ["<b>Stop today</b>", "Goods go to a new address, or money to a new account, that nobody confirmed by phone", "Call the bank at once and ask it to recall any payment. Then switch off, call the customer, report to the police and the Canadian Anti-Fraud Centre, and review the flagging rule"],
     ["<b>Pause and fix</b>", "10 or more released orders in a month contain an error, which is no better than the old 4% rate at 260 orders", "New orders by hand until the cause is found; ten working days to fix it or end the pilot"],
     ["<b>Pause and fix</b>", "The checker misses two or more planted errors in a month", "Change the checking screen or the routine, then test again"],
     ["<b>Pause and fix</b>", "After the first two weeks of working from the drafts, checking still averages more than 8 minutes an order against a plan of 4", "Find the PO layouts that cause it; send those to manual entry"]],
    f"Alderlight's written stop conditions for the 90-day pilot. The thresholds are this part's example. Set yours from your own baseline.", num_cols=[], cls="prose")


def fig_map():
    """3 x 3 likelihood and impact grid with the numbered risks and a key."""
    s = svg_open(860, 372, "Grid of likelihood against impact with ten numbered risks. High: risks 1, 2 and 3. Medium: 4, 5, 7, 8, 9 and 10. Low: 6.")
    X0, Y0, W, H = 118, 14, 126, 92
    fill = {"High": "#f6d3ca", "Medium": "#fbe7c3", "Low": "#d9f0ed"}; ink = {"High": "#8f3420", "Medium": "#7a4a00", "Low": "#0a5f59"}
    for l in (3, 2, 1):
        for i in (1, 2, 3):
            x, y, lv = X0 + (i - 1) * W, Y0 + (3 - l) * H, level(l, i)
            s += rect(x + 1.5, y + 1.5, W - 3, H - 3, fill[lv], 6) + txt(x + 10, y + 19, lv, 12, ink[lv], weight="600")
            ns = [r[0] for r in RISKS if r[3] == l and r[4] == i]
            per = 3
            for k, n in enumerate(ns):
                row = k // per; cnt = min(per, len(ns) - row * per); one = len(ns) <= per
                cx = x + W / 2 + (k % per - (cnt - 1) / 2) * 34; cy = y + (56 if one else 41 + row * 31)
                s += circle(cx, cy, 14, C["navy"]) + txt(cx, cy + 4.5, str(n), 13, "#fff", "middle", "700")
    for l, a, b in ((3, "3 Likely", "monthly"), (2, "2 Possible", "a few a year"), (1, "1 Rare", "under 1 a year")):
        y = Y0 + (3 - l) * H + H / 2
        s += txt(X0 - 10, y, a, 13, C["ink"], "end", "600") + txt(X0 - 10, y + 17, b, 12, C["mute"], "end")
    yb = Y0 + 3 * H
    for i, a, b in ((1, "1 Minor", "under $500"), (2, "2 Moderate", "$500 to $5,000"), (3, "3 Serious", "more, or harm")):
        x = X0 + (i - .5) * W
        s += txt(x, yb + 20, a, 13, C["ink"], "middle", "600") + txt(x, yb + 37, b, 12, C["mute"], "middle")
    s += txt(X0 + 1.5 * W, yb + 64, "Impact if it happens", 13, C["navy"], "middle", "700")
    s += txt(536, 30, "The ten risks", 14, C["navy"], weight="700")
    for k, r in enumerate(RISKS):
        y = 58 + k * 28
        s += circle(548, y - 4.5, 11, C["navy"]) + txt(548, y - .5, str(r[0]), 12, "#fff", "middle", "700") + txt(568, y, r[1], 13.5)
    return s + "</svg>"


def arrow_r(x1, x2, y): return line(x1, y, x2 - 11, y, C["ink"], 2) + f'<polygon points="{x2-11},{y-6} {x2},{y} {x2-11},{y+6}" fill="{C["ink"]}"/>'
def arrow_d(x, y1, y2): return line(x, y1, x, y2 - 11, C["ink"], 2) + f'<polygon points="{x-6},{y2-11} {x+6},{y2-11} {x},{y2}" fill="{C["ink"]}"/>'


def fig_flow():
    s = svg_open(860, 330, "Order flow: an emailed PO arrives, the AI reads it and drafts the order, a person checks and approves every order, and the order is released in the ERP. If a detail does not match the customer record, the person phones the customer on the number already on file.")
    W, Y, H = 182, 14, 92; X = [8, 228.7, 449.3, 670]
    bx = [("Email with a PO", ["Outside text: treat as", "data, not instructions"], "#f2f5fa", "#b9c6d8", C["navy"]),
          ("AI reads and drafts", ["Order desk mailbox in,", "draft on screen out"], "#eef8f7", C["teal"], "#0a5f59"),
          ("Person approves", ["Six fields checked", "on every order"], "#fff6ec", C["amber"], "#7a4a00"),
          ("Order released", ["In the ERP, with the", "checker's name saved"], "#f2f5fa", "#b9c6d8", C["navy"])]
    for x, (t, ls, fl, st, ink) in zip(X, bx):
        s += rect(x, Y, W, H, fl, 10, f'stroke="{st}" stroke-width="2"') + txt(x + W / 2, Y + 30, t, 15, ink, "middle", "700")
        for k, l in enumerate(ls): s += txt(x + W / 2, Y + 54 + k * 19, l, 13, C["ink"], "middle")
    for k in range(3): s += arrow_r(X[k] + W + 1, X[k + 1] - 1, Y + H / 2)
    # the AI's written job, under the first two boxes
    s += rect(8, 160, X[1] + W - 8, 156, "#fff", 10, 'stroke="#b9c6d8" stroke-width="1.5"')
    s += txt(24, 186, "The AI's written job", 14, C["navy"], weight="700")
    s += txt(24, 212, "May", 13, "#0a5f59", weight="700") + txt(206, 212, "May not", 13, "#8f3420", weight="700")
    for k, l in enumerate(["Read the PO mailbox", "Look up items", "Look up customers", "Prepare a draft order"]): s += txt(24, 234 + k * 21, l, 13)
    for k, l in enumerate(["Release an order", "Send any email", "Edit customer records", "Change prices or bank details"]): s += txt(206, 234 + k * 21, l, 13)
    # exception branch: from the bottom of box 3 straight down
    cx = X[2] + W / 2
    s += arrow_d(cx, Y + H + 1, 159) + txt(cx + 12, 137, "a detail does not match", 13, C["mute"])
    s += rect(X[2], 160, X[3] + W - X[2], 156, "#fff", 10, f'stroke="{C["red"]}" stroke-width="1.5"')
    s += txt(X[2] + 16, 186, "Hold the order and phone the customer", 14, "#8f3420", weight="700")
    for k, l in enumerate(["Use the number already on file.", "Never use a number or link in the email.",
                           "Update the customer record only after the", "call, and note who confirmed it and when."]): s += txt(X[2] + 16, 213 + k * 24, l, 13)
    return s + "</svg>"


def sel(id_, label, opts, sub=""):
    o = '<option value="">Choose an answer</option>' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    sb = f'<span class="ail-sub">{sub}</span>' if sub else ""
    return f'<div class="ail-f"><label for="air7-{id_}">{label}{sb}</label><select id="air7-{id_}" data-q="{id_}">{o}</select></div>'


YN = [("no", "No"), ("yes", "Yes"), ("ns", "Not sure")]
TOOL = f"""
<section class="calc air7-tool" id="air7-tool" aria-label="AI use case risk check">
<p class="calc-t">Interactive: risk check for one AI use case</p>
<p class="calc-i">It starts with Alderlight's order entry. Choose <b>Start my own</b> to clear the answers. "Not sure" is treated as the riskier answer. Write an owner beside each control after you copy the page. Nothing you enter is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" data-p="oe" class="on" aria-pressed="true">Alderlight order entry</button><button type="button" data-p="hr" aria-pressed="false">Sorting job applications</button><button type="button" data-p="own" aria-pressed="false">Start my own</button></div>
<div class="ail-pol-grid">
<div class="air7-in">
<div class="ail-f"><label for="air7-name">Use case</label><input type="text" id="air7-name" maxlength="90" autocomplete="off"></div>
<div class="ail-f"><label for="air7-owner">Person who answers for it</label><input type="text" id="air7-owner" maxlength="60" autocomplete="off"></div>
{sel("people", "1. Does it help decide about a person?", YN, "Hiring, pay, discipline, credit, insurance or access to a service")}
{sel("safety", "2. Could a wrong answer hurt someone?", YN, "Machines, electrical ratings, chemicals, medical or building safety")}
{sel("act", "3. Who checks its output?", [("all", "A person checks every item first"), ("some", "A person checks some items"), ("none", "Nobody; it acts or replies on its own"), ("ns", "Not sure")])}
{sel("write", "4. What can it do in your systems?", [("read", "Read only, or no connection"), ("draft", "Save drafts that wait for a person"), ("live", "Change live records or send messages"), ("ns", "Not sure")])}
{sel("ext", "5. Does it read files or messages from outside?", YN, "Emails, POs, invoices, web pages, uploads")}
{sel("money", "6. Do those items carry bank, payment or delivery details?", YN)}
{sel("info", "7. What information about people does it see?", [("none", "None"), ("biz", "Business contact details only"), ("pers", "Personal, such as home address"), ("sens", "Sensitive: health, finances, ID, staff files"), ("ns", "Not sure")])}
{sel("cost", "8. What does a typical mistake cost?", [("low", "Little, and it is easy to fix"), ("mid", "Real money or an upset client"), ("high", "A serious loss, or it cannot be undone"), ("ns", "Not sure")])}
{sel("back", "9. Can staff still do the work without it?", [("yes", "Yes, and they practise"), ("no", "No"), ("ns", "Not sure")])}
{sel("qc", "10. Does it involve customers or staff in Quebec?", YN)}
</div>
<div class="air7-out">
<div class="ail-score" id="air7-score" aria-live="polite"><span class="sv" id="air7-level"></span><span id="air7-mean"></span></div>
<div class="ail-pol-doc air7-doc" id="air7-doc" tabindex="0" role="region" aria-label="One-page risk summary"></div>
<button type="button" class="ail-btn" id="air7-copy">Copy the one-page summary</button><span class="ail-copied" id="air7-copied" role="status"></span>
</div></div></section>"""

BODY = f"""
<p class="lead">Before you spend money on an AI use case, give it one hour and one page. (Legal questions can take longer.) Ask how it could fail, rate each risk, name a control and an owner, decide what a person must approve, and write down what would make you stop. If the page is hard to fill in, the use case is not ready.</p>
<p>{CASE}, our fictional 45-person lighting manufacturer, chose its first use case in {plink(6)}: AI reads each emailed purchase order (PO) and drafts the sales order, then a person checks and releases it. This part runs that choice through the check, before the 90-day pilot starts in March 2027. Company-wide rules belong in your <a href="ai-governance-for-small-businesses.html">AI policy</a>. This page is about one use case.</p>

<h2>One use case, one hour, one page</h2>
<p>Keep the group small. At Alderlight it is Dana, the operations manager, the sales manager, the controller, the person who keys most orders and the outside IT provider.</p>
{T_HOUR}
<p>The first step matters most. "Use AI for orders" cannot be checked. "AI reads POs sent to the orders mailbox and prepares a draft on a checking screen; order desk staff check every one, and only a released order goes to the ERP" can. (The ERP is the main system for orders and stock.)</p>

<h2>Start with a pre-mortem</h2>
<p>A pre-mortem is a meeting held before a project starts, in which everyone assumes it has already failed and explains why. Psychologist Gary Klein developed it. In his version, people list reasons silently for two minutes, then take turns reading them out, and the whole session can fit in 20 to 30 minutes{cite('klein')}. Assuming failure makes it polite to raise doubts.</p>
<p>Dana reads this out: "It is July 2027. We switched the order tool off and went back to typing. What happened?" The group's list:</p>
<ol>
<li>It mixed up two similar item numbers and we shipped the wrong fixtures.</li>
<li>After a month, nobody was really reading the drafts.</li>
<li>An order went to an address that had nothing to do with the customer.</li>
<li>A strange PDF made it behave oddly, and we never found out why.</li>
<li>We could not say where our customers' data was stored.</li>
<li>The service was down for two days and nobody remembered the old way.</li>
<li>One customer's POs landed in junk mail and were never drafted.</li>
<li>The same PO was entered twice.</li>
<li>Only one person knew how it worked, and she was on holiday.</li>
<li>We accepted a customer's late-delivery penalty without seeing it.</li>
</ol>
<p>Only the first is a plain AI error. The rest concern people, fraud, privacy, suppliers, systems and contracts. If your list is all about accuracy, ask again under those headings.</p>

<h2>Rate each risk and give it an owner</h2>
<p>Score likelihood and impact from 1 to 3 and multiply. A result of 6 or 9 is high, 3 or 4 is medium, and 1 or 2 is low. Rate each risk as if no control were in place.</p>
{f.figure(fig_map(), "The ten risks by likelihood and impact, before any controls. The dollar bands and time bands are this part's example; choose bands that fit your business.")}
<p>Risk 1 is likely because it happens today. Alderlight keys 260 orders a month and 4% contain an error, which is about 10 wrong orders. Most cost about $220 to fix, but a custom fixture built to the wrong size costs more, so the group rates the impact as moderate.</p>
{T_RISK}
<p>Two rules keep this table honest. Each risk has one owner inside the company, even when the IT provider does the work. And each control is something you can see happening.</p>

<h2>Decide what a person must approve</h2>
<p>For Alderlight the answer is every order, for the whole pilot. The time is already in the plan: 260 orders at 4 minutes each is about 17 hours a month, down from 52 hours of typing. The approval covers six fields, compared side by side with the PO:</p>
<ol>
<li>Customer name and PO number</li>
<li>Item numbers and options</li>
<li>Quantities and units</li>
<li>Prices against the quote or price list</li>
<li>Delivery address against the customer record</li>
<li>Requested date, and any note or terms on the PO</li>
</ol>
{f.figure(fig_flow(), "Where the controls sit in the order flow. The AI's access stops at a draft, and mismatched details take a phone call.")}
<p>A daily approval can turn into a habit of clicking. So the operations manager plants two errors a week, such as a swapped digit in an item number, and keeps a private list so that none is ever released. Tell staff that you do this and why.</p>

<h2>Treat every emailed document as a way in</h2>
<p>Anyone can send you a PO. Besides ordinary malware, that opens two routes.</p>
<h3>Text that tries to instruct the AI</h3>
<p>AI tools that read documents can mistake words in the document for instructions. This is called <b>prompt injection</b>. The text might be white on a white page or sit in a hidden layer: a person need not be able to see it for the AI to act on it{cite('owasp01')}.</p>
<p>No one can promise you a complete fix. OWASP, a non-profit security group, says it is unclear whether foolproof prevention exists{cite('owasp01')}. So limit what a tricked AI could do:</p>
<ul>
<li>Give it the least access that does the job. A tool that can only prepare drafts cannot release an order.</li>
<li>Keep the ordinary protections too: scan attachments for malware before the AI or a person opens them, and require a second sign-in step on the orders mailbox.</li>
<li>Ask the vendor how outside text is kept apart from the tool's own instructions, then test it with a harmless PO carrying a hidden sentence.</li>
<li>Keep a record of what it read and what it drafted. The Canadian Centre for Cyber Security recommends decision trails you can audit, human checkpoints and an off switch for high-impact actions{cite('cccs10')}.</li>
</ul>
<p>Our journal paper on <a href="agent-security-and-identity-prompt-injection-least-privilege-credentials-audit.html">AI agent security</a> gives your IT provider the technical detail.</p>
<h3>Details changed by a fraudster</h3>
<p>The second route is ordinary fraud that the AI would pass along neatly. A criminal copies or takes over a customer's email account and sends a PO with a new delivery address, or a note with new bank details. Reports to the Canadian Anti-Fraud Centre put losses from spear phishing, meaning fake messages aimed at a chosen target, at about $57.7 million for the first half of 2026{cite('cafc_h1')}.</p>
<p>The AI may read the new address perfectly, so the control is a phone call. The RCMP advises confirming payment requests through a second channel and not relying on email alone{cite('rcmp_bec')}. Alderlight applies this to delivery addresses too, and always calls the number already on file. A customer's PO rarely has a reason to mention new bank details, so their presence is a warning in itself. See our article on <a href="business-email-compromise-and-payment-fraud-for-small-businesses.html">payment fraud</a>.</p>

<h2>Check which privacy law applies</h2>
<p>Canada's private-sector privacy laws protect <b>personal information</b>, which is information about an identifiable person. Start by asking whether the AI sees any. Under BC's law, a name, job title and work phone number used to reach someone at their place of business is contact information, which falls outside the definition{cite('oipc_pipa')}. PIPEDA has a similar exclusion when the details are used only to reach a person about their work{cite('opc_brief')}.</p>
<p>Most of Alderlight's POs hold only that. Some do not: a contractor may give a homeowner's name, mobile number and home address for delivery. The group therefore assumes personal information will be present.</p>
{T_LAW}
<p>For order entry, Alderlight writes down three actions. The controller confirms where the supplier stores the data and gets the terms in writing. The controller, who is also Alderlight's privacy officer, checks that the company's privacy notice covers this use. And because the company sells in other provinces, and the supplier may store data outside BC, a lawyer confirms when PIPEDA applies as well as the BC Act. If personal information will be processed in another country, the privacy notice should say so. For supplier questions, see <a href="choosing-ai-vendors-and-partners-for-smes.html">choosing AI vendors</a>.</p>
{callout('This is not legal advice', '<p>Other rules can apply, including human rights, employment, consumer protection and your own contracts. If your use case touches decisions about people, or customers in several provinces, pay for an hour with a privacy lawyer before the pilot.</p>', 'warn')}

<h2>Write the stop conditions before you start</h2>
<p>Once a pilot has cost money and effort, stopping feels like failure. Agree on the limits before that. Some events stop the tool the same day. Some trends pause it until fixed.</p>
{T_STOP}
<p>Give someone the right to stop it without a meeting. At Alderlight, anyone on the order desk can switch the tool off, and only Dana can turn it back on. These are safety limits. Whether the pilot paid off is a separate decision at day 90, covered in {plink(9)}.</p>

<h2>Uses to avoid at first</h2>
<p>Some uses should not be anyone's first project, however well they score:</p>
<ul>
<li><b>Decisions about people.</b> Hiring, pay, discipline or customer credit. In their principles for generative AI, Canada's privacy regulators list employment, housing and access to finance among the high-impact settings that need closer oversight. They also ask for a way to challenge significant decisions{cite('opc_genai')}. In Ontario, employers with 25 or more employees must also say in a public job posting if AI helps screen, assess or select applicants{cite('on_ai')}.</li>
<li><b>Safety.</b> For Alderlight, that means electrical ratings, wiring advice or certification claims. A qualified person does that work.</li>
<li><b>Acting with nobody checking.</b> Paying suppliers, changing prices, or releasing orders and emails unseen.</li>
<li><b>Unsupervised answers to customers.</b> See <a href="responsible-ai-and-customer-trust-for-smes.html">responsible AI and customer trust</a> for how a chatbot's mistake became the company's bill.</li>
</ul>

<h2>Run the check on your own use case</h2>
<p>Answer ten questions to get a level, the reasons for it, the controls to put in place and a page you can copy. Decisions about people, safety, or acting without a check always come out high.</p>
{TOOL}
<p>Alderlight's order entry comes out <b>medium</b>, even though three rows in the risk table are high. The table rates risks before controls. The tool rates the design, in which a person approves every order. Remove that approval and it comes out high.</p>
<p>The decision on the page reads: "Go to pilot, with all ten controls in place before the first live order." Dana signs it, and it is kept with the contracts. If you would like an outside reader for yours, <a href="../contact.html">Chmltech can review it with you</a>.</p>

<h2>Common questions</h2>
<h3>What if a risk is still high after controls?</h3>
<p>Shrink the use case. Take the riskiest step away from the AI, limit it to a few repeat customers, or remove the sensitive data. If it is still high, move to the second use case on your list.</p>
<h3>Does the check change if we buy a well-known product?</h3>
<p>It gets shorter, but you still need it. A large vendor may answer the storage and security questions well. It cannot know who checks your orders or what a mistake costs you.</p>
<h3>How often should we repeat it?</h3>
<p>Repeat it at the end of the pilot, then once a year. Do it sooner if the tool gets new access, reads a new kind of document or is checked less.</p>
<h2>Key takeaways</h2>
<ul>
<li>Check one use case at a time: one hour, one page, one owner for each risk.</li>
<li>Assume the project failed and ask why. Most reasons will not be about the AI's accuracy.</li>
<li>Limit the AI to drafts and have a person approve each one, then test that the approval still works.</li>
<li>Treat outside documents as untrusted. Confirm changed addresses and bank details by phone, on a number you already hold.</li>
<li>Write stop conditions before the pilot, and let anyone on the team use them.</li>
</ul>
<p><b>Next:</b> {plink(8, 'Part 8')} decides whether to buy the tool, or hire a developer to build some or all of it.</p>
"""

CSS = """
.air .air7-risk th:nth-child(1),.air .air7-risk td:nth-child(1),.air .air7-risk th:nth-child(3),.air .air7-risk td:nth-child(3),.air .air7-risk th:nth-child(4),.air .air7-risk td:nth-child(4){text-align:center;padding-left:6px;padding-right:6px;min-width:0}
.air .air7-risk td:nth-child(2){width:27%}.air .air7-risk td:nth-child(6){width:36%}
.air .air7-risk td:nth-child(5){min-width:0}.air .air7-risk .ds-tag{margin-right:0}
.air .air7-tool .ail-f label{display:block}
.air .air7-tool .ail-f input,.air .air7-tool .ail-f select{width:100%;box-sizing:border-box;min-width:0}
.air .air7-in,.air .air7-out{min-width:0}
.air .air7-tool .ail-score{margin-bottom:12px;font-size:14.5px;line-height:1.4}
.air .air7-doc{overflow-wrap:anywhere;max-height:none}
.air .air7-doc ul{margin:0 0 10px;padding-left:20px}.air .air7-doc li{margin:3px 0}
.air .air7-doc h4{font-size:14.5px;margin:12px 0 4px;color:var(--ec-navy)}
@media (max-width:600px){.air .tbl.air7-risk td:nth-child(1),.air .tbl.air7-risk td:nth-child(3),.air .tbl.air7-risk td:nth-child(4),.air .tbl.air7-risk td:nth-child(5){min-width:0}}
"""

SCRIPT = r"""
var box=document.getElementById('air7-tool'); if(!box) return;
function $(id){return document.getElementById('air7-'+id)}
var Q=['people','safety','act','write','ext','money','info','cost','back','qc'];
var P={oe:{name:'Order entry from emailed POs',owner:'Operations manager',people:'no',safety:'no',act:'all',write:'draft',ext:'yes',money:'yes',info:'pers',cost:'mid',back:'yes',qc:'no'},
 hr:{name:'Sorting job applications',owner:'Owner',people:'yes',safety:'no',act:'all',write:'read',ext:'yes',money:'no',info:'pers',cost:'mid',back:'yes',qc:'no'},
 own:{name:'',owner:''}};
var last=null;
function check(a){
 var hi=[],me=[],ct=[],st=[],law=[];
 function yes(k){return a[k]==='yes'||a[k]==='ns'}
 function H(t){hi.push(t)} function M(t){me.push(t)} function C(t){if(ct.indexOf(t)<0)ct.push(t)}
 var auto=a.act==='none'||a.act==='ns',live=a.write==='live'||a.write==='ns',pers=a.info==='pers'||a.info==='sens'||a.info==='ns';
 if(yes('people')){H('It helps decide about a person');C('A trained person makes every decision about a person and records the reason');C('Tell the people affected that AI is used, and how to ask for a human review');C('Check results for unfair patterns between groups before and during use');law.push('Get legal advice first: privacy, human rights and employment or credit rules may apply.')}
 if(yes('safety')){H('A wrong answer could hurt someone');C('A qualified person checks every output against the original standard or drawing');C('Keep the AI out of any step that controls equipment or signs off safety')}
 if(auto){H('Nobody checks before it acts');C('Change the design so that a person approves every item before it takes effect')}
 else if(a.act==='some'){M('Some output goes out unchecked');C('For the pilot, move to checking every item; reduce checks only on measured accuracy')}
 else if(a.act==='all'){C('A person approves every item; plant a few errors each week to test the check')}
 if(live&&yes('ext'))H('Outside documents can influence a tool that changes live records or sends messages');
 else if(live)M('It can change live records or send messages');
 if(live)C('Cut its access to drafts only until the pilot is over');
 if(a.write==='draft'||a.write==='read')C('Keep its access to what it has now; any new access means a new risk check');
 if(yes('ext')){M('It reads files or messages from outside, which can carry hidden instructions');C('Treat outside text as data; test with a harmless hidden instruction before launch and every month')}
 if(yes('money')){M('Fraudsters may change bank, payment or delivery details');C('Confirm any changed bank, payment or delivery detail by phone, on a number already on file')}
 if(a.info==='sens'||a.info==='ns')H(a.info==='ns'?'You are not sure what information about people it sees':'It sees sensitive information about people');
 else if(a.info==='pers')M('It sees personal information');
 if(pers){C('Send the AI only the personal information it needs');C('Get supplier terms in writing: no training on your data, storage place, deletion date, breach notice');law.push('Confirm which privacy law applies (PIPEDA, or the BC, Alberta or Quebec law) and that your privacy notice covers this use.')}
 if(yes('qc')&&(pers||yes('people')))law.push('Quebec: ask about a privacy impact assessment, breach reporting and the rules on automated decisions.');
 else if(yes('qc'))law.push('Quebec: you said no personal information is involved. Confirm that, because Quebec privacy rules apply if this changes.');
 if(a.cost==='high'||a.cost==='ns')H(a.cost==='ns'?'You do not know what a mistake costs':'A mistake is serious or cannot be undone');
 else if(a.cost==='mid')M('A mistake costs real money or upsets a customer');
 if(a.cost==='high'||a.cost==='ns')C('Set a limit on value and volume, and work out the cost of a typical mistake');
 if(a.back==='no'||a.back==='ns'){M('Staff may not be able to do the work without it');C('Write down the manual steps and practise them every month')}
 C('Scan attachments for malware, and require a second sign-in step on the mailbox and the tool');C('Keep a log of what it read, what it produced and who approved it');
 st.push('Anything takes effect without the approval agreed on this page');
 st.push('The AI does something outside its written job');
 if(yes('ext'))st.push('Text inside a document changes what the AI does');
 if(yes('money'))st.push('A changed bank, payment or delivery detail is accepted without a phone call');
 if(pers)st.push('Information about a person reaches someone who should not have it');
 if(yes('people'))st.push('A decision about a person is made without a human reviewer');
 if(yes('safety'))st.push('A wrong safety answer gets past the check, even if nobody is hurt');
 st.push('More errors get through than before the AI (write in your own number)');
 var left=Q.filter(function(k){return !a[k]}).length,lv=hi.length?'High':left?'':me.length?'Medium':'Low';
 return {lv:lv,left:left,why:hi.concat(me),ct:ct,st:st,law:law}}
var MEAN={High:'Do not start with this as it stands. Redesign it or choose another use case, and get advice first.',Medium:'Go to a pilot only when every control below is in place.',Low:'Suitable for a small trial with the basic controls below.'};
function read(){var a={name:$('name').value.trim(),owner:$('owner').value.trim()};Q.forEach(function(k){a[k]=$(k).value});return a}
function el(t,s,c){var e=document.createElement(t);if(s)e.textContent=s;if(c)e.className=c;return e}
function draw(){
 var a=read(),r=check(a),d=$('doc'),any=Q.some(function(k){return a[k]});
 $('score').className='ail-score '+({High:'bad',Medium:'mid',Low:'good'}[r.lv]||'');
 $('level').textContent=r.lv||'Not rated';
 $('mean').textContent=(r.lv?MEAN[r.lv]:'Answer every question to see a level.')+(r.left?' Questions left: '+r.left+'.':'');
 var lines=[];d.textContent='';
 function p(t,c){d.appendChild(el('p',t,c));lines.push(t)}
 function list(h,xs){if(!xs.length)return;d.appendChild(el('h4',h));var u=el('ul');lines.push('',h);xs.forEach(function(x){u.appendChild(el('li',x));var o=h==='Controls to put in place'?'. Owner: ________':'';if(o)u.lastChild.textContent=x+o;lines.push('- '+x+o)});d.appendChild(u)}
 p('AI risk check: '+(a.name||'(name your use case)'),'ail-pol-h');
 p('Answers for it: '+(a.owner||'(name one person)'));
 p('Risk level: '+(r.lv||'not rated yet')+(r.left?' ('+r.left+' questions left)':''));
 if(any){if(r.lv)p(MEAN[r.lv]);list('Why',r.why.length?r.why:(r.left?[]:['No higher-risk answers']));list('Controls to put in place',r.ct);list('Legal check',r.law);list('Stop the pilot if',r.st);
  d.appendChild(el('h4','Sign-off'));lines.push('','Sign-off');p('Owner of the business: ____________   Date: ____________');p('Planning aid only, not legal advice.','ail-pol-f')}
 last={text:lines.join('\n'),lv:r.lv};$('copied').textContent=''}
function mark(k){box.querySelectorAll('[data-p]').forEach(function(b){var on=b.dataset.p===k;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})}
function load(k){var p=P[k];$('name').value=p.name;$('owner').value=p.owner;Q.forEach(function(q){$(q).value=p[q]||''});mark(k);draw()}
box.querySelectorAll('[data-p]').forEach(function(b){b.addEventListener('click',function(){load(b.dataset.p);if(b.dataset.p==='own')$('name').focus()})});
box.querySelectorAll('select,input').forEach(function(e){e.addEventListener('input',function(){mark('own');draw()})});
function old(t){var x=document.createElement('textarea');x.value=t;x.style.position='fixed';x.style.opacity='0';document.body.appendChild(x);x.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}x.remove();return ok}
$('copy').addEventListener('click',function(){var t=last.text;function done(ok){$('copied').textContent=ok?'Copied':'Copy failed; select the text instead';if(ok)$('copy').focus()}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){done(true)},function(){done(old(t))});else done(old(t))});
load('oe');
"""
