"""AI Readiness series, Part 1: what an AI readiness assessment covers and the outputs to hold at the end (rewrite of the June 2026 post)."""
import json as _json
from aircommon import Fig, callout, plink, cite, svg_open, txt, rect, line, C, CASE, SLUGS, AIL

TITLE = "What an AI Readiness Assessment Covers, and What You Should Have at the End"
DESC = "What AI readiness means, the six areas an assessment checks, a week-by-week plan with hours, the outputs to expect, and a free readiness gap check."
TAGS = ["AI readiness", "AI readiness assessment", "AI readiness checklist", "AI adoption", "SME AI plan", "AI strategy", "Digital transformation"]

SRC = {
    "ised_guide": ("Innovation, Science and Economic Development Canada: Implementation guide for managers of artificial intelligence systems (page modified 6 March 2025)",
                   "https://ised-isde.canada.ca/site/ised/en/node/280"),
    "cyber_gen": ("Canadian Centre for Cyber Security: Generative artificial intelligence, ITSAP.00.041 (December 2025)",
                  "https://www.cyber.gc.ca/en/guidance/generative-artificial-intelligence-ai-itsap00041"),
}

f = Fig()

# area, question, levels 1-5, Alderlight score, next step text, link href, link text
AREAS = [
    ("Goals", "Do you know which business result AI should improve?",
     ["Nobody can say which business result AI is for.",
      "There are general aims, such as saving time, with no numbers.",
      "One or two aims have a number, but nobody owns them.",
      "Two or three priorities have a number today and a target.",
      "As level 4, and each priority has an owner, a budget limit and a review date."],
     4, "Turn a general aim into a problem with a number and an owner.", SLUGS[5] + ".html", "Part 5: run a use-case workshop"),
    ("Process", "Is the work done the same way each time, and is it written down?",
     ["Each person does the work their own way.",
      "There is a usual way, but only a few people know it.",
      "The main steps are agreed. Exceptions are handled from memory.",
      "Main steps and common exceptions are written down and followed.",
      "As level 4, and time and errors are measured every month."],
     3, "Write down the steps, handoffs and exceptions for one workflow.", SLUGS[3] + ".html", "Part 3: map systems and handoffs"),
    ("Systems", "Can information move between your systems without retyping?",
     ["Most records are on paper or in personal files.",
      "Core systems exist, but people retype between most of them.",
      "Some systems share data. Others only allow a manual export.",
      "Main systems share data on a schedule, and vendors document how to connect.",
      "Main systems are connected, access is controlled and links are monitored."],
     2, "List every system and every place where people retype.", SLUGS[3] + ".html", "Part 3: map systems and handoffs"),
    ("Data", "Are the records complete, current and free of duplicates?",
     ["Nobody knows where the right record is kept.",
      "The records are digital, but gaps and duplicates are common.",
      "Gaps are being fixed, and key records are good enough for simple reports.",
      "Each key record has one home and an owner, and passes regular checks.",
      "As level 4, and past results, such as won or lost, are recorded every time."],
     2, "Test a sample of the records your first use case needs.", SLUGS[4] + ".html", "Part 4: test your data"),
    ("People", "Do people have the time, skill and willingness to change how they work?",
     ["Nobody has time, and the subject causes worry.",
      "One or two people are keen. Managers have not discussed it.",
      "Managers support it and some staff use AI, with little training.",
      "A named person has weekly time for it, and the first team is trained.",
      "As level 4, and staff suggest, test and improve uses themselves."],
     3, "Bring the people who do the work into the choice early.", SLUGS[5] + ".html", "Part 5: run a use-case workshop"),
    ("Rules", "Is it clear which tools and information are allowed, and who checks the output?",
     ["Staff may be using AI tools, and nobody has asked.",
      "Some advice was given aloud. Nothing about AI is in writing.",
      "A short written rule covers approved tools and banned information.",
      "Written rules also say who checks AI output and who handles a mistake.",
      "As level 4, and each AI use has a risk check that is reviewed on a set date."],
     2, "Write a one-page rule, then check the risk of one use case.", SLUGS[7] + ".html", "Part 7: do a risk check"),
]
assert sum(a[3] for a in AREAS) == 16

