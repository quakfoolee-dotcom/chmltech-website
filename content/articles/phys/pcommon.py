"""Physical AI series (9 parts): the shared foundation. Every part imports this and changes nothing in it.

Slugs, titles, series navigation, numbered citations, evidence badges, notes and the shared source list.
A part defines SOURCES (its own extra sources), body() and META, and build.py does the rest.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import feed_articles as F
from feed_articles import svg, fig, box, txt, arrow, DEFS, NAVY, BLUE, GREEN, GREEND, ORANGE, PURPLE, RED, MUTED, LINE, SAND, PALE, GREENF, ORANGEF  # noqa
from sizing_articles import js3d, eq, im, tn, mathjs  # noqa

NAME, OF, DATE = "Physical AI series", 9, "2026-12-23"
PARTS = {
 1: ("what-physical-ai-is-and-what-it-is-not", "What Physical AI Is, and What It Is Not", "Theory"),
 2: ("how-robots-learn-vision-language-action-and-world-models", "How a Robot Learns: Vision-Language-Action and World Models", "Theory"),
 3: ("train-in-simulation-work-in-reality-why-robot-demos-fail-on-site", "Train in Simulation, Work in Reality: Why Robot Demos Fail on Site", "Theory"),
 4: ("where-physical-ai-fits-in-a-small-factory", "Where Physical AI Fits in a Small Factory", "Use cases"),
 5: ("mobile-robots-forklifts-or-humanoids-moving-material", "Moving Material: Mobile Robots, Forklifts or Humanoids?", "Use cases"),
 6: ("robots-that-inspect-drones-quadrupeds-and-crawlers-in-process-plants", "Robots That Inspect: Drones, Quadrupeds and Crawlers in Process Plants", "Use cases"),
 7: ("what-physical-ai-deployments-have-actually-delivered", "What Physical AI Deployments Have Actually Delivered", "Real-world applications"),
 8: ("physical-ai-safety-standards-and-cybersecurity-before-you-buy", "Safety, Standards and Cybersecurity Before You Buy a Robot That Learns", "Real-world applications"),
 9: ("your-first-physical-ai-project-cost-payback-and-a-90-day-pilot", "Your First Physical AI Project: Cost, Payback and a 90-Day Pilot", "Real-world applications"),
}
JOURNAL = {  # the three existing Chmltech Online Journal papers: link to them for depth
 "j1": ("physical-ai-foundations-architectures-and-the-sim-to-real-gap", "Physical AI: Foundations, Architectures and the Simulation-to-Reality Gap", "Vol. 105, Issue 1"),
 "j2": ("physical-ai-in-process-plants-and-factories-inspection-manipulation-and-control", "Physical AI in Process Plants and Factories", "Vol. 105, Issue 2"),
 "j3": ("safety-reliability-and-economics-of-deploying-physical-ai", "Safety, Reliability and Economics of Deploying Physical AI", "Vol. 105, Issue 3"),
}
SHARED = {  # verified December 2026 while the foundation was written; see FOUNDATION.md for what each one supports
 "statcan": ("Statistics Canada: Robotics Technologies Adoption, Insights from the Survey of Advanced Technology (August 2024, data for 2022)", "https://www150.statcan.gc.ca/n1/pub/22-20-0001/222000012024004-eng.pdf"),
 "ifr26": ("International Federation of Robotics: World Robotics 2026, Industrial Robots, Executive Summary (September 2026)", "https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf"),
 "euronews": ("Euronews: Five million robots now work in factories as humanoid hype faces reality check (September 2026)", "https://euronews.com/2026/09/29/five-million-robots-now-work-in-factories-as-humanoid-hype-faces-reality-check"),
 "bmw03": ("BMW Group: BMW Group advances the use of Physical AI in production with Figure 03 project in Spartanburg (June 2026)", "https://www.press.bmwgroup.com/global/article/attachment/T0458778EN/651004"),
 "bmwlej": ("BMW Group: Physical AI in Europe, pilot project with humanoid robots at Plant Leipzig (2026)", "https://www.press.bmwgroup.com/global/article/detail/T0455864EN"),
 "figbmw": ("Figure: production at BMW (November 2025)", "https://www.figure.ai/news/production-at-bmw"),
 "tmmc": ("Agility Robotics: commercial agreement with Toyota Motor Manufacturing Canada (February 2026)", "https://agilityrobotics.com/content/agility-robotics-announces-commercial-agreement-with-toyota-motor-manufacturing-canada"),
 "tmmcams": ("Automotive Manufacturing Solutions: Toyota Canada signs humanoid robot deal with Agility (2026)", "https://www.automotivemanufacturingsolutions.com/automation/toyota-canada-signs-humanoid-robot-deal-with-agility/2611551"),
 "digit5": ("Agility Robotics: Digit 5 announcement, with Digit fleet figures (September 2026)", "https://www.prnewswire.com/news-releases/agility-unveils-digit-5-humanoid-robot-built-for-cooperatively-safe-work-at-scale-302878540.html"),
 "fp": ("BetaKit: Autonomique says backflipping robots are not the point (June 2026)", "https://betakit.com/autonomique-says-backflipping-robots-are-not-the-point/"),
 "iso1": ("ISO 10218-1:2025, Robotics: Safety requirements, Part 1: Industrial robots", "https://www.iso.org/standard/73933.html"),
 "iso2": ("ISO 10218-2:2025, Robotics: Safety requirements, Part 2: Industrial robot applications and robot cells", "https://www.iso.org/standard/73934.html"),
 "iso25785": ("ISO/CD 25785-1, Safety requirements for dynamically stable industrial mobile robots, Part 1: Robots (committee draft)", "https://www.iso.org/standard/91469.html"),
}
_extra = {}
def slug(n): return PARTS[n][0]
def link(n, text=None): return f'<a href="{slug(n)}.html">{text or f"Part&nbsp;{n}"}</a>'
def journal(k, text=None):
    s, t, v = JOURNAL[k]; return f'<a href="{s}.html">{text or t}</a>'
def cite(*keys): return "".join(f"@@C:{k}@@" for k in keys)

STAGE = {"production": ("In production", "p"), "pilot": ("Pilot", "l"), "announced": ("Announced", "a"), "research": ("Research", "r")}
WHO = {"user": "the company using it", "independent": "an independent report", "vendor": "the supplier", "authors": "the study&rsquo;s authors"}
def ev(stage, who, bare=False):
    """Evidence note, placed after the example it describes: how far along it is, and whose information it rests on.
    The stage is this series' own reading, so the note says "source:", not "says". bare: no brackets (tables, panels)."""
    t, c = STAGE[stage]; a, b = ("", "") if bare else ("(", ")")
    return f'<span class="ph-ev ph-ev-{c}"><span class="ph-nw">{a}<b>{t}</b>,</span> source: {WHO[who]}{b}</span>'
