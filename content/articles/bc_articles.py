"""Business Central series (V5.148 draft): eight Insights articles on Dynamics 365 Business Central with AI and automation.

Part 1 fit and cost, Part 2 the automation stack, Part 3 Copilot features, Part 4 agents (Parts 5-8 planned: Power Automate,
MCP and custom agents, integrations, governance and ROI). Categories: ERP, Artificial Intelligence. Every source is in
content/articles/bc/bcommon.py SOURCES, numbered per article in order of first use. Checked 16 December 2026.

Sources: content/articles/bc/p1.py ... pN.py, shared helpers bc/bcommon.py, styles assets/css/econ.css (reused),
calculators assets/js/econ.js (shared) and assets/js/bcN.js (written by this script). Swim lane PNGs: assets/media/bc/.
Series changelog: content/articles/bc/CHANGELOG_Business_Central_Series.md.

Usage: python3 content/articles/bc_articles.py [part ...]
       for s in <the slugs>; do python3 content/gen/add_article.py $s; done   (run twice so "related" cards fill)
       python3 content/gen/seo_pass.py .
"""
import importlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "bc"))
import bcommon as B

DATE = "2026-12-17"
CATS = ["erp", "artificial-intelligence"]
NOTE = ('<p class="ec-note"><em>Prices and feature status as checked on 16 December 2026; confirm licensing and costs with Microsoft '
        'or your partner.{calc}</em></p>{ns}')
CALC_NOTE = " The calculator is a screening tool with illustrative examples."
NOSCRIPT = '<noscript><p class="ec-note">The calculator on this page needs JavaScript. The text and tables carry every figure.</p></noscript>'


def export_png(name, svg):
    d = os.path.join(ROOT, "assets", "media", "bc"); os.makedirs(d, exist_ok=True)
    sp = os.path.join(d, name + ".svg"); open(sp, "w", encoding="utf-8").write(svg)
    subprocess.run(["rsvg-convert", "-z", "2", "-b", "white", sp, "-o", os.path.join(d, name + ".png")], check=True)
    os.remove(sp)


def article(n):
    mod = importlib.import_module(f"p{n}")
    assert mod.SLUG == B.SLUGS[n], (mod.SLUG, B.SLUGS[n])
    body, order = B.finalize(mod.BODY.strip())
    has_js = bool(getattr(mod, "SCRIPT", ""))
    body = ('<link rel="stylesheet" href="../assets/css/econ.css"><div class="ec">' + B.series_box(n) + body
            + B.sources_html(order) + B.series_nav(n) + NOTE.format(calc=CALC_NOTE if has_js else '', ns=NOSCRIPT if has_js else '') + '</div>'
            + (f'\n<script src="../assets/js/econ.js" defer></script>\n<script src="../assets/js/bc{n}.js" defer></script>' if has_js else ""))
    if has_js:
        js = (f"/* Business Central series Part {n}: calculator (source: content/articles/bc/p{n}.py, written by bc_articles.py). "
              f"Needs econ.js. */\n(function(){{\n{mod.SCRIPT.strip()}\n}})();\n")
        open(os.path.join(ROOT, "assets", "js", f"bc{n}.js"), "w", encoding="utf-8").write(js)
    for name, svg in getattr(mod, "SWIM", {}).items():
        export_png(f"part{n}-{name}", svg)
    rel = [B.SLUGS[p] for p in sorted(B.LIVE) if p != n]
    return dict(slug=mod.SLUG, title=mod.TITLE, desc=mod.DESC, cats=CATS, tags=mod.TAGS, body=body, date=DATE,
                author="Quak Foo Lee", read=f"{mod.READ} min read", order=n, cover_label="Business Central",
                related=rel, series={"name": B.SER_NAME, "part": n, "of": B.OF})


if __name__ == "__main__":
    parts = [int(a) for a in sys.argv[1:]] or sorted(B.LIVE)
    for n in parts:
        a = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", a["body"], flags=re.S)).split())
        print("wrote", a["slug"], "| desc", len(a["desc"]), "| words", words)
