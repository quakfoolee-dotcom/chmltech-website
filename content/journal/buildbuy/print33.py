"""Print Vol. 106 Issue 29 with the site's print_pdf settings, letting long tables split
across pages (rows kept whole) so tall tables do not leave half-empty pages."""
import sys
sys.path.insert(0, "/home/claude/chmltech-website/content/journal/proc")
import print_pdf as pp
from playwright.sync_api import sync_playwright
import http.server, socketserver, threading
from functools import partial

root = "/home/claude/chmltech-website"
slug = "build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent"
out = sys.argv[1]
h = partial(http.server.SimpleHTTPRequestHandler, directory=root); h.log_message = lambda *a: None
srv = socketserver.TCPServer(("127.0.0.1", 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/post/{slug}.html", wait_until="networkidle")
    pg.wait_for_timeout(2500); pg.emulate_media(media="print")
    pg.add_style_tag(content="h2{break-after:avoid;page-break-after:avoid} .j-refs h2 + ol > li:first-child{break-before:avoid}"
                             " .j-table{break-inside:auto} .j-table tr{break-inside:avoid} #table-4,#table-5{break-inside:avoid} .j-table figcaption{break-after:avoid}")
    pg.evaluate("""() => document.querySelectorAll('section.section').forEach(s => {
        const e = s.querySelector('.eyebrow'); if (e && /Test what you have read/i.test(e.textContent)) s.remove(); })""")
    pg.pdf(path=out, format="Letter", print_background=True, display_header_footer=True, header_template="<span></span>",
           footer_template=pp.footer(106, 33), margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
    b.close()
srv.shutdown(); print(out)
