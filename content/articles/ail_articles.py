"""AI Leadership series (Draft V1, 2026-12-03; V2 2026-12-04): eleven Insights articles on leading and managing AI in a Canadian SME.

Part 1 the five owner decisions, Part 2 a one-page AI strategy (use-case matrix), Part 3 budgeting and payback (calculator),
Parts 4-8 governance, people, skills, hybrid teams, measurement; optional Parts 9-11 (added 2026-12-04) vendors and partners,
responsible AI and customer trust, scaling to an AI operating system. Categories: Artificial Intelligence, Strategy.
Companion tool: ai-leadership-scorecard.html (content/gen/ai_leader_page.py). Worked example: Coastline Supply (fictional).

Sources: content/articles/ail/p1.py ... (one per part), shared helpers ail/ailcommon.py (generic helpers from econ/ecommon.py),
styles assets/css/econ.css + assets/css/ail.css, scripts assets/js/econ.js (calculator helpers, where a part needs them)
and assets/js/ail1.js ... (written by this script). Series changelog: content/articles/ail/CHANGELOG_AI_Leadership.md.

Usage: python3 content/articles/ail_articles.py [part ...]      (default: every part that has a source file)
       for s in <the slugs>; do python3 content/gen/add_article.py $s; done   (run twice so "related" cards fill)
       python3 content/gen/seo_pass.py .
"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "ail"))
import ailcommon as A

DATE = "2026-12-03"
CATS = ["artificial-intelligence", "strategy"]
NOTE = ('<p class="ec-note"><em>The worked example is fictional and its figures are illustrative. Interactive tools run in your '
        'browser; nothing you enter is saved or sent. They are planning aids, not financial or legal advice.</em></p>'
        '<noscript><p class="ec-note">The interactive tools on this page need JavaScript. The text and tables carry every figure.</p></noscript>')


def article(n):
    mod = importlib.import_module(f"p{n}")
    assert mod.SLUG == A.SLUGS[n], (mod.SLUG, A.SLUGS[n])
    body, order = A.finalize(mod.BODY.strip())
    scripts = ""
    if getattr(mod, "SCRIPT", ""):
        if getattr(mod, "NEEDS_ECON_JS", False):
            scripts += '\n<script src="../assets/js/econ.js" defer></script>'
        scripts += f'\n<script src="../assets/js/ail{n}.js" defer></script>'
        js = (f"/* AI Leadership series Part {n}: interactive figure (source: content/articles/ail/p{n}.py, written by ail_articles.py)."
              + (" Needs econ.js." if getattr(mod, "NEEDS_ECON_JS", False) else "") + f" */\n(function(){{\n{mod.SCRIPT.strip()}\n}})();\n")
        open(os.path.join(ROOT, "assets", "js", f"ail{n}.js"), "w", encoding="utf-8").write(js)
    body = ('<link rel="stylesheet" href="../assets/css/econ.css"><link rel="stylesheet" href="../assets/css/ail.css"><div class="ec ail">'
            + A.series_box(n) + body + A.sources_html(order, getattr(mod, "CHECKED", "3 December 2026")) + A.series_nav(n) + NOTE + '</div>' + scripts)
    rel = [A.SLUGS[p] for p in sorted(A.PUBLISHED) if p != n]
    # V5.113: stop the build if helper code was left as literal text (e.g. {cite("x")} inside a plain string)
    left = re.findall(r'\{(?:cite|plink|CASE)\b[^}]*\}', body)
    if left:
        raise SystemExit(f"Part {n}: unrendered template code in the page: {left[:3]}")
    return dict(slug=mod.SLUG, title=mod.TITLE, desc=mod.DESC, cats=CATS, tags=mod.TAGS, body=body, date=getattr(mod, "DATE", DATE),
                author="Quak Foo Lee", read=f"{mod.READ} min read", order=n, cover_label="AI Leadership",
                related=rel, series={"name": A.SER_NAME, "part": n, "of": A.OF})


if __name__ == "__main__":
    parts = [int(a) for a in sys.argv[1:]] or [n for n in range(1, A.OF + 1) if os.path.exists(os.path.join(HERE, "ail", f"p{n}.py"))]
    for n in parts:
        a = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", a["body"], flags=re.S)).split())
        print("wrote", a["slug"], "| desc", len(a["desc"]), "| words", words)
