"""Figures for Vol. 106, Issue 49 (The Forward Deployed Engineer). Usage: python3 fde_figs.py
Data: content/journal/proc/models/fde/fde_postings_coded.csv (one row per distinct posting description)."""
import csv, os, sys, collections, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "quoteagent")]
from style import *
from figs import SVG, INK, GREY as G2, AMBER
SLUG = "the-forward-deployed-engineer-how-to-become-one-and-how-to-hire-one"
D = list(csv.DictReader(open(os.path.join(HERE, "..", "proc", "models", "fde", "fde_postings_coded.csv"), encoding="utf-8")))
yes = lambda r, k: r[k] == "1"


def put(s, fid):
    import re
    t = s.render(); t = re.sub(r'<title id="[^"]*">.*?</title>', "", t, count=1); t = re.sub(r' role="img" aria-labelledby="[^"]*"', "", t, count=1)
    d = os.path.join(OUT, SLUG); os.makedirs(d, exist_ok=True); open(os.path.join(d, fid + ".svg"), "w").write(t)


def fig1():
    s = SVG(1000, 390, "", "fig-1")
    for x, w, t in ((20, 280, "CUSTOMER"), (360, 280, "FORWARD DEPLOYED ENGINEER"), (700, 280, "VENDOR PRODUCT TEAM")):
        s.rect(x, 20, w, 350, "#f7f9fc", "#c9d3df", 0.9, 8); s.text(x + w / 2, 42, t, 12, G2, 700)
    a = s.box(45, 70, 230, 70, ["Business problem,", "users and process"], "system", 13)
    b = s.box(45, 175, 230, 70, ["Data, systems", "and access rules"], "system", 13)
    c = s.box(45, 280, 230, 70, ["Working system", "in daily use"], "end", 13)
    d = s.box(385, 70, 230, 70, ["Discover", "and scope"], "agent", 13)
    e = s.box(385, 175, 230, 70, ["Build, integrate", "and evaluate"], "agent", 13)
    f = s.box(385, 280, 230, 70, ["Deploy, measure", "and hand over"], "agent", 13)
    g = s.box(725, 122, 230, 70, ["Core product:", "one capability, many customers"], "human", 12.5)
    h = s.box(725, 280, 230, 70, ["Backlog of", "reusable parts"], "human", 13)
    s.link(a, d); s.link(b, e)
    s.path([(d[0] + 115, 140), (d[0] + 115, 175)]); s.path([(e[0] + 115, 245), (e[0] + 115, 280)])
    s.path([(f[0], 315), (c[0] + c[2], 315)])
    s.path([(f[0] + f[2], 315), (h[0], 315)], AMBER); s.text(670, 303, "lessons", 11, AMBER, 600)
    s.path([(h[0] + 115, 280), (h[0] + 115, 192)], AMBER)
    s.path([(g[0], 157), (670, 157), (670, 210), (e[0] + e[2], 210)]); s.text(670, 145, "platform", 11, G2, 600)
    put(s, "fig1")


REQ = ["Direct work with customers", "Java, C++, Go, Rust or Scala", "Communication", "Python", "TypeScript or JavaScript", "Customer-facing or consulting background", "Cloud platform", "AI agents",
       "Integration, APIs or data pipelines", "LLMs or generative AI", "Degree mentioned", "RAG or retrieval",
       "Containers or infrastructure as code", "Evaluation (evals)"]
LAB = {"Degree mentioned": "Degree (sometimes \"or equivalent\")", "Evaluation (evals)": "Evaluation of AI systems", "Direct work with customers": "Any mention of customers or clients", "Java, C++, Go, Rust or Scala": "Java, C++, Go, Rust or Scala"}


