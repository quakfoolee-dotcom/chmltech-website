"""AI Readiness series, Part 4 (Draft V2): the data inventory, six quality tests, sampling ranges and the in-browser CSV checker."""
import json
from math import sqrt, ceil
from aircommon import (Fig, callout, plink, cite, C, CASE, svg_open, txt, rect, line, circle)

TITLE = "Is Your Data Good Enough for AI? A Data Inventory and Six Quality Tests"
DESC = ("A data strategy for AI that a small business can finish: one inventory, six quality tests you can run by sampling, "
        "and a short clean-up plan.")
TAGS = ["data strategy for AI", "data quality", "data inventory", "AI readiness", "data cleaning", "master data", "SME data"]
SRC = {
    "tbs_dq": ("Treasury Board of Canada Secretariat: Guidance on Data Quality (10 January 2024)",
               "https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/information-management/guidance-data-quality.html"),
    "nist_prop": ("NIST/SEMATECH e-Handbook of Statistical Methods: 7.2.4.1 Confidence intervals (for a proportion, Wilson method)",
                  "https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm"),
    "fpp3_short": ("Hyndman and Athanasopoulos: Forecasting: Principles and Practice, 3rd ed., section 13.7, Very long and very short time series",
                   "https://otexts.com/fpp3/long-short-ts.html"),
    "ms_zeros": ("Microsoft Support: Keeping leading zeros and large numbers",
                 "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"),
    "bc_pipa": ("Office of the Information and Privacy Commissioner for BC: A Guide for Businesses and Organizations to British Columbia's Personal Information Protection Act (October 2015)",
                "https://oipc.bc.ca/guidance-documents/1438"),
    "opc_brief": ("Office of the Privacy Commissioner of Canada: PIPEDA requirements in brief",
                  "https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda_brief/"),
    "c36": ("Parliament of Canada, LEGISinfo: Bill C-36, 45th Parliament, 1st session (status checked 23 December 2026)", "https://www.parl.ca/legisinfo/en/bill/45-1/c-36"),
    "opc_genai4": ("Federal, provincial and territorial privacy regulators: Principles for responsible, trustworthy and privacy-protective generative AI technologies (7 December 2023)",
                   "https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/"),
}


# ---------- numbers: everything statistical is computed here ----------
def wilson(k, n, z=1.959964):
    """Approximate 95% range for a proportion, in percent (Wilson score interval)."""
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, 100 * (c - h)), 100 * (c + h)


def rng(k, n):
    lo, hi = wilson(k, n)
    return f"{lo:.0f}% to {hi:.0f}%"


BOM = rng(43, 50); assert BOM == "74% to 93%", BOM
Z2 = 1.959964 ** 2
N98 = ceil(Z2 * 0.98 / 0.02)           # clean sample needed before the range starts at 98%
assert N98 == 189 and wilson(0, N98)[1] <= 2.0 < wilson(0, N98 - 1)[1]
W20, W50 = rng(17, 20), BOM
assert rng(18, 20) == "70% to 97%"
assert round(6200 * .08) == 496 and round(6200 * .14) == 868 and round(1900 * .11) == 209
Q_OUT = round(4300 * .71); Q_MISS = 4300 - Q_OUT
MIN_D, MIN_L = 4, 5                    # planning allowances for this part's example only: minutes per duplicate, per lead time
H_CUST, H_ITEM, H_LEAD = 209 * MIN_D / 60, 496 * MIN_D / 60, 868 * MIN_L / 60
H_ALL = H_CUST + H_ITEM + H_LEAD

f = Fig()

# ---------- tables ----------
T_INV = f.table(
    ["Business object", "Where copies sit today", "System of record", "Owner", "Known problems"],
    [["Customers", "ERP, CRM, accounting, website enquiries", "ERP", "Sales manager", "1,900 records, 11% duplicates (209)"],
     ["Items", "ERP, quoting spreadsheet, CAD", "ERP", "Purchasing lead", "6,200 items, 8% duplicates (496)"],
     ["Supplier lead times", "ERP, purchasing emails", "ERP", "Purchasing lead", "Missing on 14% of items (868)"],
     ["Bills of materials", "CAD, ERP (retyped)", "ERP", "Operations manager", "43 of 50 sampled were correct"],
     ["Quotes and outcomes", "Quoting spreadsheets, SharePoint, CRM", "CRM, once all six sales staff use it", "Sales manager", "4,300 files, won or lost recorded for 71%"],
     ["Sales orders", "Email, ERP", "ERP", "Operations manager", "Retyped from emailed POs, 4% with an entry error"],
     ["Install guides and drawings", "SharePoint, email, desktops", "SharePoint", "Operations manager", "Old versions not yet checked"],
     ["Powder-coat readings", "Controller screen only", "None", "Operations manager", "Not saved, so there is no history"]],
    f"{CASE}'s data inventory. One row for each kind of thing the business keeps records about.", num_cols=[], cls="prose")

T_SIX = f.table(
    ["Test", "Question", "One-hour check", f"{CASE}"],
    [["1. Filled in", "Are the fields this use needs there?", "Count blanks in the whole list, then look at 20 filled values", "Lead time missing on 868 of 6,200 items"],
     ["2. Listed once", "Does each thing have one record?", "Count matches in the whole list, then judge 30 pairs by eye", "Items 8%, customers 11% duplicated"],
     ["3. Written one way", "Do units, dates and names follow one style?", "Scan each column for mixed styles", "Still to be checked"],
     ["4. Joins up", "Does a code in one place find the same thing in another?", "Take 50 past PO lines and find each item in the ERP", "No cross-reference for customer part numbers yet"],
     ["5. True", "Does the record agree with the part, the paper or the supplier?", "50 random records against the source. For slow checks, 20 now and 30 later", "Bills of materials: 43 of 50 correct"],
     ["6. Up to date", "Has it changed since anyone looked?", "Sort by last change, then check 30 records", "Quoting price sheet: still to be sampled"]],
    "Our six tests, in the order we would run them: what a spreadsheet can count comes first, and what needs a person comes last. Tests 1 and 2 can use the whole list.", num_cols=[], cls="prose")

ERRS = [0, 1, 2, 5, 10]


def er(k, n):
    lo, hi = wilson(k, n)
    a = lambda v: "0%" if v < .05 else f"{v:.0f}%" if v >= 1 else "under 1%"
    return f"{a(lo)} to {a(hi)}"


