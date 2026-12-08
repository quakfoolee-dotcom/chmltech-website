"""Draw a PFD from a flowsheet JSON file as an editable draw.io (diagrams.net) file (Chmltech Online Journal, Vol. 106, Issue 36). V2.

V2 replaces the Graphviz block drawing of render_V1.py with a draw.io diagram: process-equipment symbols (draw.io's P&ID
library where it has a matching symbol, simple ISO-style shapes otherwise), tag and name under each unit, labelled
battery-limit terminals, and right-angle stream connectors carrying the stream ids. Graphviz (dot, left to right) only
places the units; draw.io routes the connectors, and every element stays editable.
Usage: python render_drawio_V2.py flowsheet.json out.drawio      (needs the Graphviz 'dot' program on PATH)
Open the result in draw.io (app.diagrams.net or the desktop app); File > Export as gives SVG, PNG or PDF.
Changelog: V2 (Dec 2026) draw.io output with process-equipment symbols. V1: Graphviz SVG with block shapes.
"""
import html, json, subprocess, sys
from xml.sax.saxutils import escape

NAVY, BLUE, GREY, FILL, RXFILL, COLFILL = "#0B2A5A", "#0B6FA4", "#5A6577", "#EAF4FB", "#FBE9DE", "#E3EEDA"
PX = 1.45                          # draw.io px per Graphviz point
SIZE = {"tank": (0.75, 0.9), "bin": (0.65, 0.9), "vessel": (0.45, 0.95), "separator": (0.45, 0.95), "pump": (0.42, 0.42),
        "compressor": (0.6, 0.6), "blower": (0.55, 0.55), "mixer": (0.16, 0.16), "splitter": (0.16, 0.16), "heater": (0.5, 0.5),
        "cooler": (0.5, 0.5), "condenser": (0.5, 0.5), "heat_exchanger": (0.55, 0.55), "boiler": (0.7, 0.75), "evaporator": (0.6, 0.95),
        "furnace": (0.95, 0.75), "reactor": (0.55, 1.05), "column": (0.45, 1.5), "absorber": (0.45, 1.4), "stripper": (0.45, 1.4),
        "crystallizer": (0.7, 0.9), "filter": (0.85, 0.5), "centrifuge": (0.55, 0.55), "dryer": (0.95, 0.55), "adsorber": (0.45, 1.15)}
STYLE = {   # P&ID stencil names as listed in draw.io's own P&ID library
    "tank": "shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=7;",
    "bin": "shape=mxgraph.pid.misc.bin;",
    "vessel": "rounded=1;arcSize=50;", "separator": "rounded=1;arcSize=50;",
    "pump": "ellipse;", "centrifuge": "ellipse;",
    "compressor": "shape=mxgraph.pid.compressors.centrifugal_compressor;",
    "blower": "shape=mxgraph.pid.compressors.centrifugal_compressor;",
    "mixer": "ellipse;fillColor=" + NAVY + ";", "splitter": "ellipse;fillColor=" + NAVY + ";",
    "heater": "ellipse;", "cooler": "ellipse;", "condenser": "ellipse;",
    "heat_exchanger": "shape=doubleEllipse;",
    "boiler": "shape=mxgraph.pid.misc.boiler_(dome);",
    "evaporator": "rounded=1;arcSize=30;",
    "furnace": "shape=mxgraph.pid.misc.combustion_chamber;fillColor=" + RXFILL + ";",
    "reactor": "rounded=1;arcSize=45;fillColor=" + RXFILL + ";",
    "column": "shape=mxgraph.pid2misc.column;columnType=tray;fillColor=" + COLFILL + ";",
    "absorber": "shape=mxgraph.pid2misc.column;columnType=fixed;fillColor=" + COLFILL + ";",
    "stripper": "shape=mxgraph.pid2misc.column;columnType=fixed;fillColor=" + COLFILL + ";",
    "adsorber": "shape=mxgraph.pid2misc.column;columnType=fixed;",
    "crystallizer": "shape=mxgraph.pid.misc.mixer;",
    "filter": "shape=mxgraph.pid.filters.press_filter;",
    "dryer": "shape=mxgraph.pid.misc.dryer;",
}


def _wrap(t, n=14):
    out, line = [], ""
    for x in t.split():
        if len(line) + len(x) + 1 > n and line: out.append(line); line = x
        else: line = (line + " " + x).strip()
    if line: out.append(line)
    return out


