"""python3 content/articles/phys/check.py N [--js "code run in the page before the shots"] [--el CSS_SELECTOR]
Text checks, then desktop (1280) and phone (390) loads: console errors, sideways overflow, figure screenshots in /home/claude/drafts/shots/.
At most two browsers run at once across all agents (file locks)."""
import argparse, fcntl, functools, html, http.server, os, re, sys, threading, time
ap = argparse.ArgumentParser(); ap.add_argument("n", type=int); ap.add_argument("--js", default=""); ap.add_argument("--el", default=".ph-fig, .oee-calc"); o = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..")); sys.path.insert(0, HERE)
import pcommon as P
s = P.slug(o.n); raw = open(f"{ROOT}/post/{s}.html", encoding="utf-8").read(); art = raw.split('<article class="prose">')[1].split("</article>")[0]
txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", "", art))); bad = []
for w in ["BDC", "Burnaby", "delve", "leverag", "game-chang", "revolutioni", "cutting-edge", "seamless", "unlock", "landscape", "\u2014", "in today's", "P.Eng"]:
    for m in re.finditer(re.escape(w), txt, re.I): bad.append(f"wording '{w}': ...{' '.join(txt[max(0, m.start()-40):m.end()+30].split())}...")
for h in re.findall(r'href="([^"#?]+\.html)', art):
    f = os.path.normpath(os.path.join(ROOT, "post", h))
    if not h.startswith("http") and not os.path.exists(f) and os.path.basename(f)[:-5] not in [P.slug(k) for k in P.PARTS]: bad.append("dead link " + h)
if "@@" in art: bad.append("unfilled marker @@")
for m in re.finditer(r"<table>.*?</table>", art, re.S):
    if "oee-cap" not in art[max(0, m.start()-260):m.start()]: bad.append("table without a caption above it")
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
lk = None
while lk is None:
    for i in (1, 2):
        f = open(f"/tmp/phys-browser-{i}.lock", "w")
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); lk = f; break
        except OSError: f.close()
    else: time.sleep(2)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    for tag, w, h in (("desk", 1280, 900), ("phone", 390, 844)):
        pg = b.new_page(viewport={"width": w, "height": h}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 and "127.0.0.1" in r.url else None)
        pg.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
        pg.goto(f"http://127.0.0.1:{srv.server_port}/post/{s}.html", wait_until="load", timeout=90000); pg.wait_for_timeout(1500)
        if o.js: pg.evaluate(o.js); pg.wait_for_timeout(900)
        ov = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
        if ov > 1: bad.append(f"{tag}: page overflows sideways by {ov}px")
        for i, e in enumerate(pg.query_selector_all(f"article.prose :is({o.el}, figure)")):
            try:
                e.scroll_into_view_if_needed(timeout=9000); pg.wait_for_timeout(500); e.screenshot(path=f"/home/claude/drafts/shots/p{o.n}-{tag}-{i}.png", timeout=60000)
            except Exception as x: bad.append(f"{tag} figure {i}: {str(x)[:120]}")
        bad += [f"{tag} error: {x[:220]}" for x in dict.fromkeys(errs)]; pg.close()
    b.close()
print("\n".join(bad) if bad else "all checks pass"); print("shots:", ", ".join(sorted(x for x in os.listdir("/home/claude/drafts/shots") if x.startswith(f"p{o.n}-"))))
