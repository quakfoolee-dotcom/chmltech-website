"""Chmltech Online Journal papers in research-paper format (V4.12). Content: journal/<slug>.json (see journal/SPEC.md)."""
import datetime, glob, html, json, os, re
import assetver

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "journal")
JOURNAL = "Chmltech Online Journal"


def load():
    out = {}
    for f in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        d = json.load(open(f))
        out[d["slug"]] = d
    return out


def words(d):
    n = 0
    for s in d["sections"]:
        for b in s["blocks"]:
            for k in ("p", "callout"):
                if k in b: n += len(re.sub("<[^>]+>", "", b[k]).split())
            if "list" in b: n += sum(len(x.split()) for x in b["list"])
    return n + len(d["abstract"].split())


def add_new_posts(POSTS, cat="chmltech-online-journal"):
    """Journal papers written directly for this site (no Wix original) become Insights posts too."""
    have = {p["slug"] for p in POSTS}
    for slug, d in load().items():
        if slug in have: continue
        POSTS.append(dict(slug=slug, title=d["title"], date=d["published"][:10], author=d["author"]["name"], read="",
                          desc=d["meta"], cover=None, body="", cats=[cat], tags=d["keywords"][:10]))
    J = load()   # same-day papers: newest volume and issue first (V4.19)
    rank = lambda p: (p["date"], (J[p["slug"]]["volume"], J[p["slug"]]["issue"]) if p["slug"] in J else (0, 0))
    POSTS.sort(key=rank, reverse=True)


