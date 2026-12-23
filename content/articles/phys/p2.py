"""Physical AI series, Part 2: how a robot learns."""
import json
import pcommon as P, pmodel as M

SOURCES = {
 "p2_life": ("Kadam and Parsa: Vision-Language-Action Models, A Life-Cycle Survey of Design, Training and Deployment (arXiv 2611.18372, November 2026)", "https://arxiv.org/abs/2611.18372"),
 "p2_wam": ("Lu et al.: World-Action Models for Robot Learning and Control: A Survey (arXiv 2609.16074, September 2026)", "https://arxiv.org/abs/2609.16074"),
 "p2_plus": ("Fei et al.: LIBERO-Plus, In-depth Robustness Analysis of Vision-Language-Action Models (arXiv 2510.13626, October 2025)", "https://arxiv.org/abs/2510.13626"),
 "p2_recap": ("Physical Intelligence: &pi;*0.6, a VLA That Learns From Experience (arXiv 2511.14759, November 2025)", "https://arxiv.org/abs/2511.14759"),
}
META = dict(desc="How robots are taught by demonstration and trial and error, what VLA and world models do, and seven questions to ask a vendor about training.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["physical AI", "vision-language-action", "world models", "robot training", "imitation learning", "manufacturing", "vendor questions"],
            related=[1, 3, 7], journal=["j1"])

# ---- numbers used in the text -------------------------------------------------------------
CYCLE_MIN = 4                                                        # assumed: one pick or load every 4 minutes
PER_DAY = M.SHOP["shifts"] * M.SHOP["hours_per_shift"] * 60 // CYCLE_MIN
REC_MIN = 3                                                          # assumed: minutes to record one example and reset the scene
SMALL, DEMOS, FIXES = 50, 600, 360                                   # p2_life; p2_recap Appendix F (box assembly, per round)
hrs = lambda n: n * REC_MIN / 60
def helps(p):
    f = PER_DAY * (1 - p)
    return f"About {f:.0f} a day" if f >= 1 else f"About one every {round(1 / f)} days"

STAGES = [  # name, goes in, comes out, typical rate, explanation
 ["Instruction", "Words from a person", "A goal", "Once per task",
  "Someone types or says what is wanted. The sentence stays the same for the whole job, and the model rereads it every time it plans."],
 ["Camera image", "Light from the bench", "A picture", "About 30 images a second",
  "A fixed camera takes a picture of the bench. The small window shows roughly what the model is given. It has no drawing of the part and no coordinates."],
 ["Model", "Picture, words, joint positions", "A plan", "1 to 10 plans a second",
  "The large model combines the picture, the sentence and the arm&rsquo;s present joint positions. This is the slowest step, and it often needs a graphics processor."],
 ["Planned movements", "The plan", "A chunk of small moves", "16 moves per plan in one published model",
  "The model gives out a short run of movements, called a chunk. The dots show it. The far end is a guess that will probably be replaced before the arm gets there."],
 ["Fast controller", "The next planned move", "Motor commands", "50 to 120 commands a second",
  "A small, quick controller turns each dot into smooth motor commands, so the arm keeps moving while the large model is still thinking about the next chunk."],
 ["Movement", "Motor commands", "The arm and part move", "Continuous",
  "The arm follows the first part of the chunk. It does not have to finish the plan, because the scene may already have changed."],
 ["Look again", "The changed scene", "A new picture", "Several times a second",
  "The camera sees what really happened. A new plan replaces the rest of the old one. This loop lets the robot recover when a part slips or is not where it was."],
]
DATA = dict(stages=[[x.replace("&rsquo;", "\u2019") for x in s] for s in STAGES])