def fig2():
    R = [r for r in D if r["has_requirements_section"] == "1"]
    rows = []
    for k in REQ:
        by = collections.defaultdict(list); [by[r["employer"]].append(yes(r, "req: " + k)) for r in R]
        rows.append((LAB.get(k, k), 100 * sum(yes(r, "req: " + k) for r in R) / len(R), 100 * sum(sum(v) / len(v) for v in by.values()) / len(by)))
    rows.sort(key=lambda x: x[1])
    fig, ax = plt.subplots(figsize=(7.6, 5.6)); y = range(len(rows))
    ax.barh(y, [r[1] for r in rows], color=BLUE, height=.58, label=f"Share of descriptions (n = {len(R)})", zorder=2)
    ax.plot([r[2] for r in rows], y, "D", color=ORANGE, ms=6.5, mec="white", mew=1, label=f"Average across employers (n = {len({r['employer'] for r in R})})", zorder=3)
    for i, r in enumerate(rows): ax.text(1.4, i, f"{r[1]:.0f}%", va="center", color="white", fontsize=10, fontweight="600")
    ax.set_yticks(list(y), [r[0] for r in rows]); ax.set_xlim(0, 100); ax.grid(axis="y", visible=False); ax.set_xlabel("Named in the candidate section (%)")
    ax.legend(loc="lower right"); save(fig, SLUG, "fig2")


NAMES = dict(andurilindustries="Anduril", anthropic="Anthropic", assemblyai="AssemblyAI", baseten="Baseten", c3iot="C3 AI", camunda="Camunda", cloudflare="Cloudflare", cognition="Cognition", cohere="Cohere", coreweave="CoreWeave", cresta="Cresta", databricks="Databricks", datadog="Datadog", deepgram="Deepgram", exa="Exa", gleanwork="Glean", harvey="Harvey", intercom="Intercom", invisibletech="Invisible", labelbox="Labelbox", legora="Legora", lovable="Lovable", modal="Modal", nebius="Nebius", neon="Neon (payments)", notion="Notion", openai="OpenAI", openrouter="OpenRouter", outreach="Outreach", pagerduty="PagerDuty", palantir="Palantir", parloa="Parloa", ramp="Ramp", reducto="Reducto", sardine="Sardine", scaleai="Scale AI", snorkelai="Snorkel AI", snowflake="Snowflake", tennr="Tennr", togetherai="Together AI", turing="Turing", vercel="Vercel", zip="Zip")


def fig3():
    P = [r for r in D if r["usd_low"]]; by = collections.defaultdict(list)
    for r in P: by[r["employer"]].append((float(r["usd_low"]), float(r["usd_high"])))
    rows = sorted(((NAMES[k], min(a for a, _ in v), max(b for _, b in v), st.median((a + b) / 2 for a, b in v), len(v)) for k, v in by.items()), key=lambda r: r[3])
    fig, ax = plt.subplots(figsize=(7.6, 9.6))
    for i, (n, lo, hi, m, c) in enumerate(rows):
        ax.plot([lo / 1e3, hi / 1e3], [i, i], color=BRIGHT, lw=5, alpha=.38, solid_capstyle="round", zorder=2); ax.plot(m / 1e3, i, "o", color=NAVY, ms=5.5, zorder=3)
    med = st.median((float(r["usd_low"]) + float(r["usd_high"])) / 2 for r in P) / 1e3
    ax.axvline(med, color=ORANGE, lw=1.4, ls=(0, (4, 3)), zorder=1); ax.text(med + 4, -1.25, f"median midpoint US${med:.0f}k", color=ORANGE, fontsize=9.5, va="center")
    ax.set_yticks(range(len(rows)), [f"{r[0]} ({r[4]})" for r in rows], fontsize=9.5); ax.set_ylim(-2, len(rows) - .3); ax.grid(axis="y", visible=False)
    ax.set_xlabel("Advertised pay range, US$ thousand a year"); save(fig, SLUG, "fig3")
    p = os.path.join(OUT, SLUG, "fig3.svg"); s = open(p).read().replace("<svg ", '<svg style="max-height:none" ', 1); open(p, "w").write(s)


