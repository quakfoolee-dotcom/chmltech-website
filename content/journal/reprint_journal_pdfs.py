"""Reprint Chmltech Online Journal PDFs with the house print settings (V5.132).

The PDFs made before Vol. 106 Issue 24 came from an older tool (journal_pdfs.js, not in this repo) that printed with no page
margins and no page numbers. This script reprints any journal PDF from its live article page with the settings in
proc/print_pdf.py: US Letter, margins 0.6 in (0.7 in at the bottom), running footer "Chmltech Online Journal · Vol. V,
Issue I" and "Page N of M". It also lets long tables split between rows, so a tall table does not leave a half-empty page.

The article page for each PDF is found from the post/*.html page that links to it.

Usage: python3 content/journal/reprint_journal_pdfs.py <site root> [--only-missing-page-numbers] [--out DIR] [file.pdf ...]
       no file names = every PDF in assets/journal/pdf/; --out writes elsewhere instead of replacing the PDFs."""
import glob, http.server, os, re, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "proc"))
import print_pdf as pp

CSS = ("h2{break-after:avoid;page-break-after:avoid} .j-refs h2 + ol > li:first-child{break-before:avoid}"
       " section.j-wrap{padding-bottom:0!important} .j-cite-box{margin-bottom:0!important;padding-bottom:0!important}"
       " main#main{padding-bottom:0!important;margin-bottom:0!important}"
       " .j-table{break-inside:auto} .j-table tr{break-inside:avoid} .j-table figcaption{break-after:avoid}"
       " figure:not(.j-table){break-inside:avoid}"
       # older article pages end with the site's "Book a Strategy Call" banner, which is not part of the paper
       " main section.cta{display:none!important}")


def article_map(root):
    m = {}
    for f in glob.glob(os.path.join(root, "post", "*.html")):
        for name in set(re.findall(r"assets/journal/pdf/(chmltech-journal-vol\d+-issue\d+\.pdf)", open(f, encoding="utf-8").read())):
            m[name] = os.path.basename(f)[:-5]
    return m


def has_page_numbers(path):
    import pypdf
    r = pypdf.PdfReader(path)
    return len(r.pages) > 1 and bool(re.search(r"Page \d+ of \d+", r.pages[1].extract_text() or ""))


def main(argv):
    root, args = argv[0], argv[1:]
    only_missing = "--only-missing-page-numbers" in args
    out_dir = args[args.index("--out") + 1] if "--out" in args else None
    names = [a for a in args if a.endswith(".pdf")]
    pdf_dir = os.path.join(root, "assets", "journal", "pdf")
    names = names or sorted(os.listdir(pdf_dir))
    amap = article_map(root)
    if only_missing:
        names = [n for n in names if not has_page_numbers(os.path.join(pdf_dir, n))]
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = partial(Quiet, directory=root)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            for n in names:
                slug = amap.get(n)
                if not slug:
                    print("no article page links to", n); continue
                vol, iss = re.match(r"chmltech-journal-vol(\d+)-issue(\d+)\.pdf", n).groups()
                pg = b.new_page(viewport={"width": 1280, "height": 900})
                pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/post/{slug}.html", wait_until="networkidle")
                pg.wait_for_timeout(2500)
                pg.emulate_media(media="print")
                pg.add_style_tag(content=CSS)
                pg.evaluate("""() => document.querySelectorAll('section.section').forEach(s => {
                    const e = s.querySelector('.eyebrow');
                    if (e && /Test what you have read/i.test(e.textContent)) s.remove(); })""")
                out = os.path.join(out_dir or pdf_dir, n)
                pg.pdf(path=out, format="Letter", print_background=True, display_header_footer=True,
                       header_template="<span></span>", footer_template=pp.footer(vol, iss),
                       margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"})
                pg.close()
                print(out)
            b.close()
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    main(sys.argv[1:])
