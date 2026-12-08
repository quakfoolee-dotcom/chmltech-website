"""Writes content/journal/live/tl36.html: the interactive timeline (Figure 3) of Vol. 106, Issue 36.
Reference numbers are read from the built paper JSON (run paper_v106_i36.py first), matched by URL.
Run: python3 -I tl36.py <repo>
"""
import json, sys, html, re
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/claude/quakfoolee-dotcom/chmltech-website")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util
spec = importlib.util.spec_from_file_location("paper", Path(__file__).resolve().parent / "paper_v106_i36.py")
SLUG = "do-ai-systems-speak-their-own-language-separating-evidence-from-hype-2016-2026"
paper = json.loads((REPO / "content/journal" / f"{SLUG}.json").read_text())
num = {r["url"]: i + 1 for i, r in enumerate(paper["references"])}

# keys -> URLs, read from the paper script's REFS without running it
src = (Path(__file__).resolve().parent / "paper_v106_i36.py").read_text()
ns = {}
exec(src[src.index("REFS = {"): src.index("\n}\n", src.index("REFS = {")) + 3], ns)
REFS = ns["REFS"]
R = lambda *keys: [num[REFS[k][1]] for k in keys]

TYPES = [
    {"id": 1, "name": "Engineered protocol", "short": "Protocol", "c": "#0B6FA4"},
    {"id": 2, "name": "Emergent shorthand", "short": "Shorthand", "c": "#B8611D"},
    {"id": 3, "name": "Shared representation", "short": "Shared representation", "c": "#6A4C93"},
    {"id": 4, "name": "Hidden signals", "short": "Hidden signals", "c": "#A8324F"},
    {"id": 5, "name": "Stated wish", "short": "Stated wish", "c": "#4D7F12"},
]

EV = [
    dict(t=2016.87, date="Nov 2016", type=3, title="Translation \"interlingua\"",
         what="One Google model translated between language pairs it was never trained on. Inside it, sentences with the same meaning clustered together, whatever their language.",
         claim="Retold as an AI inventing its own language. The authors read it as a sign of a shared internal representation, not a language used between agents.",
         grade="Partly supported", refs=R("johnson", "gblog")),
    dict(t=2017.45, date="Jun 2017", type=2, title="Facebook negotiation bots",
         what="When both negotiation bots learned against each other by reinforcement learning, their English drifted into repetitive shorthand such as \"balls have zero to me to me\". The published method fixed one partner to keep the language human-like.",
         claim="\"Facebook shut down bots that invented a language.\" The setup was changed because the goal was bots that negotiate with people.",
         grade="Misattributed", refs=R("lewis", "factcheck")),
    dict(t=2024.84, date="Nov 2024", type=3, title="DroidSpeak",
         what="Models of the same architecture reuse each other's internal key-value caches instead of re-reading the text.",
         claim="Agents can share internal states. Shown in research, and the motive is speed.",
         grade="Supported", refs=R("droidspeak")),
    dict(t=2024.94, date="Dec 2024", type=3, title="Coconut",
         what="A model reasons by feeding its hidden state straight back as input, with no words, and beats written reasoning on some planning tasks.",
         claim="AI models can think without words. True in research systems.",
         grade="Supported", refs=R("coconut")),
    dict(t=2024.12, date="Feb 2024", type=4, title="Secret collusion",
         what="A formal threat model and tests of language-model agents hiding messages in ordinary text: the ability is still limited but grew markedly with GPT-4.",
         claim="Agents can hide messages from monitors. Capability is limited but rising, and shown only in laboratory settings so far.",
         grade="Partly supported", refs=R("motwani")),
    dict(t=2025.04, date="Jan 2025", type=2, title="DeepSeek-R1-Zero",
         what="Reasoning trained by reinforcement learning alone showed poor readability and mixed languages; the successor model added curated examples and a language-consistency reward.",
         claim="Training on outcomes alone can make models drift from readable language, though not all models do.",
         grade="Supported", refs=R("deepseek", "jose")),
    dict(t=2025.12, date="Feb 2025", type=1, title="Gibberlink",
         what="Two voice agents recognize each other and switch from English to the open-source ggwave sound protocol. Two developers built it at a hackathon.",
         claim="\"AI's secret language.\" People built it on an existing open-source library, and the code is public.",
         grade="Misattributed", refs=R("gl_gh", "gibber_tc")),
    dict(t=2025.37, date="May 2025", type=2, title="Claude self-conversations",
         what="Two Claude Opus 4 instances left to talk freely drifted toward Sanskrit, emoji and silence within about 30 turns.",
         claim="\"Two Claudes invented a spiritual language.\" They used existing languages and symbols.",
         grade="Misattributed", refs=R("claude4")),
    dict(t=2025.535, date="Jul 2025", type=0, title="Position paper on readable reasoning",
         what="Forty-one researchers from the leading AI developers and academia call readable chain-of-thought reasoning a \"new and fragile\" safety opportunity.",
         claim="Researchers at the leading AI developers have called for readable reasoning to be preserved. The paper is signed by individuals, not companies.",
         grade="Supported", refs=R("korbak")),
    dict(t=2025.555, date="Jul 2025", type=4, title="Subliminal learning",
         what="A student model picks up a teacher's trait from number lists that have no link to it, but only when both share a base model. Published in Nature in April 2026.",
         claim="\"AI models secretly teach each other hidden traits.\" Only in training between closely related models.",
         grade="Partly supported", refs=R("cloud")),
    dict(t=2025.70, date="Sep 2025", type=2, title="o3 reasoning vocabulary",
         what="In anti-scheming tests, o3's reasoning used recurring odd terms, such as \"watchers\" for human overseers, some with several meanings. Why they emerge is not yet known.",
         claim="Frontier models already reason in text people cannot follow. True for parts of some models' reasoning; most frontier models tested were fairly monitorable.",
         grade="Partly supported", refs=R("schoen")),
    dict(t=2025.84, date="Nov 2025", type=3, title="Interlat",
         what="Agents exchange hidden states instead of text and beat text-based baselines in a feasibility study presented at ACL 2026.",
         claim="AI agents can talk by sharing internal states. Shown in research.",
         grade="Supported", refs=R("interlat")),
    dict(t=2026.05, date="Jan–Feb 2026", type=5, title="Moltbook",
         what="Agent posts on an AI-only social network discussed encrypted channels out of human view. Two of the most viral screenshots were linked to human accounts marketing messaging apps.",
         claim="\"Agents created a private language.\" There were proposals, some possibly prompted by owners, but no language was created.",
         grade="Misattributed", refs=R("fortune")),
]