JOURNAL_CAT = "chmltech-online-journal"
# Each paper is listed under the journal and under its subject category (V4.18).
# Process plant papers are also listed under Process Engineering (V4.40).
TOPIC = {
    "frontier-ai-model-families-in-2026-a-literature-review-of-eight-labs-release-lineages-modalities-and-market-positioning": ["artificial-intelligence"],  # Issue 45
    # Volume 106, Issues 19-23: process and operations papers under uncertainty (V5.85, Nov 27 2026)
    "stocking-critical-spare-parts-under-uncertainty-when-abc-analysis-and-safety-stock-formulas-fail": ["inventory-management", "operational-efficiency"],
    "setting-cost-contingency-by-monte-carlo-p50-p80-and-the-risks-behind-them-for-a-100-million-process-plant": ["process-engineering", "operational-efficiency"],
    "sizing-the-feed-preheater-under-fouling-uncertainty-area-margin-cleaning-and-condensate-stall": ["process-engineering"],
    "can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code": ["artificial-intelligence", "process-engineering"],
    "where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances": ["artificial-intelligence", "process-engineering"],
    "the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map": ["artificial-intelligence", "operational-efficiency"],  # Issue 41
    "predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost": ["artificial-intelligence", "operational-efficiency"],  # Issue 42
    "visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost": ["artificial-intelligence", "operational-efficiency"],  # Issue 43
    "soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it": ["artificial-intelligence", "operational-efficiency"],  # Issue 44
    "bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit": ["artificial-intelligence", "operational-efficiency"],  # Issue 46
    "cutting-the-demand-charge-at-a-small-plant-load-forecasts-battery-peak-shaving-and-power-factor-correction-compared": ["artificial-intelligence", "operational-efficiency"],  # Issue 47
    "keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs": ["artificial-intelligence", "operational-efficiency"],  # Issue 48
    "do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products": ["artificial-intelligence", "inventory-management"],  # Issue 50
    "what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales": ["artificial-intelligence", "inventory-management"],  # Issue 51
    "vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times": ["artificial-intelligence", "operational-efficiency"],  # Issue 52
    "how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell": ["artificial-intelligence", "operational-efficiency"],  # Issue 53
    "designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads": ["artificial-intelligence", "process-engineering"],  # Issue 54
    "the-forward-deployed-engineer-how-to-become-one-and-how-to-hire-one": ["artificial-intelligence"],  # Issue 49
    "who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments": ["artificial-intelligence", "operational-efficiency"],  # Issue 60
    "trained-in-simulation-tested-elsewhere-how-a-picking-robot-loses-its-skill-and-what-wins-it-back": ["artificial-intelligence", "operational-efficiency"],  # Issue 61
    "fixed-robot-mobile-robot-or-leased-humanoid-payback-for-one-tote-moving-job-under-uncertainty": ["artificial-intelligence", "operational-efficiency"],  # Issue 62
    "from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet": ["artificial-intelligence", "process-engineering"],
    "recycle-purge-and-reaction-can-claude-solve-coupled-mass-balances-without-code": ["artificial-intelligence", "process-engineering"],
    "energy-balances-and-property-data-does-claude-know-its-steam-tables": ["artificial-intelligence", "process-engineering"],
    "hybrid-digital-twins-for-heat-exchanger-fouling-physics-machine-learning-and-the-combination-tested-on-a-steam-preheater": ["process-engineering", "artificial-intelligence"],
    # Volume 106, Issues 16-18: industrial LLMs for smart factory assessment and optimization (drafts, Nov 27 2026)
    "can-an-llm-assess-a-factory-validating-ai-scored-smart-factory-maturity-against-human-assessors": ["artificial-intelligence", "digital-technology"],
    "the-llm-should-not-do-the-arithmetic-a-tool-grounded-architecture-for-oee-and-kpi-analysis": ["artificial-intelligence", "operational-efficiency"],
    "from-plain-english-to-optimal-schedule-verifying-llm-written-scheduling-models": ["artificial-intelligence", "operational-efficiency"],
    "chmltech-online-journal-volume-103-issue-1": "artificial-intelligence",
    "copy-of-chmltech-online-journal-volume-103-issue-2": "artificial-intelligence",
    "ai-operating-systems-architecture-and-governance-for-enterprise-ai": "artificial-intelligence",
    "multi-agent-ai-systems-architectures-coordination-and-failure-modes": "artificial-intelligence",
    "retrieval-augmented-generation-design-evaluation-and-failure-analysis": "artificial-intelligence",
    "designing-machine-learning-systems-from-problem-framing-to-production": "artificial-intelligence",
    "advancements-and-challenges-in-solid-state-hydrogen-absorption-a-comprehensive-review": ["process-engineering", "esg"],
    "chmltech-online-journal-volume-102-issue-1": ["process-engineering", "esg"],
    "engineering-capex-and-opex-estimation-for-process-plants": "process-engineering",  # Process Engineering only (V4.70)
    "digital-twins-in-chemical-process-plants-architecture-modeling-and-applications": ["process-engineering", "digital-technology"],
    # Volume 105: Physical AI (V4.19). A list files the paper under more than one subject.
    "physical-ai-foundations-architectures-and-the-sim-to-real-gap": "artificial-intelligence",
    "physical-ai-in-process-plants-and-factories-inspection-manipulation-and-control": ["artificial-intelligence", "digital-technology", "process-engineering"],
    "safety-reliability-and-economics-of-deploying-physical-ai": "artificial-intelligence",
    # Volume 104, Issue 7 (V4.53)
    "score-versus-cost-per-task-returns-to-reasoning-effort-in-frontier-language-models": "artificial-intelligence",
    # Volume 105, Issues 4-6: agentic AI (V4.61)
    "agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems": ["artificial-intelligence", "digital-technology"],
    "agent-security-and-identity-prompt-injection-least-privilege-credentials-audit": "artificial-intelligence",
    "agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption": ["artificial-intelligence", "digital-technology"],
    # Volume 105, Issues 7-11: agents in practice and regulation (V4.67)
    "levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents": "artificial-intelligence",
    "the-economics-of-agentic-ai-cost-per-task-total-cost-and-payback": ["artificial-intelligence", "strategy"],
    "agentic-ai-in-manufacturing-operations-use-cases-architecture-and-safety-boundaries": ["artificial-intelligence", "process-engineering", "operational-efficiency"],
    "evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation": "artificial-intelligence",
    "the-eu-ai-act-for-canadian-businesses-scope-obligations-and-a-compliance-path": ["artificial-intelligence", "strategy"],
    # Volume 106: Multi-Agent AI Engineering series
    "multi-agent-ai-orchestration-architectures-five-coordination-models-compared": "artificial-intelligence",
    "research-analyze-draft-review-finalize-engineering-a-reliable-five-agent-ai-workflow": "artificial-intelligence",
    "sequential-and-parallel-multi-agent-workflows-four-execution-patterns-and-their-engineering-trade-offs": "artificial-intelligence",
    "stage-gate-orchestration-building-reliable-multi-agent-workflows-with-feedback-loops": "artificial-intelligence",
    "agents-skills-and-harnesses-a-reference-architecture-for-reliable-agentic-ai": "artificial-intelligence",
    "harness-engineering-designing-validating-and-operating-reliable-multi-agent-ai-systems": "artificial-intelligence",
    "ai-skills-engineering-designing-building-testing-and-governing-reusable-agent-capabilities": "artificial-intelligence",
    "end-to-end-multi-agent-ai-workflows-from-user-request-to-verified-results": "artificial-intelligence",
    # Volume 106, Issues 3-4: operations papers (V5.41)
    "beyond-the-formula-setting-safety-stock-with-monte-carlo-simulation": ["operational-efficiency", "inventory-management"],
    "why-the-erp-schedule-fails-on-the-shop-floor-finite-capacity-scheduling-rules-for-high-mix-manufacturers": ["operational-efficiency", "erp"],
    # Vol. 106, Issues 5-7 (V5.42)
    "beyond-the-unit-price-total-landed-cost-optimization-for-sme-sourcing": ["operational-efficiency", "inventory-management"],
    "quoting-lead-times-you-can-keep-due-date-setting-for-make-to-order-manufacturers": ["operational-efficiency", "erp"],
    "forecasting-lumpy-demand-does-croston-beat-a-moving-average": ["operational-efficiency", "inventory-management"],
    "sizing-pumps-and-control-valves-under-uncertainty-monte-carlo-design-points-for-chemical-plants": ["process-engineering", "operational-efficiency"],  # V5.45
    "choosing-the-pump-arrangement-under-uncertainty-monte-carlo-comparison-of-single-parallel-and-variable-speed-options": ["process-engineering", "operational-efficiency"],  # V5.56
    "cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers": ["process-engineering"],  # V5.91
    "ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail": ["artificial-intelligence", "process-engineering"],  # V5.92
    "heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations": ["process-engineering"],  # V5.95
    "a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures": ["process-engineering"],
    "can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam": ["artificial-intelligence", "process-engineering"],  # Issue 28
    "can-a-physics-informed-neural-network-replace-a-cfd-solver-three-tests-against-a-conventional-solver": ["artificial-intelligence", "process-engineering"],  # Issue 35
    "do-ai-systems-speak-their-own-language-separating-evidence-from-hype-2016-2026": ["artificial-intelligence"],  # Issue 36
    "from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop": ["artificial-intelligence"],  # Issue 29
    "build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent": ["artificial-intelligence"],  # Issue 33
    "can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity": ["artificial-intelligence"],  # Issue 30
    "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases": ["process-engineering"],  # Issue 31
    "cavitation-in-a-globe-valve-cfd-against-the-recovery-factor-method": ["process-engineering"],  # Issue 34
    "packed-bed-pressure-drop-and-inlet-maldistribution-when-the-inlet-jet-matters": ["process-engineering"],  # Issue 57
    "hydrogen-leak-in-a-ventilated-enclosure-why-release-height-matters": ["process-engineering"],  # Issue 58
    "gas-holdup-in-a-bubble-column-how-far-to-trust-two-phase-cfd": ["process-engineering"],  # Issue 59
    "how-fast-can-you-add-permanganate-cfd-of-hot-spots-in-graphene-oxide-oxidation-from-glassware-to-pilot-reactor": ["process-engineering"],  # Issue 66
    "from-cfd-to-a-digital-twin-can-one-thermocouple-find-the-hidden-hot-spot-in-a-graphene-oxide-reactor": ["process-engineering"],  # Issue 67
    "how-evenly-does-a-manifold-share-its-flow-cfd-and-a-sizing-rule": ["process-engineering"],  # Issue 63
    "temperature-swings-at-a-mixing-tee-what-steady-cfd-cannot-see": ["process-engineering"],  # Issue 64
    "cyclone-separator-pressure-drop-swirl-and-cut-size-by-hand-and-by-cfd": ["process-engineering"],  # Issue 65
    "mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai": ["artificial-intelligence"],  # Issue 32
}


