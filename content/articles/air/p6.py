"""AI Readiness series, Part 6: scoring AI use cases on value and feasibility, weights, gates and sensitivity.
Every score in the text, tables, figures and tool is computed here from the raw scores and weights with whole-number fractions."""
import json as _json
from fractions import Fraction as Fr
from aircommon import Fig, callout, plink, cite, C, CASE, svg_open, txt, rect, line, circle

TITLE = "Scoring AI Use Cases: Value, Feasibility and How Weights Change the Answer"
DESC = ("Score AI use cases on eight weighted criteria, see the arithmetic worked through, set minimum gates, and test "
        "whether your ranking survives new weights.")
TAGS = ["AI use case scoring", "AI prioritization", "value vs feasibility", "weighted scoring model", "sensitivity analysis", "AI readiness", "SME AI projects"]

SRC = {
    "mca_manual": ("Department for Communities and Local Government (UK): Multi-criteria analysis, a manual (January 2009)",
                   "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/7612/1132618.pdf"),
    "mcda_guide": ("Government Analysis Function (UK): An Introductory Guide to Multi-Criteria Decision Analysis (1 May 2024)",
                   "https://analysisfunction.civilservice.gov.uk/policy-store/an-introductory-guide-to-mcda"),
    "dawes": ("Robyn M. Dawes: The robust beauty of improper linear models in decision making (American Psychologist, 1979)",
              "https://www.cmu.edu/dietrich/sds/docs/dawes/the-robust-beauty-of-improper-linear-models-in-decision-making.pdf"),
    "idea": ("Hemming and others: Eliciting improved quantitative judgements using the IDEA protocol (PLoS ONE, June 2018)",
             "https://pmc.ncbi.nlm.nih.gov/articles/PMC6014637"),
    "tbs_eval": ("Treasury Board of Canada Secretariat: Evaluation Criteria, professional audit support services (15 December 2009)",
                 "https://www.canada.ca/en/treasury-board-secretariat/corporate/organization/professional-audit-support-services/evaluation-criteria.html"),
    "tbs_bcg": ("Treasury Board of Canada Secretariat: Business Case Guide",
                "https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/business-case-guide.html"),
    "tbs_gate": ("Treasury Board of Canada Secretariat: Guide to Project Gating (8 July 2021)",
                 "https://www.canada.ca/en/treasury-board-secretariat/services/information-technology-project-management/project-management/guide-project-gating.html"),
}

# ---------- the model: locked raw scores and weights ----------
WV, WF = [40, 35, 25], [30, 20, 20, 15, 15]
UC = [("Order entry from emailed POs", [5, 4, 5], [4, 3, 5, 4, 4]), ("Quote drafting from past quotes", [5, 5, 4], [3, 3, 2, 3, 4]),
      ("Supplier invoice capture", [2, 4, 5], [4, 4, 4, 4, 4]), ("Product and install-guide assistant", [3, 3, 2], [4, 4, 4, 3, 3]),
      ("Component demand forecast", [3, 4, 3], [2, 3, 3, 4, 2]), ("Warranty email sorting", [2, 2, 3], [4, 4, 3, 4, 3]),
      ("Powder-coat inspection camera", [2, 2, 3], [1, 1, 3, 4, 2]), ("Website chatbot", [2, 1, 2], [3, 3, 2, 2, 2])]


def r2(q):  # round half up on an exact fraction
    n = int(q * 100 + Fr(1, 2)); return f"{n // 100}.{n % 100:02d}"


def val(s, w=WV): return Fr(sum(a * b for a, b in zip(s, w)), sum(w))
def tot(u, b=50, wv=WV, wf=WF): return val(u[1], wv) * Fr(b, 100) + val(u[2], wf) * Fr(100 - b, 100)
def cross(a, b): return (val(b[2], WF) - val(a[2], WF)) / ((val(a[1]) - val(a[2], WF)) - (val(b[1]) - val(b[2], WF)))


OE, QD, IC, PA, DF, WE, CAM, CB = UC
assert [(r2(val(u[1])), r2(val(u[2], WF)), r2(tot(u))) for u in UC] == [
    ("4.65", "4.00", "4.33"), ("4.75", "2.95", "3.85"), ("3.45", "4.00", "3.73"), ("2.75", "3.70", "3.23"),
    ("3.35", "2.70", "3.03"), ("2.25", "3.65", "2.95"), ("2.25", "2.00", "2.13"), ("1.65", "2.50", "2.08")]
assert Fr(91, 100) < cross(OE, QD) < Fr(92, 100) and Fr(44, 100) < cross(QD, IC) < Fr(45, 100)
assert all(max(UC, key=lambda u: tot(u, b)) is OE for b in range(0, 92)) and max(UC, key=lambda u: tot(u, 92)) is QD
assert (r2(tot(IC, 30)), r2(tot(QD, 30)), r2(tot(OE, 30))) == ("3.84", "3.49", "4.20")
EQ = {u[0]: r2(tot(u, 50, [1] * 3, [1] * 5)) for u in UC}
assert EQ[OE[0]] == "4.33" and EQ[QD[0]] == EQ[IC[0]] == "3.83"
assert tot(OE) - Fr(3 * 15, 200) == Fr(410, 100) > tot(QD)          # order entry with a risk score of 1
assert tot(QD) - Fr(30, 200) < tot(IC) < tot(QD)                     # quote drafting, data 3 -> 2
assert all(a >= b for x in (DF, CAM, CB) for a, b in zip(OE[1] + OE[2], x[1] + x[2]))
STOP = {CAM[0]: "Data and systems, both 1", CB[0]: "Risk, scored 2"}

