"""Shared helpers for the AI Readiness series (Draft V5, 2026-12-23): slugs, citations, series box and navigation.
Generic HTML and SVG helpers come from econ/ecommon.py, and the look from econ.css + ail.css, so this series matches the
AI Leadership series. Each part keeps its own sources in SRC inside p{n}.py. Build: python3 content/articles/air_articles.py [n ...]"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "econ")); sys.path.append(os.path.join(HERE, "..", "ail"))
import ecommon as EC
import ailcommon as AIL
from ecommon import Fig, callout, stats, slider, calc, kpi, svg_open, txt, rect, line, circle, C  # noqa: F401

SER_NAME = "AI Readiness series"
OF = 9
SLUGS = {1: "ai-readiness-preparing-your-organization-for-successful-ai-adoption", 2: "which-type-of-ai-fits-your-problem",
         3: "map-your-systems-before-you-buy-ai", 4: "data-strategy-for-ai-building-the-foundation-for-scalable",
         5: "how-to-run-an-ai-use-case-workshop", 6: "scoring-ai-use-cases-value-feasibility-and-weights",
         7: "ai-use-case-risk-check-before-you-commit", 8: "buy-ai-or-hire-a-developer-to-build-it",
         9: "ai-readiness-plan-requirements-cost-and-next-steps"}
PARTS = [(1, "What an AI readiness assessment covers"), (2, "Which type of AI fits your problem?"),
         (3, "Map your systems before you buy AI"), (4, "Is your data good enough?"),
         (5, "How to run an AI use-case workshop"), (6, "Scoring AI use cases"),
         (7, "A risk check for your chosen use case"), (8, "Buy AI, or hire a developer to build it?"),
         (9, "From chosen use case to plan")]
SERIES = dict(PARTS)
CASE = "Alderlight Fixtures"      # fictional worked example, facts in aircommon.py
SOURCES = dict(AIL.SOURCES)       # reusable keys; parts add their own through SRC


def cite(*keys): return "".join(f"@@CITE:{k}@@" for k in keys)
finalize = EC.finalize


def plink(part, text=None): return f'<a href="{SLUGS[part]}.html">{text or "Part&nbsp;" + str(part)}</a>'


def sources_html(order, src):
    for k in order: assert k in src, f"no source for cite key {k}"
    li = "".join(f'<li id="src-{i}"><a href="{src[k][1]}" rel="noopener" target="_blank">{src[k][0]}</a></li>' for i, k in enumerate(order, 1))
    return ('<h2 id="sources">Sources</h2>\n<aside class="asof"><p><b>Sources checked 23 December 2026.</b> '
            f'{CASE} is a fictional company used to show the method; its numbers are illustrative. Dollar amounts are Canadian unless marked.</p></aside>\n<ol class="ec-src">{li}</ol>')


def series_box(part):
    it = "".join(f'<li class="cur">{t} <em>(this article)</em></li>' if p == part else f'<li>{plink(p, t)}</li>' for p, t in PARTS)
    return (f'<div class="ec-series"><p>{SER_NAME}: nine parts</p><ol>{it}</ol><p class="ail-tool">This series covers the hands-on work. For the '
            f'owner\'s decisions on strategy, budget and people, read the <a href="{AIL.SLUGS[1]}.html">AI Leadership series</a>.</p></div>')


DISC_TOP = ('<p class="ec-note air-top">General information only, not legal, tax, financial or technical advice. Examples and projections are illustrative. '
            '<a href="#disclaimer">Read the full disclaimer</a>.</p>')
DISCLAIMER = ('<h2 id="disclaimer">Disclaimer and safe harbour statement</h2>\n<aside class="asof air-disc">'
    '<p><b>General information only.</b> Chmltech Ltd. publishes this article for education. It is not legal, tax, accounting, financial, privacy, '
    'cyber security, engineering or other professional advice, and reading it or using its tools does not make you a client. Get advice from a qualified professional '
    'who knows your situation before you act on it.</p>'
    '<p><b>Forward-looking statements.</b> Costs, savings, payback periods, timelines, and comments on future technology, products, prices or laws are estimates based on '
    'assumptions. Words such as "may", "could", "expect", "plan" and "estimate" point to statements of this kind. Actual results can differ materially, for reasons that include '
    'your data, staff, suppliers, prices, how well a project is run, and changes in technology or law. They are not promises or guarantees of results.</p>'
    f'<p><b>Examples and tools.</b> {CASE} is a fictional company, and any likeness to a real business is unintended. The interactive tools are planning aids that '
    'work only from the numbers you enter. They run in your browser and do not themselves save or send what you enter. '
    'Our <a href="../privacy.html">privacy page</a> covers the analytics used on this site.</p>'
    '<p><b>Sources and names.</b> We checked outside sources on the date shown above. Laws, prices and products change, and we do not promise to update this article. '
    'We do not control the sites we link to. Product and company names belong to their owners, and naming them is not an endorsement.</p>'
    '<p><b>Our interest.</b> Chmltech sells consulting and AI services. The views here are its own and not those of any client, partner or other organization.</p>'
    '<p><b>Limits.</b> We provide this article and its tools as they are, without warranties of any kind. To the extent the law allows, Chmltech Ltd. and the author are not liable for loss '
    'that results from relying on them. Nothing here limits rights or liability that the law does not allow to be limited.</p></aside>')


def series_nav(part):
    a = f'<a href="{SLUGS[part-1]}.html">← Part&nbsp;{part-1}: {SERIES[part-1]}</a>' if part > 1 else ""
    b = f'<a class="ec-fwd" href="{SLUGS[part+1]}.html">Next: Part&nbsp;{part+1}, {SERIES[part+1]} →</a>' if part < OF else ""
    return f'<div class="ec-next">{a}{b}</div>'


SHARED_CSS = """/* AI Readiness series: shared rules (source: content/articles/air/aircommon.py) */
.ec.air input[aria-invalid=true]{border-color:#a2382a!important;box-shadow:0 0 0 2px #f0c4ba}
.ec.air .calc input:not([type=range]):not([type=checkbox]):not([type=file]),.ec.air .calc select,.ec.air .calc textarea{border-color:#7f8a9c}
.ec.air .air-top{margin:0 0 18px}
.ec.air .air-disc p{margin:0 0 10px}.ec.air .air-disc p:last-child{margin:0}
.ec.air .callout .ct{color:#0b6b65}
.ec.air .tbl:focus-visible,.ec.air .fig-body:focus-visible{outline:2px solid var(--ec-navy);outline-offset:2px}
@media (max-width:600px){.ec.air .fig svg{min-width:820px}
 .ec.air .tbl.scr::before{content:'Scroll the table sideways to see every column';position:sticky;left:0;display:block;width:max-content;max-width:calc(100vw - 48px);font-size:12.5px;color:var(--ec-mute);margin-bottom:4px}
 .ec.air .tbl.scr caption>span{position:sticky;left:0;display:block;max-width:calc(100vw - 52px)}}
"""
SHARED_JS = """/* AI Readiness series: marks tables and figures that scroll sideways so phones show a hint and the keyboard can reach them */
(function(){function mark(){document.querySelectorAll('.air .tbl,.air .fig-body').forEach(function(e){var s=e.scrollWidth>e.clientWidth+4;e.classList.toggle('scr',s);
 if(s){e.tabIndex=0;e.setAttribute('role','region');e.setAttribute('aria-label','Scrollable '+(e.classList.contains('tbl')?'table':'figure'))}else{e.removeAttribute('tabindex');e.removeAttribute('role');e.removeAttribute('aria-label')}})}
mark();addEventListener('load',mark);addEventListener('resize',mark)})();
"""
