"""Physical AI series, Part 8: safety, standards and cybersecurity before you buy. Interactive checklist: assets/js/phys8.js (reads the items from this markup)."""
import html
import pcommon as P, pmodel as M  # noqa

SOURCES = {
 "p8_a3": ("Association for Advancing Automation: Updated ISO 10218, major advancements in industrial robot safety standards now available (February 2025)", "https://www.automate.org/robotics/news/updated-iso-10218-major-advancements-in-industrial-robot-safety-standards-now-available/anc"),
 "p8_csa": ("CSA Z434:26, Industrial robots, robot applications, and robot cells (fourth edition), ANSI Webstore listing", "https://webstore.ansi.org/standards/csa/csaz4342026"),
 "p8_ohsr": ("BC Occupational Health and Safety Regulation, B.C. Reg. 296/97, sections 4.4, 10.2, 10.3, 12.2 and 12.83 (consolidation current to November 16, 2026)", "https://www.bclaws.gov.bc.ca/civix/document/id/crbc/crbc/296_97_multi"),
 "p8_guide": ("WorkSafeBC: OHS Guidelines Part 12, G12.83 Industrial robots (issued October 28, 2019)", "https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-guidelines/guidelines-part-12"),
 "p8_act": ("BC Workers Compensation Act, sections 13, 21 and 26 (current to December 15, 2026)", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/19001_02"),
 "p8_cve": ("CVE-2025-2894: Unitree Go1 backdoor control channel (published March 2025)", "https://www.cve.org/CVERecord?id=CVE-2025-2894"),
 "p8_oipc": ("Office of the Information and Privacy Commissioner for BC: Employee Privacy Rights (November 2017)", "https://oipc.bc.ca/guidance-documents/2098"),
}
META = dict(desc="What must be true before a learning robot runs near your people: the safety layer, ISO 10218, CSA Z434, BC duties, cybersecurity and a checklist.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["physical AI", "robot safety", "ISO 10218", "CSA Z434", "WorkSafeBC", "cybersecurity", "risk assessment", "small manufacturers"],
            related=[3, 7, 9], journal=["j3"])


def separation(vh=1.6, vr=1.0, tr=0.1, ts=0.3, ss=0.15, cz=0.20):
    """Protective separation distance, journal Vol. 105 Issue 3, Eq. 2 (metres). Illustration only."""
    return vh * (tr + ts) + vr * tr + ss + cz


# (group, [(critical, statement, who answers, question)])
CHECK = [
 ("Safety", [
  (1, "A qualified person has written a risk assessment for this task, at this site, with this tool and part.", "you", "Who is the qualified person, and when will the written risk assessment for our site be finished?"),
  (1, "Every function that protects people works without the learned model.", "vendor", "List each function that protects people and its safety rating. Which of them use the learned model in any way?"),
  (1, "Stopping time and distance have been measured with our heaviest load at our top speed.", "vendor", "What are the measured stopping time and distance at our maximum load and speed, and who measured them?"),
 ]),
 ("Standards", [
  (1, "The supplier has named, in writing, the standards and editions the robot and the finished application meet.", "vendor", "Which standards, which editions, and which documents prove it for the robot and for the finished application?"),
  (1, "We have confirmed what our provincial regulator accepts for this machine.", "you", "Ask your regulator (in BC, WorkSafeBC) which edition of CSA Z434 it accepts and what applies if the robot is mobile."),
  (1, "The robot stays upright with its power cut, or nobody can enter the area it could fall into.", "vendor", "What happens when power is cut mid-task, with a load? How large is the area it could fall into?"),
 ]),
 ("Security", [
  (1, "The protective functions still work with the network cable pulled, and cannot be changed remotely.", "vendor", "Will you pull the network connection during acceptance and show every protective function? Who can change safety settings, and from where?"),
  (1, "Vendor remote access is off until we turn it on, uses named accounts, and cannot start motion.", "vendor", "How does remote access work, who holds accounts, is each session logged, and can a remote user move the robot?"),
  (0, "We know which images leave the site, who sees them and when they are deleted, and staff have been told.", "vendor", "What do the cameras record, where is it stored, for how long, who sees it, and is it used for training?"),
 ]),
 ("People and change", [
  (1, "Lockout, restart and freeing a stuck robot or person are written down, and each shift is trained.", "you", "Who writes the lockout, restart and rescue steps, and who trains each shift?"),
  (1, "No model or software update runs near people until we approve it and it has been tested here.", "vendor", "Can we refuse, delay and roll back an update? What do you retest after a new model version?"),
  (0, "The contract says who is responsible for each piece, and one named person owns the robot here.", "you", "Who owns the robot on site, and does the contract name a responsible party for every row of Table 3?"),
 ]),
]
N_ITEMS = sum(len(g[1]) for g in CHECK); N_CRIT = sum(i[0] for g in CHECK for i in g[1])


def arr(pts, col=P.NAVY):
    """Right-angle connector; the line stops at the middle of the arrowhead's flat back."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]; dx = (x2 > x1) - (x2 < x1); dy = (y2 > y1) - (y2 < y1); L, H = 9, 4.5
    bx, by = x2 - dx * L, y2 - dy * L; line = pts[:-1] + [(bx, by)]
    return (f'<polyline points="{" ".join(f"{a},{b}" for a, b in line)}" fill="none" stroke="{col}" stroke-width="1.8"/>'
            f'<path d="M{x2},{y2} L{bx - dy * H},{by - dx * H} L{bx + dy * H},{by + dx * H} z" fill="{col}"/>')


def fig_layers():
    b, t = P.box, P.txt
    s = f'<rect x="6" y="6" width="748" height="348" rx="14" fill="#F3F8EC" stroke="{P.GREEND}" stroke-width="2.5"/>'
    s += t(24, 34, "Safety layer: conventional, safety-rated, rarely changed", fill=P.GREEND, fs=15, bold=True)
    s += f'<rect x="24" y="54" width="354" height="130" rx="10" fill="#FFF7EA" stroke="{P.ORANGE}" stroke-width="2" stroke-dasharray="7 5"/>'
    s += t(40, 78, "Learned layer: can be wrong, can be updated", fill="#7A4705", fs=14, bold=True)
    s += b(40, 96, 128, 66, ["Cameras and", "task sensors"], fill="#fff", stroke=P.ORANGE)
    s += b(214, 96, 148, 66, ["Learned policy", "proposes a move"], fill="#fff", stroke=P.ORANGE)
    s += b(428, 96, 144, 66, ["Safety limits:", "speed, force, area"], fill="#fff", stroke=P.GREEND)
    s += b(622, 96, 114, 66, ["Robot moves"], fill=P.NAVY, stroke=P.NAVY, tc="#fff")
    s += b(40, 256, 190, 66, ["Separate safety sensors:", "scanner, gate, E-stop"], fill="#fff", stroke=P.GREEND)
    s += b(428, 256, 144, 66, ["Safety controller"], fill="#fff", stroke=P.GREEND)
    s += b(622, 256, 114, 66, ["Protective", "stop"], fill="#fff", stroke=P.RED, tc=P.RED)
    s += arr([(168, 129), (214, 129)]) + arr([(362, 129), (428, 129)]) + arr([(572, 129), (622, 129)])
    s += arr([(230, 289), (428, 289)], P.GREEND) + arr([(500, 256), (500, 162)], P.GREEND) + arr([(572, 289), (622, 289)], P.RED) + arr([(679, 256), (679, 162)], P.RED)
    s += t(329, 280, "is anyone too close?", "middle", P.GREEND, 13) + t(490, 214, "sets the limits", "end", P.GREEND, 13) + t(669, 214, "ends motion", "end", P.RED, 13)
    return P.svg("A learned layer sits inside a safety layer. Cameras feed the learned policy, which proposes a move. Safety limits check the move before the robot acts. Separate safety sensors feed a safety controller, which sets the limits and can trigger a protective stop.", 760, 360, s)


def checklist():
    out, k = "", 0
    for g, items in CHECK:
        out += f'<section class="ph8-group"><h4>{g}</h4>'
        for crit, st, to, q in items:
            k += 1
            opts = "".join(f'<label><input type="radio" name="ph8-q{k}" value="{v}"><span>{l}</span></label>' for v, l in (("yes", "Yes"), ("no", "Not yet"), ("dk", "Don&#39;t know")))
            out += (f'<fieldset class="ph8-item" data-crit="{crit}" data-to="{to}" data-q="{html.escape(q, quote=True)}"><legend><b>{k}.</b> <span class="ph8-st">{st}</span>'
                    f'{" <em>Critical</em>" if crit else ""}</legend><div class="ph8-opts">{opts}</div></fieldset>')
        out += "</section>"
    return f"""<figure class="ph-fig ph8" id="ph8"><div class="oee-calc">
<h3>Can this robot run near our people?</h3>
<p class="oee-hint">Answer for one robot, one task and one site. Answer Yes only if you have seen it in writing. Nothing you enter leaves this page.</p>
<div class="ph8-list">{out}</div>
<div class="ph8-result" id="ph8-result" data-state="stop"><div aria-live="polite"><p class="ph8-verdict" id="ph8-verdict">Do not run it near people yet</p>
<p class="ph8-why" id="ph8-why">All {N_CRIT} critical items must be Yes. An unanswered item counts as open.</p></div>
<div id="ph8-qs" class="ph8-qs"></div>
<div class="ph8-acts"><button type="button" id="ph8-copy">Copy the questions</button><button type="button" id="ph8-print">Print the checklist</button><button type="button" id="ph8-reset">Start again</button><span id="ph8-msg" role="status"></span></div></div>
</div><figcaption>Figure 2. Pre-purchase checklist. There is no score: one open critical item holds the result at &ldquo;do not run it near people yet&rdquo;. It prepares you for the qualified person&rsquo;s risk assessment and does not replace it.</figcaption></figure>"""


def body():
    d0, d1 = separation(), separation(ts=0.6, ss=0.30)
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys8.css">
<p>At the demonstration, someone steps in front of the robot and it stops. The salesperson smiles. Ask one question before you smile back: <strong>what made it stop?</strong> If the answer is &ldquo;the AI saw him&rdquo;, you have watched a trained model make a good guess. If the answer is &ldquo;a safety scanner tripped a protective stop&rdquo;, you have watched a safety function.</p>
<p>This article gives you what you need to tell those two apart, to know which rules apply in Canada in December 2026, and to decide whether a robot that learns may run near your people yet. A qualified person must still do the risk assessment for your site.</p>

<h2>The rule: the learned model never keeps people safe</h2>
<p>A learned policy, the trained model that decides each movement, can be right almost every time and still be wrong with full confidence when the lighting, the part or the clothing is new. A safety function has to meet a far stricter standard of failure, and someone has to be able to prove it. {P.journal("j3", "Our journal paper on safety and reliability")} works through the numbers.</p>
<p>So the learned model works inside a conventional safety layer. It proposes a move. Ordinary safety-rated parts cap the speed, force and working area, watch for people with their own sensors, and stop the machine.</p>
{P.fig(fig_layers(), 1, "The learned layer sits inside the safety layer. Nothing that protects people takes its signal from the learned model.")}
<p>A camera that recognizes people is still useful. It can slow the robot early and avoid nuisance stops. Give it no credit in the risk assessment unless the supplier can show that it is a safety-rated device.</p>

<h2>What can hurt someone in a shop</h2>
<p>The physical hazards are familiar from any powered machine. A learned policy adds moves that nobody has seen before.</p>
{P.cap(1, "Hazards to raise with the qualified person")}
<table><tr><th>Hazard</th><th>In a fabrication shop</th><th>What protects people</th></tr>
<tr><td>Crushing or trapping</td><td>A hand between the gripper and a press-brake table</td><td>Guarding, clearance, force limits, a way to free the person</td></tr>
<tr><td>Impact</td><td>An arm swings on a path it did not use yesterday</td><td>Limits on speed and area, separation from people, protective stop</td></tr>
<tr><td>The tool or the part</td><td>A sheared edge at face height, a hot weldment, a dropped bracket</td><td>Assessing the part as well as the arm; grip that holds when power is lost</td></tr>
<tr><td>Falling over</td><td>A walking robot loses its balance or its power</td><td>An area kept clear of people</td></tr>
<tr><td>Unexpected restart</td><td>Someone clears a jam and the robot resumes</td><td>Lockout, and a deliberate restart from outside the area</td></tr></table>
<p>Stopping distance deserves your own attention because it changes with load and speed. In the journal paper&rsquo;s example, a person walks at 1.6&nbsp;m/s, the arm moves at 1.0&nbsp;m/s, the system reacts in 0.1&nbsp;s and the robot takes 0.3&nbsp;s to stop. With its allowances, the separation needed is {d0:.2f}&nbsp;m. Double the stopping time to 0.6&nbsp;s, and with it the distance the arm travels while braking, and it becomes {d1:.2f}&nbsp;m. <strong>These figures are an illustration and never a design value.</strong> Your distance comes from measurements on your machine, by the person doing the assessment.</p>

<h2>What the standards say now</h2>
<p>ISO 10218 is the main safety standard for industrial robots, and both parts were reissued in 2025. Part 1 covers the robot{P.cite("iso1")} and Part 2 covers the finished application and cell.{P.cite("iso2")} The Association for Advancing Automation, the North American industry group, lists the main changes: functional safety requirements are spelled out, the once-separate guidance on collaborative work (ISO/TS 15066) is consolidated into the standard, new robot classes are defined, and cybersecurity is included where it affects safety.{P.cite("p8_a3")}</p>
<p>The useful habit is to say <strong>collaborative application</strong>, never &ldquo;collaborative robot&rdquo;. A gentle arm holding a sharp blank is not a gentle application. A maker can design an arm with force limits, but only the finished job, with your tool, part, speed and people, can be judged safe to share a space with.</p>
<p>Canada has its own edition. CSA Z434:26 adopts both 2025 ISO parts with Canadian deviations and replaces the 2014 edition.{P.cite("p8_csa")} Ask for the CSA edition by name, because a robot documented only to ISO may miss those deviations.</p>
{P.cap(2, "Where each document stands, December 2026")}
<table><tr><th>Document</th><th>Covers</th><th>Status</th></tr>
<tr><td class="nw">ISO 10218-1:2025</td><td>The industrial robot as supplied</td><td>Published</td></tr>
<tr><td class="nw">ISO 10218-2:2025</td><td>The application and the cell</td><td>Published</td></tr>
<tr><td class="nw">CSA Z434:26</td><td>Both of the above, for Canada</td><td>Published, fourth edition</td></tr>
<tr><td class="nw">ISO/CD 25785-1</td><td>Robots that must balance to stay up, on legs or wheels</td><td>Committee draft, not a standard</td></tr></table>
<p>The last row matters if you are looking at a humanoid or a four-legged robot. The comment period on the committee draft closed on July&nbsp;8, 2026. It covers the robot only, and a second part on installing one is still to be written.{P.cite("iso25785")} A vendor who says a walking robot &ldquo;meets ISO 25785&rdquo; is claiming conformity to something that has not been published. The safe default is to keep people out of the area where it could fall. A published standard alone will not change that; your risk assessment decides.</p>

<h2>Your duties in BC, and elsewhere</h2>
<p>The robot does not move responsibility away from you. In BC, the employer must ensure the health and safety of its workers, and of other workers present where its work is carried out. Suppliers have duties too: whoever makes, sells, leases or installs the machine must ensure it is safe when used as directed.{P.cite("p8_act")}</p>
<p>Robots have their own line in the Occupational Health and Safety Regulation. Section 12.83 requires a robot system to be installed, safeguarded, maintained, tested, used and programmed, and its workers trained, to a named standard. The surprise is the edition: the text still names the 1994 version of CSA Z434, or a 1992 American one. Section 4.4 lets you use another standard that WorkSafeBC accepts.{P.cite("p8_ohsr")} Its published guideline accepts the 2014 edition{P.cite("p8_guide")}, and when we checked in December 2026 it did not mention the 2026 one.</p>
<p>Acceptance is WorkSafeBC&rsquo;s decision. <strong>Ask them before you sign</strong>, and keep the reply. Ask as well how they view a mobile or walking robot, since the standards named in section 12.83 date from the 1990s.</p>
<p>Two general rules also apply. Machinery must have safeguards that keep workers away from hazardous points, and equipment must be secured and its energy sources locked out before maintenance, and also before production work, such as clearing a jam, where guarding does not protect the worker.{P.cite("p8_ohsr")} Pressing pause on a tablet is not lockout. Other provinces and territories have their own regulations and may name other editions, so check with your own regulator.</p>

<h2>A new model is a new machine</h2>
<p>A conventional robot does on Monday what it did on Friday. A robot that learns may get a new model overnight, and with it new behaviour, while looking exactly the same. Treat every model or software update as a change:</p>
<ol><li>The vendor tells you what changed and why. Nothing installs by itself.</li>
<li>You approve it, and you can go back to the previous version.</li>
<li>With people out of the area, someone repeats the acceptance tests ({P.link(3)} shows how many cycles that takes).</li>
<li>A qualified person confirms that the safety layer, and what it assumes about speed, load and reach, has not changed. If it has, the risk assessment is reopened.</li></ol>
<p>A new part, gripper or floor layout gets the same treatment. Our guide to {'<a href="management-of-change-for-small-plants.html">management of change for small plants</a>'} has a one-page form you can use.</p>

<h2>A networked robot is a computer that can hit someone</h2>
<p>Most learning robots connect to a cloud service for updates, support or remote help. Each link is a way in. One public example: a vulnerability record published in 2025 describes an undocumented remote-access channel in a version of the Unitree Go1, a consumer-level four-legged robot. The manufacturer, or anyone holding the right key, could take complete control. It was rated medium severity.{P.cite("p8_cve")} Ask about every remote path before the robot is on your network.</p>
<p>Put the robot on its own network segment, away from the office and accounting systems. Change the default passwords. Keep vendor access off until you switch it on for a named person and a known reason. Above all, test that the protective functions work with the network unplugged. The {'<a href="cybersecurity-for-small-businesses-tips-and-best-practices.html">baseline controls in our cybersecurity guide</a>'} cover the rest.</p>
<p>The cameras also record your staff. BC&rsquo;s privacy commissioner says private employers must tell employees that personal information is being collected and why, and sets a high bar for video surveillance of employees.{P.cite("p8_oipc")} Find out whether images leave the site, whether people can be blurred, and whether the vendor trains on them. Tell your staff before the robot arrives, and do not use its cameras to watch how they work.</p>

<h2>Who is responsible for what</h2>
<p>Gaps appear when each party assumes that another has a piece covered. Agree on this table and attach it to the contract. If you install the robot yourself, the integrator&rsquo;s column is yours.</p>
{P.cap(3, "A starting split of responsibilities, to confirm in your contract")}
<table><tr><th>Piece</th><th>Robot maker</th><th>Integrator</th><th>You, the employer</th></tr>
<tr><td>Risk assessment</td><td>For the robot itself</td><td>For the finished application</td><td>Make sure a qualified person does it for your site; act on it</td></tr>
<tr><td>Protective functions</td><td>Supplies ratings and stopping data</td><td>Designs, installs and tests them</td><td>Keep them working; never bypass them</td></tr>
<tr><td>Standards and regulator</td><td>Documents for the robot</td><td>Documents for the application</td><td>Confirm what your regulator accepts</td></tr>
<tr><td>Updates</td><td>Says what changed; allows rollback</td><td>Retests the application</td><td>Approve, record, or refuse</td></tr>
<tr><td>Security and images</td><td>Fixes flaws; discloses data flows</td><td>Sets up the network and accounts</td><td>Control access; inform staff</td></tr>
<tr><td>Training and lockout</td><td>Instructions for safe use</td><td>Site-specific procedures</td><td>Train and supervise every shift</td></tr></table>

<h2>The checklist: near people, or not yet</h2>
<p>Try it now with a robot you have been offered. Of the {N_ITEMS} items, {N_CRIT} are critical. Eleven good answers do not make up for one missing critical item, so the tool gives no score. Your open questions collect at the bottom, ready to send.</p>
{checklist()}

<h2>What to do this month</h2>
<ol><li>Ask your vendor what makes the robot stop for a person, and which part of that is safety-rated. Get it in writing.</li>
<li>Find the qualified person who will do the risk assessment, before you choose the robot.</li>
<li>Write to your regulator about the edition it accepts for your machine.</li>
<li>Bring in your joint health and safety committee or worker representative.</li>
<li>Add update approval, rollback and remote access terms to the draft contract.</li></ol>
<p>If a critical item stays open, waiting is the right answer. You can still trial the robot in a guarded area with nobody inside. {P.link(9)} sets out a 90-day pilot with go and no-go gates.</p>
{P.takeaway("Let the learned model do the work, and let a conventional, tested safety layer protect the people. If the supplier cannot show you that layer in writing, or one critical item is still open, keep the robot away from your staff.")}
{P.series_list(8)}
@@SOURCES@@
{P.NOTE}
<script src="../assets/js/phys8.js" defer></script>"""
