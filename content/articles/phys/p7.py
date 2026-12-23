"""Part 7: the evidence. DEPLOY is the one record behind the chart, the panel and the table."""
import html, json
import pcommon as P, pmodel as M
SOURCES = {
 "p7_tc": ("TechCrunch: Toyota hires seven Agility humanoid robots for Canadian factory (February 2026)", "https://techcrunch.com/2026/02/19/toyota-hires-seven-agility-humanoid-robots-for-canadian-factory/"),
 "p7_trr": ("The Robot Report: Agility and GXO Logistics plan expanded deployment of Digit (October 2026)", "https://www.therobotreport.com/agility-gxo-logistics-plan-expanded-deployment-digit-humanoid/"),
 "p7_stow": ("Amazon Robotics: Stow, Robotic Packing of Items into Fabric Pods (arXiv 2505.04572, May 2025)", "https://arxiv.org/abs/2505.04572"),
 "p7_bluejay": ("TechCrunch: Amazon halts Blue Jay robotics project after less than six months (February 18, 2026)", "https://www.techcrunch.com/2026/02/18/amazon-halts-blue-jay-robotics-project-after-less-than-six-months/"),
 "p7_dhl": ("DHL Group: memorandum of understanding with Boston Dynamics (May 13, 2025)", "https://group.dhl.com/en/media-relations/press-releases/2025/dhl-group-signs-mou-with-boston-dynamics-and-accelerates-cross-business-automation-strategy.html"),
 "p7_conagra": ("Conagra Brands poster, Council Bluffs plant, hosted by the U.S. Department of Energy Better Buildings program (May 2026)", "https://betterbuildingssolutioncenter.energy.gov/sites/default/files/2026-05/Summit26-Posters-Plant-PRACTICE-Conagra-R2.pdf"),
 "p7_abinbev": ("Boston Dynamics: case study of the AB InBev brewery in Leuven (page dated February 2025)", "https://bostondynamics.com/case-studies/energy-savings-predictive-maintenance-at-ab-inbevs-largest-european-brewery/"),
 "p7_suncor": ("Suncor: Wins on our autonomous mining journey (August 13, 2026)", "https://www.suncor.com/en-ca/news-and-stories/our-stories/wins-on-our-autonomous-mining-journey"),
}
META = dict(desc="Twelve named Physical AI deployments, what each has published, who says so and what is missing. Plus five questions for any robot claim.",
            cats=["artificial-intelligence", "operational-efficiency"],
            tags=["Physical AI", "Humanoid robots", "Robotics evidence", "Case studies", "Warehouse robots", "Inspection robots", "Canadian manufacturing"],
            related=[3, 9, 5], journal=["j3"])

# ---------- arithmetic used in the text ----------
PARTS_, HRS, CARS, SHIFT = 90000, 1250, 30000, 10
rate = PARTS_ / HRS; sec = 3600 / rate; shifts = HRS / SHIFT; weeks = shifts / 5; months = weeks / (52 / 12)
tgt = 3600 / 84 * 3                                    # target: three parts in an 84-second cycle
OK, UN, DE = 85859, 9311, 4830; assert OK + UN + DE == 100000
speed = 224 / 243
insp = 1800 * 26; per = insp / 150
assert (rate, sec, shifts, weeks) == (72, 50, 125, 25)

