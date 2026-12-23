"""Part 4: Where Physical AI Fits in a Small Factory. The scorecard logic is judge(); assets/js/phys4.js repeats it on the same data."""
import json
import pcommon as P, pmodel as M

SOURCES = {
 "p4_metalquest": ("Modern Machine Shop: 3D vision system enables bin picking robot (MetalQuest; page undated)", "https://mmsonline.com/articles/seeing-is-believing-3d-vision-system-enables-bin-picking-robot"),
 "p4_precisionform": ("Universal Robots: PrecisionForm case story (page undated)", "https://www.universal-robots.com/case-stories/precisionform-inc"),
 "p4_weldprog": ("The Fabricator: Say goodbye to traditional robot programming in the fab shop (October 2021)", "https://www.thefabricator.com/thefabricator/article/automationrobotics/say-goodbye-to-traditional-robot-programming-in-the-fab-shop"),
 "p4_weldbrain": ("The Fabricator: When a welding robot has a brain (page undated, about the end of 2021)", "https://www.thefabricator.com/thefabricator/article/automationrobotics/when-a-welding-robot-has-a-brain"),
 "p4_smartcap": ("Tech Briefs: How SmartCap uses AI-powered robots, article supplied by GrayMatter Robotics (June 2025)", "https://www.techbriefs.com/component/content/article/53212-how-smartcap-uses-ai-powered-robots-to-manufacture-steel-truck-cap-systems"),
 "p4_share": ("Stranghöner et al.: SHaRe-RL, Structured, Interactive Reinforcement Learning for Contact-Rich Industrial Assembly Tasks (preprint, September 2025)", "https://arxiv.org/html/2509.13949v1"),
 "p4_musashi": ("Modern Machine Shop: Trained in a day, automated inspector performs faster than humans (page undated)", "https://mmsonline.com/articles/trained-in-a-day-automated-inspector-performs-faster-than-humans"),
}
META = dict(desc="Score the tasks on your own floor for Physical AI: tending, welding, bin picking, finishing, assembly and sorting, and which to leave alone.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "Machine tending", "Robotic welding", "Bin picking", "Robotic finishing", "Small manufacturers", "Automation"],
            related=[3, 5, 9], journal=["j2"])

LOW, HIGH = M.HOURS // 8, M.HOURS * 3 // 8          # 500 and 1,500 of the 4,000 scheduled hours
PASS = 9
# factor key, name, options (points, label), tip shown when it is the weakest factor
FACTORS = [
 ("vary", "Variation", [(0, "None, or a tray removes it"), (2, "A family of similar parts"), (1, "New parts most weeks"), (0, "Almost anything")],
  "Start with one family of parts and add others later."),
 ("retry", "Retry", [(0, "A failed try ruins the part"), (1, "A person must reset it"), (2, "It can simply try again")],
  "Find out what happens to the part, and to the shift, after a failed try."),
 ("miss", "Mistake", [(0, "Serious harm or loss"), (1, "Rework"), (2, "Cheap, caught at once")],
  "Add a check straight after the robot so a bad part goes no further."),
 ("show", "Presentation", [(0, "Wherever there is room"), (1, "Roughly the same place"), (2, "Same place, steady light")],
  "Give the parts a fixed place and steady light before you call a supplier."),
 ("hours", "Hours", [(0, f"Under {LOW} a year"), (1, f"{LOW} to {HIGH:,} a year"), (2, f"Over {HIGH:,} a year")],
  "Count the hours for two weeks. There may be less work here than it feels like."),
 ("owner", "Owner", [(0, "Nobody"), (1, "Someone, without time"), (2, "Named, with time")],
  "Name the person who will look after it and give them hours for it."),
]
KEYS = [f[0] for f in FACTORS]
VERDICT = {"auto": "Use ordinary automation", "ai": "Investigate Physical AI", "people": "Leave it with people for now"}
def hour_level(h): return 0 if h < LOW else 1 if h <= HIGH else 2

