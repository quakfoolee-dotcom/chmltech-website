"""Schematics for agentic_rag.py (Agentic RAG in Business). Values match the lessons."""
from _schem import *

FIGS = {}


def add(n, after, key, f, k, t, c):
    FIGS[n] = (after, figure("b%02d-%s" % (n, key), f, k, t, c))


# 1 one question, four jobs
f = Fig(292, "One customer question splits into four jobs. Order system: which machine. Parts chart: which gasket. Stock system: how many. Warranty terms: is it covered. The four results form one answer.")
f.person(40, 116).b(74, 96, 150, 74, "It leaks. Which part,|in stock, and under|warranty?", "n", 12.5)
for i, (s, u, k) in enumerate([("Order system, live", "Which machine?", "s"), ("Parts chart, file", "Which gasket?", "h"), ("Stock system, live", "Do we have one?", "s"), ("Warranty terms, file", "Is it covered?", "h")]):
    y = 8 + i * 70
    f.b(290, y, 168, 52, s, k, 13, sub=u)
    f.a([(224, 133), (257, 133), (257, y + 26), (290, y + 26)])
    f.a([(458, y + 26), (491, y + 26), (491, 133), (524, 133)])
f.b(524, 92, 182, 82, "One answer", "g", 14, sub="with a source for each|part, and what is missing")
f.t(290, 288, "Blue: live system", 12, BLUE, b=True).t(420, 288, "Amber: document", 12, "#a86f12", b=True)
add(1, "One search cannot do that.</p>", "four-jobs", f, "One question", "One question, four jobs", "Two answers come from live systems and two from documents. The order comes first: it names the machine and the purchase date.")

# 2 two halves
f = Fig(262, "Basic RAG in two halves. Before the question: collect, split into chunks, index. When somebody asks: search the index, hand over the best chunks, write the answer.")
f.rect(0, 0, 720, 112, "#f6f8fb", rx=10).rect(0, 146, 720, 112, "#f6f8fb", rx=10)
f.t(14, 22, "BEFORE ANYONE ASKS", 12, MUTE, b=True).t(14, 168, "WHEN SOMEBODY ASKS", 12, MUTE, b=True)
f.b(14, 38, 150, 56, "Collect", "h", sub="and clean the text").b(208, 38, 150, 56, "Split", "h", sub="into chunks").b(402, 38, 178, 56, "Index", "d", sub="by meaning and by words")
f.a([(164, 66), (208, 66)]).a([(358, 66), (402, 66)])
f.b(14, 184, 150, 56, "Question", "n").b(208, 184, 150, 56, "Search", "s", sub="best chunks").b(402, 184, 150, 56, "Hand over", "s", sub="to the AI model").b(596, 184, 110, 56, "Answer", "g", sub="with sources")
f.a([(164, 212), (208, 212)]).a([(358, 212), (402, 212)]).a([(552, 212), (596, 212)])
f.a([(491, 94), (491, 128), (283, 128), (283, 184)], BLUE)
f.t(300, 122, "the search reads the index", 12, BLUE)
add(2, "<p>You cannot judge the advanced version until you understand the simple one. Basic RAG has two halves.</p>", "two-halves", f, "Basic RAG", "Two halves that meet in the index", "Most failures start in the documents or the search, not in the AI model.")

# 2b one question through the five steps (replaces the old click-through flow)
f = Fig(500, "One question through five steps: which gasket fits the CM-220? Documents, chunks, search, hand over, answer. For each step the figure shows what goes right, how the answer gets lost, and what the customer then hears.")
CW, CG = 124, 25
cx = lambda i: i * (CW + CG)
f.t(cx(0), 14, "Before anyone asks", 12.5, MUTE, b=True).raw(f'<path d="M0 24H{cx(1) + CW}" stroke="{GREY}" stroke-width="2"/>')
f.b(cx(2), 0, cx(4) + CW - cx(2), 32, "Question: which gasket fits the CM-220, glass jug?", "d", 13.5, bold=True)
f.a([(cx(2) + 62, 32), (cx(2) + 62, 58)])
for i, s in enumerate(["Documents", "Chunks", "Search", "Hand over", "Answer"]):
    f.rect(cx(i), 58, CW, 150, "#fff", BLUE if i < 4 else GREEN, 10, 1.8)
    f.raw(f'<circle cx="{cx(i) + 20}" cy="78" r="11" fill="{BLUE if i < 4 else GREEN}"/>').t(cx(i) + 20, 82.5, str(i + 1), 12.5, "#fff", "middle", True).t(cx(i) + 38, 83, s, 13.5, INK, b=True)
    if i < 4: f.a([(cx(i) + CW, 144), (cx(i + 1), 144)])