TYPES = {"h": ("Humanoid", "Humanoids"), "a": ("Arm", "Arms"), "i": ("Inspection robot", "Inspection"), "v": ("Vehicle", "Vehicles")}
# id, short name, full name, type, Canada, ended, stage, who, task, figure, date, not disclosed, source key
DEPLOY = [
 ("bmw2", "BMW, Figure 02", "BMW Spartanburg, South Carolina: Figure 02", "h", 0, 1, "pilot", "user", "Loading sheet metal for welding",
  f"{PARTS_:,}+ parts in about {HRS:,} hours", "2025", "Interventions, actual cycle time, robot count, cost", "bmwlej"),
 ("bmw3", "BMW, Figure 03", "BMW Spartanburg, South Carolina: Figure 03", "h", 0, 0, "announced", "user", "Sorting loose parts into trolleys",
  "None yet; BMW said it was starting", "June 2026", "Robot count, duration, results", "bmw03"),
 ("leip", "BMW Leipzig, Aeon", "BMW Leipzig, Germany: Hexagon Aeon", "h", 0, 0, "announced", "user", "Battery assembly and component making",
  "None; first test December 2025, pilot planned for summer 2026", "Feb 2026", "Robot count, results, whether the pilot began on time", "bmwlej"),
 ("gxo", "GXO, Digit", "GXO Flowery Branch, Georgia: Digit", "h", 0, 0, "production", "vendor", "Moving totes",
  "100,000 totes; about 98% accuracy while on task", "Sept 2026", "Robots and hours at this site, stops, cost", "digit5"),
 ("tmmc", "Toyota Canada, Digit", "Toyota Motor Manufacturing Canada, Woodstock, Ontario: Digit", "h", 1, 0, "pilot", "user", "Swapping full and empty totes on a tugger",
  "A year of testing and on-site pilot with three robots; contract for seven", "Feb 2026", "Pilot results, price, whether the April start happened", "tmmcams"),
 ("fp", "F&P, Autonomique", "F&P Manufacturing, Tottenham, Ontario: Autonomique", "a", 1, 0, "production", "vendor", "Assembling chassis and suspension parts",
  "No performance figure", "June 2026", "Robot count, output, quality, cost; F&P is not quoted", "fp"),
 ("stow", "Amazon, stowing arms", "Amazon, one unnamed fulfilment centre: stowing arms", "a", 0, 0, "pilot", "user", "Putting mixed items into fabric bins",
  f"500,000+ stows; {OK/1000:.1f}% success in the latest 100,000 tries", "May 2025", "Site, total robots, cost", "p7_stow"),
 ("blue", "Amazon, Blue Jay", "Amazon same-day site, South Carolina: Blue Jay", "a", 0, 1, "pilot", "independent", "Sorting and moving packages",
  "Halted within six months of its unveiling", "Feb 2026", "Throughput and the reason it stopped", "p7_bluejay"),
 ("dhl", "DHL, Stretch", "DHL Supply Chain, several countries: Stretch", "a", 0, 0, "production", "user", "Unloading cartons from trailers",
  "Up to 700 cartons an hour", "May 2025", "Average rate, units in service, cost", "p7_dhl"),
 ("cona", "Conagra, Spot", "Conagra Brands, Council Bluffs, Iowa: Spot", "i", 0, 0, "pilot", "user", "Finding air leaks, steam leaks and hot spots",
  "358 inspections; nine leaks found", "May 2026", "Robot cost, dates, what its 85%-plus success rate measures", "p7_conagra"),
 ("abi", "AB InBev, Spot", "AB InBev, Leuven, Belgium: Spot", "i", 0, 0, "production", "vendor", "Thermal and acoustic rounds on ten packaging lines",
  "About 1,800 inspections a week; nearly 150 anomalies in six months", "2023 results", "Robot count, cost, anything after the first six months", "p7_abinbev"),
 ("sun", "Suncor, haul trucks", "Suncor, Mildred Lake, Alberta: autonomous haul trucks", "v", 1, 0, "production", "user", "Hauling in an oil sands mine",
  "14 or 19 trucks equipped (the page gives both)", "Aug 2026", "Tonnes, cost, safety results, how often people step in", "p7_suncor"),
]
N = len(DEPLOY); cnt = lambda i, v: sum(1 for d in DEPLOY if d[i] == v)
NUM = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 1: "one"}
ICON = {"h": '<circle cx="6" cy="6" r="4.6"/>', "a": '<rect x="1.6" y="1.6" width="8.8" height="8.8"/>', "i": '<path d="M6 .6 11.4 6 6 11.4.6 6z"/>', "v": '<path d="M6 1 11.4 10.8H.6z"/>'}
icon = lambda t: f'<svg class="ph7-i ph7-i-{t}" viewBox="0 0 12 12" width="12" height="12" aria-hidden="true">{ICON[t]}</svg>'
esc = html.escape