T_LOOK = f.table(
    ["Mistakes found", "Checked 20", "Checked 50", "Checked 100"],
    [[str(k), er(k, 20), er(k, 50), er(k, 100)] for k in ERRS],
    f"Likely share of wrong records in the whole list, by sample size and mistakes found. Approximate 95% ranges, Wilson method{cite('nist_prop')}, "
    "for a random sample from a much larger list.", num_cols=[1, 2, 3])

T_GOOD = f.table(
    ["Type of use", "What it needs", "Good enough to start a pilot", "What catches the rest"],
    [["Order entry from emailed POs", "Clean customer and item codes, and a cross-reference from customer part numbers to yours", "No duplicates among active codes. On 50 past PO lines, a person finds one clear match for at least 48", "A person checks and releases every order"],
     ["Document search with sources", "Current, readable files in one place", "Old versions moved out. The files contain the answer to at least 18 of 20 real staff questions", "The answer shows its source, and staff open it"],
     ["Quote drafting from past quotes", "Past quotes with outcomes, and one current price list", "Won or lost recorded on at least 90% of the last two years' quotes", "The sales manager approves each quote"],
     ["Supplier invoice capture", "Clean supplier list and purchase orders in the ERP", "On 50 past invoices, at least 45 match one supplier and one purchase order", "The controller reviews mismatches before payment"],
     ["Demand forecast", "Years of sales history by item, plus correct bills of materials and lead times", "At least two full years by month, more if demand is uneven, and it beats your present method on months held back", "The buyer reviews orders above a set value"],
     ["Inspection camera", "Saved pictures, each labelled good or with the defect", "Many pictures of good parts from your own line, plus enough examples of each known defect to test what gets missed", "An inspector checks rejects and a sample of passes"]],
    "What good enough means depends on the use. The thresholds are our starting points, not a standard, and a small sample is a rough guide: 18 of 20 is consistent with anything from about 70% to 97%. Tighten them where a mistake costs more.", num_cols=[], cls="prose")


# ---------- figure 1: the same 86% at four sample sizes ----------
def fig_range():
    W, H = 860, 300
    x0, x1 = 210, 640
    X = lambda p: x0 + (p - 65) / 35 * (x1 - x0)
    s = svg_open(W, H, "Likely range around a result of 86 percent for samples of 50, 100, 200 and 400 records")
    for p in range(65, 101, 5):
        s += line(X(p), 48, X(p), 240, C["light"], 1) + txt(X(p), 260, f"{p}%", 12.5, C["mute"], "middle")
    s += txt(24, 28, "Sample", 13, C["mute"], weight="600") + txt(x1 + 34, 28, "Likely range for the full list", 13, C["mute"], weight="600")
    s += line(X(86), 40, X(86), 240, C["amber"], 1.5, "4 4") + txt(X(86), 28, "86% in the sample", 12.5, "#8a5300", "middle", "600")
    for i, n in enumerate((50, 100, 200, 400)):
        k, y = round(.86 * n), 70 + i * 48
        lo, hi = wilson(k, n)
        col = C["teal"] if n == 50 else C["blue"]
        s += txt(24, y + 5, f"{k} of {n} correct", 14, weight="700" if n == 50 else "400")
        s += line(X(lo), y, X(hi), y, col, 5) + line(X(lo), y - 9, X(lo), y + 9, col, 2.5) + line(X(hi), y - 9, X(hi), y + 9, col, 2.5)
        s += circle(X(86), y, 6.5, col, "#fff", 2)
        s += txt(x1 + 34, y + 5, f"{lo:.0f}% to {hi:.0f}%", 14, weight="700" if n == 50 else "400")
    return s + txt((x0 + x1) / 2, 286, "Share of records that are correct", 13, C["ink"], "middle", "600") + "</svg>"


# ---------- figure 2: which data each use case needs ----------
def fig_needs():
    cols = [("Customer", "list"), ("Item", "codes"), ("Supplier", "records"), ("Bills of", "materials"), ("Quotes and", "outcomes"), ("Sales", "history"), ("Files and", "emails")]
    rows = [("Order entry from emailed POs", "MM...HH"), ("Quote drafting", "HMHHM.H"), ("Supplier invoice capture", ".HM...H"),
            ("Product and guide assistant", ".H....M"), ("Component demand forecast", ".MMM.M."), ("Warranty email sorting", "HH....M")]
    L, cw, rh, top = 206, 92, 44, 58
    W, H = 860, top + rh * len(rows) + 46
    s = svg_open(W, H, "Grid of six use cases against seven kinds of data, showing which data must be clean first and which only helps")
    s += rect(L, 6, 7 * cw, top - 8, C["navy"], 6)
    for j, (a, b) in enumerate(cols):
        cx = L + cw * (j + .5)
        s += txt(cx, 27, a, 13, "#fff", "middle", "600") + txt(cx, 44, b, 13, "#fff", "middle", "600")
    for i, (n, m) in enumerate(rows):
        y = top + i * rh
        if i == 0: s += rect(2, y + 1, W - 12, rh - 2, "#eef8f7", 6)
        s += txt(10, y + rh / 2 + 5, n, 13, weight="700" if i == 0 else "400")
        for j, ch in enumerate(m):
            x = L + j * cw
            if ch == "M": s += rect(x + 5, y + 6, cw - 10, rh - 12, C["teal"], 6) + txt(x + cw / 2, y + rh / 2 + 5, "Clean first", 12.5, "#fff", "middle", "700")
            elif ch == "H": s += rect(x + 5, y + 6, cw - 10, rh - 12, "#d5ebe8", 6) + txt(x + cw / 2, y + rh / 2 + 5, "Helps", 12.5, "#0a4f4a", "middle", "600")
            else: s += txt(x + cw / 2, y + rh / 2 + 5, "–", 14, "#5a6475", "middle")
        if i: s += line(2, y, L + 7 * cw, y, C["light"], 1)
    y = H - 14
    s += rect(L, y - 13, 18, 16, C["teal"], 3) + txt(L + 25, y, "needed before a pilot", 12.5, C["mute"])
    s += rect(L + 180, y - 13, 18, 16, "#d5ebe8", 3) + txt(L + 205, y, "useful, can wait", 12.5, C["mute"])
    return s + txt(L + 330, y, "–  not needed", 12.5, C["mute"]) + "</svg>"


F_RANGE = f.figure(fig_range(), "The same 86% result at four sample sizes. The bar is the approximate 95% range for the full list. Checking four times as many records cuts the width roughly in half.")
F_NEEDS = f.figure(fig_needs(), f"Six of {CASE}'s candidate use cases and the data each one needs. Order entry, its first choice, needs only two lists cleaned.")