# drawings
f.doc(12, 106, 44, 58, GREY, 3, "#f1f3f6").ok(34, 176, False, .8).doc(68, 106, 44, 58, GREEN, 3, "#f3faf6").ok(90, 176, True, .8)
f.t(34, 200, "2019", 11.5, MUTE, "middle").t(90, 200, "2024", 11.5, GREEN, "middle", True)
def rows(x, y, w, hot=None, head=True):
    if head: f.rect(x, y, w, 15, NAVY, rx=2).t(x + 5, y + 11.5, "Model", 10, "#fff", b=True).t(x + w - 38, y + 11.5, "Gasket", 10, "#fff", b=True)
    for j, (a, b) in enumerate([("CM-200", "GK-38"), ("CM-220", "GK-44")]):
        yy = y + 15 + j * 16
        f.rect(x, yy, w, 16, "#d8f0e2" if hot == j else "#fff", LIGHT, 0, 1).t(x + 5, yy + 12, a, 10.5, b=hot == j).t(x + w - 38, yy + 12, b, 10.5, b=hot == j)
x = cx(1)
f.rect(x + 14, 100, 96, 20, "#f1f3f6", GREY, 3, 1.2).raw(f'<path d="M{x + 20} 107h84M{x + 20} 113h60" stroke="{GREY}" stroke-width="1.6"/>')
rows(x + 10, 131, 104)
f.rect(x + 14, 189, 96, 14, "#f1f3f6", GREY, 3, 1.2).raw(f'<path d="M{x + 20} 196h70" stroke="{GREY}" stroke-width="1.6"/><path d="M{x + 5} 125.5H{x + 119}M{x + 5} 183.5H{x + 119}" stroke="{AMBER}" stroke-width="2" stroke-dasharray="5 4"/>')
x = cx(2)
for j in range(5): f.rect(x + 14, 102 + j * 20, 66, 13, "#bfe5cf" if j == 2 else LIGHT, GREEN if j == 2 else "none", 3, 1.4)
f.raw(f'<circle cx="{x + 74}" cy="148" r="22" fill="#fff" fill-opacity=".35" stroke="{NAVY}" stroke-width="3.4"/><path d="M{x + 90} 164L{x + 108} 184" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>')
x = cx(3)
for j in range(3): f.rect(x + 12, 106 + j * 28, 42, 21, "#d8f0e2" if j == 0 else "#fff", GREEN if j == 0 else GREY, 3, 1.4).raw(f'<path d="M{x + 18} {113 + j * 28}h30M{x + 18} {120 + j * 28}h20" stroke="{GREEN if j == 0 else GREY}" stroke-width="1.6"/>')
f.raw(f'<path d="M{x + 57} 108H{x + 61}V181H{x + 57}" fill="none" stroke="{INK}" stroke-width="1.6"/>').a([(x + 61, 144), (x + 76, 144)]).b(x + 76, 122, 40, 44, "AI", "d", 14, bold=True)
f.t(x + 62, 200, "best few only", 11.5, MUTE, "middle")
x = cx(4)
f.t(x + 62, 130, "GK-44", 23, GREEN, "middle", True).t(x + 62, 154, "Source:|2024 parts|chart, page 3", 11.5, MUTE, "middle")
# three rows of text
R3 = [("It works when", GREEN, "#eaf6ef", ["The 2024 parts|chart is in the|library", "The table keeps|its header", "It searches by|meaning and|by exact words", "The right|passage makes|the short list", "It reads the|CM-220 row"]),
      ("It is lost when", RED, "#fbeeea", ["Only the 2019|chart is there, or|nobody wrote it", "A cut separates|header and rows", "The words differ,|or a code is not|matched exactly", "The passage is|found, but left|out of the list", "It reads the|CM-200 row,|or it guesses"]),
      ("Then you hear", "#8a5a0c", "#fff7e6", ["GK-41, the old|part, or a guess", "Half an answer", "\"Not found\",|or a guess", "\"Not found\",|or a guess", "GK-38, with a|real source"])]
