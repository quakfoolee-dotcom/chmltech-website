import pcommon as P, pmodel as M
SOURCES = {
 "p1_tr": ("TechRepublic: about 7,000 humanoid robots sold for workplaces, mostly pilots (2026)", "https://www.techrepublic.com/article/news-humanoid-robot-sales-7000-workplace-pilots/"),
 "p1_tc": ("TechCrunch: Toyota hires seven Agility humanoid robots for Canadian factory (February 2026)", "https://techcrunch.com/2026/02/19/toyota-hires-seven-agility-humanoid-robots-for-canadian-factory/"),
}
META = dict(desc="How to tell Physical AI from ordinary automation, a digital twin or an AI agent, why it matters now, and when a fixed program is the better buy.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "robotics", "industrial automation", "digital twin", "AI agents", "manufacturing", "Canadian SMEs"],
            related=[2, 4, 7], journal=["j1"])

STOCK, NEW, HUMANOIDS = 5_079_078, 603_307, 7_000          # ifr26, ifr26, euronews (IFR)
CA = [("Small (10 to 99 employees)", 1.6), ("Medium (100 to 249)", 5.3), ("Large (more than 250)", 9.1)]   # statcan, 2022
PER = round(NEW / HUMANOIDS)
GAP = CA[2][1] / CA[0][1]
WORDS = {5: "five", 6: "six", 7: "seven"}

def head(x, y, d):
    """Solid arrowhead with its tip at (x, y); the line stops at the middle of its flat back."""
    a, b = 11, 5.5
    pts = {"r": f"{x},{y} {x-a},{y-b} {x-a},{y+b}", "d": f"{x},{y} {x-b},{y-a} {x+b},{y-a}", "u": f"{x},{y} {x-b},{y+a} {x+b},{y+a}"}[d]
    return f'<polygon points="{pts}" fill="{P.NAVY}"/>'