# hours: Dana, operations, sales, controller, purchasing, staff, outside IT (this part's example only)
HRS = [[2, 3, 2, 1, 1, 0, 1], [0, 4, 2, 1, 1, 6, 0], [0, 4, 0, 2, 2, 2, 4], [0, 4, 2, 4, 4, 4, 2], [4, 4, 4, 4, 4, 12, 2], [3, 4, 2, 2, 1, 2, 2], [3, 6, 2, 3, 1, 0, 1]]
WK, WHO = [sum(r) for r in HRS], [sum(c) for c in zip(*HRS)]
assert sum(WK) == 124 and WHO == [12, 29, 14, 17, 14, 26, 12]


def head(x, y, d, col):
    """Arrowhead with its tip at x, y; the line ends at the middle of the flat back."""
    p = {"r": f"{x},{y} {x-9},{y-5} {x-9},{y+5}", "d": f"{x},{y} {x-5},{y-9} {x+5},{y-9}"}[d]
    return f'<polygon points="{p}" fill="{col}"/>'


def fig_path():
    w, h = 860, 424
    s = svg_open(w, h, "The assessment path over seven weeks. Row one: agree goals, walk the work, map the systems, test the data. Row two: run the workshop, "
                       "score and check risk, write the plan, then decide go, fix first or stop. Stop checks come after weeks 1, 4 and 6.")
    bw, bh, gap, x0, y1, y2 = 185, 150, 40, 0, 12, 234
    X = [x0 + i * (bw + gap) for i in range(4)]
    B = [("Week 1", "Agree the goals", ["First meeting, scope,", "two or three priorities"], "Goals page", 1),
         ("Week 2", "Walk the work", ["Sit with the people", "who do each job"], "Process notes", 0),
         ("Week 3", "Map the systems", ["Applications, links,", "manual handoffs"], "Systems map", 0),
         ("Week 4", "Test the data", ["Sample key records", "and count the faults"], "Data inventory", 1),
         ("Week 5", "Run the workshop", ["Pain points first,", "then AI candidates"], "Use-case cards", 0),
         ("Week 6", "Score and check risk", ["Rank the candidates,", "test the leader"], "Scores, risk check", 1),
         ("Week 7", "Write the plan", ["Requirements, cost", "ceiling, next steps"], "Readiness plan", 0)]
    for i, (wk, t, sub, out, stop) in enumerate(B):
        x, y = X[i % 4], y1 if i < 4 else y2
        s += rect(x + 1, y, bw - 2, bh, "#f6f8fb", 8, f'stroke="{C["teal"]}" stroke-width="1.5"')
        s += txt(x + 14, y + 24, wk, 13, C["teal"], weight="700") + txt(x + 14, y + 47, t, 15, C["navy"], weight="700")
        s += txt(x + 14, y + 69, sub[0], 13, C["mute"]) + txt(x + 14, y + 87, sub[1], 13, C["mute"])
        s += rect(x + 12, y + 104, bw - 24, 32, "#dff0ee", 6) + txt(x + bw / 2, y + 125, out, 13, "#0a4f4a", "middle", "700")
        if stop:
            s += rect(x + bw - 86, y + 9, 74, 21, "#fdf0d8", 10, 'stroke="#e9a23b"') + txt(x + bw - 49, y + 24, "Stop check", 12, "#7a4a00", "middle", "600")
    x, y = X[3], y2
    s += rect(x + 1, y, bw - 2, bh, C["navy"], 8) + txt(x + 14, y + 24, "Decision", 13, "#bfe3df", weight="700") + txt(x + 14, y + 47, "The owner decides", 15, "#fff", weight="700")
    for k, t in enumerate(["Go: start one pilot", "Fix first: one gap", "Stop: no case yet"]): s += txt(x + 14, y + 76 + k * 22, t, 13, "#fff")
    a = C["navy"]
    for yy in (y1, y2):
        for i in range(3):
            s += line(X[i] + bw, yy + bh / 2, X[i + 1] - 8, yy + bh / 2, a, 2) + head(X[i + 1], yy + bh / 2, "r", a)
    cx, cy, mid, ex = X[3] + bw / 2, y1 + bh, (y1 + bh + y2) / 2, X[0] + bw / 2
    s += f'<polyline points="{cx},{cy} {cx},{mid} {ex},{mid} {ex},{y2-8}" fill="none" stroke="{a}" stroke-width="2"/>' + head(ex, y2, "d", a)
    s += rect(0, 396, 14, 14, "#dff0ee", 3) + txt(22, 408, "What you hold at the end of the week", 13, C["mute"])
    s += rect(290, 396, 14, 14, "#fdf0d8", 3, 'stroke="#e9a23b"') + txt(312, 408, "A point where stopping is a sensible result", 13, C["mute"])
    return s + "</svg>"


