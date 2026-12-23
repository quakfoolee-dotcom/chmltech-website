"""AI Readiness series, Part 8 (Draft V4): buy AI from a vendor, or hire a developer to build it. Route figures are this part's own
assumptions, worked from the locked order-entry case in aircommon.py; the buy route equals the business case used in Part 9."""
from aircommon import Fig, callout, cite, plink, svg_open, txt, rect, line, C, CASE

TITLE = "Buy AI or Hire a Developer to Build It? A Guide for Small Business"
DESC = ("Should you buy AI from a vendor or hire a developer? Compare three-year costs, who owns the code, "
        "upkeep and what happens if the developer leaves.")
TAGS = ["buy or build AI", "hire AI developer", "custom AI development", "AI vendors", "software ownership", "AI coding tools", "AI cost", "SME AI"]

SRC = {
    "jb_dev": ("Job Bank, Government of Canada: Wages, software development programmer in British Columbia (updated 18 November 2026)",
               "https://www.jobbank.gc.ca/marketreport/wages-occupation/22531/BC"),
    "ca_copy": ("Justice Laws Website: Copyright Act, sections 13 and 14.1",
                "https://laws-lois.justice.gc.ca/eng/acts/c-42/page-3.html"),
    "osler_nexus": ("Osler: Court of Appeal for Ontario on employee copyright in software written off the clock, Nexus Solutions Inc. v. Krougly, 2026 ONCA 199",
                    "https://www.osler.com/en/insights/updates/court-appeal-ontario-employee-copyright-competing-software-off-the-clock/"),
    "cra_status": ("Canada Revenue Agency: Employment status, contract formed outside of Quebec",
                   "https://www.canada.ca/en/revenue-agency/services/tax/canada-pension-plan-cpp-employment-insurance-ei-rulings/employee-self-employed/contract-outside-quebec.html"),
    "cra_impact": ("Canada Revenue Agency: Understand the impact of employment status",
                   "https://www.canada.ca/en/revenue-agency/services/tax/canada-pension-plan-cpp-employment-insurance-ei-rulings/employee-self-employed/impact-employment-status.html"),
    "cccs_vibe": ("Canadian Centre for Cyber Security: Managing security risks in vibe coding, ITSM.60.043 (October 2026)",
                  "https://cyber.gc.ca/en/guidance/managing-security-risks-vibe-coding-itsm60043"),
    "veracode": ("Veracode: 2026 GenAI Code Security Report (July 2026; Veracode sells code security testing)",
                 "https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk"),
    "tnw_vera": ("The Next Web: AI writes half our code now. It still fails security tests 44% of the time (28 July 2026)",
                 "https://thenextweb.com/news/veracode-2026-genai-code-security-56-percent-pass-rate"),
    "bc_es": ("Government of British Columbia, Employment Standards: Employee or independent contractor",
              "https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/forms-resources/employee-or-independent-contractor"),
    "lex_ai": ("Lexpert: Who owns AI-generated content in Canada, Roland Hung, Torkin Manes LLP (2 November 2026)",
               "https://www.lexpert.ca/news/legal-insights/who-owns-ai-generated-content-in-canada/394735"),
    "oai_dep": ("OpenAI: API deprecations (checked 23 December 2026)", "https://developers.openai.com/api/docs/deprecations"),
}

# ---------- locked benefit, and this part's route assumptions ----------
BEN = 260 * 8 / 60 * 38 + 260 * .03 * 220          # $3,033 a month, as in Part 9
MON, LIMIT, CEIL = 36, 12, 40_000
HB, FR, AG = 400, 110, 165                          # build hours, freelancer rate, agency rate (assumptions)
ROUTES = [("Buy a product, pay once for the link", 24_000, 450), ("Configure a reading service yourselves", 28_000, 870),
          ("Freelancer builds it", HB * FR + 4_000 + 3_000 + 5_000, 200 + 10 * FR), ("Agency builds it", HB * AG + 4_000 + 3_000, 200 + 1_500)]
