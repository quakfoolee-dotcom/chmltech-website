"""Links to the Reorder Point & Safety Stock Calculator (reorder-point-safety-stock-calculator.html), V5.101.

One source for every placement, used by the generators and by apply() for the rendered pages:
  * Inventory series posts 1-4 (content/articles/inventory_articles.py): a box right after the
    template download box.
  * Inventory series post 5, reorder point and EOQ (inventory2_articles.py): a box before
    "Setting the rules in your system".
  * Solutions (build_v3.py): a section before "All solutions".
  * WMS demo page (wms_demo_page.py): a box after "More on running a better warehouse".
The boxes reuse the .wms-cta styles in assets/css/styles.css.

apply() is idempotent (it looks for data-rc-link) and updates both the article JSON sources and the
rendered pages:  python3 content/gen/reorder_calc_links.py
"""
import glob, os, re, sys

MARK = 'data-rc-link="1"'
PAGE = "reorder-point-safety-stock-calculator.html"
SHOT = "assets/media/reorder-calculator/reorder-calculator-screenshot.webp"


def box(prefix="", eyebrow="Free calculator", title="Run the method on your own data",
        text="Upload a sales and stock export to the free Reorder Point &amp; Safety Stock Calculator. It applies the "
             "same ABC and safety stock method to every item, suggests order quantities and explains each line. "
             "Your file stays in your browser."):
    return (f'<aside class="wms-cta rc-cta" {MARK}><div><p class="wms-cta-eyebrow">{eyebrow}</p>'
            f'<p class="wms-cta-title">{title}</p><p>{text}</p></div>'
            f'<a class="btn" href="{prefix}{PAGE}">Open the calculator</a></aside>\n')


ARTICLE = box("../")
ARTICLE_ROP = box("../", title="Get reorder points for every item at once",
                  text="The free Reorder Point &amp; Safety Stock Calculator applies this method to a whole sales and stock "
                       "export: reorder points, order quantities rounded to pack sizes and draft purchase orders by supplier. "
                       "Your file stays in your browser.")
WMS = box("", eyebrow="Free tool", title="Know what to order, not just where it is",
          text="A WMS tells you what is on the shelf. The free Reorder Point &amp; Safety Stock Calculator tells you what to "
               "order next and how much, from a sales and stock export.")
SOLUTIONS = (f'<section class="section" {MARK}><div class="container feature-split">'
             '<div class="stack-lg"><p class="eyebrow">Free tool</p><h2 class="h-lg">Reorder Point &amp; Safety Stock Calculator.</h2>'
             '<p class="muted" style="font-size:17px">Upload a sales and stock export and get ABC classes, safety stock, reorder points '
             'and draft purchase orders, with the reason for every line. Free, no sign-up, and your file stays in your browser.</p>'
             f'<div class="btn-row"><a class="btn" href="{PAGE}">Open the calculator</a></div></div>'
             f'<figure class="wms-demo-shot"><a href="{PAGE}" tabindex="-1" aria-hidden="true">'
             f'<img src="{SHOT}" width="1440" height="900" loading="lazy" alt=""></a></figure>'
             '</div></section>\n')

S_ABC = ("abc-inventory-analysis", "setting-safety-stock", "abc-analysis-for-manufacturers", "safety-stock-for-manufacturers")
S_ROP = "reorder-point-and-eoq-when-to-order-and-how-much"
DL_END = re.compile(r'(<div class="j-dl-box">.*?Download template</a></div>)', re.S)
ROP_ANCHOR = re.compile(r'<h2[^>]*>Setting the rules in your system</h2>')
SOL_ANCHOR = '<section class="section sand" id="all-solutions"'
WMS_ANCHOR = re.compile(r'(<p class="muted" style="margin-top:22px">More on running a better warehouse:.*?</p>)', re.S)
# Removes exactly what the add_* functions insert, so apply() can be rerun without drift.
BLOCK = re.compile(r'\n<aside class="wms-cta rc-cta" data-rc-link="1">.*?</aside>|<section class="section" data-rc-link="1">.*?</section>\n', re.S)


def add_to_article(body, slug):
    if MARK in body: return body
    if slug in S_ABC:
        assert DL_END.search(body), f"download box missing in {slug}"
        return DL_END.sub(lambda m: m.group(1) + "\n" + ARTICLE.rstrip("\n"), body, count=1)
    if slug == S_ROP:
        assert ROP_ANCHOR.search(body), "post 5 anchor missing"
        return ROP_ANCHOR.sub(lambda m: ARTICLE_ROP.rstrip("\n") + "\n" + m.group(0), body, count=1)
    return body


def add_to_solutions(s):
    if MARK in s: return s
    assert SOL_ANCHOR in s, "Solutions anchor missing"
    return s.replace(SOL_ANCHOR, SOLUTIONS + SOL_ANCHOR, 1)


def add_to_wms(s):
    if MARK in s: return s
    assert WMS_ANCHOR.search(s), "WMS demo anchor missing"
    return WMS_ANCHOR.sub(lambda m: m.group(1) + "\n" + WMS.rstrip("\n"), s, count=1)


def _fix(text, fn, *a):
    return fn(BLOCK.sub("", text) if MARK in text else text, *a)


def apply(root):
    """Insert the current blocks into the article JSON, the rendered posts, Solutions and the WMS demo page."""
    import json
    changed = []
    for slug in S_ABC + (S_ROP,):
        for p in glob.glob(os.path.join(root, "content", "articles", slug + ".json")):
            d = json.load(open(p, encoding="utf-8")); b = _fix(d["body"], add_to_article, slug)
            if b != d["body"]:
                d["body"] = b; json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); changed.append(os.path.relpath(p, root))
        p = os.path.join(root, "post", slug + ".html")
        s = open(p, encoding="utf-8").read(); t = _fix(s, add_to_article, slug)
        if t != s: open(p, "w", encoding="utf-8").write(t); changed.append(os.path.relpath(p, root))
    for rel, fn in (("solutions.html", add_to_solutions), ("wms-demo.html", add_to_wms)):
        p = os.path.join(root, rel); s = open(p, encoding="utf-8").read(); t = _fix(s, fn)
        if t != s: open(p, "w", encoding="utf-8").write(t); changed.append(rel)
    return changed


if __name__ == "__main__":
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    print("Calculator links added to:", ", ".join(apply(root)) or "nothing (already in place)")
