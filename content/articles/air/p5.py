"""AI Readiness series, Part 5: facilitation guide for a half-day use-case workshop (agenda, questions, wall, card, card builder)."""
import json as _json
from aircommon import Fig, callout, plink, cite, C, CASE, svg_open, txt, rect, line

TITLE = "How to Run an AI Use-Case Workshop That Starts With Pain Points"
DESC = "Run a half-day AI use-case workshop: a week of light prep, a timed agenda, exact questions, fixes when it goes wrong and a one-page card."
TAGS = ["AI use cases", "AI workshop", "use-case workshop", "AI readiness", "pain points", "facilitation guide", "use-case card"]

SRC = {
    "mullen91": ("Mullen, Johnson and Salas, Basic and Applied Social Psychology: Productivity loss in brainstorming groups, a meta-analytic integration (1991)",
                 "https://doi.org/10.1207/s15324834basp1201_1"),
    "diehl87": ("Diehl and Stroebe, Journal of Personality and Social Psychology: Productivity loss in brainstorming groups, toward the solution of a riddle (1987)",
                "https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/wintersemester2011-12/seminarthemenfelderdersozialpsychologie/08_diehl_stoebe_productivityloss-brainstorming_jpsp1987.pdf"),
    "paulus15": ("Human Factors, through the University of Birmingham research portal: Asynchronous brainstorming in an industrial setting, exploratory studies (2015)",
                 "https://research.birmingham.ac.uk/en/publications/asynchronous-brainstorming-in-an-industrial-setting-exploratory-s"),
    "rietz06": ("Rietzschel, Nijstad and Stroebe, Journal of Experimental Social Psychology: Productivity is not enough, a comparison of interactive and nominal brainstorming groups on idea generation and selection (2006)",
                "https://research.rug.nl/en/publications/productivity-is-not-enough-a-comparison-of-interactive-and-nomina/"),
    "bj_notes": ("Bennett Jones: AI notetaking in the legal and business context (July 2025)",
                 "https://www.bennettjones.com/insights/blogs/2025/07/ai-notetaking-in-the-legal-and-business-context"),
}

f = Fig()

# ---------- agenda: (minutes, title, what happens, what is on the wall at the end). Clock times are computed, so they always add up ----------
START = 8 * 60 + 30
AG = [(10, "Open", "The owner reads out the year's priorities, then stops talking. The facilitator gives the three rules below.", "Priorities on the wall"),
      (10, "Read the numbers", "Hand out the one-page fact sheet: monthly volumes, minutes, known error rates.", "Fact sheet beside the priorities"),
      (12, "Silent writing, round 1", "Everyone writes alone, one problem per note, from the prompts. No talking.", "About four notes a person"),
      (28, "Read-out", "Go around the table. One note per turn, up to four turns, 50 seconds each, then post the rest. Only the question &ldquo;What does that word mean?&rdquo; is allowed.", "All notes up, unsorted"),
      (8, "Silent writing, round 2", "Read the wall, then write what it reminded you of.", "A few late notes that others' notes brought to mind"),
      (17, "Group and name", "Two people move notes; the rest direct. Name each group after the work, not the department.", "Three to six groups"),
      (15, "Put a number on each pain", "How often, how long, what a mistake costs. Mark each number <b>known</b> or <b>guess</b>.", "A number on every pain"),
      (15, "Break", "The facilitator merges duplicates and rewrites vague notes with their authors.", "One clean list of pains"),
      (25, "Sort: fix, candidate or park", "Put each pain through the three &ldquo;fix it without AI&rdquo; questions. IT support joins here.", "Two lists, each pain on one"),
      (25, "Write candidates", "Pairs turn each remaining pain into one sentence: &ldquo;AI reads or finds X and prepares Y, and Z checks it.&rdquo;", "Six to ten candidates"),
      (40, "Fill in the cards", "Four pairs, two cards each, 20 minutes a card.", "One card per candidate"),
      (20, "Swap and challenge", "Each pair takes another pair's cards and writes one question on each.", "Open questions on every card"),
      (10, "Names and dates", "Each open question and each fix without AI gets one name and one date.", "No item without a name"),
      (5, "Close", "Say what happens next and when people will hear. Photograph the wall.", "Done")]
assert sum(a[0] for a in AG) == 240


def _clock(m):
    h = m // 60
    return f"{h if h <= 12 else h - 12}:{m % 60:02d}"


_rows, _t = [], START
for mins, name, what, wall in AG:
    _rows.append([_clock(_t), str(mins), f"<b>{name}</b>", what, wall]); _t += mins