y = 222
for s, c, bg, L in R3:
    h = 92 if c != "#8a5a0c" else 74
    f.rect(0, y, 720, h - 6, bg, rx=8).t(12, y + 18, s, 12.5, c, b=True)
    for i, q in enumerate(L): f.t(cx(i) + 12, y + 37, q, 12, INK)
    y += h
f.t(360, 494, "Repair the first step that failed. A better AI model repairs only step 5.", 13, NAVY, "middle", True)
FIGS_AFTER = {2: ("An agent on top of bad documents searches bad documents more often.</p>", figure("b02-path", f, "One search, one answer", "Follow one question through basic RAG", "Read down a column to see one step: what it needs, how the answer gets lost, and what you hear then."))}

# 4 decision path
f = Fig(424, "Decision path, from the top. A decision on law, safety, credit or health: a person decides. People only need to find a known page: better search or a clean page. Fewer than about 500 pages in total: put all in the prompt. One fact in one document: basic RAG. Clear types with one source each: RAG with a router. If every answer is no: agentic RAG.")
qs = [("A decision on law, safety,|credit or health?", "A person decides", "r"), ("People only need to|find a known page?", "Better search, clean page", "g"), ("Fewer than about|500 pages in total?", "All pages in the prompt", "g"), ("One fact in one|document?", "Basic RAG", "g"), ("Clear types, one|source each?", "RAG with a router", "h")]
for i, (q, r, k) in enumerate(qs):
    y = 6 + i * 73
    f.b(20, y, 210, 48, q, "n", 13)
    f.a([(230, y + 24), (330, y + 24)]).t(280, y + 17, "yes", 12, MUTE, "middle")
    f.b(330, y, 210, 48, r, k, 13.5, bold=True)
    f.a([(125, y + 48), (125, y + 73)]).t(134, y + 65, "no", 12, MUTE)
f.b(20, 371, 210, 46, "Agentic RAG", "s", 14, bold=True)
f.t(248, 391, "Several steps, several sources.|Most capable, slowest, hardest to test.", 12.5, MUTE)
f.a([(660, 390), (660, 85)], GREY, sw=2.4).t(648, 103, "simpler,|cheaper", 12, MUTE, "end")
add(4, "Use it where simpler designs fail.</p>", "decision", f, "Choose", "Start at the top and stop at the first yes", "Many projects never need to reach the last box.")

# 5 clean library
f = Fig(230, "From 2,400 files to 1,150. Removed: old versions, duplicates, products no longer sold, and files with the wrong access. Kept files get six labels.")
for i in range(5): f.doc(10 + i * 9, 40 + i * 9, 62, 78, GREY, 3, "#fafbfc")
f.t(60, 188, "2,400 files", 15, INK, "middle", True).t(60, 206, "before", 12, MUTE, "middle")
f.a([(132, 100), (176, 100)])
f.b(176, 28, 196, 148, "", "k")
f.t(274, 50, "Taken out", 13.5, INK, "middle", True)
for i, s in enumerate(["Old versions", "Duplicates", "Products no longer sold", "Files with wrong access"]):
    f.ok(196, 72 + i * 25, False, .8).t(212, 77 + i * 25, s, 12.5)
f.a([(372, 100), (416, 100)])
for i in range(3): f.doc(420 + i * 9, 50 + i * 9, 62, 78, GREEN, 3, "#f7fcf9")
f.t(462, 188, "1,150 files", 15, INK, "middle", True).t(462, 206, "current versions only", 12, MUTE, "middle")
f.b(536, 18, 174, 168, "", "h")
f.t(623, 38, "Label on every file", 13, INK, "middle", True)
for i, s in enumerate(["Title", "Type", "Product or customer", "Effective date", "Status", "Access group"]): f.t(550, 60 + i * 21, "• " + s, 12.5)
add(5, "every old duplicate is a wrong answer waiting to be found.</p>", "library", f, "Clean first", "Half the files, a better library", "The six labels let the agent filter before it searches.")