def fig_scores():
    w, h = 860, 292
    s = svg_open(w, h, "Alderlight's readiness scores out of 5: " + ", ".join(f"{a[0].lower()} {a[3]}" for a in AREAS) + ". Total 16 of 30.")
    x0, step, y0, rh = 130, 118, 22, 37
    for v in range(6): s += line(x0 + v * step, y0 - 6, x0 + v * step, y0 + 6 * rh, "#dde3ea") + txt(x0 + v * step, y0 + 6 * rh + 20, v, 13, C["mute"], "middle")
    for i, a in enumerate(AREAS):
        y, v = y0 + i * rh, a[3]
        s += txt(x0 - 14, y + 19, a[0], 15, C["ink"], "end", "600") + rect(x0, y + 2, v * step, 25, C["red"] if v <= 2 else C["teal"], 3)
        s += txt(x0 + v * step + 10, y + 20, v, 15, C["ink"], weight="700")
    s += rect(x0, 276, 13, 13, C["red"], 2) + txt(x0 + 20, 288, "2 or lower: look here first", 13, C["mute"]) + rect(x0 + 230, 276, 13, 13, C["teal"], 2) + txt(x0 + 250, 288, "3 or higher", 13, C["mute"])
    return s + "</svg>"


T_AREAS = f.table(
    ["Area", "What you look at", "Who to ask", "A sign it needs work"],
    [["1. Goals", "The two or three results that matter this year, with today's number and a target", "Owner, managers", "The goal is \"use AI\""],
     ["2. Process", "Steps, waiting time, exceptions and errors in the main workflows", "The people who do the work", "Three people describe the job three ways"],
     ["3. Systems", "Applications, how they connect, and where people retype", "System users, IT provider, vendors", "A spreadsheet sits between two systems"],
     ["4. Data", "Where key records live, and how complete and current they are", "Controller, purchasing, sales", "Nobody is sure which customer list is the right one"],
     ["5. People", "Time, skills, worries, and who would own a pilot", "Managers and staff", "Everyone likes the idea and nobody has an hour"],
     ["6. Rules", "Approved tools, private information, checking of output, who is accountable", "Owner, IT provider, privacy contact", "Staff use personal AI accounts for work"]],
    "The six areas of an AI readiness assessment.", num_cols=[], cls="prose")

T_CASE = f.table(
    ["Area", "Score", "Why"],
    [["Goals", "4", "Three 2027 priorities have a number today and a target. Quote replies, for example, should fall from 3.5 business days to 1. No budget limit is set yet, so it is not a 5."],
     ["Process", "3", "Order entry follows written steps. Quoting depends on who does it, and its exceptions live in people's heads."],
     ["Systems", "2", "Ten systems, and only two links run without a person: website to CRM, and a nightly file from the ERP to accounting. CRM details, quotes and bills of materials are all retyped into the ERP. The powder-coat line shows its readings but does not save them."],
     ["Data", "2", "Of 6,200 items, 8% are duplicates and 14% have no lead time. Won or lost is recorded for only 71% of past quotes."],
     ["People", "3", "Managers support the work. Only 4 of 6 sales staff use the CRM, and IT help is on site one day a week."],
     ["Rules", "2", "Dana has told staff to be careful with customer information. Nothing about AI is written down."],
     ("b", ["Total", "16 of 30", "The three 2s matter more than the total"])],
    f"Alderlight's readiness scores and the reason for each.", num_cols=[1], cls="prose")

T_WEEKS = f.table(
    ["Week", "Work done", "Who takes part", "Hours", "In hand by Friday"],
    [["1", "First meeting. Agree the priorities, the scope and who leads", "Dana, all four managers, IT provider", str(WK[0]), "Goals page and list of people to see"],
     ["2", "Sit with staff as they quote, enter orders and process invoices", "Operations, sales, controller, purchasing, order and quoting staff", str(WK[1]), "Process notes with volumes and minutes"],
     ["3", "Two short sessions to list systems and trace each handoff", "Operations, purchasing, controller, order desk, IT provider; others for part of a session", str(WK[2]), "Systems map and gap list"],
     ["4", "Pull samples of items, customers, quotes and bills of materials", "Four managers, office staff, IT provider", str(WK[3]), "Data inventory with fault rates"],
     ["5", "Half-day use-case workshop", "Dana, four managers, three staff, IT provider for the second half", str(WK[4]), "Eight use-case cards"],
     ["6", "Score the candidates, then do a risk check on the leader", "Dana, four managers, one staff member, IT provider", str(WK[5]), "Scoring sheet and risk check"],
     ["7", "Write requirements and the cost ceiling. Decide", "Dana, four managers, IT provider", str(WK[6]), "Readiness plan and a decision"],
     ("b", ["", "Total", "", str(sum(WK)), ""])],
    f"Alderlight's seven weeks. Hours are the combined time of everyone involved and are part of this example.", num_cols=[3], cls="prose air1-wk")