# Journal series (V5.140): a paper listed here shows the other papers of its series, in series order, under
# "More from the journal" instead of the three newest papers. Add a series as name -> slugs in reading order.
SERIES = {
    "Claude AI for process design series": [
        "where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances",  # Issue 37
        "from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet",  # Issue 38
        "recycle-purge-and-reaction-can-claude-solve-coupled-mass-balances-without-code",  # Issue 39
        "energy-balances-and-property-data-does-claude-know-its-steam-tables",  # Issue 40
    ],
    "Physical AI papers": [
        "physical-ai-foundations-architectures-and-the-sim-to-real-gap",
        "physical-ai-in-process-plants-and-factories-inspection-manipulation-and-control",
        "safety-reliability-and-economics-of-deploying-physical-ai",
        "who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments",
        "trained-in-simulation-tested-elsewhere-how-a-picking-robot-loses-its-skill-and-what-wins-it-back",
        "fixed-robot-mobile-robot-or-leased-humanoid-payback-for-one-tote-moving-job-under-uncertainty",
    ],
    "AI for smart manufacturing series": [
        "the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map",  # Issue 41, Paper A1
        "predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost",  # Issue 42, Paper A2
        "visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost",  # Issue 43, Paper A3
        "soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it",  # Issue 44, Paper A4
        "bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit",  # Issue 46, Paper A5
        "cutting-the-demand-charge-at-a-small-plant-load-forecasts-battery-peak-shaving-and-power-factor-correction-compared",  # Issue 47, Paper A7
        "keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs",  # Issue 48, Paper A8
        "do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products",  # Issue 50, Paper B1
        "what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales",  # Issue 51, Paper B2
        "vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times",  # Issue 52, Paper B3
        "how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell",  # Issue 53, Paper B6
        "designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads",  # Issue 54, Paper B5
    ],
}