assert _t == 12 * 60 + 30
_rows.append(("b", [_clock(_t), "240", "Finish", "Half a day, including a 15-minute break", ""]))
T_AG = f.table(["Start", "Min", "Step", "What happens", "On the wall at the end"], _rows,
               "The half-day agenda, 8:30 a.m. to 12:30 p.m., for eight participants and one facilitator.", num_cols=[1], cls="prose air5-ag")

T_VAGUE = f.table(
    ["What the note says", "What you ask", "What it becomes"],
    [["&ldquo;Orders are a mess&rdquo;", "Which order was the last one that went wrong? What was wrong on it?", "We type 260 emailed POs a month into the ERP by hand, and 4% go in with an error"],
     ["&ldquo;Quoting is too slow&rdquo;", "Where was the quote sitting during those days?", "A quote takes 50 minutes of work but 3.5 business days to go out, because we search old files for a similar job"],
     ["&ldquo;We need better data&rdquo;", "What did you try to do last week that the data stopped?", "I could not plan a purchase because 14% of items have no lead time"]],
    f"Turning vague notes into pains you can work on, using Alderlight's notes.", num_cols=[], cls="prose")

T_WRONG = f.table(
    ["What you see", "What you say", "What you do"],
    [["One person answers everything", "&ldquo;Hold that. I want the next three notes from people who have not read one yet.&rdquo;", "Go back to strict turns. If it continues, start another silent round"],
     ["The owner judges ideas as they appear", "&ldquo;Dana, you get the last word at noon. Until then, questions only.&rdquo;", "Agree on this the day before. Seat the owner beside you, not at the head"],
     ["Someone starts shopping for tools", "&ldquo;What would it do for us at nine on Monday morning?&rdquo;", "Write the answer as a pain. Put the product name on a separate sheet for later"],
     ["It turns into blame", "&ldquo;Describe the step, not the person.&rdquo;", "Rewrite the note together with no names or departments in it"],
     ["People fear for their jobs", "&ldquo;Dana, what have you decided about jobs?&rdquo;", "The owner answers with what is true, including &ldquo;I do not know yet&rdquo;. Never improvise a promise"],
     ["Nobody can agree on a number", "&ldquo;Give me a low and a high.&rdquo;", "Write the range, mark it <b>guess</b>, name someone to count a week of real cases"],
     ["You are 20 minutes behind", "&ldquo;We will do fewer cards, and do them properly.&rdquo;", "Fill in the best-supported four and book an hour for the rest. Never cut silent writing or the swap"]],
    "When the session goes wrong: seven common problems and the facilitator's move for each.", num_cols=[], cls="prose")

# ---------- Figure 1: the wall ----------
WALL = [("Orders and quotes", [("We type every emailed PO into the ERP", "260 a month, 12 min each, 4% with an error", 1, "Order entry from emailed POs"),
                               ("We hunt through old files to price a job", "120 a month, 50 min each, 3.5 days to reply", 1, "Quote drafting from past quotes"),
                               ("Customer details are typed twice", "CRM first, then the ERP", 0, "Import file from CRM to ERP"),
                               ("We cannot say which quotes we won", "Result recorded for only 71%", 0, "Make won or lost a required field")]),
        ("Questions and support", [("The same product questions all day", "Answers sit in guides few people open", 1, "Product and install-guide assistant"),
                                   ("Warranty emails wait for an owner", "150 warranty and support emails a month", 1, "Warranty email sorting"),
                                   ("Evening web enquiries wait until morning", "The form sends them to the CRM", 1, "Website chatbot")]),
        ("Buying and paying", [("We run short of some parts, overbuy others", "Buying relies on memory", 1, "Component demand forecast"),
                               ("Supplier invoices are keyed line by line", "380 a month, 9 min each", 1, "Supplier invoice capture"),
                               ("Items have no lead time", "868 of 6,200 items", 0, "Fill in lead times, active items first")]),
        ("Shop floor", [("Paint flaws are found at final assembly", "The part is already built up", 1, "Powder-coat inspection camera"),
                        ("We cannot look back at paint-line readings", "Shown on screen, never saved", 0, "Log each batch's readings"),
                        ("The schedule is out of date in days", "One export and paste a week", 0, "Run the export every morning")])]
_all = [p for _, ps in WALL for p in ps]
assert len(_all) == 13 and sum(p[2] for p in _all) == 8