def fig4():
    T = ["Production software", "LLM systems and evaluation", "Enterprise readiness", "Field practice with real users"]; C = [BLUE, GREEN, ORANGE, NAVY]
    B = [("Process, manufacturing or\nindustrial engineer", [7, 4, 3, 3]), ("Solutions engineer\nor consultant", [4, 3, 2, 2]), ("Data scientist or\nML engineer", [4, 2, 3, 3]), ("Software engineer", [0, 3, 2, 3])]
    fig, ax = plt.subplots(figsize=(7.6, 3.7))
    for i, (n, v) in enumerate(B):
        x = 0
        for t, c, w in zip(T, C, v):
            if not w: continue
            ax.barh(i, w, left=x, color=c, height=.56, edgecolor="white", lw=2, zorder=2); ax.text(x + w / 2, i, str(w), ha="center", va="center", color="white" if c != GREEN else NAVY, fontsize=10, fontweight="600"); x += w
        ax.text(x + .3, i, f"{x} months", va="center", color=NAVY, fontsize=10, fontweight="600")
    ax.set_yticks(range(4), [b[0] for b in B]); ax.set_xlim(0, 22.5); ax.set_xticks(range(0, 22, 3)); ax.grid(axis="y", visible=False); ax.set_xlabel("Months of part-time work (planning estimate)")
    ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in C], T, ncol=2, loc="lower center", bbox_to_anchor=(.42, 1.0)); save(fig, SLUG, "fig4")


def fig5():
    s = SVG(1000, 600, "", "fig-5"); r = 700
    q = [s.diamond(330, y, 330, 112, l, 12) for y, l in ((70, ["Does the work need code in", "the customer's own systems?"]), (223, ["Will you do this for", "customer after customer?"]), (376, ["Can a product team reuse", "what the field learns?"]), (529, ["Can you support 25-50%", "travel and a senior salary?"]))]
    o = [s.box(r, y - 34, 280, 68, l, k, 12.5) for y, l, k in ((70, ["Solutions engineer", "or product training"], "system"), (223, ["Vendor's own FDE, or a", "fixed-term contract"], "system"), (376, ["Consultancy or", "implementation partner"], "system"), (529, ["Hire a forward", "deployed engineer"], "agent"))]
    for i, y in enumerate((70, 223, 376)):
        s.path([(495, y), (r, y)]); s.text(510, y - 12, "no", 12, G2, 600, "start")
        s.path([(330, y + 56), (330, y + 97)]); s.text(340, y + 74, "yes", 12, G2, 600, "start")
    s.path([(495, 529), (r, 529)]); s.text(510, 517, "yes", 12, G2, 600, "start")
    b = s.box(12, 440, 128, 60, ["Start with a", "contract"], "system", 12)
    s.path([(165, 529), (76, 529), (76, 500)]); s.text(155, 517, "no", 12, G2, 600, "end")
    put(s, "fig5")


def fig6():
    N = ["Structured interview", "Job knowledge test", "Work sample test", "Cognitive ability test", "Unstructured interview"]; o = [.51, .48, .54, .51, .38]; n = [.42, .40, .33, .31, .19]
    fig, ax = plt.subplots(figsize=(7.6, 3.2)); y = list(range(5))[::-1]
    for i, a, b in zip(y, o, n):
        ax.plot([b, a], [i, i], color=LIGHT, lw=5, zorder=1, solid_capstyle="round"); ax.plot(a, i, "o", color=GREY, ms=9, zorder=2); ax.plot(b, i, "o", color=BLUE, ms=10, zorder=3)
        ax.text(b - .014, i, f"{b:.2f}"[1:], ha="right", va="center", color=BLUE, fontsize=10.5, fontweight="600"); ax.text(a + .014, i, f"{a:.2f}"[1:], ha="left", va="center", color="#4A5568", fontsize=10.5)
    ax.set_yticks(y, N); ax.set_xlim(0, .65); ax.set_ylim(-.6, 4.6); ax.grid(axis="y", visible=False); ax.set_xlabel("Mean operational validity for job performance")
    ax.legend([plt.Line2D([], [], marker="o", ls="", color=BLUE, ms=9), plt.Line2D([], [], marker="o", ls="", color=GREY, ms=9)], ["2022 estimate", "1998 estimate"], ncol=2, loc="lower center", bbox_to_anchor=(.4, 1.0)); save(fig, SLUG, "fig6")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6): f(); print(f.__name__)
