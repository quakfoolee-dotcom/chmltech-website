"""Write content/cfd/previews/part4.html: the article body in a minimal page, paths rewritten for serving from the repo root."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
a = json.load(open(os.path.join(ROOT, "content", "articles", "turbulence-models-in-plain-language.json"), encoding="utf-8"))
import re
body = a["body"].replace('"../assets/', '"../../../assets/')
body = re.sub(r'<a href="(?!https?:|#|\.\./)', '<a href="../../../post/', body)
page = f"""<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Preview: {a['title']}</title>
<link rel="stylesheet" href="../../../assets/css/styles.css"><link rel="stylesheet" href="../../../assets/css/oee.css"></head>
<body><main><div class="container" style="max-width:860px;padding:32px 20px"><article class="prose">
<p class="series">{a['series']['name']} · Part {a['series']['part']} of {a['series']['of']}</p>
<h1>{a['title']}</h1>
{body}
</article></div></main></body></html>"""
open(os.path.join(ROOT, "content", "cfd", "previews", "part4.html"), "w", encoding="utf-8").write(page)
print("preview written", len(page))
