"""python3 content/articles/phys/build.py N  ->  content/articles/<slug>.json, post/<slug>.html and the cover.
Draft build: never touches insights.html, the sitemap or any other page, so nine builds can run at once."""
import importlib, json, os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..")); os.chdir(ROOT)
sys.path[:0] = [HERE, os.path.join(ROOT, "content", "gen")]
import pcommon as P, add_article as A
def build(n):
    m = importlib.import_module(f"p{n}"); body, order = P.finalize(m.body(), getattr(m, "SOURCES", {}))
    words = len(html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style|svg)[\s\S]*?</\1>", "", body.split('<h2>The series')[0]))).split())
    s, t, _ = P.PARTS[n]; M = m.META
    a = dict(slug=s, title=t, desc=M["desc"], cats=M["cats"], tags=M["tags"], body=body.strip(), date=P.DATE, author="Quak Foo Lee",
             read=f"{max(5, round(words / 220))} min read", series=dict(name=P.NAME, part=n, of=P.OF), cover_label="Physical AI",
             related=[P.slug(k) for k in M.get("related", []) if k in P.PARTS] + [P.JOURNAL[k][0] for k in M.get("journal", [])])
    json.dump(a, open(f"content/articles/{s}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lst = A.rd("insights.html"); A.post_page(a, lst, A.total_of(lst)); A.cover(a)
    import article_toc                                   # this article's own contents list, not the page shell's
    f = f"post/{s}.html"; h, _ = article_toc.build(open(f, encoding="utf-8").read()); open(f, "w", encoding="utf-8").write(h)
    print(f"Part {n}: post/{s}.html | {words} words | {len(order)} sources | desc {len(a['desc'])} chars"); return a
if __name__ == "__main__":
    for x in sys.argv[1:]: build(int(x))
