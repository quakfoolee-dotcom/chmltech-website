"""AI Readiness series (V5, 2026-12-23): nine Insights articles on the hands-on work of getting ready for AI.
Usage: python3 content/articles/air_articles.py [part ...]            writes content/articles/<slug>.json, assets/js/air{n}.js, assets/css/air{n}.css
       python3 content/articles/air_articles.py --preview [part ...]  also writes post/<slug>.html only (no listing, cover or sitemap change)
To publish: add_article.py for new parts, refresh_article.py for Parts 1 and 4 (same address), then seo_pass.py."""
import importlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "air")); sys.path.append(os.path.join(ROOT, "content", "gen"))
import aircommon as A
NOTE = ('<noscript><p class="ec-note">The interactive tools on this page need JavaScript. The text and tables carry every figure.</p></noscript>')


def article(n):
    m = importlib.import_module(f"p{n}")
    body, order = A.finalize(m.BODY.strip()); src = dict(A.SOURCES); src.update(getattr(m, "SRC", {}))
    body = body.replace("Alderlight Fixtures's", "Alderlight's")
    body = re.sub(r'<caption class="tcap">(.*?)</caption>', r'<caption class="tcap"><span>\1</span></caption>', body, flags=re.S)
    body = re.sub(r'(<tr class="(?:total)?">)<td class=""', r'\1<td role="rowheader" class=""', body)
    body = re.sub(r'<p class="calc-t"([^>]*)>(.*?)</p>', r'<h3 class="calc-t"\1>\2</h3>', body)
    body = body.replace('<section class="calc', '<section data-clarity-mask="True" class="calc')   # keeps tool entries and results out of analytics recordings
    left = re.findall(r'\{(?:cite|plink|CASE)\b[^}]*\}', body)
    if left: raise SystemExit(f"Part {n}: unrendered template code: {left[:3]}")
    css = '<link rel="stylesheet" href="../assets/css/econ.css"><link rel="stylesheet" href="../assets/css/ail.css">'
    css += '<link rel="stylesheet" href="../assets/css/air.css">'
    scr = '\n<script src="../assets/js/air.js" defer></script>'
    if getattr(m, "CSS", "").strip():
        open(os.path.join(ROOT, "assets/css", f"air{n}.css"), "w").write(f"/* AI Readiness series Part {n} (source: content/articles/air/p{n}.py) */\n" + m.CSS.strip() + "\n")
        css += f'<link rel="stylesheet" href="../assets/css/air{n}.css">'
    if getattr(m, "SCRIPT", "").strip():
        open(os.path.join(ROOT, "assets/js", f"air{n}.js"), "w").write(f"/* AI Readiness series Part {n} (source: content/articles/air/p{n}.py) */\n(function(){{\n{m.SCRIPT.strip().replace(chr(65)+"lderlight Fixtures's", "Alderlight's")}\n}})();\n")
        scr += f'\n<script src="../assets/js/air{n}.js" defer></script>'
    body = css + '<div class="ec ail air">' + A.series_box(n) + A.DISC_TOP + body + A.sources_html(order, src) + A.DISCLAIMER + A.series_nav(n) + NOTE + "</div>" + scr
    a = dict(slug=A.SLUGS[n], title=m.TITLE, desc=m.DESC, cats=["artificial-intelligence", "strategy"], tags=m.TAGS, body=body, date="2026-12-23",
             author="Quak Foo Lee", order=n, cover_label="AI Readiness", related=[A.SLUGS[p] for p in A.SLUGS if p != n][:3],
             series={"name": A.SER_NAME, "part": n, "of": A.OF})
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", body, flags=re.S)).split())
    a["read"] = f"{max(1, round(words / 230))} min read"
    if n in (1, 4): a["date"], a["updated"] = "2026-06-16", "2026-12-23"
    return a, words


if __name__ == "__main__":
    prev = "--preview" in sys.argv
    open(os.path.join(ROOT, "assets/css/air.css"), "w").write(A.SHARED_CSS); open(os.path.join(ROOT, "assets/js/air.js"), "w").write(A.SHARED_JS)
    for n in [int(x) for x in sys.argv[1:] if x.isdigit()] or list(range(1, A.OF + 1)):
        a, w = article(n)
        json.dump(a, open(os.path.join(HERE, a["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", a["slug"], "| title", len(a["title"]), "| desc", len(a["desc"]), "| words", w)
        if prev:
            import add_article as G
            L = G.rd("insights.html"); G.post_page(a, L, G.total_of(L)); print("  preview post/" + a["slug"] + ".html")