def key():
    """Short key to the evidence notes: once per article, before the first example."""
    k = [("production", "routine work at a site"), ("pilot", "a trial at a real site"), ("announced", "planned, signed or just starting"), ("research", "a laboratory result or paper")]
    return ('<div class="ph-key"><p><strong>How to read the examples.</strong> A note in brackets says how far along each one is and whose information it rests on.</p><ul>'
            + "".join(f'<li class="ph-ev-{STAGE[s][1]}"><b>{STAGE[s][0]}</b>: {m}</li>' for s, m in k)
            + f'</ul><p>{link(7)} explains the notes in full.</p></div>')

CSS = F.CSS + '<link rel="stylesheet" href="../assets/css/phys.css">'
NOTE = ('<p class="oee-note"><em>The example shop, its volumes and its costs are illustrative and do not describe any real company. '
        'Company names appear only to describe public deployments; none of them reviewed or sponsored this article. '
        'This is general guidance, not engineering, safety or legal advice for your site.</em></p>')

def takeaway(t): return f'<div class="oee-takeaway"><p><strong>Takeaway.</strong> {t}</p></div>'
def cap(n, t): return f'<p class="oee-cap">Table {n}. {t}</p>'

def series_list(cur):
    out, st = [], None
    for n, (s, t, g) in PARTS.items():
        if g != st: out.append(f'<li class="ph-stage">{g}</li>'); st = g
        out.append(f"<li><strong>Part {n}: {t}</strong> (this article)</li>" if n == cur else f'<li><a href="{s}.html">Part {n}: {t}</a></li>')
    return '<h2>The series</h2><ol class="ph-series">' + "".join(out) + "</ol>"

def finalize(body, own):
    """Link plain Part&nbsp;N mentions, number citations in order of first use, append the source list."""
    src = {**SHARED, **own}
    dup = [k for k in own if k in SHARED]; assert not dup, f"source keys already shared: {dup}"
    order = []
    def rep(m):
        k = m.group(1); assert k in src, f"unknown source {k}"
        if k not in order: order.append(k)
        i = order.index(k) + 1; return f'<sup class="ph-cite"><a href="#src-{i}" aria-label="Source {i}">[{i}]</a></sup>'
    body = re.sub(r"@@C:([\w-]+)@@", rep, body)
    li = "".join(f'<li id="src-{i}"><a href="{src[k][1]}" rel="noopener" target="_blank">{src[k][0]}</a></li>' for i, k in enumerate(order, 1))
    return body.replace("@@SOURCES@@", f'<h2>Sources</h2>\n<p>Web sources checked December 2026.</p>\n<ol class="ph-src">{li}</ol>'), order