def d(v): return ("-" if v < 0 else "") + f"${abs(v):,.0f}"
def tco(o, r): return o + MON * r
def pay(o, r): return o / (BEN - r)
def y1(o, r): return o + 12 * r
B3 = BEN * MON
assert [r[1:] for r in ROUTES] == [(24_000, 450), (28_000, 870), (56_000, 1_300), (73_000, 1_700)]
LOW = (200 * FR + 4_000 + 3_000 + 5_000, 200 + 3 * FR)   # a quicker, lighter freelancer build
assert LOW == (34_000, 530) and tco(*LOW) == 53_080 and f"{pay(*LOW):.1f}" == "13.6"
assert [f"{pay(o, r):.1f}" for _, o, r in ROUTES] == ["9.3", "12.9", "32.3", "54.8"] and y1(24_000, 450) == 29_400
WAGE = 55.29; SAL = WAGE * 2_080; EMP = SAL * 1.15
NEEDB = 56_000 / LIMIT + 1_300                      # benefit a month for the freelancer build to meet the 12-month limit
assert round(SAL, -3) == 115_000 and round(EMP, -3) == 132_000 and round(BEN * 12 / EMP * 100) == 28 and round(NEEDB, -2) == 6_000

f = Fig()


def fig_parts():
    rows = [("AI model", "The engine that reads", "Rent it", "Comes inside the product you buy", C["blue"]),
            ("Reading and check screen", "Drafts the order, shows the PO beside it", "Buy it", "Common need; vendors compete to do it well", C["navy"]),
            ("Link to the ERP", "Puts released orders into your system", "Have it built", "A developer's job: small, fixed price, you own the code", "#a85f00"),
            ("Your rules and lists", "Items, customers, prices, exceptions", "Own it", "Keep your own copy, outside the vendor's tool", C["teal"]),
            ("Records", "Original POs and the log of changes", "Own it", "Stored in Canada, easy to export", C["teal"]),
            ("The final check", "Someone releases every order", "Own it", "Your people, trained and named", C["teal"])]
    s = svg_open(860, 424, "Six pieces of an order-entry tool and how to get each: " + "; ".join(f"{a}: {w}. {n}" for a, _, w, n, _ in rows))
    for x, t in ((24, "Piece"), (352, "How to get it"), (506, "Why")): s += txt(x, 20, t, 13.5, C["mute"], "start", "700")
    for i, (a, b, w, n, col) in enumerate(rows):
        y = 32 + i * 65
        s += rect(4, y, 852, 56, C["light"], 8) + rect(4, y, 6, 56, col, 2)
        s += txt(24, y + 24, a, 15.5, C["navy"], "start", "700") + txt(24, y + 43, b, 13, C["ink"])
        s += rect(352, y + 13, 124, 30, col, 15) + txt(414, y + 33, w, 14, "#fff", "middle", "700")
        s += txt(506, y + 33, n, 12.5, C["ink"])
    return s + "</svg>"


def fig_cost():
    x0, k, y0 = 262, 540 / 150_000, 52
    s = svg_open(860, 306, "Three-year cost by route: " + "; ".join(f"{n}, {d(tco(o, r))}" for n, o, r in ROUTES) + f". The three-year benefit is {d(round(B3, -2))}.")
    s += rect(x0, 8, 14, 14, C["navy"]) + txt(x0 + 20, 20, "One-off cost", 13) + rect(x0 + 130, 8, 14, 14, "#7fb3ae") + txt(x0 + 150, 20, "Running cost, 36 months", 13)
    for v in range(0, 150_001, 50_000):
        s += line(x0 + v * k, 44, x0 + v * k, 268, "#d5dce5", 1) + txt(x0 + v * k, 288, d(v), 12.5, C["mute"], "middle")
    for i, (n, o, r) in enumerate(ROUTES):
        y, run = y0 + i * 54, MON * r
        s += txt(x0 - 12, y + 23, n, 13.5, C["ink"], "end", "700" if i == 0 else "400")
        s += rect(x0, y, o * k, 34, C["navy"], 0) + rect(x0 + o * k, y, run * k, 34, "#7fb3ae", 0)
        s += txt(x0 + (o + run) * k + (8 if i == 0 else -8), y + 22, d(o + run), 13.5, C["ink"], "start" if i == 0 else "end", "700")
    bx = x0 + B3 * k
    s += line(bx, 44, bx, 268, "#a6402b", 2, "6 4") + txt(bx, 38, f"Benefit over three years: {d(round(B3, -2))}", 13, "#a6402b", "middle", "700")
    return s + "</svg>"


T_ROUTE = f.table(
    ["Route", "One-off", "Running, a month", "First year", "Three years", "Payback, months"],
    [(("b", [n, d(o), d(r), d(y1(o, r)), d(tco(o, r)), f"{pay(o, r):.1f}"]) if i == 0 else [n, d(o), d(r), d(y1(o, r)), d(tco(o, r)), f"{pay(o, r):.1f}"])
     for i, (n, o, r) in enumerate(ROUTES)],
    f"{CASE}: the same order-entry job by four routes. All rates and hours are our assumptions, so replace them with real quotes.",
    foot=f"Every route includes $4,000 to clean records and $3,000 for training. Buy adds $12,000 for the ERP link and $5,000 for set-up, testing and a second developer's check; its $450 a month covers the product, hosting and two hours of care for the link. Configure adds $12,000 and $9,000, then 6 hours a month of help at $120 plus $150 in fees. "
         f"Both builds assume {HB} hours, ERP link included: the freelancer at ${FR} an hour plus $5,000 for a second developer to review the code, the agency at ${AG}. Builds pay $200 a month for AI and hosting, plus 10 hours of upkeep (freelancer) or a $1,500 support plan (agency).")