TOOL = f"""
<section class="calc air4" id="air4-tool" aria-labelledby="air4-t">
<p class="calc-t" id="air4-t">Interactive: check a list for blanks, duplicates and mixed formats</p>
<p class="calc-i">It opens with a made-up list in the style of {CASE}'s item file. To use your own, export a list as CSV, then paste it or choose the file. The check runs in your browser. Nothing is saved or sent.</p>
<div class="presets"><button type="button" id="air4-sample" class="on">Load sample data</button><button type="button" id="air4-clear">Clear and use my own</button></div>
<div class="air4-in">
<label class="ail-f" for="air4-csv"><span>Your list, with column names in the first line</span><textarea id="air4-csv" rows="9" spellcheck="false" autocomplete="off" wrap="off" aria-describedby="air4-help"></textarea></label>
<p class="air4-help" id="air4-help">Commas, semicolons and tabs all work, so you can also paste straight from a spreadsheet. Limit: 50,000 rows or 8 MB. Leave out names and other personal details you do not need.</p>
<div class="air4-ctl">
<label class="ail-f" for="air4-file"><span>Or choose a CSV file</span><input type="file" id="air4-file" accept=".csv,.txt,.tsv,text/csv,text/plain"></label>
<label class="ail-f" for="air4-key"><span>Column that should be unique</span><select id="air4-key"></select></label>
</div>
<label class="air4-chk"><input type="checkbox" id="air4-loose" checked> <span>Treat look-alikes as the same: ignore capitals, spaces, accents and punctuation</span></label>
<button type="button" class="ail-btn" id="air4-go">Check the data</button> <span class="ail-copied" id="air4-msg" role="status"></span>
</div>
<div id="air4-out"></div>
</section>"""