f = Fig()

_j = lambda a: ", ".join(map(str, a))
T_RANK = f.table(["Rank", "Use case", "Value scores", "Feasibility scores", "Value", "Feas.", "Total", "Gate"],
                 [[str(i) if u[0] not in STOP else "–", u[0], _j(u[1]), _j(u[2]), r2(val(u[1])), r2(val(u[2], WF)), f"<b>{r2(tot(u))}</b>",
                   "Stopped: " + STOP[u[0]].lower() if u[0] in STOP else "Pass"] for i, u in enumerate(UC, 1)],
                 "The eight candidates, ranked at 50% value and 50% feasibility. Raw scores follow the row order of Tables 2 and 3.",
                 num_cols=[4, 5, 6], cls="prose air6-rank")

T_V = f.table(
    ["Value criterion", "Weight", "1 means", "3 means", "5 means"],
    [["Fits a 2027 priority", "40%", "No link to any priority on the owner's list", "Helps a priority indirectly, or helps one team with it", "Moves the number in a priority directly"],
     ["Size of saving", "35%", "The task uses under 10 hours a month", "About 30 hours a month", "80 hours a month or more"],
     ["Result can be measured", "25%", "Nobody could say later if it worked", "Can be measured, but someone must start counting first", "Already counted, or countable from records in an hour"]],
    "Value: what a 1, a 3 and a 5 look like. Use 2 and 4 for cases in between. For savings that are not office hours, such as scrap or rush freight, convert dollars to hours at your loaded hourly cost.",
    num_cols=[1], cls="prose")

T_F = f.table(
    ["Feasibility criterion", "Weight", "1 means", "3 means", "5 means"],
    [["Data ready", "30%", "The data is not recorded anywhere", "It exists, but has gaps you can name", "Sampled, and good enough for this use"],
     ["Systems can connect", "20%", "No export, import or connection", "File export and import, with some manual steps", "A documented connection you have tested"],
     ["Process is steady", "20%", "Everyone does it differently", "Main steps agreed, exceptions common", "Written down, followed, few exceptions"],
     ["Risk can be controlled", "15%", "A mistake does harm before anyone sees it", "A person can catch mistakes, with skill and time", "Mistakes are easy to spot and undo"],
     ["Owner and skills", "15%", "Nobody will own it", "A named owner, short on time or skills", "A named owner with time, skills and interest"]],
    "Feasibility: what a 1, a 3 and a 5 look like. A high score always means easier, so 5 on risk means the risk is easy to control.",
    num_cols=[1], cls="prose")

WHY = [["Fits a 2027 priority", "Cuts entry errors from 4% toward 1%, a named priority"], ["Size of saving", "260 orders at 12 minutes is 52 hours a month"],
       ["Result can be measured", "Minutes and errors can both be counted from orders"], ["Data ready", "POs arrive by email; duplicate items need a clean-up"],
       ["Systems can connect", "The 2014 ERP sends files today. Import is still to be confirmed; if the answer is no, this drops to 2 and order entry still leads"], ["Process is steady", "Written steps, followed for every order; only changes and missing prices still need a rule"],
       ["Risk can be controlled", "A person checks and releases every order"], ["Owner and skills", "The operations manager wants it"]]
_rows = []
for i, (w, s) in enumerate(zip(WV + WF, OE[1] + OE[2])):
    _rows.append([WHY[i][0], WHY[i][1], str(s), f"{w}%", r2(Fr(s * w, 100))])
    if i == 2: _rows.append(("b", ["Value", "Sum of the three rows above", "", "100%", r2(val(OE[1]))]))
_rows.append(("b", ["Feasibility", "Sum of the five rows above", "", "100%", r2(val(OE[2], WF))]))
_rows.append(("b", ["Total", "Half of 4.65 plus half of 4.00 is 4.325", "", "50/50", r2(tot(OE))]))
T_CALC = f.table(["Criterion", "Why this score", "Score", "Weight", "Points"], _rows,
                 f"Order entry from emailed POs at {CASE}, worked in full. Points are score times weight. Totals round half up, so 4.325 shows as 4.33.",
                 num_cols=[2, 3, 4], cls="prose")