# short name, area, hours a year, option picked for each factor (hours is worked out)
TASKS = [
 ("Tending: repeat parts in trays", "Machining", 2600, dict(vary=0, retry=2, miss=2, show=2, owner=2)),
 ("Bin picking: loose castings", "Machining", 1900, dict(vary=1, retry=2, miss=2, show=1, owner=1)),
 ("Welding: repeat brackets", "Welding", 1800, dict(vary=0, retry=1, miss=1, show=2, owner=2)),
 ("Welding: short-run frames", "Welding", 1600, dict(vary=1, retry=1, miss=1, show=1, owner=2)),
 ("Welding: structural joints", "Welding", 1200, dict(vary=2, retry=1, miss=0, show=1, owner=1)),
 ("Finishing: weld seams", "Finishing", 2200, dict(vary=1, retry=1, miss=1, show=2, owner=1)),
 ("Finishing: one-off polishing", "Finishing", 200, dict(vary=3, retry=0, miss=1, show=1, owner=0)),
 ("Assembly and kitting", "Assembly", 1300, dict(vary=2, retry=1, miss=1, show=1, owner=1)),
 ("Inspect and sort: small parts", "Inspection", 900, dict(vary=1, retry=2, miss=1, show=1, owner=1)),
]
for t in TASKS: t[3]["hours"] = hour_level(t[2])

def judge(p):
    """p: option index per factor. Returns points per factor, score, weakest factor index, verdict key, reason."""
    pts = [f[2][p[f[0]]][0] for f in FACTORS]; score = sum(pts); weak = pts.index(min(pts)); H = KEYS.index("hours")
    zeros = [FACTORS[i][1].lower() for i, x in enumerate(pts) if x == 0]
    if pts[H] == 0:
        return pts, score, H, "people", "There are too few hours here to keep any machine, or its owner, in practice. A better fixture may still help the person doing it."
    if p["vary"] == 0:
        return pts, score, 0, "auto", "The part and its place do not change, so there is nothing for a learned model to decide. Use a fixture, a tray or a programmed robot."
    if zeros:
        return pts, score, weak, "people", f"It scores zero on {', '.join(zeros)}, and one zero is enough to stop. {FACTORS[weak][3]}"
    if score >= PASS:
        return pts, score, weak, "ai", f"The work varies within limits and nothing rules it out. Work on the weakest factor first. {FACTORS[weak][3]}"
    return pts, score, weak, "people", f"Nothing rules it out, but {score} points is short of {PASS}. {FACTORS[weak][3]}"

RES = [judge(t[3]) for t in TASKS]
def count(v): return sum(r[3] == v for r in RES)
# the two edge cases the scorecard must get right, and the results the text describes
assert judge(dict(vary=0, retry=2, miss=2, show=2, hours=2, owner=2))[3] == "auto"
assert judge(dict(vary=3, retry=0, miss=0, show=0, hours=0, owner=0))[3] == "people"
assert [r[3] for r in RES] == ["auto", "ai", "auto", "ai", "people", "ai", "people", "people", "people"]
assert max(r[1] for r in RES if r[3] == "ai") == RES[1][1] and sum(r[1] == RES[1][1] and r[3] == "ai" for r in RES) == 1
WORD = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

def data_js():
    return json.dumps(dict(PASS=PASS, verdict=VERDICT, factors=[dict(k=k, n=n, pts=[o[0] for o in op], tip=tip) for k, n, op, tip in FACTORS],
                           tasks=[t[3] for t in TASKS]), ensure_ascii=False)

