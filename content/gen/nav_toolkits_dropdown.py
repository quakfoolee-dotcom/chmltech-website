"""Put the "Toolkits" dropdown (the four SME toolkits) into the main menu of every page, after the "AI" dropdown (V5.161).

Also adds "SME toolkits" to the footer's Explore column, after "Funding finder". Pages in sub-folders get "../" links.
The current toolkit page is marked (aria-current on its link and on the "Toolkits" button). The list comes from
content/gen/toolkit_common.py (TOOLKITS). Safe to run any number of times: an existing Toolkits dropdown is replaced.

Run from the site root: python3 content/gen/nav_toolkits_dropdown.py .
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toolkit_common as tc

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
TK_DD = re.compile(r'<div class="nav-dd" data-nav-dd><button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-dd-tk".*?</div></div>\n?\s*', re.S)
AI_END = re.compile(r'(<div class="nav-dd" data-nav-dd><button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-dd-ai".*?</div></div>)', re.S)


def markup(prefix, current):
    links = ''.join(f'<a href="{prefix}{slug}"{" aria-current=\"page\"" if slug == current else ""}><strong>{name.replace("&", "&amp;")}</strong><span>{desc}</span></a>'
                    for slug, name, desc in tc.TOOLKITS)
    btn = ' aria-current="page"' if current else ''
    return ('<div class="nav-dd" data-nav-dd><button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-dd-tk"' + btn + '>Toolkits'
            '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
            f'<div class="nav-dd-menu" id="nav-dd-tk">{links}</div></div>')


def main():
    slugs = {s + '.html': s for s, _, _ in tc.TOOLKITS}
    changed = skipped = 0
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("node_modules", "WMS_demo", "wms_demo", "content")]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dirpath, f)
            s = open(p, encoding="utf-8").read()
            if 'id="site-nav"' not in s:
                continue
            rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
            prefix = "../" * rel.count("/")
            out = TK_DD.sub('', s)
            if not AI_END.search(out):
                skipped += 1; continue
            out = AI_END.sub(lambda m: m.group(1) + '\n      ' + markup(prefix, slugs.get(rel)), out, count=1)
            fin = f'<a href="{prefix}funding">Funding finder</a>'
            tk = f'\n      <a href="{prefix}business-strategy-toolkit">SME toolkits</a>'
            if fin in out and fin + tk not in out:
                out = out.replace(fin, fin + tk, 1)
            if out != s:
                open(p, "w", encoding="utf-8").write(out); changed += 1
    print(f"Toolkits dropdown written in {changed} pages ({skipped} pages with a menu but no AI dropdown skipped)")


if __name__ == "__main__":
    main()
