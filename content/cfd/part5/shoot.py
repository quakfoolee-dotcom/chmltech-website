"""Browser check of the Part 5 preview: console errors, each figure view, 1280 and 390 px. Screenshots in content/cfd/part5/shots/.
Usage: python3 content/cfd/part5/shoot.py [port]   (serves the repo root itself, then stops)"""
import http.server, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
SHOTS = os.path.join(HERE, "shots"); os.makedirs(SHOTS, exist_ok=True)


class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(self, *a): pass


srv = socketserver.TCPServer(("127.0.0.1", PORT), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h in ((1280, 900), (390, 844)):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.on("console", lambda m: errs.append(f"{w}px console {m.type}: {m.text}") if m.type in ("error", "warning") and "willReadFrequently" not in m.text else None)
            pg.on("pageerror", lambda e: errs.append(f"{w}px pageerror: {e}"))
            pg.goto(f"http://127.0.0.1:{PORT}/content/cfd/previews/part5.html", wait_until="networkidle")
            pg.locator(".cfd5-stage").scroll_into_view_if_needed(); pg.wait_for_timeout(2500)
            # cold load, no clicks: the figure must be running on its own
            cold = pg.evaluate("""() => { const c = document.querySelector('#cfd5 canvas'), g = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
                let h = 0; for (let i = 0; i < g.length; i += 97) h = (h * 31 + g[i]) | 0;
                return {hash: h, v1: document.getElementById('cfd5-v1').textContent, wait: document.getElementById('cfd5-wait').hidden,
                        bar: document.getElementById('cfd5-bar').style.width}; }""")
            pg.wait_for_timeout(1200)
            h2 = pg.evaluate("""() => { const c = document.querySelector('#cfd5 canvas'), g = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
                let h = 0; for (let i = 0; i < g.length; i += 97) h = (h * 31 + g[i]) | 0; return h; }""")
            print(w, "px cold load:", cold, "animating:", h2 != cold["hash"])
            if cold["v1"] in ("–", "") or not cold["wait"] or h2 == cold["hash"] or not cold["bar"]: errs.append(f"{w}px: figure not running on cold load")
            tabs = pg.evaluate("""() => [...document.querySelectorAll('article table')].map(t => { const p = t.parentElement; return [t.scrollWidth, t.clientWidth, p.scrollWidth, p.clientWidth]; })""")
            print(w, "px tables [scrollW, clientW, parent scrollW, parent clientW]:", tabs)
            kat = pg.evaluate("document.querySelectorAll('.katex').length")
            over = pg.evaluate("""() => { const a = document.querySelector('article'); const W = a.getBoundingClientRect().width; const bad = [];
                a.querySelectorAll('table, figure, .cfd5-box').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > W + 1) bad.push(e.tagName + ' ' + Math.round(r.width) + '>' + Math.round(W)); });
                return bad; }""")
            print(w, "px: KaTeX nodes", kat, "overflow", over[:6])
            pg.screenshot(path=os.path.join(SHOTS, f"page_{w}.png"), full_page=True)
            fig = pg.locator("#cfd5"); fig.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
            fig.screenshot(path=os.path.join(SHOTS, f"fig_tour_{w}.png"))
            for c in ("lam", "turb", "bend", "all"):
                pg.click(f'#cfd5 [data-case="{c}"]'); pg.wait_for_timeout(900)
                vals = pg.evaluate("[1,2,3,4,5,6].map(i => document.getElementById('cfd5-k'+i).textContent + ': ' + document.getElementById('cfd5-v'+i).textContent)")
                print(" ", c, "|", " | ".join(vals))
                fig.screenshot(path=os.path.join(SHOTS, f"fig_{c}_{w}.png"))
            pg.click('#cfd5 [data-case="turb"]'); pg.fill("#cfd5-flow", "88"); pg.dispatch_event("#cfd5-flow", "input"); pg.wait_for_timeout(600)
            print("  turb 88% |", pg.inner_text("#cfd5-chip"), "|", pg.inner_text("#cfd5-v1"), pg.inner_text("#cfd5-v2"), pg.inner_text("#cfd5-v3"))
            fig.screenshot(path=os.path.join(SHOTS, f"fig_turb88_{w}.png"))
            pg.close()
        b.close()
finally:
    srv.shutdown()
print("ERRORS:", errs if errs else "none")
