"""AI Readiness series, Part 2 (Draft V2): eight types of AI named for the job they do, grouped by what starts the work."""
import json as _json
from aircommon import (Fig, callout, plink, cite, svg_open, txt, rect, line, C, CASE)

TITLE = "Which Type of AI Fits Your Problem? Eight Types and the Data Each One Needs"
DESC = ("Start from the problem, not the tool. Eight types of AI, the data each needs, how each fails, "
        "and the simpler option to try first.")
TAGS = ["types of AI", "AI for small business", "AI use cases", "document AI", "AI data requirements", "computer vision", "AI agents", "AI readiness"]
SRC = {
    "tbs_genai": ("Treasury Board of Canada Secretariat: Guide on the use of generative artificial intelligence",
                  "https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/guide-use-generative-ai.html"),
    "cccs_genai": ("Canadian Centre for Cyber Security: Generative artificial intelligence (AI), ITSAP.00.041 (December 2025)",
                   "https://www.cyber.gc.ca/en/guidance/generative-artificial-intelligence-ai-itsap00041"),
    "ms_conf": ("Microsoft Learn: Interpret and improve model accuracy and confidence scores, Azure Document Intelligence",
                "https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/accuracy-confidence"),
    "mvtec_ad": ("MVTec: Anomaly detection, deep learning methods for machine vision",
                 "https://www.mvtec.com/knowledge-base/technologies/deep-learning/methods/anomaly-detection"),
    "goog_rules": ("Google for Developers: Rules of Machine Learning, best practices for ML engineering",
                   "https://developers.google.com/machine-learning/guides/rules-of-ml/"),
    "fpp_short": ("Hyndman and Athanasopoulos: Forecasting, Principles and Practice (2nd edition), section 12.7, very long and very short time series",
                  "https://otexts.com/fpp2/practical.html#sec-long-short-ts"),
    "anth_agents": ("Anthropic: Building effective agents (December 2024)",
                    "https://www.anthropic.com/research/building-effective-agents"),
}

f = Fig()


# ---------- figures ----------
def head(x, y, d, col):
    p = {"d": [(x, y), (x - 5, y - 10), (x + 5, y - 10)], "r": [(x, y), (x - 10, y - 5), (x - 10, y + 5)]}[d]
    return '<polygon points="' + " ".join(f"{a},{b}" for a, b in p) + f'" fill="{col}"/>'


def down(x, y1, y2, col=C["navy"]): return line(x, y1, x, y2 - 10, col, 1.8) + head(x, y2, "d", col)
def right(x1, x2, y, col=C["navy"]): return line(x1, y, x2 - 10, y, col, 1.8) + head(x2, y, "r", col)


def box(x, y, w, h, fill, stroke, lines, sizes=None, rx=8):
    s = rect(x, y, w, h, fill, rx, f'stroke="{stroke}" stroke-width="1.4"')
    n = len(lines); step = 18; y0 = y + h / 2 - (n - 1) * step / 2 + 4.5
    for i, (t, sz, wt, col) in enumerate(lines): s += txt(x + w / 2, y0 + i * step, t, sz, col, "middle", wt)
    return s


