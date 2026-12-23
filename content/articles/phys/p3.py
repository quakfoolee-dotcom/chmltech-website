"""Part 3: simulation, the sim-to-real gap, compounding, and the site acceptance test."""
import json, math
import pcommon as P, pmodel as M

SOURCES = {
 "p3_steel": ("Dyrstad and co-authors (SINTEF): Bin Picking of Reflective Steel Parts Using a Dual-Resolution Convolutional Neural Network Trained in a Simulated Environment (IEEE ROBIO, 2018)", "https://www.sintef.no/en/publications/publication/0198cc51c401-972d5778-2281-47e9-ad1c-4b74689ad239/"),
 "p3_robi": ("Yang et al.: ROBI, A Multi-View Dataset for Reflective Objects in Robotic Bin-Picking (IROS, 2021)", "https://arxiv.org/abs/2105.04112"),
 "p3_vla": ("Jin et al.: Grounding Sim-to-Real Generalization in Robotic Manipulation: An Empirical Study with Vision-Language-Action Models (arXiv, 2026)", "https://arxiv.org/pdf/2603.22876"),
 "p3_rcan": ("James et al.: Sim-to-Real via Sim-to-Sim, data-efficient robotic grasping (CVPR 2019)", "https://arxiv.org/abs/1812.07252v3"),
 "p3_three": ("Eypasch et al.: Probability of adverse events that have not yet occurred, a statistical reminder (BMJ, 1995)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2550668"),
}
META = dict(desc="Why a robot that is perfect in a demo struggles on your floor, and how to write a site acceptance test with clear pass and fail numbers.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "robotics", "simulation", "sim-to-real", "acceptance testing", "manufacturing", "SME"],
            related=[2, 4, 9], journal=["j1", "j3"])

# ----- the illustrative pick model: phys3.js reads these same constants from the page -----
PICK = dict(base=dict(one=0.995, varied=0.985),
            loss=dict(one=dict(light=0.40, oil=0.35, pos=0.50), varied=dict(light=0.06, oil=0.10, pos=0.08)),
            demo=dict(light=0, oil=0, pos=0), night=dict(light=3, oil=2, pos=2), top=4)
def pick(train, light, oil, pos):
    """Success rate = start x (1 - loss x level) for light, oil and position; each level runs 0 to 1."""
    k = PICK["loss"][train]; s = PICK["base"][train]
    for key, v in (("light", light), ("oil", oil), ("pos", pos)): s *= 1 - k[key] * v / PICK["top"]
    return s

# ----- statistics -----
def bound(n): return 1 - 0.05 ** (1 / n)                       # highest failure rate still consistent (95%) with n clean cycles
def cdf(c, n, p): return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(c + 1))
def need(p, c):
    """Fewest cycles with at most c failures that support 'failure rate no higher than p' at 95% confidence."""
    n = c + 1
    while cdf(c, n, p) > 0.05: n += 1
    return n
def two_stage(p):
    """Chance that a robot at failure rate p passes: clean first block, or one failure and a clean extension."""
    a, b = need(p, 0) + 1, need(p, 1); return (1 - p) ** a + a * p * (1 - p) ** (a - 1) * (1 - p) ** (b - a)
def allowed(n, p):
    c = -1
    while cdf(c + 1, n, p) <= 0.05: c += 1
    return c
pc = lambda x, d=0: f"{100 * x:.{d}f}%"

SHIFT_MIN = M.SHOP["hours_per_shift"] * 60
TWO = 2 * SHIFT_MIN                                            # minutes in the two-shift endurance run
BLOCK = 60; RUN = 850; MAXF = allowed(RUN, 0.01); SHARE = 0.10
assert need(0.05, 0) <= BLOCK


