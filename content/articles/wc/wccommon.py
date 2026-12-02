"""Shared helpers for the Working Capital series (V5.99): slugs, links, tables, figures, callouts and calculator markup.

Sources: content/articles/wc/p1.py ... p5.py (one per part) and model.py (every number in the series).
Build:   python3 content/articles/wc_articles.py   (writes the five JSON files and assets/js/wc1.js ... wc5.js)
"""
import html

SLUGS = {1: "operating-working-capital-for-smes", 2: "receivable-days-dso-for-smes",
         3: "inventory-days-and-turnover-for-smes", 4: "payable-days-dpo-for-smes",
         5: "cash-conversion-cycle-for-smes"}
SERIES = [(1, "Operating working capital"), (2, "Receivable days (DSO)"), (3, "Inventory days and turnover"),
          (4, "Payable days (DPO)"), (5, "Cash conversion cycle")]


def plink(part, text=None):
    """Link to another part of the series; opens at the top of the page."""
    return f'<a href="{SLUGS[part]}.html">{text or "Part&nbsp;" + str(part)}</a>'


LIVE = {
    'abc': 'abc-inventory-analysis', 'abc_mfr': 'abc-analysis-for-manufacturers', 'ss': 'setting-safety-stock',
    'ss_mfr': 'safety-stock-for-manufacturers', 'phantom': 'phantom-stock-inventory-accuracy-and-cycle-counting',
    'q2c': 'quote-to-cash-process-in-manufacturing', 'q2c_fix': 'shorten-quote-to-cash-what-to-fix-first',
    'layout_cash': 'from-layout-to-cash-inventory-turns-and-a-layout-payback-calculator', 'oee_pay': 'oee-project-payback'}
TITLES = {'abc': 'ABC Inventory Analysis', 'abc_mfr': 'ABC Analysis for Manufacturers', 'ss': 'Setting Safety Stock Without Guessing',
          'ss_mfr': 'Safety Stock for Manufacturers', 'phantom': 'Phantom Stock', 'q2c': 'The Quote-to-Cash Process in Manufacturing',
          'q2c_fix': 'Shorten Quote to Cash', 'layout_cash': 'From Layout to Cash', 'oee_pay': 'Does the OEE Project Pay Back?'}


def live(key, text=None):
    return f'<a href="{LIVE[key]}.html">{text or TITLES[key]}</a>'


def series_box(part):
    items = ''.join(f'<li class="{"cur" if p == part else ""}">' + (f'{t} <em>(this article)</em>' if p == part else plink(p, t)) + '</li>'
                    for p, t in SERIES)
    return f'<div class="wc-series"><p>Working capital series: five parts</p><ol>{items}</ol></div>'


def series_nav(part):
    prev = f'<a href="{SLUGS[part-1]}.html">← Part&nbsp;{part-1}: {SERIES[part-2][1]}</a>' if part > 1 else ''
    nxt = f'<a class="wc-fwd" href="{SLUGS[part+1]}.html">Next: Part&nbsp;{part+1}, {SERIES[part][1]} →</a>' if part < 5 else ''
    return f'<div class="wc-next">{prev}{nxt}</div>'


# ---------- small HTML helpers ----------
class Fig:
    def __init__(self):
        self.n = 0
        self.t = 0

    def figure(self, svg, caption):
        self.n += 1
        return (f'<figure class="fig"><div class="fig-body">{svg}</div>'
                f'<figcaption><b>Figure {self.n}.</b> {caption}</figcaption></figure>')

    def table(self, head, rows, caption, num_cols=None, foot=None, cls=''):
        self.t += 1
        num_cols = num_cols if num_cols is not None else list(range(1, len(head)))
        th = ''.join(f'<th scope="col" class="{"num" if i in num_cols else ""}">{h}</th>' for i, h in enumerate(head))
        body = ''
        for r in rows:
            strong = isinstance(r, tuple) and len(r) == 2 and r[0] == 'b'
            cells = r[1] if strong else r
            tds = ''.join(f'<td class="{"num" if i in num_cols else ""}">{c}</td>' for i, c in enumerate(cells))
            body += f'<tr class="{"total" if strong else ""}">{tds}</tr>'
        tf = f'<p class="tnote">{foot}</p>' if foot else ''
        return (f'<div class="tbl {cls}">'
                f'<table><caption class="tcap"><b>Table {self.t}.</b> {caption}</caption><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>{tf}</div>')


def callout(title, body, kind='key'):
    return f'<aside class="callout {kind}"><p class="ct">{title}</p>{body}</aside>'


def slider(id_, label, mn, mx, step, val, unit='', fmt='num'):
    return (f'<div class="sl"><label for="{id_}">{label}</label>'
            f'<input type="range" id="{id_}" min="{mn}" max="{mx}" step="{step}" value="{val}" data-fmt="{fmt}" data-unit="{unit}">'
            f'<output for="{id_}" id="{id_}_o"></output></div>')


def calc(title, intro, sliders_html, outputs_html, presets=True):
    pre = ('<div class="presets"><span>Load example:</span>'
           '<button type="button" data-preset="mfr">Fraser Precision (manufacturer)</button>'
           '<button type="button" data-preset="dist">Pacific Harbour (distributor)</button></div>') if presets else ''
    return (f'<section class="calc" aria-label="{html.escape(title)}"><p class="calc-t">{title}</p>'
            f'<p class="calc-i">{intro}</p>{pre}<div class="calc-grid"><div class="calc-in">{sliders_html}</div>'
            f'<div class="calc-out" aria-live="polite">{outputs_html}</div></div></section>')


def kpi(id_, label, sub=''):
    s = f'<span class="ks">{sub}</span>' if sub else ''
    return f'<div class="kpi"><span class="kl">{label}</span><span class="kv" id="{id_}">–</span>{s}</div>'


# ---------- SVG helpers ----------
C = dict(navy='#0b2545', teal='#0e7f78', amber='#e9a23b', red='#c8553d', blue='#3d6fb6',
         grey='#8a94a6', light='#e8edf3', ink='#1d2733', mute='#5b6676')


def svg_open(w, h, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter, Segoe UI, Arial, sans-serif">')


def txt(x, y, s, size=13, fill=None, anchor='start', weight='400'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or C["ink"]}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def rect(x, y, w, h, fill, rx=2, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke=None, sw=1, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke or C["grey"]}" stroke-width="{sw}"{d}/>'


def dim_arrow(x1, x2, y, color, label, above=True, size=12):
    """Horizontal dimension line with arrowheads that end exactly at x1 and x2."""
    ah = 7
    p = [line(x1 + ah, y, x2 - ah, y, color, 1.6),
         f'<path d="M{x1:.1f},{y:.1f} L{x1+ah:.1f},{y-4:.1f} L{x1+ah:.1f},{y+4:.1f} Z" fill="{color}"/>',
         f'<path d="M{x2:.1f},{y:.1f} L{x2-ah:.1f},{y-4:.1f} L{x2-ah:.1f},{y+4:.1f} Z" fill="{color}"/>',
         line(x1, y - 9, x1, y + 9, color, 1.2), line(x2, y - 9, x2, y + 9, color, 1.2),
         txt((x1 + x2) / 2, y - 8 if above else y + 18, label, size, color, 'middle', '600')]
    return ''.join(p)


