"""Drawing check for the engineering PFD sheets of Vol. 106, Issue 38 (Figure 1 and Appendix A). V3.4.

Wraps a pfd_sheet_V3.Sheet so that each equipment symbol is registered under the agent's unit tag and each battery-limit
arrow is registered as a battery-limit box, then checks the drawing against the agent's flowsheet JSON:
  - every stream id in the JSON is drawn exactly once, and no other stream is drawn;
  - the first point of each drawn stream lies on the symbol of the stream's "from" unit (or on a battery-limit arrow when
    "from" is BL) and its last point lies on the symbol of its "to" unit (or on a battery-limit arrow), and no other
    symbol is nearer to that end point;
  - every unit in the JSON is drawn as exactly one symbol and has exactly one call-out;
  - every call-out shows the unit's name from the JSON, with line breaks as the only change.
The end points are typed by hand in the drawing scripts and the unit positions are read from the symbols drawn, so a
line that ends on the wrong unit fails the check. The check does not follow a line between its ends (a line that passes
under another symbol is not detected) and does not look at line services; those were checked by eye.
Symbol boxes are read from the draw.io cells the kit writes, so the drawing itself is unchanged by the check.
"""
import math, re

_GEOM = re.compile(r'parent="1"><mxGeometry x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"')
TOL = 6.0          # px: an end point may sit this far outside a symbol's box (arrow heads stop short of outlines)


def _dist(p, box):
    x, y = p; x0, y0, x1, y1 = box
    dx = max(x0 - x, 0, x - x1); dy = max(y0 - y, 0, y - y1)
    return math.hypot(dx, dy)


class CheckedSheet:
    def __init__(self, sh, pk):
        self.sh, self.pk = sh, pk
        self.U = {u["tag"]: u["name"] for u in pk["units"]}
        self.S = {s["id"]: s for s in pk["streams"]}
        self.box, self.bl, self.drawn, self.called = {}, [], [], []

    def unit(self, tag, kind, *a, **k):
        """Draw symbol `kind` (a Sheet method) for unit `tag` and record its box from the cells written."""
        assert tag in self.U, f"{tag} is not a unit of the agent's file"
        assert tag not in self.box, f"{tag} drawn twice"
        n0 = len(self.sh.cells)
        getattr(self.sh, kind)(*a, **k)
        boxes = [tuple(map(float, m.groups())) for c in self.sh.cells[n0:] for m in [_GEOM.search(c)] if m]
        assert boxes, (tag, kind)
        self.box[tag] = (min(b[0] for b in boxes), min(b[1] for b in boxes),
                         max(b[0] + b[2] for b in boxes), max(b[1] + b[3] for b in boxes))

    def offpage(self, x, y, w, h, *a, **k):
        self.sh.offpage(x, y, w, h, *a, **k); self.bl.append((x, y, x + w, y + h))

    def _end_ok(self, p, want):
        d = {t: _dist(p, b) for t, b in self.box.items()}
        d["BL"] = min((_dist(p, b) for b in self.bl), default=1e9)
        best = min(d.values())
        return d[want] <= TOL and d[want] <= best + 1e-9, d[want]

    def stream(self, sid, pts, *a, **k):
        assert sid in self.S, f"{sid} is not a stream of the agent's file"
        assert sid not in self.drawn, f"{sid} drawn twice"
        self.drawn.append(sid); self.sh.stream(pts, *a[:1], sid, *a[1:], **k)
        self._ends = getattr(self, "_ends", []) + [(sid, pts[0], pts[-1])]

    def callout(self, x, y, tag, anchor="middle", wrapped=None, **k):
        """Call-out with the JSON name; `wrapped` may give the same name with line breaks inserted."""
        name = wrapped if wrapped is not None else self.U[tag]
        assert name.replace("\n", " ") == self.U[tag], (tag, name, self.U[tag])
        self.called.append(tag); self.sh.callout(x, y, tag, name, anchor=anchor, **k)

    def verify(self):
        assert sorted(self.drawn) == sorted(self.S), set(self.S) ^ set(self.drawn)
        assert set(self.box) == set(self.U), set(self.U) ^ set(self.box)
        assert sorted(self.called) == sorted(self.U), (sorted(self.called), sorted(self.U))
        for sid, a, b in self._ends:
            s = self.S[sid]
            ok, d = self._end_ok(a, s["from"]); assert ok, f"{sid}: start {a} is not on {s['from']} ({d:.1f} px)"
            ok, d = self._end_ok(b, s["to"]); assert ok, f"{sid}: end {b} is not on {s['to']} ({d:.1f} px)"
        return len(self.drawn), len(self.box)