def flow():
    L, W, cx = 14, 272, 150
    s = svg_open(860, 700, "Decision flow. Three questions come first. If a full rule can be written, use a rule, report or form. If staff only retype between two "
                 "systems, connect the systems. If there are no files, records or pictures to work from, start recording. Otherwise ask what starts the work: "
                 "something arrives, someone asks, or a decision is due. That leads to one of eight jobs for AI.")
    s += box(L, 12, W, 40, C["navy"], C["navy"], [("Take one problem from your list", 14, "700", "#fff")])
    gates = [(80, "Can you write the whole decision", "as a fixed rule?", "Yes", "No AI needed", "Use a rule, a report or a cleaner form"),
             (166, "Is the work only retyping data", "from one system to another?", "Yes", "No AI needed", "Connect the two systems or import a file"),
             (252, "Do you have files, records or", "pictures of past work?", "No", "Not yet", "Start recording now, and use a simple method")]
    prev = 52
    for i, (y, a, b, ex, r1, r2) in enumerate(gates):
        s += down(cx, prev, y)
        if i: s += txt(cx + 10, (prev + y) / 2 + 3, "No", 12.5, C["mute"], "start", "700")
        s += box(L, y, W, 58, "#fff", C["navy"], [(a, 13.5, "600", C["ink"]), (b, 13.5, "600", C["ink"])])
        s += right(L + W, 430, y + 29) + txt(352, y + 22, ex, 12.5, C["mute"], "middle", "700")
        s += box(430, y, 416, 58, "#fff6ec", C["amber"], [(r1, 14, "700", "#8a5300"), (r2, 13.5, "400", C["ink"])])
        prev = y + 58
    s += down(cx, prev, 338) + txt(cx + 10, (prev + 338) / 2 + 3, "Yes", 12.5, C["mute"], "start", "700")
    s += box(L, 338, W, 44, "#fff", C["navy"], [("What starts the work?", 14, "700", C["ink"])])
    bus = 402
    s += (f'<polyline points="{cx},{bus} 710,{bus} 710,416" fill="none" stroke="{C["navy"]}" stroke-width="1.8" stroke-linejoin="miter"/>'
          + head(710, 426, "d", C["navy"]) + down(cx, 382, 426) + down(430, bus, 426))
    cols = [(14, "Something arrives", [("Pull the facts out of it", "Read", "Orders, invoices, forms"),
                                       ("Decide what it is and who gets it", "Sort", "Support emails, claims"),
                                       ("Judge how it looks", "Look", "Surface defects, counts, labels")]),
            (294, "Someone asks", [("Find it in our own files", "Answer", "Install guides, policies, past jobs"),
                                   ("Write a first version", "Draft", "Quotes, replies, summaries")]),
            (574, "A decision is due", [("Estimate a number", "Forecast", "Demand, late payment"),
                                        ("Flag what is unusual", "Watch", "Readings, transactions"),
                                        ("Choose the best plan", "Plan", "Schedules, routes, cutting")])]
    for x, h, cards in cols:
        s += rect(x, 426, W, 260, "#eef8f7", 10, f'stroke="{C["teal"]}" stroke-width="1.4"') + txt(x + W / 2, 448, h, 14, "#0a5f59", "middle", "700")
        ch = (260 - 34 - 8 * len(cards)) / len(cards)
        for i, (q, t, e) in enumerate(cards):
            s += box(x + 10, 460 + i * (ch + 8), W - 20, ch, "#fff", "#bfe3df",
                     [(q, 12.5, "400", C["mute"]), (t, 14, "700", C["navy"]), (e, 12.5, "400", C["ink"])], rx=6)
    return s + "</svg>"


def chain():
    s = svg_open(860, 214, "How one use case combines parts. An emailed purchase order goes to document reading, then fixed rules check it against the ERP, then a person "
                 "checks and releases it, then a connection writes the order. An agent could run the chain later.")
    B = [("Input", "#f2f5fa", C["grey"], C["mute"], ["Customer emails", "a purchase order"]),
         ("AI step", "#eef8f7", C["teal"], "#0a5f59", ["Reads items, prices", "and ship date"]),
         ("Fixed rules", "#f2f5fa", C["navy"], C["navy"], ["Item exists? Price", "matches the list?"]),
         ("Person", "#fff6ec", C["amber"], "#8a5300", ["Checks and releases", "every order"]),
         ("Connection", "#f2f5fa", C["navy"], C["navy"], ["Writes the order", "into the ERP"])]
    w, g = 146, 27.5
    for i, (h, fl, st, hc, ls) in enumerate(B):
        x = 10 + i * (w + g)
        s += box(x, 14, w, 104, fl, st, [(h, 13, "700", hc)] + [(t, 13, "400", C["ink"]) for t in ls])
        if i: s += right(x - g, x, 66)
    s += rect(10, 142, 840, 56, "#fff", 8, f'stroke="{C["grey"]}" stroke-width="1.4" stroke-dasharray="6 4"')
    s += txt(430, 165, "Possible later step: an agent that runs the chain and chases missing details", 13.5, C["ink"], "middle", "700")
    s += txt(430, 184, "It would still rely on the same reading, rules, human release and connection", 13, C["mute"], "middle")
    return s + "</svg>"


FLOW = f.figure(flow(), "Three questions come before any AI. After that, what starts the work points to one of eight jobs.")

