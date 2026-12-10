"""Canada SME outlook series (V5.105): six Insights articles on the Canadian economy and SMEs, 2026 review and 2027 outlook.

Part 1 the 2026 economy, Part 2 tariffs and trade, Part 3 Budget 2026, Part 4 sectors, Part 5 SME finances and AI adoption,
Part 6 the 2027 outlook. Category: Economy & Outlook. Every figure is in content/articles/econ/data.py with its source key;
sources are numbered per article in order of first use (econ/ecommon.py SOURCES). Data as of 3 December 2026.

Sources: content/articles/econ/p1.py ... p6.py, shared helpers econ/ecommon.py, styles assets/css/econ.css,
calculators assets/js/econ.js (shared) and assets/js/econ1.js ... econ6.js (written by this script).
Series changelog: content/articles/econ/CHANGELOG_Canada_SME_Outlook.md.

Usage: python3 content/articles/econ_articles.py [part ...]      (default: every part that has a source file)
       for s in <the slugs>; do python3 content/gen/add_article.py $s; done   (run twice so "related" cards fill)
       python3 content/gen/seo_pass.py .
"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "econ"))
import ecommon as E

DATE = "2026-12-03"
CATS = ["economy-outlook", "strategy"]
NOTE = ('<p class="ec-note"><em>Figures are as published by the sources listed, as of {asof}. The calculator is a '
        'screening tool with illustrative examples and does not replace advice from your accountant or banker.</em></p>'
        '<noscript><p class="ec-note">The calculator on this page needs JavaScript. The text and tables carry every figure.</p></noscript>')


def article(n):
    mod = importlib.import_module(f"p{n}")
    assert mod.SLUG == E.SLUGS[n], (mod.SLUG, E.SLUGS[n])
    body, order = E.finalize(mod.BODY.strip())
    body = ('<link rel="stylesheet" href="../assets/css/econ.css"><div class="ec">' + E.series_box(n) + body
            + E.sources_html(order, getattr(mod, 'AS_OF', '3 December 2026')) + E.series_nav(n) + NOTE.format(asof=getattr(mod, 'AS_OF', '3 December 2026')) + '</div>'
            + (f'\n<script src="../assets/js/econ.js" defer></script>\n<script src="../assets/js/econ{n}.js" defer></script>'
               if getattr(mod, "SCRIPT", "") else ""))
    if getattr(mod, "SCRIPT", ""):
        js = (f"/* Canada SME outlook series Part {n}: calculator (source: content/articles/econ/p{n}.py, written by econ_articles.py). "
              f"Needs econ.js. */\n(function(){{\n{mod.SCRIPT.strip()}\n}})();\n")
        open(os.path.join(ROOT, "assets", "js", f"econ{n}.js"), "w", encoding="utf-8").write(js)
    rel = [E.SLUGS[p] for p in range(1, E.OF + 1) if p != n]
    return dict(slug=mod.SLUG, title=mod.TITLE, desc=mod.DESC, cats=CATS, tags=mod.TAGS, body=body, date=DATE,
                author="Quak Foo Lee", read=f"{mod.READ} min read", order=n, cover_label="Canada SME Outlook",
                related=rel, series={"name": E.SER_NAME, "part": n, "of": E.OF},
                **({"updated": mod.UPDATED} if getattr(mod, "UPDATED", "") else {}))


if __name__ == "__main__":
    parts = [int(a) for a in sys.argv[1:]] or [n for n in range(1, E.OF + 1) if os.path.exists(os.path.join(HERE, "econ", f"p{n}.py"))]
    for n in parts:
        a = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", a["body"], flags=re.S)).split())
        print("wrote", a["slug"], "| desc", len(a["desc"]), "| words", words)
