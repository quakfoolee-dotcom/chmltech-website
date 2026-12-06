"""Figure 1 for Vol. 106, Issue 30: the paper's argument chain and where each critique applies.

Right-angle layout only: the chain runs straight down (box bottom centre to next box top centre);
each critique connects straight across to the step it concerns, a dashed line ending at the
midpoint of a solid arrowhead's flat top.
"""
import os

SLUG = "can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", SLUG)
F = "Inter, 'DejaVu Sans', Arial, sans-serif"
NAVY, BLUE, RED, PINK, GREY = "#0b2a5a", "#0b6fa4", "#a93226", "#fbeeec", "#dce4ee"

steps = [
    ("Definition 1: relative creativity", "indistinguishable from a hypothetical creator, as judged by L"),
    ("Theorem 1: statistical creativity", "low error on n sampled creators ⇒ δ-creative (Hoeffding)"),
    ("Assumption 1: evaluator threshold", "L cannot tell q from p when KL(p ‖ q) < τ"),
    ("Theorem 2, Corollaries 1–2", "entropy-weighted log-likelihood E₁ or E₃ < δ ⇒ δ-creative"),
    ("Corollary 3: training", "generalization term Q(t) left as a placeholder"),
    ("Headline claim", "AI can be as creative as humans if it fits the conditional data"),
]
crit = [
    ("C1  Indistinguishable is not novel", "no novelty term; the tests cannot detect copying (§4.1, §4.6)"),
    ("C2  A held-out test bound", "valid only on unseen creators; e.g. 600 rated at δ = 0.10 (§4.2)"),
    ("C3  Carries the argument", "τ is motivated by intuition, never measured (§4.3)"),
    ("C4  Cannot certify a perfect model", "floor H/(τ + H); the weighting needs the entropy (§4.4–4.5)"),
    ("C5  No bound for the creativity loss", "simplest instance needs ~10¹³ samples at 70B (§4.7)"),
    ("C6  Conditional and untested", "no experiment, dataset or evaluator in the paper (§5)"),
]

W, H = 1000, 640
X1, W1, X2, W2, BH, Y0, GAP = 30, 420, 560, 410, 66, 30, 34
s = [f'<svg version="1.1" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<text x="{X1 + W1 / 2}" y="16" text-anchor="middle" font-family="{F}" font-size="12" font-weight="700" fill="{NAVY}">The paper\'s argument</text>',
     f'<text x="{X2 + W2 / 2}" y="16" text-anchor="middle" font-family="{F}" font-size="12" font-weight="700" fill="{RED}">This review\'s critique</text>']


def box(x, y, w, title, sub, fill, stroke, tcol):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
    s.append(f'<text x="{x + w / 2}" y="{y + 25}" text-anchor="middle" font-family="{F}" font-size="13" font-weight="700" fill="{tcol}">{title}</text>')
    s.append(f'<text x="{x + w / 2}" y="{y + 45}" text-anchor="middle" font-family="{F}" font-size="11.5" fill="{tcol}">{sub}</text>')


for i, ((t, sub), (ct, cs)) in enumerate(zip(steps, crit)):
    y = Y0 + i * (BH + GAP)
    last = i == len(steps) - 1
    box(X1, y, W1, t, sub, BLUE if last else GREY, BLUE if last else "#9ab0c8", "#fff" if last else NAVY)
    box(X2, y, W2, ct, cs, PINK, RED, RED)
    cy = y + BH / 2
    # critique -> step: dashed run, then a solid arrowhead whose flat top (x = X1+W1+12) meets the dash at its midpoint
    tip, top = X1 + W1, X1 + W1 + 12
    s.append(f'<line x1="{X2}" y1="{cy}" x2="{top}" y2="{cy}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    s.append(f'<polygon points="{tip},{cy} {top},{cy - 6} {top},{cy + 6}" fill="{RED}"/>')
    if not last:   # chain arrow: bottom centre to next top centre, straight down
        cx, y1, y2 = X1 + W1 / 2, y + BH, y + BH + GAP
        s.append(f'<line x1="{cx}" y1="{y1}" x2="{cx}" y2="{y2 - 11}" stroke="{NAVY}" stroke-width="1.6"/>')
        s.append(f'<polygon points="{cx},{y2} {cx - 6},{y2 - 11} {cx + 6},{y2 - 11}" fill="{NAVY}"/>')
s.append("</svg>")
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "fig1.svg"), "w", encoding="utf-8").write("".join(s))
print("wrote", os.path.join(OUT, "fig1.svg"))
