"""Profitability series (V5.114): five Insights articles on SME profitability.

Part 1 revenue quality, Part 2 gross margin and the margin bridge, Part 3 opex and operating leverage,
Part 4 operating EBITDA normalized, Part 5 contribution margin and break-even. Same worked example as the
Working capital series: Fraser Precision Fabricators ($10M make-to-order steel fabricator) and Pacific Harbour Supply
($20M MRO distributor), illustrative Vancouver companies. Every number comes from content/articles/pf/pmodel.py.

Sources: content/articles/pf/q1.py ... q5.py, helpers pf/pfcommon.py. Styles assets/css/wc.css and shared calculator
helpers assets/js/wc.js (both shared with the Working capital series); calculators assets/js/pf1.js ... pf5.js
(written by this script). Red team reports (finance; pages and calculators) were applied before publication;
changelog: content/articles/pf/CHANGELOG_Profitability.md.

Usage: python3 content/articles/pf_articles.py
       for s in <the five slugs>; do python3 content/gen/add_article.py $s; done   (run twice so "related" cards fill)
       python3 content/gen/seo_pass.py .
"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pf"))
import pfcommon as W

DATE = "2026-12-04"
SER_NAME = "Profitability series"
CATS = ["financial-management", "strategy"]

META = {
    1: dict(desc="How to judge SME revenue quality: real growth after price increases, gross profit per employee, customer concentration and repeat revenue. With a calculator.",
            tags=["revenue quality", "real growth", "customer concentration", "gross profit per employee", "repeat revenue", "SME finance"]),
    2: dict(desc="What gross margin measures, what belongs in COGS, and how to build a gross profit bridge (volume, price, mix, cost, labour) for an SME. With a calculator.",
            tags=["gross margin", "margin bridge", "price volume mix", "cost of goods sold", "pricing", "SME finance"]),
    3: dict(desc="Operating expenses, the fixed and variable cost split, and operating leverage: why a 10% change in sales moves SME profit far more. With a calculator.",
            tags=["operating leverage", "opex", "fixed and variable costs", "contribution", "EBITDA", "SME finance"]),
    4: dict(desc="How to normalize EBITDA for owner pay, one-off items and related-party rent, how buyers and lenders use it, and why EBITDA is not cash. With a calculator.",
            tags=["normalized EBITDA", "adjusted EBITDA", "business valuation", "quality of earnings", "free cash flow", "SME finance"]),
    5: dict(desc="Contribution margin vs gross margin, break-even revenue, margin of safety, the true cost of a discount and contribution per bottleneck hour. With a calculator.",
            tags=["contribution margin", "break-even", "margin of safety", "discount", "bottleneck", "SME finance"]),
}
NOTE = ('<p class="wc-note"><em>Fraser Precision Fabricators and Pacific Harbour Supply are illustrative companies. '
        'The calculators are screening tools and do not replace advice from your accountant, banker or a business valuator.</em></p>'
        '<noscript><p class="wc-note">The calculator on this page needs JavaScript. The tables show the worked example.</p></noscript>')


def math(body):
    body = re.sub(r'\[\[M:(.+?)\]\]', lambda m: f'<p class="eq">\\[{m.group(1)}\\]</p>', body, flags=re.S)
    return re.sub(r'\[\[m:(.+?)\]\]', lambda m: f'\\({m.group(1)}\\)', body, flags=re.S)


def mathjs():
    return ('\n<link rel="stylesheet" href="../assets/js/vendor/katex/katex.min.css">'
            '\n<script src="../assets/js/vendor/katex/katex.min.js" defer></script>'
            '\n<script src="../assets/js/vendor/katex/auto-render.min.js" defer></script>'
            '\n<script src="../assets/js/math.js" defer></script>')


def article(n):
    mod = importlib.import_module(f"q{n}")
    assert mod.SLUG == W.SLUGS[n], (mod.SLUG, W.SLUGS[n])
    body = ('<link rel="stylesheet" href="../assets/css/wc.css"><div class="wc">' + W.series_box(n) + math(mod.BODY).strip()
            + NOTE + '</div>' + mathjs()
            + f'\n<script src="../assets/js/wc.js" defer></script>\n<script src="../assets/js/pf{n}.js" defer></script>')
    js = f"/* Profitability series Part {n}: calculator (source: content/articles/pf/q{n}.py, written by pf_articles.py). Needs wc.js. */\n(function(){{\n{mod.SCRIPT.strip()}\n}})();\n"
    open(os.path.join(ROOT, "assets", "js", f"pf{n}.js"), "w", encoding="utf-8").write(js)
    rel = [W.SLUGS[p] for p in range(1, 6) if p != n]          # the other four parts, in series order
    return dict(slug=mod.SLUG, title=mod.TITLE, desc=META[n]["desc"], cats=CATS, tags=META[n]["tags"], body=body, date=DATE,
                author="Quak Foo Lee", read=f"{mod.READ} min read", order=n, cover_label="Profitability for SMEs",
                related=rel, series={"name": SER_NAME, "part": n, "of": 5})


if __name__ == "__main__":
    for n in range(1, 6):
        a = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", a["slug"], "| desc", len(a["desc"]), "| words", len(re.sub(r"<[^>]+>", " ", a["body"]).split()))