# ---------- Figure 1: totals against the blend ----------
def fig_blend():
    X0, X1, Y0, Y1 = 58, 640, 46, 366
    px = lambda b: X0 + float(b) * (X1 - X0) / 100
    py = lambda v: Y1 - (float(v) - 2.5) / 2.5 * (Y1 - Y0)
    s = svg_open(860, 424, "Line chart: total score of four use cases as the weight on value goes from 0 to 100 percent. Order entry leads until about 91 percent. "
                 "Quote drafting passes invoice capture at about 45 percent.")
    for v in (2.5, 3, 3.5, 4, 4.5, 5):
        s += line(X0, py(v), X1, py(v), "#dde3ea") + txt(X0 - 9, py(v) + 4, f"{v:.1f}", 12.5, C["mute"], "end")
    for b in range(0, 101, 10):
        s += txt(px(b), Y1 + 20, f"{b}%", 12.5, C["mute"], "middle")
    s += txt((X0 + X1) / 2, Y1 + 44, "Weight on value (the rest goes to feasibility)", 13.5, C["ink"], "middle", "600")
    c1, c2 = cross(QD, IC) * 100, cross(OE, QD) * 100
    s += line(px(50), Y0 - 8, px(50), Y1, C["ink"], 1.5) + txt(px(50) + 6, Y0 - 14, "50/50 start", 13, C["ink"], "start", "700")
    s += line(px(c1), Y0 - 8, px(c1), Y1, C["grey"], 1.2, "4 4") + txt(px(c1) - 6, Y0 - 14, "45%: quotes pass invoices", 13, C["mute"], "end", "600")
    s += line(px(c2), Y0 - 8, px(c2), Y1, C["grey"], 1.2, "4 4") + txt(px(c2) + 6, Y0 - 14, "91%: quotes pass order entry", 13, C["mute"], "start", "600")
    for u, col, nm, dy, dash in ((PA, C["grey"], "Install-guide assistant", 4, "2 4"), (IC, "#8a5200", "Invoice capture", 4, "9 4"), (QD, C["blue"], "Quote drafting", -3, ""), (OE, C["teal"], "Order entry", 12, "")):
        a, b = tot(u, 0), tot(u, 100)
        s += line(px(0), py(a), px(100), py(b), col, 3.2 if u is OE else 2.6, dash)
        s += circle(px(50), py(tot(u)), 4.5, col, "#fff", 1.5)
        s += txt(X1 + 12, py(b) + dy, f"{nm} {r2(b)}", 13.5, col if u is not PA else C["mute"], "start", "700")
    for c, v in ((c1, tot(QD, 0) + (tot(QD, 100) - tot(QD, 0)) * c1 / 100), (c2, tot(OE, 0) + (tot(OE, 100) - tot(OE, 0)) * c2 / 100)):
        s += circle(px(c), py(v), 6, "none", C["ink"], 1.8)
    return s + "</svg>"


F_BLEND = f.figure(fig_blend(), f"How four of {CASE}'s totals move as the blend changes. The two open rings mark the swaps that matter for first and second place. "
                   "Numbers at the right are the totals at 100% value; at 0% value, order entry and invoice capture tie at 4.00.")


# ---------- Figure 2: totals with a band of one point ----------
def fig_band():
    X0, X1, Y0, H = 268, 660, 10, 36
    px = lambda v: X0 + (float(v) - 1.5) / 3.5 * (X1 - X0)
    n = len(UC); yb = Y0 + n * H
    s = svg_open(860, 350, "Dot chart of eight totals, each with a band of 0.20 either side. Order entry stands clear. Quote drafting and invoice capture overlap. "
                 "The assistant, demand forecast and warranty sorting overlap. The camera and chatbot are stopped by gates.")
    for a, b, t, col, bg in ((0, 1, "Clear first", C["teal"], "#eef8f7"), (1, 3, "Too close to call", "#3d6fb6", "#f2f5fa"), (3, 6, "Too close to call", C["mute"], "#f7f8fa"), (6, 8, "Stopped by a gate", "#a6402b", "#fdf1ee")):
        s += rect(8, Y0 + a * H + 2, 844, (b - a) * H - 4, bg, 6) + txt(684, Y0 + (a + b) / 2 * H + 5, t, 14, col, "start", "700")
    for v in (2, 3, 4, 5):
        s += line(px(v), Y0, px(v), yb, "#cfd6df") + txt(px(v), yb + 20, str(v), 12.5, C["mute"], "middle")
    s += txt((X0 + X1) / 2, yb + 42, "Total score at the 50/50 blend", 13.5, C["ink"], "middle", "600")
    for i, u in enumerate(UC):
        y, t = Y0 + (i + .5) * H, tot(u); stop = u[0] in STOP; col = "#a6402b" if stop else C["teal"] if i == 0 else C["blue"] if i < 3 else C["mute"]
        s += txt(20, y + 5, u[0], 13.5)
        s += rect(px(t - Fr(1, 5)), y - 5, px(t + Fr(1, 5)) - px(t - Fr(1, 5)), 10, col, 5, 'fill-opacity="0.28"')
        s += circle(px(t), y, 5.5, "#fff" if stop else col, col, 2) + txt(px(t + Fr(1, 5)) + 8, y + 5, r2(t), 13, C["ink"], "start", "700").replace("<text ", '<text stroke="#fff" stroke-width="4" paint-order="stroke" ')
    return s + "</svg>"


F_BAND = f.figure(fig_band(), "The same eight totals with a band of 0.20 either side, the most that one point on one criterion can move a total here. "
                  "Where bands overlap, one changed opinion each could reverse the order. The band shows a what-if, not a statistical margin of error.")

TOOL = f"""
<section class="calc air6" id="air6-tool" aria-label="AI use-case scoring sheet">
<p class="calc-t">Interactive: scoring sheet with live weights</p>
<p class="calc-i">It opens with {CASE}'s eight candidates. Move a slider or change a score and the ranking updates. Nothing you type is saved or sent.</p>
<div class="presets"><span>Load:</span><button type="button" id="air6-ex" class="on">{CASE} example</button><button type="button" id="air6-own">Start my own list</button></div>
<div class="sl air6-blend"><label for="air6-b">Weight on value</label><input type="range" id="air6-b" min="0" max="100" step="1" value="50"><output id="air6-b-o" for="air6-b"></output></div>
<div class="air6-list"><table><thead><tr><th scope="col">Rank</th><th scope="col">Use case</th><th scope="col">Value</th><th scope="col">Feas.</th><th scope="col">Total</th></tr></thead><tbody id="air6-rows"></tbody></table></div>
<div class="air6-msg" id="air6-msg" aria-live="polite"></div>
<div class="air6-two">
<div><p class="air6-h">Scores for one use case</p>
<div class="ail-f"><label for="air6-pick">Use case to edit</label><select id="air6-pick"></select></div>
<div class="ail-f"><label for="air6-name">Name</label><input type="text" id="air6-name" maxlength="60"></div>
<div id="air6-scores"></div>
<p class="air6-btns"><button type="button" class="ail-btn air6-alt" id="air6-add">Add a use case</button> <button type="button" class="ail-btn air6-alt" id="air6-del">Remove this one</button></p></div>
<div><p class="air6-h">Weights</p><p class="air6-s">Sliders set relative importance. The percentage is each criterion's share of its half.</p><div id="air6-weights"></div>
<p class="air6-btns"><button type="button" class="ail-btn air6-alt" id="air6-eq">Make weights equal</button> <button type="button" class="ail-btn air6-alt" id="air6-rs">Reset weights and blend</button></p>
<p class="air6-h">Minimum gates</p><p class="air6-s">A score below the minimum stops the use case, whatever its total.</p><div id="air6-gates"></div></div>
</div>
<p class="air6-btns"><button type="button" class="ail-btn" id="air6-csv">Download as CSV</button><span class="ail-copied" id="air6-csv-ok" role="status"></span></p>
</section>"""