def arr(pts, col=P.NAVY):
    """Right-angle connector: the line stops at the middle of the arrowhead's flat back, the tip touches the box edge."""
    (x0, y0), (x1, y1) = pts[-2:]; dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0); bx, by = x1 - 10 * dx, y1 - 10 * dy
    d = "M" + " L".join(f"{x},{y}" for x, y in pts[:-1] + [(bx, by)])
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
            f'<polygon points="{x1},{y1} {bx - 5 * dy},{by - 5 * dx} {bx + 5 * dy},{by + 5 * dx}" fill="{col}"/>')

def fig_two():
    s = ""; W, H, xs = 196, 62, [10, 282, 554]
    rows = [(34, "Learning by demonstration", P.PALE, "#9AB0C8", P.BLUE,
             [["A person guides the", "robot through the job"], ["Images and movements", "are recorded together"], ["The model learns to", "copy the person"]],
             "The person steps in where it goes wrong, and those corrections are recorded too",
             "Costs people&rsquo;s time. Gives natural-looking movements. Knows little about situations nobody showed it."),
            (224, "Learning by trial and error", P.GREENF, "#A9C77E", P.GREEND,
             [["The robot tries,", "usually in simulation"], ["A score says how well", "the attempt went"], ["The model shifts to what", "scored better"]],
             "Repeat, often many thousands of times",
             "Costs computing and careful scoring. Can beat its teacher. Will exploit a badly written score.")]
    for y, name, fill, st, col, bx, back, note in rows:
        s += P.txt(10, y - 12, name, fill=col, fs=15, bold=True)
        for x, b in zip(xs, bx): s += P.box(x, y, W, H, b, fill=fill, stroke=st, fs=13.5)
        for a in (0, 1): s += arr([(xs[a] + W, y + H / 2), (xs[a + 1], y + H / 2)], col)
        s += arr([(xs[2] + W / 2, y + H), (xs[2] + W / 2, y + H + 34), (xs[0] + W / 2, y + H + 34), (xs[0] + W / 2, y + H)], col)
        s += P.txt(380, y + H + 25, back, "middle", P.NAVY, 12.5) + P.txt(10, y + H + 60, note, fill=P.MUTED, fs=13)
    return P.svg("Two training loops. Demonstration: a person guides the robot, images and movements are recorded, the model learns to copy, and corrections are fed back. "
                 "Trial and error: the robot tries, usually in simulation, a score rates the attempt, the model shifts to what scored better, and it repeats.", 760, 356, s, 640)

def interactive():
    b = "".join(f'<button type="button" class="ph-btn" data-s="{i}" aria-pressed="false"><span>{i + 1}</span>{s[0]}</button>' for i, s in enumerate(STAGES))
    c = "".join(f'<div class="ph-cell{" key" if k == "rate" else ""}"><span class="k">{t}</span><strong id="ph2-{k}"></strong></div>'
                for k, t in (("in", "Goes in"), ("out", "Comes out"), ("rate", "Typical rate")))
    return f"""<figure class="ph-fig ph2" id="ph2">
<div class="ph-box"><div class="ph-stagebox"><canvas role="img" aria-label="Animated scene: a robot arm on a bench looks at a bracket and a bolt through a camera, plans a short dotted path to the part it was asked for, moves, looks again, and drops the part in a tray."></canvas>
<p class="ph-nogl" id="ph2-nogl" hidden>This browser cannot draw the 3D scene. The stages below still work.</p>
<div class="ph2-ask" id="ph2-ask"></div><div class="ph2-eye" id="ph2-eye"><span>Camera view</span></div><div class="ph2-tag" id="ph2-tag"></div></div>
<div class="ph-panel">
<div class="ph-row" role="group" aria-label="Choose the instruction"><button type="button" class="ph-btn" data-p="bracket" aria-pressed="true">&ldquo;Pick the bracket&rdquo;</button><button type="button" class="ph-btn" data-p="bolt" aria-pressed="false">&ldquo;Pick the bolt&rdquo;</button></div>
<div class="ph2-steps" role="group" aria-label="Choose a stage">{b}</div>
<div class="ph-cells">{c}</div><p class="ph-say" id="ph2-say"></p></div></div>
<script type="application/json" id="ph2-data">{json.dumps(DATA)}</script>
<figcaption>Figure 1. Camera to motion, step by step, slowed down so that each stage can be seen. Choose a stage or change the instruction. The model speeds are published figures measured on different hardware; the camera rate is a common setting.</figcaption></figure>"""