T_HELP = f.table(
    ["", "Do it yourself", "Bring in help"],
    [["Works well when", "One site, few systems, and a manager who can protect about half a day a week", "Several sites, many systems, sensitive data, or managers who disagree"],
     ["Main strength", "You know the business, and the knowledge stays inside", "Outsiders ask the obvious questions, and the work keeps moving"],
     ["Main risk", "Urgent work wins and week 3 never happens", "You get a tidy report that nobody inside owns"],
     ["How to reduce it", "Book all seven weeks at the start. Ask someone from another department to challenge the scores", "Agree the six outputs in writing. Keep every working file, not only the slides"],
     ["Warning sign", "Every area scores 4", "The adviser also sells the tool being recommended, and has not told you"]],
    "Doing the assessment yourself or with help.", num_cols=[], cls="prose")

_rows = "".join(
    f'<fieldset class="air1-row" data-i="{i}"><legend><b>{i+1}. {n}</b><span>{q}</span></legend><div class="air1-pills">'
    + "".join(f'<label><input type="radio" name="air1-a{i}" id="air1-a{i}-{v}" value="{v}"{" checked" if v == s else ""} aria-label="{n}, level {v}: {lv[v-1]}"><span aria-hidden="true">{v}</span></label>' for v in range(1, 6))
    + f'</div><p class="air1-now" id="air1-now{i}"></p><details><summary>See all five levels<span class="air1-sr"> for {n}</span></summary><ol>' + "".join(f"<li>{t}</li>" for t in lv) + "</ol></details></fieldset>"
    for i, (n, q, lv, s, *_r) in enumerate(AREAS))

TOOL = f"""
<section class="calc" id="air1-tool" aria-label="Readiness gap check">
<p class="calc-t">Readiness gap check</p>
<p class="calc-i">It opens with Alderlight's scores. Choose <b>Score my business</b> to start with a blank sheet. Pick the level that is true today, and if you are between two, take the lower one. Nothing is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" id="air1-ex" class="on" aria-pressed="true">{CASE} example</button><button type="button" id="air1-own" aria-pressed="false">Score my business</button></div>
<div class="air1-grid"><div class="air1-rows">{_rows}</div>
<div class="air1-out"><div id="air1-out" aria-live="polite"></div><button type="button" class="ail-btn" id="air1-copy">Copy my result</button><span class="ail-copied" id="air1-msg" role="status"></span></div></div>
</section>"""

