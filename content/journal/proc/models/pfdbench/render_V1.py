"""Draw a PFD as SVG from a flowsheet JSON file (Chmltech Online Journal, Vol. 106, Issue 38). V1.

The flowsheet JSON is the deliverable; this script is a deterministic view of it. Units become simplified block symbols
labelled with tag and name, streams become arrows, and every battery-limit stream gets its own labelled terminal.
Layout by Graphviz (dot), left to right. Not full ISO 10628 graphics.
Usage: python render_V1.py flowsheet.json out.svg      (needs the Graphviz 'dot' program on PATH)
"""
import html, json, subprocess, sys

NAVY, BLUE, GREY = "#0B2A5A", "#0B6FA4", "#8A94A6"
SHAPE = {"tank": "cylinder", "bin": "invtrapezium", "vessel": "cylinder", "separator": "cylinder", "pump": "circle", "compressor": "trapezium",
         "blower": "trapezium", "mixer": "invtriangle", "splitter": "triangle", "heater": "ellipse", "cooler": "ellipse", "condenser": "ellipse",
         "heat_exchanger": "ellipse", "boiler": "ellipse", "evaporator": "box3d", "furnace": "house", "reactor": "box", "column": "box",
         "absorber": "box", "stripper": "box", "crystallizer": "box3d", "filter": "parallelogram", "centrifuge": "octagon", "dryer": "cds",
         "adsorber": "box"}
FILL = {"reactor": "#FBE9DE", "furnace": "#FBE9DE", "column": "#E3EEDA", "absorber": "#E3EEDA", "stripper": "#E3EEDA"}


def wrap(t, n=16):
    w, out, line = t.split(), [], ""
    for x in w:
        if len(line) + len(x) + 1 > n and line: out.append(line); line = x
        else: line = (line + " " + x).strip()
    if line: out.append(line)
    return "<br/>".join(html.escape(x) for x in out)


def to_dot(pk):
    L = ['digraph PFD {', 'graph [rankdir=TB, nodesep=0.25, ranksep=0.32, newrank=true, bgcolor="transparent", pad=0.15, fontname="Inter, DejaVu Sans"];',
         f'node [fontname="Inter, DejaVu Sans", fontsize=10, color="{BLUE}", penwidth=1.3, style="filled", fillcolor="#EAF4FB", fontcolor="{NAVY}", margin="0.08,0.04"];',
         f'edge [color="{NAVY}", penwidth=1.1, arrowsize=0.7, fontname="Inter, DejaVu Sans", fontsize=8.5, fontcolor="{BLUE}"];']
    for u in pk["units"]:
        t = u.get("type", "")
        tall = t in ("column", "absorber", "stripper", "adsorber")
        lab = f'<<b>{html.escape(u["tag"])}</b><br/><font point-size="8.5">{wrap(u.get("name", ""))}</font>>'
        per = ', peripheries=2' if t == "heat_exchanger" else ''
        extra = per + ', width=0.9, height=1.25' if tall else (', width=0.55, height=0.55, fixedsize=false' if t in ("pump", "mixer", "splitter") else '')
        L.append(f'"{u["tag"]}" [shape={SHAPE.get(t, "box")}, fillcolor="{FILL.get(t, "#EAF4FB")}", label={lab}{extra}];')
    for i, s in enumerate(pk["streams"]):
        a, b = s["from"], s["to"]; sid = html.escape(s.get("id", ""))
        desc = wrap(s.get("description", "") or "", 18)
        if a == "BL":
            a = f"in{i}"; L.append(f'"{a}" [shape=plaintext, style="", label=<{desc}>, fontsize=8, fontcolor="{GREY}"];')
        if b == "BL":
            b = f"out{i}"; L.append(f'"{b}" [shape=plaintext, style="", label=<{desc}>, fontsize=8, fontcolor="{GREY}"];')
        L.append(f'"{a}" -> "{b}" [xlabel="{sid}"];')
    L.append("}")
    return "\n".join(L)


def render(pk, out_svg):
    svg = subprocess.run(["dot", "-Tsvg"], input=to_dot(pk), capture_output=True, text=True, check=True).stdout
    open(out_svg, "w", encoding="utf-8").write(svg)
    return out_svg


if __name__ == "__main__":
    render(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
