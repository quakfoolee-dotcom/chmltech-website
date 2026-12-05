"""Shared helpers for the AI Leadership series (Draft V1, 2026-12-03; Parts 9-11 added 2026-12-04): slugs, sources and numbered citations,
series box and navigation. Generic HTML and SVG helpers (Fig, callout, stats, slider, calc, kpi, svg_*) come from
the Canada SME outlook series (content/articles/econ/ecommon.py) so both series look the same.

Sources: content/articles/ail/p1.py ... p11.py (one per part). Build: python3 content/articles/ail_articles.py
"""
import os, re, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "econ"))
import ecommon as EC
from ecommon import Fig, callout, stats, slider, calc, kpi, svg_open, txt, rect, line, circle, C  # noqa: F401

SER_NAME = "AI Leadership series"
OF = 11
SLUGS = {1: "ai-is-a-leadership-decision-not-an-it-project", 2: "one-page-ai-strategy-for-smes",
         3: "budgeting-for-ai-real-cost-and-payback-for-smes", 4: "ai-governance-for-small-businesses",
         5: "leading-your-people-through-ai-change", 6: "ai-skills-by-role-upskill-hire-or-partner",
         7: "managing-a-hybrid-team-of-people-and-ai-agents", 8: "measuring-ai-kpis-and-the-90-day-review",
         9: "choosing-ai-vendors-and-partners-for-smes", 10: "responsible-ai-and-customer-trust-for-smes",
         11: "from-ai-pilots-to-an-ai-operating-system"}
PARTS = [(1, "AI is a leadership decision, not an IT project"), (2, "A one-page AI strategy"),
         (3, "Budgeting for AI: real cost and payback"), (4, "AI governance for a 20-person company"),
         (5, "Leading your people through AI change"), (6, "AI skills by role: upskill, hire or partner"),
         (7, "Managing a hybrid team of people and AI agents"), (8, "Measuring AI: KPIs and the 90-day review"),
         (9, "Choosing AI vendors and partners"), (10, "Responsible AI and customer trust"),
         (11, "From AI pilots to an AI operating system")]
SERIES = dict(PARTS)
PUBLISHED = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}   # parts that exist; any others show as "coming soon" (no broken links)
CASE = "Coastline Supply"      # the fictional worked-example company used in every part

SOURCES = dict(EC.SOURCES)
SOURCES.update({
    "mck26": ("McKinsey & Company: The state of AI in 2026, on the road to ROI (25 August 2026; 1,719 respondents, fielded 4 May to 8 June 2026)",
              "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai"),
    "mck25": ("McKinsey & Company: The state of AI, how organizations are rewiring to capture value (March 2025)",
              "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-how-organizations-are-rewiring-to-capture-value"),
    "mit_nanda": ("Fortune: MIT report, 95% of generative AI pilots at companies are failing (18 August 2025), on MIT NANDA, The GenAI Divide: State of AI in Business 2025",
                  "https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/"),
    "bdw_nanda": ("BigDATAwire (HPCwire): MIT report flags 95% GenAI failure rate, but critics say it oversimplifies (4 September 2025)",
                  "https://www.hpcwire.com/bigdatawire/2025/09/04/mit-report-flags-95-genai-failure-rate-but-critics-say-it-oversimplifies/"),
    "ai_strategy": ("Prime Minister of Canada: Prime Minister Carney launches AI for All, Canada's new national artificial intelligence strategy (4 June 2026)",
                    "https://www.pm.gc.ca/en/news/news-releases/2026/06/04/prime-minister-carney-launches-ai-all-canadas-new-national-artificial"),
    "bm_strategy": ("Baker McKenzie: Canada, federal government releases refreshed national AI strategy (June 2026)",
                    "https://www.bakermckenzie.com/en/insight/publications/2026/06/canada-federal-government-releases-refreshed-national-ai-strategy"),
    "on_esa": ("Osler: Reminder for Ontario employers, incoming public job posting requirements (pay, vacancy and AI disclosure from 1 January 2026)",
               "https://www.osler.com/en/insights/blogs/employment-and-labour-law-blog/reminder-for-ontario-employers-incoming-public-job-posting-requirements/"),
    "qc_121": ("LégisQuébec: Act respecting the protection of personal information in the private sector, CQLR c P-39.1, s. 12.1 (in force 22 September 2023)",
               "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"),
    "kpmg_ca": ("KPMG in Canada: Trust, attitudes and use of artificial intelligence, a global study 2025, Canadian insights (July 2025)",
                "https://assets.kpmg.com/content/dam/kpmg/ca/pdf/2025/07/trust-in-ai-en-report.pdf"),
    "kpmg_gl": ("KPMG: AI benefits and risks, Trust, attitudes and use of AI, a global study 2025 (48,000+ people in 47 countries)",
                "https://kpmg.com/dp/en/home/media/press-releases/2025/06/ai-benefits-and-risks.html"),
    "gartner_ag": ("Gartner: Gartner predicts over 40% of agentic AI projects will be canceled by end of 2027 (25 June 2025)",
                   "https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027"),
    "bc_etg": ("WorkBC: B.C. Employer Training Grant (80% of training costs, up to $10,000 per employee and $300,000 per employer a year)",
               "https://www.workbc.ca/index.php/employers-industry/funding-programs/bc-employer-training-grant"),
    "mck_measure": ("McKinsey & Company: From promise to impact, how companies can measure and realize the full value of AI",
                    "https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/from-promise-to-impact-how-companies-can-measure-and-realize-the-full-value-of-ai"),
    "bcg_1020": ("Boston Consulting Group: Data and analytics, the 10-20-70 rule for AI at scale",
                 "https://www.bcg.com/en-us/capabilities/digital-technology-data/data-analytics"),
    "moffatt": ("Civil Resolution Tribunal of British Columbia: Moffatt v. Air Canada, 2024 BCCRT 149 (14 February 2024)",
                "https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do"),
    "opc_xborder": ("Office of the Privacy Commissioner of Canada: Guidelines for processing personal data across borders (January 2009; confirmed unchanged in 2019)",
                    "https://www.priv.gc.ca/en/privacy-topics/personal-information-transferred-across-borders/gl_dab_090127/"),
    "qc_17": ("LégisQuébec: Act respecting the protection of personal information in the private sector, CQLR c P-39.1, s. 17 (communication outside Québec)",
              "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"),
    "mt_c36": ("Miller Thomson: A framework without a rulebook, Canada's new AI strategy and its implications for businesses (2026; Bill C-36 introduced 15 June 2026)",
               "https://www.millerthomson.com/en/insights/technology-ip-and-privacy/a-framework-without-a-rulebook-canadas-new-ai-strategy-and-its-implications-for-businesses/"),
    "openai_biz": ("OpenAI: Business data privacy, security and compliance (checked December 2026)",
                   "https://openai.com/business-data/"),
    "cyber_ai10": ("Canadian Centre for Cyber Security: Top 10 artificial intelligence security actions, primer (ITSAP.10.049)",
                   "https://www.cyber.gc.ca/en/guidance/top-10-artificial-intelligence-security-actions-primer-itsap10049"),
    "blg_cb": ("BLG: AI transparency, the Competition Bureau weighs in (October 2026), on the Bureau's submission Advancing artificial intelligence transparency (23 September 2026) to ISED's consultation",
               "https://www.blg.com/en/insights/2026/10/ai-transparency-the-competition-bureau-weighs-in"),
    "opc_genai": ("Federal, provincial and territorial privacy regulators: Principles for responsible, trustworthy and privacy-protective generative AI technologies (7 December 2023)",
                  "https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/"),
    "ised_code": ("Innovation, Science and Economic Development Canada: Minister Champagne launches voluntary code of conduct relating to advanced generative AI systems (27 September 2023)",
                  "https://www.canada.ca/en/innovation-science-economic-development/news/2023/09/minister-champagne-launches-voluntary-code-of-conduct-relating-to-advanced-generative-ai-systems.html"),
    "kpmg_ca_trust": ("KPMG in Canada: Canada lagging global peers in AI trust and literacy (June 2025; 1,025 people surveyed in Canada)",
                      "https://kpmg.com/ca/en/insights/2025/06/canada-lagging-global-peers-in-ai-trust-and-literacy.html"),
    "opc_breach": ("Office of the Privacy Commissioner of Canada: What you need to know about mandatory reporting of breaches of security safeguards",
                   "https://www.priv.gc.ca/en/privacy-topics/privacy-breaches/respond-to-a-privacy-breach-at-your-business/gd_pb_201810/"),
    "gartner_poc": ("Gartner: Gartner predicts 30% of generative AI projects will be abandoned after proof of concept by end of 2025 (29 July 2024)",
                    "https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025"),
    "cpa_on": ("CPA Ontario: AI for All, Canada's national AI strategy, highlights and takeaways for CPAs (12 June 2026)",
               "https://www.cpaontario.ca/insights/blog/canadas-national-ai-strategy"),
})


