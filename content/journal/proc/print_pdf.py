"""Print a Chmltech Online Journal paper page to its PDF (how the Vol. 106 Issue 24 and 25 PDFs are made).

Serves a site root over HTTP, opens post/<slug>.html in headless Chromium (Python Playwright), switches to print media
and prints US Letter with the journal's running footer: "Chmltech Online Journal · Vol. <V>, Issue <I>" on the left and
"Page N of M" on the right, margins 0.6 in (0.7 in at the bottom).

The page must already be built: run content/journal/proc/build.py for the paper, then content/gen/add_journal_paper.py
<slug> (in the repo or a scratch copy of it). The older journal_pdfs.js mentioned in the CHANGELOG is not in this repo.

Usage: python3 content/journal/proc/print_pdf.py <site root> <slug> <volume> <issue> [out.pdf]
       default out: <site root>/assets/journal/pdf/chmltech-journal-vol<V>-issue<I>.pdf"""
import http.server, os, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright


def footer(volume, issue):
    return ('<div style="font-size:8px;width:100%;padding:0 0.6in;color:#555;display:flex;justify-content:space-between;'
            f'font-family:Inter,Arial,sans-serif"><span>Chmltech Online Journal · Vol. {volume}, Issue {issue}</span>'
            '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>')


def main(root, slug, volume, issue, out=None):
    out = out or os.path.join(root, "assets", "journal", "pdf", f"chmltech-journal-vol{volume}-issue{issue}.pdf")
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=root)
    handler.log_message = lambda *a: None
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1280, "height": 900})
            pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/post/{slug}.html", wait_until="networkidle")
            pg.wait_for_timeout(2500)                      # KaTeX and figures
            pg.emulate_media(media="print")
            # keep a section heading with the start of what follows (the References heading was left alone at a page foot)
            # and a subsection heading with the figure, table or text under it (Dec 2026, Issue 48)
            pg.add_style_tag(content="tr{break-inside:avoid}h2,h3{break-after:avoid;page-break-after:avoid} .j-refs h2 + ol > li:first-child{break-before:avoid}"
                             # no trailing padding after the citation box: it pushed an empty last page (Issue 28)
                             " .j-cite-box{break-inside:avoid} section.j-wrap{padding-bottom:0!important} .j-cite-box{margin-bottom:0!important;padding-bottom:0!important}"
                             " main#main{padding-bottom:0!important;margin-bottom:0!important}")
            # V5.95: the site-wide "Test what you have read" exam promo is not part of the paper
            pg.evaluate("""() => document.querySelectorAll('section.section').forEach(s => {
                const e = s.querySelector('.eyebrow');
                if (e && /Test what you have read/i.test(e.textContent)) s.remove(); })""")
            pg.pdf(path=out, format="Letter", print_background=True, display_header_footer=True,
                   header_template="<span></span>", footer_template=footer(volume, issue),
                   margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
            b.close()
    finally:
        httpd.shutdown()
    print(out)


if __name__ == "__main__":
    if len(sys.argv) < 5: raise SystemExit(__doc__)
    main(*sys.argv[1:6])