def body():
    rate = "".join(f"<tr><td>{p:.1%}</td><td>{helps(p)}</td></tr>".replace(".0%", "%") for p in (.90, .95, .98, .999))
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys2.css">
<p>&ldquo;It learned this in an afternoon.&rdquo; You will hear that sentence at a trade show, and it may well be true. What it leaves out is how many examples it took, who recorded them, what was on the table, and what happens when your parts arrive with a different coating.</p>
<p>After this article you will be able to ask those questions and judge the answers. You do not need the mathematics. You need to know where a robot&rsquo;s skill comes from, because that tells you what it will cost you in time and where it will break. {P.link(1)} covers what counts as Physical AI; our journal paper, {P.journal("j1")}, has the equations, the model names and the full reference list.</p>

<h2>Two ways to teach a robot</h2>
<p>A traditional robot is given coordinates. A robot that learns is given examples, or a score. What comes out of the training is a <strong>learned policy</strong>, the trained model that decides each movement.</p>
{P.fig(fig_two(), 2, "Two ways to teach a robot. Many current systems use the first to get started and some of the second to improve.").replace("Figure 2.", "Figure 1.")}
<p><strong>Demonstration</strong> is the usual starting point for handling parts. A person moves the arm by hand, or drives it with a matching set of handles, while cameras record. The model learns to produce the same movements when it sees a similar picture. Its weakness is simple: it has seen the job done well, so it does not know what to do after a mistake. Good trainers therefore record recoveries as well as clean runs.</p>
<p><strong>Trial and error</strong>, which engineers call reinforcement learning, lets the robot attempt the job and rewards what works. Doing that on real machinery is slow and hard on equipment, so most of it happens in simulation, which has its own trouble carrying over to the shop floor. {P.link(3)} deals with that.</p>
<p>The two are now being mixed. One robotics developer started with demonstrations, let its robots practise on the real job while people corrected them, and reported about half as many failures on some of its hardest tasks.{P.cite("p2_recap")} {P.ev("research", "vendor")} That badge says how far along a claim is and who is making it; {P.link(7)} explains all of them.</p>

<h2>What the model takes in and gives out</h2>
<p>The kind of model you will hear about most is a <strong>vision-language-action model</strong>, or VLA. Three things go in: camera images, an instruction in ordinary words, and the present position of each joint. One thing comes out: a short run of movements, called a chunk. The robot starts on the chunk, looks again, and asks for a new one, several times a second.</p>
{interactive().replace("Figure 1.", "Figure 2.")}
<p>VLAs begin life as models trained on pictures and text from the web. That is why one may recognize a bracket it has never handled. Recognizing a bracket and gripping it well are separate skills, though, and the second still has to come from robot data.</p>
<h3>Why there are two speeds</h3>
<p>Large models are slow by the standards of machinery. An early one managed one to three decisions a second on a cloud service, and a well-known open model manages about six on a high-end graphics card.{P.cite("p2_life")} An arm that waited for each decision would move in jerks.</p>
<p>The common fix is to split the work. In one published design the large model thinks ten times a second, and a smaller module beside it issues movements 120 times a second.{P.cite("p2_life")} Below both sits the arm&rsquo;s ordinary motor control, which is faster again and is not learned.</p>
<p>For a buyer this has two consequences. The computer that runs the model is part of the machine, so ask where it sits and what happens if it stops or loses its network link. And the learned part must not be the safety system; {P.link(8)} explains what should be.</p>

