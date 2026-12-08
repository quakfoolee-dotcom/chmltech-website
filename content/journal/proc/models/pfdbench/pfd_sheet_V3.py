"""Engineering-sheet PFD drawing kit: one scene, written as an editable draw.io file and as an SVG (Vol. 106, Issue 36). V3.

V3 draws a PFD the way a FEED sheet is drawn: a framed sheet with title band, equipment built from simple parts
(vessels with liquid level, catalyst beds, pumps, exchangers, a fired reformer with stack), service-coloured stream
lines with a legend, stream-number diamonds, off-page battery-limit arrows, equipment call-outs, notes and a title block.
Every primitive is emitted twice from the same coordinates, so the .drawio file (editable in draw.io) and the .svg
(for publication) show the same drawing. Units are grouped in draw.io so each moves as one piece.
Changelog: V3.4 (Dec 2026) arrow-head markers written in sorted order so that repeated builds give identical files (drawing unchanged); V3.3 (Dec 2026) shift_start/shift_end move a block of the drawing sideways (to centre a sheet), in SVG and draw.io; V3.2 (Dec 2026) more equipment symbols (pump, compressor, column, tank, bin, filter press, dryer, box furnace,
evaporator, agitated vessel, blower) and a dashed gap box, for the eight appendix sheets; V3.1 (Dec 2026) optional text/diamond sizes and an 'assumed' line service, defaults unchanged; V3 (Dec 2026) sheet kit with hand-placed layout; V2 auto-laid-out draw.io; V1 Graphviz block shapes.
"""
import html
from xml.sax.saxutils import escape

INK, INK2 = "#333333", "#222222"
FONT = "Helvetica, Arial, sans-serif"
SERVICE = {  # stream line styles by service: (colour, width, svg dash, draw.io dash pattern)
    "process": ("#1F4E8C", 2.07, None, None),
    "fuel": ("#B8860B", 2.07, None, None),
    "utility": ("#17A2B8", 1.6, "6 4", "6 4"),
    "gas": ("#5A4A3A", 1.66, "1.5 3.5", "1 3"),
    "assumed": ("#D35400", 2.07, None, None),   # a stream the agent added on its own assumption (not in the brief)
}
OFFPAGE = {"process": ("#DCE6F2", "#1F4E8C"), "assumed": ("#FBE3D3", "#D35400"), "fuel": ("#FFD966", "#BF9000"), "utility": ("#99FFFF", "#17A2B8"), "gas": ("#E1D5E7", "#9673A6")}


