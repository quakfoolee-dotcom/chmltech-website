"""Working Capital series (V5.99): five Insights articles on operating working capital for SMEs.

Part 1 operating working capital, Part 2 receivable days (DSO), Part 3 inventory days and turnover,
Part 4 payable days (DPO), Part 5 the cash conversion cycle. One worked example runs through all five:
Fraser Precision Fabricators ($10M make-to-order steel fabricator) and Pacific Harbour Supply ($20M MRO distributor),
both illustrative Vancouver companies. Every number comes from content/articles/wc/model.py.

Sources: content/articles/wc/p1.py ... p5.py, shared helpers wc/wccommon.py, styles assets/css/wc.css,
calculators assets/js/wc.js (shared) and assets/js/wc1.js ... wc5.js (written by this script).
Red team reports (finance; pages and calculators) were applied before publication; changelog:
content/articles/wc/CHANGELOG_Working_Capital.md.

Usage: python3 content/articles/wc_articles.py
       for s in <the five slugs>; do python3 content/gen/add_article.py $s; done   (run twice so "related" cards fill)
       python3 content/gen/seo_pass.py .
"""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "wc"))
import wccommon as W

DATE = "2026-12-02"
SER_NAME = "Working capital series"
CATS = ["financial-management", "operational-efficiency"]

META = {
    1: dict(desc="What operating working capital is, how it differs from accounting working capital, and why a growing SME needs more cash. Worked example and calculator.",
            tags=["working capital", "operating working capital", "cash flow", "SME finance", "cash conversion cycle", "growth"]),
    2: dict(desc="How to measure days sales outstanding, best possible DSO and days delinquent, find where the days go and get paid sooner. Worked example and calculator.",
            tags=["DSO", "days sales outstanding", "accounts receivable", "collections", "cash flow", "SME finance"]),
    3: dict(desc="Days inventory on hand, inventory turnover, GMROI and carrying cost, and how much cash a realistic inventory target releases. Worked example and calculator.",
            tags=["inventory turnover", "days inventory on hand", "DIO", "GMROI", "carrying cost", "working capital"]),
    4: dict(desc="How to measure payable days, pay on the due date, negotiate terms fairly and decide when an early-payment discount beats holding the cash. With a calculator.",
            tags=["DPO", "days payable outstanding", "accounts payable", "early payment discount", "2/10 net 30", "supplier terms"]),
    5: dict(desc="The cash conversion cycle (DSO + DIO − DPO), how to value it correctly, and a 90-day working capital plan and monthly scorecard for SMEs. With a calculator.",
            tags=["cash conversion cycle", "CCC", "working capital", "DSO DIO DPO", "cash flow", "KPI scorecard"]),
}
NOTE = ('<p class="wc-note"><em>Fraser Precision Fabricators and Pacific Harbour Supply are illustrative companies. '
        'The calculators are screening tools and do not replace advice from your accountant or banker.</em></p>'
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
    mod = importlib.import_module(f"p{n}")
    assert mod.SLUG == W.SLUGS[n], (mod.SLUG, W.SLUGS[n])
    body = ('<link rel="stylesheet" href="../assets/css/wc.css"><div class="wc">' + W.series_box(n) + math(mod.BODY).strip()
            + W.series_nav(n) + NOTE + '</div>' + mathjs()
            + f'\n<script src="../assets/js/wc.js" defer></script>\n<script src="../assets/js/wc{n}.js" defer></script>')
    js = f"/* Working capital series Part {n}: calculator (source: content/articles/wc/p{n}.py, written by wc_articles.py). Needs wc.js. */\n(function(){{\n{mod.SCRIPT.strip()}\n}})();\n"
    open(os.path.join(ROOT, "assets", "js", f"wc{n}.js"), "w", encoding="utf-8").write(js)
    rel = [W.SLUGS[p] for p in range(1, 6) if p != n]          # V5.100: the other four parts, in series order
    return dict(slug=mod.SLUG, title=mod.TITLE, desc=META[n]["desc"], cats=CATS, tags=META[n]["tags"], body=body, date=DATE,
                author="Quak Foo Lee", read=f"{mod.READ} min read", order=n, cover_label="Working Capital for SMEs",
                related=rel, series={"name": SER_NAME, "part": n, "of": 5})


if __name__ == "__main__":
    for n in range(1, 6):
        a = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", a["slug"], "| desc", len(a["desc"]), "| words", len(re.sub(r"<[^>]+>", " ", a["body"]).split()))