def fig_chain():
    X = lambda n: 74 + n * 10.6; Y = lambda p: 270 - p * 230; s = ""
    for v in (0, .25, .5, .75, 1):
        s += f'<line x1="74" y1="{Y(v)}" x2="604" y2="{Y(v)}" stroke="{P.LINE}"/>' + P.txt(66, Y(v) + 4, pc(v), "end", P.MUTED, 12)
    for n in (1, 10, 20, 30, 40, 50): s += P.txt(X(n), 290, str(n), "middle", P.MUTED, 12)
    s += P.txt(339, 312, "Steps in the task", "middle", P.MUTED, 12.5) + P.txt(74, 22, "Chance the whole task finishes without help", fill=P.MUTED, fs=12.5)
    for p, col, dash in ((0.999, P.GREEND, ""), (0.99, P.BLUE, ' stroke-dasharray="9 5"'), (0.95, P.RED, ' stroke-dasharray="3 4"')):
        pts = " ".join(f"{X(n):.1f},{Y(M.task(p, n)):.1f}" for n in range(1, 51))
        s += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.8"{dash}/>'
        s += P.txt(616, Y(M.task(p, 50)) - 3, f"{100 * p:g}% per step", fill=col, fs=13, bold=True) + P.txt(616, Y(M.task(p, 50)) + 14, f"{pc(M.task(p, 50))} at 50 steps", fill=col, fs=12.5)
        s += f'<circle cx="{X(50)}" cy="{Y(M.task(p, 50)):.1f}" r="5" fill="{col}"/><circle cx="{X(10)}" cy="{Y(M.task(p, 10)):.1f}" r="5" fill="{col}"/>'
    s += P.txt(X(10), Y(M.task(.99, 10)) + 22, pc(M.task(.99, 10)), "middle", P.BLUE, 12.5, True) + P.txt(X(10) - 9, Y(M.task(.95, 10)) + 16, pc(M.task(.95, 10)), "end", P.RED, 12.5, True)
    return P.svg("Line chart of the chance that a whole task finishes against the number of steps, up to 50. " + "; ".join(
        f"{100 * p:g}% per step gives {pc(M.task(p, 10))} at 10 steps and {pc(M.task(p, 50))} at 50" for p in (.999, .99, .95)) + ".", 760, 322, s)


def figure():
    rng = lambda key, name, first: (f'<div class="ph3-sl"><label for="ph3-{key}"><span>{name}</span><output id="ph3-{key}-o" for="ph3-{key}">{first}</output></label>'
                                    f'<input type="range" id="ph3-{key}" min="0" max="{PICK["top"]}" step="1" value="0"></div>')
    return f"""<figure class="ph-fig ph3" id="ph3">
<div class="ph-box">
<div class="ph-stagebox" id="ph3-stage"><canvas role="img" aria-label="A generic robot arm picks metal parts from a tray and places them on a second tray. Picks fail more often as the light, the oil and the part positions move away from demo conditions."></canvas>
<p class="ph-nogl" id="ph3-nogl" hidden>This browser cannot show the 3D cell. The controls below still update the numbers.</p>
<span class="ph3-chip" id="ph3-chip" aria-hidden="true">Picking</span><span class="ph3-warn">Illustration of the pattern, not a measurement</span></div>
<div class="ph-panel">
<div class="ph-row" role="group" aria-label="How the robot was trained"><span class="ph3-lab">Trained on</span>
<button type="button" class="ph-btn" data-t="one" aria-pressed="true">One perfect simulation</button><button type="button" class="ph-btn" data-t="varied" aria-pressed="false">Varied simulation</button></div>
<div class="ph-row" role="group" aria-label="Where the robot is working"><span class="ph3-lab">Conditions</span>
<button type="button" class="ph-btn" data-c="demo" aria-pressed="true">Demo day</button><button type="button" class="ph-btn" data-c="night" aria-pressed="false">Your floor, evening shift</button></div>
<div class="ph3-sls">{rng("light", "Light", "As in the demo")}{rng("oil", "Oil on parts", "Dry")}{rng("pos", "Part position error", "0 mm")}</div>
<div class="ph-cells"><div class="ph-cell key"><span class="k">Success rate per pick</span><strong id="ph3-rate">{pc(pick("one", 0, 0, 0), 1)}</strong></div>
<div class="ph-cell"><span class="k">Misses in {SHIFT_MIN} picks</span><strong id="ph3-miss">{SHIFT_MIN * (1 - pick("one", 0, 0, 0)):.0f}</strong></div>
<div class="ph-cell"><span class="k">Chance of 20 clean picks</span><strong id="ph3-20">{pc(M.task(pick("one", 0, 0, 0), 20))}</strong></div></div>
<div class="ph3-last"><span class="ph3-lab" id="ph3-lastlab">Latest picks</span><span id="ph3-dots" class="ph3-dots" aria-hidden="true"></span></div>
<p class="ph-say" id="ph3-say" aria-live="polite"></p>
</div></div>
<figcaption>Figure 1. One pick cell under changing conditions. Success rate = starting rate × (1 − light loss) × (1 − oil loss) × (1 − position loss), with each loss growing in proportion to its slider. We chose the constants to show the pattern; they were not measured on any robot.</figcaption>
<script type="application/json" id="ph3-data">{json.dumps(PICK, separators=(",", ":"))}</script>
</figure>"""