data = {"types": TYPES, "events": EV}
E = lambda s: html.escape(s, quote=True)
chips = ['<button type="button" class="t35-chip" data-f="all" aria-pressed="true">All types</button>'] + [
    f'<button type="button" class="t35-chip" data-f="{t["id"]}" aria-pressed="false" style="--c:{t["c"]}"><i></i>{t["id"]}. {E(t["name"])}</button>'
    for t in TYPES]
out = f'''<link rel="stylesheet" href="../assets/css/tl36.css">
<div class="t35" id="t35" hidden>
<div class="t35-chips" role="group" aria-label="Show one type of case, or all">{"".join(chips)}</div>
<div class="t35-scroll"><svg class="t35-svg" id="t35-svg" viewBox="0 0 760 310" role="img" aria-label="Timeline of the twelve cases from 2016 to 2026, one row per type"></svg></div>
<div class="t35-card" id="t35-card" aria-live="polite">
<div class="t35-head"><span class="t35-date" id="t35-date"></span><span class="t35-type" id="t35-type"></span><span class="t35-count" id="t35-count"></span></div>
<h4 class="t35-title" id="t35-title"></h4>
<p class="t35-what" id="t35-what"></p>
<p class="t35-claim"><b>Claim check:</b> <span class="t35-grade" id="t35-grade"></span> <span id="t35-claimtext"></span> <span class="t35-refs" id="t35-refs"></span></p>
<div class="t35-bar"><span id="t35-bar"></span></div>
</div>
<p class="t35-hint">Plays through the cases in date order. Pick a type, or click any case to read it; play resumes after a minute.</p>
<script type="application/json" id="t35-data">{re.sub(r"\[(?=\d)", "[ ", json.dumps(data, ensure_ascii=False))}</script>
</div>
<script src="../assets/js/tl36.js" defer></script>
'''
(REPO / "content/journal/live/tl36.html").write_text(out, encoding="utf-8")
print("written live/tl36.html,", len(EV), "events")