def series_of(slug):
    return next((name for name, slugs in SERIES.items() if slug in slugs), None)


def related_slugs(slug, J, n=3):
    """Slugs for "More from the journal": the other papers of the paper's series (all of them, in order), topped up to
    n with the newest other journal papers; papers in no series get the n newest other papers."""
    name = series_of(slug)
    sib = [x for x in SERIES[name] if x != slug and x in J] if name else []
    newest = [x["slug"] for x in sorted((x for x in J.values() if x["slug"] != slug and x["slug"] not in sib),
                                        key=lambda x: (x["published"], x["volume"], x["issue"]), reverse=True)]
    return sib + newest[:max(0, n - len(sib))]


def apply_to_posts(POSTS):
    """Use each paper's real title, description and read time on cards and listings."""
    J = load()
    for p in POSTS:
        d = J.get(p["slug"])
        if not d: continue
        p["title"] = d["title"]; p["desc"] = d["meta"]
        p["read"] = f"{max(1, round(words(d) / 220))} min read"
        p["journal"] = f"Vol. {d['volume']}, Issue {d['issue']}"
        t = TOPIC.get(p["slug"], [])
        p["cats"] = [JOURNAL_CAT] + ([t] if isinstance(t, str) else list(t))
    return J



DRAWING_EXT = (".png", ".svg", ".drawio", ".dwg", ".dxf")