def wall():
    RH, GAP, top = 48, 14, 44
    H = top + len(_all) * RH + (len(WALL) - 1) * GAP + 6
    o = [svg_open(860, H, "Alderlight's wall: thirteen pain points in four groups. Eight became AI use-case candidates and five became fixes without AI.")]
    o += [txt(12, 22, "Group", 13, C["mute"], weight="700"), txt(142, 22, "Pain point, with the number the team put on it", 13, C["mute"], weight="700"),
          txt(566, 22, "Where it went", 13, C["mute"], weight="700")]
    y = top
    for g, ps in WALL:
        gh = len(ps) * RH - 8
        o.append(rect(8, y, 118, gh, C["navy"], 6))
        words, lines = g.split(), [""]
        for w in words:
            if len(lines[-1]) + len(w) > 12 and lines[-1]: lines.append("")
            lines[-1] = (lines[-1] + " " + w).strip()
        for i, l in enumerate(lines): o.append(txt(67, y + gh / 2 + 5 + (i - (len(lines) - 1) / 2) * 18, l, 14, "#fff", "middle", "700"))
        for pain, num, ai, to in ps:
            col, bg = (C["teal"], "#e6f4f2") if ai else ("#b86f00", "#fff4e0")
            o.append(rect(138, y, 372, 40, "#fff", 5, f'stroke="{col}" stroke-width="1.5"'))
            o.append(txt(150, y + 17, pain, 13.5, weight="600")); o.append(txt(150, y + 33, num, 12, C["mute"]))
            o.append(line(510, y + 20, 550, y + 20, col, 2))
            o.append(f'<polygon points="550,{y+15} 560,{y+20} 550,{y+25}" fill="{col}"/>')
            o.append(rect(560, y, 292, 40, bg, 5, f'stroke="{col}" stroke-width="1.5"'))
            o.append(txt(572, y + 16, "AI candidate" if ai else "Fix without AI", 12, "#0a5f59" if ai else "#8a5300", weight="700"))
            o.append(txt(572, y + 33, to, 13.5, weight="600"))
            y += RH
        y += GAP
    return "".join(o) + "</svg>"


F_WALL = f.figure(wall(), f"Alderlight's wall after sorting. Thirteen pains in four groups led to eight AI candidates (green) and five fixes that need no AI (amber).")

# ---------- Figure 2: the completed card ----------
CARD = [("wide", "The pain, in one sentence", "Customers email purchase orders in their own layouts, and we type every line into the ERP by hand."),
        ("", "Who feels it", "The order desk every day; production and the customer when a line is wrong."),
        ("", "Priority it serves", "Cut sales orders with an entry error from 4% to 1%."),
        ("num", "Size today", "260 orders &times; 12 min = <b>52 hours a month</b><br>4% with an error = <b>10.4 orders</b> &times; $220 = <b>$2,288 a month</b>"),
        ("num", "How we know", "Order count: ERP, known. Minutes: timed by the order desk, known. $220 a fix: controller's estimate."),
        ("ai", "AI will", "Read the emailed PO, match customer and items, and prepare a draft order with doubtful lines marked."),
        ("no", "AI will not", "Release an order, change a price or send anything to the customer."),
        ("", "Who checks, and how", "The order desk compares every draft with the PO, then releases it. Nobody skips this step."),
        ("", "What it needs", "Past POs with the orders they became, the item list, the customer list, and a way to load a released order into the ERP."),
        ("", "What we try first without AI", "Ask the largest customers to use one order form. Useful, but we cannot make every customer do it."),
        ("", "How we will know it worked", "Minutes per order and share of orders with an error, measured for a month before and after."),
        ("wide", "Open questions, with names",
         "Can the ERP import an order from a file? <b>IT provider.</b> &nbsp;How many of the last 50 POs were scans or photos? <b>Order desk.</b> &nbsp;Do the 209 duplicate customer records affect matching? <b>Sales manager.</b>")]


def card():
    c = "".join(f'<div class="cell {k}"><span class="h">{h}</span><span class="b">{b}</span></div>' for k, h, b in CARD)
    return ('<div class="air5-card"><div class="top"><span class="nm">Order entry from emailed POs</span>'
            f'<span class="ow">Owner: operations manager</span></div><div class="cells">{c}</div></div>')


F_CARD = f.figure(card(), f"Alderlight's completed card for order entry from emailed POs. Hours and dollars use the company's own counts; no saving is claimed yet.")