BODY = f"""
<p class="lead">Your data is good enough for AI when it passes a few simple tests for one specific use. It does not have to be perfect, and you do not have to clean all of it. For a small business, a data strategy for AI is three things: an inventory of what you hold, six tests on the lists that matter, and a short clean-up plan.</p>
<p>You may have expected a data strategy to include a data warehouse, a governance committee and a multi-year roadmap. Large organizations may need those. A company of 10 to 200 people can usually start with one page and a few days of checking. This part shows how, with a data checker you can use on your own list.</p>
<p>The example is {CASE}, the fictional 45-person lighting maker used through this series. It scored 2 out of 5 for data in {plink(1)}. It can still run a useful first AI project.</p>

<h2>Start with a data inventory</h2>
<p>A data inventory is a list of the main things your business keeps records about, where each one lives, and who looks after it. {plink(3)} maps your applications. This list is different. It follows the customers, items and orders that pass through them.</p>
<p>As a rule of thumb, 8 to 15 rows is enough for a small firm. Fill it in with the people who use the records, in one meeting:</p>
<ol>
<li><b>List the objects.</b> An object is a kind of thing you keep records about, such as a customer, an item or a quote.</li>
<li><b>Write down every place a copy sits.</b> Include spreadsheets, inboxes and paper.</li>
<li><b>Choose one system of record for each object.</b> This is the copy that wins when two copies disagree. Other systems may hold a copy, but corrections start here. Pick a few values and see whether you can find the original record and who last changed it. When an AI tool gives a wrong answer, that trail shows whether the tool or the data was at fault.</li>
<li><b>Name one owner.</b> Pick a person who knows what a right answer looks like. That is rarely the IT provider.</li>
<li><b>Note known problems and personal information.</b></li>
</ol>
{T_INV}
<p>Two rows stand out. Customers sit in four places, so any AI tool needs to be told which copy to trust. Powder-coat readings sit nowhere. No clean-up can fix data that was never saved, so the first step there is to start recording.</p>

<h2>Run six tests, one hour each</h2>
<p>There are longer checklists. The federal government's guidance uses nine dimensions of data quality{cite('tbs_dq')}. We use six, worded so that a manager can test them without a specialist.</p>
{T_SIX}
<p>For any check by eye, take a <b>random sample</b>. Do not take the first 50 rows, which are often the oldest, or let someone pick examples they remember. In a spreadsheet, add a column with <code>=RAND()</code>, copy it and paste it back as values, sort by it, and take the top 50.</p>

<h3>1. Filled in: are the fields this use needs there?</h3>
<p>Filter each column for blanks and count them. You can do this for the whole list, so there is no sampling guesswork. Then look at 20 filled values for blanks in disguise: 0, TBD, N/A, or a date like 1900-01-01. {CASE} has no lead time on 868 of 6,200 items, which is 14%.</p>
<p>Only count fields that the use needs. An empty fax number does not matter.</p>

<h3>2. Listed once: does each thing have one record?</h3>
<p>Make a simplified copy of the name or code, with capitals, spaces and punctuation removed. Count the values that appear more than once. The tool below does this. Then judge 30 of the matched pairs by eye. Some will be real duplicates. Others will be two branches of one customer, which should stay separate.</p>
<p>Matching on codes misses the same item entered under two different codes. Run the check a second time on the description.</p>

<h3>3. Written one way: do units, dates and names follow one style?</h3>
<p>Scan each column for mixed styles, such as "EA" and "each", or three ways of writing a date. Agree one style for each column and write it at the top of the list.</p>
<p>Spreadsheets can cause this damage. By default, Excel drops leading zeros and turns very long numbers into scientific notation{cite('ms_zeros')}. Item code 00123 becomes 123, and no longer matches the ERP. Import code columns as text.</p>

<h3>4. Joins up: does a code in one place find the same thing in another?</h3>
<p>AI work usually crosses two lists: the customer's words and yours. Take 50 lines from past purchase orders and try to find each item in the ERP, using only what the customer wrote. Count how many lead to one clear match. Do the same with 50 customers in the CRM and the ERP.</p>
<p>This is the test that order entry depends on most. A list can be complete, tidy and true, and still fail it.</p>

<h3>5. True: does the record agree with the part, the paper or the supplier?</h3>
<p>Compare each sampled record with the best evidence: the part on the shelf, the signed purchase order, the supplier's latest quote. Mark it right or wrong, with no "nearly". At about a minute each, 50 item records fit in an hour.</p>
<p>Bills of materials take longer. A bill of materials is the parts list for one product. Two people might check 20 in an hour, so do 20 first and the other 30 over the next week. {CASE} sampled 50 and found 43 correct, or 86%.</p>

<h3>6. Up to date: has it changed since anyone looked?</h3>
<p>Sort by the "last changed" date and count records nobody has touched in two years. An old date is a warning and does not prove an error. Next, check 30 of the records you use most, such as prices, against the supplier's latest sheet. If the system keeps no change date, write that down as a finding.</p>

<h2>Read a sample honestly</h2>
<p>43 correct out of 50 does not mean that exactly 86% of all bills of materials are correct. A different 50 would give a different number. The likely range for the full list is <b>about {BOM}</b>. This is an approximate 95% range: if you repeated the sampling many times, about 95 in 100 of the ranges would contain the true figure. We used the Wilson method, which the US standards institute NIST describes for this kind of percentage{cite('nist_prop')}.</p>
{F_RANGE}
<p>So 50 records tell you which kind of problem you have. {CASE} can say that its bills of materials need work, because even the favourable end of the range leaves about 7 wrong in every 100. It cannot claim that they are "86% accurate" in a plan, or call a later result of 88% an improvement.</p>
<p>The table below gives the range for common results. Use it the other way around from the example: count mistakes, not correct records.</p>
{T_LOOK}
<p>Finding no mistakes is good news with a limit. After a clean sample of 50, up to about 7% of the list could still be wrong. To support a claim that at least 98% of records are right, you would need a clean random sample of about {N98}. That is why a person should check the output in a first project, however good the sample looks.</p>

<h2>Try it on your own list</h2>
{TOOL}
<p>The checker covers tests 1 and 2 and part of test 3. It cannot tell you whether a value is true or up to date. Two records can pass every format check and both be wrong. Tests 4, 5 and 6 still need a person.</p>

<h2>Good enough depends on the use</h2>
<p>The same list can be ready for one job and useless for another. The federal guidance makes this point too: relevant data for one task may be irrelevant for the next{cite('tbs_dq')}. Order entry needs clean codes today and almost no history. A forecast needs years of history and can live with some untidy addresses.</p>
{T_GOOD}
<p>For order entry, the key list is the <b>cross-reference</b>: a table that says "this customer's part number 77-A is our item LP-1001". Without it, the AI reads the purchase order perfectly and still picks the wrong fixture.</p>
<p>For a forecast, be careful with rules about a minimum number of data points. A leading forecasting textbook says such rules have no sound basis, because the need depends on how uneven the numbers are and how complex the method is{cite('fpp3_short')}. Two years of monthly figures lets you see each season only twice. Treat that as the least you would try, and test the forecast on months it has not seen. Our article on <a href="what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales.html">what a better forecast is worth</a> shows how to value the result.</p>

<h2>Documents are data too</h2>
<p>Many first AI projects read documents and use few tables. Emailed orders, install guides, quotes and contracts need their own quick check. Open 50 random files and ask four questions:</p>
<ul>
<li><b>Can the text be selected?</b> If not, the file is a picture of a page. It needs text recognition first, which adds errors.</li>
<li><b>Is it the current version?</b> Old guides must leave the folder that the AI reads. See our guide to <a href="iso-9001-document-and-revision-control.html">document and revision control</a>.</li>
<li><b>Can you tell what it is?</b> Look for a customer, a date and a type in the file name or folder.</li>
<li><b>Are you allowed to use it?</b> Check for customer confidentiality terms and personal details.</li>
</ul>
<p>{CASE} has 4,300 quote files over three years. Won or lost is recorded for 71%, about {Q_OUT:,}. The other {Q_MISS:,} show what was offered and leave out whether the customer accepted. A tool trained or prompted with all 4,300 would copy losing quotes as readily as winning ones. That is one reason quote drafting is second in line. The sales manager can start recording outcomes today at almost no cost.</p>

<h2>Clean only what the first use needs</h2>
<p>Do the use case first, then the cleaning. {plink(5)} and {plink(6)} show how to choose one. The grid below shows why the order matters.</p>
{F_NEEDS}
<p>Suppose a duplicate takes {MIN_D} minutes to judge and merge, and a missing lead time takes {MIN_L} minutes to find. These are planning allowances for this example, so time ten of your own. Fixing every known gap at {CASE} would take about {H_ALL:.0f} hours: {H_CUST:.0f} for customers, {H_ITEM:.0f} for items and {H_LEAD:.0f} for lead times. Order entry needs none of the lead times. That leaves about {H_CUST + H_ITEM:.0f} hours, and less if the team starts with codes used in the past year.</p>
<p>The clean-up plan fits in six steps:</p>
<ol>
<li><b>Narrow the list.</b> Keep customers and items with an order in the last 12 months. Mark the rest inactive. Do not delete them.</li>
<li><b>Take a backup</b> before anyone merges anything.</li>
<li><b>Merge duplicates in the system of record.</b> The owner decides which record survives. Agree what happens to its open orders and history.</li>
<li><b>Build the cross-reference</b> from customer part numbers to your own codes, starting with the customers who order most.</li>
<li><b>Stop new errors at the source.</b> Make key fields required, limit who can create a record, and search before adding.</li>
<li><b>Retest.</b> Draw a fresh random sample. Repeat a small check each month so the list does not drift back.</li>
</ol>
<p>The same habit keeps stock records honest, as our article on <a href="phantom-stock-inventory-accuracy-and-cycle-counting.html">phantom stock and cycle counting</a> explains. If the plan is an AI agent that acts by itself, the bar is higher. Our <a href="agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption.html">paper on agent readiness</a> sets out those conditions.</p>

<h2>Privacy basics before you share any data</h2>
<p>Some simple sorting removes much of the uncertainty about privacy.</p>
<p><b>Mark the rows that hold personal information.</b> Under the federal private-sector law, PIPEDA, that means information about an identifiable person, whether fact or opinion{cite('opc_brief')}. British Columbia, Alberta and Quebec have their own private-sector laws, but PIPEDA can still apply when personal information crosses a provincial or national border{cite('opc_brief')}. Many AI tools process data outside the province, so ask each vendor where yours goes. A federal bill to replace PIPEDA's privacy rules, Bill C-36, was still before the House of Commons in December 2026{cite('c36')}. In B.C., the business contact details of a person at work are generally outside the definition{cite('bc_pipa')}. A homeowner's address in a warranty email is a different matter.</p>
<p>Then apply three rules:</p>
<ul>
<li><b>Use less.</b> Canada's privacy regulators advise using anonymized or de-identified data where personal details are not needed{cite('opc_genai4')}. Remove names from test files. Keep payroll out completely.</li>
<li><b>Delete what has no purpose.</b> B.C.'s privacy regulator tells businesses to keep personal information only as long as is reasonable for a business or legal purpose. If you used it to make a decision that directly affects the person, keep it for at least a year{cite('bc_pipa')}. An old inbox is a poor place to point an AI tool.</li>
<li><b>Protect the export.</b> A spreadsheet of customers on a laptop is a new copy to secure. B.C. law also calls for reasonable security arrangements{cite('bc_pipa')}. Delete test exports when the test ends.</li>
</ul>
<p>For staff rules on which tools may receive which data, see <a href="ai-governance-for-small-businesses.html">AI governance for a small business</a>. {plink(7)} runs a fuller risk check on the use case you choose.</p>

<h2>Common questions</h2>
<h3>Do we need a data warehouse before we use AI?</h3>
<p>Usually not for a first project. A data warehouse is a separate database that combines data from several systems for reporting. Order entry, document search and invoice capture can work from the systems you have. Consider one when the same question keeps needing data from three or more systems.</p>
<h3>Can AI clean our data for us?</h3>
<p>It can suggest likely duplicates, sort descriptions and pull fields out of text. It cannot know which of two prices is right. Let it make a list of suggestions, and have the owner approve each merge or change.</p>
<h3>How much does data quality have to improve before we start?</h3>
<p>Enough to pass the row for your use in Table 4, on the records that use will touch. If a list fails, clean one slice, such as your 20 busiest customers, and pilot with that slice.</p>
<h3>Who should do the checking?</h3>
<p>The people who use the records, led by the owner named in the inventory. Your IT provider can produce the exports. For a wider look at systems and processes as well as data, our free <a href="../digital-assessment.html">Digital Assessment</a> is a place to start.</p>

<h2>Key takeaways</h2>
<ul>
<li>A small company's data strategy for AI is an inventory, six tests and a short clean-up plan.</li>
<li>Give every object one system of record and one named owner.</li>
<li>Sample at random and quote a range. 43 correct of 50 means roughly {BOM}, and 50 clean records do not prove a clean list.</li>
<li>Good enough depends on the use. Order entry needs clean codes and a cross-reference. A forecast needs years of history.</li>
<li>Clean only what the first use needs, then stop new errors where they start.</li>
</ul>
<p><b>Next:</b> {plink(5, 'Part 5, How to Run an AI Use-Case Workshop')}, turns your team's daily problems into a short list of candidates.</p>
"""