# ---------- tables ----------
T_NOAI = f.table(
    ["What you hear", "What it usually is", "What to do"],
    [["\"We retype customer details from the CRM into the ERP.\"", "Two systems with no link", "An integration, or a scheduled file import"],
     ["\"Nobody knows which orders are late until a customer calls.\"", "A missing report", "A daily late-order list from the ERP"],
     ["\"Half the requests arrive without the ceiling height.\"", "A form that asks too little", "Required fields and a drop-down list"],
     ["\"Anything over the credit limit needs the controller.\"", "A fixed rule", "An approval step in the software you own"],
     ["\"Everyone does it differently.\"", "No agreed process", "Agree and write down one way first"]],
    "Five complaints that sound like AI projects. The quoted lines are typical wording, written for this article.", num_cols=[], cls="prose")

T_TYPES = f.table(
    ["Job, with its technical name", "Problem it fits", "Data it needs", "How it usually fails", "Try this first"],
    [["<b>Read</b> (document reading)", "Staff key in data from emails, PDFs or scans", "Real samples of every layout, plus the correct entries to compare", "Misreads a digit or a line, most often on unusual layouts", "Ask senders for a standard form or file"],
     ["<b>Sort</b> (classification)", "Messages pile up in one inbox and someone decides who gets each", "Past messages, with the right category or person recorded", "Sends an urgent message to the wrong queue", "A web form with a drop-down list"],
     ["<b>Look</b> (computer vision)", "A person looks at every item for the same thing", "Photos from the real station, with good and bad items marked", "Works in the test, then fails when light or product changes", "Better lighting, a sample board, a go/no-go gauge"],
     ["<b>Answer</b> (document search, on screen, in chat or by phone)", "People interrupt a colleague, or call you, for facts you already hold", "Current, approved files in one place, a list of real questions, a route to a person", "Uses an outdated file, or promises something wrong", "A tidy folder, a one-page FAQ, a better web page"],
     ["<b>Draft</b> (generative AI)", "Staff write similar text again and again", "Good past examples, current facts such as prices, a style to follow", "Sounds right but states a wrong fact", "A template with fill-in fields"],
     ["<b>Forecast</b> (prediction)", "You must commit before you know the number", "Dated history with the actual outcome recorded", "Assumes next year looks like last year", "An average, or last year's figure for the same month"],
     ["<b>Watch</b> (anomaly detection)", "Trouble hides in thousands of normal records", "A long stretch of normal readings or transactions, saved with times", "Too many false alarms, so staff ignore it", "A high and low limit, or an exception report"],
     ["<b>Plan</b> (optimization)", "Many possible plans, many limits, one goal", "Correct times, capacities, costs and rules", "A perfect plan that nobody can follow", "A simple priority rule, such as earliest due date"]],
    "Eight types of AI, each named for the job it does. The names and the grouping are ours; the technical terms in brackets are what vendors use. The last column is usually cheaper to test, so start there.",
    num_cols=[], cls="prose air2-types")

T_ALD = f.table(
    ["Candidate", "Main type", "Also uses", "Simpler option to test or add", "What the data says today"],
    [["Order entry from emailed POs", "Read", "Fixed rules", "Ask the largest distributors for a standard order file", "Good: 260 orders a month, and the keyed orders show the right answers"],
     ["Quote drafting from past quotes", "Draft", "Answer", "One clean price sheet and a quote template", "Mixed: 4,300 quote files, won or lost known for only 71%"],
     ["Supplier invoice capture", "Read", "Fixed rules", "Check what the accounting software already includes", "Good: 380 invoices a month, already coded in the books"],
     ["Product and install-guide assistant", "Answer", "Draft", "One current folder, with old guides archived", "Good once out-of-date guides are removed"],
     ["Component demand forecast", "Forecast", "None", "Exponential smoothing in a spreadsheet, plus a reorder report", "Weak: duplicate items split the history, 14% lack a lead time"],
     ["Warranty email sorting", "Sort", "Read", "A web form with a product list and a photo upload", "Good: 150 emails a month to learn from"],
     ["Powder-coat inspection camera", "Look", "Watch", "Better light at the inspection point and a defect sample board", "None: no photos are kept"],
     ["Website chatbot", "Answer", "Draft", "A clearer product page and enquiry form", "Mixed: enquiries exist, approved answers do not"]],
    f"{CASE}'s eight candidates matched to types. Two are reading jobs and a third, warranty sorting, is a near neighbour, so one well-chosen tool may serve all three.",
    num_cols=[], cls="prose")

CHAIN = f.figure(chain(), f"{CASE}'s order entry idea. One step out of five is AI. The other four are what make it safe to use.")