# ---------- interactive card builder ----------
FIELDS = [("name", "Use-case name", "text", "Name the work, not a product"), ("owner", "Owner (one person or role)", "text", ""),
          ("pain", "The pain, in one sentence", "area", "Who does what, to what, and what goes wrong"),
          ("prio", "Business priority it serves", "text", ""),
          ("vol", "Times a month", "number", ""), ("min", "Minutes each time", "number", ""),
          ("rate", "Loaded cost per hour ($)", "number", "Wages plus benefits"), ("err", "Share with an error (%)", "number", ""),
          ("fix", "Cost to fix one error ($)", "number", ""), ("src", "How we know these numbers", "text", "Known or guess, and from where"),
          ("will", "AI will&hellip;", "area", ""), ("wont", "AI will not&hellip;", "area", ""),
          ("chk", "Who checks, and how", "area", ""), ("need", "What it needs", "area", "Documents, lists, system access"),
          ("first", "What we try first without AI", "area", ""), ("meas", "How we will know it worked", "area", ""),
          ("open", "Open questions, with names", "area", "")]
EX = dict(name="Order entry from emailed POs", owner="Operations manager",
          pain="Customers email purchase orders in their own layouts, and we type every line into the ERP by hand.",
          prio="Cut sales orders with an entry error from 4% to 1%", vol="260", min="12", rate="38", err="4", fix="220",
          src="Order count from the ERP, minutes timed at the order desk (known). $220 is the controller's estimate (guess).",
          will="Read the emailed PO, match customer and items, and prepare a draft order with doubtful lines marked.",
          wont="Release an order, change a price or send anything to the customer.",
          chk="The order desk compares every draft with the PO, then releases it.",
          need="Past POs with the orders they became, the item list, the customer list, and a way to load a released order into the ERP.",
          first="Ask the largest customers to use one order form.",
          meas="Minutes per order and share of orders with an error, for a month before and after.",
          open="Can the ERP import an order from a file? (IT provider) How many of the last 50 POs were scans or photos? (Order desk)")


def _field(k, label, kind, hint):
    i = f"air5-{k}"; sub = f'<span class="ail-sub" id="{i}-h">{hint}</span>' if hint else ""
    d = f' aria-describedby="{i}-h"' if hint else ""
    if kind == "area": inp = f'<textarea id="{i}" rows="3" maxlength="400"{d}></textarea>'
    elif kind == "number": inp = f'<input type="number" id="{i}" min="0" step="any" inputmode="decimal"{d}>'
    else: inp = f'<input type="text" id="{i}" maxlength="160"{d}>'
    return f'<div class="ail-f {"n" if kind == "number" else ""}"><label for="{i}">{label}</label>{sub}{inp}</div>'


TOOL = ('<section class="calc air5-tool" id="air5-tool" aria-label="Use-case card builder"><p class="calc-t">Interactive: build your use-case card</p>'
        f'<p class="calc-i">The form starts with Alderlight\'s order entry card. Change any field, or clear it and write your own. The card, the arithmetic and the '
        'gap list update as you type. Nothing is saved or sent.</p><div class="presets"><span>Load:</span>'
        f'<button type="button" id="air5-ex">{CASE} example</button><button type="button" id="air5-new">Start my own card</button></div>'
        '<div class="air5-grid"><div class="air5-form">' + "".join(_field(*x) for x in FIELDS) + '</div>'
        '<div class="air5-out"><div class="air5-prev" id="air5-prev" role="region" aria-label="Your card" tabindex="0"></div>'
        '<div class="air5-gap" id="air5-gap" aria-live="polite"></div>'
        '<button type="button" class="ail-btn" id="air5-copy">Copy card as text</button><span class="ail-copied" id="air5-msg" role="status"></span></div></div></section>')