# 6 chunk cut
f = Fig(262, "Two ways to cut the same page. Bad cut: the table is separated from its header. Good cut: heading, table and header stay together, with one line of context in front.")
f.t(170, 18, "Cut every 200 words", 14, RED, "middle", True).t(540, 18, "Cut at headings", 14, GREEN, "middle", True)
f.rect(20, 30, 300, 222, "#fff", GREY, 6).rect(390, 30, 300, 222, "#fff", GREY, 6)
def page(x, good):
    f.t(x + 14, 76 if good else 54, "Fees for savings accounts", 13, INK, b=True)
    y = 86 if good else 66
    f.rect(x + 14, y, 272, 24, LIGHT, rx=2)
    f.t(x + 22, y + 17, "Transaction", 12, INK, b=True).t(x + 200, y + 17, "Fee", 12, INK, b=True)
    y2 = y + 24 if good else y + 52
    for i, (p, q) in enumerate([("First three each month", "CA$0"), ("After the third", "CA$5"), ("Seniors", "CA$0")]):
        f.t(x + 22, y2 + 17 + i * 23, p, 12).t(x + 200, y2 + 17 + i * 23, q, 12)
page(20, False); page(390, True)
f.raw(f'<path d="M12 104H328" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 5"/>')
f.t(334, 108, "cut", 12, RED, "start", True)
f.t(34, 214, "The lower chunk has three|fees and no meaning.", 12.5, RED)
f.rect(402, 38, 276, 20, "#fff7e6", AMBER, 4, 1.2).t(410, 52, "Fee list 2026, basic savings account", 12, "#8a5a0c", b=True)
f.t(404, 214, "One line of context, and the table|with its header. Findable and clear.", 12.5, GREEN)
add(6, "Never cut a warning away from its step.</li>\n<li>Store the document title and section with every chunk.</li></ul>".replace("\n", " "), "chunks", f, "Same page, two cuts", "A table without its header is only a list of numbers", "The amber line is the added context.")

# 7 funnel
f = Fig(208, "A funnel. 1,150 documents, search returns 50 passages, the reranker keeps the best 8, the model writes the answer. Recall matters in the first step, precision after the second.")
f.raw(f'<path d="M20 16L238 46V126L20 156z" fill="#eef3fb" stroke="{BLUE}" stroke-width="1.6"/><path d="M286 48L464 66V106L286 124z" fill="#fff7e6" stroke="{AMBER}" stroke-width="1.6"/>')
f.t(122, 80, "1,150 documents", 15, INK, "middle", True).t(122, 100, "search wide, fast", 12.5, MUTE, "middle")
f.t(262, 82, "50", 17, BLUE, "middle", True).t(262, 98, "found", 11.5, MUTE, "middle")
f.t(372, 82, "Reranker", 14.5, INK, "middle", True).t(372, 99, "reads each one", 12, MUTE, "middle")
f.t(488, 82, "8", 17, "#a86f12", "middle", True).t(488, 98, "kept", 11.5, MUTE, "middle")
f.a([(508, 86), (546, 86)]).b(546, 58, 160, 56, "Model writes", "g", sub="with sources")
f.rect(20, 172, 266, 30, "#eef3fb", rx=6).rect(300, 172, 406, 30, "#fff7e6", rx=6)
f.t(153, 192, "Recall: did we miss a passage?", 12.5, BLUE, "middle", True).t(503, 192, "Precision: are these the right few?", 12.5, "#8a5a0c", "middle", True)
add(7, "<li>Hand over: the best 8 to the model.</li></ol>", "funnel", f, "Wide, then narrow", "From 1,150 documents to 8 passages", "Each stage has its own question, and its own repair.")

# 8 router
f = Fig(290, "The agent sends each part of a question to one of four tools: product library, policies, stock, orders. Each tool has a line that says what it is not for.")
f.b(10, 112, 150, 66, "Agent", "d", 15, sub="plans and routes")
for i, (s, u, x, k) in enumerate([("Product library", "Manuals, sizes, parts", "not for prices or stock", "h"), ("Policies", "Returns, warranty, delivery", "not for product data", "h"), ("Stock, live", "How many, and where", "not for product advice", "s"), ("Orders, live", "Bought what, when, where now", "not for contacts, payments", "s")]):
    y = 8 + i * 70
    f.a([(160, 145), (196, 145), (196, y + 28), (232, y + 28)])
    f.b(232, y, 226, 56, s, k, 13.5, sub=u)
    f.ok(486, y + 28, False, .8).t(504, y + 33, x, 13, RED)