class Sheet:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.svg, self.cells, self.n = [], [], 0
        self.vsegs = []                      # vertical stream segments already drawn (for crossing arcs in SVG)
        self.group = None
        self.shifts = []                     # (svg_from, svg_to, cell_from, cell_to, dx): blocks moved sideways (V3.3)

    def shift_start(self, dx):
        self._shift = (len(self.svg), len(self.cells), dx)

    def shift_end(self):
        a, c, dx = self._shift; self.shifts.append((a, len(self.svg), c, len(self.cells), dx))

    def _id(self):
        self.n += 1; return f"c{self.n}"

    # ---- groups (draw.io) ----
    def begin(self, x, y, w, h):
        gid = self._id(); self.cells.append(f'<mxCell id="{gid}" value="" style="group;" vertex="1" connectable="0" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        self.group = (gid, x, y)

    def end(self): self.group = None

    def _geom(self, x, y, w, h):
        if self.group: return self.group[0], x - self.group[1], y - self.group[2]
        return "1", x, y

    # ---- primitives ----
    def rect(self, x, y, w, h, fill="#FFFFFF", stroke=INK, sw=1.66, r=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        par, gx, gy = self._geom(x, y, w, h)
        st = (f"rounded=1;absoluteArcSize=1;arcSize={2 * r};" if r else "rounded=0;") + f"fillColor={fill if fill != 'none' else 'none'};strokeColor={stroke};strokeWidth={sw};html=1;" + ("dashed=1;dashPattern=4 3;" if dash else "")
        self.cells.append(f'<mxCell id="{self._id()}" value="" style="{st}" vertex="1" parent="{par}"><mxGeometry x="{gx:.1f}" y="{gy:.1f}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def ellipse(self, cx, cy, rx, ry=None, fill="#FFFFFF", stroke=INK, sw=1.66):
        ry = ry or rx
        self.svg.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        par, gx, gy = self._geom(cx - rx, cy - ry, 2 * rx, 2 * ry)
        self.cells.append(f'<mxCell id="{self._id()}" value="" style="ellipse;fillColor={fill};strokeColor={stroke};strokeWidth={sw};html=1;" vertex="1" parent="{par}"><mxGeometry x="{gx:.1f}" y="{gy:.1f}" width="{2 * rx}" height="{2 * ry}" as="geometry"/></mxCell>')

    def tri(self, x, y, w, h, direction="east", fill="#FFFFFF", stroke=INK, sw=1.66):
        pts = {"east": [(x, y), (x + w, y + h / 2), (x, y + h)], "north": [(x, y + h), (x + w / 2, y), (x + w, y + h)],
               "south": [(x, y), (x + w, y), (x + w / 2, y + h)], "west": [(x + w, y), (x, y + h / 2), (x + w, y + h)]}[direction]
        self.svg.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
        par, gx, gy = self._geom(x, y, w, h)
        self.cells.append(f'<mxCell id="{self._id()}" value="" style="triangle;direction={direction};fillColor={fill};strokeColor={stroke};strokeWidth={sw};html=1;" vertex="1" parent="{par}"><mxGeometry x="{gx:.1f}" y="{gy:.1f}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def line(self, pts, color=INK, sw=1.2, dash=None, arrow=False, svg_dash=None):
        d = f' stroke-dasharray="{svg_dash}"' if svg_dash else ""
        m = ' marker-end="url(#ah-%s)"' % color.strip("#") if arrow else ""
        self.svg.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"{d}{m}/>')
        par, ox, oy = ("1", 0, 0) if not self.group else (self.group[0], self.group[1], self.group[2])
        inner = "".join(f'<mxPoint x="{a - ox:.1f}" y="{b - oy:.1f}"/>' for a, b in pts[1:-1])
        st = (f"endArrow={'block' if arrow else 'none'};endSize=5;endFill=1;startArrow=none;html=1;rounded=0;strokeColor={color};strokeWidth={sw};jumpStyle=arc;jumpSize=8;"
              + (f"dashed=1;dashPattern={dash};" if dash else ""))
        arr = f'<Array as="points">{inner}</Array>' if inner else ""
        self.cells.append(f'<mxCell id="{self._id()}" edge="1" parent="{par}" style="{st}"><mxGeometry relative="1" as="geometry">{arr}'
                          f'<mxPoint x="{pts[0][0] - ox:.1f}" y="{pts[0][1] - oy:.1f}" as="sourcePoint"/><mxPoint x="{pts[-1][0] - ox:.1f}" y="{pts[-1][1] - oy:.1f}" as="targetPoint"/></mxGeometry></mxCell>')

    def text(self, x, y, lines, size=9.78, bold_first=False, anchor="middle", color=INK2, w=None, halo=True):
        """Text block; (x, y) is the top of the first line; anchor start|middle|end."""
        lh = size * 1.25
        for i, t in enumerate(lines):
            b = ' font-weight="700"' if (bold_first and i == 0) else ""
            sz = size * 1.3 if (bold_first and i == 0) else size
            hl = ' paint-order="stroke" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round"' if halo else ""
            self.svg.append(f'<text x="{x}" y="{y + (i + 0.8) * lh + (size * 0.3 if bold_first and i > 0 else 0):.1f}" font-size="{sz:.2f}" fill="{color}" text-anchor="{anchor}"{b}{hl}>{html.escape(t)}</text>')
        w = w or max(len(t) for t in lines) * size * 0.62 + 8
        h = lh * len(lines) + 6
        x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        al = {"middle": "center", "start": "left", "end": "right"}[anchor]
        val = "<br>".join(("<b><font style='font-size:%.2fpx'>%s</font></b>" % (size * 1.3, html.escape(t))) if (bold_first and i == 0) else html.escape(t) for i, t in enumerate(lines))
        par, gx, gy = self._geom(x0, y, w, h)
        self.cells.append(f'<mxCell id="{self._id()}" value="{escape(val, {chr(34): "&quot;"})}" style="text;html=1;align={al};verticalAlign=top;whiteSpace=nowrap;fontFamily=Helvetica;fontSize={size};fontColor={color};spacing=0;" vertex="1" parent="{par}"><mxGeometry x="{gx:.1f}" y="{gy:.1f}" width="{w:.1f}" height="{h:.1f}" as="geometry"/></mxCell>')

    # ---- engineering elements ----
    def stream(self, pts, service, sid=None, at=None, ds=30, dfs=9):
        """A stream line in its service style, arrow at the end, with a stream-number diamond at segment index `at`."""
        col, sw, sd, dd = SERVICE[service]
        self._jumped_line(pts, col, sw, sd)
        self.line_drawio_only(pts, col, sw, dd)
        for a, b in zip(pts, pts[1:]):
            if abs(a[0] - b[0]) < 0.5: self.vsegs.append((a[0], min(a[1], b[1]), max(a[1], b[1])))
        if sid:
            k = at if at is not None else max(range(len(pts) - 1), key=lambda i: abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]))
            (x1, y1), (x2, y2) = pts[k], pts[k + 1]
            self.diamond((x1 + x2) / 2, (y1 + y2) / 2, sid, ds, dfs)

    def _jumped_line(self, pts, col, sw, sd):
        """SVG polyline with small arcs where a horizontal segment crosses an earlier vertical stream segment."""
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(y1 - y2) < 0.5:
                xs = sorted([vx for vx, a, b in self.vsegs if a + 2 < y1 < b - 2 and min(x1, x2) + 6 < vx < max(x1, x2) - 6], reverse=x2 < x1)
                sgn = 1 if x2 > x1 else -1
                for vx in xs:
                    d += f" L{vx - 5 * sgn:.1f},{y1:.1f} A5,5 0 0 {1 if sgn > 0 else 0} {vx + 5 * sgn:.1f},{y1:.1f}"
            d += f" L{x2:.1f},{y2:.1f}"
        dash = f' stroke-dasharray="{sd}"' if sd else ""
        self.svg.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"{dash} marker-end="url(#ah-{col.strip("#")})"/>')

    def line_drawio_only(self, pts, col, sw, dd):
        keep = self.svg[:]; self.line(pts, col, sw, dd, arrow=True); self.svg = keep

    def diamond(self, cx, cy, label, s=30, fs=9):
        self.svg.append(f'<polygon points="{cx},{cy - s / 2} {cx + s / 2},{cy} {cx},{cy + s / 2} {cx - s / 2},{cy}" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>'
                        f'<text x="{cx}" y="{cy + fs * 0.37:.1f}" font-size="{fs}" fill="{INK2}" text-anchor="middle">{html.escape(label)}</text>')
        self.cells.append(f'<mxCell id="{self._id()}" value="{escape(label)}" style="rhombus;fillColor=#FFFFFF;strokeColor={INK};strokeWidth=1;html=1;fontFamily=Helvetica;fontSize={fs};fontColor={INK2};spacing=0;" vertex="1" parent="1"><mxGeometry x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s}" height="{s}" as="geometry"/></mxCell>')

    def offpage(self, x, y, w, h, direction, service, label_lines, label_pos="inside"):
        fill, stroke = OFFPAGE[service]
        if direction in ("east", "west"):
            dx = 13
            pts = [(x, y), (x + w - dx, y), (x + w, y + h / 2), (x + w - dx, y + h), (x, y + h)] if direction == "east" else [(x + dx, y), (x + w, y), (x + w, y + h), (x + dx, y + h), (x, y + h / 2)]
        else:
            dy = 12
            pts = [(x, y), (x + w, y), (x + w, y + h - dy), (x + w / 2, y + h), (x, y + h - dy)] if direction == "south" else [(x + w / 2, y), (x + w, y + dy), (x + w, y + h), (x, y + h), (x, y + dy)]
        self.svg.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="1.66" stroke-linejoin="round"/>')
        self.cells.append(f'<mxCell id="{self._id()}" value="" style="shape=mxgraph.arrows2.arrow;dy=0;dx={13 if direction in ("east", "west") else 12};notch=0;direction={direction};fillColor={fill};strokeColor={stroke};strokeWidth=1.66;html=1;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        if label_pos == "inside":
            self.text(x + w / 2 - (6 if direction == "east" else -6 if direction == "west" else 0), y + h / 2 - len(label_lines) * 6.2, label_lines, size=9.5, halo=False)
        else:
            lx, ly, anc = label_pos
            self.text(lx, ly, label_lines, size=9.5, anchor=anc)

    def callout(self, x, y, tag, name, anchor="middle", size=9.78):
        self.text(x, y, [tag] + name.upper().split("\n"), size=size, bold_first=True, anchor=anchor)

    # ---- equipment ----
    def vessel(self, cx, top, w, h, liquid=0.0, bed=None):
        x = cx - w / 2; self.begin(x - 2, top - 2, w + 4, h + 4)
        self.rect(x, top, w, h, fill="#F4F6F9", stroke="none", sw=0, r=w / 2)
        if liquid: self.rect(x, top + h * (1 - liquid), w, h * liquid, fill="#DCE6F2", stroke="none", sw=0, r=min(w / 2, h * liquid / 2))
        if bed:
            for (a, b) in bed:
                y0, y1 = top + h * a, top + h * b
                self.rect(x + 1, y0, w - 2, y1 - y0, fill="#FCEBC8", stroke="none", sw=0)
                self.line([(x, y0), (x + w, y0)], INK, 1); self.line([(x, y1), (x + w, y1)], INK, 1)
                self.line([(x + 3, y0), (x + w - 3, y1)], "#B8860B", 0.9); self.line([(x + w - 3, y0), (x + 3, y1)], "#B8860B", 0.9)
        self.rect(x, top, w, h, fill="none", stroke=INK, sw=1.66, r=w / 2)
        self.end()

    def hdrum(self, x, y, w, h, dome=True, tubes=True):
        self.begin(x - 2, y - 26, w + 4, h + 28)
        self.rect(x, y, w, h, fill="#F4F6F9", stroke="none", sw=0, r=h / 2)
        self.rect(x, y + h * 0.45, w, h * 0.55, fill="#DCE6F2", stroke="none", sw=0, r=h * 0.27)
        if tubes: self.line([(x + 14, y + h * 0.7), (x + 26, y + h * 0.4), (x + 38, y + h * 0.7), (x + 50, y + h * 0.4), (x + 62, y + h * 0.7), (x + 74, y + h * 0.4), (x + 86, y + h * 0.7)], "#B8860B", 1.3)
        self.rect(x, y, w, h, fill="none", stroke=INK, sw=1.66, r=h / 2)
        if dome: self.rect(x + w / 2 - 15, y - 24, 30, 26, fill="#F4F6F9", stroke=INK, sw=1.66, r=8)
        self.end()

    def exchanger(self, cx, cy, r=22):
        self.begin(cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4)
        self.ellipse(cx, cy, r)
        self.line([(cx - r, cy), (cx - r * 0.5, cy), (cx - r * 0.2, cy - r * 0.5), (cx + r * 0.2, cy + r * 0.5), (cx + r * 0.5, cy), (cx + r, cy)], INK, 1.4)
        self.end()

    def junction(self, cx, cy, r=5):
        self.svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1F4E8C" stroke="#1F4E8C"/>')
        self.cells.append(f'<mxCell id="{self._id()}" value="" style="ellipse;fillColor=#1F4E8C;strokeColor=#1F4E8C;html=1;" vertex="1" parent="1"><mxGeometry x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" as="geometry"/></mxCell>')

    def reformer(self, x, y, w, h, stack_x, stack_w=30, stack_h=100, tubes=4):
        self.begin(x - 2, y - stack_h - 2, w + 4, h + stack_h + 4)
        self.rect(stack_x, y - stack_h, stack_w, stack_h, fill="#F4F6F9", stroke=INK, sw=1.66)
        self.rect(x, y, w, h, fill="#FFF7EC", stroke=INK, sw=2.07)
        tx = [x + 28 + i * 22 for i in range(tubes)]
        self.line([(tx[0], y + 16), (tx[-1], y + 16)], INK, 1.6)
        for t in tx: self.line([(t, y + 16), (t, y + h - 30)], "#C0392B", 2.2)
        self.line([(tx[0], y + h - 30), (x + w, y + h - 30)], INK, 1.6)
        for i, fx in enumerate([x + 40, x + 75, x + 110]):
            self.tri(fx - 7, y + h - 22, 14, 18, "north", fill="#F5B041", stroke="#C0392B", sw=1)
        self.end()

    # ---- more equipment (V3.2) ----
    def pump(self, cx, cy, r=18):
        self.begin(cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4)
        self.ellipse(cx, cy, r); self.tri(cx - r * 0.45, cy - r * 0.55, r * 1.1, r * 1.1, "east", fill="#FFFFFF", sw=1.3)
        self.end()

    def compressor(self, cx, cy, r=24, facing="east"):
        self.begin(cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4)
        self.ellipse(cx, cy, r); k = 1 if facing == "east" else -1
        self.line([(cx - k * r * 0.7, cy - r * 0.71), (cx + k * r * 0.95, cy - r * 0.3)], INK, 1.4)
        self.line([(cx - k * r * 0.7, cy + r * 0.71), (cx + k * r * 0.95, cy + r * 0.3)], INK, 1.4)
        self.end()

    def blower(self, cx, cy, r=22):
        self.begin(cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4)
        self.ellipse(cx, cy, r); self.tri(cx - r * 0.5, cy - r * 0.6, r * 1.2, r * 1.2, "east", fill="#F4F6F9", sw=1.2)
        self.end()

    def column(self, cx, top, w, h, trays=8):
        self.vessel(cx, top, w, h)
        for i in range(1, trays + 1):
            y = top + 0.6 * w + i * (h - 1.2 * w) / (trays + 1)
            a, b = (cx - w / 2, cx + w / 2 - w * 0.25) if i % 2 else (cx - w / 2 + w * 0.25, cx + w / 2)
            self.line([(a, y), (b, y)], INK, 1.0)

    def tank(self, x, y, w, h, liquid=0.6):
        self.begin(x - 2, y - 2, w + 4, h + 4)
        self.rect(x, y, w, h, fill="#F4F6F9", stroke="none", sw=0, r=4)
        self.rect(x, y + h * (1 - liquid), w, h * liquid, fill="#DCE6F2", stroke="none", sw=0, r=3)
        self.rect(x, y, w, h, fill="none", stroke=INK, sw=1.66, r=4)
        self.end()

    def bin(self, x, y, w, h):
        self.begin(x - 2, y - 2, w + 4, h + 4)
        self.rect(x, y, w, h * 0.7, fill="#F4F6F9", stroke=INK, sw=1.66)
        self.tri(x, y + h * 0.7, w, h * 0.3, "south", fill="#F4F6F9", sw=1.66)
        self.end()

    def filterpress(self, x, y, w, h, plates=8):
        self.begin(x - 2, y - 2, w + 4, h + 4)
        self.rect(x, y, w, h, fill="#F4F6F9", stroke=INK, sw=1.66)
        for i in range(1, plates + 1):
            xx = x + i * w / (plates + 1); self.line([(xx, y + 4), (xx, y + h - 4)], INK, 1.0)
        self.end()

    def dryer(self, x, y, w, h):
        self.begin(x - 2, y - 6, w + 4, h + 12)
        self.rect(x, y, w, h, fill="#F4F6F9", stroke=INK, sw=1.66, r=6)
        for rx in (x + w * 0.22, x + w * 0.78):
            self.rect(rx - 4, y - 4, 8, h + 8, fill="#FFFFFF", stroke=INK, sw=1.2)
        self.end()

    def furnace_box(self, x, y, w, h):
        self.begin(x - 2, y - 2, w + 4, h + 4)
        self.rect(x, y, w, h, fill="#FFF7EC", stroke=INK, sw=2.07)
        for i in range(3):
            fx = x + w * (0.25 + 0.25 * i); self.tri(fx - 7, y + h - 24, 14, 18, "north", fill="#F5B041", stroke="#C0392B", sw=1)
        self.end()

    def evaporator(self, cx, top, w, h):
        self.vessel(cx, top, w, h, liquid=0.45)
        for i in range(1, 6):
            xx = cx - w / 2 + i * w / 6; self.line([(xx, top + h * 0.6), (xx, top + h * 0.9)], "#B8860B", 1.2)

    def agitated(self, cx, top, w, h, liquid=0.6):
        self.vessel(cx, top, w, h, liquid=liquid)
        self.line([(cx, top - 10), (cx, top + h * 0.8)], INK, 1.4)
        self.line([(cx - w * 0.3, top + h * 0.8), (cx + w * 0.3, top + h * 0.8)], INK, 2.2)
        self.rect(cx - 7, top - 22, 14, 12, fill="#F4F6F9", stroke=INK, sw=1.2)

    def gapbox(self, x, y, w, h, lines, color="#D35400"):
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=color, sw=1.4, r=8, dash="5 4")
        self.text(x + w / 2, y + (h - len(lines) * 12.5) / 2 - 2, lines, size=10, color=color, halo=False)

    def frame(self, title, subtitle, stamp):
        W, H = self.W, self.H
        self.rect(8, 8, W - 16, H - 16, fill="#FFFFFF", stroke="#000000", sw=1.2)
        self.rect(16, 16, W - 32, H - 32, fill="none", stroke="#000000", sw=0.8)
        self.line([(16, 104), (W - 16, 104)], "#000000", 0.8)
        self.text(32, 26, [title], size=20.4, anchor="start", color="#1B1F24", halo=False)
        self.text(32, 62, [subtitle], size=10.6, anchor="start", color="#444444", halo=False)
        self.text(W - 32, 32, stamp, size=11.05, anchor="end", color="#444444", halo=False)

    # ---- output ----
    def to_svg(self):
        cols = {c for c, *_ in SERVICE.values()} | {INK}
        marks = "".join(f'<marker id="ah-{c.strip("#")}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in sorted(cols))   # sorted: byte-reproducible output (V3.4)
        parts = list(self.svg)
        for a, b, _, _, dx in self.shifts:
            if b > a: parts[a] = f'<g transform="translate({dx},0)">' + parts[a]; parts[b - 1] = parts[b - 1] + "</g>"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="100%" style="height:auto;display:block" font-family="{FONT}">'
                f'<defs>{marks}</defs>' + "".join(parts) + "</svg>")

    def _shifted_cells(self):
        import re
        cells = list(self.cells)
        for _, _, c0, c1, dx in self.shifts:
            for i in range(c0, c1):
                if 'parent="1"' not in cells[i]: continue          # children of groups are relative to the group
                cells[i] = re.sub(r'(<mxGeometry x=")([-\d.]+)', lambda m: m.group(1) + f"{float(m.group(2)) + dx:.1f}", cells[i])
                cells[i] = re.sub(r'(<mxPoint x=")([-\d.]+)', lambda m: m.group(1) + f"{float(m.group(2)) + dx:.1f}", cells[i])
        return cells

    def to_drawio(self, name):
        model = (f'<mxGraphModel grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
                 f'pageWidth="{self.W}" pageHeight="{self.H}" background="#FFFFFF" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
                 + "".join(self._shifted_cells()) + "</root></mxGraphModel>")
        return f'<mxfile host="Chmltech pfd_sheet_V3" agent="Chmltech"><diagram id="pfd" name="{escape(name)}">{model}</diagram></mxfile>'