def scorecard():
    st = 1; p = TASKS[st][3]; pts, score, weak, v, why = RES[st]
    pre = "".join(f'<button type="button" class="ph-btn" data-task="{i}" aria-pressed="{str(i == st).lower()}">{t[0]}</button>' for i, t in enumerate(TASKS))
    rows = "".join(f'<div class="ph4-f{" is-weak" if i == weak else ""}" role="group" aria-label="{n}" data-f="{k}"><div class="ph4-n"><b>{n}</b><span class="ph4-p">{pts[i]} of 2</span></div><div class="ph4-o">'
                   + "".join(f'<button type="button" class="ph-btn" data-o="{j}" aria-pressed="{str(j == p[k]).lower()}">{o[1]}</button>' for j, o in enumerate(op)) + "</div></div>"
                   for i, (k, n, op, _) in enumerate(FACTORS))
    return f'''<figure class="ph-fig ph4" id="ph4"><div class="ph-box">
<div class="ph-panel ph4-top"><p class="ph4-h">1. Pick a task from the example shop</p><div class="ph-row ph4-tasks">{pre}</div></div>
<div class="ph-panel"><p class="ph4-h">2. Change any answer to match your own task</p>{rows}</div>
<div class="ph-panel ph4-out"><div class="ph4-res" data-v="{v}"><span class="ph4-k">Verdict</span><strong id="ph4-verdict">{VERDICT[v]}</strong></div>
<div class="ph-cells"><div class="ph-cell key"><span class="k">Score</span><strong id="ph4-score">{score} of 12</strong></div><div class="ph-cell"><span class="k">Weakest factor</span><strong id="ph4-weak">{FACTORS[weak][1]}</strong></div></div></div>
<div class="ph-panel ph4-whyp"><p class="ph-say" id="ph4-why" aria-live="polite">{why}</p></div>
</div><script type="application/json" id="ph4-data">{data_js()}</script>
<figcaption>Figure 1. The task-fit scorecard. Pick a preset or answer the six questions for a task on your own floor. The points and rules are those of Table 2.</figcaption></figure>'''

COL = {"auto": P.BLUE, "ai": P.GREEND, "people": P.ORANGE}
def mark(x, y, v):
    c = COL[v]
    if v == "auto": return f'<rect x="{x - 7}" y="{y - 7}" width="14" height="14" fill="{c}"/>'
    if v == "ai": return f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>'
    return f'<path d="M{x},{y - 9} L{x + 9},{y + 7} L{x - 9},{y + 7} z" fill="{c}"/>'

PLAN = ["Tray-fed tending", "Bin picking, castings", "Repeat brackets", "Short-run frames", "Structural joints", "Weld seams", "One-off polishing", "Assembly and kitting", "Inspect and sort"]
def floorplan():
    s = f'<rect x="4" y="4" width="752" height="318" rx="4" fill="#FFFFFF" stroke="{P.NAVY}" stroke-width="3"/>'
    s += "".join(f'<rect x="1" y="{y}" width="7" height="60" fill="#FFFFFF" stroke="{P.NAVY}"/>' for y in (66, 217))
    def room(x, y, w, h, title, idx, note=None):
        o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{P.SAND}" stroke="{P.LINE}"/>' + P.txt(x + 14, y + 25, title, bold=True, fs=15)
        for j, i in enumerate(idx):
            yy = y + 54 + j * 34; nm = PLAN[i]
            o += mark(x + 23, yy, RES[i][3]) + P.txt(x + 40, yy + 5, nm, fs=14) + P.txt(x + w - 14, yy + 5, f"{RES[i][1]} of 12", "end", P.MUTED, 13)
        for j, ln in enumerate(note or []): o += P.txt(x + 14, y + 50 + j * 19, ln, fill=P.MUTED, fs=13)
        return o
    s += room(20, 20, 164, 152, "Cutting, bending", [], ["Receiving door here.", "Already programmed,", "so not scored."])
    s += room(196, 20, 266, 152, "Machining", [0, 1]) + room(474, 20, 266, 152, "Welding", [2, 3, 4])
    s += room(20, 188, 164, 118, "Shipping", [], ["Shipping door here.", "Part 5 covers moving", "material."])
    s += room(196, 188, 266, 118, "Assembly and inspection", [7, 8]) + room(474, 188, 266, 118, "Finishing", [5, 6])
    x = 14
    for v, w in (("auto", 230), ("ai", 230), ("people", 0)):
        s += mark(x + 8, 346, v) + P.txt(x + 24, 351, VERDICT[v], fs=14); x += w + 10
    return P.fig(P.svg("Floor plan of the example shop. Each scored task sits in its area with a square for ordinary automation, a circle for investigate Physical AI, or a triangle for leave with people.", 760, 364, s), 2,
                 "The example shop, with each task, its score and its verdict. The shapes carry the verdict: square, circle or triangle.")