def body():
    d1, n1, nv = pick("one", 0, 0, 0), pick("one", **PICK["night"]), pick("varied", **PICK["night"])
    c = lambda p, n: pc(M.task(p, n))
    rows = "".join(f'<tr><td class="num">{n:,}</td><td class="num">{pc(bound(n), 1)}</td><td>About 1 in {int(float(f"{1 / bound(n):.2g}")):,}</td><td>{t}</td></tr>' for n, t in (
        (20, "A demo"), (60, "One hour"), (300, "Most of a shift"), (3000, f"{3000 / 60 / 16:.0f} days on two shifts")))
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys3.css">
<p>Picture a demo. A robot arm at the supplier's showroom picks steel blanks from a tray and sets them in a fixture, 20 times, without a miss. Three months later the same arm stands in a 45-person metal shop in Vancouver. The blanks now carry a film of oil. Evening sun comes through the bay door. The tray sits a finger's width from where it sat yesterday. The arm closes on air, tries again, and waits for someone to help.</p>
<p>The demo was honest. It answered a small question: can this robot do this task here, today? You need to know whether it can do your task, on your floor, on a bad day. This article explains why the two answers differ, then gives you a site acceptance test with pass and fail numbers that you can put in a purchase order.</p>

<h2>Why robots practise in simulation</h2>
<p>Practice on real machines is slow, breaks things and needs a person to reset the scene. In a simulator, thousands of copies of a robot can practise at once, at any hour, and a dropped part costs nothing. {P.link(2)} explains how that practice becomes a learned policy, the trained model that decides each movement.</p>
<p>The simulator also supplies synthetic data: computer-made pictures and sensor readings, each already labelled with the right answer.</p>
<p>The catch is that the policy becomes expert at the simulator. Wherever the simulator is wrong, the policy has learned the wrong thing with complete confidence. The drop in performance from simulation to site is called the <strong>sim-to-real gap</strong>.</p>

<h2>What the simulator gets wrong in a fabrication shop</h2>
<p>A fabrication shop is a hard place to simulate, because so much depends on surfaces touching and on light bouncing off metal. Table 1 lists six differences to look for.</p>
{P.cap(1, "Where a simulated cell and a fabrication shop part ways")}
<table>
<tr><th>What differs</th><th>In the simulator</th><th>On your floor</th><th>What you see</th></tr>
<tr><td>Friction</td><td>One value for steel on rubber</td><td>Dry, oily, dusty and galvanized parts in one shift</td><td>Parts slip during the lift</td></tr>
<tr><td>Contact</td><td>Clean edges, stiff bodies</td><td>Burrs, bowed blanks, two sheets stuck together</td><td>Jams, double picks, parts that will not seat</td></tr>
<tr><td>Lighting</td><td>Steady and even</td><td>Sun through the bay door, welding flash, a dead lamp</td><td>Fine at noon, poor at 7 p.m.</td></tr>
<tr><td>Reflective metal</td><td>Every surface is visible</td><td>Bright steel and aluminium leave holes in the 3D image</td><td>The arm reaches beside the part</td></tr>
<tr><td>Delays</td><td>Camera, computer and arm act at once</td><td>Each adds a short lag</td><td>Overshoot, worse at speed</td></tr>
<tr><td>Wear</td><td>The robot is always new</td><td>Worn finger pads, joint play, a bumped camera bracket</td><td>Slow decline over weeks</td></tr>
</table>
<p>The reflective metal problem is well documented. Researchers who picked steel parts from bins found that shine left their depth images with large gaps.{P.cite("p3_steel")} Glossy and dark surfaces trouble industrial depth cameras in general.{P.cite("p3_robi")} If your parts are bright, ask to see the camera's raw depth image of <em>your</em> part under <em>your</em> lights. It tells you more than a video.</p>

<h2>Try it: move the cell from demo day to your floor</h2>
<p>In Figure 1, the robot trained on one perfect simulation looks slightly better on demo day. Change the conditions and the order reverses. With evening light, some oil and a {PICK["night"]["pos"] * 5} mm position error, its illustrated success rate falls from {pc(d1, 1)} to {pc(n1)}, while the robot trained on varied simulation holds at {pc(nv)}.</p>
{figure()}
<p>A perfect demo cannot tell you which kind of robot you are looking at. Even the better one still misses {round(100 * (1 - nv))} picks in 100 here, too many to leave alone.</p>