BODY = f"""
<p class="lead">To find AI use cases worth having, do not ask people for AI ideas. Ask what they retype, wait for, search for and correct. Put a number on each answer, take out everything a simple fix would solve, and write one card for each problem that is left. Eight people can do it in half a day.</p>
<p>This is a guide you can run from. {CASE}, the fictional Vancouver light-fixture maker used through this series, shows what the result looks like.</p>
<p>If you have read our <a href="one-page-ai-strategy-for-smes.html">one-page AI strategy</a>, you have seen a two-hour session where managers match workflows to AI and score them. This one starts a step earlier. The people who do the work bring the problems, some problems leave the room as ordinary fixes, and nothing is scored until each candidate has a card.</p>

<h2>Why the word AI stays off the wall until mid-morning</h2>
<p>Among Canadian firms with no plans to adopt AI, about four in five told Statistics Canada in the third quarter of 2026 that it has no bearing on what they sell{cite('sc_cbs_q3')}. Some are right. Others may have been asked about a technology when a question about retyping orders would have drawn a better answer.</p>
<p>Starting with tools also fills the wall with products. Starting with pain gives you a problem that someone in the room owns, can describe and will help to test.</p>

<h2>The week before: who comes and what they bring</h2>
<p>Invite eight people. At {CASE} they are Dana (the owner), the operations manager, the sales manager, the controller, the purchasing lead, one person from the order desk, one person who prepares quotes and one lead from the paint line. At least three should do the daily work rather than manage it. The outside IT provider joins for the second half, when questions about systems come up.</p>
<p>The facilitator should be a ninth person with no stake in the answers. A manager from another department will do, but the owner will not, because people watch the owner's face before they speak. At {CASE} every manager is a participant, so Dana borrows a facilitator from outside the company for the morning.</p>
<p>Then do three things, one week ahead:</p>
<ol>
<li><b>Send everyone the week log.</b> Each person keeps a sheet for five working days with four headings: <em>I typed it twice. I waited for it. I had to hunt for it. I had to correct it.</em> One line per event is enough.</li>
<li><b>Build the fact sheet.</b> One page of monthly counts: orders, quotes, invoices, support emails, and the time each takes. If you have done {plink(3)} and {plink(4)}, you already have it.</li>
<li><b>Agree on the owner's role.</b> Dana will open with the 2027 priorities, ask questions but make no judgments until noon, and say plainly what she has decided about jobs. Our article on <a href="leading-your-people-through-ai-change.html">leading people through AI change</a> helps with that last part.</li>
</ol>
<p>You need a blank wall, square notes, thick pens, printed blank cards and a visible clock. Eight people for four hours is 32 staff hours, or about $1,216 at Alderlight's $38 office rate. That is a good reason to prepare.</p>

<h2>The half-day agenda, minute by minute</h2>
{T_AG}
<p>Read out three rules at the start. One problem per note. No product names on the wall. Nobody defends their department.</p>

<h3>Why writing comes before talking</h3>
<p>People may ask you to skip the silent writing. Keep it. When a 1991 review pooled the earlier brainstorming experiments, people working separately came out ahead of talking groups on both the number and the quality of ideas, and the gap widened as groups grew{cite('mullen91')}. A 1987 set of experiments traced most of the loss to a plain cause: only one person can speak at a time, so the others hold or lose their thought{cite('diehl87')}.</p>
<p>The second round has some support too. In two exploratory studies with staff at a technology company, people produced the most ideas when individual writing came after a written group round, or was broken up by regular reviews of the group's ideas{cite('paulus15')}. Those studies shared ideas in writing, and we use a spoken read-out, so treat round 2 as a sensible borrowing rather than a tested recipe.</p>
<p>One caution from the same field. A 2006 comparison found that people working alone produced more ideas than talking groups, but neither did significantly better than chance at <em>picking</em> the good ones{cite('rietz06')}. So this workshop does not end with a show of hands. It ends with cards, and scoring waits for {plink(6)}.</p>

<h2>The questions to ask, word for word</h2>
<p>Put the first six on the wall for round 1. They ask about last week, because a real event gives you details you can check.</p>
<ol>
<li>What did you type last week that already existed somewhere else?</li>
<li>What did you wait for, and from whom?</li>
<li>What do you look up so often that you keep your own list?</li>
<li>What came back wrong, and who noticed first?</li>
<li>What stops when one person is away?</li>
<li>If sales grew 10% and we hired nobody, what would break first?</li>
</ol>
<p>Use the next five while people read out, group and size the notes:</p>
<ul>
<li>When did it last happen? Walk us through that one.</li>
<li>How many times a month? Is that a count or a guess?</li>
<li>If nobody caught it, what would happen next?</li>
<li>What have you already tried?</li>
<li>Who would be glad if this went away, and who would have to change how they work?</li>
</ul>
<p>Most first notes are too vague to use. Do not reject them. Ask for the last real case and rewrite the note with its author.</p>
{T_VAGUE}

<h2>Sorting the wall: fix, candidate or park</h2>
<p>After the break, take each pain and ask three questions in order. Stop at the first yes.</p>
<ol>
<li><b>Would a rule, a form or a required field fix it?</b> Then write the rule.</li>
<li><b>Would moving data between two systems fix it?</b> Then it is a connection or an export, and ordinary software can do that.</li>
<li><b>Is it waiting for someone to decide or to take ownership?</b> Then name the person.</li>
</ol>
<p>Three noes make it a candidate, as long as the work left over is something AI does: reading documents that vary, finding answers in a pile of files, drafting, sorting, predicting or spotting what looks wrong. {plink(2)} describes each type. If you cannot name the leftover work, or nobody can say how often the problem happens, park it with a date to look again.</p>
<p>Alderlight's team wrote 38 notes. After merging duplicates, 13 separate pains were left.</p>
{F_WALL}
<p>Look at the amber rows. They are cheap, and two of them prepare the ground for AI. A quote-drafting tool learns little from past quotes if nobody recorded which ones were won. A demand forecast cannot say when to order a part that has no lead time. Start these fixes the same month, whatever wins the scoring.</p>
<p>The green rows are only candidates. The website chatbot is there because the pain was real. It may still score badly.</p>

<h2>The use-case card</h2>
<p>A card fits on one page and takes a pair about 20 minutes. It has two jobs: to let someone who was not in the room score the idea, and to show what nobody knows yet. Three boxes do most of the work.</p>
<ul>
<li><b>AI will not</b> sets the limit early, while it costs nothing to set.</li>
<li><b>What we try first without AI</b> stops you from buying a tool to replace a form.</li>
<li><b>Open questions, with names</b> turns doubt into a short task list.</li>
</ul>
{F_CARD}
<p>The card gives today's cost only. Any saving at this point is a guess, and a guess written on a card soon gets quoted as a promise. {plink(9)} works out the savings once the use case has been chosen and checked.</p>
<p>During the swap, ask each pair to test the other pair's cards with one question: <em>could a new employee read this and know exactly what to try on Monday?</em> If not, they write down what is missing.</p>
{TOOL}

<h2>When the session goes wrong</h2>
<p>It will. Say the sentence calmly, then go back to the agenda.</p>
{T_WRONG}

<h2>Running it remotely</h2>
<p>Four hours on a video call is too long. Split the agenda at the break and run two sessions on consecutive days. Everything before the break takes 100 minutes and everything after it takes 125. Add ten minutes of rest to each.</p>
<ul>
<li>Use a shared board that hides notes until you reveal them. Without that, have people send notes to the facilitator only.</li>
<li>Keep microphones off during silent writing, and leave the call open so nobody drifts into email.</li>
<li>Call on people by name during the read-out. Waiting for volunteers brings back the loudest voice.</li>
<li>Put pairs in breakout rooms for the cards and visit each room twice.</li>
<li>Leave AI note-takers off unless you have approved one. Bennett Jones warns that confidentiality is at greater risk when a vendor stores the meeting data outside your control or trains its models on it{cite('bj_notes')}. People may also be more willing to talk about mistakes when nothing is recording them.</li>
</ul>

<h2>What to send afterwards</h2>
<p>People lose interest if they hear nothing. Keep to this schedule:</p>
<ol>
<li><b>The next working day:</b> a photo of the wall and the full list of pains, including the parked ones.</li>
<li><b>Within three working days:</b> the typed cards, sent to the pairs who wrote them for correction.</li>
<li><b>Within one week:</b> answers to the open questions, and a start date for each fix without AI.</li>
<li><b>Within two weeks:</b> the scoring meeting.</li>
</ol>
{callout('A note you can copy', '<p>Thank you for yesterday. You raised [13] problems. [Five] will be fixed without AI; the list below shows who is doing each one and by when. [Eight] now have a card. Nothing has been chosen or bought. We will score the cards on [date] and tell everyone the result, including the reasons for the ones we leave out. If a card describes your work wrongly, please tell [name] by [date].</p>', 'note')}
<p>If you would like an outside facilitator for the first one, that is work Chmltech does; <a href="../contact.html">get in touch</a>.</p>

<h2>Common questions</h2>
<h3>Can we do it with four or five people?</h3>
<p>Yes. A 12-person firm might send the owner, the bookkeeper, one person from sales and one from operations. Keep every step, shorten the read-out and aim for four cards.</p>
<h3>What if every pain turns out to need no AI?</h3>
<p>Then you have a list of cheaper fixes, and the morning has paid off. Do them, then run the sorting step again in six months. Better forms and connected systems usually make later AI projects easier as well. If the steps are unclear, start with <a href="essentials-of-effective-process-documentation.html">documenting the process</a>.</p>
<h3>Should we use an AI chatbot to suggest use cases?</h3>
<p>Use it after round 2 if you want to check for gaps, and keep company data out of it unless the tool is approved. It can list common ideas, but it does not know that your paint-line readings disappear when the screen refreshes.</p>
<h3>Should the group vote at the end?</h3>
<p>No. A vote favours the ideas that were explained best. Let the cards settle for a few days, close the open questions, then score them against criteria everyone can see.</p>

<h2>Key takeaways</h2>
<ul>
<li>Ask about work that is retyped, awaited, hunted for or corrected. Leave AI out of the question.</li>
<li>Write alone, read the wall, then write alone again before any discussion.</li>
<li>Put a number on every pain and mark it as known or a guess.</li>
<li>Take out what a rule, a connection or a decision would fix. At {CASE}, that was 5 of 13.</li>
<li>Finish with one card per candidate, open questions with names, and a date for scoring.</li>
</ul>
<p><b>Next:</b> {plink(6, 'Part 6, Scoring AI Use Cases')} takes these eight cards and ranks them on value and feasibility.</p>
"""