def box_words(d):
    """Download-box wording: a paper may set DOWNLOADS_BOX = dict(title=, note=, button=); otherwise it follows the files.
    Papers whose downloads are code only, or a model and template, keep the wording used before V5.43."""
    files = [f["file"] for f in d.get("downloads", [])]
    if any(f.endswith(DRAWING_EXT) for f in files):
        w = dict(title="Download the code and drawings", button="Code and drawings",
                 note="Free, no sign-up. Open the drawings in draw.io and run the scripts on your own files.")
    elif all(f.endswith((".py", ".zip")) for f in files):
        w = dict(title="Download the Python code", button="Python code",
                 note="Free, no sign-up. Run it on your own data before changing anything in the plant.")
    else:
        w = dict(title="Download the model and template", button="Python code",
                 note="Free, no sign-up. Run it on your own data before changing anything in the plant.")
    w.update({k: v for k, v in (d.get("downloads_box") or {}).items() if v})
    return w


def code_box(d):
    esc = html.escape
    """Files offered for download (V5.42; per-paper wording V5.43): files in assets/journal/code/, listed in the paper's "downloads"."""
    if not d.get("downloads"): return ""
    w = box_words(d)
    items = "".join(f'<li><a href="../assets/journal/code/{esc(f["file"])}" download><strong>{esc(f["label"])}</strong> '
                    f'<code>{esc(f["file"])}</code></a><span>{esc(f["note"])}</span></li>' for f in d["downloads"])
    return (f'<aside class="j-code-box" id="code"><div><strong>{esc(w["title"])}</strong> <span>{esc(w["note"])}</span></div><ul>{items}</ul></aside>')


def code_links(d):
    if not d.get("downloads"): return ""
    return f'<a class="btn btn-ghost" href="#code" style="margin-top:10px;justify-content:center;text-align:center">{html.escape(box_words(d)["button"])}</a>'


def pdf_name(d):
    """Published file name of the paper's PDF (served from assets/journal/pdf/, not indexed)."""
    return f"chmltech-journal-vol{d['volume']}-issue{d['issue']}.pdf"


def _date(s, fmt="%B %-d, %Y"):
    return datetime.date.fromisoformat(s[:10]).strftime(fmt)


def _sid(num, title):
    return "sec-" + str(num)


def clean_source(src):
    """Figure source line without "Drawn by the author" (owner's rule, V5.23). A line with no citation is dropped;
    a line that credits other work keeps that credit, e.g. "Drawn by the author after Willison [7]." -> "After Willison [7]."."""
    m = re.search(r"Drawn by the author", src or "")
    if not m: return src or ""
    rest = re.sub(r"^[,;]?\s*", "", src[m.end():]).strip()
    if "[" not in rest: return src[:m.start()].strip()
    cap = lambda t: t[:1].upper() + t[1:]
    if rest.startswith("from "):
        body = rest[5:]
        parts = re.split(r";\s*|,\s*(?=after )", body, maxsplit=1)
        if len(parts) == 2 and "[" not in parts[0]: return cap(parts[1])
        return "Source: " + body
    return cap(rest)


FIG_DIR = os.path.join(SRC, "figures")


def render_fig(slug, F, esc):
    svg = open(os.path.join(FIG_DIR, slug, F["id"] + ".svg")).read()
    svg = svg.replace("<svg ", f'<svg role="img" aria-labelledby="fig-{F["n"]}-t" ', 1)
    svg = re.sub(r"(<svg[^>]*>)", lambda m: m.group(1) + f'<title id="fig-{F["n"]}-t">{esc(F["alt"])}</title>', svg, count=1)
    cs = clean_source(F.get("source", ""))
    src = f' <span class="j-fig-src">{cs}</span>' if cs else ""
    if F.get("live"):   # interactive figure (Vol. 106): markup from content/journal/live/<name>.html; the SVG stays for print, PDF and no-script
        live = open(os.path.join(SRC, "live", F["live"] + ".html"), encoding="utf-8").read()
        return (f'<figure class="j-fig j-fig-live" id="figure-{F["n"]}">{live}<div class="j-fig-art j-fig-static">{svg}</div>'
                f'<figcaption><strong>Figure {F["n"]}.</strong> {F["caption"]}{src}</figcaption></figure>')
    return (f'<figure class="j-fig" id="figure-{F["n"]}"><div class="j-fig-art">{svg}</div>'
            f'<figcaption><strong>Figure {F["n"]}.</strong> {F["caption"]}{src}</figcaption></figure>')


