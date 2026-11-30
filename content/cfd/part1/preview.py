"""Write content/cfd/previews/part1.html from content/articles/<slug>.json (served from the repo root)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
slug = "what-cfd-is-and-when-it-is-worth-paying-for"
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "content", "articles", slug + ".json")
a = json.load(open(src, encoding="utf-8"))
body = a["body"].replace('"../assets/', '"../../../assets/').replace('href="../post/', 'href="../../../post/')
body = body.replace('<a href="', '<a href="../../../post/').replace('href="../../../post/../../../', 'href="../../../').replace('href="../../../post/http', 'href="http')
page = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Preview: {a['title']}</title>
<link rel="stylesheet" href="../../../assets/css/styles.css"><link rel="stylesheet" href="../../../assets/css/oee.css"></head>
<body><main id="main"><section class="page-hero dark" style="padding-bottom:72px"><div class="container stack-lg">
<p class="series" style="margin:0;font-size:15px;font-weight:600;letter-spacing:.03em;color:var(--green)">{a['series']['name']} · Part {a['series']['part']} of {a['series']['of']}</p>
<h1 class="h-xl" style="font-size:clamp(34px,4.4vw,54px)">{a['title']}</h1><p class="post-meta"><span>{a['author']}</span><span>{a['date']}</span><span>{a['read']}</span></p></div></section>
<section class="section" style="padding-top:56px"><div class="container layout-aside"><article class="prose">{body}</article></div></section></main></body></html>"""
out = os.path.join(ROOT, "content", "cfd", "previews", "part1.html")
open(out, "w", encoding="utf-8").write(page); print("wrote", out)