BODY = f"""
<p class="lead">An AI readiness assessment is six to eight weeks of part-time work that answers one question: which use of AI should this business try first, and what must be fixed before it starts? It looks at six areas: goals, process, systems, data, people and rules. At the end you should hold six documents, a chosen use case and a decision.</p>
<p>This article explains what gets looked at, who needs to be in the room, how many hours it takes and when to stop early. A fictional Vancouver manufacturer, {CASE}, serves as the worked example here and in the rest of the series.</p>

<h2>What is AI readiness?</h2>
<p><b>AI readiness is how well prepared a business is to use AI for a specific job, safely and with a result it can measure.</b> The words "for a specific job" matter. A company can be ready to use AI to read purchase orders and far from ready to use it to forecast demand, because the two jobs need different data.</p>
<p>That is why a single readiness score tells you little. The useful result is a list of gaps, each tied to something you want to do.</p>
<p>Readiness does not mean perfect data or a data science team. It means you know which problem you are solving, you can reach the information it needs, someone owns the result, and a person will catch mistakes.</p>

<h2>Why check before you buy</h2>
<p>Interest is rising quickly. In the third quarter of 2026, about one in four Canadian businesses planned to use AI within a year, against 14.5% a year earlier{cite('sc_cbs_q3')}. Among firms with 20 to 99 employees, 22.3% named privacy or cyber security as something that limits their use of AI, and 15.1% named cost{cite('sc_ai_q2')}.</p>


<h2>The six areas an assessment looks at</h2>
<p>Each area has its own questions and its own people. Talk to those who do the work as well as those who manage it, because their answers often differ. The difference is a finding.</p>
{T_AREAS}
<p>Some checklists treat change management as a separate area. Here it sits under people, since the questions are the same: who is affected, what worries them and what help they need.</p>
<p>Rules deserve attention even in a small firm. Canada's privacy regulators say existing privacy law covers organizations that use generative AI (tools that write text or make images) as well as those that build it{cite('opc_genai')}. The Canadian Centre for Cyber Security advises keeping personal and sensitive company information out of AI prompts, and checking output before acting on it{cite('cyber_gen')}.</p>

<h2>Meet {CASE}</h2>
<p>{CASE} makes standard and custom commercial light fixtures in Vancouver. It has 45 people, one site and $11 million in sales, mostly to electrical distributors and contractors in Western Canada. Dana owns it. An operations manager, a sales manager, a controller and a purchasing lead run the departments. IT support comes from an outside provider one day a week.</p>
<p>Dana has three priorities for 2027:</p>
<ul>
<li>Answer quote requests within 1 business day. It takes 3.5 now.</li>
<li>Cut sales orders with an entry error from 4% to 1%.</li>
<li>Grow sales 10% without adding office staff.</li>
</ul>
<p>None of these mentions AI. That is a good sign, because it leaves room for the answer to be something simpler.</p>
{f.figure(fig_scores(), f"Alderlight's scores by area. Three of the six are at 2.")}
<p>ERP is the main business system for orders, stock and purchasing. CRM is the customer and sales database. A bill of materials is the list of parts in a product.</p>
{T_CASE}
<p>A total of 16 of 30 is neither a pass nor a fail. It points to the work: three areas need attention, and only as far as the first project requires. {CASE} does not need to clean all 6,200 items before it starts. It needs the items and customers that appear on its purchase orders to be right.</p>

<h2>Check your own gaps</h2>
{TOOL}
<p>Try it twice. Fill it in alone, then ask a manager to do the same without seeing your answers. Where you differ by two levels or more, talk about it before week 1.</p>

<h2>The seven weeks, step by step</h2>
<p>Alderlight will do this in January and February 2027. Seven weeks is our estimate for a firm of this size. A 15-person business with four systems may finish in less. A firm with several sites should allow eight weeks or more. The work is spread out so that nobody leaves their job to do it.</p>
{f.figure(fig_path(), "The assessment path from first meeting to plan. Each week ends with something written down.")}
{T_WEEKS}
<p>The load is uneven. The operations manager leads and spends {WHO[1]} hours. The controller spends {WHO[3]}, the sales manager {WHO[2]}, the purchasing lead {WHO[4]} and Dana {WHO[0]}. Staff who do the daily work give {WHO[5]} hours between them, and the IT provider {WHO[6]}.</p>
<p>Put a price on that time. The {sum(WK) - WHO[6]} internal hours at Alderlight's loaded office cost of $38 an hour come to about $4,300. Loaded cost means wages plus benefits and payroll costs. Managers cost more than that average, so treat it as the low end, then add the provider's bill, any adviser's fee and the workshop facilitator's time.</p>

<h3>How to start week 1</h3>
<ol>
<li>Name one person to lead. Give that person about half a day a week, in writing.</li>
<li>Agree the two or three business results that matter. Write today's number beside each.</li>
<li>Choose the workflows to look at. Three or four is plenty.</li>
<li>Book every session for all seven weeks now, including the final decision meeting.</li>
<li>Tell staff what is happening and why. Say plainly whether jobs are affected. If you do not know yet, say that.</li>
</ol>

<h2>What you should have at the end</h2>
<p>An assessment that ends with a presentation and nothing else has fallen short. Ask for these six working documents, in formats you can edit:</p>
<ol>
<li><b>Systems map.</b> Every application, who uses it, what connects to what, and where people retype. {plink(3)} shows how to draw it.</li>
<li><b>Data inventory.</b> Each key record, where the official copy lives, who owns it and the fault rate you measured. See {plink(4)}.</li>
<li><b>Use-case cards.</b> One page per idea: the problem, today's numbers, who does the work, what AI would do and what a person still checks. {plink(5)} covers the workshop that produces them.</li>
<li><b>Scoring sheet.</b> The candidates ranked on value and feasibility, with the reason for each score. See {plink(6)}.</li>
<li><b>Risk check.</b> What could go wrong with the leading use case, what will catch it, and what would make you stop. See {plink(7)}.</li>
<li><b>Readiness plan.</b> Requirements, cost ceiling, owner, dates, and the gaps to fix first. {plink(9)} turns it into one page.</li>
</ol>
<p>The federal guide for managers of AI systems gives similar advice. It suggests assessing foreseeable harm and reviewing it regularly, and keeping system records such as risk assessments and incident reports in one central place{cite('ised_guide')}. Your six documents are the start of that file.</p>
<p>There is a simple test. Give the set to a manager who missed the meetings. If they can say what comes first, why, and what it may cost, the work is done.</p>
<p>At {CASE}, eight candidates come out of week 5. The one that leads is order entry: AI reads purchase orders that arrive by email and drafts the sales order, and a person checks and releases every one. The pilot is planned for 90 days from March 2027. Our leadership series allows two or three quick wins in six months. If this is your first, start with one.</p>

<h2>Do it yourself, or get help?</h2>
<p>In our view, a firm under 50 people can do most of this itself with the guides in this series. The hard part is protecting the time and being honest about the scores.</p>
{T_HELP}
<p>A middle path often works: run weeks 1 to 4 yourself, then bring in someone neutral for the workshop and the scoring. Chmltech does this work with small and mid-sized firms, and our <a href="../digital-assessment.html">free Digital Assessment</a> is a quick first look.</p>

<h2>When to stop, and when to skip it</h2>
<p>Stopping early can save a lot of money. Build in three stop checks:</p>
<ul>
<li><b>After week 1:</b> stop if nobody can name a business result with a number. Settle the priorities first. Our <a href="{AIL.SLUGS[2]}.html">one-page AI strategy</a> guide can help.</li>
<li><b>After week 4:</b> pause if the records you need do not exist or cannot be taken out of the system. You have found your next project, and it is not an AI project.</li>
<li><b>After week 6:</b> stop if the best candidate saves too little to matter, or if a mistake could cause harm that a person would not catch in time.</li>
</ul>
<p>Some businesses should skip a full assessment:</p>
<ul>
<li><b>You only want help with writing and meeting notes.</b> Pick one approved business tool, write a one-page rule on what must not go into it, train people for an hour and begin.</li>
<li><b>You already know the fix.</b> If two systems need a standard connector, buy the connector.</li>
<li><b>You are very small.</b> With fewer than about ten people and one main system, an afternoon with the gap check may be enough.</li>
<li><b>The main system is about to be replaced.</b> Finish that first, and write AI access and data export into its requirements.</li>
<li><b>Cash is tight or a crisis is under way.</b> The assessment will still be useful in six months.</li>
</ul>
<p>AI may also have little to offer you today. In the second quarter of 2026, four in ten Canadian businesses said it was not relevant to them{cite('sc_ai_q2')}. Some will be right. A short check costs little and tells you which group you are in.</p>

<h2>Five mistakes that waste the effort</h2>
<ul>
<li><b>Choosing the tool first.</b> The assessment then becomes a search for reasons to buy it.</li>
<li><b>Asking only managers.</b> The spreadsheet that holds the process together is usually known only to the person who made it.</li>
<li><b>Guessing the data scores.</b> Pull 50 records and count. It takes an hour or two and replaces a guess with a count.</li>
<li><b>Fixing everything.</b> Clean what the first use case needs. Leave the rest on a list.</li>
<li><b>Letting it drift.</b> After three months the numbers are old and people have lost interest.</li>
</ul>

<h2>How the rest of the series fits</h2>
<p>Each part covers one piece of the work, and you can read them in the order you need.</p>
<ul>
<li>{plink(2)} matches problems to eight types of AI. Read it before the workshop.</li>
<li>{plink(3)} and {plink(4)} cover weeks 3 and 4: systems, then data.</li>
<li>{plink(5)} and {plink(6)} cover the workshop and the scoring.</li>
<li>{plink(7)}, {plink(8)} and {plink(9)} cover the risk check, the choice between buying and building, and the plan.</li>
</ul>
<p>This series does not test leadership. For that, use the <a href="../ai-leadership-scorecard.html">AI leadership scorecard</a> and read about <a href="{AIL.SLUGS[1]}.html">the decisions only an owner can make</a>. If you are thinking about AI agents, which carry out several steps on their own, our paper on <a href="agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption.html">agent readiness</a> covers the extra groundwork.</p>

<h2>Common questions</h2>
<h3>How is AI readiness measured?</h3>
<p>Rate each of the six areas from 1 to 5 against written descriptions, using evidence such as a data sample or a systems list. Then look at the lowest scores. A total hides a serious gap, because a 5 for goals cannot make up for a 1 for data.</p>
<h3>Does our data have to be clean first?</h3>
<p>No. It has to be good enough for the first use case, and you have to know where it is weak. Drafting an email needs very little of your data. Forecasting demand needs years of clean history.</p>
<h3>How is this different from a digital assessment?</h3>
<p>A digital assessment asks whether your systems and processes serve the business as a whole. An AI readiness assessment is narrower. It ends with one chosen use of AI and what that use needs. If systems and data both score 1, start with the digital one.</p>
<h3>How often should we repeat it?</h3>
<p>Do the full assessment once. After that, spend an hour on the scores every six months, or whenever a main system, a key person or a privacy rule changes.</p>

<h2>Key takeaways</h2>
<ul>
<li>AI readiness is about a specific job. Ask "ready for what?" before you score anything.</li>
<li>Look at six areas: goals, process, systems, data, people and rules. The lowest scores matter more than the total.</li>
<li>Plan for six to eight weeks of part-time work. Alderlight's seven weeks take {sum(WK)} hours across everyone involved.</li>
<li>Finish with six documents: systems map, data inventory, use-case cards, scoring sheet, risk check and plan.</li>
<li>Stop when there is no clear goal, no usable data or no case worth the cost. Skip it when a simple tool or connector will do.</li>
</ul>
<p><b>Next:</b> {plink(2, 'Part 2')} starts from the problem and shows which of eight types of AI fits, and when you need none.</p>
"""