BODY = f"""
<p class="lead">Score each AI use case from 1 to 5 on eight questions, three about value and five about feasibility. Weight the answers, add them up, and stop anything that fails a minimum. Then change the weights and see whether the winner still wins. That last step tells you more than the scores do.</p>
<p>You need the list of candidates from your use-case workshop ({plink(5)}) and about 90 minutes with the people who were in the room. The result is a ranked list, a reason beside every score, and a plain statement of how sure you are. For a quick first pass, two scores and no weights are enough; <a href="one-page-ai-strategy-for-smes.html">our one-page AI strategy article</a> has that version.</p>

<h2>What the finished ranking looks like</h2>
<p>{CASE}, our fictional 45-person light-fixture maker, came out of its workshop with eight candidates. Here is where they landed.</p>
{T_RANK}
<p>Order entry from emailed purchase orders (POs) leads. Quote drafting has the highest value of all, but weaker feasibility: win or loss is recorded for only 71% of past quotes, and each salesperson prices a little differently. Two ideas are stopped, whatever their totals. The rest of this article shows how to build a table like this and how far to trust it.</p>

<h2>Step 1: agree what the numbers mean before anyone scores</h2>
<p>A 4 means nothing until the group agrees what a 4 looks like. Federal guidance on buying audit services makes the same point about bids: it recommends a marking scale that ties each level to points{cite('tbs_eval')}. Read these two tables aloud first, and change the wording to suit your business.</p>
{T_V}
{T_F}
<p>Three rules keep the scores clean.</p>
<ul>
<li><b>Count each benefit once.</b> The UK government's manual on this kind of scoring warns against double counting{cite('mca_manual')}. {CASE} gave order entry 4 for size of saving, on hours alone. The cost of fixing errors was already rewarded under "fits a priority".</li>
<li><b>Leave price out.</b> A newer UK guide says cost should never be one of the weighted criteria and should be assessed separately{cite('mcda_guide')}. Here, the cost ceiling and payback come in {plink(8)} and {plink(9)}.</li>
<li><b>Score today, not after the fix.</b> If the item list needs cleaning, score it uncleaned. {plink(4)} shows how to test data by sampling, so the data score rests on a count.</li>
</ul>

<h2>Step 2: set the weights, before you see any totals</h2>
<p>A weight says how much one criterion counts against the others. Set weights first. If you set them after seeing totals, someone will bend them until their favourite wins.</p>
<p>Asking "how important is this?" is a trap. If every candidate has much the same score on a criterion, that criterion cannot separate them, however important it is. The UK manual therefore ties a weight to the gap between options as well as to how much that gap matters{cite('mca_manual')}. A better question is: "Which would I rather have, a move from 1 to 5 on this line or on that one?" The line you pick gets more weight.</p>
<p>{CASE} put 40% of value on its 2027 priorities, because the owner, Dana, wanted projects that served the plan. It put 30% of feasibility on data, because poor data is slow to fix. These weights are {CASE}'s choice, not a standard. Set your own, then use Step 5 to see whether they matter.</p>

<h2>Step 3: do the arithmetic once by hand</h2>
<p>Multiply each score by its weight and add. Do one use case on a whiteboard so everybody sees there is no magic in the spreadsheet.</p>
{T_CALC}
<p>The headline number blends the halves equally. Always show value and feasibility beside it. A 3.85 made of 4.75 and 2.95 needs groundwork first. A 3.73 made of 3.45 and 4.00 could start sooner but would matter less.</p>

<h2>Step 4: add gates that no total can override</h2>
<p>Adding up has a weakness: strong scores hide a fatal one. Suppose order entry had scored 1 on risk because nobody would check the drafts. Its total would fall only from 4.33 to 4.10, and it would still rank first. A weighted sum alone would send you into an unsafe project.</p>
<p>A gate fixes that. It is a minimum score on one criterion, and falling below it stops the use case until something changes. Treasury Board's business case guide handles options in a similar way: any that miss a screening criterion are ruled out before the comparison{cite('tbs_bcg')}. {CASE} set four gates:</p>
<ul>
<li><b>Data ready: at least 2.</b> With no recorded data, there is nothing to work from.</li>
<li><b>Systems can connect: at least 2.</b> There must be some way to get data in and out.</li>
<li><b>Risk can be controlled: at least 3.</b> A person must be able to catch a mistake before it does harm.</li>
<li><b>Owner and skills: at least 2.</b> A project nobody owns will stall.</li>
</ul>
<p>Two candidates stop here. The <b>powder-coat inspection camera</b> scores 1 on data and 1 on systems. The line controller shows its readings on a screen and saves none of them, and there are no labelled photos of good and bad parts. The <b>website chatbot</b> scores 2 on risk, because it would answer customers with nobody checking first. That risk is real in British Columbia. In 2024 the province's Civil Resolution Tribunal held Air Canada responsible for wrong information from its website chatbot{cite('moffatt')}.</p>
<p>Both were also last on points, so the gates did not change the order this time. They still did two jobs: they gave a clear reason, and they named what must change. "Start saving line readings and photos" is more useful to the person who suggested the camera than "you came seventh".</p>
<p>A stop does not have to be final. Federal project gating separates "not ready, finish the open items and come back" from "end the project"{cite('tbs_gate')}. Write down which one you mean. Keep gates few, and set them before scoring. {plink(7)} checks risk in far more depth for the one use case you choose.</p>

<h2>Step 5: change the blend and watch the order</h2>
<p>This test is called sensitivity analysis: change an assumption and see whether the answer changes. Start with the blend between value and feasibility, since reasonable people disagree about it. An ambitious owner leans to value. A tired operations team leans to feasibility.</p>
{F_BLEND}
<p>The chart gives three answers.</p>
<ol>
<li><b>First place is safe.</b> Order entry leads from the far left, where it ties with invoice capture on feasibility alone, until value carries about 91% of the weight. Few owners would go that far.</li>
<li><b>Second place is not.</b> At 30% value and 70% feasibility, invoice capture (3.84) beats quote drafting (3.49). They swap at about 45% value, only five points from where {CASE} started.</li>
<li><b>Some ideas cannot win.</b> Order entry scores at least as high as the demand forecast, the camera and the chatbot on all eight lines. No set of weights can put those three ahead of it.</li>
</ol>
<p>Test the weights inside each half too. With equal weights, order entry still totals {EQ[OE[0]]}, while quote drafting and invoice capture tie at {EQ[QD[0]]}. Equal weights are a respectable check. In a classic 1979 paper on prediction, psychologist Robyn Dawes found that simple equal weighting did better than expert judges in the studies he compared, and argued that knowing what to look at matters more than fine-tuning weights{cite('dawes')}. His cases were not AI projects, but the lesson carries: spend your time on the criteria and the evidence.</p>

<h2>Try it with your own list</h2>
{TOOL}

<h2>How much should you trust the decimals?</h2>
<p>Not much. Every number began as somebody's judgment on a five-point scale. Multiplying by weights gives two decimals, but it adds no knowledge. A total of 4.33 is not twice as good as 2.13, either. It only says which came out higher under these assumptions.</p>
<p>One person changing one score by one point can move a total by up to 0.20 in this model. So treat a gap of 0.20 or less as a tie.</p>
{F_BAND}
<p>We also tested all the scores at once. We let each of the 64 scores drop a point, stay, or rise a point at random, never below 1 or above 5, many thousands of times. Order entry finished first in about 84% of the runs. Quote drafting beat invoice capture in about 53%, close to a coin toss. The honest statement is: "Order entry is our best start. Second place is a judgment call."</p>

<h2>Step 6: use disagreement instead of averaging it away</h2>
<p>Score alone first, then talk. In a small 2018 study of expert estimates, people answered privately, discussed the results, then answered again. After the discussion, stated confidence matched reality better in four of the eight groups and worse in one{cite('idea')}. For your meeting:</p>
<ol>
<li>Each person writes scores for one use case without speaking.</li>
<li>Everyone shows their numbers together, and the owner shows last.</li>
<li>Where scores are one point apart, take the middle and move on.</li>
<li>Where they are two or more apart, the highest and lowest scorers explain. Usually one knows something the others do not.</li>
<li>Score that line again and write one sentence saying why.</li>
<li>If you still disagree, run both scores. If the order does not change, stop arguing. If it does, go and find the missing fact.</li>
</ol>
<p>The UK manual notes that groups tend to argue more about weights than scores, and that trying different weights often shows the same two or three options near the top{cite('mca_manual')}. That usually calms the room.</p>

<h2>When two scores are too close</h2>
<p>Do not add a decimal or invent a ninth criterion. Ask these questions in order:</p>
<ol>
<li>Which one serves the higher business priority?</li>
<li>Which one has a smaller first step that can be undone?</li>
<li>Which one prepares the ground for another project on the list?</li>
<li>Whose owner has time in the next 90 days?</li>
</ol>
<p>{CASE} used the first question. Answering quote requests within one business day is a 2027 priority, and invoice capture serves no priority directly. So quote drafting is second and invoice capture third. Quote drafting also has homework: record the outcome of every quote and fix the price sheet while the order entry pilot runs. If that homework stalls, invoice capture is ready to move up.</p>
{callout('Write this under your ranking', '<p>"We chose ___. It stays first unless ___. Second place is close between ___ and ___, and we picked ___ because ___. We stopped ___ until ___. Scored on ___ by ___." Six months from now, this will be worth more than the spreadsheet.</p>', 'key')}

<h2>Common questions</h2>
<h3>Why include feasibility at all? Should we not chase the biggest prize?</h3>
<p>A first project also has to finish. A valuable idea that stalls on data or systems returns nothing. If your company has already run AI projects well, a higher weight on value is reasonable.</p>
<h3>How many use cases should we score?</h3>
<p>Six to ten. With fewer, just discuss them. With more, drop those that fail a gate first, then score the rest.</p>
<h3>Can we use different criteria?</h3>
<p>Yes. Keep it to about eight, make sure each one asks something different, and write what 1, 3 and 5 mean. If you would rather start from ready-made ideas, our free <a href="../digital-ai-adoption-toolkit.html">Digital and AI Adoption Toolkit</a> scores 34 common use cases on value, effort and risk.</p>
<h3>When should we score again?</h3>
<p>After each pilot, when a gate item is fixed, or when priorities change. Keep the old sheet, so you can see which early scores were wrong and in which direction.</p>

<h2>Key takeaways</h2>
<ul>
<li>Describe what a 1, a 3 and a 5 look like before anyone scores, and set weights before anyone sees totals.</li>
<li>Show value and feasibility beside the total. The mix tells you what to do next.</li>
<li>Use a few minimum gates, because a weighted sum can hide a fatal weakness.</li>
<li>Change the blend and the weights. A winner that survives is a sound choice; a close second is a judgment call.</li>
<li>The scores are opinions with reasons attached. Treat small gaps as ties and keep the reasons.</li>
</ul>
<p><b>Next:</b> {plink(7, 'Part 7, a risk check for your chosen use case')}, takes the winner and asks what could go wrong before you commit.</p>
"""