# ---------- picker ----------
KINDS = [("read", "Read emails, PDFs or scans and pull out the facts"), ("sort", "Sort messages and send them to the right person"),
         ("see", "Judge how something looks"), ("find", "Answer questions from our own files"), ("write", "Write a first draft of something"),
         ("predict", "Estimate a future number or outcome"), ("odd", "Spot unusual records or readings"),
         ("plan", "Choose the best plan or schedule"), ("move", "Move data between two systems")]


def sel(id_, label, opts, sub=""):
    o = '<option value="">Choose one</option>' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    sb = f'<span class="ail-sub">{sub}</span>' if sub else ""
    return f'<div class="ail-f"><label for="{id_}">{label}{sb}</label><select id="{id_}">{o}</select></div>'


EX = [("Order entry from emailed POs", "read", "mostly", "many", "good", "high", "check"),
      ("Quote drafting from past quotes", "write", "mostly", "many", "part", "mid", "check"),
      ("Supplier invoice capture", "read", "mostly", "many", "good", "high", "check"),
      ("Product and install-guide assistant", "find", "no", "many", "good", "unk", "check"),
      ("Component demand forecast", "predict", "no", "na", "part", "unk", "check"),
      ("Warranty email sorting", "sort", "mostly", "many", "good", "mid", "check"),
      ("Powder-coat inspection camera", "see", "no", "na", "none", "unk", "check"),
      ("Website chatbot", "find", "no", "many", "part", "unk", "direct"),
      ("Retyping customers from CRM to ERP", "move", "yes", "same", "good", "unk", "check")]

PICK = f"""
<section class="calc" id="air2-pick" aria-label="Problem-to-type picker">
<p class="calc-t">Interactive: which type fits your problem?</p>
<p class="calc-i">It opens with {CASE}'s order entry problem. Load another example, or clear it and describe your own. Nothing is saved or sent.</p>
<div class="air2-top"><div class="ail-f"><label for="air2-ex">Load an {CASE} problem</label><select id="air2-ex">{"".join(f'<option value="{i}">{e[0]}</option>' for i, e in enumerate(EX))}<option value="own">My own problem</option></select></div>
<button type="button" class="ail-btn" id="air2-own">Clear and use my own</button></div>
<div class="ail-pol-grid"><div>
<div class="ail-f"><label for="air2-name">Problem name</label><input type="text" id="air2-name" maxlength="80" autocomplete="off"></div>
{sel("air2-kind", "1. What must the software do?", KINDS)}
{sel("air2-rule", "2. Could you write the decision as fixed rules?", [("yes", "Yes, completely"), ("mostly", "Mostly, with exceptions"), ("no", "No, it takes judgment")])}
{sel("air2-form", "3. How does the information arrive?", [("same", "Always the same form or file"), ("many", "Many layouts, or free text"), ("na", "As numbers, photos or readings")])}
{sel("air2-data", "4. What past examples do you have?", [("good", "Digital, with known answers"), ("part", "Some, but messy or incomplete"), ("none", "None, or only on paper")])}
{sel("air2-vol", "5. How often does it happen?", [("low", "Under 20 times a month"), ("mid", "20 to 200 times a month"), ("high", "Over 200 times a month"), ("unk", "We have not counted")])}
{sel("air2-out", "6. Who sees the result first?", [("check", "Our staff, who can correct it"), ("direct", "A customer, with no check")])}
</div><div class="ail-uh-res air2-res" id="air2-res" aria-live="polite"></div></div>
</section>"""