def chart():
    src = {**P.SHARED, **SOURCES}
    data = [dict(id=d[0], name=d[2], type=d[3], ca=d[4], badge=P.ev(d[6], d[7], bare=True), task=d[8], fig=d[9], date=d[10], nd=d[11], url=src[d[12]][1], src=src[d[12]][0], end=d[5]) for d in DEPLOY]
    rows = ""
    for w, t in (("independent", "Independent report"), ("user", "Source: the user"), ("vendor", "Source: supplier")):
        cells = ""
        for s in ("announced", "pilot", "production"):
            c = "".join(f'<button type="button" class="ph7-chip" data-id="{d[0]}" aria-pressed="{"true" if d[0] == "bmw2" else "false"}">{icon(d[3])}<span>{esc(d[1])}'
                        f'{"<em>Canada</em>" if d[4] else ""}{"<em>ended</em>" if d[5] else ""}</span></button>' for d in DEPLOY if d[6] == s and d[7] == w)
            cells += f'<div class="ph7-cell">{c or "<span class=ph7-none>none</span>"}</div>'
        rows += f'<div class="ph7-rl">{t}</div>{cells}'
    cols = "".join(f'<div class="ph7-cl">{P.STAGE[s][0]}</div>' for s in ("announced", "pilot", "production"))
    b = "".join(f'<button type="button" class="ph-btn" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{icon(k) if k != "all" else ""}{t}</button>'
                for k, t in [("all", "All types")] + [(k, v[1]) for k, v in TYPES.items()])
    d = data[0]
    return f"""<figure class="ph-fig ph7" id="ph7"><div class="ph-box">
<div class="ph-row ph7-filters" role="group" aria-label="Filter the chart">{b}<button type="button" class="ph-btn" id="ph7-ca" aria-pressed="false">Canada only</button></div>
<div class="ph7-axis">Stronger source is higher. Further along is to the right.</div>
<div class="ph7-grid" role="group" aria-label="Deployments placed by stage across and by strength of source up"><div class="ph7-corner"></div>{cols}{rows}</div>
<div class="ph-panel" aria-live="polite"><div class="ph7-head"><strong id="ph7-name">{esc(d["name"])}</strong> <span id="ph7-badge">{d["badge"]}</span></div>
<div class="ph-cells ph7-facts"><div class="ph-cell"><span class="k">Task</span><span id="ph7-task">{esc(d["task"])}</span></div>
<div class="ph-cell key"><span class="k">Published figure</span><span id="ph7-fig">{esc(d["fig"])}</span></div>
<div class="ph-cell"><span class="k">Date</span><span id="ph7-date">{d["date"]}</span></div>
<div class="ph-cell"><span class="k">Not disclosed</span><span id="ph7-nd">{esc(d["nd"])}</span></div></div>
<p class="ph-say" id="ph7-say">Source: <a id="ph7-src" href="{d["url"]}" target="_blank" rel="noopener">{esc(d["src"])}</a></p></div></div>
<script type="application/json" id="ph7-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
<figcaption>Figure 1. Twelve deployments by stage and by source. Choose one to see its record, or filter by type and by Canada. The same facts are in Table 2.</figcaption></figure>"""

def table():
    r = "".join(f'<tr><td><strong>{esc(d[2])}</strong>{P.cite(d[12])}<br>{P.ev(d[6], d[7], bare=True)}{". Ended." if d[5] else ""}</td><td>{esc(d[8])}</td><td>{esc(d[9])} ({d[10]})</td><td>{esc(d[11])}</td></tr>' for d in DEPLOY)
    return f'<div class="ph7-t"><table><thead><tr><th>Deployment and note</th><th>Task</th><th>Published figure</th><th>Not disclosed</th></tr></thead><tbody>{r}</tbody></table></div>'