SAMPLE = '''Item code,Description,Unit,Lead time (days),Unit cost,Last updated,Supplier
LP-1001,"Linear pendant, 4 ft, white",EA,28,142.50,2026-03-14,Supplier A
LP-1002,"Linear pendant, 4 ft, black",EA,,142.50,2026-03-14,Supplier A
lp1001,Linear pendant 4 ft white,each,28,$139.00,14/03/2024,supplier a
WS-2040,"Wall sconce, up and down",EA,21,88.00,2025-11-02,Supplier B
WS-2041,"Wall sconce, down only",EA,TBD,81.25,2025-11-02,Supplier B
WS-2041,"Wall sconce, down only",EA,TBD,81.25,2025-11-02,Supplier B

DR-3105,"Driver, 40 W, dimmable
(replaces DR-3100)",EA,45,36.10,2026-08-21,Supplier C
DR-3110,"Driver, 60 W, 0 to 10 V",EA,6 weeks,41.75,2026-08-21,Supplier C
TR-4001,"Track head, 90 CRI",EA,0,57.00,Mar 3 2023,Supplier B
TR-4002,"Track head, ""warm dim""",EA,35,63.40,2026-01-30,SUPPLIER B
CX 5007,Custom canopy plate,Ea,,,2022-06-08,
CX-5008,Custom canopy ring,EA,14,22.80,2026-05-19,Supplier A
'''