ANCH = [["Fits a business priority", "No link to any priority on the owner's list", "Helps a priority indirectly", "Moves the number in a priority directly"],
        ["Size of saving", "Task uses under 10 hours a month", "About 30 hours a month", "80 hours a month or more"],
        ["Result can be measured", "Nobody could say later if it worked", "Someone must start counting first", "Already counted, or quick to count"],
        ["Data ready", "Not recorded anywhere", "Exists, with gaps you can name", "Sampled, and good enough for this use"],
        ["Systems can connect", "No export, import or connection", "File export and import, some manual steps", "A documented connection you have tested"],
        ["Process is steady", "Everyone does it differently", "Main steps agreed, exceptions common", "Written down, followed, few exceptions"],
        ["Risk can be controlled", "A mistake does harm before anyone sees it", "A person can catch mistakes, with skill and time", "Mistakes are easy to spot and undo"],
        ["Owner and skills", "Nobody will own it", "Named owner, short on time or skills", "Named owner with time, skills and interest"]]

SCRIPT = "var CR=" + _json.dumps(ANCH) + ",W0=" + _json.dumps(WV + WF) + ",EX=" + _json.dumps([[u[0], u[1] + u[2]] for u in UC]) + r""";
var $=function(i){return document.getElementById('air6-'+i)}; if(!$('tool')) return;
var GATE=[[3,2],[4,2],[6,3],[7,2]], data, W=W0.slice(), G={}, cur=0, MAX=12;
GATE.forEach(function(g){G[g[0]]=g[1]});
function mk(t,a,s){var e=document.createElement(t);for(var k in a||{})e.setAttribute(k,a[k]);if(s!=null)e.textContent=s;return e}
function copy(){return EX.map(function(r){return {n:r[0],s:r[1].slice()}})}
function nm(r,i){return r.n.trim()||'Use case '+(i+1)}
/* whole-number arithmetic throughout, so 4.325 rounds up to 4.33 */
function r2(num,den){var q=Math.floor((200*num+den)/(2*den));return Math.floor(q/100)+'.'+('0'+q%100).slice(-2)}
function wts(){var v=W.slice(0,3),f=W.slice(3),sum=function(a){return a.reduce(function(x,y){return x+y},0)};
 if(!sum(v))v=[1,1,1]; if(!sum(f))f=[1,1,1,1,1]; return {w:v.concat(f),V:sum(v),F:sum(f)}}
function num(p,b,k){return b*p.v*k.F+(100-b)*p.f*k.V}
function parts(r,k){var v=0,f=0;r.s.forEach(function(x,i){if(i<3)v+=x*k.w[i];else f+=x*k.w[i]});return {v:v,f:f}}
function calc(b){var k=wts(),D=100*k.V*k.F;
 var L=data.map(function(r,i){var p=parts(r,k),st=GATE.filter(function(g){return G[g[0]]&&r.s[g[0]]<G[g[0]]}).map(function(g){return CR[g[0]][0].toLowerCase()});
  return {i:i,n:nm(r,i),p:p,t:num(p,b,k),stop:st}});
 L.sort(function(a,c){return (a.stop.length?1:0)-(c.stop.length?1:0)||c.t-a.t||a.i-c.i});
 var step=0;k.w.forEach(function(w,i){step=Math.max(step,i<3?b*w*k.F:(100-b)*w*k.V)});
 return {L:L,k:k,D:D,step:step}}
function ranks(L){var out=[];L.forEach(function(x,i){if(x.stop.length){out.push('–');return}
 var first=i;while(first>0&&L[first-1].t===x.t)first--;var tie=(i>first)||(L[i+1]&&!L[i+1].stop.length&&L[i+1].t===x.t);out.push((first+1)+(tie?'=':''))});return out}
function draw(){var b=+$('b').value,c=calc(b),L=c.L,k=c.k,rk=ranks(L),body=$('rows');
 $('b-o').textContent=b+'% value, '+(100-b)+'% feasibility';body.textContent='';
 L.forEach(function(x,i){var tr=mk('tr',x.stop.length?{'class':'stop'}:{}),td=mk('td');
  tr.appendChild(mk('td',{'class':'rk'},rk[i]));td.appendChild(mk('span',{'class':'nm'},x.n));
  var bar=mk('span',{'class':'bar','aria-hidden':'true'}),fill=mk('span');fill.style.width=(x.t/c.D/5*100).toFixed(1)+'%';bar.appendChild(fill);td.appendChild(bar);
  var note=x.stop.length?'Stopped by gate: '+x.stop.join(', '):(i>0&&L[i-1].t-x.t<=c.step)?(L[i-1].t===x.t?'Tied with the one above':'Too close to the one above to call'):'';
  if(note)td.appendChild(mk('span',{'class':'nt'},note));tr.appendChild(td);
  tr.appendChild(mk('td',{},r2(x.p.v,k.V)));tr.appendChild(mk('td',{},r2(x.p.f,k.F)));tr.appendChild(mk('td',{'class':'tt'},r2(x.t,c.D)));body.appendChild(tr)});
 msg(b,c);shares(k)}
function msg(b,c){var m=$('msg'),live=c.L.filter(function(x){return !x.stop.length});m.textContent='';
 if(!live.length){m.appendChild(mk('p',{},'Every use case is stopped by a gate. Fix the weakest scores first, or look for other candidates.'));return}
 if(live.length>1&&live[0].t===live[1].t){m.appendChild(mk('p',{},'First place is a tie at these settings. Use a tie-break question, not another decimal.'))}
 else{var top=live[0],lo=b,hi=b,ok=function(q){var t=num(top.p,q,c.k);return live.every(function(x){return num(x.p,q,c.k)<=t})};
  while(lo>0&&ok(lo-1))lo--;while(hi<100&&ok(hi+1))hi++;
  var p=mk('p');p.appendChild(mk('b',{},top.n));p.appendChild(document.createTextNode(live.length<2?' is the only use case that passes the gates.':lo===0&&hi===100?' stays first at any blend of value and feasibility.':' stays first, or tied for first, while value carries '+lo+'% to '+hi+'% of the weight.'));m.appendChild(p)}
 m.appendChild(mk('p',{},'One point on one criterion can move a total by up to '+r2(c.step,c.D)+' here. Treat gaps of that size or less as ties.'))}
function shares(k){W.forEach(function(w,i){var s=k.w[i]/(i<3?k.V:k.F)*100,t=Math.round(s)+'%';$('w'+i+'-o').textContent=t;$('w'+i).value=w;$('w'+i).setAttribute('aria-valuetext',t+' of '+(i<3?'value':'feasibility'))})}
function pick(){var p=$('pick');p.textContent='';data.forEach(function(r,i){p.appendChild(mk('option',{value:i},nm(r,i)))});p.value=cur}
function desc(i){var v=data[cur].s[i],a=CR[i];$('d'+i).textContent=v===1?a[1]:v===3?a[2]:v===5?a[3]:v===2?'Between 1 and 3 (3: '+a[2].charAt(0).toLowerCase()+a[2].slice(1)+')':'Between 3 and 5 (5: '+a[3].charAt(0).toLowerCase()+a[3].slice(1)+')'}
function form(){$('name').value=data[cur].n;CR.forEach(function(c,i){$('s'+i).value=data[cur].s[i];desc(i)});$('del').disabled=data.length<2;$('add').disabled=data.length>=MAX}
function all(){pick();form();draw()}
CR.forEach(function(c,i){
 if(i===0||i===3){$('scores').appendChild(mk('p',{'class':'air6-g'},i?'Feasibility':'Value'));$('weights').appendChild(mk('p',{'class':'air6-g'},i?'Feasibility':'Value'))}
 var d=mk('div',{'class':'air6-sc'}),l=mk('label',{'for':'air6-s'+i},c[0]),s=mk('select',{id:'air6-s'+i,'aria-describedby':'air6-d'+i});
 for(var q=1;q<=5;q++)s.appendChild(mk('option',{value:q},q));d.appendChild(l);d.appendChild(s);d.appendChild(mk('span',{id:'air6-d'+i}));$('scores').appendChild(d);
 s.addEventListener('change',function(){data[cur].s[i]=+s.value;desc(i);draw()});
 var w=mk('div',{'class':'sl'});w.appendChild(mk('label',{'for':'air6-w'+i},c[0]));var r=mk('input',{type:'range',id:'air6-w'+i,min:0,max:100,step:5});w.appendChild(r);w.appendChild(mk('output',{id:'air6-w'+i+'-o','for':'air6-w'+i}));$('weights').appendChild(w);
 r.addEventListener('input',function(){W[i]=+r.value;draw()})});
GATE.forEach(function(g){var i=g[0],d=mk('div',{'class':'air6-gt'}),s=mk('select',{id:'air6-g'+i});d.appendChild(mk('label',{'for':'air6-g'+i},CR[i][0]));
 [[0,'No gate'],[2,'At least 2'],[3,'At least 3'],[4,'At least 4']].forEach(function(o){s.appendChild(mk('option',{value:o[0]},o[1]))});s.value=g[1];d.appendChild(s);$('gates').appendChild(d);
 s.addEventListener('change',function(){G[i]=+s.value;draw()})});
function reset(){W=W0.slice();$('b').value=50}
function load(ex){data=ex?copy():[0,1,2].map(function(){return {n:'',s:[3,3,3,3,3,3,3,3]}});cur=0;reset();GATE.forEach(function(g){G[g[0]]=g[1];$('g'+g[0]).value=g[1]});
 preset(ex?'ex':'own');all()}
function preset(k){['ex','own'].forEach(function(i){$(i).classList.toggle('on',i===k);$(i).setAttribute('aria-pressed',i===k)})}
['scores','weights','gates'].forEach(function(i){$(i).addEventListener('input',function(){preset('')})});$('name').addEventListener('input',function(){preset('')});
$('b').addEventListener('input',draw);
$('pick').addEventListener('change',function(){cur=+this.value;form()});
$('name').addEventListener('input',function(){data[cur].n=this.value;pick();draw()});
$('add').addEventListener('click',function(){if(data.length>=MAX)return;data.push({n:'',s:[3,3,3,3,3,3,3,3]});cur=data.length-1;all();$('name').focus()});
$('del').addEventListener('click',function(){if(data.length<2)return;data.splice(cur,1);cur=Math.min(cur,data.length-1);all();$('pick').focus()});
$('eq').addEventListener('click',function(){W=W0.map(function(){return 20});draw()});
$('rs').addEventListener('click',function(){reset();draw()});
$('ex').addEventListener('click',function(){load(true)});
$('own').addEventListener('click',function(){load(false);$('name').focus()});
$('csv').addEventListener('click',function(){var b=+$('b').value,c=calc(b),k=c.k,rk=ranks(c.L);
 function q(s){s=String(s);if(/^\s*[=+\-@\t]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'}
 var R=[['Rank','Use case'].concat(CR.map(function(x){return x[0]}),['Value','Feasibility','Total','Stopped by gate'])];
 c.L.forEach(function(x,i){R.push([rk[i]==='–'?'stopped':rk[i],x.n].concat(data[x.i].s,[r2(x.p.v,k.V),r2(x.p.f,k.F),r2(x.t,c.D),x.stop.join('; ')]))});
 R.push(['','Weight within its half, %'].concat(k.w.map(function(w,i){return (w/(i<3?k.V:k.F)*100).toFixed(1)}),[b,100-b,'','']));
 R.push(['','Minimum gate'].concat(CR.map(function(x,i){return G[i]||''}),['','','','']));
 var u=URL.createObjectURL(new Blob(['\ufeff'+R.map(function(r){return r.map(q).join(',')}).join('\r\n')],{type:'text/csv;charset=utf-8'})),a=mk('a',{href:u,download:'ai-use-case-scores.csv'});
 document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000);$('csv-ok').textContent='Saved to your downloads folder'});
load(true);
"""

