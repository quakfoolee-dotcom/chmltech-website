"""Figures for "Do AI Systems Speak Their Own Language?" (Vol. 106, Issue 36).
Journal palette and connector rules from quoteagent/figs.py (right-angle arrows; line stops at the head's base).
Usage: python3 -I figs_ownlang.py <out_dir>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figs import SVG, INK, BLUE, GREY, LIGHT, EDGE, PALE, AMBER, AMBER_FILL, FONT

RED = "#a32020"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "figs"
OUT.mkdir(parents=True, exist_ok=True)


def save(s, name):
    svg = s.render()
    import re
    svg = re.sub(r'<title id="[^"]*">.*?</title>', "", svg, count=1)
    svg = re.sub(r' role="img" aria-labelledby="[^"]*"', "", svg, count=1)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


def two_way(s, x1, x2, y, color, dash=False):
    """Double-headed horizontal arrow: two half-lines from the midpoint, each ending in a head."""
    m = (x1 + x2) / 2
    s.path([(m, y), (x1, y)], color, dash)
    s.path([(m, y), (x2, y)], color, dash)


# ------------------------------------------------ Figure 1: inside one model
def fig_model():
    s = SVG(1000, 410, "", "fig-1")
    p = s.box(30, 148, 190, 72, ["Prompt", "from a user or an agent"], "human", 13.5)
    t = s.box(300, 124, 250, 120, ["Transformer layers", "hidden states (vectors)"], "agent", 15)
    a = s.box(790, 148, 180, 72, ["Final answer", "readable output"], "human", 13.5)
    s.link(p, t)
    s.link(t, a)
    c = s.box(280, 300, 290, 72, ["Chain of thought", "reasoning written as text"], "end", 13.5)
    m = s.box(740, 300, 230, 72, ["Chain-of-thought", "monitor: reads text only"], "system", 13.5)
    s.link(c, m)
    s.path([(480, 244), (480, 300)], INK)
    s.path([(370, 300), (370, 244)], INK)
    s.text(490, 272, "write", 12.5, GREY, 600, "start")
    s.text(360, 272, "read back", 12.5, GREY, 600, "end")
    s.path([(480, 124), (480, 86), (370, 86), (370, 124)], AMBER, dash=True)
    s.text(425, 64, "Latent loop: hidden state fed straight back, with no words (Coconut)", 13, AMBER, 600)
    s.text(855, 394, "cannot see the latent loop", 12.5, GREY, 500)
    save(s, "fig1")


# ------------------------------------------------ Figure 2: the five types on two axes
def fig_taxonomy():
    s = SVG(1000, 525, "", "fig-2")
    x0, y0, x1, y1 = 150, 30, 970, 450
    s.rect(x0, y0, x1 - x0, y1 - y0, "#f7f9fc", EDGE, 0.8, 0)
    s.path([(x0, y1), (x1 + 18, y1)], INK)
    s.path([(x0, y1), (x0, y0 - 14)], INK)
    s.text((x0 + x1) / 2, y1 + 32, "Origin of the code: designed by people  \u2192  produced by training", 14, INK, 600)
    s.add(f'<text x="38" y="{(y0 + y1) / 2}" font-family="{FONT}" font-size="14" font-weight="600" fill="{INK}" '
          f'text-anchor="middle" transform="rotate(-90 38 {(y0 + y1) / 2})">How much a person can read: none  \u2192  fully</text>')
    s.text(x0 + 6, y1 + 13, "people", 12.5, GREY, 500, "start")
    s.text(x1 - 6, y1 + 13, "training", 12.5, GREY, 500, "end")
    s.text(x0 - 10, y1 - 12, "none", 12.5, GREY, 500, "end")
    s.text(x0 - 10, y0 + 12, "fully", 12.5, GREY, 500, "end")
    s.box(175, 105, 250, 84, ["1  Engineered protocol", "JSON over MCP or A2A,", "Gibberlink sound"], "system", 13)
    s.box(450, 45, 260, 84, ["5  Stated wish for a", "private machine language", "Moltbook posts (in English)"], "human", 13)
    s.box(700, 175, 255, 84, ["2  Emergent shorthand", "Bob and Alice, R1-Zero,", "o3 vocabulary, bliss state"], "flag", 13)
    s.box(430, 315, 260, 84, ["4  Hidden signals in", "normal-looking output", "steganography, subliminal"], "flag", 13)
    s.box(700, 345, 255, 84, ["3  Shared internal", "representation", "interlingua, Coconut, Interlat"], "flag", 13)
    s.text(560, 418, "surface looks readable; content is not", 12, GREY, 500)
    s.rect(150, 496, 20, 15, AMBER_FILL, AMBER, 1.2, 3)
    s.text(180, 504, "Types with real oversight implications (Section 8)", 13, INK, 500, "start")
    save(s, "fig2")


# ------------------------------------------------ Figure 3: timeline of the episodes, by type
def fig_timeline():
    s = SVG(1000, 490, "", "fig-3")
    rows = [("1  Engineered protocol", 105), ("2  Emergent shorthand", 180), ("3  Shared representation", 255),
            ("4  Hidden signals", 330), ("5  Stated wish", 405)]
    XL, XR = 210, 985
    for name, y in rows:
        s.add(f'<line x1="{XL}" y1="{y}" x2="{XR}" y2="{y}" stroke="{PALE}" stroke-width="1"/>')
        s.text(14, y, name, 13, INK, 600, "start")
    xa = lambda d: 232 + (d - 2016.5) * 75
    xb = lambda d: 395 + (d - 2024.0) * 252
    ya = 445
    s.add(f'<line x1="{XL}" y1="{ya}" x2="345" y2="{ya}" stroke="{INK}" stroke-width="1.2"/>')
    s.add(f'<line x1="375" y1="{ya}" x2="{XR}" y2="{ya}" stroke="{INK}" stroke-width="1.2"/>')
    for bx in (350, 362):
        s.add(f'<line x1="{bx - 4}" y1="{ya + 7}" x2="{bx + 4}" y2="{ya - 7}" stroke="{INK}" stroke-width="1.2"/>')
    for lab, x in (("2017", xa(2017.0)), ("2024", xb(2024.0)), ("2025", xb(2025.0)), ("2026", xb(2026.0))):
        s.add(f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{ya + 6}" stroke="{INK}" stroke-width="1.2"/>')
        s.text(x, ya + 22, lab, 13, INK, 600)
    xp = xb(2025.54)
    s.add(f'<line x1="{xp}" y1="52" x2="{xp}" y2="{ya}" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    s.text(xp - 8, 36, "Jul 2025: chain-of-thought monitorability position paper", 12, BLUE, 600, "end")

    def ev(x, y, kind, lines, above=True, anchor="middle", dx=0):
        col = {"flag": AMBER, "plain": INK}[kind]
        s.add(f'<circle cx="{x:.1f}" cy="{y}" r="6.5" fill="{AMBER_FILL if kind == "flag" else "#fff"}" stroke="{col}" stroke-width="1.8"/>')
        ty = y - 26 if above else y + 26
        s.text(x + dx, ty, lines, 12, INK, 500, anchor)

    ev(xb(2025.12), 105, "plain", ["Gibberlink", "Feb 2025"])
    ev(xa(2017.45), 180, "flag", ["Bob and Alice", "Jun 2017"])
    ev(xb(2025.04), 180, "flag", ["R1-Zero", "Jan 2025"], above=True)
    ev(xb(2025.37), 180, "flag", ["Claude bliss", "May 2025"], above=False)
    ev(xb(2025.70), 180, "flag", ["o3 vocabulary", "Sep 2025"], above=True, anchor="start", dx=-8)
    ev(xa(2016.87), 255, "flag", ["Translation", "interlingua, 2016"], above=False)
    ev(xb(2024.84), 255, "flag", ["DroidSpeak", "Nov 2024"], above=True, anchor="end", dx=8)
    ev(xb(2024.94), 255, "flag", ["Coconut", "Dec 2024"], above=False, anchor="start", dx=-8)
    ev(xb(2025.84), 255, "flag", ["Interlat", "Nov 2025"], above=True)
    ev(xb(2024.12), 330, "flag", ["Secret collusion", "Feb 2024"], above=False, anchor="start", dx=-8)
    ev(xb(2025.54), 330, "flag", ["Subliminal learning", "Jul 2025 (Nature 2026)"], above=False, anchor="end", dx=-10)
    ev(xb(2026.05), 405, "plain", ["Moltbook", "Jan-Feb 2026"], above=True)
    save(s, "fig3")


# ------------------------------------------------ Figure 4: four channels between two agents
def fig_channels():
    s = SVG(1000, 540, "", "fig-4")
    s.box(20, 50, 180, 380, [], "human")
    s.box(800, 50, 180, 380, [], "human")
    s.text(110, 78, "Agent A", 16, INK, 700)
    s.text(110, 98, "your agent", 12.5, GREY, 500)
    s.text(890, 78, "Agent B", 16, INK, 700)
    s.text(890, 98, "a partner's agent", 12.5, GREY, 500)
    lanes = [
        (145, INK, False, "1. Natural language", "Plain English messages and reasoning text", "A person can read it", "text"),
        (230, BLUE, True, "2. Engineered protocol", "JSON over MCP or A2A; Gibberlink sound (ggwave)", "Readable with a decoder", "JSON / audio"),
        (315, RED, False, "3. Latent exchange", "Hidden-state vectors passed directly (Interlat, DroidSpeak)", "Unreadable without interpretability tools", "vectors"),
        (400, AMBER, True, "4. Hidden signal in normal output", "Steganography in ordinary text (prompted laboratory tests)", "Looks readable; a second message is hidden", "encoded text"),
    ]
    for y, col, dash, name, desc, tag, port in lanes:
        two_way(s, 200, 800, y, col, dash)
        s.text(500, y - 38, name, 14, INK, 700)
        s.text(500, y - 19, desc, 12.5, GREY, 500)
        s.text(500, y + 19, tag, 12.5, col, 600)
        s.text(190, y - 12, port, 12, INK, 500, "end")
        s.text(810, y - 12, port, 12, INK, 500, "start")
    s.box(300, 458, 400, 68, ["Human monitor and audit log", "reads lanes 1 and 2; blind to lanes 3 and 4"], "system", 13)
    s.path([(110, 430), (110, 492), (300, 492)], INK)
    s.path([(890, 430), (890, 492), (700, 492)], INK)
    s.text(120, 462, "logs", 12, GREY, 600, "start")
    s.text(880, 462, "logs", 12, GREY, 600, "end")
    save(s, "fig4")


# ------------------------------------------------ Figure 5: SME oversight architecture
def fig_gateway():
    s = SVG(1000, 470, "", "fig-5")
    s.rect(15, 30, 235, 300, LIGHT, EDGE, 1.0)
    s.text(132, 56, "Your agents", 14.5, INK, 700)
    ag = [s.box(32, 82 + i * 78, 200, 56, [n], "agent", 13.5) for i, n in enumerate(["Sales agent", "Quote agent", "Purchasing agent"])]
    s.rect(735, 30, 250, 300, LIGHT, EDGE, 1.0)
    s.text(860, 56, "External agents", 14.5, INK, 700)
    ex = [s.box(760, 100, 200, 56, ["Supplier's agent"], "human", 13.5), s.box(760, 190, 200, 56, ["Customer's agent"], "human", 13.5)]
    s.text(860, 300, "via MCP or A2A protocols", 12, GREY, 500)
    s.rect(325, 60, 335, 245, AMBER_FILL, AMBER, 1.6)
    s.text(492, 86, "Agent gateway", 16, INK, 700)
    for i, ln in enumerate(["Writes every message to a text log", "Allows approved protocols only",
                            "Flags payloads it cannot read", "Holds high-risk actions for a person",
                            "Keeps model and tool versions", "Caps and samples agent-to-agent loops"]):
        s.text(345, 118 + i * 30, "\u2022  " + ln, 13, INK, 500, "start")
    for b in ag:
        two_way(s, 232, 325, b[1] + b[3] / 2, INK)
    for b in ex:
        two_way(s, 660, 760, b[1] + b[3] / 2, INK)
    log = s.box(325, 385, 335, 68, ["Readable audit log", "every message, searchable"], "system", 13)
    rev = s.box(735, 385, 250, 68, ["Human reviewer", "approves held actions"], "human", 13)
    s.path([(492, 305), (492, 385)], INK)
    s.text(502, 345, "text log", 12, GREY, 600, "start")
    s.link(log, rev)
    s.path([(860, 385), (860, 362), (620, 362), (620, 305)], AMBER)
    s.text(740, 352, "approve or reject", 12, AMBER, 600)
    save(s, "fig5")


if __name__ == "__main__":
    fig_model(); fig_taxonomy(); fig_timeline(); fig_channels(); fig_gateway()
    print("written", sorted(p.name for p in OUT.glob("*.svg")))
