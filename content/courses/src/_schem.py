"""Static schematics for course lessons (inline SVG, 720 wide). Every figure is linted when it is built:
text must fit its box, labels may not overlap, arrows run at right angles, and no line may cross a label.
Arrows end at the edge of a box; the line stops at the middle of the arrowhead's base."""
import html
from PIL import ImageFont
NAVY, BLUE, AMBER, GREEN, RED, GREY, INK, MUTE, LIGHT = "#0b2545", "#3d6fb6", "#e9a23b", "#2e8b57", "#c8553d", "#8a94a6", "#1d2733", "#5b6676", "#e8edf3"
KIND = {"n": ("#ffffff", NAVY), "s": ("#eef3fb", BLUE), "h": ("#fff7e6", AMBER), "g": ("#eaf6ef", GREEN), "r": ("#fbeeea", RED), "k": ("#f1f3f6", GREY), "d": (NAVY, NAVY)}
_F = {}


def tw(s, fs, bold=False):
    k = (fs, bold)
    if k not in _F:
        _F[k] = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % ("Bold" if bold else "Medium"), round(fs * 10))
    return _F[k].getlength(s) / 10


class Fig:
    def __init__(self, h, label, w=720):
        self.w, self.h, self.label, self.o, self.txt, self.seg, self.err = w, h, label, [], [], [], []

    def rect(self, x, y, w, h, fill="#fff", stroke="none", rx=8, sw=1.6, dash=None, op=1):
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{op}"' if op != 1 else "") + "/>")
        return self

    def t(self, x, y, s, fs=13, col=INK, an="start", b=False, box=None, free=False):
        """y is the baseline of the first line; '|' starts a new line."""
        col = {GREEN: "#1f6b42", RED: "#a83f28", GREY: MUTE}.get(col, col)  # text needs more contrast than lines
        ls = s.split("|")
        for i, l in enumerate(ls):
            yy = y + i * (fs * 1.28)
            wd = tw(l, fs, b)
            x0 = x - (wd / 2 if an == "middle" else wd if an == "end" else 0)
            bb = (x0, yy - fs * .78, x0 + wd, yy + fs * .22)
            if bb[0] < -1 or bb[2] > self.w + 1 or bb[3] > self.h + 1:
                self.err.append(f"outside: {l}")
            if box and (bb[0] < box[0] + 3 or bb[2] > box[0] + box[2] - 3 or bb[1] < box[1] or bb[3] > box[1] + box[3]):
                self.err.append(f"does not fit its box ({wd:.0f} in {box[2]}): {l}")
            if not l:
                continue
            if not free:
                self.txt.append((bb, l))
            self.o.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-size="{fs}" fill="{col}" text-anchor="{an}"' + (' font-weight="700"' if b else ' font-weight="500"') + f">{html.escape(l, quote=False)}</text>")
        return self

    def b(self, x, y, w, h, s, k="n", fs=13, bold=False, rx=8, sub=None, dash=None):
        f, st = KIND[k]
        self.rect(x, y, w, h, f, st, rx, dash=dash)
        ls = s.split("|")
        n = len(ls) + (len(sub.split("|")) * .92 if sub else 0)
        y0 = y + h / 2 - n * fs * 1.28 / 2 + fs * 1.0
        col = "#ffffff" if k == "d" else INK
        self.t(x + w / 2, y0, s, fs, col, "middle", bold or bool(sub), box=(x, y, w, h))
        if sub:
            self.t(x + w / 2, y0 + len(ls) * fs * 1.28, sub, fs - 1.5, "#dfe7f3" if k == "d" else MUTE, "middle", box=(x, y, w, h))
        return self

    def a(self, pts, col=INK, dash=None, sw=1.8, head=True, both=False):
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            if abs(xa - xb) > .01 and abs(ya - yb) > .01:
                self.err.append(f"arrow is not at a right angle: {pts}")
            self.seg.append((min(xa, xb), min(ya, yb), max(xa, xb), max(ya, yb)))
        p = [list(q) for q in pts]
        def tip(e, f):
            dx, dy = (e[0] > f[0]) - (e[0] < f[0]), (e[1] > f[1]) - (e[1] < f[1])
            L, W = 10, 5
            bx, by = e[0] - dx * L, e[1] - dy * L
            self.o.append(f'<polygon points="{e[0]},{e[1]} {bx - dy * W},{by - dx * W} {bx + dy * W},{by + dx * W}" fill="{col}"/>')
            return [bx, by]
        end = tip(p[-1], p[-2]) if head else p[-1]
        st = tip(p[0], p[1]) if both else p[0]
        q = [st] + p[1:-1] + [end]
        self.o.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in q)}" fill="none" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
        return self

    def raw(self, s):
        self.o.append(s)
        return self

    def doc(self, x, y, w, h, st=BLUE, lines=3, fill="#fff"):
        c = 10
        self.raw(f'<path d="M{x} {y}h{w - c}l{c} {c}v{h - c}h{-w}z" fill="{fill}" stroke="{st}" stroke-width="1.6"/><path d="M{x + w - c} {y}v{c}h{c}" fill="none" stroke="{st}" stroke-width="1.4"/>')
        for i in range(lines):
            yy = y + 18 + i * (h - 24) / max(1, lines)
            self.raw(f'<path d="M{x + 7} {yy:.1f}h{(w - 14) * (1 if i % 3 != 2 else .6):.1f}" stroke="{st}" stroke-width="1.6" opacity=".55"/>')
        return self

    def person(self, x, y, col=NAVY, s=1.0):
        return self.raw(f'<circle cx="{x}" cy="{y}" r="{8 * s}" fill="{col}"/><path d="M{x - 14 * s} {y + 27 * s}a{14 * s} {15 * s} 0 0 1 {28 * s} 0z" fill="{col}"/>')

    def ok(self, x, y, good=True, s=1.0):
        c = GREEN if good else RED
        d = f"M{x - 5 * s} {y}l{4 * s} {4 * s} {7 * s} {-8 * s}" if good else f"M{x - 4 * s} {y - 4 * s}l{8 * s} {8 * s}M{x + 4 * s} {y - 4 * s}l{-8 * s} {8 * s}"
        return self.raw(f'<circle cx="{x}" cy="{y}" r="{10 * s}" fill="{c}"/><path d="{d}" fill="none" stroke="#fff" stroke-width="{2.2 * s}"/>')

    def lint(self):
        T = self.txt
        for i in range(len(T)):
            a = T[i][0]
            for j in range(i + 1, len(T)):
                c = T[j][0]
                if a[0] < c[2] - 1 and c[0] < a[2] - 1 and a[1] < c[3] - 1.5 and c[1] < a[3] - 1.5:
                    self.err.append(f"labels overlap: {T[i][1]} / {T[j][1]}")
            for s in self.seg:
                if s[0] < a[2] - 1 and s[2] > a[0] + 1 and s[1] < a[3] - 1 and s[3] > a[1] + 1:
                    self.err.append(f"line crosses label: {T[i][1]}")
        return self.err

    def svg(self, mn=640):
        return (f'<svg viewBox="-2 -2 {self.w + 4} {self.h + 4}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(self.label)}" style="width:100%;height:auto;min-width:{mn}px;display:block" font-family="Inter,system-ui,sans-serif">' + "".join(self.o) + "</svg>")


ALL = {}


def figure(key, f, kicker, title, cap):
    e = f.lint()
    ALL[key] = (f, title)
    if e:
        if STRICT:
            raise SystemExit(f"{key}: " + "; ".join(e))
        print("LINT", key, e)
    return (f'<figure class="cschem" id="fig-{key}"><figcaption><span class="fig-kicker">{html.escape(kicker)}</span><strong>{html.escape(title)}</strong>'
            f'<span class="fig-cap">{html.escape(cap)}</span></figcaption><div class="cschem-scroll" tabindex="0" role="group" aria-label="Figure, scroll sideways on a small screen">{f.svg()}</div></figure>')


STRICT = True


def insert(steps, figs):
    """figs: {lesson: (text after which the figure goes, or None for the end of the first section, html)}"""
    for n, (after, h) in figs.items():
        s = steps[n - 1]
        if after is None:
            i = s["body"].index("<h3>")
        else:
            assert s["body"].count(after) >= 1, (n, after)
            i = s["body"].index(after) + len(after)
        s["body"] = s["body"][:i] + " " + h + " " + s["body"][i:]
