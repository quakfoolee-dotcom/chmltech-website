"""Point the rest of the site to the AI Leadership series (V5.110; Parts 9-11 added V5.111).

Adds, idempotently, between marker comments:
  1. AI articles (Insights category "artificial-intelligence", not the series itself): a sidebar card under the Contents
     box, <!--ail-side-->...<!--/ail-side-->.
  2. The homepage, AI consulting, AI Operating System, AI Models, Open-Source Models, AI Tools Landscape and AI practice
     exams pages: a full-width band listing the parts, <!--ail-band-->...<!--/ail-band-->. Each page has its own
     opening line.
  3. Digital Assessment results: a card after the AI tools block, <!--ail-da-->...<!--/ail-da-->.
The "AI" menu item (nav_ai_dropdown.py) and the Digital Roadmap PDF (assets/js/assess.js) link to it as well.

Run from seo_pass.py (after series_nav), or alone: python3 content/gen/ail_links.py .
Styles: the "V5.110 AI Leadership links" block in assets/css/styles.css.
"""
import html, os, re, sys

P1 = "ai-is-a-leadership-decision-not-an-it-project"
SLUGS = [P1, "one-page-ai-strategy-for-smes", "budgeting-for-ai-real-cost-and-payback-for-smes",
         "ai-governance-for-small-businesses", "leading-your-people-through-ai-change",
         "ai-skills-by-role-upskill-hire-or-partner", "managing-a-hybrid-team-of-people-and-ai-agents",
         "measuring-ai-kpis-and-the-90-day-review",
         "choosing-ai-vendors-and-partners-for-smes", "responsible-ai-and-customer-trust-for-smes",
         "from-ai-pilots-to-an-ai-operating-system"]
LABELS = ["The owner's five AI decisions", "A one-page AI strategy", "Budget and payback",
          "Rules, data and human checks", "Leading people through the change", "Skills by role: upskill, hire or partner",
          "Managing people and AI agents", "KPIs and the 90-day review",
          "Choosing vendors and partners", "Customer trust and responsible AI", "From pilots to an AI operating system"]

# page -> (where to insert: the band goes before this tag, eyebrow, heading, opening line)
PAGES = {
    "index.html": ('<section style="padding-bottom:112px">', "New series · for owners and managers",
                   "AI Leadership for SMEs",
                   "Buying AI tools is the easy part. Eleven short guides on the owner's side: who decides, where to start, what it costs, the rules, your people and how to tell whether it is working."),
    "artificial-intelligence.html": ('<section class="cta">', "Free guide series", "Lead the AI work yourself",
                   "Before you hire anyone, including us: eleven short guides on the decisions only an owner can make, each with a free interactive tool."),
    "ai-operating-system.html": ('<section class="cta">', "Free guide series", "Run your AI Operating System well",
                   "An AI OS works when someone owns it. The AI Leadership series covers the strategy, budget, rules, people and 90-day review that keep it paying back."),
    "llm-leaderboard.html": ('<section class="section dark" id="next"', "After you pick a model", "AI Leadership for SMEs",
                   "The model is one decision. Where to use it, what it may cost, which data it may see and who checks its work are the others. Eleven short guides cover them."),
    "open-source-llm-leaderboard.html": ('<section class="section dark" id="next"', "After you pick a model", "AI Leadership for SMEs",
                   "Running a model yourself still needs an owner, a budget, data rules and a review. Eleven short guides cover the decisions around the model."),
    "ai-tools.html": ('<section class="section sand ll-sec" id="faq"', "Before you buy more tools", "AI Leadership for SMEs",
                   "A long tool list is not a strategy. Eleven short guides help you pick the few uses worth paying for, set the rules and measure the result."),
    "ai-practice-exams.html": ('<section class="cta">', "For owners and managers", "AI Leadership for SMEs",
                   "The exams test the technology. This series covers leading it: strategy, budget, rules, people, skills and results, in eleven short guides."),
}

SCORE = "ai-leadership-scorecard"


def parts_list(pre):
    return '<ol class="ail-parts">' + "".join(
        f'<li><a href="{pre}post/{s}"><span class="ail-n">{i + 1}</span><span>{html.escape(l)}</span></a></li>'
        for i, (s, l) in enumerate(zip(SLUGS, LABELS))) + "</ol>"