CSS = """
.air .air6-rank td:nth-child(3),.air .air6-rank td:nth-child(4){white-space:nowrap}
.air .air6-rank th,.air .air6-rank td{padding-left:8px;padding-right:8px}
.air .air6 .air6-blend{background:#fff;border:1px solid var(--ec-line);border-radius:10px;padding:12px 14px}
.air .air6-list table{display:table;width:100%;border-collapse:collapse;font-size:14.5px;background:#fff;margin:0}
.air .air6-list th{background:var(--ec-navy);color:#fff;text-align:left;padding:7px 8px;font-weight:600}
.air .air6-list td{padding:7px 8px;border-bottom:1px solid var(--ec-line);vertical-align:top}
.air .air6-list th:nth-child(n+3),.air .air6-list td:nth-child(n+3){text-align:right;width:62px}
.air .air6-list .rk{width:48px;font-weight:700;color:var(--ec-navy)}
.air .air6-list .tt{font-weight:700;color:var(--ec-navy)}
.air .air6-list .nm{display:block;font-weight:600;overflow-wrap:anywhere}
.air .air6-list .bar{display:block;height:7px;border-radius:4px;background:#e8edf3;margin:5px 0 2px;overflow:hidden}
.air .air6-list .bar span{display:block;height:100%;background:var(--ec-teal);border-radius:4px}
.air .air6-list .nt{display:block;font-size:13px;color:var(--ec-mute)}
.air .air6-list .stop .bar span{background:#c9a59c}.air .air6-list .stop .nt{color:#a6402b;font-weight:600}
.air .air6-msg{background:#eef8f7;border:1px solid #bfe3df;border-radius:10px;padding:10px 14px;margin:12px 0 18px;font-size:14.5px}
.air .air6-msg p{margin:3px 0}
.air .air6-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:26px}
.air .air6-h{font-weight:700;color:var(--ec-navy);font-size:16.5px;margin:0 0 8px}.air .air6-s{font-size:13.5px;color:var(--ec-mute);margin:0 0 8px}
.air .air6-g{font-size:13.5px;font-weight:700;color:#0b6b65;margin:12px 0 6px}
.air .air6-sc,.air .air6-gt{display:grid;grid-template-columns:1fr auto;gap:2px 10px;align-items:center;margin-bottom:9px;font-size:14.5px}
.air .air6-sc label,.air .air6-gt label{font-weight:600}
.air .air6-sc span{grid-column:1/3;font-size:13px;color:var(--ec-mute);line-height:1.35}
.air .air6-sc select,.air .air6-gt select{font:inherit;padding:5px 8px;min-height:36px;border:1px solid var(--ec-line);border-radius:8px;background:#fff}
.air .air6-btns{margin:6px 0 18px}
.air .air6 .air6-alt{background:#fff;color:var(--ec-teal);border:1px solid var(--ec-teal)}
.air .air6 .ail-btn:disabled{opacity:.5;cursor:default}
.air .air6 .ail-f input,.air .air6 .ail-f select{width:100%;box-sizing:border-box}
@media (max-width:800px){.air .air6-two{grid-template-columns:minmax(0,1fr)}}
@media (max-width:600px){.ec.air .tbl.air6-rank td:first-child{min-width:0}.air .air6.calc{padding:16px 12px}.air .air6-list table{font-size:13.5px}.air .air6-list th,.air .air6-list td{padding:7px 4px}
.air .air6-list th:nth-child(n+3),.air .air6-list td:nth-child(n+3){width:44px}.air .air6-list .rk{width:36px}}
"""