BODY = f"""
<p class="lead">Describe the problem in one sentence without using the word AI. That sentence usually tells you which type of AI fits, or that you do not need any. Most office and shop problems in a small firm come down to eight jobs that AI can do, and each one needs different data and fails in its own way. Several common problems are better solved by a rule, a report or a cleaner form.</p>

<p>This part gives you a table of the eight types, a decision flow, and a picker to try on your own list. You need no technical background. You do need to know how the work is done today.</p>

<h2>Say the problem without naming a tool</h2>
<p>"We need a chatbot" is a purchase looking for a reason. "Customers wait three days to learn whether a fixture is in stock" is a problem. The second sentence can be measured, and it leaves room for a cheap answer.</p>
<p>Use this pattern: <b>who</b> does <b>what</b>, <b>how often</b>, and <b>what goes wrong</b>. Here is one from {CASE}, the fictional 45-person light fixture maker that we follow through this series: "Office staff key 260 emailed purchase orders a month at 12 minutes each, and 4% contain an entry error."</p>
<p>Now circle the main verb. <em>Key in</em> points to reading. <em>Forward</em> points to sorting. <em>Look up</em> points to answering. <em>Write</em> points to drafting. <em>Guess</em> points to a forecast. <em>Inspect</em> points to a camera. The verb is a better guide than any product category, so we name the eight types by verb.</p>
<p>Two abbreviations come up often. The <b>ERP</b> is the main system for orders, inventory and purchasing. The <b>CRM</b> is the system that holds customers and sales enquiries.</p>

<h2>Three questions that come before AI</h2>
<p>The first rule in Google's guide for machine learning engineers is that it is fine to launch without machine learning, and to wait for data when the feature can do without it{cite('goog_rules')}. That advice suits a 45-person firm even better. Work down the left side of Figure 1 first.</p>
{FLOW}
<p>The first question catches more than people expect. If you can write every step as a fixed rule, and the information always arrives in the same form, ordinary software can do the job. It will give the same answer every time, and you can see why. AI gives a likely answer, which is a weaker promise.</p>
{T_NOAI}
<p>These fixes also make later AI work easier. A required field today is clean data next year. {plink(3)} shows how to find the retyping, and <a href="essentials-of-effective-process-documentation.html">writing the process down</a> deals with the last row.</p>

<h2>The eight types, side by side</h2>
<p>If the problem gets past those three questions, ask what starts the work. Something arrives, someone asks, or a decision is due. That leaves two or three rows of the table below. Read across: the data column tells you what to collect, and the failure column tells you what a person must check.</p>
{T_TYPES}
<p>About one Canadian business in five (19.2%) told Statistics Canada in spring 2026 that it had used AI to make goods or deliver services in the past year. Within that group, 34.5% used text analytics and 28.2% used chatbots or virtual agents, while 14.0% used image or pattern recognition and 4.6% used machine or computer vision{cite('sc_ai_q2')}. Tools that handle text are far more common than cameras. For a first project, that usually means more products to choose from and more people who have used them.</p>

<h2>Something arrives: read, sort, look</h2>
<p><b>Read.</b> The tool turns an email, PDF or scan into fields that your system can use. This is often the best first project, because you probably hold past examples already, with the right answer sitting in your ERP or accounting system. Good products attach a confidence score to most fields. Microsoft's documentation for its own service suggests using that score to decide which results pass and which go to a person, and it recommends human review for critical work{cite('ms_conf')}. Ask any vendor to show you the score and let you set the limit.</p>
<p><b>Sort.</b> The tool decides what a message is and who should get it: an order, a complaint, an invoice. It needs past messages with the right destination recorded. A wrong guess hides a message, so keep one person looking at the "not sure" pile every day.</p>
<p><b>Look.</b> A camera checks surfaces, counts parts or reads labels. A small plant rarely has many pictures of defects, so ask about methods that learn from good parts only. MVTec, which sells machine vision software, says its anomaly method trains on defect-free images and needs few of them{cite('mvtec_ad')}. Our own test on public images found that such methods still miss many defects at a strict setting. The details are in <a href="visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost.html">visual inspection with few defects</a>. Fix the light and the part position before you buy a camera.</p>

<h2>Someone asks: answer, draft</h2>
<p><b>Answer.</b> The tool looks in your own files first, then writes an answer from the passages it found. The technical name is retrieval-augmented generation, or RAG. Ask for a link to the source page in every answer. Ottawa's guide for federal staff makes the same two points for deployed tools: keep the model to the information you supply, and show links to authoritative sources{cite('tbs_genai')}. Bad answers have several causes: an old file that nobody deleted, a search that misses the right passage, or a model that misreads it. If your files must stay in the building, you can run a small version <a href="private-ai-assistant-on-your-own-pc-anythingllm-and-ollama.html">on your own PC</a>.</p>
<p>A chatbot or phone assistant is often the same thing with a different face, and others follow a script. The risk changes because a customer sees the answer before you do. A B.C. tribunal held Air Canada liable in 2024 after its website chatbot misinformed a traveller, and it rejected the idea that the chatbot answered for itself{cite('moffatt')}. Try the tool with your own staff first.</p>
<p><b>Draft.</b> Generative AI produces new text from patterns in the text it learned from. It is useful when a person knows the subject and wants a head start. The weakness is accuracy. The federal cyber security centre warns that the output can be incorrect, biased or make no sense{cite('cccs_genai')}. Give the tool your current prices and wording, and let someone who knows the job approve the result.</p>

<h2>A decision is due: forecast, watch, plan</h2>
<p><b>Forecast.</b> The tool estimates something you do not know yet, such as demand or a late payment. It learns from history, so the history must include what actually happened. Many firms save the quote and never record whether they won it. A standard forecasting textbook warns against fixed minimums for how much history is enough: the need grows with the noise in the data and the number of things the model has to estimate{cite('fpp_short')}. A simple method is the one to beat. When we <a href="do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products.html">tested forecasts on 3,000 products</a>, moving from a 13-week average to exponential smoothing (an average that gives recent weeks more weight) cut the error of the four-week total by 13%. A machine learning model used alone was within about 1% of that smoothing.</p>
<p><b>Watch.</b> The tool learns what normal looks like and flags the rest. It suits machine readings, expense claims and payments, where trouble is rare and hard to describe in advance. It needs saved readings. {CASE}'s powder-coat line shows its temperatures on a screen and stores nothing, so this type is out of reach until someone turns on logging.</p>
<p><b>Plan.</b> The tool searches for the best plan inside your limits: job sequence, truck routes, how to cut a sheet. It often needs no learning at all. It does need correct times and capacities. Simple rules go a long way here, as our <a href="why-the-erp-schedule-fails-on-the-shop-floor-finite-capacity-scheduling-rules-for-high-mix-manufacturers.html">shop-floor scheduling simulation</a> shows.</p>

<h2>Matching {CASE}'s eight candidates</h2>
<p>{plink(5)} shows how a workshop at {CASE} produced eight candidates. Before scoring any of them, the team matched each one to a type and wrote down the cheaper option beside it.</p>
{T_ALD}
<p>Three things came out of this exercise:</p>
<ol>
<li><b>Some ideas belong together.</b> Order entry and invoice capture are the same type, and warranty sorting is a near neighbour. They may share a tool, a test method and what the team learns.</li>
<li><b>Two ideas were not ready.</b> The inspection camera has no photos and the forecast has weak item data. Both need groundwork first, which costs little.</li>
<li><b>Some simple options stay whatever happens.</b> A clean price sheet helps quoting with or without AI. So does a better warranty form.</li>
</ol>
<p>Order entry also looks strong for a reason that has nothing to do with technology. Every order gets checked by a person, and the ERP already holds the right answers to test against. {plink(6)} puts scores on all eight.</p>

<h2>Real products combine types</h2>
<p>The eight types are for thinking, and vendors do not sell them so neatly. A quoting tool may read the request, find an answer in old quotes and draft a new one. That is three types, with three ways to fail. Ask the vendor to show each step on its own, using your documents.</p>
{CHAIN}
<p>Draw your own idea this way, with one box per step. Mark each box as AI, rule, person or connection. If you cannot say which step is AI, you are not ready to compare products. Our <a href="../ai-tools.html">AI Tools Landscape</a> lists products by category once you can.</p>

<h2>Where AI agents fit</h2>
<p>An agent is not a ninth job. It sits on top of the others. An agent uses a language model to decide the next step, then acts in your systems: it reads an email, looks up the order, updates a record and writes a reply. Each of those actions is still reading, answering or drafting underneath.</p>
<p>Anthropic, which builds AI models, separates agents from workflows, where the steps are fixed in advance. It suggests the simplest design that works, since agents cost more and one mistake can feed the next{cite('anth_agents')}. A fixed workflow fits {CASE}'s order entry, because the steps are the same every time.</p>
<p>Think about an agent when the path changes from case to case and each type underneath has already proved itself with a person checking. Our guide to <a href="ai-agents-101-and-how-to-use-them-to-improve-efficiency.html">AI agents for small businesses</a> covers good first tasks and guardrails.</p>

<h2>Try it on your own problem</h2>
{callout('A small test before you spend', '<p>Collect 20 to 30 real examples, including the ugly ones. Try the simpler option on them. Then try a tool on the same set. If the tool does not clearly beat the simple option, keep the simple option and move on. The count is our rule of thumb, enough to show obvious problems but too few to prove accuracy.</p>', 'key')}
<p>Answer six questions and the picker suggests a type, the nearest alternative and the data to gather. It will also tell you when to leave AI out. The volume bands are our rule of thumb. Treat the result as a starting point for discussion.</p>
{PICK}
<p>Do this for each problem on your list, with the person who does the work beside you. Then write one line per problem: the type, the simpler option, and the data you would need. Bring that page to {plink(5, "the use-case workshop in Part&nbsp;5")}. If you want the short strategic version first, the <a href="one-page-ai-strategy-for-smes.html">one-page AI strategy</a> groups use cases more broadly.</p>

<h2>Common questions</h2>
<h3>Can a general assistant such as ChatGPT, Copilot, Gemini or Claude do all eight?</h3>
<p>It can read, answer and draft well enough to test an idea, and many can read a photo or analyze a spreadsheet. A test in a chat window is still far from a daily process. You also need a connection to your systems, a record of what was done and a person's approval. Check your privacy terms before you paste in customer data.</p>
<h3>Which type is the safest first project?</h3>
<p>Usually reading or drafting for your own staff. The input already exists, a person sees the result before it matters, and each result can be checked against the original. Make that check a set step, because a wrong digit is easy to miss. Customer-facing chat is a poor place to start.</p>
<h3>How much data do we need?</h3>
<p>It depends on the type. Drafting and answering work from a modest set of good files. Forecasting needs dated history with outcomes. Cameras need photos from your own station. For a small firm, a modest set of records you trust is usually a better start than a large set you do not. {plink(4)} gives six tests you can run on a sample.</p>
<h3>What if two types seem to fit?</h3>
<p>Pick the one that uses data you already have and that leaves a person in charge of the result. You can add the second type later.</p>

<h2>Key takeaways</h2>
<ul>
<li>Describe the problem first, with a verb and a number. The verb points to the type.</li>
<li>Rule out a rule, a report, a cleaner form or a system connection before you consider AI.</li>
<li>Each of the eight types needs its own data. No records means no forecast, no early warning and no camera.</li>
<li>Know how your type fails, and put a person or a fixed rule at that point.</li>
<li>Products mix types, and agents sit on top of them. Test each step separately.</li>
</ul>
<p><b>Next:</b> {plink(3, 'Part 3, Map your systems before you buy AI')} looks at where your data lives and where people carry it by hand.</p>
"""