def band(pre, eyebrow, head, lead):
    return ('<!--ail-band--><section class="section ail-band" aria-labelledby="ail-band-h"><div class="container">'
            '<div class="ail-band-in"><div class="stack ail-band-copy">'
            f'<p class="eyebrow">{html.escape(eyebrow)}</p><h2 class="h-lg" id="ail-band-h">{html.escape(head)}</h2>'
            f'<p>{html.escape(lead)}</p>'
            f'<div class="btn-row"><a class="btn" href="{pre}post/{P1}">Start with Part 1</a>'
            f'<a class="btn btn-ghost" href="{pre}{SCORE}">Free AI Leadership Scorecard</a></div>'
            '<p class="ail-meta">11 parts · about 10 minutes each · a free tool in every part</p></div>'
            + parts_list(pre) + '</div></div></section><!--/ail-band-->\n')


def side(pre):
    return ('<!--ail-side--><div class="card ail-side"><p class="eyebrow">AI Leadership series</p>'
            '<h3>Leading AI in a small business</h3>'
            '<p>Eleven short guides for owners: strategy, budget, rules, people and results.</p>'
            f'<a class="btn" href="{pre}post/{P1}">Start with Part 1</a>'
            f'<a class="ail-side-link" href="{pre}{SCORE}">Or take the free 24-question scorecard →</a></div><!--/ail-side-->')


def da_card():
    return ('<!--ail-da--><div class="ail-da"><div><p class="eyebrow">If AI is on your list</p>'
            '<h3>Lead it, not just buy it</h3>'
            '<p>Software choices are half the work. The AI Leadership series covers the owner\'s side in eleven short parts: '
            'a one-page strategy, budget and payback, rules for data, your people and a 90-day review.</p></div>'
            f'<div class="ail-da-btns"><a class="btn" href="post/{P1}">Read the series</a>'
            f'<a class="btn btn-ghost" href="{SCORE}">Free AI Leadership Scorecard</a></div></div><!--/ail-da-->')


def strip(s, tag):
    return re.sub(r"\n?[ \t]*<!--" + tag + r"-->.*?<!--/" + tag + r"-->", "", s, flags=re.S)


def ai_posts(root):
    """Slugs of posts in the Insights category artificial-intelligence."""
    s = open(os.path.join(root, "insights.html"), encoding="utf-8").read()
    out = set()
    for m in re.finditer(r'<article class="article" data-cats="([^"]*)".*?href="post/([^"#?]+)"', s, re.S):
        if "artificial-intelligence" in m.group(1).split():
            out.add(m.group(2).replace(".html", ""))
    return out - set(SLUGS)


def write(p, old, new):
    if new != old:
        open(p, "w", encoding="utf-8").write(new)
        return 1
    return 0


def run(root="."):
    root = os.path.abspath(root)
    n = {"posts": 0, "pages": 0, "assessment": 0}
    for slug in sorted(ai_posts(root)):
        p = os.path.join(root, "post", slug + ".html")
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        t = strip(s, "ail-side")
        m = re.search(r'<aside class="aside-sticky[^"]*">', t)
        if not m:
            continue
        end = t.find("</aside>", m.end())
        # before the dark "Work with Chmltech" card when there is one (so after the Contents box), else last
        k = t.find('<div class="card card-dark"', m.end(), end)
        at = k if k > 0 else end
        t = t[:at].rstrip(" ") + "    " + side("../") + "\n    " + t[at:]
        n["posts"] += write(p, s, t)
    for f, (anchor, eb, hd, ld) in PAGES.items():
        p = os.path.join(root, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        t = strip(s, "ail-band")
        i = t.rfind(anchor) if anchor == '<section class="cta">' else t.find(anchor)
        if i < 0:
            print(f"  ail_links: anchor not found in {f}")
            continue
        t = t[:i] + band("", eb, hd, ld).rstrip("\n") + "\n" + t[i:]
        n["pages"] += write(p, s, t)
    p = os.path.join(root, "digital-assessment.html")
    if os.path.exists(p):
        s = open(p, encoding="utf-8").read()
        t = strip(s, "ail-da")
        k = '<div id="as-aitools"></div>'
        if k in t:
            t = t.replace(k, k + "\n      " + da_card(), 1)
            n["assessment"] += write(p, s, t)
    return n


if __name__ == "__main__":
    print(run(sys.argv[1] if len(sys.argv) > 1 else "."))
