"""Writes content/cfd/previews/part2.html: the Part 2 article body in a minimal page, served from the repo root."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
a = json.load(open(os.path.join(ROOT, "content", "articles", "how-to-read-a-cfd-result-contours-vectors-and-streamlines.json"), encoding="utf-8"))
body = a["body"].replace('"../assets/', '"../../../assets/')
page = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>PREVIEW · {html.escape(a['title'])}</title>
<link rel="stylesheet" href="../../../assets/css/styles.css"><link rel="stylesheet" href="../../../assets/css/oee.css"></head><body>
<main id="main"><section class="page-hero dark" style="padding-bottom:72px"><div class="container stack-lg">
<div class="tags"><a>Process Engineering</a></div>
<p class="series" style="margin:0;font-size:15px;font-weight:600;letter-spacing:.03em;color:var(--green)">CFD series · Part 2 of 6</p>
<h1 class="h-xl" style="font-size:clamp(34px,4.4vw,54px)">{html.escape(a['title'])}</h1>
<p class="post-meta"><span>{a['author']}</span><span>Nov 29, 2026</span><span>{a['read']}</span></p></div></section>
<section class="section" style="padding-top:56px"><div class="container layout-aside"><article class="prose">
{body}
</article><aside></aside></div></section></main></body></html>"""
open(os.path.join(ROOT, "content", "cfd", "previews", "part2.html"), "w", encoding="utf-8").write(page)
print("preview written")