def rules_table():
    r = "".join("<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(n, *["; ".join(l for x, l in op if x == k) for k in (0, 1, 2)]) for _, n, op, _ in FACTORS)
    return P.cap(2, "The six factors and their points") + f"<table><thead><tr><th>Factor</th><th>0 points</th><th>1 point</th><th>2 points</th></tr></thead><tbody>{r}</tbody></table>"

def result_table():
    r = "".join(f'<tr><td>{t[0]}</td><td class="num">{t[2]:,}</td><td class="num">{x[1]}</td><td>{FACTORS[x[2]][1]}</td><td>{VERDICT[x[3]]}</td></tr>' for t, x in zip(TASKS, RES))
    return P.cap(3, "The example shop's nine tasks, scored") + f'<table><thead><tr><th>Task</th><th class="num">Hours a year</th><th class="num">Score of 12</th><th>Weakest factor</th><th>Verdict</th></tr></thead><tbody>{r}</tbody></table>'

TASK_TABLE = P.cap(1, "What a learned model adds to each task, and what to try before it") + """<table><thead><tr><th>Task</th><th>What the learned part does</th><th>Easier when</th><th>Harder when</th><th>Try this first</th></tr></thead><tbody>
<tr><td>Machine tending</td><td>Finds the part and chooses a grip</td><td>One part family, wide door, loose chuck tolerance</td><td>Chips, coolant, many small lots</td><td>Trays and a programmed cobot</td></tr>
<tr><td>Welding</td><td>Finds the real seam and corrects the path</td><td>Seams in plain view, steady fit-up</td><td>Wide gaps, tight corners, shiny metal</td><td>A fixture and a taught cobot</td></tr>
<tr><td>Bin picking</td><td>Picks which part to take, and where to hold it</td><td>Rigid parts that do not hook together</td><td>Tangled, thin or reflective parts</td><td>A tray, a feeder, or a supplier who packs in layers</td></tr>
<tr><td>Finishing</td><td>Finds the area to work and plans the passes</td><td>Visible seams, forgiving finish</td><td>Thin material, polished faces</td><td>Less spatter, a fixed belt, a programmed path</td></tr>
<tr><td>Assembly and kitting</td><td>Adjusts to contact as parts meet</td><td>Clearance, chamfers, few steps</td><td>Snap fits, cables, many steps</td><td>A jig, a kit tray with cut-outs, a redesigned joint</td></tr>
<tr><td>Inspect and sort</td><td>Judges the part, then moves it to a lane</td><td>One view shows every defect</td><td>Defects on several faces, changing light</td><td>A gauge, or a camera that flags parts for a person</td></tr>
</tbody></table>"""

def body():
    b = TASKS[1]; bs = RES[1][1]
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys4.css">
<p>The example shop has {len(TASKS)} jobs that somebody has suggested giving to a robot. It is a {M.SHOP['people']}-person metal fabricator in Vancouver running two shifts. After an hour with the scorecard below, {WORD[count('ai')]} of the {WORD[len(TASKS)]} are worth investigating as Physical AI, {WORD[count('auto')]} need only ordinary automation, and {WORD[count('people')]} should stay with people. One goes to the top of the list.</p>
<p>By the end of this article you can do the same on your own floor: pick one task to investigate, and drop the rest without regret.</p>

<h2>Remove the variation before you pay for a robot to handle it</h2>
<p>Physical AI senses, decides with a learned model, and acts ({P.link(1)} has the full definition). The learned model earns its place when parts, positions or surfaces change in ways nobody can program in advance. If they do not change, there is nothing for it to decide.</p>
<p>So the first question at every station is whether a tray, a fixture, a stop or a conveyor would take the variation away. Often it would. The result is easier to understand and to repair. Table 1 puts that simpler option in the last column.</p>
{TASK_TABLE}

<h2>What has been shown to work, task by task</h2>
<p>The coloured labels say how far along each example is and who says so. {P.link(7)} explains them in full.</p>

<h3>Bin picking and machine tending</h3>
<p>These two belong together, because in a small shop the bin usually feeds a machine. They have the best small-shop evidence. MetalQuest, a precision manufacturer in Nebraska and Idaho, picks eight-pound castings from random piles in boxes and loads three machining centres. {P.ev('production', 'user')} Its president says the cell can work a full shift without help, though more slowly than a person.{P.cite('p4_metalquest')} The useful details are the unglamorous ones. The robot stirs the box when it sees nothing it can grip, and the shop lights stay on because the vision needs steady light. He also considers 3D vision better suited to high volumes, because setting it up takes so much work.{P.cite('p4_metalquest')}</p>
<p>PrecisionForm, a Pennsylvania contract machinist with 25 to 50 employees, loads a CNC machine from deep bins. {P.ev('production', 'vendor')} Setup took about a day, but the cell needed two extra stations to re-grip the part at the right angle.{P.cite('p4_precisionform')} The case story gives no pick success rate or unattended hours. It describes matching to a CAD file and never says the system learns, which is common in this field. Ask which part is learned. If the answer is "none" and the cell works, keep it on your list anyway.</p>

<h3>Welding</h3>
<p>Two different products share the word "AI" here. One corrects a programmed path when the seam is not quite where it should be. The other builds the path itself: a 2021 trade report describes a camera scan of the clamped part, a comparison with the CAD model, and a robot that starts welding without a taught program.{P.cite('p4_weldprog')} One supplier told the same magazine that its system also adjusts to a changing gap, within the limits of the weld procedure.{P.cite('p4_weldbrain')} {P.ev('announced', 'vendor')}</p>
<p>Neither description says that a trained model chooses the path, so ask. Neither report names a customer or gives a measured result, and we found no small shop that has published its own numbers. Another supplier dates its first commercial installation to 2020, so the open question is whether it works on your parts.{P.cite('p4_weldbrain')} Send the supplier three real assemblies, including your worst fit-up. The robot must still reach the seam, and it will not repair poor cutting and bending upstream.</p>

<h3>Grinding, deburring and finishing</h3>
<p>This is dusty, tiring work that varies from piece to piece, so it suits a learned system better than it suits a fixed program. SmartCap, a truck-cap maker that began as a small fabrication outfit, scans each steel cap and sands along its weld lines. {P.ev('production', 'vendor')} The robot supplier's article claims 50% more output from the same team, with no baseline or period given.{P.cite('p4_smartcap')} Treat that as a reason to ask for a trial, and measure your own rate first. Remember that a second pass can fix too little grinding, but nothing puts metal back.</p>

<h3>Assembly and kitting</h3>
<p>Assembly is hard because errors add up over many small contacts. In a 2025 laboratory study, a robot learned to insert an industrial connector with 0.2 to 0.4 mm of clearance after three hours of training. {P.ev('research', 'authors')} It succeeded 95% of the time in the authors' own test, run in sets of 20 tries; the human expert guiding a robot at the same job managed 100%.{P.cite('p4_share')} On a production line, that is a jam every twenty tries. {P.link(3)} shows how such odds multiply over several steps. One software supplier says its learned robots do real assembly work at an Ontario auto-parts maker, without output figures; the parts maker is not quoted.{P.cite('fp')} {P.ev('production', 'vendor')} Kitting is more forgiving, since a wrong pick can be put back, but in a small shop a tray with cut-outs often does the job.</p>

<h3>Inspect and sort</h3>
<p>A camera that flags a part for a person is not Physical AI in this series. Adding an arm that follows a written routine to sort the parts makes it vision-guided automation. It is Physical AI only if a trained model also chooses the arm's movements. One developer says its robot learns from 50 good parts and catches over 99% of bad ones in under two seconds. {P.ev('announced', 'vendor')} The article does not say how many good parts it rejects, or name a site using it.{P.cite('p4_musashi')} That missing number matters, because a sorter that throws away good parts costs you money quietly. Start with the camera alone. <a href="visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost.html">Our paper on visual inspection with few defects</a> found that loose parts in changing poses were the hardest case, and that a change in lighting can undo a good set-up. Add the sorting arm once the camera's decisions have earned trust.</p>

<h2>Six questions that sort good candidates from bad</h2>
<p>A good first task varies within limits, forgives a failed try, and makes only cheap mistakes. It fills enough hours, receives its parts in a steady way, and has someone who owns it. Table 2 turns those six into points.</p>
{rules_table()}
<p>The rules run in this order, and the first that applies gives the verdict:</p>
<ol>
<li>Zero on hours: leave it with people.</li>
<li>No variation, or variation a tray would remove: use ordinary automation, whatever the score.</li>
<li>Zero on anything else: leave it with people for now.</li>
<li>{PASS} points or more out of 12: investigate Physical AI.</li>
<li>Anything lower: leave it with people for now.</li>
</ol>
<p>Before you act on an "Investigate Physical AI" verdict, ask whether you know every part and only its position changes. If so, get a quote for vision-guided automation first: a camera finds the part and a written routine does the rest ({P.link(1)}). A learned policy is for what that cannot handle.</p>
<p>The hour limits of {LOW} and {HIGH:,} are one-eighth and three-eighths of the shop's {M.HOURS:,} scheduled hours a year. When factors tie for weakest, the scorecard names the one higher in Table 2; under rule 1 it always names hours. The points and cut-offs are our judgment, meant to start an argument on the floor and never to approve a purchase.</p>
{scorecard()}

<h2>The example shop, scored</h2>
{floorplan()}
{result_table()}
<p>Bin picking of loose castings leads with {bs} points. The castings are rigid, a missed grip costs a few seconds, and there are {b[2]:,} hours of it a year. Top of the list means first to investigate, not ready to buy. {P.link(9)} shows that {b[2]:,} hours are too few to carry a learned cell alone, so the shop would also need other work for it. Its weak points are the untidy bin and a lead hand with no spare time, and the shop can work on both this month. Before calling anyone, it should ask the foundry to pack the castings in layers. If the foundry agrees, the task moves to ordinary automation. If it refuses, try vision-guided picking next. The learned version is for castings whose shape, finish or tangling defeats it.</p>
<p>Notice that the tray-fed machine scores {RES[0][1]}, level with bin picking, and still gets ordinary automation. High points and no variation describe an easy job for a programmed robot.</p>
<p>Inspect and sort misses by {'one point' if PASS - RES[8][1] == 1 else str(PASS - RES[8][1]) + ' points'}. It could come second, after a camera has run beside an inspector for a few months.</p>

<h2>Leave these alone for now</h2>
<p>Four kinds of work should stay off your list, even if a demonstration looks good:</p>
<ul>
<li>Welds and assemblies where a hidden defect could hurt someone. A learned system can fail in ways that look fine from outside.</li>
<li>One-off polishing and delicate finishing on an expensive part. There is no second try, and too little repeat work to learn from.</li>
<li>Long assembly sequences with cables, clips or flexible parts.</li>
<li>One robot for "whatever needs doing". General-purpose skill is still mostly a research goal, as {P.journal('j2', 'our paper on Physical AI in factories')} explains.</li>
</ul>
<p>"For now" is meant literally. Look again in a year, or when one of the six answers changes.</p>

<h2>What to do this month</h2>
<ol>
<li>Walk the floor with a lead hand from each area and write down every task that is dull, dirty or short of people. Leave material moves for {P.link(5)}.</li>
<li>Score each one in Figure 1. Have the person who does the work answer the retry and mistake questions.</li>
<li>For your top task, spend a day trying to remove the variation with a tray, a stop or a word with the supplier of the part.</li>
<li>If it still varies, count for two weeks: hours, parts handled, and how often something goes wrong. Keep twenty typical parts and ten of your worst for a supplier trial.</li>
<li>Name the owner. Then read {P.link(8)} on safety and {P.link(9)} on cost before you ask for a quote.</li>
</ol>
{P.takeaway("Choose the task where parts vary within limits, a failed try costs seconds, and somebody owns the result. Try a tray first. If the tray solves it, you have your answer, and it did not need AI.")}
{P.series_list(4)}
@@SOURCES@@
{P.NOTE}
<script src="../assets/js/phys4.js" defer></script>"""