def layout(pk):
    """Place units and battery-limit terminals with Graphviz. Each unit's box holds its symbol and the label below it."""
    L = ["digraph PFD {", "graph [rankdir=LR, nodesep=0.35, ranksep=0.6, pad=0.2];", 'node [shape=box, fixedsize=true, label=""];']
    sym = {}
    for u in pk["units"]:
        w, h = SIZE.get(u.get("type"), (0.6, 0.6))
        lines = [u["tag"]] + _wrap(u.get("name", ""))
        lw, lh = max(len(t) for t in lines) * 7.2 / 72 + 0.12, len(lines) * 15 / 72 + 0.08
        L.append(f'"{u["tag"]}" [width={max(w, lw):.2f}, height={h + lh:.2f}];'); sym[u["tag"]] = (w * 72, h * 72)
    term = {}
    for i, s in enumerate(pk["streams"]):
        a, b = s["from"], s["to"]
        lines = _wrap(s.get("description", "") or s.get("id", ""), 14) or [""]
        tw, th = max(len(t) for t in lines) * 6.6 / 72 + 0.1, len(lines) * 14 / 72 + 0.06
        if a == "BL": a = f"_in{i}"; term[a] = s.get("description", ""); L.append(f'"{a}" [width={tw:.2f}, height={th:.2f}];')
        if b == "BL": b = f"_out{i}"; term[b] = s.get("description", ""); L.append(f'"{b}" [width={tw:.2f}, height={th:.2f}];')
        L.append(f'"{a}" -> "{b}";')
    L.append("}")
    d = json.loads(subprocess.run(["dot", "-Tjson"], input="\n".join(L), capture_output=True, text=True, check=True).stdout)
    H = float(d["bb"].split(",")[3]); W = float(d["bb"].split(",")[2])
    nodes = {}
    for o in d["objects"]:
        if "pos" not in o: continue
        x, y = map(float, o["pos"].split(",")); bw, bh = float(o["width"]) * 72, float(o["height"]) * 72
        nodes[o["name"]] = {"cx": x, "top": H - y - bh / 2, "bw": bw, "bh": bh}
    return {"W": W, "H": H, "nodes": nodes, "sym": sym, "term": term, "units": {u["tag"]: u for u in pk["units"]}}


def to_drawio(pk, title=None):
    """Return (mxGraphModel XML, full .drawio file XML)."""
    lay = layout(pk); S = PX
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']; ids = {}
    for k, (name, nd) in enumerate(lay["nodes"].items()):
        cid = f"n{k}"; ids[name] = cid
        if name in lay["units"]:
            u = lay["units"][name]; t = u.get("type", ""); w, h = lay["sym"][name]
            x, y = (nd["cx"] - w / 2) * S, nd["top"] * S
            val = escape(f"<b>{html.escape(u['tag'])}</b><br>{html.escape(u.get('name', ''))}", {'"': "&quot;"})
            st = STYLE.get(t, "rounded=1;")
            st += ("" if "fillColor" in st else f"fillColor={FILL};") + (f"html=1;whiteSpace=wrap;strokeColor={BLUE};strokeWidth=1.5;fontSize=12;"
                   f"fontColor={NAVY};verticalLabelPosition=bottom;verticalAlign=top;align=center;labelBackgroundColor=#FFFFFF;spacingTop=2;")
            cells.append(f'<mxCell id="{cid}" value="{val}" style="{st}" vertex="1" parent="1"><mxGeometry x="{x:.1f}" y="{y:.1f}" width="{w * S:.1f}" height="{h * S:.1f}" as="geometry"/></mxCell>')
        else:
            x, y = (nd["cx"] - nd["bw"] / 2) * S, nd["top"] * S
            val = escape(html.escape(lay["term"].get(name, "")), {'"': "&quot;"})
            st = f"text;html=1;align=center;verticalAlign=middle;whiteSpace=wrap;fontSize=11;fontColor={GREY};"
            cells.append(f'<mxCell id="{cid}" value="{val}" style="{st}" vertex="1" parent="1"><mxGeometry x="{x:.1f}" y="{y:.1f}" width="{nd["bw"] * S:.1f}" height="{nd["bh"] * S:.1f}" as="geometry"/></mxCell>')
    for j, s in enumerate(pk["streams"]):
        a = f"_in{j}" if s["from"] == "BL" else s["from"]; b = f"_out{j}" if s["to"] == "BL" else s["to"]
        st = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;endSize=6;strokeColor={NAVY};strokeWidth=1.3;"
              f"fontSize=10;fontColor={BLUE};labelBackgroundColor=#FFFFFF;jumpStyle=arc;jumpSize=8;")
        cells.append(f'<mxCell id="s{j}" value="{escape(s.get("id", ""))}" style="{st}" edge="1" parent="1" source="{ids[a]}" target="{ids[b]}">'
                     f'<mxGeometry relative="1" as="geometry"/></mxCell>')
    model = (f'<mxGraphModel adaptiveColors="auto" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" '
             f'pageWidth="{int(lay["W"] * S + 40)}" pageHeight="{int(lay["H"] * S + 40)}" math="0" shadow="0"><root>' + "".join(cells) + "</root></mxGraphModel>")
    name = escape(title or pk.get("process", "PFD"), {'"': "&quot;"})
    return model, f'<mxfile host="Chmltech render_drawio_V2"><diagram id="pfd" name="{name}">{model}</diagram></mxfile>'


if __name__ == "__main__":
    _, xml = to_drawio(json.load(open(sys.argv[1], encoding="utf-8")))
    open(sys.argv[2], "w", encoding="utf-8").write(xml)