TYPES = {
    "read": ["Read (document reading)", "Real samples of every layout, with the correct entries to compare against.", "A standard form or file from the sender", "sort", "A misread digit or line, most often on unusual layouts."],
    "sort": ["Sort (classification)", "Past messages, with the right category or person recorded.", "A web form with a drop-down list", "read", "An urgent message sent to the wrong queue."],
    "see": ["Look (computer vision)", "Photos taken at the real station, with good and bad items marked.", "Better lighting, a sample board or a go/no-go gauge", "odd", "A change in light, angle or product."],
    "find": ["Answer (document search)", "Current, approved files in one place, a list of real questions and a route to a person.", "A tidy folder, a one-page FAQ or a better web page", "write", "An answer from an outdated file, or a wrong promise."],
    "write": ["Draft (generative AI)", "Past examples you are proud of, plus current facts such as prices and product names.", "A template with fill-in fields", "find", "A confident sentence with a wrong fact in it."],
    "predict": ["Forecast (prediction)", "Dated history that records what actually happened.", "An average, or last year's figure for the same month", "odd", "A sudden change that the history has never seen."],
    "odd": ["Watch (anomaly detection)", "A long stretch of normal readings or transactions, saved with times.", "A high and low limit, or an exception report", "predict", "So many false alarms that staff ignore them."],
    "plan": ["Plan (optimization)", "Correct times, capacities, costs and limits.", "A simple priority rule, such as earliest due date", "predict", "A plan that ignores a limit nobody wrote down."],
}