T_WHO = f.table(
    ["Who", "Fits when", "Watch for"],
    [["Your IT provider", "The job is a link or a small set-up, and they already look after the server", "Many support firms do not write software. Ask to see a similar link they built"],
     ["Freelancer", "One clear job with an end date, or a few days a month", "Everything can depend on one person. Get the code, the notes and the passwords as you go"],
     ["Agency", "The job needs several skills, a firm date or support after launch", "Higher rates, and junior staff may do the work. Ask who will write yours"],
     ["Employee", "You have a queue of software work that would fill most of every week, for years", "One salary, one person, and you have to judge work you may not understand"]],
    "Four ways to get a developer's time.", num_cols=[], cls="prose")

T_CON = f.table(
    ["Put in the contract", "Why"],
    [["Copyright in the code and notes is assigned to your company, in writing and signed, stage by stage as you pay. An agency confirms that everyone who worked on it, freelancers included, has assigned their rights to it. Each author waives moral rights", "Otherwise the people who wrote it may still own it"],
     ["A list of any older code, open-source parts or paid services used, with their licences", "You can only be given what the developer owns. You need to know about the rest"],
     ["All accounts are opened in your company's name: code storage, hosting, AI service, web address", "A developer who owns the account controls the tool"],
     ["Payment in stages, each tied to something you can see working on a test copy", "You can stop early and keep what you paid for"],
     ["Work includes set-up notes and a restore test done by someone else", "This proves that another person can take over"],
     ["What data the developer may see, where it may go, which AI tools may be used with it, when it is deleted, and how soon you are told of a breach", "Your duty to protect it stays with you"],
     ["Confidentiality, a limit on liability that both sides accept, and proof of the developer's insurance", "If a fault or a leak costs you money, this decides who pays"],
     ["Upkeep: hours a month, response time, price and notice to end", "The first fault will not wait for a new contract"]],
    "Eight lines for a developer's contract. Have a lawyer turn them into proper terms.", num_cols=[], cls="prose ail-page")


def opt(o): return "".join(f'<option value="{v}">{t}</option>' for v, t in o)
def sel(i, label, o): return f'<div class="ail-f"><label for="air8-{i}">{label}</label><select id="air8-{i}">{opt(o)}</select></div>'
def num(i, label): return f'<div class="ail-f"><label for="air8-{i}">{label}</label><input type="number" inputmode="decimal" min="0" step="any" id="air8-{i}"></div>'


TOOL = f"""<section class="calc" id="air8-tool" aria-labelledby="air8-t">
<p class="calc-t" id="air8-t">Buy or build: find your route and compare the cost</p>
<p class="calc-i">It starts with Alderlight's order entry. Change the answers, or start your own. Fill in the costs for one route or both. Nothing you enter is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" id="air8-ex" class="on" aria-pressed="true">{CASE} example</button><button type="button" id="air8-own" aria-pressed="false">Start my own</button></div>
<div class="ail-pol-grid"><div class="air8-in">
{sel("fit", "1. Does a product you can buy do the job and connect to your systems?", [("", "Choose an answer"), ("look", "Not looked properly yet"), ("all", "Yes, and it connects"), ("link", "Yes, but it does not connect"), ("rules", "Nearly, but not our own rules"), ("none", "No, we tested several")])}
{sel("work", "2. Beyond this job, how much developer work do you have?", [("", "Choose an answer"), ("low", "Under 2 days a month"), ("mid", "2 to 10 days a month"), ("high", "Over 10 days a month, for years")])}
{sel("lead", "3. Is there a named person here who will run it?", [("", "Choose an answer"), ("yes", "Yes"), ("no", "No, or not sure")])}
{sel("risk", "4. Does it touch orders, money or personal data?", [("", "Choose an answer"), ("yes", "Yes, or not sure"), ("no", "No")])}
<div class="air8-g">{num("ben", "Benefit a month ($)")}{num("lim", "Longest payback you accept (months)")}
{num("bo", "Buy or configure: one-off cost ($)")}{num("br", "Buy or configure: running cost a month ($)")}{num("do", "Build: one-off cost ($)")}{num("dr", "Build: running cost a month ($)")}</div>
</div><div class="air8-out">
<div class="ail-pol-doc air8-doc" id="air8-doc" role="region" aria-label="Your buy or build result" tabindex="0"></div>
<p class="air8-sr" id="air8-say" role="status"></p>
<button type="button" class="ail-btn" id="air8-copy">Copy the result as text</button><span class="ail-copied" id="air8-msg" role="status"></span>
</div></div></section>"""