def fig2():
    X0, W = 20, 720; s = P.txt(X0, 24, "What happened in 100,000 tries", bold=True, fs=14); x = X0
    for v, c, t in ((OK, P.GREEND, "Stowed"), (UN, P.ORANGE, ""), (DE, P.RED, "")):
        w = W * v / 1e5; s += f'<rect x="{x:.1f}" y="38" width="{w:.1f}" height="40" fill="{c}" stroke="#fff" stroke-width="2"/>'
        if t: s += P.txt(x + 14, 63, f"{t}: {v:,}", fill="#fff", bold=True)
        x += w
    a = X0 + W * (OK + UN / 2) / 1e5
    s += P.txt(a + 33, 98, f"No result: {UN:,}", "end", "#7A4705", 12.5, True) + P.txt(X0 + W, 116, f"Defect (dropped, damaged, other): {DE:,}", "end", P.RED, 12.5, True)
    s += P.txt(X0, 150, "Items stowed per hour, March 2025", bold=True, fs=14)
    for i, (n, v, c) in enumerate((("People", 243, P.NAVY), ("Robots", 224, P.GREEND), ("Design target", 300, "#fff"))):
        y = 164 + i * 32; w = 1.9 * v
        s += P.txt(X0, y + 16, n, fs=13) + f'<rect x="120" y="{y}" width="{w:.0f}" height="22" fill="{c}" stroke="{c if c != "#fff" else P.MUTED}"{" stroke-dasharray=\"5 4\"" if c == "#fff" else ""}/>' + P.txt(120 + w + 10, y + 16, str(v), bold=True)
    return P.svg(f"Two bar charts of Amazon's published stowing results. Of 100,000 tries, {OK:,} succeeded, {UN:,} gave no result and {DE:,} were defects. People stowed 243 items an hour, robots 224, and the design target is 300.", 760, 266, s)

def body():
    c = P.cite; amp = "&amp;"
    return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/phys7.css">
<p>Ninety thousand parts. That is the best-documented result a humanoid robot has produced in a factory, and you will probably see it on a supplier's slide. It is a real number, confirmed by the factory that used the robot. It also came from one task and one pilot that has ended, with no published count of how often a person had to help.</p>
<p>This article reviews {N} named deployments in the same way: what the robot did, who says so and what is missing. By the end you will be able to decide how much weight a claim deserves, and whether any of these cases is close enough to your work to justify a phone call.</p>

<h2>A note with two parts</h2>
<p>Every deployment in this series carries a note that answers two separate questions: how far along is it, and whose information is it? The second matters as much as the first. A supplier can describe a robot as in production and be right, but the supplier also chooses which numbers you see.</p>
{P.cap(1, "The two parts of an evidence note")}
<table><thead><tr><th>Note</th><th>Meaning</th><th>How to treat it</th></tr></thead><tbody>
<tr><td><strong>In production</strong></td><td>Doing routine paid work at a site</td><td>Ask what share of shifts it runs</td></tr>
<tr><td><strong>Pilot</strong></td><td>A real site, for a limited time or scope</td><td>Ask what happened when it ended</td></tr>
<tr><td><strong>Announced</strong></td><td>Signed, planned or just starting</td><td>No evidence of performance yet</td></tr>
<tr><td><strong>Research</strong></td><td>A laboratory result or paper</td><td>Shows what may be possible</td></tr>
<tr><td><strong>Source: an independent report</strong></td><td>A third party measured it, or a journalist reported it first-hand</td><td>Strongest, and rare</td></tr>
<tr><td><strong>Source: the study&rsquo;s authors</strong></td><td>Researchers testing their own method</td><td>Open about method, but not a site and not a check by others</td></tr>
<tr><td><strong>Source: the company using it</strong></td><td>The operating company says so itself</td><td>Good, though companies prefer to publish successes</td></tr>
<tr><td><strong>Source: the supplier</strong></td><td>The supplier says so, or a news story repeats the supplier</td><td>A lead to check</td></tr>
</tbody></table>
<p>The stage is our own reading of the evidence, and three rules keep it honest. A signed contract is never counted as production. When the stage is unclear, the lower one is used. The source half of the note follows who published the evidence, so a customer quoted in a supplier&rsquo;s case study does not make it the customer&rsquo;s.</p>