SCRIPT = "var EX=" + _json.dumps(EX) + ",T=" + _json.dumps(TYPES) + """;
function $(i){return document.getElementById('air2-'+i)}
var box=$('pick'); if(!box) return;
var F=['name','kind','rule','form','data','vol','out'], res=$('res'), ex=$('ex');
function p(label,text){var e=document.createElement('p');if(label){var b=document.createElement('b');b.textContent=label+' ';e.appendChild(b)}e.appendChild(document.createTextNode(text));res.appendChild(e)}
function tag(cls,text){var e=document.createElement('p'),s=document.createElement('span');s.className='ds-tag '+cls;s.textContent=text;e.appendChild(s);res.appendChild(e)}
function title(text){var e=document.createElement('p');e.className='air2-fit';e.textContent=text;res.appendChild(e)}
function draw(){
 var v={};F.forEach(function(k){v[k]=$(k).value});res.textContent='';
 var nm=v.name.trim();if(nm){var h=document.createElement('p');h.className='air2-nm';h.textContent=nm;res.appendChild(h)}
 if(!v.kind){p('','Start with question 1. The suggestion appears here.');return}
 if(v.kind==='move'){tag('mid','No AI needed');title('Connect the systems');
  p('Do this:','Set up an integration or a scheduled file import. The data is already digital, so nothing has to be read or guessed.');
  p('Data needed:','A matching customer number and item number in both systems.');
  p('Nearest alternative:','Read (document reading), only if one system cannot export and all you can get is a PDF or a printout.');return}
 var left=['rule','form','data','vol','out'].filter(function(k){return !v[k]}).length;
 var t=T[v.kind],r=T[t[3]];
 if(v.rule==='yes'||(v.kind==='read'&&v.form==='same')){tag('mid','No AI needed');
  title(v.rule==='yes'?'Use a rule, a report or a form':'Import the file or form directly');
  p('Why:',v.rule==='yes'?'You can write the whole decision down, so ordinary software can follow it and give the same answer every time.':'The layout never changes, so a simple import or an online form can place each field.');
  p('Try first:',t[2]+'.');p('If that falls short:',t[0]+'. '+t[1]);return}
 if(v.vol==='low'&&(v.kind==='read'||v.kind==='sort'||v.kind==='see')){tag('mid','No AI needed yet');title('Keep doing it by hand, with a better form or checklist');
  p('Why:','Under 20 times a month, setup and checking will probably cost more than the time you save.');
  p('Try first:',t[2]+'.');p('If volume grows:',t[0]+'. '+t[1]);return}
 var none=v.data==='none';
 tag(none?'bad':left?'mid':v.data==='part'?'mid':'good',none?'Not ready: collect data first':left?'Early view: '+left+' question'+(left>1?'s':'')+' left':v.data==='part'?'Possible fit: fix the data gaps':'Good fit to test');
 title('Best fit: '+t[0]);p('Nearest alternative:',r[0]+'.');p('Data needed:',t[1]);p('Try first:',t[2]+'.');p('Watch for:',t[4]);
 var n=[];
 if(none)n.push('You have nothing to learn from or test against. Start recording now and use the simpler option meanwhile.');
 if(v.data==='part')n.push('Clean only the records this problem needs, then check a sample.');
 if(v.rule==='mostly')n.push('Let fixed rules handle the clear cases and checks. Use AI only for the rest.');
 if(v.out==='direct')n.push('Have your own staff use it first. Do not let it answer outsiders unchecked at the start.');
 if(v.vol==='unk')n.push('Count how often this happens for two weeks before you spend money.');
 if(v.vol==='low')n.push('Volume is low, so the value must come from a better result and not from saved minutes.');
 if(n.length){p('Before you go further:','');var u=document.createElement('ul');n.forEach(function(s){var l=document.createElement('li');l.textContent=s;u.appendChild(l)});res.appendChild(u)}
}
function load(i){var e=EX[i];F.forEach(function(k,j){$(k).value=e[j]});draw()}
function own(){F.forEach(function(k){$(k).value=''});ex.value='own';draw();$('name').focus()}
ex.addEventListener('change',function(){if(ex.value==='own'){F.forEach(function(k){$(k).value=''});draw()}else load(+ex.value)});
$('own').addEventListener('click',own);
F.forEach(function(k){$(k).addEventListener(k==='name'?'input':'change',draw)});
ex.value='0';load(0);
"""

CSS = """
.air .air2-top{display:flex;flex-wrap:wrap;gap:0 14px;align-items:flex-end;margin-bottom:6px}
.air .air2-top .ail-f{flex:1 1 240px;min-width:0}
.air .air2-top .ail-btn{margin:0 0 12px}
.air #air2-pick .ail-f input,.air #air2-pick .ail-f select{width:100%;box-sizing:border-box;min-width:0}
.air .air2-res{position:sticky;top:90px;padding:14px 18px;font-size:15px}
.air .air2-res p{margin:0 0 9px}
.air .air2-nm{color:var(--ec-mute);overflow-wrap:anywhere}
.air .air2-res .air2-fit{font-size:19px;font-weight:700;color:var(--ec-navy);line-height:1.3}
.air .air2-types td:first-child{min-width:9em}
@media (max-width:980px){.air .air2-res{position:static}}
"""