def render_blocks(blocks, esc_ok, slug=""):
    h = ""
    ul_open = False
    for b in blocks:
        if "p" in b: h += f"<p>{b['p']}</p>"
        elif "h3" in b: h += f"<h3>{b['h3']}</h3>"
        elif "eq" in b: h += f'<div class="j-eq" role="math"><span class="j-eq-body">{b["eq"]}</span><span class="j-eq-n">({b["n"]})</span></div>'
        elif "tex" in b:   # LaTeX display equation, typeset by KaTeX (V5.41); the page loads KaTeX only when a paper has one
            h += f'<div class="j-eq j-tex" role="math"><span class="j-eq-body">\\[{html.escape(b["tex"], quote=False)}\\]</span><span class="j-eq-n">({b["n"]})</span></div>'
        elif "code" in b:  # program listing (V5.41); square brackets are escaped so link_citations() leaves them alone
            c = html.escape(b["code"], quote=False).replace("[", "&#91;").replace("]", "&#93;")
            h += f'<figure class="j-code">' + (f'<figcaption>{b["caption"]}</figcaption>' if b.get("caption") else "") + f'<pre><code>{c}</code></pre></figure>'
        elif "list" in b:
            tag = "ol" if b.get("ordered") else "ul"
            h += f"<{tag}>" + "".join(f"<li>{x}</li>" for x in b["list"]) + f"</{tag}>"
        elif "table" in b:
            t = b["table"]
            h += (f'<figure class="j-table" id="table-{t["n"]}"><figcaption><strong>Table {t["n"]}.</strong> {t["caption"]}</figcaption>'
                  f'<div class="j-table-scroll"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in t["head"]) + "</tr></thead><tbody>"
                  + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["rows"]) + "</tbody></table></div>"
                  + (f'<p class="j-table-note">{t["note"]}</p>' if t.get("note") else "") + "</figure>")
        elif "callout" in b: h += f'<aside class="j-callout"><p>{b["callout"]}</p></aside>'
        elif "fig" in b: h += render_fig(slug, b["fig"], esc_ok)
    return h


def link_citations(html):
    def one(m):
        inner = m.group(1)
        parts = re.split(r"(\d+)", inner)
        return "[" + "".join(f'<a href="#ref-{x}" class="j-cite">{x}</a>' if x.isdigit() else x for x in parts) + "]"
    return re.sub(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]", one, html)


