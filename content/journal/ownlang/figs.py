"""Figures for Paper 2 (Vol. 106, Issue 29). Hand-built SVG in the journal palette.

Connector rules (author's house style):
  * flow arrows leave a box's right face and enter the next box's left face,
    drawn as right-angle lines, never diagonals;
  * the line stops at the midpoint of the arrowhead's flat base (dashed or solid),
    and the head's tip touches the target face.
"""
from html import escape

INK, BLUE, GREY, LIGHT, EDGE, PALE = "#0b2a5a", "#0b6fa4", "#4a5568", "#eef3f9", "#9ab0c8", "#dce4ee"
AMBER, AMBER_FILL = "#b26a00", "#fff4e0"
FONT = "Inter, 'DejaVu Sans', Arial, sans-serif"
HEAD_L, HEAD_W = 9, 7


class SVG:
    def __init__(self, w, h, title, fid):
        self.w, self.h, self.items, self.fid, self.title = w, h, [], fid, title

    def add(self, s):
        self.items.append(s)

    def rect(self, x, y, w, h, fill="#fff", stroke=INK, sw=1.2, rx=6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, lines, size=11.5, color=INK, weight=400, anchor="middle"):
        if isinstance(lines, str):
            lines = [lines]
        lh = size * 1.25
        y0 = y - (len(lines) - 1) * lh / 2
        for i, ln in enumerate(lines):
            self.add(f'<text x="{x}" y="{y0 + i * lh:.1f}" font-family="{FONT}" font-size="{size}" '
                     f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" dominant-baseline="central">{escape(ln)}</text>')

    def box(self, x, y, w, h, lines, kind="human", size=11.5):
        styles = {"human": ("#fff", INK, INK, 500), "agent": (BLUE, BLUE, "#fff", 600),
                  "system": (PALE, EDGE, INK, 500), "flag": (AMBER_FILL, AMBER, INK, 500),
                  "end": (LIGHT, INK, INK, 600)}
        fill, stroke, tc, wt = styles[kind]
        self.rect(x, y, w, h, fill, stroke)
        self.text(x + w / 2, y + h / 2, lines, size, tc, wt)
        return (x, y, w, h)

    def diamond(self, cx, cy, w, h, lines, size=11):
        pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
        self.add(f'<polygon points="{pts}" fill="{AMBER_FILL}" stroke="{AMBER}" stroke-width="1.2"/>')
        self.text(cx, cy, lines, size, INK, 600)
        return (cx - w / 2, cy - h / 2, w, h)

    def path(self, pts, color=INK, dash=False, sw=1.4):
        """Polyline through pts; arrowhead at the last point (tip). The drawn line
        stops at the midpoint of the head's flat base."""
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / n, dy / n
        bx, by = x2 - ux * HEAD_L, y2 - uy * HEAD_L
        line = pts[:-1] + [(bx, by)]
        d = " ".join(f"{'M' if i == 0 else 'L'}{px:.1f},{py:.1f}" for i, (px, py) in enumerate(line))
        da = ' stroke-dasharray="5 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{da}/>')
        px, py = -uy, ux
        head = [(x2, y2), (bx + px * HEAD_W / 2, by + py * HEAD_W / 2), (bx - px * HEAD_W / 2, by - py * HEAD_W / 2)]
        self.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in head) + f'" fill="{color}"/>')

    def link(self, a, b, color=INK, dash=False, via_x=None, label=None, label_dy=-8):
        """Right face of a -> left face of b, right-angle route."""
        ax, ay = a[0] + a[2], a[1] + a[3] / 2
        bx, by = b[0], b[1] + b[3] / 2
        if abs(ay - by) < 0.5:
            pts = [(ax, ay), (bx, by)]
        else:
            mx = via_x if via_x is not None else (ax + bx) / 2
            pts = [(ax, ay), (mx, ay), (mx, by), (bx, by)]
        self.path(pts, color, dash)
        if label:
            lx = (ax + (via_x if via_x is not None else (ax + bx) / 2)) / 2 if abs(ay - by) >= 0.5 else (ax + bx) / 2
            self.text(lx, ay + label_dy, label, 10, GREY, 500)

    def vlink(self, a, b, color=INK, dash=False, frm="bottom"):
        """Bottom (or top) face centre of a to top (or bottom) face centre of b, straight vertical
        when aligned, else a vertical-horizontal-vertical route."""
        ax = a[0] + a[2] / 2
        bx = b[0] + b[2] / 2
        if frm == "bottom":
            ay, by = a[1] + a[3], b[1]
        else:
            ay, by = a[1], b[1] + b[3]
        if abs(ax - bx) < 0.5:
            pts = [(ax, ay), (bx, by)]
        else:
            my = (ay + by) / 2
            pts = [(ax, ay), (ax, my), (bx, my), (bx, by)]
        self.path(pts, color, dash)

    def render(self):
        t = escape(self.title)
        return (f'<svg role="img" aria-labelledby="{self.fid}-t" viewBox="0 0 {self.w} {self.h}" '
                f'xmlns="http://www.w3.org/2000/svg" version="1.1"><title id="{self.fid}-t">{t}</title>'
                f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>' + "".join(self.items) + "</svg>")


def lanes(s, names, x0, y0, w, lh, label_w=96):
    for i, n in enumerate(names):
        y = y0 + i * lh
        s.add(f'<rect x="{x0}" y="{y}" width="{w}" height="{lh}" fill="{"#f7f9fc" if i % 2 == 0 else "#ffffff"}" stroke="{EDGE}" stroke-width="0.8"/>')
        s.add(f'<rect x="{x0}" y="{y}" width="{label_w}" height="{lh}" fill="{PALE}" stroke="{EDGE}" stroke-width="0.8"/>')
        s.text(x0 + label_w / 2, y + lh / 2, n.split("|"), 11.5, INK, 600)


# ======================================================== Figure 1: before
def fig_before():
    W, H = 1000, 430
    s = SVG(W, H, "Swim lane diagram of the quote process before the agent. The customer emails a request "
            "with a drawing. The estimator reads it, looks up material, past jobs and rates in the ERP and "
            "spreadsheets, prices it in a spreadsheet and checks whether it needs the shop manager. Large or "
            "unusual quotes go to the shop manager for approval. The estimator then writes and sends the quote. "
            "About 25 minutes of estimator time per request, plus waiting time in the estimator's queue.", "fig-1")
    x0, y0, lh = 10, 10, 100
    lanes(s, ["Customer", "Estimator", "ERP and|files", "Shop|manager"], x0, y0, W - 20, lh)
    bw, bh = 120, 56
    cy = lambda lane: y0 + lane * lh + (lh - bh) / 2
    a = s.box(116, cy(0), bw, bh, ["Email request", "with drawing"])
    b = s.box(268, cy(1), bw, bh, ["Read request", "and drawing"])
    c = s.box(416, cy(1), bw, bh, ["Look up customer,", "material, past jobs"], size=11)
    sysb = s.box(416, cy(2), bw, bh, ["ERP, price", "spreadsheets"], "system")
    d = s.box(564, cy(1), bw, bh, ["Price in", "spreadsheet"])
    e = s.diamond(760, y0 + lh + lh / 2, 120, 72, ["Large or", "unusual?"])
    f = s.box(700, cy(3), bw, bh, ["Review and", "approve"])
    g = s.box(856, cy(1), bw, bh, ["Write and", "send quote"])
    h = s.box(856, cy(0), bw, bh, ["Receive quote"])
    s.link(a, b)
    s.link(b, c)
    s.vlink(c, sysb, INK, dash=True)
    s.link(c, d)
    s.link(d, e)
    ex, ey = e[0] + e[2] / 2, e[1] + e[3]
    s.path([(ex, ey), (ex, f[1])], INK)
    s.text(ex + 8, ey + 16, "yes", 10, GREY, 600, "start")
    s.link(e, g)
    s.text(e[0] + e[2] + 6, ey - e[3] / 2 - 9, "no", 10, GREY, 600, "start")
    fx, fy = f[0] + f[2], f[1] + f[3] / 2
    s.path([(fx, fy), (g[0] + bw / 2, fy), (g[0] + bw / 2, g[1] + g[3])], INK)
    s.vlink(g, h, frm="top")
    s.text(186, cy(1) + bh / 2, ["≈ 25 min per", "request (illustrative)"], 10.5, GREY, 500)
    return s


# ======================================================== Figure 4: after
def fig_after():
    W, H = 1000, 430
    s = SVG(W, H, "Swim lane diagram of the quote process with the agent. The customer emails a request. The "
            "agent reads it and extracts a part spec, checks the customer and material through the tools, and "
            "applies the shop's rules through a tool that returns draft, clarify or escalate. For a draft, the "
            "pricing engine computes the price and the agent saves a draft quote; otherwise it saves questions "
            "or routes the request with reasons. Every outcome lands in the estimator's review queue. The "
            "estimator reviews, edits, approves and sends the quote. The agent has no tool that can send.", "fig-4")
    x0, y0, lh = 10, 10, 100
    lanes(s, ["Customer", "Agent", "Tools and|systems (MCP)", "Estimator"], x0, y0, W - 20, lh)
    bw, bh = 122, 56
    cy = lambda lane: y0 + lane * lh + (lh - bh) / 2
    a = s.box(118, cy(0), bw, bh, ["Email request", "with drawing"])
    b = s.box(262, cy(1), bw, bh, ["Read and", "extract spec"], "agent")
    c = s.box(406, cy(1), bw, bh, ["Check customer", "and material"], "agent")
    t1 = s.box(406, cy(2), bw, bh, ["ERP look-ups", "(read only)"], "system")
    d = s.box(550, cy(1), bw, bh, ["Apply shop", "rules"], "agent")
    t2 = s.box(550, cy(2), bw, bh, ["Rules and", "pricing engine"], "system")
    e = s.box(694, cy(1), bw, bh, ["Save draft, questions", "or escalation"], "agent", 10.5)
    f = s.box(694, cy(3), bw, bh, ["Review queue"], "system")
    g = s.box(838, cy(3), 136, bh, ["Review, edit,", "approve and send"], "human")
    h = s.box(838, cy(0), 136, bh, ["Receive quote", "or questions"], "human")
    s.link(a, b)
    s.link(b, c)
    s.vlink(c, t1, INK, dash=True)
    s.link(c, d)
    s.vlink(d, t2, INK, dash=True)
    s.link(d, e)
    s.vlink(e, f)
    s.link(f, g)
    s.vlink(g, h, frm="top")
    s.text(118 + bw / 2, cy(3) + bh / 2, ["Estimator time ≈ 8 min", "per routine draft (illustrative)"], 11, GREY, 500)
    s.text(118 + bw / 2, cy(2) + bh / 2, ["No tool can send,", "approve or discount"], 11, AMBER, 600)
    return s


# ======================================================== Figure 2: architecture
def fig_arch():
    W, H = 1000, 470
    s = SVG(W, H, "Architecture of the reference build. Requests arrive in an inbox. An agent runner, the "
            "harness, runs the loop with a turn limit, logging and a fallback that routes unfinished requests "
            "to the estimator. It sends messages to a tool-using language model and executes the model's tool "
            "calls on an MCP server. The server has six read tools and three write tools; the write tools only "
            "create drafts or queue items and recompute price and rules. Behind the server, a deterministic "
            "engine does pricing, rules and look-ups over the shop's data: customers, materials, rates and past "
            "quotes. Outputs go to three queues that the estimator works from. Logs feed an audit trail.", "fig-2")
    # columns
    inbox = s.box(20, 40, 130, 64, ["Inbox", "email + drawing"], "system")
    runner = s.box(210, 46, 190, 92, ["Agent runner (harness)", "loop · 14-turn limit", "log · fallback"], "human", 11.5)
    model = s.box(210, 230, 190, 72, ["Language model", "(any tool-using model)"], "agent")
    srv = s.box(470, 46, 200, 92, ["MCP server", "6 read tools (incl. inbox)", "3 write tools (drafts only)"], "human", 11.5)
    eng = s.box(470, 230, 200, 72, ["Deterministic engine", "pricing · rules · look-ups"], "system")
    data = s.box(470, 370, 200, 72, ["Shop data", "customers · materials", "rates · past quotes"], "system", 11)
    q1 = s.box(740, 26, 120, 46, ["Draft quotes"], "end")
    q2 = s.box(740, 88, 120, 46, ["Questions"], "end")
    q3 = s.box(740, 150, 120, 46, ["Escalations"], "end")
    est = s.box(890, 72, 96, 78, ["Estimator", "reviews and", "sends"], "human", 11)
    logs = s.box(20, 230, 150, 72, ["Run logs", "every turn and", "tool call"], "system", 11)
    s.path([(inbox[0] + inbox[2], 72), (runner[0], 72)])
    s.text(180, 62, "request IDs", 10, GREY, 500)
    # runner <-> model (two vertical lines)
    rx = runner[0] + runner[2] / 2
    s.path([(rx - 30, runner[1] + runner[3]), (rx - 30, model[1])])
    s.path([(rx + 30, model[1]), (rx + 30, runner[1] + runner[3])])
    s.text(rx - 36, 184, "messages", 10, GREY, 500, "end")
    s.text(rx + 36, 184, "tool calls", 10, GREY, 500, "start")
    # runner <-> server
    s.path([(runner[0] + runner[2], 80), (srv[0], 80)])
    s.path([(srv[0], 104), (runner[0] + runner[2], 104)])
    s.text(435, 70, "call", 10, GREY, 500)
    s.text(435, 116, "result", 10, GREY, 500)
    s.vlink(srv, eng)
    s.vlink(eng, data, dash=True)
    # server -> queues, right-angle via x=710
    for q in (q1, q2, q3):
        s.link(srv, q, via_x=708)
    for q in (q1, q2, q3):
        s.link(q, est, via_x=875)
    s.vlink(model, logs, dash=True) if False else None
    # runner -> logs (left side, vertical, dashed)
    s.path([(runner[0], 124), (95, 124), (95, logs[1])], INK, dash=True)
    s.text(101, 180, "logs", 10, GREY, 500, "start")
    # boundary note
    s.rect(700, 250, 286, 100, AMBER_FILL, AMBER, 1.2)
    s.text(843, 300, ["Boundary: no tool can send email, approve,", "discount or change a record. Write tools",
                      "take the customer from the sender, check", "the original request, re-run the rules", "and recompute the price."], 11, INK, 500)
    return s


# ======================================================== Figure 3: decision flow
def fig_flow():
    W, H = 1000, 380
    s = SVG(W, H, "Flow for one request. The agent reads the request, extracts the part spec, and checks the "
            "customer and material. The check_escalation tool applies the shop's rules and returns one of three "
            "routes. Draft: the pricing tool computes the price and the agent saves a draft quote; the write tool "
            "re-checks the customer, the original request and the rules, and refuses if they do not allow a draft, in which case the request goes to the estimator. Clarify: the agent saves the "
            "questions the rules returned. Escalate: the agent routes the request to the estimator with the "
            "reasons. All three outcomes go to the estimator. If the agent does not finish within 14 turns, or the "
            "model call fails, the harness routes the request to the estimator.", "fig-3")
    bw, bh, y = 118, 58, 150
    a = s.box(16, y, bw, bh, ["read_rfq"], "agent")
    b = s.box(160, y, bw, bh, ["Extract", "part spec"], "agent")
    c = s.box(304, y, bw, bh, ["get_customer", "get_material"], "agent", 11)
    d = s.box(448, y, bw, bh, ["check_", "escalation"], "agent", 11)
    dm = s.diamond(630, y + bh / 2, 110, 76, ["Route?"])
    p = s.box(730, 40, 110, bh, ["price_part,", "similar quotes"], "agent", 11)
    q = s.box(866, 40, 118, bh, ["create_draft_", "quote"], "agent", 11)
    r = s.box(780, y, 160, bh, ["request_", "clarification"], "agent", 11)
    t = s.box(780, 260, 160, bh, ["route_to_", "estimator"], "agent", 11)
    for u, v in ((a, b), (b, c), (c, d), (d, dm)):
        s.link(u, v)
    ex, ey = dm[0] + dm[2], dm[1] + dm[3] / 2
    s.path([(ex, ey), (r[0], ey)])
    s.text(ex + 6, ey - 9, "clarify", 10, GREY, 600, "start")
    tx = dm[0] + dm[2] / 2
    s.path([(tx, dm[1]), (tx, p[1] + bh / 2), (p[0], p[1] + bh / 2)])
    s.text(tx + 6, dm[1] - 30, "draft", 10, GREY, 600, "start")
    s.path([(tx, dm[1] + dm[3]), (tx, t[1] + bh / 2), (t[0], t[1] + bh / 2)])
    s.text(tx + 6, dm[1] + dm[3] + 30, "escalate", 10, GREY, 600, "start")
    s.link(p, q)
    qx, qy = q[0] + q[2], q[1] + q[3] / 2
    s.path([(qx, qy), (993, qy), (993, t[1] + bh / 2), (t[0] + t[2], t[1] + bh / 2)], AMBER)
    s.text(988, 230, "refused", 10, AMBER, 600, "end")
    s.text(900, 40 + bh + 28, ["Re-checks customer,", "request and rules;", "refuses if not a draft"], 10, AMBER, 600)
    s.box(16, 290, 406, 60, ["Harness fallback: no outcome within 14 turns,", "or the model call fails → route_to_estimator"], "flag", 11)
    s.text(860, 350, "Every outcome goes to the estimator", 11, INK, 600)
    return s


if __name__ == "__main__":
    import pathlib
    out = pathlib.Path("figs"); out.mkdir(exist_ok=True)
    for name, fn in (("fig1_before", fig_before), ("fig2_arch", fig_arch), ("fig3_flow", fig_flow), ("fig4_after", fig_after)):
        (out / f"{name}.svg").write_text(fn().render())
    print("ok")