BODY = f"""
<p class="lead">For most small businesses the answer is to buy the AI and hire a developer only for the piece that is truly yours, usually the link to your own system. Building the whole tool can make sense when nothing on the market does the job and the job is worth a lot. Hiring a developer as an employee rarely makes sense for one project.</p>
<p>This part follows the use case that passed the risk check in {plink(7)}. {CASE}, our fictional Vancouver light-fixture maker, wants AI to read emailed purchase orders (POs) and draft the sales order, while a person checks and releases every one. The question on Dana's desk is simple: sign with a vendor, or find a developer?</p>

<h2>Split the tool into pieces first</h2>
<p>"Buy or build" sounds like one choice. An AI tool is several pieces, and each can come from a different place.</p>
{f.figure(fig_parts(), "Six pieces of Alderlight's order-entry tool. Only one of them needs a developer.")}
<p>Two rules sort most pieces:</p>
<ul>
<li><b>If thousands of firms need the same thing, buy it.</b> Reading a purchase order is like that. A vendor spreads the cost of building and fixing it over all its customers.</li>
<li><b>If it holds what makes you different, own it.</b> Your price rules, item list and exceptions belong in files you control, whoever wrote the software.</li>
</ul>
<p>There is also a middle route, <b>configuring</b>. You set up a general reading service or workflow tool yourselves, with little or no code. The licence is cheap. The work of keeping it running is yours.</p>

<h2>Look for a product before you talk to a developer</h2>
<p>Write five or six must-haves first, on half a page. {plink(9)} grows them into a full list. Then look in this order:</p>
<ol>
<li><b>Your main software supplier.</b> Ask whether it, or an approved add-on, does the job on your version. ERP means the system that holds your orders, inventory and purchasing.</li>
<li><b>A specialist product.</b> Look for one that already connects to your ERP by name.</li>
<li><b>A general tool you configure.</b></li>
<li><b>Custom code.</b></li>
</ol>
<p>Give the search two weeks and compare three products if you can find them. Ask for demos on your own documents, with names, phone numbers and prices covered. You are still responsible for that information when you send it out. The search can run beside weeks 6 and 7 of the assessment in {plink(1)}, and adds roughly ten hours for the person who leads it.</p>
<p>A developer who is asked "can you build this?" will usually say yes, and will often be right. The better question is whether you should pay to build and look after something you could rent.</p>
<p>Building starts to make sense when all four of these are true:</p>
<ul>
<li>You tested real products on your own work, and none met the must-haves.</li>
<li>The gap is about how your business works. It is more than a missing button or a price you dislike.</li>
<li>The benefit covers the full cost, upkeep included.</li>
<li>Someone in the company will own the tool, and money is set aside to maintain it.</li>
</ul>

<h2>What each route costs over three years</h2>
<p>A developer's quote covers the build. The larger surprise is what follows: hosting, faults, security updates and changes. So compare three years, never the first invoice.</p>
{T_ROUTE}
{f.figure(fig_cost(), "Three-year cost of each route against the benefit. The first two leave a clear gain; the last costs more than it returns.")}
<p>The benefit is the same for every route: {d(BEN)} a month in saved time and fewer errors, which {plink(9)} works out line by line. Real life is less even. A custom tool takes longer to arrive and earns nothing until it does. A bought product may fit your work less well and save less.</p>
<p>Dana set two limits before seeing any price: $40,000 in the first year, and a payback of 12 months. Buying passes both. Configuring stays under the ceiling but takes {pay(28_000, 870):.1f} months, so close to the limit that a real quote could tip it either way. The freelancer's build ends roughly level after three years, and the agency's loses money.</p>
<h3>What if the build is quicker?</h3>
<p>The build figures are cautious, and the guess matters. Developers with AI tools may work faster. Suppose the freelancer needs 200 hours and 3 hours of upkeep a month. The three-year cost falls to {d(tco(*LOW))} and the payback to {pay(*LOW):.1f} months. That is a real option, though buying still costs less.</p>
<p>Two of our other articles use lower build prices for other fictional firms. <a href="choosing-ai-vendors-and-partners-for-smes.html">Choosing AI Vendors</a> prices a simpler order-entry build at about $48,000 over three years, and buying wins there too. Our journal paper on a quote-request agent reaches the opposite result: buying scores lowest, because no product could apply that shop's own price rules. The method is the same. The fit of the product changes the answer.</p>
<p>Here is a quick test for your own idea. <b>Divide the full one-off cost by 12, then add everything you will pay each month. If the job does not save that much a month, a custom build will not pay back within a year of going live.</b> For the freelancer's 400-hour build, that comes to about {d(round(NEEDB, -2))} a month, twice what order entry saves.</p>

<h2>If you need a developer, which kind?</h2>
{T_WHO}
<p>Consider an employee first, since that is what "hire a developer" usually means. The median wage for a software developer in British Columbia is ${WAGE:.2f} an hour{cite('jb_dev')}. At 40 hours a week that is about {d(round(SAL, -3))} a year, or {d(round(EMP, -3))} if payroll costs and benefits add 15%, which is our assumption. Alderlight's order entry saves about $36,400 a year. It would cover a little over a quarter of that person.</p>
<p>So the test for an employee is the length of the queue. One tool does not fill a job. If you have several projects waiting and software that needs care every week, the sums change. As a rough guide, {d(round(EMP, -3))} buys about 1,200 hours from a freelancer at $110, or 23 hours a week. Below that, buy the hours you need. For growing skills among the staff you have, see <a href="ai-skills-by-role-upskill-hire-or-partner.html">upskill, hire or partner</a>.</p>
<h3>A contractor in name only can cost you</h3>
<p>Calling someone a contractor does not make them one. Outside Quebec, which has its own test, the Canada Revenue Agency (CRA) starts with what both sides intended and then checks how the work is really done. It looks at control, tools, the freedom to subcontract, financial risk and the chance of profit{cite('cra_status')}. A "freelancer" who works your hours, at your desk, on your laptop and only for you may be an employee. If so, the business can owe both its own and the worker's missed pension and employment insurance contributions, with penalties and interest{cite('cra_impact')}. Either side can ask the CRA for a ruling.</p>
<p>Employment law is a separate test. In BC, calling someone a contractor does not settle the question, even if they agreed to it{cite('bc_es')}. Hiring through an agency or a freelancer's own company can change the tax side, so ask your accountant before a long engagement.</p>

<h2>Paying for code does not mean you own it</h2>
<p>This surprises many owners. Under Canada's Copyright Act, the person who writes a work is normally its first owner. The main exception is an employee who writes it as part of the job, where the employer owns it unless they agreed otherwise. Ownership moves only by a signed document. Authors also hold moral rights, such as the right to be named or to object to some changes, which can be waived but not transferred{cite('ca_copy')}.</p>
<p>For a freelancer or agency, then, an invoice marked "paid" is not enough. You need a signed assignment. Employment contracts deserve care too. In 2026 the Ontario Court of Appeal agreed that a senior developer, and not his employer, owned a competing program he had written, mostly outside working hours and without the company's equipment. The employer had not asked him to write it{cite('osler_nexus')}. Say in the contract what the company will own.</p>
{T_CON}
<p>With a vendor, the position is different again. You will not own the software and do not need to. What matters is that you own your data and settings, and can take them with you. <a href="choosing-ai-vendors-and-partners-for-smes.html">Choosing AI Vendors</a> lists the terms to ask for.</p>

<h2>Plan for the day the developer leaves</h2>
<p>Every custom tool outlives someone's interest in it. Run this check before the final payment, and once a year after that. Use a second developer for an afternoon.</p>
<ol>
<li>Can they sign in to every account without calling the first developer?</li>
<li>Can they find the code and explain what each part does from the notes?</li>
<li>Can they set up a working copy on a fresh machine within a day?</li>
<li>Can they restore yesterday's backup?</li>
<li>Can they turn off the first developer's access?</li>
</ol>
<p>Any "no" is unfinished work. If the answer to the first is no, fix it this week.</p>
<h3>Upkeep is part of the price</h3>
<p>AI tools age faster than ordinary software because the AI model behind them is replaced. OpenAI, for example, says it gives at least six months' notice before it retires a generally available model. Its own list shows less for some: in its service for developers, notice for GPT-4o came on 14 October 2026, for a shutdown on 14 January 2027{cite('oai_dep')}. When that happens, someone has to switch the model, rerun your tests and fix what changed. If you bought the product, that is normally the vendor's job. If you built it, it is yours, and it will not wait for a quiet month.</p>

<h2>"Couldn't we build it ourselves with AI?"</h2>
<p>You may be able to build something that works in a demo. AI coding tools now write programs from a plain description, a practice often called vibe coding. The question is what happens when it meets real orders.</p>
<p>The Canadian Centre for Cyber Security published guidance on this in October 2026. It asks for more oversight as the risk rises, says a qualified programmer should check and approve AI-written code before use, and advises against the practice where sensitive information is involved. It adds that AI tools cannot keep a program in working order alone{cite('cccs_vibe')}. In one security firm's 2026 tests, about 44% of AI coding tasks produced a risky weakness{cite('veracode')}. The AI was given no security instructions and nobody reviewed its work{cite('tnw_vera')}. The firm sells code testing, so treat the figure as a warning, not a forecast for your project.</p>
<p>A sensible line for a small business:</p>
<ul>
<li><b>Go ahead:</b> a rough model with made-up data, to show a vendor or developer what you mean. It can save weeks of talk.</li>
<li><b>Go ahead with a check:</b> a small internal helper that only reads a copy of your data, with personal, customer and price details removed. Have someone qualified review it before staff rely on it.</li>
<li><b>Stop:</b> anything that writes to the ERP, moves money, holds personal data or can be reached from the internet. That is a job for a qualified developer, who answers for every line and looks after it.</li>
</ul>
<p>Developers use these tools too, and that can work well. Ask who reviews the code, and pay for a second pair of eyes on anything that touches orders or money. Ownership needs a line as well. Canadian courts have not settled how far copyright covers work made mostly by AI{cite('lex_ai')}. So the contract should also say that the code is confidential and is handed over in full.</p>

<h2>Six questions for a developer</h2>
<ol>
<li>Show me something like this that is still in use a year later. May I call the customer?</li>
<li>What would you buy instead of building? A good developer has an answer.</li>
<li>Who writes the code, who reviews it, and how much of it does AI write?</li>
<li>How will you test it on a copy, away from our live system?</li>
<li>What will it cost to run and maintain each month, and what is left out of that?</li>
<li>If you were ill for a month, who could step in?</li>
</ol>
<p>Then start small. Pay for a first piece worth one or two weeks, such as sending one test order into a copy of the ERP. You will learn how they work before the larger sum is at stake.</p>

<h2>What {CASE} decides</h2>
<p>The operations manager spends two weeks looking. The ERP supplier has no order reader for Alderlight's 2014 version. Three specialist products can read the sample POs. None has a ready-made link to that version, and one is needed. The ERP supplier says this version can import orders from a file, but nobody at Alderlight has tried it.</p>
<p>So the first step is small: a paid test that sends one order into a copy of the ERP. If it fails, the whole choice is reopened. If it works, the decision takes half a page:</p>
<ul>
<li><b>Buy</b> the reading and the check screen from a specialist, once one of them passes the 100-document test in {plink(9)}. Sign with nobody before that.</li>
<li><b>Hire a developer once</b>, at a fixed price of up to $12,000, for the ERP link, test included. The outside IT provider hosts it in Alderlight's name, and Dana keeps her own copy of the main sign-ins. A second developer runs the five-point check above.</li>
<li><b>Own</b> the item list, the part-number cross-reference, the original POs and the log.</li>
<li><b>Do not hire</b> an employee. Look again if two more projects are approved.</li>
</ul>
<p>Quote drafting, the second priority, may come out differently. Alderlight's price rules are its own, and general products may not handle them. That could justify a small custom piece for the rules, with a bought tool around it. Our journal paper on <a href="build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent.html">build, buy or configure</a> works through a mix of that kind, with scored criteria.</p>

<h2>Find your own route</h2>
{TOOL}
<p>If you would like a second opinion on a quote from a vendor or a developer, <a href="../contact.html">Chmltech</a> can review it with you. We also build AI systems for clients, so ask us question two above as well.</p>

<h2>Common questions</h2>
<h3>Is it cheaper to hire a developer overseas?</h3>
<p>The hourly rate may be lower. The rest of this page still applies, and three points need more care: which country's law covers the contract, where your data goes, and how many working hours you share. Keep customer data out of it and use a test copy.</p>
<h3>Can we start with a product and build later?</h3>
<p>Yes, and it is often the best order. A year with a product shows you which rules matter and what the job is worth. Keep your rules, test documents and records in your own files so that nothing is lost in the move.</p>
<h3>What if the vendor closes or doubles its price?</h3>
<p>That is the main risk of buying, as losing the developer is the main risk of building. Sign for one year at first, cap the renewal price, export your data every few months, and keep staff able to do the job by hand.</p>

<h2>Key takeaways</h2>
<ul>
<li>Split the tool into pieces. Buy what everyone needs, have a developer build the link, and own your rules and records.</li>
<li>Compare three years, upkeep included. For Alderlight, buying costs {d(tco(24_000, 450))}. A freelancer's build costs between {d(tco(*LOW))} and {d(tco(56_000, 1_300))}, depending on the hours.</li>
<li>Hire an employee only for a steady queue of work.</li>
<li>Get copyright assigned in writing, and open every account in the company's name.</li>
<li>Have a qualified developer review AI-written code before it touches orders, money or personal data.</li>
</ul>
<p><b>Next:</b> {plink(9, 'Part 9')} turns the route you chose into requirements, a cost ceiling and a 90-day pilot.</p>
"""