SCRIPT = "var SAMPLE=" + json.dumps(SAMPLE) + ";\n" + r"""
var $=function(i){return document.getElementById('air4-'+i)}; if(!$('tool')) return;
var ta=$('csv'), keySel=$('key'), out=$('out'), msg=$('msg'), loose=$('loose'), fileIn=$('file');
var MAXROWS=50000, MAXCH=8*1024*1024, parsed=null, stale=true;
var MONTH=/^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*$/i;
function el(t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;return e}
function nf(n){return n.toLocaleString('en-CA')}
function pct(a,b){if(!b)return '0%';var p=100*a/b;return p>0&&p<1?'under 1%':(p>99&&p<100?'over 99%':Math.round(p)+'%')}
function pl(n,s,p){return nf(n)+' '+(n===1?s:(p||s+'s'))}
function clip(s,n){s=String(s).replace(/\s+/g,' ').trim();n=n||40;return s.length>n?s.slice(0,n-1)+'\u2026':s}

/* CSV reader: quoted fields may hold separators, line breaks and doubled quotes. Remembers the line each record starts on. */
function parse(t,sep,max){
 var recs=[],row=[],buf='',q=false,wasQ=false,line=1,start=1,qLine=0,i=0,n=t.length,c;
 function field(){row.push(wasQ?buf:buf.trim());buf='';wasQ=false}
 function rec(){field();recs.push({line:start,f:row});row=[]}
 for(;i<n;i++){c=t[i];
  if(q){if(c==='"'){if(t[i+1]==='"'){buf+='"';i++}else q=false}else{if(c==='\n')line++;buf+=c}continue}
  if(c==='"'&&!wasQ&&!buf.trim()){q=true;wasQ=true;buf='';qLine=line}
  else if(c===sep)field();
  else if(c==='\n'){rec();line++;start=line;if(max&&recs.length>=max)return {recs:recs,open:0}}
  else buf+=c}
 if(buf!==''||row.length||wasQ)rec();
 return {recs:recs,open:q?qLine:0}}
function filled(r){return r.f.some(function(v){return v.trim()!==''})}
function sepOf(t){var head=t.slice(0,20000),best=',',score=0;
 [',','\t',';','|'].forEach(function(s){var w=parse(head,s,12).recs.filter(filled).map(function(r){return r.f.length});if(!w.length)return;
  var same=w.filter(function(x){return x===w[0]}).length/w.length,v=w[0]>1?same*10+Math.min(w[0],50)/50:0;if(v>score){score=v;best=s}});
 return best}
function read(text){
 var t=text.replace(/^\uFEFF/,'').replace(/\r\n?/g,'\n'),m=/^sep=(.)\n/i.exec(t),shift=0;if(m){t=t.slice(m[0].length);shift=1}
 var sep=m?m[1]:sepOf(t),p=parse(t,sep),recs=p.recs.filter(filled);
 if(!recs.length)return {err:'There is nothing to check yet. Paste a list or choose a file.'};
 var h=recs.shift(),width=h.f.length,used={},names;
 recs.forEach(function(r){width=Math.max(width,r.f.length)});
 if(width>300)return {err:'This list has more than 300 columns. Export only the columns you need.'};
 names=[];for(var j=0;j<width;j++){var s=clip(h.f[j]||'',60)||'Column '+(j+1),b=s,k=2;while(used['$'+s])s=b+' ('+(k++)+')';used['$'+s]=1;names.push(s)}
 if(!recs.length)return {err:'Only one line was found. The first line should hold column names, with the data below it.',names:names};
 if(recs.length>MAXROWS)return {err:'This list has '+nf(recs.length)+' rows. The limit is '+nf(MAXROWS)+'. Check it in parts.'};
 var odd=recs.filter(function(r){return r.f.length!==h.f.length});
 return {names:names,rows:recs.map(function(r){var f=r.f.slice();while(f.length<width)f.push('');return f}),lines:recs.map(function(r){return r.line+shift}),
  hw:h.f.length,odd:odd.map(function(r){return r.line+shift}),open:p.open?p.open+shift:0,sep:sep}}

/* How a value is written */
var PH=/^(tbd|tbc|tba|n\/?a|n\.a\.|none|null|nil|unknown|\?+|-+|\u2013|\u2014|x{2,}|#n\/a|#ref!|#value!|1900-01-01|1\/1\/1900|01\/01\/1900)$/i;
var UNIT=/^-?\d+(\.\d+)?\s*(days?|d|weeks?|wks?|months?|mos?|years?|yrs?|hours?|hrs?|ea|each|pcs?|kg|g|lbs?|oz|mm|cm|m|ft|in|w|v)\.?$/i;
function kind(v){
 if(/^\d{4}-\d{1,2}-\d{1,2}([ T]\d.*)?$/.test(v))return 'date like 2026-12-31';
 if(/^\d{4}\/\d{1,2}\/\d{1,2}([ T]\d.*)?$/.test(v))return 'date like 2026/12/31';
 if(/^\d{1,2}\/\d{1,2}\/(\d{2}|\d{4})( .*)?$/.test(v))return 'date with slashes, day and month unclear';
 if(/^\d{1,2}-\d{1,2}-(\d{2}|\d{4})$/.test(v))return 'date with dashes, day and month unclear';
 var m=/^(?:\d{1,2}[- ]([A-Za-z]{3,9})\.?[- ,]+\d{2,4}|([A-Za-z]{3,9})\.? \d{1,2},? \d{4})$/.exec(v);
 if(m&&MONTH.test(m[1]||m[2]))return 'date with the month in letters';
 if(/^0\d+$/.test(v))return 'number with a leading zero';
 if(/^[-+]?(\d+(\.\d*)?|\.\d+)$/.test(v))return 'plain number';
 if(/^[-+]?\d+(\.\d+)?e[-+]?\d+$/i.test(v))return 'scientific notation, often a damaged code';
 if(/^[-(]?\s*(CA|US|C)?\$\s*-?[\d,. ]+\)?$/i.test(v)||/^-?[\d,. ]+\s*\$$/.test(v))return 'number with a dollar sign';
 if(/^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(v))return 'number with comma separators';
 if(/^-?\d+,\d{1,2}$/.test(v))return 'number with a decimal comma';
 if(/^-?\d+(\.\d+)?\s*%$/.test(v))return 'percentage';
 if(UNIT.test(v))return 'number with a unit';
 if(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))return 'email address';
 if(/\d/.test(v)&&v.length<=24&&(v.match(/\s/g)||[]).length<=1)return 'code like '+v.replace(/[A-Z]+/g,'A').replace(/[a-z]+/g,'a').replace(/\d+/g,'9');
 return 'text'}
function norm(v){return v.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,'')||v.trim().toLowerCase()}

function column(rows,j){
 var r={blank:0,ph:0,phv:new Map(),zero:0,space:0,kinds:new Map(),vals:new Map(),n:0,issues:[]};
 rows.forEach(function(f){var raw=f[j],v=raw.trim();if(!v){r.blank++;return}if(PH.test(v)){r.ph++;r.phv.set(v,1);return}
  r.n++;if(raw!==v||/ {2,}/.test(v))r.space++;if(/^0+(\.0+)?$/.test(v))r.zero++;
  var k=kind(v),e=r.kinds.get(k);if(e)e.n++;else r.kinds.set(k,{k:k,n:1,ex:v});
  r.vals.set(v,(r.vals.get(v)||0)+1)});
 var ks=Array.from(r.kinds.values()).sort(function(a,b){return b.n-a.n}),text=(r.kinds.get('text')||{n:0}).n;
 r.free=r.n>0&&(text/r.n>=0.4||(ks[0]&&ks[0].k.indexOf('code like')===0&&ks[0].n/r.n<0.5&&ks.length>5));
 r.ks=ks;
 if(!r.free&&ks.length>1){r.mixed=r.n-ks[0].n;r.issues.push('mixed')}
 var g=new Map();r.vals.forEach(function(c,v){var k=norm(v),a=g.get(k);if(a)a.push(v);else g.set(k,[v])});
 r.variants=[];g.forEach(function(a){if(a.length>1&&new Set(a.map(function(v){return v.replace(/\s+/g,' ')})).size>1)r.variants.push(a)});
 if(r.free&&r.variants.length)r.issues.push('variants');
 return r}

function dupKeys(rows,lines,j,soft){var g=new Map(),blank=0;
 rows.forEach(function(f,i){var v=f[j].trim();if(!v||PH.test(v)){blank++;return}var k=soft?norm(v):v,a=g.get(k);if(a)a.push(i);else g.set(k,[i])});
 var groups=[],extra=0;g.forEach(function(a){if(a.length>1){groups.push(a);extra+=a.length-1}});
 groups.sort(function(a,b){return b.length-a.length});return {groups:groups,extra:extra,blank:blank}}
function dupRows(rows){var s=new Map(),extra=0,ex=[];rows.forEach(function(f,i){var k=JSON.stringify(f.map(function(v){return v.trim()}));if(s.has(k)){extra++;if(ex.length<5)ex.push([s.get(k),i])}else s.set(k,i)});return {extra:extra,ex:ex}}

function kpi(l,v,s,bad){var d=el('div','kpi'+(bad?' bad':' good'));d.appendChild(el('span','kl',l));d.appendChild(el('span','kv',v));d.appendChild(el('span','ks',s));return d}
function render(){
 out.textContent='';if(!stale)out.style.opacity='';if(!parsed)return;
 if(parsed.err){var e=el('p','air4-warn',parsed.err);out.appendChild(e);return}
 var R=parsed.rows,L=parsed.lines,N=R.length,W=parsed.names.length,j=Math.max(0,+keySel.value||0),cols=parsed.cols,blank=0;
 cols.forEach(function(c){blank+=c.blank});
 var dr=parsed.dr,dk=dupKeys(R,L,j,loose.checked),mixed=cols.filter(function(c){return c.issues.length}).length;
 var k=el('div','air4-kpis');
 k.appendChild(kpi('Rows checked',nf(N),pl(W,'column')));
 var hold=0;cols.forEach(function(c){hold+=c.ph});
 k.appendChild(kpi('Blank cells',pct(blank,N*W),nf(blank)+' of '+nf(N*W)+(hold?', plus '+pl(hold,'placeholder'):''),blank+hold>0));
 k.appendChild(kpi('Repeats in the unique column',nf(dk.extra),pct(dk.extra,N)+' of rows',dk.extra>0));
 k.appendChild(kpi('Exact copies of a row',nf(dr.extra),pct(dr.extra,N)+' of rows',dr.extra>0));
 k.appendChild(kpi('Columns with mixed styles',nf(mixed),'of '+nf(W),mixed>0));
 out.appendChild(k);
 var warn=[];
 if(parsed.open)warn.push('A quotation mark opened on line '+parsed.open+' is never closed. Everything after it was read as one value, so fix that line first.');
 if(parsed.odd.length)warn.push(pl(parsed.odd.length,'row')+(parsed.odd.length===1?' does':' do')+' not have the same number of values as the first line ('+parsed.hw+'). See line '+parsed.odd.slice(0,5).join(', ')+(parsed.odd.length>5?' and others':'')+'. Check for commas that are not inside quotation marks.');
 if(W===1)warn.push('Only one column was found. Empty lines are skipped, so blanks in a single column are not counted.');
 warn.forEach(function(w){out.appendChild(el('p','air4-warn',w))});

 out.appendChild(el('p','air4-h','Column by column'));
 var t=el('table','air4-tbl'),th=el('thead'),tr=el('tr');['Column','Blank','What was found'].forEach(function(h){var x=el('th',null,h);x.scope='col';tr.appendChild(x)});th.appendChild(tr);t.appendChild(th);
 var tb=el('tbody');
 cols.slice(0,60).forEach(function(c,i){var r=el('tr'),h=el('th',null,parsed.names[i]),b=el('td','air4-b'),d=el('td');h.scope='row';r.appendChild(h);
  b.appendChild(el('span','air4-bl','Blank: '));b.appendChild(el('b',null,pct(c.blank,N)));b.appendChild(el('span','air4-n',nf(c.blank)+' of '+nf(N)+(c.ph?', plus '+pct(c.ph,N)+' placeholders':'')));var bar=el('span','air4-bar'),fi=el('span');fi.style.width=(100*(c.blank+c.ph)/N)+'%';bar.appendChild(fi);b.appendChild(bar);r.appendChild(b);
  var any=false;function add(tag,s,cls){any=true;var p=el('p');p.appendChild(el('span','air4-tag '+cls,tag));p.appendChild(document.createTextNode(' '+s));d.appendChild(p)}
  if(!c.n&&!c.ph)add('Empty','No values in this column.','bad');
  if(c.mixed)add('Mixed',pl(c.ks.length,'format')+': '+c.ks.slice(0,5).map(function(x){return nf(x.n)+' \u00d7 '+x.k+' ('+clip(x.ex,24)+')'}).join('; ')+(c.ks.length>5?'; and more':'')+'.','bad');
  if(c.ph)add('Placeholder',pl(c.ph,'value')+' such as '+Array.from(c.phv.keys()).slice(0,3).join(', ')+'. Count these as blank.','mid');
  if(c.free&&c.variants.length)add('Spelling',pl(c.variants.length,'value')+' written more than one way: '+c.variants.slice(0,3).map(function(a){return a.slice(0,3).map(function(v){return clip(v,34)}).join(' / ')}).join('; ')+'.','mid');
  if(c.zero)add('Zero',pl(c.zero,'zero')+'. Check whether each one is real or means "not known".','mid');
  if(c.space)add('Spaces',pl(c.space,'value')+' with extra spaces.','mid');
  if(c.free&&c.vals.size>1&&c.vals.size<=8&&c.n>c.vals.size)add('Values',Array.from(c.vals.entries()).sort(function(a,b){return b[1]-a[1]}).map(function(v){return clip(v[0],24)+' ('+nf(v[1])+')'}).join(', ')+'.','ok');
  if(!any)add('OK',c.free?'Free text. No format problem found.':'All values look like: '+c.ks[0].k+'.','ok');
  r.appendChild(d);tb.appendChild(r)});
 t.appendChild(tb);out.appendChild(t);
 if(W>60)out.appendChild(el('p','air4-help','The first 60 of '+W+' columns are shown.'));

 out.appendChild(el('p','air4-h','Repeats in "'+parsed.names[j]+'"'));
 if(!dk.groups.length)out.appendChild(el('p',null,'No value appears twice in this column.'));
 else{var ul=el('ul');dk.groups.slice(0,10).forEach(function(a){ul.appendChild(el('li',null,Array.from(new Set(a.map(function(i){return clip(R[i][j],40)}))).slice(0,4).join(' / ')+': '+a.length+' rows, on lines '+a.slice(0,8).map(function(i){return L[i]}).join(', ')+(a.length>8?' and more':'')))});out.appendChild(ul);
  if(dk.groups.length>10)out.appendChild(el('p','air4-help','The first 10 of '+nf(dk.groups.length)+' groups are shown.'));
  out.appendChild(el('p','air4-help','A match is a suspect, not proof. Have the owner of the list look at each group before merging.'))}
 if(dk.blank)out.appendChild(el('p',null,pl(dk.blank,'row')+(dk.blank===1?' has':' have')+' no value in this column, so '+(dk.blank===1?'it was':'they were')+' left out of the match.'));
}
function guess(names){var i=names.findIndex(function(n){return /(^|[^a-z])(id|code|sku|item|part|number|no|key)([^a-z]|$)/i.test(n)});return i<0?0:i}
function check(say){
 var v=ta.value;if(v.length>MAXCH){parsed={err:'This list is larger than 8 MB. Check it in parts.'}}else parsed=read(v);
 var old=keySel.options.length?keySel.options[keySel.selectedIndex].textContent:'';keySel.textContent='';
 if(!parsed.err){parsed.cols=parsed.names.map(function(_,j){return column(parsed.rows,j)});parsed.dr=dupRows(parsed.rows);
  parsed.names.forEach(function(n,i){var o=el('option',null,n);o.value=i;keySel.appendChild(o)});
  var at=parsed.names.indexOf(old);keySel.value=String(at<0?guess(parsed.names):at)}
 stale=false;render();msg.textContent=say?(parsed.err?'Not checked.':'Checked '+pl(parsed.rows.length,'row')+'.'):''}
function mode(s){$('sample').classList.toggle('on',s);$('sample').setAttribute('aria-pressed',s)}
function reset(){keySel.textContent=''}
$('go').addEventListener('click',function(){check(true)});
$('sample').addEventListener('click',function(){ta.value=SAMPLE;fileIn.value='';mode(true);reset();check(true)});
$('clear').addEventListener('click',function(){ta.value='';fileIn.value='';parsed=null;stale=true;mode(false);reset();out.textContent='';out.style.opacity='';msg.textContent='Cleared.';ta.focus()});
ta.addEventListener('input',function(){mode(false);if(!stale||msg.textContent){stale=true;out.style.opacity=parsed?'.45':'';msg.textContent=parsed?'The list has changed. The results below are for the previous list. Press Check the data.':'Press Check the data.'}});
/* Browsers insert very long pasted text slowly, so large pastes go in directly. */
ta.addEventListener('paste',function(e){var d=e.clipboardData&&e.clipboardData.getData('text/plain');if(!d||d.length<50000)return;e.preventDefault();
 ta.setRangeText(d,ta.selectionStart,ta.selectionEnd,'end');ta.dispatchEvent(new Event('input',{bubbles:true}))});
keySel.addEventListener('change',render);loose.addEventListener('change',render);
fileIn.addEventListener('change',function(){var fl=fileIn.files[0];if(!fl)return;
 function fail(s){parsed={err:s};ta.value='';mode(false);reset();render();msg.textContent='Not checked.'}
 if(fl.size>MAXCH)return fail('This file is larger than 8 MB. Check it in parts.');
 var rd=new FileReader();rd.onerror=function(){fail('The file could not be read.')};
 rd.onload=function(){var b=new Uint8Array(rd.result),s;
  if(b[0]===0x50&&b[1]===0x4B||b[0]===0xD0&&b[1]===0xCF)return fail('This looks like an Excel workbook. Open it, choose Save As, pick CSV, and load that file.');
  if(b[0]===0xFF&&b[1]===0xFE)s=new TextDecoder('utf-16le').decode(b);
  else try{s=new TextDecoder('utf-8',{fatal:true}).decode(b)}catch(e){s=new TextDecoder('windows-1252').decode(b)}
  ta.value=s;mode(false);reset();check(true)};
 rd.readAsArrayBuffer(fl)});
ta.value=SAMPLE;mode(true);check(false);
"""