SCRIPT = "var A=" + _json.dumps([dict(n=a[0], lv=a[2], ex=a[3], fix=a[4], href=a[5], lt=a[6]) for a in AREAS]) + ";" + r"""
var box=document.getElementById('air1-tool'); if(!box) return;
var out=document.getElementById('air1-out'),ex=document.getElementById('air1-ex'),own=document.getElementById('air1-own'),
    copy=document.getElementById('air1-copy'),msg=document.getElementById('air1-msg'),last='';
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function val(i){var r=box.querySelector('input[name="air1-a'+i+'"]:checked');return r?+r.value:0}
function verdict(v){var min=Math.min.apply(null,v);
 if(v[0]<=1)return ['Set the goals first','Without a business result to aim for, the other five scores have nothing to serve. Settle that before you book an assessment.'];
 if(min===1)return ['Fix the lowest area first','A score of 1 can stop a project on its own. Spend a few weeks raising it to a 2 or 3, then start the full assessment.'];
 if(min===2)return ['An assessment is worth doing','You have enough to begin. Close the gaps below only as far as your first use case needs.'];
 if(min===3)return ['You can move quickly','No area is weak enough to hold you back. Do a short check of systems and data, then go to the use-case workshop.'];
 return ['You may not need a full assessment','Choose a use case, check its risk and plan a pilot. Ask someone from another department to test these scores first.']}
function draw(){var v=A.map(function(a,i){return val(i)}),done=v.filter(Boolean).length;
 A.forEach(function(a,i){document.getElementById('air1-now'+i).textContent=v[i]?'Level '+v[i]+': '+a.lv[v[i]-1]:'Not scored yet. Read the five levels and pick one.'});
 out.textContent='';msg.textContent='';copy.hidden=done<A.length;
 if(done<A.length){out.appendChild(el('p','air1-head','Your result'));out.appendChild(el('p','',done+' of 6 areas scored. Your result appears when all six are done.'));last='';return}
 var tot=v.reduce(function(a,b){return a+b},0),min=Math.min.apply(null,v),d=verdict(v),bars=el('div','ail-bars');
 out.appendChild(el('p','air1-head',d[0]));out.appendChild(el('p','',d[1]));
 A.forEach(function(a,i){var r=el('div','ail-bar'),t=el('span','bt'),f=el('span','bf '+(v[i]<=2?'bad':v[i]===3?'mid':'good'));f.style.width=v[i]*20+'%';t.appendChild(f);
  r.appendChild(el('span','',a.n));r.appendChild(t);r.appendChild(el('span','bv',v[i]));bars.appendChild(r)});
 out.appendChild(bars);out.appendChild(el('p','air1-tot','Total '+tot+' of 30. The lowest scores matter more than the total.'));
 var lines=['AI readiness gap check',d[0]+'. '+d[1],''];A.forEach(function(a,i){lines.push(a.n+': '+v[i]+' of 5. '+a.lv[v[i]-1])});lines.push('Total: '+tot+' of 30');
 if(min<4){var weak=[];A.forEach(function(a,i){if(v[i]===min)weak.push(a)});
  out.appendChild(el('p','air1-sub',weak.length===6?'All six areas score the same':weak.length>1?'Weakest areas':'Weakest area'));lines.push('','Work on next:');
  var ul=el('ul','air1-weak');weak.forEach(function(a){var li=el('li'),k=el('a','',a.lt);k.href=a.href;li.appendChild(el('b','',a.n+'. '));li.appendChild(document.createTextNode(a.fix+' '));li.appendChild(k);ul.appendChild(li);lines.push('- '+a.n+': '+a.fix+' ('+a.lt+')')});out.appendChild(ul)}
 else{var p=el('p','','Go to '),q=el('a','','Part 7: do a risk check');q.href=A[5].href;p.appendChild(q);p.appendChild(document.createTextNode(' once you have a use case.'));out.appendChild(p)}
 last=lines.join('\n')}
function mode(m){[ex,own].forEach(function(b){var on=(b===ex)===m;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})}
function load(isEx){A.forEach(function(a,i){box.querySelectorAll('input[name="air1-a'+i+'"]').forEach(function(r){r.checked=isEx&&+r.value===a.ex})});
 box.querySelectorAll('details').forEach(function(d){d.open=!isEx});mode(isEx);draw()}
ex.addEventListener('click',function(){load(true)});own.addEventListener('click',function(){load(false)});
box.addEventListener('change',function(){mode(A.every(function(a,i){return val(i)===a.ex}));draw()});
function old(){var t=document.createElement('textarea'),ok=false;t.value=last;t.style.position='fixed';t.style.opacity='0';box.appendChild(t);t.select();try{ok=document.execCommand('copy')}catch(e){}t.remove();copy.focus();return ok}
function said(ok){msg.textContent=ok?'Copied':'Could not copy. Select the text above instead.'}
copy.addEventListener('click',function(){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(last).then(function(){said(true)},function(){said(old())});else said(old())});
load(true);
"""