SCRIPT = r"""
var root=document.getElementById('air8-tool'); if(!root) return;
function $(i){return document.getElementById('air8-'+i)}
var S=['fit','work','lead','risk'],N=['ben','lim','bo','br','do','dr'];
var EX={fit:'link',work:'low',lead:'yes',risk:'yes',ben:3033,lim:12,bo:24000,br:450,do:56000,dr:1300};
var text='',timer=0;
function money(v){var r=Math.round(v);return (r<0?'-':'')+'$'+Math.abs(r).toLocaleString('en-CA')}
function ok(i){var x=$(i).value.trim(),v=parseFloat(x);return x!==''&&isFinite(v)&&v>=0}
function el(t,s,c){var e=document.createElement(t);if(s)e.textContent=s;if(c)e.className=c;return e}
function cost(name,o,r,b,lim){var net=b-r,p=net>0?Math.round(o/net*10)/10:null,t=o+36*r,g=36*b-t;
 return {p:p,pass:p!==null&&p<=lim,s:name+': '+money(t)+' over three years. '+(g>=0?'Gain ':'Loss ')+money(Math.abs(g))+'. '+(p===null?'It never pays back.':'Payback '+(p>120?'over 10 years':p.toFixed(1)+' months')+(p<=lim?', within':', over')+' your limit.')}}
function draw(){
 $('msg').textContent='';var a={};S.forEach(function(i){a[i]=$(i).value});
 var any=N.some(function(i){return i!=='lim'&&$(i).value.trim()!==''});
 N.forEach(function(i){$(i).setAttribute('aria-invalid',$(i).value.trim()!==''&&!ok(i)?'true':'false')});
 var box=$('doc'),L=[];box.textContent='';
 function P(s,c){box.appendChild(el('p',s,c));L.push(s)}
 function U(h,x){if(!x.length)return;box.appendChild(el('p',h,'air8-h'));L.push('',h);var u=el('ul');x.forEach(function(s){u.appendChild(el('li',s));L.push('- '+s)});box.appendChild(u)}
 var miss=S.filter(function(i){return !a[i]}),m=null,b=null,c=[],head='',V=function(i){return +$(i).value},zero=ok('lim')&&V('lim')===0;
 function filled(i){return $(i).value.trim()!==''}
 function lab(i){return root.querySelector('label[for="air8-'+i+'"]').textContent}
 if(zero)$('lim').setAttribute('aria-invalid','true');
 var base=ok('ben')&&ok('lim')&&!zero&&V('ben')>0;
 function route(name,o,r){if(!filled(o)&&!filled(r))return null;if(!base||!ok(o)||!ok(r))return null;
  if(V(o)+V(r)===0){c.push(name+': enter at least one cost above zero.');return null}
  var x=cost(name,V(o),V(r),V('ben'),V('lim'));c.push(x.s);return x}
 b=route('Buy or configure','bo','br');m=route('Build','do','dr');
 var need=[];
 if(any){N.forEach(function(i){var pair={bo:'br',br:'bo','do':'dr',dr:'do'}[i];
   if(filled(i)?!ok(i):(i==='ben'||i==='lim'||filled(pair)))need.push(lab(i))});
  if(ok('ben')&&V('ben')===0)need.push(lab('ben'));if(zero)need.push(lab('lim'))}
 if(miss.length){head='Answer all four questions to see a route.';P(head,'ail-pol-h')}
 else{
  var R={look:['Look first','Compare three products on your own documents before you ask anyone to build. Start with your main software supplier.'],
   all:['Buy it','A product does the job and connects. You do not need a developer for this job.'],
   link:['Buy it, and pay a developer for the link','The product does the common work. Ask for a fixed price for the connection, and own that code.'],
   rules:['Buy or configure most of it, and build only your rules','Keep the rules in a small separate piece that you own, so that you can change the product around it.'],
   none:['Try configuring first; build only if the sums work','Nothing on the market fits, so a general tool you set up yourselves is the next stop. Custom code comes last.']}[a.fit];
  head=R[0];P(R[0],'ail-pol-h');
  if(b&&!b.pass&&a.fit!=='look'){var w='But not yet: on your numbers '+(a.fit==='none'?'configuring':'this route')+(b.p===null?' never pays back':' takes longer to pay back than your limit')+'. Lower the cost, shrink the job, or leave it for now.';head+='. '+w;P(w,'air8-warn')}
  P(R[1]);
  var dev=a.fit!=='look'&&a.fit!=='all',who=[],doit=[];
  if(a.work==='high')who.push('Your other projects may justify an employee. Compare a full year of pay with the total benefit of all of them. Do not hire for this job alone.');
  else if(dev&&a.work==='mid')who.push('Give this job a fixed price. For the other work, agree a set number of days a month with a freelancer or agency. It is not enough for an employee.');
  else if(dev)who.push('Use a freelancer, an agency or your IT provider for one fixed-price job. One project does not fill a job.');
  if(a.fit==='none'&&m)who.push(m.pass?'On your numbers a build pays back within your limit. Get two quotes that include three years of upkeep.':'On your numbers a build does not pay back within your limit. Shrink the job, or wait for a product.');
  U('Who does the work',who);
  if(a.lead==='no')doit.push('Name one person here who will run it. Do not sign with anyone until you have.');
  if(a.fit!=='look'){
   doit.push('Test it on your own documents first, with personal details and prices covered.');
   if(dev)doit.push('Get copyright assigned to the company in a signed contract, and open all accounts in the company\u2019s name.','Before the last payment, have a second developer sign in, set up a copy and restore a backup.');
   doit.push('Check that you can export your data and settings, and how much notice you must give to leave.');
   if(a.risk==='yes')doit.push(dev?'It touches orders, money or personal data: work on a test copy, and have a second qualified developer review the code, above all any written by AI.':'It touches orders, money or personal data: trial it on a test copy, and keep a person approving each item.');
  }
  U('Before you sign',doit);
 }
 if(need.length)c.push('Check these boxes: '+need.join('; ')+'. Each needs a number of 0 or more. The benefit and the payback limit must be above zero.');
 U('Your numbers',c);
 clearTimeout(timer);timer=setTimeout(function(){$('say').textContent=(head+' '+c.join(' ')).trim()},800);
 text='BUY OR BUILD\n'+L.join('\n');
}
function load(own){S.concat(N).forEach(function(i){$(i).value=own?(i==='lim'?12:''):EX[i]});
 [['ex',!own],['own',own]].forEach(function(b){$(b[0]).classList.toggle('on',b[1]);$(b[0]).setAttribute('aria-pressed',b[1])});draw();if(own)$('fit').focus()}
function changed(){['ex','own'].forEach(function(b){$(b).classList.remove('on');$(b).setAttribute('aria-pressed','false')});draw()}
S.forEach(function(i){$(i).addEventListener('change',changed)});N.forEach(function(i){$(i).addEventListener('input',changed)});
$('ex').addEventListener('click',function(){load(false)});$('own').addEventListener('click',function(){load(true)});
$('copy').addEventListener('click',function(){var m=$('msg');
 function pick(){var r=document.createRange(),w=window.getSelection();r.selectNodeContents($('doc'));w.removeAllRanges();w.addRange(r);var k=false;try{k=document.execCommand('copy')}catch(e){}m.textContent=k?'Copied.':'Selected. Press Ctrl+C or Command+C to copy.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(function(){m.textContent='Copied.'},pick);else pick()});
load(false);
"""

CSS = """
.air .air8-in,.air .air8-out{min-width:0}
.air .air8-in select,.air .air8-in input{width:100%;box-sizing:border-box;min-width:0}
.air .air8-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px 14px;align-items:end}
.air .air8-doc{overflow-wrap:anywhere;max-height:none}
.air .air8-doc ul{margin:0 0 10px;padding-left:20px}.air .air8-doc li{margin:4px 0}
.air .air8-warn{background:#fff6ec;border:1px solid #f3d4a8;color:#8a5300;border-radius:8px;padding:8px 12px;font-weight:600}
.air .air8-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0}
.air .air8-out{position:relative}
.air .air8-h{font-weight:700;color:var(--ec-navy);margin:12px 0 4px}
.air #air8-tool :focus-visible{outline:2px solid var(--ec-navy);outline-offset:2px}
"""