def cite(*keys):
    for k in keys: assert k in SOURCES, k
    return "".join(f"@@CITE:{k}@@" for k in keys)


finalize = EC.finalize


def sources_html(order, checked="3 December 2026"):
    li = "".join(f'<li id="src-{i}"><a href="{SOURCES[k][1]}" rel="noopener" target="_blank">{SOURCES[k][0]}</a></li>'
                 for i, k in enumerate(order, 1))
    return (f'<h2 id="sources">Sources</h2>\n'
            f'<aside class="asof"><p><b>Sources checked {checked}.</b> Survey results describe the firms that answered them, '
            'mostly larger than a typical Canadian SME, so treat them as direction, not as a forecast for your business. '
            f'{CASE} is a fictional company used to show the method; its numbers are illustrative. Dollar amounts are Canadian. '
            'Nothing here is legal, tax or investment advice.</p></aside>\n'
            f'<ol class="ec-src">{li}</ol>')


def plink(part, text=None):
    t = text or "Part&nbsp;" + str(part)
    return f'<a href="{SLUGS[part]}.html">{t}</a>' if part in PUBLISHED else f'{t} <em>(coming soon)</em>'


WORDS = {8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}


def series_box(part):
    def item(p, t):
        if p == part: return f'<li class="cur">{t} <em>(this article)</em></li>'
        if p in PUBLISHED: return f'<li><a href="{SLUGS[p]}.html">{t}</a></li>'
        return f'<li class="soon">{t} <em>(coming soon)</em></li>'
    items = "".join(item(p, t) for p, t in PARTS)
    return (f'<div class="ec-series"><p>{SER_NAME}: {WORDS[OF]} parts</p><ol>{items}</ol>'
            '<p class="ail-tool">Not sure where to start? Take the free <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a>; '
            'it points each weak area to the part that fixes it.</p></div>')


def series_nav(part):
    prev = f'<a href="{SLUGS[part-1]}.html">← Part&nbsp;{part-1}: {SERIES[part-1]}</a>' if part > 1 else ""
    nxt = ""
    if part < OF:
        nxt = (f'<a class="ec-fwd" href="{SLUGS[part+1]}.html">Next: Part&nbsp;{part+1}, {SERIES[part+1]} →</a>' if part + 1 in PUBLISHED
               else f'<span class="ec-fwd">Coming next: Part&nbsp;{part+1}, {SERIES[part+1]}</span>')
    return f'<div class="ec-next">{prev}{nxt}</div>'
