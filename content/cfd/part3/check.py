"""Headless check of the Part 3 preview: console errors, figure animating, controls, layout. Screenshots to content/cfd/part3/shots/.
Usage: python3 content/cfd/part3/check.py   (starts its own static server on port 8733)"""
import os, subprocess, sys, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SH = os.path.join(HERE, "shots"); os.makedirs(SH, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8733"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
URL = "http://127.0.0.1:8733/content/cfd/previews/part3.html"
problems = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, tag in ((1280, 900, "desktop"), (390, 844, "mobile")):
            pg = b.new_page(viewport={"width": w, "height": h})
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: errs.append("failed " + r.url))
            pg.goto(URL, wait_until="networkidle")
            fig = pg.locator("#cfd3"); fig.scroll_into_view_if_needed(); time.sleep(2.5)
            a = pg.evaluate("document.getElementById('cfd3-cv').toDataURL().length")
            time.sleep(0.6)
            b2 = pg.evaluate("document.getElementById('cfd3-cv').toDataURL()")
            time.sleep(0.6)
            c2 = pg.evaluate("document.getElementById('cfd3-cv').toDataURL()")
            if b2 == c2: problems.append(f"{tag}: canvas not animating")
            fig.screenshot(path=os.path.join(SH, f"{tag}_u20.png"))
            for m in ("u160", "g40w", "g40c", "all"):
                pg.click(f'#cfd3 [data-mesh="{m}"]'); time.sleep(1.2)
                fig.screenshot(path=os.path.join(SH, f"{tag}_{m}.png"))
            say = pg.inner_text("#cfd3-say")
            pg.click('#cfd3 [data-chart="prof"]'); pg.click('#cfd3 [data-mesh="u40"]'); time.sleep(0.8)
            fig.screenshot(path=os.path.join(SH, f"{tag}_profile.png"))
            pg.uncheck("#cfd3-lines"); time.sleep(0.6); fig.screenshot(path=os.path.join(SH, f"{tag}_nolines.png"))
            n_svg = pg.evaluate("document.querySelectorAll('#cfd3-svg *').length")
            if n_svg < 20: problems.append(f"{tag}: chart nearly empty ({n_svg})")
            ov = pg.evaluate("""() => { const W = document.documentElement.clientWidth; const bad = [];
              document.querySelectorAll('.prose *').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > W + 1 && !e.closest('[style*="overflow-x:auto"]') && !e.closest('table') && !e.closest('.katex')) bad.push(e.tagName + '.' + e.className); });
              return bad.slice(0, 8); }""")
            if ov: problems.append(f"{tag}: overflow {ov}")
            katex = pg.evaluate("document.querySelectorAll('.katex').length")
            if katex < 8: problems.append(f"{tag}: equations not typeset ({katex})")
            pg.screenshot(path=os.path.join(SH, f"{tag}_page.png"), full_page=True)
            if errs: problems.append(f"{tag}: console {errs[:5]}")
            print(tag, "say:", say[:140], "| svg nodes", n_svg, "| katex", katex)
            pg.close()
        b.close()
finally:
    srv.terminate()
print("PROBLEMS:", problems or "none")