add(8, "in the same way that two similar folders confuse a new employee.</p>", "router", f, "Four tools", "A short menu with clear labels", "The red column does much of the work: it stops wrong choices.")

# 9 live connection
f = Fig(262, "Safe live connection. The assistant asks a gateway. The gateway allows five fixed read-only lookups, uses the rights of the person who asks, returns only the needed fields and writes a log. Writing to the systems is blocked.")
f.person(42, 74).t(42, 122, "Employee", 12.5, INK, "middle")
f.b(92, 58, 116, 58, "Assistant", "s", 14, bold=True).a([(62, 87), (92, 87)])
f.b(262, 14, 212, 150, "", "h")
f.t(368, 36, "Gateway", 14.5, INK, "middle", True)
for i, s in enumerate(["Five fixed lookups", "Read only", "Rights of the person", "Only the needed fields"]): f.ok(282, 58 + i * 26, True, .75).t(298, 63 + i * 26, s, 12.5)
f.a([(208, 87), (262, 87)], both=True)
f.b(556, 32, 150, 44, "Stock system", "n").b(556, 102, 150, 44, "Order system", "n")
for y in (54, 124): f.a([(474, y), (556, y)], both=True)
f.b(262, 206, 212, 44, "Log: who, what, when", "k", 13).a([(368, 164), (368, 206)])
f.b(84, 204, 132, 48, "Change stock|or orders", "r", 13, dash="5 4").a([(150, 116), (150, 204)], RED, "6 4").ok(150, 158, False, 1)
add(9, "<p>Start with fixed lookups. Maplewick needed only five to cover almost all live questions.</p>", "gateway", f, "One door", "Every live question passes through one door", "The assistant can look, and it cannot change anything.")

# 10 evidence gate
f = Fig(284, "Evidence gate. Four checks: right subject, current, complete, in agreement. Three exits: good, write the answer. Partly missing, search again for the gap. Wrong or nothing, try another source or stop. If two valid sources disagree, use the order of trust or show both to a person.")
f.b(8, 88, 110, 62, "Evidence|found", "s", 13.5, bold=True).a([(118, 119), (152, 119)])
f.rect(152, 10, 260, 218, "#f6f8fb", GREY, 10)
for i, (s, u) in enumerate([("Right subject?", "Personal, not business account"), ("Current?", "Valid today, not replaced"), ("Complete?", "All facts of the question"), ("In agreement?", "Valid sources give one value")]):
    f.b(164, 20 + i * 51, 236, 44, s, "n", 13, sub=u)
for i, (s, u, k, c) in enumerate([("Write the answer", "all four are fine", "g", GREEN), ("Search for the gap", "partly missing: keep the rest", "h", "#a86f12"), ("Other source, or stop", "wrong or nothing found", "r", RED)]):
    y = 14 + i * 76
    f.a([(412, 119), (446, 119), (446, y + 29), (480, y + 29)])
    f.b(480, y, 228, 58, s, k, 13.5, sub=u)
f.t(282, 252, "Plain rules check the first two. AI helps with the last two.|Two valid values? Use the order of trust, or show both to a person.", 12.5, MUTE, "middle")
add(10, "Use an AI check for \"complete\" and \"in agreement\", where judgment is needed.</p>", "gate", f, "Between search and answer", "The evidence gate", "Four questions, three exits. There is no exit called 'guess'.")

# 11 rounds chart
f = Fig(250, "Chart. Share of questions with enough evidence after each round: 70, 85, 90 and 91 percent. The limit is set after round 3.")
X, Y = (lambda i: 130 + i * 150), (lambda v: 200 - (v - 60) * 4.6)
for v in (60, 70, 80, 90, 100): f.raw(f'<path d="M80 {Y(v)}H690" stroke="{LIGHT}" stroke-width="1.4"/>').t(72, Y(v) + 4, f"{v}%", 12, MUTE, "end")
f.rect(505, 16, 185, 184, "#fbeeea", rx=0, op=.7)
v = [70, 85, 90, 91]
f.raw('<polyline points="' + " ".join(f"{X(i)},{Y(q):.1f}" for i, q in enumerate(v)) + f'" fill="none" stroke="{BLUE}" stroke-width="3"/>')
for i, q in enumerate(v):
    f.raw(f'<circle cx="{X(i)}" cy="{Y(q):.1f}" r="6" fill="{BLUE}"/>').t(X(i) + (0 if i else 0), Y(q) - 13, f"{q}%", 14, INK, "middle", True).t(X(i), 222, f"Round {i + 1}", 13, INK, "middle")