<h2>How suppliers narrow the gap</h2>
<p>There are three methods, and they work best together.</p>
<ol>
<li><strong>Vary the simulation.</strong> Change the friction, light, colours, weights and camera position at every practice run, so that your floor looks like one more variation. The trade name is domain randomization. Too little variation misses your conditions; too much gives a robot that is cautious and mediocre everywhere.</li>
<li><strong>Match the simulation to the robot.</strong> Measure the real arm's delays, joint play and gripper force, and put those numbers in the simulator. Engineers call it system identification.</li>
<li><strong>Add real data from your site.</strong> Record the robot handling your parts in your building, including mistakes and recoveries, and train on that.</li>
</ol>
<p>The first method helps a great deal and still falls short. A 2026 study ran more than 10,000 real-world trials of policies trained in simulation. {P.ev("research", "authors")} On the task that gained most, pressing a bell, real success was 2.7% after training on a clean simulation and 49.7% after varying everything the authors tested. The other four tasks ended between 11.5% and 63.1%. Table height and camera position mattered most; lighting on its own mattered less.{P.cite("p3_vla")} (The badge shows how far along a claim is and who makes it; {P.link(7)} explains the scale.)</p>
<p>Real data closes more of the distance. In a 2019 grasping study, a robot that had never practised on real objects succeeded 70% of the time. After 5,000 real grasps the figure was 91%.{P.cite("p3_rcan")} Both studies are laboratory work with research robots, so read them for the direction and not as a forecast for your cell. Our paper on {P.journal("j1", "the foundations of Physical AI and the sim-to-real gap")} compares these methods in depth.</p>
<p>So ask each supplier which conditions they varied, over what range, and how many hours of real data from your site are in the price.</p>

<h2>Long tasks multiply small misses</h2>
<p>A task is a chain of steps: find the part, reach, grip, lift, turn, seat, release. If each step works 99% of the time and nothing catches a miss, a 10-step task finishes {c(.99, 10)} of the time. A 50-step task finishes only {c(.99, 50)} of the time. Raise each step to 99.9% and the figures become {c(.999, 10)} and {c(.999, 50)}.</p>
{P.fig(fig_chain(), 2, "Small per-step losses compound over a long task. The curves assume that steps fail independently and that no miss is retried.")}
<p>This is why a supplier can quote a very good grasp rate while your operator still walks over several times a shift. Ask for the success rate of the complete cycle, from the first reach to the part seated in the fixture. Prefer short tasks with a check between them. A sensor that confirms the part is in the gripper turns a failed cycle into a second try.</p>

<h2>Why 20 clean cycles prove little</h2>
<p>Suppose the robot really fails one time in ten. It would still get through 20 cycles without a miss about {pc(M.task(.9, 20))} of the time, or roughly one demo in {round(1 / M.task(.9, 20))}. After 20 clean cycles, the true failure rate could be as high as {pc(bound(20), 1)}, at the usual 95% confidence.</p>
<p>A shortcut called the rule of three covers longer runs. If you see no failures in <em>n</em> cycles, and <em>n</em> is more than 30, you can be 95% confident that the true failure rate is no higher than about 3 divided by <em>n</em>.{P.cite("p3_three")} To support a claim of one failure in 100, you need about {M.trials(.01):.0f} clean cycles. For one in 1,000, you need about {M.trials(.001):,.0f}.</p>
{P.cap(2, "What a run without a single failure supports, at 95% confidence and one cycle a minute")}
<table>
<tr><th class="num">Clean cycles</th><th class="num">Failure rate could still be</th><th>In plain terms</th><th>Time to run</th></tr>
{rows}
</table>
<p>One failure does not end the test. To support the same 1% limit you need {need(.01, 0)} cycles with no failure, {need(.01, 1)} with one, {need(.01, 2)} with two, or {need(.01, 3)} with three. Choose the length before you start. If you keep extending after a failure, confidence slips from 95% to a little over 90%.</p>
<p>The arithmetic only covers the conditions you tested. Three hundred clean cycles at noon with dry parts say nothing about oily parts at 7 p.m.</p>