SCRIPT = "var EX=" + _json.dumps(EX) + ";" + r"""
var box=document.getElementById('air5-tool'); if(!box) return;
var KEYS=Object.keys(EX), TXT='';
function g(k){return document.getElementById('air5-'+k)}
function v(k){return g(k).value.trim()}
function num(k){var s=v(k),n=parseFloat(s);return s===''||!isFinite(n)||n<0?null:n}
function fmt(n,d){return n.toLocaleString('en-CA',{maximumFractionDigits:d==null?1:d})}
function money(n){return '$'+fmt(n,0)}
function size(){var a=[],vol=num('vol'),m=num('min'),r=num('rate'),e=num('err'),x=num('fix');
 if(vol!=null&&m!=null){var h=vol*m/60;a.push(fmt(vol)+' times a month × '+fmt(m)+' min = '+fmt(h)+' hours a month'+(r!=null?', about '+money(h*r)+' of staff time':''))}
 if(vol!=null&&e!=null&&e<=100){var k=vol*e/100;a.push(fmt(e)+'% with an error = '+fmt(k)+' a month'+(x!=null?' × '+money(x)+' = '+money(k*x)+' a month':''))}
 return a}
function gaps(){var a=[];
 [['name','Give the use case a name.'],['owner','Name one owner.'],['pain','Write the pain in one sentence.'],['prio','Link it to a business priority. If none fits, park the card.'],
  ['src','Say where the numbers come from, and mark guesses.'],['will','Say what AI will do.'],['wont','Say what AI will not do.'],['chk','Name who checks the result.'],['need','List the documents and access it needs.'],
  ['first','Say what you will try first without AI.'],['meas','Say how you will measure the result.'],['open','List open questions with a name beside each, or write "none".']].forEach(function(p){if(!v(p[0]))a.push(p[1])});
 if(!(num('vol')>0)||!(num('min')>0))a.push('Add how often it happens and how long it takes.');
 ['vol','min','rate','err','fix'].forEach(function(k){var b=v(k)!==''&&(num(k)==null||(k==='err'&&num(k)>100));g(k).setAttribute('aria-invalid',b?'true':'false');if(b&&num(k)==null)a.push('One number is negative. Numbers must be 0 or more.')});
 if(num('rate')==null||num('err')==null)a.push('Add the loaded cost per hour and the share with an error, or write 0.');
 if(num('err')>0&&num('fix')==null)a.push('Add what one error costs to fix.');
 if(num('err')!=null&&num('err')>100)a.push('The error share cannot be more than 100%.');
 var w=v('pain').split(/\s+/).length; if(v('pain')&&w<6)a.push('The pain is very short. Describe the last time it happened.');
 if(/\b(chatgpt|copilot|gemini|claude)\b/i.test(v('name')+' '+v('pain')))a.push('There is a product name in the title or the pain. Describe the work instead.');
 return a}
function add(p,t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;p.appendChild(e);return e}
function draw(){var L=[['The pain',v('pain')],['Priority it serves',v('prio')],['Size today',size().join('\n')],['How we know',v('src')],['AI will',v('will')],['AI will not',v('wont')],
  ['Who checks, and how',v('chk')],['What it needs',v('need')],['What we try first without AI',v('first')],['How we will know it worked',v('meas')],['Open questions',v('open')]];
 var nm=v('name')||'Untitled use case',ow=v('owner')||'not named yet',P=g('prev');P.textContent='';
 add(P,'p','nm',nm);add(P,'p','ow','Owner: '+ow);
 var dl=add(P,'dl');L.forEach(function(r){add(dl,'dt','',r[0]);var d=add(dl,'dd',r[1]?'':'mt');(r[1]||'Still to fill in').split('\n').forEach(function(s){add(d,'span','',s)})});
 TXT='USE-CASE CARD: '+nm+'\nOwner: '+ow+'\n\n'+L.map(function(r){return r[0]+':\n'+(r[1]||'(still to fill in)')}).join('\n\n');
 var G=g('gap'),a=gaps();G.textContent='';G.className='air5-gap '+(a.length?'todo':'ok');
 add(G,'p','gt',a.length?a.length+(a.length===1?' gap':' gaps')+' before this card can be scored':'Ready to score');
 if(a.length){var u=add(G,'ul');a.forEach(function(s){add(u,'li','',s)})}else add(G,'p','','Every box is filled in. Close the open questions, then take the card to the scoring meeting.');
 g('msg').textContent=''}
function load(o){KEYS.forEach(function(k){g(k).value=o[k]||''});draw()}
function mark(b){g('ex').classList.toggle('on',b==='ex');g('new').classList.toggle('on',b==='new');g('ex').setAttribute('aria-pressed',b==='ex');g('new').setAttribute('aria-pressed',b==='new')}
g('ex').addEventListener('click',function(){load(EX);mark('ex')});
g('new').addEventListener('click',function(){load({});mark('new');g('name').focus()});
box.addEventListener('input',function(){mark('none');draw()});
g('copy').addEventListener('click',function(){var m=g('msg');
 function pick(){var r=document.createRange(),s=window.getSelection();r.selectNodeContents(g('prev'));s.removeAllRanges();s.addRange(r);m.textContent='The card is selected. Press Ctrl+C or Cmd+C.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(TXT).then(function(){m.textContent='Copied.'},pick);else pick()});
load(EX);mark('ex');
"""

