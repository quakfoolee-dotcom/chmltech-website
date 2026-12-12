"""V5.147: the APIs for small businesses post (first rewritten in V4.76) gains an architecture layer:
what happens in one API call (animated Figure 2), three ways to wire a company's systems (interactive Figure 3 with
a Compare all view), where AI agents plug in (animated Figure 4), 2026 integration-platform prices, a three-year
cost comparison of point-to-point links against a hub, and a new checklist row. New title.

The address and the original publish date (25 June 2023) stay; DATE below becomes the "Updated" date.
Figure 1, the styles table, the first worked example and the first seven checklist rows come from v476_articles.py
unchanged, so this file replaces only the API article's JSON (the other six V4.76 articles are not rebuilt).

Usage:  python3 content/articles/api_arch_article.py
        python3 content/gen/refresh_article.py decoding-the-mysteries-of-api-architecture-a-software-designer-s-guide
        python3 content/gen/seo_pass.py .
Script and styles of the three new figures: assets/js/api-arch.js, assets/css/api-arch.css.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from feed_articles import svg, fig, box, txt, arrow, DEFS, NAVY, BLUE, GREEN, GREEND, ORANGE, PURPLE, RED, MUTED, LINE, SAND, PALE, GREENF, ORANGEF
import v476_articles as V

DATE = "2026-12-12"
SLUG = V.API
TITLE = "APIs for Small Businesses: How Systems Connect, How to Wire Them and What to Check"
DESC = ("What an API is, what happens in one API call, three ways to wire your systems (point-to-point, an integration hub "
        "or the ERP), where AI agents plug in, 2026 platform prices, two worked payback examples and an integration checklist.")
ASSETS = ('<link rel="stylesheet" href="../assets/css/api-arch.css?v=5.147">'
          '<script src="../assets/js/api-arch.js?v=5.147" defer></script>')


def dot(path, dur, begin=0, col=BLUE, r=5, key=None):
    """A small circle that moves along path, forever. key=(keyTimes, keyPoints, opacity values) for a part-cycle trip."""
    if key:
        kt, kp, op = key
        return (f'<circle r="{r}" fill="{col}" opacity="0"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" '
                f'path="{path}" keyTimes="{kt}" keyPoints="{kp}" calcMode="linear"/>'
                f'<animate attributeName="opacity" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="{op}" keyTimes="{kt}"/></circle>')
    return (f'<circle r="{r}" fill="{col}"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/></circle>')


# ───────────── Figure 2: one API call ─────────────
def fig_call():
    s = DEFS
    s += f'<rect x="14" y="40" width="176" height="190" rx="10" fill="{NAVY}"/>'
    s += txt(102, 68, "Your order screen", "middle", "#fff", 14, True)
    s += txt(102, 92, "Staff click", "middle", "#C9D6EA", 12.5)
    s += txt(102, 110, "“Create label”", "middle", "#C9D6EA", 12.5)
    s += f'<rect x="34" y="150" width="136" height="56" rx="8" fill="#16396F" stroke="#5E7AA6"/>'
    s += txt(102, 174, "Saves label and", "middle", "#fff", 12.5) + txt(102, 192, "tracking number", "middle", "#fff", 12.5)
    s += f'<rect x="552" y="40" width="176" height="190" rx="10" fill="{PALE}" stroke="{BLUE}"/>'
    s += txt(640, 68, "Carrier’s API", "middle", NAVY, 14, True)
    steps = ["Check the API key", "Check the rate limit", "Create the shipment"]
    for i, t in enumerate(steps):
        y = 84 + i * 46
        a = 0.40 + i * 0.05
        s += (f'<rect x="568" y="{y}" width="144" height="36" rx="7" fill="#fff" stroke="{BLUE}">'
              f'<animate attributeName="fill" dur="5s" repeatCount="indefinite" values="#fff;#fff;#CFE3F2;#fff;#fff" '
              f'keyTimes="0;{a:.2f};{a + 0.03:.2f};{a + 0.08:.2f};1"/></rect>')
        s += txt(640, y + 23, f"{i + 1}. {t}", "middle", NAVY, 12.5, True)
    # request: left box's right face to the API box's left face; response: back again
    s += f'<line x1="190" y1="96" x2="552" y2="96" stroke="{BLUE}" stroke-width="1.6" marker-end="url(#ah)"/>'
    s += txt(371, 84, "Request:  POST /v1/shipments", "middle", NAVY, 13, True)
    s += txt(371, 116, "API key in the header · address and weight in the body (JSON)", "middle", MUTED, 12)
    s += f'<line x1="552" y1="186" x2="190" y2="186" stroke="{GREEND}" stroke-width="1.6" marker-end="url(#ah)"/>'
    s += txt(371, 174, "Response:  201 Created", "middle", GREEND, 13, True)
    s += txt(371, 206, "label and tracking number (JSON)", "middle", MUTED, 12)
    s += dot("M192,96 H546", 5, 0, BLUE, 5.5, ("0;0.38;0.39;1", "0;1;1;1", "1;1;0;0"))
    s += dot("M550,186 H196", 5, 0, GREEND, 5.5, ("0;0.55;0.56;0.92;1", "0;0;0;1;1", "0;0;1;1;0"))
    chips = [(14, "200 or 201: done", GREEND, GREENF), (256, "429: too many calls, wait and retry", ORANGE, ORANGEF),
             (498, "5xx: their side failed, queue and retry", RED, "#F6E1E1")]
    for x, t, c, f in chips:
        s += f'<rect x="{x}" y="250" width="230" height="36" rx="8" fill="{f}" stroke="{c}"/>' + txt(x + 115, 273, t, "middle", NAVY, 12.3, True)
    return svg("One API call, step by step. Your order screen sends a request, POST /v1/shipments, with the API key in the header and "
               "the address and weight in the body as JSON. The carrier's API checks the key, checks the rate limit and creates the "
               "shipment, then sends back a response, 201 Created, with the label and tracking number. Status 200 or 201 means done; "
               "429 means too many calls, so wait and retry; a 5xx code means the other side failed, so queue the request and retry.",
               742, 298, s, 600)


# ───────────── Figure 3: three ways to wire your systems ─────────────
BW, BH = 120, 46
TOP, BOT = 14, 270
XS = (8, 150, 292)
POS = {"shop": (XS[0], TOP), "acct": (XS[1], TOP), "crm": (XS[2], TOP), "inv": (XS[0], BOT), "ship": (XS[1], BOT), "mail": (XS[2], BOT)}
NAMES = {"shop": "Web shop", "acct": "Accounting", "crm": "CRM", "inv": "Inventory", "ship": "Shipping", "mail": "Email tool"}
P2P = [("shop", "acct"), ("shop", "inv"), ("shop", "ship"), ("shop", "mail"), ("crm", "inv"), ("crm", "acct"),
       ("crm", "mail"), ("inv", "acct"), ("ship", "acct"), ("ship", "inv")]


ERP_POS = {**POS, "ship": (XS[0], BOT)}              # the ERP layout has four apps, one in each corner


def c(k):
    x, y = POS[k]
    return x + BW / 2, y + BH / 2


def app(k, fill="#fff", stroke="#9AB0C8", pos=POS):
    x, y = pos[k]
    return box(x, y, BW, BH, NAMES[k], fill=fill, stroke=stroke, fs=14)


def hub_spokes(keys, hx, hw, hy, hh, col, pos=POS):
    """Right-angle spokes from the hub's faces to each box's facing side; returns (lines, dots)."""
    lines, dots = "", ""
    for i, k in enumerate(keys):
        bx, by = pos[k]; cx = bx + BW / 2; top = by == TOP
        face = by + BH if top else by                       # the box face that looks at the hub
        if hx <= cx <= hx + hw:                              # straight up or down from the hub
            d = f"M{cx},{hy if top else hy + hh} V{face}"
        else:                                                # out of the hub's side, then up or down
            sx = hx if cx < hx else hx + hw
            yy = hy + hh / 2 + (-8 if top else 8)
            d = f"M{sx},{yy} H{cx} V{face}"
        lines += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"/>'
        dots += dot(d, 2.6, -i * 0.45, col, 4.5)
    return lines, dots


def panel_svg(kind):
    s = ""
    if kind == "p2p":
        lines = dots = ""
        for i, (a, b) in enumerate(P2P):
            (x1, y1), (x2, y2) = c(a), c(b)
            d = f"M{x1},{y1} L{x2},{y2}"
            lines += f'<path d="{d}" fill="none" stroke="{ORANGE}" stroke-width="1.8" opacity=".85"/>'
            dots += dot(d, 2.2 + (i % 3) * 0.4, -i * 0.3, ORANGE, 4)
        s += lines + dots + "".join(app(k) for k in POS)
        label = "Point-to-point: 10 separate links, each with its own login, error handling and owner"
    elif kind == "hub":
        hx, hy, hw, hh = 120, 142, 180, 46
        lines, dots = hub_spokes(list(POS), hx, hw, hy, hh, BLUE)
        s += lines + dots + "".join(app(k) for k in POS)
        s += box(hx, hy, hw, hh, ["Integration hub", "(iPaaS)"], fill=BLUE, stroke=BLUE, tc="#fff", fs=13.5)
        label = "Hub and spoke: 6 connections to one platform, one screen to see what failed"
    else:
        hx, hy, hw, hh = 120, 142, 180, 46
        keys = ["shop", "crm", "ship", "mail"]
        lines, dots = hub_spokes(keys, hx, hw, hy, hh, GREEND, ERP_POS)
        s += lines + dots + "".join(app(k, pos=ERP_POS) for k in keys)
        s += box(hx, hy, hw, hh, ["ERP", "accounting + inventory"], fill=GREEND, stroke=GREEND, tc="#fff", fs=13.5)
        label = "ERP as the hub: accounting and inventory live in the ERP, 4 connections to it"
    return svg(label, 420, 330, s, 0)


PANELS = [("p2p", "Point-to-point", "10 links", "Each app talks directly to the others it needs. Cheap and quick for the first one or two links; with six apps it already takes ten, and every new app adds more."),
          ("hub", "Hub and spoke (iPaaS)", "6 connections", "Every app connects once, to an integration platform that moves data between them. One place to build, log and fix flows."),
          ("erp", "ERP as the hub", "4 connections", "The ERP holds accounting and inventory, so fewer apps are left to connect, and every flow starts or ends in one system of record.")]


def fig_wire():
    tabs = "".join(f'<button type="button" class="aa-tab" data-k="{k}" aria-pressed="false">{t}</button>' for k, t, _, _ in PANELS)
    tabs += '<button type="button" class="aa-tab aa-all" data-k="all" aria-pressed="false">Compare all</button>'
    panels = "".join(
        f'<div class="aa-panel" data-k="{k}"><p class="aa-h">{t} <span>{n}</span></p>{panel_svg(k)}<p class="aa-d">{d}</p></div>'
        for k, t, n, d in PANELS)
    return (f'<figure class="aa-fig" data-aa-wire>\n<div class="aa-tabs" role="group" aria-label="Choose a layout">{tabs}</div>'
            f'<div class="aa-bar" aria-hidden="true"><i></i></div>\n<div class="aa-stage">{panels}</div>\n'
            f'<figcaption>Figure 3. Three ways to wire the same business systems. The figure steps through the layouts on its own; '
            f'pick one to stay on it, or Compare all to see them side by side.</figcaption>\n</figure>')


# ───────────── Figure 4: where AI agents plug in ─────────────
def fig_layers():
    s = ""
    layers = [(14, "PEOPLE, APPS|AND AI AGENTS", PALE, "#9AB0C8", ["Staff screens", "Reports", "AI assistant or agent"]),
              (128, "API AND|INTEGRATION|LAYER", GREENF, GREEND, ["APIs", "Integration hub", "MCP servers"]),
              (242, "SYSTEMS OF|RECORD", SAND, "#B8B2A2", ["ERP and accounting", "CRM and web shop", "Files and email"])]
    cols = (196, 350, 504)
    for y, name, f, st, chips in layers:
        s += f'<rect x="14" y="{y}" width="572" height="80" rx="10" fill="{f}" stroke="{st}"/>'
        ls = name.split("|")
        for j, ln in enumerate(ls):
            s += txt(26, y + 40 - (len(ls) - 1) * 7.5 + j * 15 + 4, ln, "start", MUTED, 11, True)
    lines = dots = ""
    for i, x in enumerate(cols):
        for a, b in ((14 + 59, 128 + 21), (128 + 59, 242 + 21)):
            lines += f'<line x1="{x}" y1="{a}" x2="{x}" y2="{b}" stroke="{NAVY}" stroke-width="1.6"{"" if i == 2 else ' stroke-dasharray="4 4"'}/>'
    d = f"M{cols[2]},73 V263 V73"
    dots += dot(d, 4, 0, PURPLE, 5.5)
    dots += dot(f"M{cols[0]},73 V263 V73", 5, -1.5, BLUE, 4.5) + dot(f"M{cols[1]},73 V263 V73", 5.5, -3, BLUE, 4.5)
    s += lines + dots
    for y, name, f, st, chips in layers:
        for x, t in zip(cols, chips):
            hi = t in ("AI assistant or agent", "MCP servers")
            s += box(x - 73, y + 21, 146, 38, t, fill=PURPLE if hi else "#fff", stroke=PURPLE if hi else st, tc="#fff" if hi else NAVY, fs=12.5)
    s += f'<rect x="600" y="128" width="128" height="80" rx="10" fill="#fff" stroke="{GREEND}" stroke-dasharray="4 3"/>'
    for i, t in enumerate(["Controls live here:", "who may read or", "change what, keys", "and logins, a log", "of every call"]):
        s += txt(664, 146 + i * 14.5, t, "middle", NAVY if i == 0 else MUTED, 11.5, i == 0)
    return svg("Where AI agents plug in, in three layers. At the top: people, apps and AI agents, such as staff screens, reports and "
               "an AI assistant or agent. In the middle: the API and integration layer, with APIs, an integration hub and MCP servers; "
               "the controls live here: who may read or change what, keys and logins, and a log of every call. At the bottom: the "
               "systems of record, such as the ERP and accounting, the CRM and web shop, and files and email. The AI agent reaches the "
               "systems of record only through the middle layer.", 742, 336, s, 600)


# ───────────── second worked example: one, two, three integrations ─────────────
YEARS = 3
P2P_BUILD, P2P_RUN = 8_000, 100          # per custom link: set-up, and upkeep a month (same as the first example)
HUB_FLOW, HUB_RUN = 3_500, 250           # per flow configured on the platform, and the platform a month for all flows


def cost_p2p(n): return n * (P2P_BUILD + P2P_RUN * 12 * YEARS)
def cost_hub(n): return n * HUB_FLOW + HUB_RUN * 12 * YEARS


def article():
    a = V.api()                          # the V4.76 article: reuse its Figure 1, tables and first example
    b = a["body"]
    money = V.money
    m = lambda pat: re.search(pat, b, re.S).group(0)
    fig1 = m(r"<figure>.*?</figure>")
    styles_tbl = m(r"<table>.*?</table>")
    checks_tbl = re.findall(r"<table>.*?</table>", b, re.S)[1]
    checks_tbl = checks_tbl.replace("</table>", "<tr><td>One owner, one view</td><td>Whatever the layout, keep one list of every "
                                    "integration and one place where failed runs show up, and check it every week. A hub gives you "
                                    "this screen; with point-to-point links you have to build it.</td></tr>\n</table>")
    example1 = m(r"<p>A distributor keys .*?</p>")
    rows = [(n, cost_p2p(n), cost_hub(n)) for n in (1, 2, 3)]
    cmp_tbl = V.table(["Integrations", f"Point-to-point, {YEARS} years", f"Hub, {YEARS} years", "Cheaper"],
                      [(n, money(p), money(h), "Point-to-point" if p < h else "Hub") for n, p, h in rows]
                      ).replace("<table>", '<table style="display:table">', 1)    # short table: fill the text column
    n2 = rows[1]; n3 = rows[2]
    price_tbl = V.table(["Platform", "Entry price, December 2026 (US$)", "What you pay for", "Fits"], [
        ("Zapier", "Free (100 tasks a month); Professional from $19.99 a month and Team from $69 a month, billed yearly",
         "Tasks: each step that runs", "Many apps, simple flows, non-technical staff"),
        ("Make", "Free (1,000 credits a month); Core from about $9 to $12 a month, billed yearly",
         "Credits: each module that runs", "More complex flows at lower volume cost"),
        ("Microsoft Power Automate", "Standard connectors included with many Microsoft 365 plans; Premium $15 per user a month (CA$20.40), billed yearly",
         "Users (Premium) or bots (Process, $150 a month)", "Businesses already on Microsoft 365"),
        ("Celigo", "Quote only; buyers report a median of about $14,700 a year",
         "Endpoints and flows, not tasks", "NetSuite and Shopify-heavy order flows at volume"),
    ])
    body = f"""
