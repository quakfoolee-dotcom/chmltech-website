"""Schematics for agentic_rag_eng.py (Agentic RAG in Engineering). Values match the lessons."""
from _schem import *

FIGS = {}


def add(n, after, key, f, k, t, c):
    FIGS[n] = (after, figure("e%02d-%s" % (n, key), f, k, t, c))


def pump(f, x, y, s=1.0, c=NAVY):
    """Centrifugal pump symbol: circle, discharge at the top."""
    return f.raw(f'<circle cx="{x}" cy="{y}" r="{24 * s}" fill="#fff" stroke="{c}" stroke-width="2.4"/><path d="M{x - 24 * s} {y}L{x} {y - 24 * s}L{x + 24 * s} {y}" fill="none" stroke="{c}" stroke-width="2"/>')


# 1 pump scene
f = Fig(326, "Schematic of pump P-101 on foundation pad 3. Water flows from the raw water tank through the pump to treatment. Five disciplines are attached: process flow 120 to 150 cubic metres per hour, motor 18.5 to 22 kilowatts, circuit MCC-2-07, mass of the pump set on pad 3 from 310 to 365 kilograms, flow alarm FIC-101.")
f.raw(f'<path d="M0 262H720" stroke="{GREY}" stroke-width="2"/><rect x="0" y="262" width="720" height="14" fill="{LIGHT}"/>')
f.raw(f'<rect x="20" y="120" width="104" height="142" rx="4" fill="#fff" stroke="{NAVY}" stroke-width="2"/><rect x="21.5" y="162" width="101" height="99" fill="#cfe2f7"/><path d="M21.5 162q12-6 25 0t25 0t25 0t26 0" fill="none" stroke="{BLUE}" stroke-width="2"/>')
f.t(72, 108, "Raw water tank", 13, INK, "middle", True)
f.raw(f'<path d="M124 226H226" stroke="{BLUE}" stroke-width="9"/><path d="M250 202V70H640" stroke="{BLUE}" stroke-width="9" fill="none"/><path d="M632 60l18 10-18 10z" fill="{BLUE}"/>')
f.rect(196, 252, 220, 12, "#cfd6e0", NAVY, 2)
pump(f, 250, 226)
f.raw(f'<path d="M274 226H306" stroke="{NAVY}" stroke-width="6"/>').rect(306, 202, 88, 48, "#fff7e6", AMBER, 6, 2)
f.t(350, 231, "Motor", 13, INK, "middle", True)
f.raw(f'<path d="M394 214H470V188" fill="none" stroke="{AMBER}" stroke-width="2.4"/>').rect(440, 116, 60, 72, "#fff7e6", AMBER, 4, 2).t(470, 156, "MCC", 13, INK, "middle", True)
f.raw(f'<path d="M420 65V49" stroke="{GREEN}" stroke-width="1.8" stroke-dasharray="4 3"/><circle cx="420" cy="33" r="16" fill="#fff" stroke="{GREEN}" stroke-width="2.4"/>').t(420, 37, "FIC", 11.5, GREEN, "middle", True)
f.t(264, 104, "Process", 13, BLUE, b=True).t(264, 121, "120 → 150 m³/h", 13)
f.t(264, 152, "Mechanical", 13, "#a86f12", b=True).t(264, 169, "18.5 → 22 kW motor", 13)
f.t(514, 146, "Electrical", 13, "#a86f12", b=True).t(514, 163, "circuit MCC-2-07", 13)
f.t(446, 38, "Software: low-flow alarm in FIC-101", 13, GREEN, b=True)
f.t(306, 300, "Structural: pump set on Pad 3, 310 → 365 kg", 13, INK, "middle", True)
f.t(660, 104, "To treatment", 13, INK, "middle", True).t(190, 208, "P-101", 14, NAVY, "middle", True)
add(1, "That changes a motor, a cable, a concrete pad and a line of code.</p>", "pump", f, "The running case", "One pump, five disciplines", "A new flow in Rev 3 touches everything that is fixed to this pump.")

# 2 annotated datasheet
f = Fig(262, "A datasheet line with six callouts: value, unit, condition, source, revision and status, owner.")
f.doc(200, 6, 320, 246, NAVY, 0)
f.t(218, 34, "DS-P-101   Pump datasheet", 14, INK, b=True).t(218, 56, "Rev 3, issued for design, March 4", 13)
f.raw(f'<path d="M212 70H508" stroke="{LIGHT}" stroke-width="2"/>')
f.t(218, 86, "Design flow", 12, MUTE).t(218, 106, "150", 18, BLUE, b=True).t(262, 105, "m³/h", 14, BLUE, b=True)
f.t(218, 142, "Raw water, 5 to 20 °C,|one pump running", 13)
f.t(218, 206, "Page 1, line 12", 13).t(218, 236, "Owner: Tomas", 13)
for i, (s, y, y2) in enumerate([("1  Value", 100, 100), ("3  Condition", 148, 148), ("4  Source", 202, 202)]):
    f.t(96, y + 5, s, 14, NAVY, "end", True)
    f.a([(104, y), (212, y)], BLUE)