<h2>A site acceptance test for the example shop</h2>
<p>The example shop runs two {M.SHOP["hours_per_shift"]}-hour shifts. Assume the robot loads blanks at about one cycle a minute and the owner wants no more than one failed cycle in 100. The test below takes about a week. Count a cycle as failed if the part ends up dropped, damaged or badly seated, or if a person has to step in to finish it. A missed grip that the robot retries by itself is not a failure. Planned loading between batches is not a failure either, but its minutes count in stage 6.</p>
{P.cap(3, "Site acceptance test for a part-loading robot (example shop)")}
<table>
<tr><th>Stage</th><th>What you run</th><th>Pass</th><th>Fail</th></tr>
<tr><td><strong>1. Repeat the demo</strong></td><td>20 cycles on your floor, with the supplier's parts</td><td>20 clean</td><td>Any miss: the installation is not ready</td></tr>
<tr><td><strong>2. Your worst parts</strong></td><td>{BLOCK} cycles: oily, bowed, burred and bright, straight from the process</td><td>{BLOCK} clean (supports a failure rate of {pc(.05)} or less for this condition)</td><td>One failure: extend to {need(.05, 1)} cycles (about {pc(1 - two_stage(.05))} confidence). Two: stop and fix</td></tr>
<tr><td><strong>3. Your worst light</strong></td><td>{BLOCK} cycles at the hour you know is bad, bay door open, welder running</td><td>Same rule</td><td>Same rule</td></tr>
<tr><td><strong>4. Your sloppiest setup</strong></td><td>{BLOCK} cycles, tray placed by hand, moved between batches</td><td>Same rule</td><td>Same rule</td></tr>
<tr><td><strong>5. Two full shifts</strong></td><td>{RUN} cycles over one day and evening, across the shift change, run by your people</td><td>{MAXF} failed cycles or fewer (supports {pc(.01)} or less)</td><td>{MAXF + 1} or more</td></tr>
<tr><td><strong>6. Help needed</strong></td><td>Time every intervention in stage 5</td><td>{SHARE * TWO:.0f} minutes or less in {TWO} (intervention share of {pc(SHARE)})</td><td>Above {SHARE * TWO:.0f} minutes</td></tr>
<tr><td><strong>7. Bad morning</strong></td><td>Power off, camera bracket nudged and reset, restart by the evening operator</td><td>Running within 30 minutes, no call to the supplier</td><td>Supplier has to step in</td></tr>
</table>
<p>The failure counts in stages 2 to 5 come from the statistics above. The robot has to beat the limit to pass comfortably: one that fails once in 500 cycles passes stage 5 about {pc(cdf(MAXF, RUN, 1 / 500))} of the time. The {pc(SHARE)} share and the 30 minutes are our starting points; set yours to suit the job. An <strong>intervention</strong> is any time a person has to help, and the intervention share is the part of a person's time spent helping while the robot runs. {P.link(9)} shows how strongly that share moves the payback.</p>
<p>Three rules keep the test fair:</p>
<ul>
<li><strong>Your people run it.</strong> The supplier may watch from stage 5 onward, and hands-on help counts as an intervention.</li>
<li><strong>Nothing changes during a stage.</strong> A software update, a new lamp or a retrained model restarts that stage.</li>
<li><strong>The test comes back.</strong> Repeat stages 2 to 4 after every model update and for each new part family.</li>
</ul>
<p>This is a test of whether the robot does the job. It does not show that the robot is safe. The risk assessment and the protective stops must be in place before stage 1, and they must not depend on the learned policy. {P.link(8)} covers that, and {P.journal("j3", "our paper on safety, reliability and economics")} explains why no practical number of trials can prove a safety function.</p>

<h2>Make the floor easier</h2>
<p>You can close part of the gap yourself, often faster than the supplier can. Shade the bay door or put a hood and a fixed lamp over the pick point. Bolt down the camera bracket and the table, and mark both so that a shift is easy to see. Add tray stops. Wipe or drain the parts before the pick. Put finger pads on the maintenance list. Write the limits down as the robot's <strong>operating domain</strong>: the parts, places, lighting, speeds and people it is meant for.</p>
<p>If the job only works once every part is clean, identical and precisely placed, a fixed program may do it with less trouble ({P.link(4)} helps you judge). If a supplier will not accept a test on your site with your parts, waiting is the sensible choice.</p>

<h2>What to do this month</h2>
<ol>
<li><strong>Collect your 20 worst parts.</strong> Oily, bent, bright, mislabelled. Tag them and keep them as the test set.</li>
<li><strong>Photograph the pick point</strong> every two hours across both shifts, from where the camera would sit.</li>
<li><strong>Write down one number:</strong> the most failed cycles in 100 that you could live with. Divide 300 by it to get the clean cycles you need to see.</li>
<li><strong>Edit Table 3</strong> for your task and send it with the request for quotation, before anyone books a demo.</li>
<li><strong>Take your parts to the next demo.</strong> Ask to switch off a light and move the tray, then watch what happens.</li>
</ol>
{P.takeaway(f"A demo shows that a robot can do a task. Twenty clean cycles still allow a failure rate of about {pc(bound(20))}. Test with your worst parts, your worst light and your own shift change, count every time someone helps, and agree on the pass and fail numbers before you pay.")}
{P.series_list(3)}
@@SOURCES@@
{P.NOTE}
{P.js3d("phys3")}"""