CSS = """
.air .air4 textarea{width:100%;box-sizing:border-box;font:13px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;font-weight:400;padding:10px;border:1px solid #8a94a6;border-radius:8px;background:#fff;color:var(--ec-ink);resize:vertical;white-space:pre;overflow:auto}
.air .air4 .air4-ctl{display:grid;grid-template-columns:1fr 1fr;gap:0 22px}
.air .air4 .air4-ctl .ail-f,.air .air4 .air4-ctl select,.air .air4 .air4-ctl input{min-width:0;max-width:100%;box-sizing:border-box}
.air .air4 input[type=file]{font:inherit;font-weight:400;font-size:14px;padding:6px 0}
.air .air4 .air4-help{font-size:13.5px;color:var(--ec-mute);margin:0 0 12px}
.air .air4 .air4-chk{display:flex;gap:8px;align-items:flex-start;font-size:14.5px;margin:0 0 6px;cursor:pointer}
.air .air4 .air4-chk input{accent-color:var(--ec-teal);margin-top:5px;flex:none}
.air .air4 :is(button,textarea,select,input):focus-visible{outline:3px solid var(--ec-navy);outline-offset:2px}
.air .air4 #air4-out{margin-top:18px;font-size:14.5px;overflow-wrap:anywhere}
.air .air4 .air4-kpis{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;overflow-wrap:normal}
.air .air4 .air4-kpis .kpi{display:flex;flex-direction:column;justify-content:space-between;padding:10px 12px}
.air .air4 .air4-warn{background:#fff6ec;border:1px solid #f3d4a8;border-radius:8px;padding:9px 12px;margin:12px 0 0;color:#7a4700}
.air .air4 .air4-h{font-weight:700;font-size:16px;color:var(--ec-navy);margin:20px 0 8px}
.air .air4 table.air4-tbl{display:table;width:100%;border-collapse:collapse;background:#fff;font-size:14px;margin:0;table-layout:fixed}
.air .air4 .air4-tbl thead th{background:var(--ec-navy);color:#fff;text-align:left;padding:7px 10px;font-weight:600}
.air .air4 .air4-tbl thead th:nth-child(1){width:24%}.air .air4 .air4-tbl thead th:nth-child(2){width:17%}
.air .air4 .air4-tbl tbody th,.air .air4 .air4-tbl td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--ec-line);background:#fff;color:var(--ec-ink)}
.air .air4 .air4-tbl td p{margin:0 0 4px;line-height:1.45}.air .air4 .air4-tbl td p:last-child{margin:0}
.air .air4 .air4-n{color:var(--ec-mute);font-size:12.5px;margin-left:7px}.air .air4 .air4-bl{display:none}
.air .air4 .air4-bar{display:block;height:7px;border-radius:4px;background:#e8edf3;overflow:hidden;margin-top:5px}
.air .air4 .air4-bar span{display:block;height:100%;background:var(--ec-red)}
.air .air4 .air4-tag{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:1px 8px}
.air .air4 .air4-tag.bad{background:#fbe2dc;color:#96361f}.air .air4 .air4-tag.mid{background:#fdf0d8;color:#7a4700}.air .air4 .air4-tag.ok{background:#d9f0ed;color:#0a5f59}
.air .air4 #air4-out ul{margin:0 0 8px;padding-left:20px}
@media (max-width:980px){.air .air4 .air4-kpis{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:600px){.air .air4{padding:16px 14px}.air .air4 .air4-ctl{grid-template-columns:1fr}.air .air4 .air4-kpis{grid-template-columns:1fr 1fr}
 .air .air4 .air4-tbl,.air .air4 .air4-tbl tbody,.air .air4 .air4-tbl tr,.air .air4 .air4-tbl tbody th,.air .air4 .air4-tbl td{display:block;width:auto}
 .air .air4 .air4-tbl thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
 .air .air4 .air4-tbl tr{border-bottom:1px solid var(--ec-line);padding:6px 0}.air .air4 .air4-tbl tbody th,.air .air4 .air4-tbl td{border:0;padding:4px 10px}
 .air .air4 .air4-bl{display:inline}}
"""