for s, y, xe in (("5  Revision, status", 52, 456), ("2  Unit", 100, 306), ("6  Owner", 232, 312)):
    f.t(560, y + 5, s, 14, NAVY, b=True)
    f.a([(552, y), (xe, y)], BLUE)
add(2, "If one part is missing, the answer must say so.</p>", "datasheet", f, "Reading a datasheet", "Where the six parts stand", "All six are on one page here. In real projects they are often in three places.")

# 4 staircase
f = Fig(268, "Four steps of trust. Look up: open the source. Compare: check flags and a sample. Draft: full documented check. Decide: people only.")
S = [("1 Look up", "Open the source", "g"), ("2 Compare", "Check all flags|and a sample", "g"), ("3 Draft", "Full documented|check", "h"), ("4 Decide", "People only", "r")]
for i, (s, u, k) in enumerate(S):
    h = 74 + i * 44
    f.b(20 + i * 160, 226 - h, 150, h, "", k)
    f.t(95 + i * 160, 226 - h + 24, s, 15, INK, "middle", True).t(95 + i * 160, 226 - h + 46, u, 12.5, MUTE, "middle")
f.a([(20, 246), (690, 246)], GREY).t(355, 263, "more control, because an error costs more", 12.5, MUTE, "middle")
f.t(20, 24, "High consequence?|Use the control of step 3.", 14, RED, b=True)
f.a([(215, 30), (415, 30), (415, 64)], RED)
add(4, "Treat it like level 3. The task and the consequence together set the control.</p>", "stairs", f, "Levels of trust", "Each step needs more control", "The assistant may climb three steps. The fourth belongs to people.")

# 5 revisions on a time line
f = Fig(270, "Timeline of one document. Rev 2 issued for construction in January, Rev 3 issued for design in March, Rev 4 draft today. A designer uses Rev 3. The site uses Rev 2, with a warning if Rev 3 changes the value. A reviewer sees Rev 4, marked as a draft.")
f.a([(20, 118), (704, 118)], GREY, sw=2.4)
for x, s, u, d, c in ((60, "Rev 2", "Issued for construction", "January", GREEN), (300, "Rev 3", "Issued for design", "March", BLUE), (540, "Rev 4", "Draft, for comment", "Today", GREY)):
    f.doc(x, 18, 58, 72, c, 3).t(x + 70, 44, s, 15, c, b=True).t(x + 70, 64, u, 12, INK)
    f.raw(f'<circle cx="{x + 29}" cy="118" r="7" fill="{c}"/>').t(x + 29, 144, d, 13, MUTE, "middle")
for x, s, u, k in ((20, "Site asks", "→ Rev 2, warn if Rev 3 differs", "g"), (258, "Designer asks", "→ Rev 3", "s"), (500, "Reviewer asks", "→ Rev 4, marked as draft", "k")):
    f.b(x, 176, 212 if x != 258 else 224, 62, s, k, 14, sub=u)
f.t(360, 262, "The newest file is the right answer for only one of the three.", 13, RED, "middle", True)
add(5, "The right question is: <strong>which issue is approved for this purpose?</strong></p>", "revisions", f, "Same document, same day", "Three people, three valid answers", "The purpose of the question selects the revision.")