def line(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{P.NAVY}" stroke-width="1.8"/>'

def fig_loop():
    s = ""
    for x, t, a, b, c in ((10, "1. Sense", "Cameras, force, distance", "What is there now?", P.BLUE), (280, "2. Decide", "A learned policy", "What to do next?", P.PURPLE),
                          (550, "3. Act", "Arm, gripper, wheels", "Make a small movement", P.GREEND)):
        s += f'<rect x="{x}" y="10" width="200" height="104" rx="8" fill="#fff" stroke="{c}" stroke-width="2"/>'
        s += P.txt(x + 100, 42, t, "middle", c, 18, True) + P.txt(x + 100, 70, a, "middle", P.NAVY, 14, True) + P.txt(x + 100, 94, b, "middle", P.MUTED, 14)
    for x in (210, 480): s += line(x, 62, x + 59, 62) + head(x + 70, 62, "r")
    s += f'<rect x="10" y="192" width="740" height="62" rx="8" fill="{P.SAND}" stroke="{P.LINE}"/>'
    s += P.txt(380, 219, "The real world", "middle", P.NAVY, 16, True) + P.txt(380, 241, "Parts, fixtures, light, floor, people", "middle", P.MUTED, 14)
    s += line(650, 114, 650, 181) + head(650, 192, "d") + line(110, 192, 110, 125) + head(110, 114, "u")
    s += P.txt(638, 158, "Something moves", "end", P.NAVY, 14) + P.txt(122, 158, "The result is measured", "start", P.NAVY, 14)
    return P.svg("A loop. Sense leads to decide, decide leads to act, the action changes the real world, and the changed world is sensed again.", 760, 264, s)

def fig_canada():
    s = ""; X = lambda v: 220 + v * 48
    s += f'<line x1="{X(0)}" y1="10" x2="{X(0)}" y2="164" stroke="{P.NAVY}" stroke-width="1.5"/>'
    for i, (n, v) in enumerate(CA):
        y = 20 + i * 50
        s += P.txt(208, y + 22, n, "end", P.NAVY, 14, i == 0) + f'<rect x="{X(0)}" y="{y}" width="{v * 48:.1f}" height="34" fill="{P.ORANGE if i == 0 else P.BLUE}"/>'
        s += P.txt(X(v) + 9, y + 22, f"{v}%", "start", P.NAVY, 15, True)
    return P.svg("Bar chart of Canadian enterprises using robotics in 2022: small 1.6 percent, medium 5.3 percent, large 9.1 percent.", 760, 174, s)

CASES = [("same", "Nothing changes"), ("shift", "Part shifted"), ("turn", "Part rotated"), ("other", "Different part"), ("dark", "Poor light")]
QS = ["Does it measure the real world while it works, with a camera, a force sensor or similar?",
      "Does something physical move because of its decision, with nobody approving each movement?",
      "Does a trained model choose the movements? Answer No if someone wrote them as steps or rules.",
      "After each small movement, does it check the result and adjust the next one?",
      "If the part arrives shifted or turned, does it cope with no new program and no new fixture?"]
EX = [("Welding cell", "nynnn"), ("Shop-floor twin", "ynnnn"), ("Quote-reading agent", "nnnnn"), ("Mixed-parts arm", "yyyyy")]

def body():
    btn = "".join(f'<button type="button" class="ph-btn" data-c="{k}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (k, t) in enumerate(CASES))
    qs = "".join(f'<fieldset class="ph1-q"><legend>{i}. {q}</legend><div class="ph1-yn">' + "".join(
        f'<label><input type="radio" name="ph1-q{i}" value="{v}"><span>{t}</span></label>' for v, t in (("y", "Yes"), ("n", "No"))) + "</div></fieldset>" for i, q in enumerate(QS, 1))
    ex = "".join(f'<button type="button" class="ph1-ex" data-a="{a}">{t}</button>' for t, a in EX)
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys1.css">
<p>Picture a {M.SHOP["people"]}-person metal fabricator in {M.SHOP["city"]} with four proposals on the desk. The first is a welding cell. The second is a live screen model of the shop floor. The third is software that reads quote requests. The fourth is an arm that picks mixed parts out of a tray and loads a machine. All four have &ldquo;AI&rdquo; on the cover. Only one of them is Physical AI, and it is the one that needs the most careful trial.</p>
<p>By the end of this article you will be able to sort those four proposals, or your own, in a few minutes. You will also know when the older, simpler option deserves your money. The fabricator is invented for this series, and later parts return to it as &ldquo;the example shop&rdquo;.</p>

<h2>Three things in a loop</h2>
<p><strong>Physical AI</strong> is a system that senses the real world, decides with a learned model, and acts through machinery, over and over. All three parts have to be present, and they have to be joined in a loop: each movement changes the scene, and the system looks at the changed scene before it moves again.</p>
{P.fig(fig_loop(), 1, "The sense-decide-act loop. Remove any box, or break the return path on the left, and you have a different product.")}
<p>The middle box is where the novelty sits. In an ordinary robot, a person wrote down the movements. Here a learned policy, the trained model that decides each movement, works them out from what the sensors report. Nobody typed in the coordinates.</p>
<p>That definition leaves out some good products. A fixed camera that flags bad welds for a person to check is AI, but it only looks. An inspection robot does count when a learned model decides its own movement; {P.link(6)} covers those. A robot that repeats a taught path is automation, however fast it runs. The research version of this definition is in our journal paper, {P.journal("j1")}.</p>
<p>There is also a middle case you will meet often. Many robots use a trained camera system to find a part, then run a written routine to pick it up. The International Federation of Robotics (IFR) treats that kind of machine vision as established industrial technology.{P.cite("ifr26")} In this series we call it vision-guided automation. It is easier to test than a learned policy, and for many shops it is enough.</p>

<h2>Watch the difference</h2>
<p>Figure 2 gives the same job to two arms: pick a bar from the left, place it in the tray on the right. The fixed-program arm goes where it was taught. The other uses a camera and a learned policy. Change one thing at a time.</p>
<figure class="ph-fig ph1" id="ph1"><div class="ph-box">
<div class="ph-stagebox"><canvas id="ph1-c" role="img" aria-label="Top view of two robot arms doing the same pick-and-place job, one with a fixed program and one with a learned policy"></canvas></div>
<div class="ph-panel"><div class="ph-row" role="group" aria-label="What changes">{btn}</div>
<div class="ph-cells"><div class="ph-cell"><span class="k">Fixed program</span><strong id="ph1-f">Places the part</strong></div><div class="ph-cell key"><span class="k">Learned policy</span><strong id="ph1-l">Places the part</strong></div></div>
<p class="ph-say" id="ph1-say" aria-live="polite">The part is where it was taught. Both arms do the job, and the fixed one does it without a camera or a model.</p></div></div>
<figcaption>Figure 2. One job, two arms, five situations. The behaviour is illustrative: it shows typical strengths and weaknesses, and is not a measurement of any product.</figcaption></figure>
<p>Two of the five cases deserve a second look. When the part is one the learned arm was never trained on, it stops and asks for a person. That is good behaviour, and somebody has to design it in. A learned policy left to itself will often guess. When the light is poor, the fixed arm wins, because it never needed to see. A learned system removes some old problems and brings new ones of its own.</p>

<h2>Four products that get confused</h2>
<p>The quickest way to separate the four is to ask what each one touches when it is wrong. A mistake in software can usually be corrected before it matters. A mistake by a machine has already happened by the time you see it.</p>
{P.cap(1, "How the four compare")}
<table class="ph1-t">
<tr><th></th><th>Fixed automation</th><th>Digital twin</th><th>AI agent</th><th>Physical AI</th></tr>
<tr><td>What it senses</td><td>Little: a switch or sensor confirms a part is present</td><td>Live readings from the asset it models</td><td>Emails, files, database records</td><td>The scene itself, through cameras, force or distance sensors</td></tr>
<tr><td>What decides</td><td>A program someone wrote</td><td>A person, using what the model shows</td><td>A language model, within set permissions</td><td>A learned policy</td></tr>
<tr><td>What it acts on</td><td>Parts, along a taught path</td><td>Nothing; it informs</td><td>Software: records, messages, orders</td><td>Parts, loads and equipment, along a path it chooses</td></tr>
<tr><td>What a mistake costs</td><td>A crash, scrap or a stopped line, usually the same way each time</td><td>A poor decision, if nobody checks</td><td>A wrong record or message, often reversible</td><td>Scrap, damage or injury, and harder to predict</td></tr>
<tr><td>When the part changes</td><td>New program, often a new fixture</td><td>Update the model</td><td>Update the instructions or data</td><td>Copes if the part is close to its training; otherwise more training</td></tr>
</table>
<p>These can work together. A twin can show which machine is starved for parts, an agent can reschedule the job, and an arm can load it. Buy them as separate things, though, because they fail in separate ways. Our articles on <a href="digital-twins-in-chemical-process-plants-architecture-modeling-and-applications.html">digital twins</a> and <a href="ai-agents-101-and-how-to-use-them-to-improve-efficiency.html">AI agents</a> cover the other two.</p>

<h2>Test the proposal on your desk</h2>
<p>Answer these five questions about the product you are being shown. If you cannot answer one, that is your first question for the vendor. The example buttons fill in the four proposals from the opening.</p>
<div class="oee-calc ph1" id="ph1-test" role="group" aria-labelledby="ph1-th">
<h3 id="ph1-th">Is this Physical AI?</h3>
<div class="ph1-exs"><span>Try an example:</span>{ex}</div>
{qs}
<div class="ph1-v" id="ph1-v" aria-live="polite"><strong>Answer all five questions</strong><span>Your verdict appears here. Nothing you enter leaves this page.</span></div>
</div>

<h2>Why it is arriving now</h2>
<p>Three things came together. Large models trained on images and text can now be adapted to output movements, so a robot no longer starts from nothing on each task. Simulators can run thousands of practice robots at once, and people can teach by guiding a robot through the job. Our {P.journal('j1', 'journal paper')} cites the research behind each step. {P.link(2)} explains how the training works, and {P.link(3)} explains why it often disappoints on site.</p>

<h2>How much of it is out there</h2>
<p>Very little, compared with the robots you already know. The IFR counted {STOCK:,} industrial robots in operation in 2025, with {NEW:,} installed that year.{P.cite("ifr26")} It put 2025 sales of humanoids for industrial and professional use at only about {HUMANOIDS:,} worldwide.{P.cite("euronews")} That is roughly one humanoid sold for every {PER} industrial robots installed.</p>
<p>Treat that ratio as a sense of scale only. A humanoid may run scripted routines, and an ordinary-looking arm may run a learned policy, so body shape does not tell you what is inside. We found no published count of robots running learned policies. The IFR does say that general-purpose Physical AI is not yet industry-grade.{P.cite("ifr26")} Our reading is that the large majority of those five million robots still run programs that people wrote.</p>
<p>Many of the humanoids sold were bought to collect training data, and carmakers trying them out typically run fewer than ten each, occasionally more.{P.cite("euronews", "p1_tr")} Keep that in mind when a video makes it look routine.</p>

<h2>In Canada, the robot gap is between large firms and small ones</h2>
<p>For most small Canadian firms, the first robot of any kind is still ahead. In 2022, {CA[0][1]}% of small enterprises used robotics, against {CA[2][1]}% of large ones, a gap of nearly {WORDS[round(GAP)]} to one. Manufacturing as a whole stood at 8.4%.{P.cite("statcan")}</p>
{P.fig(fig_canada(), 3, "Share of Canadian enterprises using robotics of any kind, by size, 2022. Source: Statistics Canada.")}
<p>Among firms that had already adopted robots, the obstacles most often rated high were recruiting qualified staff (25.2%), low return or long payback (21.4%) and lack of training (20.2%).{P.cite("statcan")} The survey does not report what holds back firms without robots. A robot that needs less programming could ease the first and the third. It does not remove them, because someone still has to clear faults, judge quality and decide when to stop. Whether it helps the second is a calculation, and {P.link(9)} does it.</p>
<p>There is movement at the large end. Toyota Motor Manufacturing Canada signed an agreement in February 2026 to use Digit humanoids, after a year-long pilot.{P.cite("tmmc", "p1_tc")} {P.ev("pilot", "user")} The label shows how far along a deployment is and who says so. The contract is signed, but we could not confirm that the contracted work has begun, and no results have been published. {P.link(7)} explains the labels and reviews what has been proven.</p>

<h2>When ordinary automation is the better buy</h2>
<p>If the same part arrives in the same place in high volume, buy the fixed program. It is faster to prove, easier to guard, and its faults repeat, so a technician can find them. A learned policy adds training, testing and uncertainty, and you gain nothing from it when nothing varies.</p>
<p>Work through the cheaper fixes first. If parts arrive slightly out of place, a better fixture or tray may solve it. If they arrive in random positions but you know every part, vision-guided automation is the next step. A learned policy starts to earn its place when parts, positions or surroundings vary too much to list, the job is worth automating, and an occasional stop for help is acceptable.</p>
<p>In the example shop, a long run of identical welded brackets belongs in the welding cell. Loading short batches of mixed parts is a fair candidate for the fourth proposal, with a trial before any commitment. {P.link(4)} scores the common shop jobs one by one. If you have no repeatable work at all, the honest answer is to wait.</p>

<h2>What to do this month</h2>
<ol>
<li>List every proposal or idea on your desk that mentions AI or robots, and run each through the five questions.</li>
<li>Ask each vendor one thing in writing: &ldquo;Which part of this is trained, and which part is programmed?&rdquo;</li>
<li>Pick one repetitive job and record for two weeks what changes: part, position, orientation, light. A tally sheet is enough.</li>
<li>If little changed, ask for a quote on fixed or vision-guided automation. If a lot changed, read {P.link(2)}, {P.link(3)} and {P.link(4)} before you book a demo.</li>
</ol>
{P.takeaway("Physical AI senses, decides with a trained model, and moves something, in a loop. It is worth its extra uncertainty only where the work varies. Where the work repeats, a fixed program is still the better buy.")}
<p>Parts 1 to 3 cover the theory, in plain terms. Parts 4 to 6 look at shop tasks, moving material and inspection. Parts 7 to 9 cover the evidence, safety, and the cost of a first project. If you already have a vendor visiting next week, go straight to {P.link(7)} and {P.link(8)}.</p>
{P.series_list(1)}
@@SOURCES@@
{P.NOTE}
<script src="../assets/js/phys1.js" defer></script>"""