CSS = """
.air .tbl.prose.air1-wk td:first-child{min-width:0}
.air .air1-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px;align-items:start}
.air .air1-rows{display:grid;gap:10px;min-width:0}
.air .air1-row{border:1px solid var(--ec-line);border-radius:10px;background:#fff;padding:10px 14px;margin:0;min-width:0}
.air .air1-row legend{float:left;width:100%;padding:0;margin-bottom:8px}
.air .air1-row legend span{display:block;font-size:14px;color:var(--ec-mute);font-weight:400}
.air .air1-pills{clear:both;display:flex;gap:8px}
.air .air1-pills label{position:relative;cursor:pointer}
.air .air1-pills input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.air .air1-pills span{display:flex;align-items:center;justify-content:center;width:42px;height:40px;border:1px solid var(--ec-mute);border-radius:8px;font-weight:700;color:var(--ec-navy);background:#fff}
.air .air1-pills input:checked+span{background:var(--ec-teal);border-color:var(--ec-teal);color:#fff}
.air .air1-pills input:focus-visible+span{outline:3px solid var(--ec-navy);outline-offset:2px}
.air .air1-now{font-size:14.5px;margin:8px 0 4px}
.air .air1-row details{font-size:14px;color:var(--ec-mute);border:0;padding:0;margin:0;background:none}
.air .air1-row summary{cursor:pointer;font-weight:600;color:var(--ec-teal);padding:4px 0}
.air .air1-row details ol{margin:4px 0;padding-left:20px}
.air .air1-row details li{margin:2px 0;font-size:14px}
.air .air1-out{background:#fff;border:1px solid var(--ec-line);border-radius:10px;padding:14px 18px;font-size:15px;min-width:0;position:sticky;top:90px}
.air .air1-out p{margin:0 0 10px}
.air .air1-head{font-size:19px;font-weight:700;color:var(--ec-navy)}
.air .air1-sub{font-weight:700}
.air .air1-out .ail-bar{grid-template-columns:70px 1fr 20px}
.air .air1-tot{font-size:14px;color:var(--ec-mute)}
.air .air1-weak{margin:0;padding-left:20px}.air .air1-weak li{margin:5px 0;font-size:15px}
.air .air1-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
@media (max-width:980px){.air .air1-grid{grid-template-columns:minmax(0,1fr)}.air .air1-out{position:static}}
"""