<p>An API (application programming interface) is the way one piece of software asks another for data or tells it to do something. Every time an online order appears in your accounting system, a shipping label prints from your order screen, or a chatbot looks up an order status, an API is doing the work. This guide covers the patterns two systems use to talk, what happens inside one API call, and the bigger decision for an owner: how to wire all of your systems together, and where AI agents fit in. It replaces four earlier articles on this site about API styles, API integration tips, APIs in marketing and sales, and APIs with AI, and it is written for owners and managers who make decisions about integrations, not for developers.</p>
{ASSETS}
<h2>Four ways systems talk to each other</h2>
{fig1}
<p>The right pattern depends on how fresh the data needs to be. Stock levels for a web shop need to be close to live; a daily file is fine for payroll hours. Many integrations use two patterns together: a webhook says "a new order arrived", and a REST call then fetches the order details.</p>
<h2>What happens in one API call</h2>
{fig(fig_call(), 2, "One request and its response: what is sent, what the other system checks, and what the status code tells you to do next.")}
<p>Most business integrations are many small exchanges like this one. Your system sends a <strong>request</strong> to an address the vendor publishes (the endpoint), with a key that proves who is calling and the data in a standard format, usually JSON. The other system checks the key and how many calls you have made recently, does the work, and sends back a <strong>response</strong> with a status code and any data, such as the label and tracking number.</p>
<p>The status code is what an integration acts on. A code in the 200s means done. A 429 means you have sent too many calls in a short time and should wait before trying again. A code in the 500s means the other side failed, so the request should go into a queue and be retried, with an identifier that lets the other system recognise a repeat, so a retry does not create a second shipment or payment. These are the same points as the authentication, limits, retries and duplicates rows of the checklist at the end of this guide: when you buy or build an integration, ask how it handles each code.</p>
<h2>API styles you will hear about</h2>
{styles_tbl}
<p>For most small and mid-sized businesses the practical question is not which style to use, since the vendor has already chosen, but whether the two systems you want to connect have a ready-made connector, an integration platform (such as Zapier, Make or Microsoft Power Automate) that supports both, or only a raw API that needs a developer.</p>
<h2>Three ways to wire your systems</h2>
<p>One integration is a project. Five integrations are an architecture, whether anyone planned it or not. The choice that matters most is where the connections meet.</p>
{fig_wire()}
<ul>
<li><strong>Point-to-point.</strong> Each app connects directly to the others it needs, through a connector in one of the apps or a small custom program. It is the cheapest way to make the first link and the usual starting point. The cost is in what follows: n apps can need up to n(n&minus;1)/2 links (15 for six apps), each with its own login, error handling and owner, and when an order goes missing nobody knows which link to check.</li>
<li><strong>Hub and spoke (iPaaS).</strong> An integration platform as a service sits in the middle. Each app connects to it once, and flows such as "new web order: create the invoice, reserve the stock, book the shipment" are built and logged there. Six apps need six connections, and failed runs show on one screen. You pay a subscription that grows with volume, and the platform becomes something that must be looked after.</li>
<li><strong>ERP as the hub.</strong> When the business runs on an ERP, accounting and inventory are already inside it, so the ERP is the system of record that every flow starts or ends in, often through connectors from the ERP vendor's marketplace. This gives the fewest moving parts, but ties you more tightly to one vendor; many firms use the ERP as the record and a small hub for the apps the ERP has no connector for. Our guide to <a href="../post/the-ultimate-guide-to-choosing-the-right-erp-for-your-business.html">choosing an ERP</a> covers the selection itself.</li>
</ul>
{V.table(["Layout", "Fits when", "Typical cost", "Who fixes it when it breaks"], [
        ("Point-to-point", "One to three links, few apps, a connector exists in one of them", "Low to start; grows with every link", "Whoever built each link, often a different person each time"),
        ("Hub and spoke (iPaaS)", "Four or more apps, flows that touch three or more systems, no in-house developer", "Subscription by volume (see the next table) plus set-up of each flow", "One named owner of the platform, inside or outside the business"),
        ("ERP as the hub", "The business already runs on an ERP, or is choosing one", "Part of the ERP budget; marketplace connectors are often a yearly fee", "The ERP owner and its implementation partner"),
    ])}
