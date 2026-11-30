"""Write content/cfd/previews/part3.html: the Part 3 article body in a minimal page, for review (serve the repo root)."""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
a = json.load(open(os.path.join(ROOT, "content", "articles", "the-cfd-mesh-why-the-same-problem-gives-different-answers.json"), encoding="utf-8"))
body = a["body"].replace('"../assets/', '"../../../assets/')
s = a["series"]
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PREVIEW · {html.escape(a["title"])}</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="../../../assets/css/styles.css"><link rel="stylesheet" href="../../../assets/css/oee.css"></head><body>
<main id="main"><section class="page-hero dark" style="padding-bottom:72px"><div class="container stack-lg">
<p class="series" style="margin:0;font-size:15px;font-weight:600;letter-spacing:.03em;color:var(--green)">{s["name"]} · Part {s["part"]} of {s["of"]}</p>
<h1 class="h-xl" style="font-size:clamp(34px,4.4vw,54px)">{html.escape(a["title"])}</h1>
<p class="post-meta"><span>{a["author"]}</span><span>Nov 29, 2026</span><span>{a["read"]}</span></p></div></section>
<section class="section" style="padding-top:56px"><div class="container"><article class="prose" style="max-width:760px;margin:0 auto">
{body}
</article></div></section></main></body></html>"""
os.makedirs(os.path.join(ROOT, "content", "cfd", "previews"), exist_ok=True)
open(os.path.join(ROOT, "content", "cfd", "previews", "part3.html"), "w", encoding="utf-8").write(page)
print("preview written")