f.raw(f'<path d="M505 16V200" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>').t(516, 160, "Limit: stop here,|hand over with notes", 13, RED, b=True)
f.t(222, 140, "+15", 13, GREEN, "middle", True).t(362, 96, "+5", 13, GREEN, "middle", True)
f.t(80, 244, "Share of questions with enough evidence. The scale starts at 60%.", 12, MUTE)
add(11, "Maplewick stops after three.</p>", "rounds", f, "When to stop", "The second round helps a lot, the fourth hardly at all", "After round 3, the missing answer is probably not in any document.")

# 12 annotated answer
f = Fig(300, "A good answer card with five numbered parts: answer first, a source for each fact, the time of live data, what is missing, and the next step.")
f.rect(20, 8, 440, 284, "#fff", NAVY, 10, 1.8)
L = [(38, "Yes, she can return it until January 14.", True, 14, 1), (76, "Returns: 30 days after delivery|(Returns policy 2026, section 2)", False, 13, 2), (128, "Parcel delivered December 15|(Order system, today at 10:42)", False, 13, 3), (180, "Not found: a rule for engraved items.", False, 13, 4), (218, "If the item is engraved, ask customer care|before you promise a refund.", False, 13, 5)]
N = {1: "The answer comes first", 2: "A source for each fact", 3: "The time of live data", 4: "What is missing", 5: "The next step, and who"}
for y, s, b, fs, n in L:
    f.t(40, y, s, fs, INK, b=b)
    f.raw(f'<circle cx="502" cy="{y - 4}" r="12" fill="{BLUE}"/>').t(502, y + .5, str(n), 13, "#fff", "middle", True)
    f.raw(f'<path d="M462 {y - 4}H490" stroke="{BLUE}" stroke-width="1.6"/>').t(524, y + .5, N[n], 13.5, INK, b=True)
f.rect(40, 250, 150, 28, "#eef3fb", BLUE, 6, 1.3).t(115, 269, "Open the source", 12.5, BLUE, "middle", True)
add(12, "<li><strong>The next step</strong>: who can confirm it.</li></ol>", "answer-card", f, "Example from an online store", "Five parts of an answer that people can check", "The button matters: a source that nobody can open is decoration.")

# 13 three measuring points
f = Fig(214, "Three measuring points. Search score between question and passages. Answer score at the result. Path score across the whole run: tools, rounds, stop.")
for x, s, k in ((10, "Test question", "n"), (200, "Agent searches", "s"), (390, "Passages", "h"), (580, "Answer", "g")): f.b(x, 70, 130, 54, s, k, 13.5, bold=True)
for x in (140, 330, 520): f.a([(x, 97), (x + 60, 97)])
f.raw(f'<path d="M75 60V40H645V60" fill="none" stroke="{NAVY}" stroke-width="1.8"/>').t(360, 22, "3  Path: right tools, few rounds, stopped at the right time?", 13.5, NAVY, "middle", True)
f.a([(455, 162), (455, 124)], BLUE).t(455, 180, "1  Search: are the needed|passages here?", 13, BLUE, "middle", True)
f.a([(645, 162), (645, 124)], GREEN).t(645, 180, "2  Answer: correct|and supported?", 13, GREEN, "middle", True)
f.t(10, 180, "One wrong answer,|three possible places.", 13, MUTE)
add(13, "A correct answer after nine useless searches is a warning, not a success.</p>", "measure", f, "Where to measure", "Three measuring points on one run", "A single score at the end cannot tell you what to repair.")

# 14 injection path
f = Fig(262, "Path of an attack. A supplier catalogue with hidden text is indexed, an innocent question finds it, the agent follows it, and data leaves. Barriers in this order: a person approves outside files, access rights limit what the agent can reach, few tools with links blocked and output checked. Below all of them: logs, alarms and one person who can switch it off.")
P = [("Catalogue|with hidden text", "r"), ("Index", "h"), ("Agent reads it|as an order", "s"), ("Wrong advice,|or data leaves", "r")]
for i, (s, k) in enumerate(P):
    x = 6 + i * 190
    f.b(x, 50, 138, 58, s, k, 13, bold=True)
    if i < 3: f.a([(x + 138, 79), (x + 190, 79)], RED)
