"""Figure 2 for Vol. 106, Issue 32: evidence scorecard, one row per claim audited in Section 3.

Each row: the claim, a three-step grade bar (limited / moderate / strong) with the grade filled, and the main caveat.
A claim graded differently for direction and size shows both (hollow marker = size).
"""
import os

SLUG = "mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", SLUG)
F = "Inter, 'DejaVu Sans', Arial, sans-serif"
INK, MUTED, LINE = "#1f2a3a", "#5a6b82", "#dde6f0"
COL = {1: "#c0392b", 2: "#d68910", 3: "#1e7a4c"}           # limited, moderate, strong
NAME = {1: "Limited", 2: "Moderate", 3: "Strong"}

rows = [  # (section, claim, grade, size_grade or None, caveat)
    ("3.1", "Standard checks miss under-informing", 2, None, "one model, one task; 21 vs. 28 observations"),
    ("3.2", "Models demand what they do not give", 2, None, "descriptive; the evaluators are also players"),
    ("3.3", "Preference tracks missing rules, not tone", 3, 2, "direction clear; size driven by one evaluator"),
    ("3.4", "Disclosure is contagious", 2, None, "opener effect experimental; mechanism untested"),
    ("3.5", "Under-informing breaks handoffs", 3, None, "chat-only handoff; partly true by construction"),
    ("3.6", "Concise models form a cost–reliability frontier", 2, None, "cost gap real; strict dominance not shown"),
    ("3.7", "Caution deadlocks; peer review rewards hedging", 1, None, "3 deadlocks, 4 choices; hesitation costs widely"),
]

W, RH, TOP = 1000, 52, 70
H = TOP + RH * len(rows) + 54
X_CLAIM, X_BAR, BW, X_CAV = 24, 420, 66, 640
s = [f'<svg version="1.1" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', f'<rect width="{W}" height="{H}" fill="#fff"/>']
t = lambda x, y, txt, size=12.5, w=400, fill=INK, anchor="start": s.append(
    f'<text x="{x}" y="{y}" font-family="{F}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{txt}</text>')

t(X_CLAIM, 30, "Claim (section)", 12, 700, MUTED)
t(X_BAR + 1.5 * BW, 30, "Strength of evidence", 12, 700, MUTED, "middle")
t(X_CAV, 30, "Main caveat", 12, 700, MUTED)
for k in (1, 2, 3):
    t(X_BAR + (k - 0.5) * BW, 52, NAME[k], 11, 500, COL[k], "middle")
s.append(f'<line x1="{X_CLAIM}" y1="{TOP - 8}" x2="{W - 24}" y2="{TOP - 8}" stroke="{LINE}" stroke-width="1.2"/>')

for i, (sec, claim, g, gs, cav) in enumerate(rows):
    y = TOP + i * RH
    if i % 2 == 0:
        s.append(f'<rect x="{X_CLAIM - 10}" y="{y - 6}" width="{W - 28}" height="{RH}" fill="#f6f9fc"/>')
    cy = y + RH / 2 - 6
    t(X_CLAIM, cy + 4, f'<tspan fill="{MUTED}">{sec}</tspan>  {claim}', 13, 500)
    for k in (1, 2, 3):
        x = X_BAR + (k - 1) * BW
        fill = COL[g] if k <= g else "#fff"
        s.append(f'<rect x="{x + 3}" y="{cy - 9}" width="{BW - 6}" height="18" rx="4" fill="{fill}" stroke="{COL[g] if k <= g else LINE}" stroke-width="1.2"/>')
    if gs:   # size graded lower than direction: hollow marker at the size grade
        x = X_BAR + (gs - 0.5) * BW
        s.append(f'<circle cx="{x}" cy="{cy}" r="5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    t(X_CAV, cy + 4, cav, 12, 400, INK)

yb = TOP + RH * len(rows) + 22
s.append(f'<circle cx="{X_BAR + 8}" cy="{yb - 4}" r="5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
t(X_BAR + 20, yb, "size of the effect, where it is graded lower than its direction", 11, 400, MUTED)
s.append("</svg>")
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "fig2.svg"), "w", encoding="utf-8").write("".join(s))
print("wrote fig2.svg")
