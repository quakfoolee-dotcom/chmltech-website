"""Builds the private review copy: index + nine parts + only the assets they use; other site links go to the live site."""
import os,re,shutil,sys,html
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..","..","..")); os.chdir(ROOT); sys.path.insert(0,HERE)
import pcommon as P, json
VER=sys.argv[1]; OUT=f"/home/claude/drafts/review_{VER}"; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
LIVE="https://www.chmltech.com/"; mine={P.slug(n):n for n in P.PARTS}; need=set(); head=foot=None
def fix(s):
    s=re.sub(r'<!--exam-hub:post-->.*?<!--/exam-hub:post-->','',s,flags=re.S)
    s=re.sub(r'<script>\(function\(c,l,a,r,i,t,y\).*?</script>','',s,flags=re.S); s=re.sub(r'<script type="application/ld\+json".*?</script>','',s,flags=re.S)
    def r(m):
        a,u=m.group(1),m.group(2)
        if u.startswith(("http","#","mailto:","data:")): return m.group(0)
        q=u.split("?")[0]
        if q.startswith("../assets/") or q=="../favicon.ico":
            need.add(q[3:]); return f'{a}="{q[3:]}"'
        b=os.path.basename(q.split("#")[0]).replace(".html","")
        if b in mine: return f'{a}="{b}.html"'
        return f'{a}="{LIVE}{u[3:]}"' if u.startswith("../") else f'{a}="{LIVE}post/{u.replace(".html","")}"'
    s=re.sub(r'\b(href|src)="([^"]*)"',r,s)
    return s.replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex">',1)
rows=""; st=None
for n,(sl,t,g) in P.PARTS.items():
    s=fix(open(f"post/{sl}.html",encoding="utf-8").read())
    bar=f'<div style="background:#FBEBD3;color:#7A4705;padding:8px 20px;font:600 14px/1.4 Inter,sans-serif;text-align:center">Draft {VER} for review, not published. <a href="index.html" style="color:inherit">All nine parts</a></div>'
    s=re.sub(r'(<body[^>]*>)',lambda m:m.group(1)+bar,s,count=1); open(f"{OUT}/{sl}.html","w",encoding="utf-8").write(s)
    if n==1: head=s.split('<main',1)[0]; foot='</main>'+s.split('</main>',1)[1]
    a=json.load(open(f"content/articles/{sl}.json",encoding="utf-8")); c=f"assets/media/covers/thumbs/{sl}.jpg"; need.add(c)
    if g!=st: rows+=("</div>" if st else "")+f'<h2 class="h-md" style="margin:40px 0 16px">{g}</h2><div class="grid grid-3">'; st=g
    rows+=f'<article class="article"><div class="thumb"><img src="{c}" alt="" width="600" height="338"></div><div class="body"><p class="cat-label">Part {n}</p><h3><a href="{sl}.html">{html.escape(t)}</a></h3><p class="muted">{html.escape(a["desc"])}</p><p class="meta">{a["read"]}</p></div></article>'
head=re.sub(r'<title>.*?</title>','<title>Physical AI series review</title><meta name="claude:search" content="Review copy of a nine-part article series on Physical AI for small and mid-sized manufacturers. A contents page links to nine illustrated articles with interactive figures.">',head,flags=re.S)
head=re.sub(r'<meta (name="description"|property="og:|property="article:|name="twitter:)[^>]*>|<link rel="canonical"[^>]*>','',head)
open(f"{OUT}/index.html","w",encoding="utf-8").write(head+f'<main id="main"><section class="section"><div class="container"><h1 class="h-xl">Physical AI, from theory to the shop floor</h1><p class="lead">Nine articles for owners and plant engineers: what is real, what it costs and what to do first.</p>{rows}</div></div></section>'+foot)
done=set()
while need-done:
    for u in sorted(need-done):
        done.add(u); d=f"{OUT}/{u}"; os.makedirs(os.path.dirname(d) or OUT,exist_ok=True); shutil.copy(u,d)
        if u.endswith(".css"):
            for x in re.findall(r'url\(["\']?(?!data:|http|#)([^)"\']+)',open(u,encoding="utf-8").read()): need.add(os.path.normpath(os.path.join(os.path.dirname(u),x.split("?")[0].split("#")[0])))
print(len(done),"assets",sum(os.path.getsize(os.path.join(a,f)) for a,_,fs in os.walk(OUT) for f in fs)//1024,"KB")