for i, (s, x) in enumerate([("A person approves|outside files", 170), ("Rights limit what|the agent can reach", 360), ("Few tools, links|blocked, output checked", 550)]):
    f.raw(f'<rect x="{x - 4}" y="34" width="8" height="92" rx="3" fill="{GREEN}"/>')
    f.t(x, 150, s, 13, GREEN, "middle", True)
f.t(75, 26, "Outside", 12.5, MUTE, "middle").t(265, 26, "Your library", 12.5, MUTE, "middle").t(455, 26, "Your assistant", 12.5, MUTE, "middle").t(645, 26, "The damage", 12.5, MUTE, "middle")
f.b(6, 196, 708, 48, "Logs, alarms and one person who can switch it off", "g", 13.5, bold=True)
add(14, "Weeks later, an innocent question finds it.</p>", "attack", f, "Path of an attack", "Hidden text on its way to damage", "Green bars are barriers. Each one can fail, so you need all of them.")

# 15 copies
f = Fig(246, "One customer record has five copies: source, index, AI supplier, logs and backups. Each one needs a country and a deletion time. The example shows open questions for the AI supplier and the backups.")
R = [("Source file", "Canada", "on request", 1), ("Index", "Canada", "next night", 1), ("AI supplier", "?", "?", 0), ("Logs", "Canada", "90 days", 1), ("Backups", "Canada", "?", 0)]
f.t(8, 96, "Record", 13, MUTE).t(8, 146, "Country", 13, INK, b=True).t(8, 184, "Deleted", 13, INK, b=True).t(8, 226, "Clear?", 13, INK, b=True)
for i, (s, c, d, ok) in enumerate(R):
    x = 84 + i * 127
    f.doc(x + 34, 8, 44, 52, GREEN if ok else RED, 3).b(x, 72, 114, 36, s, "n", 13, bold=True)
    f.t(x + 57, 146, c, 13, RED if c == "?" else INK, "middle", c == "?").t(x + 57, 184, d, 13, RED if d == "?" else INK, "middle", d == "?")
    f.ok(x + 57, 222, bool(ok), .95)
f.raw(f'<path d="M8 160H712M8 198H712" stroke="{LIGHT}" stroke-width="1.4"/>')
add(15, "Test it: delete a sample document, wait for the update, and ask about it.</p>", "copies", f, "One record, five copies", "Follow one customer record", "An example from an accounting office, one week before launch. Every question mark is a task.")

# 16 waterfall
f = Fig(268, "Waterfall chart per month. Value of saved hours 3,012 dollars, minus upkeep 1,000, minus platform 600, minus AI use 101, leaves 1,311 dollars.")
B = [("Saved hours", 0, 3012, GREEN, "3,012"), ("People for|upkeep", 2012, 3012, RED, "−1,000"), ("Platform", 1412, 2012, RED, "−600"), ("AI use", 1311, 1412, RED, "−101"), ("Net value", 0, 1311, BLUE, "1,311")]
Y = lambda v: 214 - v * .062
f.raw(f'<path d="M20 214H700" stroke="{GREY}" stroke-width="1.6"/>')
for i, (s, lo, hi, c, l) in enumerate(B):
    x = 40 + i * 136
    f.rect(x, round(Y(hi), 1), 92, round(max(3, Y(lo) - Y(hi)), 1), c, rx=3).t(x + 46, Y(hi) - 8, l, 14.5, INK, "middle", True).t(x + 46, 232, s, 13, INK, "middle")
    if i < 4: f.raw(f'<path d="M{x + 92} {Y(hi if i == 0 else lo):.1f}H{x + 136}" stroke="{GREY}" stroke-width="1.3" stroke-dasharray="4 3"/>')
f.t(700, 16, "CA$ per month", 12.5, MUTE, "end")
add(16, "so payback takes about <strong>21 months</strong>.</p>", "waterfall", f, "One month at Maplewick", "Where the value goes", "The AI itself is the smallest cost. People who keep it healthy are the largest.")