<h2>Twelve deployments, placed by evidence</h2>
<p>These cases were chosen because a named site and an openable source exist. They are not a random sample, and quiet failures rarely get a press release, so the true picture is likely less flattering than this one.</p>
{chart()}
{P.cap(2, "The same twelve deployments, with what each source leaves out")}
{table()}
<p>Two groups sit near the edge of this series' definition of Physical AI. Suncor does not say how much of its trucks' driving is learned. Inspection robots mostly look and report, a distinction {P.link(6)} takes up. Both are included because they show what longer, larger use looks like.</p>

<h2>What the BMW numbers do and do not say</h2>
<p>Start with the part that appears to conflict. BMW credits the robot with ten months of work; Figure, which built it, counts eleven.{c("bmwlej", "figbmw")} BMW's June 2026 release even carries both, with the longer one attributed to Figure's chief executive.{c("bmw03")} Neither company gives start and end dates, so the gap cannot be settled from outside. "About ten to eleven months" is the fair wording.</p>
<p>The hours tell you more. At ten hours a shift, {HRS:,} hours is {shifts:.0f} shifts, or {weeks:.0f} five-day weeks. That is just under six months, which fits Figure's own account of about six months of daily running after setup and testing.{c("figbmw")} The project lasted ten or eleven months; the steady work filled a little over half of it.</p>
<p>Now divide. {PARTS_:,} parts over {HRS:,} hours is about {rate:.0f} parts an hour, or one every {sec:.0f} seconds. The requirement Figure published was three parts in an 84-second cycle,{c("figbmw")} which would be about {tgt:.0f} parts an hour. Do not read the difference as a failure rate. The hours may include waiting for the line, and both totals are rounded. The useful lesson is that a required cycle time and an average over months are different things, and you need the second one to plan a shift.</p>
<p>Figure 02 was then retired as its successor arrived.{c("figbmw")} BMW then announced a different job for Figure 03, sorting parts for the line.{c("bmw03")} One more fact would help a buyer: Figure set a target of zero interventions per shift and has not said how many occurred.</p>

<h2>What good disclosure looks like</h2>
<p>The most useful document in this review is a paper by Amazon's own robotics group. Amazon built the robot as well as using it, so this is not an outside measurement. Even so, the paper reports its misses.</p>
{P.fig(fig2(), 2, "Amazon's published results for its stowing robots. Source: Amazon Robotics, 2025. The two charts come from different parts of the paper, so do not multiply them together.")}
<p>In the latest 100,000 attempts, about {OK/1000:.0f} in 100 worked. Roughly {UN/1000:.0f} ended with nothing stowed, and about {DE/1000:.0f} caused a defect such as a dropped item. Damage alone was 0.24%.{c("p7_stow")} The robots worked at {speed*100:.0f}% of the human rate, and people still fed them items.{c("p7_stow")} For a small shop the message is practical: a system can be good enough for one of the world's largest warehouse operators and still miss one try in seven. What a miss costs you decides whether that is acceptable.</p>
<p>Compare that with the usual style of claim. Agility says Digit reached 100,000 totes at GXO with about 98% accuracy while on task.{c("digit5")} That phrase leaves out whatever happens off task. The same release gives more than 65,000 operating hours, but for the whole fleet, so you cannot divide one by the other to get a rate. DHL's 700 cartons an hour is likewise a maximum.{c("p7_dhl")}</p>
<p>GXO supplies the missing context itself. Its chief executive said on an August 2026 earnings call that the company had not yet reached a return on humanoids and put it a couple of years away. In October it announced Digit for two more sites all the same.{c("p7_trr")} A company can keep investing in a robot that does not yet pay. A small shop usually cannot.</p>

<h2>What inspection robots found</h2>
<p>Inspection cases publish findings, which are easier to check than speed. At the Leuven brewery, about 1,800 inspections a week for six months would be some {round(insp, -3):,} inspections. Nearly 150 anomalies is therefore about one in every {round(per, -1):.0f}.{c("p7_abinbev")} That arithmetic assumes the weekly rate held from the first day. It still shows why robots suit this work: looking hundreds of times to find one fault is dull for a person.</p>
<p>Conagra's poster needs a closer look. The leaks it found are worth close to US$7,500 a year. A much larger figure, about US$81,000, is an estimate for equipment faults caught early.{c("p7_conagra")} The first can be checked on a meter. The second depends on what you believe would have failed. When a supplier shows you a total, ask for the two kinds of saving separately.</p>

