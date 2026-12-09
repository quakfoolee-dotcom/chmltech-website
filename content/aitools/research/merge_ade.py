"""Merge researched ADE records (batch_*.json) into content/aitools/source/ai_tools_V9.json.

Idempotent: removes earlier ADE additions (category "Agentic Development Environments", change "new", id >= T1039) first.
Internal fields (evidence_notes, agents_supported, not_found, candidate_alternative) are kept in
content/aitools/research/ade_2026-12.json, not in the catalogue.
"""
import json, os, sys, glob

ROOT = "/home/claude/chmltech-website"
SRC = os.path.join(ROOT, "content/aitools/source/ai_tools_V9.json")
RES_DIR = os.path.join(ROOT, "content/aitools/research")
CAT = "Agentic Development Environments"
FIRST_ID = 1039
FIELDS = ["id", "name", "vendor", "layer", "category", "secondary_categories", "description", "website", "pricing_model", "free_tier",
          "open_source", "license", "deployment", "price_text", "entry_price_usd_month", "pro_price_usd_month", "billing_period",
          "price_currency", "price_original", "unit_of_output", "cost_per_unit_usd", "cost_basis_note", "cost_comparable", "price_flag",
          "french_ui", "canada_data_residency", "canada_note", "canadian_vendor", "use_case_tags", "status", "badge", "status_note",
          "change", "v8_row", "checked_date", "pricing_source_url", "source_urls", "canada_evidence_urls", "confidence"]
# per-tool decisions made when merging (applied after the research record)
FIX = json.load(open(os.path.join(os.path.dirname(__file__), "fixes.json"))) if os.path.exists(os.path.join(os.path.dirname(__file__), "fixes.json")) else {}
DROP = set(FIX.pop("_drop", []))
SECONDARY_ADD = FIX.pop("_secondary_add", {})  # existing tool name -> add ADE as a secondary category

src = json.load(open(SRC, encoding="utf-8"))
src["tools"] = [r for r in src["tools"] if not (r["category"] == CAT and int(r["id"][1:]) >= FIRST_ID)]
for r in src["tools"]:
    sc = r.get("secondary_categories") or []
    if CAT in sc and r["name"] not in SECONDARY_ADD:
        r["secondary_categories"] = [c for c in sc if c != CAT]

batch = []
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "batch_[A-Z].json"))):
    batch += json.load(open(f))
research = {"checked": "2026-12", "records": batch}
os.makedirs(RES_DIR, exist_ok=True)
json.dump(research, open(os.path.join(RES_DIR, "ade_2026-12.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

nid = FIRST_ID
names = {r["name"].lower() for r in src["tools"]}
added = []
for b in batch:
    if b.get("not_found") or b["name"] in DROP:
        continue
    r = {k: b.get(k) for k in FIELDS}
    r.update(FIX.get(b["name"], {}))
    r["layer"], r["category"], r["change"], r["v8_row"] = "L3 Agents & Automation", CAT, "new", None
    r["checked_date"] = "2026-12"
    r["unit_of_output"] = "per seat per month"
    r["badge"] = r.get("badge") or ""
    r["price_currency"] = r.get("price_currency") or "USD"
    r["use_case_tags"] = r.get("use_case_tags") or ["Software Development"]
    r["secondary_categories"] = [c for c in (r.get("secondary_categories") or []) if c != CAT]
    r["status_note"] = r.get("status_note") or ""
    r["cost_basis_note"] = r.get("cost_basis_note") or ""
    r["canadian_vendor"] = bool(r.get("canadian_vendor"))
    assert r["name"].lower() not in names, ("duplicate", r["name"])
    assert r["website"] and r["website"].startswith("https://"), r["name"]
    assert len(r["description"] or "") <= 120, (r["name"], len(r["description"]))
    names.add(r["name"].lower())
    r["id"] = f"T{nid:04d}"
    nid += 1
    added.append(r)
src["tools"] += added
for r in src["tools"]:
    if r["name"] in SECONDARY_ADD:
        sc = r.get("secondary_categories") or []
        if CAT not in sc:
            r["secondary_categories"] = sc + [CAT]
src["count"] = len(src["tools"])
json.dump(src, open(SRC, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"added {len(added)}: " + ", ".join(r["name"] for r in added) + f"; total {src['count']}")
