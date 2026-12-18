"""Series navigation at the end of every numbered series article (V5.108). Run by seo_pass.py on every build.

Replaces the hand-made "← Part n / Next: Part n →" links that each series used to carry in its own markup
(ec-next, oee-next, wc-next) with one site-wide component:
  - a progress line, "<Series> · Part n of N", with one dot per part (each dot links to its part);
  - two equal cards: "Previous · Part n-1" on the left and "Next · Part n+1" on the right (the next card is emphasized).
    Part 1 shows a "Start of the series" card on the left; the last part shows "Series complete" with a link to Insights.
The whole card is the link. On phones the cards stack with Next first.

Series data comes from content/articles/*.json ("series": {"name", "part", "of"}), so a new part appears in the
navigation of every other part at the next build. The block is wrapped in markers and replaced on each run;
the old per-series blocks are removed from the built pages (the article sources are left as they are).
Styles: the V5.108 block at the end of assets/css/styles.css (.sx-*).
"""
import glob, html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
E = lambda s: html.escape(s, quote=True)
A, B = "<!--series-nav-->", "<!--/series-nav-->"
LEGACY = re.compile(r'<div class="(?:ec|oee|wc)-next[^"]*">.*?</div>', re.S)
ARROW_L = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M19 12H5M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BOOK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v15H5.5A1.5 1.5 0 0 0 4 20.5zM20 5.5A1.5 1.5 0 0 0 18.5 4H13v15h5.5a1.5 1.5 0 0 1 1.5 1.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 12.5l2.7 2.7L16 9.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def short(title):
    """Card title: the part before a colon when the full title is long."""
    t = title.strip()
    if len(t) > 64 and ":" in t:
        t = t.split(":", 1)[0].strip()
    return t


PLANNED = {}   # V5.148: series name -> declared number of parts ("of"), so a series still being written shows its full length


def series():
    out = {}
    for f in glob.glob(os.path.join(ROOT, "content/articles/*.json")):
        try:
            a = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        sr = a.get("series") or {}
        if sr.get("part") and sr.get("name") and os.path.exists(os.path.join(ROOT, "post", a["slug"] + ".html")):
            out.setdefault(sr["name"], {})[int(sr["part"])] = (a["slug"], a["title"])
            if sr.get("of"):
                PLANNED[sr["name"]] = max(PLANNED.get(sr["name"], 0), int(sr["of"]))
    return out


def card(cls, href, label, title, icon, icon_right=False):
    inner = f'<span class="sx-t"><small>{label}</small><b>{E(title)}</b></span>'
    body = (inner + f'<span class="sx-i">{icon}</span>') if icon_right else (f'<span class="sx-i">{icon}</span>' + inner)
    if href:
        return f'<a class="sx-card {cls}" href="{href}">{body}</a>'
    return f'<div class="sx-card {cls}">{body}</div>'


def block(name, parts, n):
    total = max(max(parts), PLANNED.get(name, 0))
    dots = "".join(
        (f'<span class="sx-dot on" aria-current="page" title="Part {p} (this article)"></span>' if p == n else
         f'<a class="sx-dot" href="{parts[p][0]}" title="Part {p}: {E(short(parts[p][1]))}" aria-label="Part {p}: {E(short(parts[p][1]))}"></a>' if p in parts else
         f'<span class="sx-dot" title="Part {p}"></span>')
        for p in range(1, total + 1))
    if n - 1 in parts:
        prev = card("sx-prev", parts[n - 1][0], f"Previous · Part {n - 1}", short(parts[n - 1][1]), ARROW_L)
    else:
        prev = card("sx-prev sx-quiet", None, "Start of the series", f"Part 1 of {total}", BOOK)
    if n + 1 in parts:
        nxt = card("sx-next", parts[n + 1][0], f"Next · Part {n + 1}", short(parts[n + 1][1]), ARROW_R, True)
    elif n < total:                                        # V5.148: next part planned but not yet published
        nxt = card("sx-next sx-quiet", None, f"Coming next · Part {n + 1}", "Not yet published", ARROW_R, True)
    else:
        nxt = card("sx-next sx-end", "../insights", "Series complete", "Browse more articles", CHECK, True)
    return (f'{A}<nav class="sx-nav" aria-label="{E(name)}"><div class="sx-top"><span>{E(name)} · Part {n} of {total}</span>'
            f'<span class="sx-dots">{dots}</span></div><div class="sx-grid">{prev}{nxt}</div></nav>{B}')


def run(root=None):
    n = 0
    for name, parts in series().items():
        for p, (slug, _t) in parts.items():
            f = os.path.join(ROOT, "post", slug + ".html")
            s = open(f, encoding="utf-8").read()
            new = re.sub(re.escape(A) + r".*?" + re.escape(B) + r"\n  ", "", s, flags=re.S)
            new = LEGACY.sub("", new)
            i = new.find('<aside class="aside-sticky">')
            j = new.rfind("</article>", 0, i if i > 0 else len(new))
            if j < 0:
                continue
            new = new[:j] + block(name, parts, p) + "\n  " + new[j:]
            if new != s:
                open(f, "w", encoding="utf-8").write(new)
                n += 1
    return n


if __name__ == "__main__":
    print(run())