<h2>The Canadian cases</h2>
<p>Canada has {NUM[sum(d[4] for d in DEPLOY)]} cases here and very few numbers. The president of Toyota Motor Manufacturing Canada confirmed the choice of Digit after a year of testing, and the plan was for seven robots from April 2026.{c("tmmcams")} No results from the pilot are public, and this review found no confirmation that the larger group has started. The stage therefore stays at pilot.</p>
<p>F{amp}P is the case closest to a mid-sized manufacturer. Autonomique, which supplies the software, describes it as past the pilot stage and running on a production line. F{amp}P itself is not quoted.{c("fp")} Suncor's page says both 14 and 19 trucks are equipped at Mildred Lake, with 21 more conversions planned by year-end.{c("p7_suncor")} It credits the trucks with better productivity and gives no figure.</p>

<h2>What the evidence adds up to</h2>
<p>Four patterns hold across the {N} cases.</p>
<ul>
<li>The work is narrow. Robots load, move, sort, unload or inspect. None of these sources describes one robot covering a whole job.</li>
<li>The users are mostly large. Amazon designs its own robots. A 45-person shop cannot.</li>
<li>Cost is missing. None of these sources states what the robots cost, although two inspection cases claim a quick return.</li>
<li>Nobody outside has measured the results. {NUM[cnt(7, "user")].capitalize()} cases are confirmed by the user and {NUM[cnt(7, "vendor")]} rest on the vendor. The only independently reported one is about a stop.</li>
</ul>
<p>That one is Amazon's Blue Jay. Business Insider reported in February 2026 that the project had been halted, and Amazon confirmed it to TechCrunch, months after its unveiling. Amazon called it a prototype and said the technology would carry on elsewhere.{c("p7_bluejay")} If a company with that much warehouse experience drops a robot within months, your contract should let you do the same.</p>
<p>So Physical AI has done useful work at real sites, on tasks chosen with care. The public record cannot yet tell you what it would do at yours. That takes a trial on your own parts, designed as {P.link(3)} describes and paid for as {P.link(9)} sets out.</p>

<h2>Five questions to ask about any claim</h2>
<ol>
<li><strong>Who says so, and can I speak to them?</strong> Ask for a contact at the user's site who works on the floor.</li>
<li><strong>What exactly was the task?</strong> Get the parts, weights, positions and lighting. A result covers those conditions and no others.</li>
<li><strong>Over how many hours, and which hours?</strong> Ask for scheduled hours, running hours and output for the same period.</li>
<li><strong>How often did a person help?</strong> Ask for interventions per shift and minutes per intervention. Remote help counts.</li>
<li><strong>What happened next?</strong> Find out whether the site kept the robot, bought more or stopped, and why.</li>
</ol>

<h2>What to do this month</h2>
<ol>
<li>Take one claim you have been sent and give it both parts of the note. Look for a statement from the company using it.</li>
<li>Send the five questions to that supplier. File the unanswered ones as risks to test.</li>
<li>Pick the case in Table 2 nearest to your own task and list every difference: part, volume, staff, shift pattern.</li>
<li>Start recording your own baseline for that task: parts per hour, defects and stops, over two weeks to start; a pilot needs four ({P.link(9)}). Without it you cannot judge any robot, including yours.</li>
</ol>
{P.takeaway("The evidence supports narrow, repeated tasks, mostly at large companies. It does not yet show costs, interventions or independent measurements. Treat each claim as a reason to ask for the user's own numbers, then test on your parts.")}
<p>For the reliability and economics in more depth, see the journal paper {P.journal("j3")}.</p>
{P.series_list(7)}
@@SOURCES@@
{P.NOTE}
<script src="../assets/js/phys7.js" defer></script>"""