<h2>Robot data is scarce, and that is the real cost</h2>
<p>A language model learns from text that people had already written. Nobody had already written down the joint movements for loading a press brake. Somebody has to record them, on a robot, one attempt at a time. One of the better-known open data sets took 50 people twelve months and holds about 350 hours; {P.journal("j1", "the journal paper")} gives the details.</p>
<p>Developers stretch this supply in several ways, and each leaves something out.</p>
{P.cap(1, "Where a robot&rsquo;s training data comes from, and what each source lacks")}
<table><thead><tr><th>Source</th><th>What it is good for</th><th>What it lacks</th></tr></thead><tbody>
<tr><td>Recordings on your parts</td><td>The closest match to your job</td><td>Quantity; it uses your people&rsquo;s time</td></tr>
<tr><td>Recordings from other robots and sites</td><td>General handling skill</td><td>Your parts, gripper and lighting</td></tr>
<tr><td>Video of people working</td><td>Wide variety at low effort</td><td>Forces, and the robot&rsquo;s own joints</td></tr>
<tr><td>Simulation and generated video</td><td>Volume, and rare or risky cases</td><td>Certainty that the real part behaves the same way</td></tr>
</tbody></table>
<p>How much would <em>you</em> have to record? In several research systems, about {SMALL} demonstrations are enough to adapt a model to one new task.{P.cite("p2_life")} At {REC_MIN} minutes each, including resetting the scene (our assumption), that is {hrs(SMALL):.1f} hours of someone&rsquo;s time. This is where &ldquo;an afternoon&rdquo; comes from.</p>
<p>Getting from &ldquo;it can do it&rdquo; to &ldquo;it does it most of the time&rdquo; takes more. For a box-assembly job, the developer mentioned above collected {DEMOS} attempts by the robot on its own and {FIXES} with a person stepping in, in each round of improvement.{P.cite("p2_recap")} On the same {REC_MIN}-minute assumption that is {hrs(DEMOS + FIXES):.0f} hours of robot time a round, {hrs(FIXES):.0f} of them with a person correcting, for one task. Budget for that kind of effort as well as the first afternoon, and expect some of it to come back whenever the part, the fixture or the gripper changes.</p>

<h2>World models: predicting what happens next</h2>
<p>A VLA reacts. It goes from picture to movement without asking what the movement will cause. A <strong>world model</strong> is a learned model that predicts what happens next: given this scene and this movement, what will the camera see in a second? Vendors use the term loosely, so ask which of three jobs theirs does.</p>
<ul>
<li><strong>Planning.</strong> The robot compares the predicted results of several movements and picks one.</li>
<li><strong>Making training data.</strong> The model generates scenes nobody recorded, such as a part lying upside down in poor light.</li>
<li><strong>Testing.</strong> A new version is tried against predicted scenes before it is allowed near a machine.</li>
</ul>
<p>The newest family joins the two ideas. A <strong>world-action model</strong> predicts the coming scene and the movements together, so each plan carries a forecast of its own result.{P.cite("p2_wam")} The appeal is better behaviour in situations the robot was not shown. The price is computing: one large example needed heavy optimization to reach about seven decisions a second.{P.cite("p2_life")}</p>
<p>Treat the forecasts with care. A generated video can look right while objects vanish or change shape, and small errors pile up the further ahead it looks.{P.cite("p2_wam")} A test inside a world model can reject a bad version. It cannot prove a good one, so acceptance still happens on your floor.</p>

