"""Headless check and PDF print of the Issue 25 page (Chmltech Online Journal, Vol. 106, Issue 25).
Serves a site root, loads post/<slug>.html at 1280 and 390 px wide, reports console errors, failed requests, horizontal
overflow, KaTeX errors and raw placeholders, moves the interactive figure's sliders, saves screenshots, and prints the
page to a Letter PDF with the journal's running footer.
Usage: python3 check_page.py <site root> <shots dir> <pdf out>"""
import http.server, json, os, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

SLUG = "ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail"
FOOT = ('<div style="font-size:8px;width:100%;padding:0 0.6in;color:#555;display:flex;justify-content:space-between;'
        'font-family:Inter,Arial,sans-serif"><span>Chmltech Online Journal · Vol. 106, Issue 25</span>'
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>')


def main(root, shots, pdf):
    os.makedirs(shots, exist_ok=True)
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=root)
    handler.log_message = lambda *a: None
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler); port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}/post/{SLUG}.html"
    report = {}
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            for w in (1280, 390):
                pg = b.new_page(viewport={"width": w, "height": 900})
                errs, fails = [], []
                pg.on("console", lambda m, e=errs: e.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda x, e=errs: e.append(str(x)))
                pg.on("requestfailed", lambda r, f=fails: f.append(r.url) if "clarity" not in r.url else None)
                pg.goto(url, wait_until="networkidle"); pg.wait_for_timeout(2500)
                r = pg.evaluate("""() => ({
                    overflow: document.documentElement.scrollWidth - window.innerWidth,
                    katex: document.querySelectorAll('.katex').length,
                    katexErr: document.querySelectorAll('.katex-error').length,
                    raw: (document.body.innerText.match(/<<\\w+>>/g) || []).length,
                    live: !!document.querySelector('[id*="sur25"], .sur25, #sur25'),
                    sliders: document.querySelectorAll('input[type=range]').length,
                    canvases: document.querySelectorAll('figure canvas, figure svg').length })""")
                # interactive figure: move every slider, read any changed readout
                moved = 0
                for s in pg.query_selector_all("input[type=range]"):
                    try:
                        s.scroll_into_view_if_needed()
                        s.evaluate("el => { el.value = el.max; el.dispatchEvent(new Event('input', {bubbles:true})); }"); moved += 1
                    except Exception as ex: errs.append("slider: " + str(ex)[:80])
                pg.wait_for_timeout(600)
                r.update(errors=errs, failed=fails, moved=moved)
                fig = pg.query_selector("figure:has(input[type=range])")
                if fig:
                    fig.scroll_into_view_if_needed(); fig.screenshot(path=os.path.join(shots, f"live_{w}.png"))
                pg.screenshot(path=os.path.join(shots, f"top_{w}.png"))
                report[w] = r
                if w == 1280:
                    pg.emulate_media(media="print")
                    pg.pdf(path=pdf, format="Letter", print_background=True, display_header_footer=True,
                           header_template="<span></span>", footer_template=FOOT,
                           margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
                pg.close()
            b.close()
    finally:
        httpd.shutdown()
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