<p>Integration platforms price in different ways, so compare them on your own volume. The entry prices below were checked in December 2026 and are in US dollars; each rises with the number of tasks, credits, users or flows.</p>
{price_tbl}
<h2>Where AI agents plug in</h2>
{fig(fig_layers(), 4, "Three layers: AI agents reach business systems only through the middle layer, where access is controlled and logged.")}
<p>An AI assistant or agent that answers "where is order 4471?" or drafts a purchase order needs the same access to your systems as any other integration, so it belongs in the same architecture. The safe design puts agents in the top layer with people and apps, and lets them reach the systems of record only through the middle layer. The Model Context Protocol (MCP) has become a common way to do this: an MCP server for a system exposes a short list of actions, such as "look up an order", that an AI tool can call, under a login you control. Two rules carry over from every other integration: give each agent only the actions it needs, read-only where possible, and keep a log of every call it makes. Our papers on <a href="../post/agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems.html">agent interoperability standards</a> and <a href="../post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit.html">agent security and identity</a> go further.</p>
<h2>Where APIs pay off</h2>
<ul>
<li><strong>Sales and marketing:</strong> web forms that create leads in the CRM, quote tools that pull prices from the ERP, and email tools that update contacts automatically.</li>
<li><strong>Orders and fulfilment:</strong> e-commerce orders into the ERP, shipping rates and labels from carriers, tracking numbers back to the customer.</li>
<li><strong>Finance:</strong> bank feeds, payment processors and expense apps into accounting.</li>
<li><strong>Operations:</strong> machine and sensor data into a dashboard, maintenance requests into a work order system.</li>
<li><strong>AI tools:</strong> an assistant or agent is only as useful as the systems it can reach, through the layer described above.</li>
</ul>
<h2>Worked example: is an order integration worth it?</h2>
{example1}
<h2>Worked example: when does a hub pay?</h2>
<p>The same distributor then wants shipping labels booked from the order screen and its CRM kept in step with accounting. Compare two ways over {YEARS} years. Point-to-point: each link costs {money(P2P_BUILD)} to build and {money(P2P_RUN)} a month to keep running, as in the first example. Hub: an integration platform at {money(HUB_RUN)} a month for all flows at this volume, plus {money(HUB_FLOW)} to set up and test each flow.</p>
{cmp_tbl}
<p>For a single integration the direct link is cheaper, because the platform's subscription is paid whether one flow runs or many. From the second integration the hub costs less ({money(n2[2])} against {money(n2[1])}), and by the third the gap is {money(n3[1] - n3[2])} over {YEARS} years, before counting the time saved by having one screen to check when something fails. The figures are illustrative; the pattern, a fixed platform cost spread over more flows, is the point to test with your own quotes.</p>
<h2>An integration checklist</h2>
{checks_tbl}
""" + V.src([
        ("OWASP API Security Top 10 (2023)", "https://owasp.org/API-Security/editions/2023/en/0x11-t10/"),
        ("Model Context Protocol: introduction", "https://modelcontextprotocol.io/introduction"),
        ("MDN: HTTP response status codes", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status"),
        ("Zapier: pricing", "https://zapier.com/pricing"),
        ("Make: pricing", "https://www.make.com/en/pricing"),
        ("Microsoft Power Automate: pricing", "https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing"),
        ("Vendr: Celigo pricing data", "https://www.vendr.com/marketplace/celigo"),
    ]) + V.rel([
        ("agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems", "Agent interoperability: MCP, A2A and connecting to ERP, CRM and plant systems"),
        ("agent-security-and-identity-prompt-injection-least-privilege-credentials-audit", "Agent security and identity: prompt injection, least privilege and credentials"),
        ("the-ultimate-guide-to-choosing-the-right-erp-for-your-business", "Choosing and implementing an ERP"),
    ])
    words = len(re.sub(r"<svg.*?</svg>|<[^>]+>", " ", body, flags=re.S).split())
    a.update(title=TITLE, desc=DESC, body=body.strip(), date=DATE, read=f"{round(words / 230)} min read",
             tags=["API", "API architecture", "integration", "iPaaS", "REST", "webhooks", "MCP", "API security"])
    return a, words


if __name__ == "__main__":
    a, words = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(words, "words,", a["read"])
    for n in (1, 2, 3):
        print(n, cost_p2p(n), cost_hub(n))