<h2>What published success rates tell you</h2>
<p>Read them as evidence that a method works, under the conditions of the test. Three findings show why the conditions matter.</p>
<p>First, small changes can undo a high score. Researchers took models that scored about 95% on a standard simulated test, moved the camera or the arm&rsquo;s starting position modestly, and saw results fall below 30%.{P.cite("p2_plus")} {P.ev("research", "independent")} The same team found that many models paid little attention to the wording of the instruction. A robot that picks the bracket when asked may simply have learned that brackets get picked.</p>
<p>Second, real-robot results are improving and are still short of machine-shop expectations. The developer that let its robots practise reports 90% or better on most of its final tasks, and one espresso-making run that lasted 13 hours.{P.cite("p2_recap")} {P.ev("research", "vendor")} Those are strong results for the field, on the developer&rsquo;s own set-up.</p>
<p>Third, a percentage hides the workload. Suppose a robot in the example shop, a 45-person metal fabricator on two shifts, handles one part every {CYCLE_MIN} minutes. That is {PER_DAY} parts a day.</p>
{P.cap(2, f"How often a person has to help, at {PER_DAY} parts a day")}
<table><thead><tr><th>Success rate per part</th><th>Times the robot needs help</th></tr></thead><tbody>{rate}</tbody></table>
<p>At 90%, somebody is walking over every {round(CYCLE_MIN / .1)} minutes. The gap between a good paper and a useful machine is mostly the distance between the first and last rows. Lab rates are not site rates, and we know of no public data set that would let you convert one into the other. {P.link(3)} shows how to measure the rate on your own parts.</p>

<h2>Seven questions to ask a vendor about training</h2>
<p>You do not need to understand every answer in depth. You are listening for specifics: counts, dates, parts and conditions.</p>
{P.cap(3, "What to ask, and how to hear the difference")}
<table><thead><tr><th>Ask</th><th>A good answer sounds like</th><th>Be careful if you hear</th></tr></thead><tbody>
<tr><td>1. What was it trained on?</td><td>&ldquo;Mostly other customers&rsquo; handling data, plus 400 recordings on parts like yours.&rdquo;</td><td>&ldquo;Millions of hours,&rdquo; with no split between robot, video and simulation</td></tr>
<tr><td>2. How many examples of <em>our</em> parts will you need, and who records them?</td><td>A number per part family, the hours, and whose hours</td><td>&ldquo;It generalizes&rdquo;</td></tr>
<tr><td>3. What success rate, over how many tries, on what?</td><td>&ldquo;291 of 300, on these six parts, with untrained staff loading the bin.&rdquo;</td><td>A percentage with no count</td></tr>
<tr><td>4. What happens when you move the camera or dim the lights?</td><td>They show you, on the spot, and tell you where it stops working</td><td>&ldquo;Please don&rsquo;t touch the set-up&rdquo;</td></tr>
<tr><td>5. What does it do when it is unsure?</td><td>It stops, calls a person, and records the case</td><td>It keeps trying</td></tr>
<tr><td>6. When you update the model, how do you check that it still does our job?</td><td>A fixed set of tests on your parts, a version number, and a way back</td><td>&ldquo;Updates are automatic&rdquo;</td></tr>
<tr><td>7. Who owns the recordings from our floor, and where are they kept?</td><td>Written terms covering use for other customers, storage and deletion</td><td>&ldquo;Everyone shares&rdquo;</td></tr>
</tbody></table>
<p>The figures in those answers are examples, not targets. Question 4 is the most useful of the seven, because it takes two minutes and cannot be answered with a slide.</p>

<h2>What to do this month</h2>
<ol>
<li>Pick one handling job and film twenty cycles of it on a phone. Note every time the part, its position or the light differs. That list is what a robot would have to be taught.</li>
<li>Name the person who would do the teaching. It should be someone who does the job well, and you should be able to spare them for a week.</li>
<li>Send the seven questions to one vendor before the demonstration, and ask to bring your own parts.</li>
<li>Collect thirty real parts for that visit: twenty typical ones and ten of your worst, scratched, oily or slightly bent.</li>
<li>If nobody can be spared to teach and correct, wait. A robot that learns needs a teacher, and that is the most common thing missing from the plan.</li>
</ol>
{P.takeaway("A robot that learns is only as good as the examples and practice behind it. Ask how many, on whose parts, and what happens when something moves. Plan for a person to teach it for days or weeks, and trust only the success rate you count on your own floor.")}
{P.series_list(2)}
@@SOURCES@@
{P.NOTE}
{P.js3d("phys2")}
"""
