"""Writes content/journal/<slug>.json for Vol. 106, Issue 31 from build31_text.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from build31_text import S, REFS as refs, ABSTRACT as abstract
SLUG = "mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai"
# Renumber references in order of first citation (SPEC.md), scanning the sections in reading order.
import re
CITE = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")
def texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("id", "alt"): yield from texts(v)
    elif isinstance(o, list):
        for v in o: yield from texts(v)
order = []
for s in texts(S):
    for m in CITE.finditer(s):
        for x in m.group(1).split(","):
            x = int(x)
            if x not in order: order.append(x)
assert sorted(order) == list(range(1, len(refs) + 1)), ("uncited or unknown reference", sorted(order))
new = {old: i + 1 for i, old in enumerate(order)}
def fix(o):
    if isinstance(o, str):
        return CITE.sub(lambda m: "[" + ", ".join(str(new[int(x)]) for x in m.group(1).split(",")) + "]", o)
    if isinstance(o, dict): return {k: (v if k in ("id", "alt") else fix(v)) for k, v in o.items()}
    if isinstance(o, list): return [fix(v) for v in o]
    return o
S = fix(S)
refs = [refs[old - 1] for old in order]

d = {
    "slug": SLUG, "volume": 106, "issue": 31, "published": "2026-12-05", "revised": "2026-12-05",
    "title": "Mighty Models, Terrible Teammates? A Review and Critique of Under-Informing in Multi-Agent AI",
    "short_title": "Review: Mighty Models, Terrible Teammates",
    "meta": "A critical review of Kaissis and Hölzl's study of under-informing in multi-agent AI: what the evidence shows, its limits, and handoff practices for firms.",
    "author": {"name": "Quak Foo Lee", "role": "Chief Technology Officer", "org": "Chmltech Ltd.",
               "division": "Division of Artificial Intelligence and Machine Learning", "location": "Vancouver, BC, Canada"},
    "abstract": abstract,
    "keywords": ["multi-agent AI", "AI agents", "agent handoff", "under-informing", "LLM evaluation",
                 "LLM-as-a-judge", "orchestration", "paper review"],
    "sections": S,
    "references": [{"text": t, "url": u} for t, u in refs],
    "corrections": [],
}
out = os.path.join(HERE, "..", SLUG + ".json")
json.dump(d, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", os.path.normpath(out))