# 17 three roads
f = Fig(240, "Three roads: buy, configure, build. From left to right, control rises and so does the effort to maintain it. Four roles are needed on every road.")
for i, (s, u, k) in enumerate([("Buy", "Ready inside a product|you already use", "g"), ("Configure", "A platform with your|sources, rules, tests", "h"), ("Build", "Your own system,|your own team", "s")]):
    f.b(10 + i * 240, 8, 220, 84, s, k, 16, sub=u)
f.raw(f'<path d="M170 128L710 104V128z" fill="{BLUE}" opacity=".35"/><path d="M170 160V154L710 134V160z" fill="{RED}" opacity=".35"/>')
f.t(10, 122, "Control", 12.5, BLUE, b=True).t(10, 155, "Effort to maintain", 12.5, RED, b=True)
for i, s in enumerate(["Sponsor", "Knowledge owner", "User lead", "Technical owner"]):
    f.person(30 + i * 178, 208, NAVY, .8).t(50 + i * 178, 224, s, 13, INK, b=True)
f.t(10, 186, "Four roles, needed on every road", 12.5, MUTE, b=True)
add(17, "<p>You have three roads. Most smaller companies should start on the first or second.</p>", "roads", f, "Buy, configure, build", "More control means more years of care", "The four people below are needed on all three roads.")

# 18 failure routing
f = Fig(300, "A bad answer is traced to its first broken step and sent to one owner. Not in any document, or old document: Joel. Passage not found, answer wrong, or wrong tool: Lena. Then the question joins the test set.")
f.b(8, 104, 122, 60, "Bad answer", "r", 14, bold=True)
S = [("Not in any document", "h"), ("Old document used", "h"), ("Passage not found", "s"), ("Passage found, answer wrong", "s"), ("Wrong tool", "s")]
for i, (s, k) in enumerate(S):
    y = 6 + i * 50
    f.a([(130, 134), (155, 134), (155, y + 19), (180, y + 19)]).b(180, y, 212, 38, s, k, 13)
f.b(470, 18, 226, 64, "Joel, knowledge owner", "h", 13.5, sub="writes a page, archives the old one")
f.b(470, 138, 226, 64, "Lena, technical owner", "s", 13.5, sub="search, instructions, tool texts")
f.a([(392, 25), (470, 25)]).a([(392, 75), (470, 75)])
for i, y in ((2, 146), (3, 170), (4, 194)): f.a([(392, 25 + i * 50), (420 + (i - 2) * 14, 25 + i * 50), (420 + (i - 2) * 14, y), (470, y)] if 25 + i * 50 != y else [(392, y), (470, y)])
f.b(470, 250, 226, 42, "Add the question to the test set", "g", 13, bold=True).a([(583, 202), (583, 250)]).a([(696, 50), (714, 50), (714, 271), (696, 271)])
add(18, "<li>Wrong tool → Lena rewrites the tool description.</li></ul>", "routing", f, "After a failure", "Find the first broken step, then the owner", "Each mistake makes the test better.")

# 19 decision scale
f = Fig(196, "Go and stop scales. Correct answers: stop below 75 percent, extend from 75 to 85, go from 85. Share of questions sent to the assistant: stop below 40, extend from 40 to 60, go from 60. One high-risk mistake, or data shown to the wrong person, means stop, whatever the scales say.")
for j, (s, a, b) in enumerate([("Correct answers, real mix", 75, 85), ("Questions sent to it", 40, 60)]):
    y = 34 + j * 76
    X = lambda v: 20 + v * 6.8
    f.t(20, y - 10, s, 13.5, INK, b=True)
    for lo, hi, c, l in ((0, a, RED, "Stop or change"), (a, b, AMBER, "Extend"), (b, 100, GREEN, "Go")):
        f.rect(round(X(lo), 1), y, round(X(hi) - X(lo), 1), 26, c, rx=0).t((X(lo) + X(hi)) / 2, y + 18, l, 13, INK if c == AMBER else "#fff", "middle", True)
    for v in (a, b): f.t(X(v), y + 42, f"{v}%", 12.5, INK, "middle", True)
f.t(20, 188, "One high-risk mistake, or data shown to the wrong person: stop, whatever the scales say.", 13, RED, b=True)
add(19, "Between the columns, extend the pilot by 30 days with one clear goal.", "scale", f, "Day 90", "Set the marks before the pilot starts", "A result in the amber zone buys 30 days, not a launch.")