CSS = """
.air .fig-body:has(.air5-card){padding:0;overflow:hidden}
.air .fig-body:has(.air5-card)::after{display:none}
.air .air5-card .top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;align-items:baseline;background:var(--ec-navy);color:#fff;padding:12px 18px}
.air .air5-card .nm{font-size:19px;font-weight:700}
.air .air5-card .ow{font-size:14.5px}
.air .air5-card .cells{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--ec-line)}
.air .air5-card .cell{background:#fff;padding:11px 18px;font-size:15px;line-height:1.5}
.air .air5-card .wide{grid-column:1/-1}
.air .air5-card .h{display:block;font-size:13px;font-weight:700;color:var(--ec-mute)}
.air .air5-card .num{background:#f2f5fa}
.air .air5-card .ai{background:#e6f4f2}.air .air5-card .ai .h{color:#0a5f59}
.air .air5-card .no{background:#fdeeea}.air .air5-card .no .h{color:#a6402b}
.air .air5-ag td:first-child{white-space:nowrap;font-weight:600}
.air .air5-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start}
.air .air5-form{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 12px;align-items:end}
.air .air5-form .ail-f{grid-column:1/-1;min-width:0}
.air .air5-form .ail-f.n{grid-column:auto}
.air .air5-form input,.air .air5-form textarea{width:100%;box-sizing:border-box}
.air .air5-form textarea{font:inherit;font-weight:400;font-size:15px;line-height:1.4;padding:7px 9px;border:1px solid var(--ec-line);border-radius:8px;background:#fff;resize:vertical}
.air .air5-prev{background:#fff;border:1px solid var(--ec-line);border-radius:10px;padding:16px 18px;font-size:14.5px;overflow-wrap:anywhere}
.air .air5-prev p{margin:0}.air .air5-prev .nm{font-size:18px;font-weight:700;color:var(--ec-navy)}
.air .air5-prev .ow{color:var(--ec-mute);margin-bottom:8px}
.air .air5-prev dl{margin:0}.air .air5-prev dt{font-size:13px;font-weight:700;color:var(--ec-mute);margin-top:9px}
.air .air5-prev dd{margin:0}.air .air5-prev dd span{display:block}.air .air5-prev dd.mt{color:#9a5a00;font-style:italic}
.air .air5-gap{border-radius:10px;border:1px solid;padding:10px 14px;margin-top:12px;font-size:14.5px}
.air .air5-gap.ok{background:#eef8f7;border-color:#bfe3df}.air .air5-gap.todo{background:#fff6ec;border-color:#f3d4a8}
.air .air5-gap p{margin:0}.air .air5-gap .gt{font-weight:700}.air .air5-gap ul{margin:4px 0 0;padding-left:20px}
@media (max-width:980px){.air .air5-grid{grid-template-columns:minmax(0,1fr)}}
@media (max-width:600px){.air .air5-card .cells{grid-template-columns:1fr}.air .air5-card .cell{padding:10px 14px}
 .air .tbl.air5-ag td:first-child,.air .tbl.air5-ag th:first-child{min-width:0}}
"""