# 6 mini P&ID
f = Fig(300, "A small piping diagram with a tank, a pump, three valves and a flow controller. AI reads the printed tags well, symbols poorly, and connections worst.")
f.rect(10, 6, 452, 284, "#fdfdfb", GREY, 6)
f.raw(f'<path d="M50 60V180a34 14 0 0 0 68 0V60a34 14 0 0 0-68 0a34 14 0 0 0 68 0" fill="#eef3fb" stroke="{NAVY}" stroke-width="2"/>').t(84, 128, "T-3", 14, INK, "middle", True)
f.raw(f'<path d="M84 194V232H196M244 232M220 208V92H430M258 92V174H430" fill="none" stroke="{NAVY}" stroke-width="2.4"/>')
pump(f, 220, 232).t(262, 262, "P-101", 14, INK, b=True)
def valve(x, y): f.raw(f'<path d="M{x - 11} {y - 8}V{y + 8}L{x + 11} {y - 8}V{y + 8}z" fill="#fff" stroke="{NAVY}" stroke-width="2"/>')
valve(140, 232); valve(310, 92); valve(360, 174)
f.t(140, 218, "V-11", 12, INK, "middle").t(310, 68, "V-12", 12, INK, "middle").t(360, 160, "V-13", 12, INK, "middle")
f.raw(f'<circle cx="385" cy="50" r="17" fill="#fff" stroke="{NAVY}" stroke-width="2"/><path d="M385 67V92" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="4 3"/>').t(385, 54, "FIC", 11.5, INK, "middle", True).t(408, 54, "101", 12)
f.t(376, 112, "to filter 1", 12, MUTE).t(376, 196, "to drain", 12, MUTE)
f.raw(f'<circle cx="258" cy="92" r="9" fill="none" stroke="{RED}" stroke-width="2.6"/><circle cx="310" cy="92" r="17" fill="none" stroke="{AMBER}" stroke-width="2.4"/><rect x="258" y="248" width="48" height="19" rx="4" fill="none" stroke="{GREEN}" stroke-width="2.2"/>')
for x, y, n, c in ((322, 257, "1", GREEN), (338, 74, "2", "#a86f12"), (240, 74, "3", RED)): f.raw(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>').t(x, y + 4, n, 11.5, "#fff", "middle", True)
for y, s, u, c in ((40, "1  Printed tags", "Mostly read correctly", GREEN), (124, "2  Symbols", "Is this a valve, and is it|normally open or closed?", AMBER), (218, "3  Connections", "Does the drain line start here?|One missed branch changes|which valves isolate the pump.", RED)):
    f.raw(f'<rect x="484" y="{y - 14}" width="8" height="{66 if y != 40 else 42}" rx="3" fill="{c}"/>').t(504, y, s, 15, INK, b=True).t(504, y + 20, u, 13, MUTE)
add(6, "In a piping, wiring or network diagram, the connection is the information.</p>", "pid", f, "What a model sees", "Good at text, weak at symbols, weakest at connections", "The numbers mark the same three things on the drawing. Simplified: flow transmitter and control valve are not shown.")

# 7 units
f = Fig(280, "Two unit traps. Torque: 85 pound-feet equals 115 newton metres, 85 newton metres is 26 percent too low. Pressure: 200 kilopascals gauge is 301 absolute, because the gauge starts at atmospheric pressure of 101.")
f.t(20, 22, "Torque: the same number, another unit", 14, INK, b=True)
for i, (v, l, c, r) in enumerate([(115, "85 lb·ft", GREEN, "= 115 N·m, as specified"), (85, "85 N·m", RED, "26% too low: the joint can loosen")]):
    y = 38 + i * 36
    f.t(86, y + 18, l, 13, INK, "end", True).rect(98, y, round(v * 2.4, 1), 26, c, rx=3).t(98 + v * 2.4 + 10, y + 18, r, 13)
f.raw(f'<path d="M0 128H720" stroke="{LIGHT}" stroke-width="2"/>').t(20, 154, "Pressure: the same gas, another zero", 14, INK, b=True)
X = lambda p: 60 + p * 1.7
f.a([(60, 212), (690, 212)], INK, sw=2)
for p, s in ((0, "Vacuum"), (101, "Atmosphere"), (301, "In the vessel")):
    f.raw(f'<path d="M{X(p):.1f} 204V220" stroke="{INK}" stroke-width="2"/>').t(X(p), 238, f"{p} kPa abs", 13, INK, "middle", True).t(X(p), 255, s, 12.5, MUTE, "middle")
f.a([(X(101), 188), (X(301), 188)], BLUE, both=True).t((X(101) + X(301)) / 2, 180, "200 kPa gauge", 13.5, BLUE, "middle", True)
f.t(20, 276, "Gauge pressure starts at the atmosphere, absolute pressure at vacuum.", 12.5, MUTE)
add(7, "lumber in feet, loads in kilopascals.</p>", "units", f, "Two frequent traps", "Same number, different meaning", "A value without its unit type is not a value.")

# 8 graph
f = Fig(312, "Network around pump P-101. Direct links: calculation C-014, load list, P&ID, pad 3, circuit MCC-2-07, loop FIC-101, painting specification. Second step: cable schedule, drawing S-204, control narrative. The generator study is missing until an engineer adds it.")
f.raw(f'<circle cx="250" cy="156" r="34" fill="{NAVY}"/>').t(250, 161, "P-101", 14, "#fff", "middle", True)
def node(x, y, w, s, k, d=None): f.b(x, y, w, 36, s, k, 12.5, dash=d)
node(14, 20, 132, "Calculation C-014", "s"); node(14, 138, 132, "Load list", "s"); node(14, 254, 132, "P&ID, line list", "s")
node(184, 8, 132, "Painting spec.", "k")
f.a([(146, 156), (216, 156)], head=False).a([(146, 38), (166, 38), (166, 143), (218, 143)], head=False).a([(146, 272), (166, 272), (166, 169), (218, 169)], head=False)
f.a([(250, 44), (250, 122)], GREY, "4 4", head=False)
R = [(38, "MCC-2-07", "Cable schedule"), (138, "Pad 3", "Drawing S-204"), (254, "FIC-101", "Control narrative")]
for y, a, b in R:
    node(372, y, 110, a, "h"); node(566, y, 146, b, "g")
    f.a([(482, y + 18), (566, y + 18)])
f.a([(284, 156), (372, 156)]).a([(282, 143), (328, 143), (328, 56), (372, 56)]).a([(282, 169), (328, 169), (328, 272), (372, 272)])
f.b(566, 84, 146, 36, "Generator study", "r", 12.5, dash="5 4").a([(427, 74), (427, 102), (566, 102)], RED, "5 4")
f.t(497, 96, "via MCC-2, missing", 11.5, RED, "middle", True)
f.t(14, 306, "Blue: names P-101. Amber: other names. Green: found only through the links. Grey: not affected.", 12.5, MUTE)
add(8, "The links find all six.</p>", "graph", f, "Mentions and links", "Three documents never mention the pump", "The dashed red link did not exist until Ravi added it.")

# 8b the chain of causes (replaces the old click-through flow)
f = Fig(318, "Chain of causes. Process: flow 120 to 150 cubic metres per hour, head 32 to 34 metres. This drives two branches. Mechanical: shaft power 14.5 to 18.8 kilowatts, motor 18.5 to 22, which then drives electrical, motor current 24 to 28 amperes, and structural, mass 310 to 365 kilograms. Software: the low-flow alarm must be reviewed.")
def card(x, y, w, h, s, k, L):
    f.b(x, y, w, h, "", k).t(x + 62, y + 23, s, 14.5, {"h": "#a86f12", "k": INK}.get(k, KIND[k][1]), b=True)
    for i, q in enumerate(L): f.t(x + 62, y + 43 + i * 17, q, 12.5)
card(0, 62, 196, 86, "Process", "s", ["120 → 150 m³/h", "head 32 → 34 m"])
card(262, 62, 206, 86, "Mechanical", "h", ["shaft 14.5 → 18.8 kW", "motor 18.5 → 22 kW"])
card(526, 6, 194, 86, "Electrical", "h", ["24 → 28 A at 600 V", "MCC-2-07"])
card(526, 122, 194, 86, "Structural", "k", ["310 → 365 kg", "Pad 3, vibration"])
card(262, 224, 206, 86, "Software", "g", ["alarm FIC-101: check", "pump minimum flow"])
f.a([(196, 105), (262, 105)]).t(229, 97, "power", 12, MUTE, "middle")
f.a([(468, 95), (497, 95), (497, 49), (526, 49)]).t(490, 40, "current", 12, MUTE, "middle")
f.a([(468, 115), (497, 115), (497, 165), (526, 165)]).t(490, 184, "mass", 12, MUTE, "middle")
f.a([(98, 148), (98, 267), (262, 267)]).t(112, 259, "new flow", 12, MUTE)
# small drawings
f.raw(f'<path d="M12 105H50" stroke="{BLUE}" stroke-width="9"/><path d="M42 94l14 11-14 11z" fill="{BLUE}"/>')
pump(f, 294, 105, .82)
f.raw(f'<path d="M562 22l-14 30h12l-6 24 20-33h-12l8-21z" fill="{AMBER}"/>')
f.rect(538, 172, 40, 12, GREY, rx=2).rect(546, 148, 24, 24, "#fff", INK, 3, 2)
f.raw(f'<circle cx="293" cy="267" r="17" fill="#fff" stroke="{GREEN}" stroke-width="2.4"/><path d="M293 257v12" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/><circle cx="293" cy="275" r="2.2" fill="{RED}"/>')
f.t(496, 246, 'Cable schedule, pad drawing and|control text never say "P-101".|Only the links lead there.', 13, NAVY, b=True)
FIGS_AFTER = {8: ("<h3>P-101 as a small network</h3>", figure("e08-chain", f, "Follow the causes", "From a flow to a line of code", "Each arrow says what is handed on. One new flow reaches four other disciplines."))}

# 9 standards gates
f = Fig(230, "Three gates for a standard. Licence: is AI use allowed in writing? If not, index only your own table. Edition: is it the one named by law, permit or contract? Clause: was the standard opened in this session? If not, mark as not verified.")
for i, (s, u, n) in enumerate([("Licence", "AI use allowed|in writing?", "Index only your|own table"), ("Edition", "Named by law, permit|or contract?", "Find the binding|document first"), ("Clause", "Standard opened|in this session?", "Mark it as|\"not verified\"")]):
    x = 20 + i * 190
    f.b(x, 14, 160, 78, s, "s", 15, sub=u)
    f.a([(x + 160, 53), (x + 190, 53)]).a([(x + 80, 92), (x + 80, 140)], RED).t(x + 90, 118, "no", 13, RED, b=True)
    f.b(x, 140, 160, 58, n, "r", 13)
    f.t(x + 175, 44, "yes", 12, GREEN, "middle", True)
f.b(590, 14, 118, 78, "Quote it", "g", 15, sub="original words,|with the page")
f.t(20, 222, "A clause number from the model's memory fails at the third gate, even if it is right.", 12.5, MUTE)
add(9, "\"Not verified. Check the standard.\"</p>", "gates", f, "Before you quote a clause", "Three gates for every standard", "The first gate comes before any upload.")

# 10 calc tool
f = Fig(262, "Calculation tool. Four inputs with sources go in. The approved tool, with version and tested range, returns 18.8 kilowatts and a 22 kilowatt motor. If an input has no source, the tool stops and asks the owner.")
for i, (s, u) in enumerate([("Flow 150 m³/h", "DS-P-101 Rev 3"), ("Head 34 m", "DS-P-101 Rev 3"), ("Density 1,000 kg/m³", "DB-001 Rev 4"), ("Efficiency 74%", "DS-P-101 Rev 3")]):
    y = 6 + i * 48
    f.b(10, y, 186, 40, s, "s", 13, sub=u)
    f.a([(196, y + 20), (226, y + 20), (226, 98), (258, 98)])
f.b(258, 34, 194, 128, "", "d")
f.t(355, 60, "PUMP-PWR 2.1", 15, "#fff", "middle", True).t(355, 84, "Owner: Tomas|Range: 5 to 500 m³/h|Six test cases passed", 12.5, "#dfe7f3", "middle")
f.a([(452, 98), (494, 98)]).b(494, 46, 214, 104, "", "g")
f.t(601, 72, "18.8 kW at the shaft", 14, INK, "middle", True).t(601, 95, "+ 15% margin (DB-001) = 21.6 kW", 12, INK, "middle").t(601, 124, "Next motor: 22 kW", 15, GREEN, "middle", True)
f.a([(355, 162), (355, 208)], RED).b(258, 208, 450, 46, "Input missing, no source, or outside the range: stop and ask", "r", 13, bold=True)
add(10, "The agent does not calculate. It fills in a form:</p>", "tool", f, "Agent and tool", "The agent collects, the tool calculates", "The red exit is as important as the green one.")

# 11 breakdown
f = Fig(286, "Breakdown of 2,000 compared values. 60 real conflicts: 54 flagged and 6 missed. 1,940 correct values: 78 false flags and 1,862 passed. The engineer checks 132 flags.")
f.b(10, 98, 120, 62, "2,000|values", "n", 15, bold=True)
f.a([(130, 129), (156, 129), (156, 65), (182, 65)]).a([(130, 129), (156, 129), (156, 193), (182, 193)])
f.b(182, 36, 140, 58, "60", "h", 17, sub="real conflicts").b(182, 164, 140, 58, "1,940", "k", 17, sub="correct values")
for y0, y, s, u, k in ((65, 6, "6", "missed", "r"), (65, 72, "54", "found", "g"), (193, 138, "78", "false flags", "h"), (193, 204, "1,862", "passed", "k")):
    f.a([(322, y0), (348, y0), (348, y + 27), (374, y + 27)]).b(374, y, 130, 54, s, k, 17, sub=u)
f.a([(504, 99), (536, 99), (536, 132), (566, 132)]).a([(504, 165), (536, 165), (536, 132), (566, 132)])
f.b(566, 100, 144, 64, "132 flags", "s", 16, sub="to check: 11 hours")
f.t(516, 22, "Silent in real work. In the|test, read these six first.", 12.5, RED, b=True)
f.t(10, 280, "A sample of 200 from the 1,868 unflagged values adds 5 hours.", 12.5, MUTE)
add(11, "If nobody prepares the team for that, they stop reading flags in the second week.</p>", "tree", f, "Where the values go", "2,000 values, 132 flags, 6 silent misses", "The most important box is the smallest one.")

# 12 site plan
f = Fig(292, "Site plan. The soil value from borehole BH-3 is valid on the east side within 20 metres. Tank A stands inside the area; depth and footing width must still be checked. Tank B on the west side stands outside, so the value is not valid there.")
f.rect(10, 8, 470, 262, "#f5f3ec", GREY, 6)
f.raw(f'<path d="M210 8C190 90 240 170 205 270" fill="none" stroke="{BLUE}" stroke-width="10" opacity=".35"/>')
f.t(64, 32, "West side", 13, MUTE, b=True).t(400, 32, "East side", 13, MUTE, b=True)
f.raw(f'<circle cx="352" cy="146" r="92" fill="{GREEN}" opacity=".13"/><circle cx="352" cy="146" r="92" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 5"/><circle cx="352" cy="146" r="6" fill="{INK}"/>')
f.t(352, 134, "BH-3", 13, INK, "middle", True).t(352, 258, "valid: 20 m around", 12.5, GREEN, "middle", True)
f.raw(f'<circle cx="396" cy="184" r="23" fill="#fff" stroke="{GREEN}" stroke-width="2.4"/><circle cx="104" cy="150" r="32" fill="#fff" stroke="{RED}" stroke-width="2.4"/>')
f.t(396, 189, "A", 15, GREEN, "middle", True).t(104, 156, "B", 16, RED, "middle", True)
f.t(104, 206, "no borehole here", 12.5, RED, "middle")
f.t(500, 34, "GEO-12, Rev 1", 14, INK, b=True).t(500, 56, "150 kPa, factored", 14, INK)
f.ok(512, 100, True).t(532, 105, "Tank A: the place fits", 14, INK, b=True).t(532, 124, "still check depth and|footing width", 12.5, MUTE).ok(512, 170, False).t(532, 175, "Tank B: not valid", 14, INK, b=True)
f.t(500, 208, "Same report, same|revision, correct value.|Only the place is wrong.", 13, MUTE)
f.t(10, 288, "River between the two sides. Plan not to scale.", 12, MUTE)
add(12, "The source is not wrong. The use is.</p>", "site", f, "Same report, two tanks", "A true value in the wrong place", "The validity of a value has borders. Write them down.")

# 13 dots
f = Fig(252, "One hundred dots for one hundred answers: 85 correct, 8 minor errors, 5 major errors, 2 critical errors. The limits are 12, 3 and 0, so the major and the critical errors are both over the limit and stop the launch.")
col = [GREEN] * 85 + ["#f0c987"] * 8 + [AMBER] * 5 + [RED] * 2
for i, c in enumerate(col):
    f.raw(f'<circle cx="{26 + (i % 20) * 21}" cy="{26 + (i // 20) * 25}" r="9" fill="{c}"/>')
    if c != GREEN: f.t(26 + (i % 20) * 21, 30 + (i // 20) * 25, {RED: "!", AMBER: "M"}.get(c, "m"), 11, "#fff" if c == RED else INK, "middle", True)
for i, (n, s, c) in enumerate([("85", "correct", GREEN), ("8", "m  minor: limit 12", "#f0c987"), ("5", "M  major: limit 3, too many", AMBER), ("2", "!  critical: limit 0, too many", RED)]):
    y = 26 + i * 30
    f.raw(f'<circle cx="476" cy="{y - 4}" r="8" fill="{c}"/>').t(526, y + 1, n, 16, INK, "end", True).t(538, y + 1, s, 13.5)
f.b(16, 164, 330, 72, "85% correct", "k", 18, sub="does not decide the launch").b(374, 164, 330, 72, "2 critical, 5 major", "r", 18, sub="both are over the limit: no launch")
add(13, "<p>Fifteen answers were wrong. A percentage treats them as equal. They are not:</p>", "dots", f, "One hundred answers", "Seven dots decide, not the 85", "Count errors by severity before you look at the percentage.")

# 14 trace
f = Fig(238, "Trace of a result. Sources with revisions, method with version, assumptions, result, check and signature. The chain works without the AI assistant.")
for i, (s, u, k) in enumerate([("Sources", "DS-P-101 Rev 3|DB-001 Rev 4", "h"), ("Method", "PUMP-PWR|version 2.1", "s"), ("Assumptions", "Water|15% margin", "s"), ("Result", "18.8 kW shaft|22 kW motor", "g"), ("People", "Prepared, checked|and decided by", "n")]):
    x = 6 + i * 144
    f.b(x, 90, 132, 82, s, k, 14, sub=u)
    if i < 4: f.raw(f'<path d="M{x + 132} 131h12" stroke="{INK}" stroke-width="2.4"/>')
f.b(196, 8, 328, 46, "AI assistant: found, filled in, drafted", "k", 13, dash="6 4")
for x in (72, 216, 360, 504): f.a([(x, 54), (x, 90)] if x != 72 else [(196, 31), (x, 31), (x, 90)], GREY, "5 4")
f.t(360, 204, "Cover the dashed box with your hand. Does the chain still hold?", 14, NAVY, "middle", True).t(360, 226, "If yes, the record is good.", 13, MUTE, "middle")
add(14, "delete the assistant in your mind. Can the result still be checked?</strong></p>", "trace", f, "A record that lasts", "The chain must hold without the assistant", "In five years the model will be gone. The sources and the method will not.")

# 15 checks
f = Fig(258, "Layers of checking. AI draft, hand estimate by the engineer who opens the sources, documented check by a second person, and for high-risk work an independent review by a separate professional.")
L = [("AI draft", "not a check", "k", 150), ("Engineer", "opens the sources, makes a hand estimate, understands it", "s", 410), ("Checker", "second person, second method, documented", "s", 540), ("Independent reviewer", "separate professional, when the work is rated high risk", "h", 690)]
for i, (s, u, k, w) in enumerate(L):
    y = 8 + i * 54
    f.rect(14, y, w, 46, *KIND[k], rx=8)
    f.t(28, y + 20, s, 14, INK, b=True).t(28, y + 37, u, 12.5, MUTE)
f.t(190, 36, "Two models that agree: still only a draft.", 13, RED, b=True)
f.t(14, 248, "The signature stays with a person at every level.", 13, NAVY, b=True)
add(15, "<h3>What a check is, and what it is not</h3>", "layers", f, "Who looks at it", "Each layer adds an independent look", "Independent review follows from your risk assessment and your regulator's rules.")

# 16 zones
f = Fig(276, "Three zones of access. Read: controlled documents, lists, code, test results. Prepare: drafts, change requests, a separate branch. Never write: issued drawings, orders, live control systems, safety functions, main code. A change process with people stands between prepare and the last zone.")
for x, w, s, L, k, c in ((6, 206, "May read", ["Controlled documents", "Lists and databases", "Code and test results"], "g", GREEN), (232, 196, "May prepare", ["Drafts", "Change requests", "A separate code branch"], "h", AMBER), (508, 206, "May never change", ["Issued drawings", "Purchase orders", "Live control systems", "Safety functions", "Main code version"], "r", RED)):
    f.b(x, 34, w, 190, "", k)
    f.t(x + w / 2, 60, s, 15.5, INK, "middle", True)
    for i, q in enumerate(L): f.t(x + 16, 92 + i * 25, "• " + q, 13)
f.rect(452, 14, 32, 230, NAVY, rx=4)
f.raw(f'<text transform="translate(473 129) rotate(-90)" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">People and process</text>')
f.t(360, 266, "The wall is a right in the system, not a sentence in the prompt.", 13.5, NAVY, "middle", True)
add(16, "This must be a technical limit in the systems. A sentence in the prompt is not a barrier.</p>", "zones", f, "Access", "Read, prepare, never change", "Everything in the right column passes through your change process.")

# 17 walls
f = Fig(256, "Two client indexes separated by a wall. An engineer chooses the project first. A shared library holds only released, cleaned examples. The library can be read from both projects; nothing flows back into it. Vendor files are in no index until a person approves.")
f.person(38, 104).t(38, 152, "Engineer", 12.5, INK, "middle").b(84, 88, 128, 56, "Choose the|project first", "n", 13, bold=True).a([(56, 116), (84, 116)])
f.b(296, 10, 170, 58, "Client A", "s", 15, sub="own index, own rights").b(296, 164, 170, 58, "Client B", "s", 15, sub="own index, own rights")
f.a([(212, 104), (254, 104), (254, 39), (296, 39)]).a([(212, 128), (254, 128), (254, 193), (296, 193)], GREY, "5 4")
f.rect(286, 108, 190, 14, NAVY, rx=3)
f.t(381, 142, "nothing passes", 12.5, NAVY, "middle", True)
f.b(540, 84, 172, 58, "Shared library", "g", 14, sub="released, cleaned|examples").b(540, 178, 172, 58, "Vendor files", "h", 14, sub="in no index until|a person approves")
f.a([(540, 104), (503, 104), (503, 39), (466, 39)]).a([(540, 122), (503, 122), (503, 193), (466, 193)], GREY, "5 4")
f.t(270, 248, "Solid arrows: the project chosen today. The other index is not even searched.", 12.5, MUTE, "middle")
add(17, "A design detail of client A must never appear in an answer for client B.</p>", "walls", f, "One project, one wall", "Separate before the search", "The library is read only. Nothing flows from a client index into it by itself.")

# 18 verbs
f = Fig(230, "Two groups of verbs. The agent collects, compares, traces and shows gaps. People choose, approve, accept and release. Between them stands the evidence.")
f.b(10, 10, 262, 170, "", "s").b(448, 10, 262, 170, "", "h")
f.t(141, 38, "The agent", 16, BLUE, "middle", True).t(579, 38, "People", 16, "#a86f12", "middle", True)
for i, (a, b) in enumerate([("collects soil data", "choose the design value"), ("compares load lists", "approve the setting"), ("traces requirements", "accept the deviation"), ("shows what is missing", "release the drawing")]):
    f.t(36, 72 + i * 28, "• " + a, 14).t(474, 72 + i * 28, "• " + b, 14)
f.b(300, 62, 120, 64, "Evidence", "g", 14, sub="with sources").a([(272, 94), (300, 94)]).a([(420, 94), (448, 94)])
f.t(360, 212, "If your idea has a verb from the right, look for the part of it that belongs on the left.", 13, NAVY, "middle", True)
add(18, "<h3>The common pattern</h3>", "verbs", f, "Eight disciplines, one pattern", "Look at the verb", "The same line runs through civil, electrical and software work.")

# 19 parallel run
f = Fig(236, "Parallel run. The same package goes through the normal check and through the assistant. Both results are compared every week. Only the normal check is signed; a real error found by the assistant goes to the responsible engineer at once.")
f.b(8, 78, 124, 64, "Package", "n", 15, bold=True)
f.b(206, 14, 184, 62, "Normal check", "g", 14.5, sub="as always").b(206, 146, 184, 62, "Assistant", "s", 14.5, sub="in parallel")
f.a([(132, 110), (168, 110), (168, 45), (206, 45)]).a([(132, 110), (168, 110), (168, 177), (206, 177)])
f.b(530, 14, 182, 62, "Used in the project", "g", 14.5, sub="signed by engineers").a([(390, 45), (530, 45)], GREEN, sw=2.6)
f.b(530, 146, 182, 62, "Weekly comparison", "h", 14.5, sub="who found what?")
f.a([(390, 177), (530, 177)]).a([(452, 45), (452, 164), (530, 164)], INK, "5 4")
f.t(8, 230, "The assistant replaces no check. A real error that it finds goes to the engineer at once.", 13, RED, b=True)
add(19, "No engineer signs anything because of the pilot.</p>", "parallel", f, "Days 61 to 90", "Two checks, one of them counts", "The parallel run costs extra hours. It is the price of real evidence.")

# case: conveyor
f = Fig(262, "Schematic of conveyor CV-7. Belt 40 metres between pulley centres, load raised from 35 to 50 kilograms per metre, 0.5 metres per second. Inverter VD-3 feeds the motor through cable W-31; gearbox GB-22 drives the pulley. A guard covers the motor, the gearbox and the drive line.")
f.raw(f'<path d="M82 34V84M598 34V84" stroke="{GREY}" stroke-width="1.3"/>').a([(82, 40), (598, 40)], GREY, both=True).t(340, 31, "40 m between pulley centres", 13, INK, "middle", True)
f.raw(f'<rect x="60" y="86" width="560" height="42" rx="21" fill="#fff" stroke="{NAVY}" stroke-width="3"/><circle cx="82" cy="107" r="15" fill="{LIGHT}" stroke="{NAVY}" stroke-width="2"/><circle cx="598" cy="107" r="15" fill="{LIGHT}" stroke="{NAVY}" stroke-width="2"/>')
for i in range(6): f.rect(116 + i * 78, 56, 48, 28, "#fff7e6", AMBER, 3)
f.a([(270, 116), (410, 116)], BLUE, sw=2.4).t(340, 107, "0.5 m/s", 13, BLUE, "middle", True)
f.t(60, 150, "Load: 35 → 50 kg/m", 13.5, "#a86f12", b=True)
f.raw(f'<path d="M598 122V188" stroke="{NAVY}" stroke-width="5"/><path d="M386 170H574V134H636V232H386Z" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 5"/>')
f.b(556, 184, 72, 38, "GB-22", "s", 13, bold=True).b(462, 184, 72, 38, "Motor", "h", 13, bold=True).raw(f'<path d="M534 203H556" stroke="{NAVY}" stroke-width="5"/>')
f.b(290, 184, 72, 38, "VD-3", "s", 13, bold=True).a([(362, 203), (462, 203)]).t(412, 197, "W-31", 12.5, INK, "middle", True)
f.t(511, 250, "guard D-340", 12.5, GREEN, "middle", True).t(326, 240, "inverter", 12.5, MUTE, "middle")
f.t(60, 202, "Which parts of this|drive depend on|the load?", 13.5, NAVY, b=True)
CASE_FIG = figure("e-case", f, "Conveyor CV-7", "The machine in this case", "Simplified and not to scale. The bracket BR-9 behind the motor is not shown.")