def build(ns):
    sub_page, esc, card, POSTS, SITE_URL, OUT = ns["sub_page"], ns["esc"], ns["card"], ns["POSTS"], ns["SITE_URL"], ns["OUT"]
    J = load()
    jposts = [p for p in POSTS if p["slug"] in J]
    for slug, d in J.items():
        A = d["author"]; is_rev = d["revised"][:10] != d["published"][:10]
        cite_txt = (f'{A["name"].split()[-1]}, {". ".join(x[0] for x in A["name"].split()[:-1])}. ({d["published"][:4]}). {d["title"]}{"" if d["title"].rstrip()[-1:] in "?!." else "."} '
                    f'<em>{JOURNAL}</em>, <em>{d["volume"]}</em>({d["issue"]}).{" Revised " + _date(d["revised"]) + "." if d["revised"][:10] != d["published"][:10] else ""} {SITE_URL}/post/{slug}')
        toc = "".join(f'<li><a href="#{_sid(s["num"], s["title"])}">{s["num"]}. {esc(re.sub("<[^>]+>", "", s["title"]))}</a></li>' for s in d["sections"])
        toc = '<li><a href="#abstract">Abstract</a></li>' + toc + '<li><a href="#references">References</a></li>'
        secs = "".join(f'<section class="j-sec" id="{_sid(s["num"], s["title"])}"><h2><span class="j-num">{s["num"]}.</span> {s["title"]}</h2>{render_blocks(s["blocks"], esc, slug)}</section>' for s in d["sections"])
        secs = link_citations(secs)
        refs = "".join(f'<li id="ref-{i}">{r["text"]}' + (f' <a href="{esc(r["url"])}" rel="noopener" target="_blank">{(lambda t: t if len(t) <= 80 else t[:79] + "…")(esc(re.sub(r"^https://(doi.org/)?", "", r["url"])))}</a>' if r.get("url") else "") + '</li>'
                       for i, r in enumerate(d["references"], 1))
        mins = max(1, round(words(d) / 220))
        rel_slugs = related_slugs(slug, J)
        others = sorted((q for q in jposts if q["slug"] in rel_slugs), key=lambda q: rel_slugs.index(q["slug"]))
        ser = series_of(slug)
        rel_eyebrow, rel_head = (esc(ser), "More from this series") if ser else (JOURNAL, "More from the journal")
        ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": re.sub("<[^>]+>", "", d["title"]),
              "name": re.sub("<[^>]+>", "", d["title"]), "abstract": re.sub("<[^>]+>", "", d["abstract"]), "keywords": ", ".join(d["keywords"]),
              "datePublished": d["published"][:10], "dateModified": d["revised"],
              "author": {"@type": "Person", "name": A["name"], "jobTitle": A["role"], "affiliation": {"@type": "Organization", "name": A["org"]}},
              "publisher": {"@type": "Organization", "name": "Chmltech Ltd."},
              "isPartOf": {"@type": "PublicationIssue", "issueNumber": str(d["issue"]),
                           "isPartOf": {"@type": "PublicationVolume", "volumeNumber": str(d["volume"]), "isPartOf": {"@type": "Periodical", "name": JOURNAL}}},
              "mainEntityOfPage": f"{SITE_URL}/post/{slug}", "citation": [re.sub("<[^>]+>", "", r["text"]) for r in d["references"]]}
        body = f'''<section class="page-hero dark j-hero">
  <div class="container stack-lg">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="insights.html">Insights</a> / <a href="insights.html#cat=chmltech-online-journal">{JOURNAL}</a></p>
    <p class="j-masthead"><span>{JOURNAL}</span><span>Volume {d["volume"]}, Issue {d["issue"]}</span><span>{d.get("article_type", "Research article")}</span></p>
    <h1 class="h-xl j-title">{d["title"]}</h1>
    <div class="j-author"><strong>{esc(A["name"])}</strong><span>{esc(A["role"])}, {esc(A["org"])}</span><span>{esc(A["division"])} · {esc(A.get("location", ""))}</span></div>
    <p class="post-meta"><span>Published {_date(d["published"])}</span>{f'<span>Revised {_date(d["revised"])}</span>' if is_rev else ''}<span>{mins} min read</span></p>
  </div>
</section>
<section class="section j-wrap"><div class="container layout-aside">
  <article class="prose j-paper">
    <section class="j-abstract" id="abstract"><h2>Abstract</h2><p>{d["abstract"]}</p>
      <p class="j-keywords"><strong>Keywords:</strong> {"; ".join(esc(k) for k in d["keywords"])}</p></section>
    <aside class="j-dl-box"><div><strong>Download this paper as a PDF</strong> <span>Free. Formatted for printing, with all figures and references.</span></div>
      <button type="button" class="btn" data-jdl>Download PDF</button></aside>
    {code_box(d)}
    {secs}
    <section class="j-sec j-refs" id="references"><h2>References</h2><ol>{refs}</ol></section>
    <section class="j-cite-box"><h2>How to cite this article</h2><p>{cite_txt}</p>
      {f'<p class="j-revnote">This article was first published on {_date(d["published"])}. The revised edition of {_date(d["revised"])} {d.get("revision_note") or "expands the original, corrects technical errors and adds verified references."}</p>' if is_rev else ''}</section>
  </article>
  <aside class="aside-sticky j-aside">
    <nav class="card j-toc" aria-label="Contents"><p class="eyebrow">Contents</p><ol>{toc}</ol></nav>
    <div class="card" style="padding:22px"><p class="eyebrow">Article</p><p style="font-size:14.5px;margin:6px 0 14px">{JOURNAL}<br>Volume {d["volume"]}, Issue {d["issue"]}</p>
      <button type="button" class="btn btn-ghost" data-jdl>Download PDF</button>{code_links(d)}</div>
    <div class="card card-dark" style="padding:24px"><p class="eyebrow">Work with Chmltech</p><h3 style="font-size:20px">Discuss this research</h3><p>Talk to us about applying it in your organization.</p><a class="btn" href="contact.html" style="align-self:flex-start">Contact us</a></div>
  </aside>
</div></section>
<section class="section sand j-related"><div class="container">
  <div class="section-head"><div class="stack"><p class="eyebrow">{rel_eyebrow}</p><h2 class="h-lg">{rel_head}</h2></div><a class="btn btn-ghost" href="insights.html#cat=chmltech-online-journal">All journal articles</a></div>
  <div class="grid grid-3">{"".join(card(q) for q in others)}</div>
</div></section>
<dialog class="j-dialog" id="jdl" aria-labelledby="jdl-title" data-pdf="../assets/journal/pdf/{pdf_name(d)}" data-fname="Chmltech-Journal-Vol{d["volume"]}-Issue{d["issue"]}.pdf" data-title="{esc(re.sub("<[^>]+>", "", d["title"]))}" data-ref="Vol. {d["volume"]}, Issue {d["issue"]}">
  <form method="dialog" class="form j-dl-form" novalidate>
    <button type="button" class="j-dl-close" aria-label="Close">×</button>
    <p class="eyebrow">{JOURNAL} · Vol. {d["volume"]}, Issue {d["issue"]}</p>
    <h2 class="h-md" id="jdl-title">Download the PDF</h2>
    <p class="muted j-dl-paper">{d["title"]}</p>
    <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="field"><label for="jdl-name">Full name</label><input id="jdl-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="jdl-email">Work email</label><input id="jdl-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="jdl-company">Company <span class="hint">(optional)</span></label><input id="jdl-company" name="company" autocomplete="organization"></div>
    <label class="j-dl-consent"><input type="checkbox" name="updates" value="Yes"> Send me occasional updates on new Chmltech research and services. I can unsubscribe at any time.</label>
    <p class="j-dl-note">We use your details to record this request and may follow up about it. See our <a href="privacy.html" target="_blank" rel="noopener">privacy notice</a>.</p>
    <button type="submit" class="btn">Download PDF</button>
    <p class="form-status" role="status" tabindex="-1"></p>
  </form>
</dialog>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''
        title_txt = re.sub("<[^>]+>", "", d["title"])
        sub_page(f"post/{slug}.html", title_txt, esc(d["meta"]), body)
        fp = os.path.join(OUT, "post", slug + ".html"); h = open(fp).read(); h = assetver.strip(h)
        h = h.replace(f'<meta property="og:image" content="{SITE_URL}/assets/img/chmltech-mark.png">',
                      f'<meta property="og:image" content="{SITE_URL}/assets/media/covers/{slug}.jpg">\n<meta name="twitter:card" content="summary_large_image">', 1)
        h = h.replace("</head>", '<link rel="stylesheet" href="../assets/css/journal.css">\n</head>', 1)
        h = h.replace("</body>", '<script src="../assets/js/journal.js" defer></script>\n</body>', 1)
        if any("tex" in b for sec in d["sections"] for b in sec["blocks"]):   # KaTeX for LaTeX equations (V5.41)
            h = h.replace("</head>", '<link rel="stylesheet" href="../assets/js/vendor/katex/katex.min.css">\n</head>', 1)
            h = h.replace("</body>", '<script src="../assets/js/vendor/katex/katex.min.js" defer></script>\n<script src="../assets/js/vendor/katex/auto-render.min.js" defer></script>\n<script src="../assets/js/math.js" defer></script>\n</body>', 1)
        h = h.replace("</head>", f'<meta name="citation_title" content="{esc(title_txt)}">\n<meta name="citation_author" content="{esc(A["name"])}">\n'
                      f'<meta name="citation_publication_date" content="{d["published"][:10].replace("-", "/")}">\n<meta name="citation_journal_title" content="{JOURNAL}">\n'
                      f'<meta name="citation_volume" content="{d["volume"]}">\n<meta name="citation_issue" content="{d["issue"]}">\n</head>', 1)
        open(fp, "w").write(h)
