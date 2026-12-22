"""Vendor-neutral swim-lane diagrams for course lessons (V5.160). Reuses the drawing helpers of the
Business Central series (content/articles/bc/bcommon.py) but takes its own legend, and can mark
numbered pain points with red circles."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "articles", "bc"))
from bcommon import C, svg_open, defs, rect, line, txt, box, path, legend  # noqa: E402

FILLS = {"": "#ffffff", "sys": "#eef3fb", "human": "#fff7e6", "end": "#f1f3f6"}
STROKES = {"": C["navy"], "sys": C["blue"], "human": C["amber"], "end": C["grey"]}


def swimlane(uid, label, lanes, steps, edges, cols, key, min_w=720, lane_h=92, col_w=148, bw=132, bh=72, head=104, top=12, fs=15):
    """lanes: names top to bottom ('|' splits a name). steps: {id: (lane, col, text, kind[, pain number])}
    with kind in '', 'sys', 'human', 'end'. edges: [(a, b, label)]. key: [(kind, label)], plus a pain-point
    entry when any step has a number."""
    W = head + cols * col_w + 12
    H = top + len(lanes) * lane_h + 44
    s = svg_open(W, H, label).replace("<svg ", f'<svg style="width:100%;height:auto;min-width:{min_w}px" ', 1) + defs(uid)
    for i, name in enumerate(lanes):
        y = top + i * lane_h
        s += rect(0, y, W, lane_h, "#fbfcfe" if i % 2 == 0 else "#f4f6fa", 0)
        s += line(0, y, W, y, C["light"], 1)
        s += rect(0, y, head - 10, lane_h, "#e8edf3", 0)
        parts = name.split("|")
        for j, part in enumerate(parts):
            s += txt((head - 10) / 2, y + lane_h / 2 + 5 + (j - (len(parts) - 1) / 2) * 16, part, 13, C["navy"], "middle", "700")
    s += line(0, top + len(lanes) * lane_h, W, top + len(lanes) * lane_h, C["light"], 1)
    pos, marks = {}, ""
    for k, st in steps.items():
        ln, col, text, kind = st[:4]
        x = head + col * col_w + (col_w - bw) / 2
        y = top + ln * lane_h + (lane_h - bh) / 2
        pos[k] = (x, y)
        s += box(x, y, bw, bh, text, FILLS[kind], STROKES[kind], fs)
        if len(st) > 4 and st[4]:
            cx, cy = x + bw - 2, y + 2
            marks += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10" fill="{C["red"]}" stroke="#ffffff" stroke-width="1.5"/>'
                      + txt(cx, cy + 4.2, str(st[4]), 11.5, "#ffffff", "middle", "700"))
    for e in edges:
        a, b, lab = e[:3]
        where = e[3] if len(e) > 3 else "end"          # bent edges: label by the arrow ("end") or by the start ("start")
        (xa, ya), (xb, yb) = pos[a], pos[b]
        ca, cb = steps[a][1], steps[b][1]
        if ca == cb:
            x = xa + bw / 2
            pts = [(x, ya + bh), (x, yb)] if yb > ya else [(x, ya), (x, yb + bh)]
            s += path(pts, uid)
            if lab:
                s += txt(x + 6, (pts[0][1] + pts[1][1]) / 2 + 4, lab, 10.5, C["mute"])
        else:
            x1, y1, x2, y2 = xa + bw, ya + bh / 2, xb, yb + bh / 2
            if abs(y1 - y2) < 0.5:
                pts = [(x1, y1), (x2, y2)]
            else:
                mx = x1 + (x2 - x1) / 2 if cb == ca + 1 else x1 + (col_w - bw) / 2
                pts = [(x1, y1), (mx, y1), (mx, y2), (x2, y2)]
            s += path(pts, uid)
            if lab and abs(y1 - y2) < 0.5:
                s += txt((x1 + x2) / 2, y1 - 6, lab, 10.5, C["mute"], "middle")
            elif lab and where == "start":
                s += txt(pts[1][0] + 5, y1 + (16 if y2 > y1 else -8), lab, 10.5, C["mute"])
            elif lab:
                s += txt(pts[2][0] - 4, y2 - 6, lab, 10.5, C["mute"], "end")
    items = [(FILLS[k], STROKES[k], lab) for k, lab in key]
    lg, end = legend(items, head, H - 14, 12.5)
    s += lg
    if marks:
        s += (f'<circle cx="{end + 8:.1f}" cy="{H - 18:.1f}" r="8" fill="{C["red"]}"/>'
              + txt(end + 8, H - 14.5, "1", 10, "#ffffff", "middle", "700") + txt(end + 22, H - 14, "Pain point (see table)", 12.5, C["mute"]))
    return s + marks + "</svg>"


def export_png(svg, out_png):
    """Write a PNG copy (2x) with rsvg-convert, for delivery alongside the lesson."""
    tmp = out_png[:-4] + ".svg"
    open(tmp, "w", encoding="utf-8").write(svg)
    subprocess.run(["rsvg-convert", "-z", "2", "-b", "white", tmp, "-o", out_png], check=True)
    os.remove(tmp)
