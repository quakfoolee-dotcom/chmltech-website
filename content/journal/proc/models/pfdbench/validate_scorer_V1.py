"""Validation of score_V1.py (Vol. 106, Issue 36). V1.

Runs the unchanged scorer on deliberately altered flowsheets and reports what it catches and what it does not:
  1. each reference flowsheet, written in the task's output format with its own tags, must score 100%;
  2. single planted errors in Claude Haiku 5.5's run-2 flowsheets (P1-P6): a stream dropped, a stream reversed, an unnamed
     pump inserted into a stream, one unit given a type from another group; and, as a control that should change nothing,
     all names and tags replaced;
  3. known blind spots: two units of the same type group exchanging names and types (so that, for example, the heater
     sits after the converter), and in P8 the hot-air stream to the dryer deleted (it lies in the excluded gap region);
  4. a name audit of all 36 flowsheets of P1-P6: matched pairs whose names share fewer than 30% of their words and whose
     types differ, listed for reading by hand;
  5. the open questions that set the automatic gap flag in P7 and P8, for reading by hand.
Writes validation_V1.json. Usage: python validate_scorer_V1.py
"""
import copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import score_V1 as S

RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
COMPLETE = ["P1", "P2", "P3", "P4", "P5", "P6"]


def load(run, pid): return json.load(open(os.path.join(HERE, "answers", run, pid + ".json"), encoding="utf-8"))


def short(r):
    return dict(units=f"{r['units_matched']}/{r['units_ref']}", invented=len(r["invented_units"]),
                streams=f"{r['streams_matched']}/{r['streams_ref']} (pred {r['streams_pred']})",
                loops=f"{r['loops_ok']}/{r['loops_ref']}", wl=round(r["wl_similarity"], 3), findings=len(r["check_findings"]))


def perfect(r):
    return r["units_matched"] == r["units_ref"] and r["streams_matched"] == r["streams_ref"] == r["streams_pred"] \
        and r["loops_ok"] == r["loops_ref"] and not r["invented_units"] and not r["check_findings"]


out = {"references": {}, "planted": [], "blind_spots": [], "name_audit": [], "gap_flags": []}

# 1. references
for pid in S.REF:
    r = S.score_process(pid, S.reference_as_package(pid))
    out["references"][pid] = dict(short(r), unit_stream_loop_100=r["units_matched"] == r["units_ref"] and r["stream_recall"] == 1
                                  and r["stream_precision"] == 1 and r["loops_ok"] == r["loops_ref"])

# 2. planted errors
OTHER_GROUP = {"tank": "pump", "pump": "tank", "reactor": "tank", "column": "tank", "absorber": "tank", "mixer": "tank",
               "compressor": "tank", "heater": "tank", "cooler": "tank", "separator": "pump", "filter": "tank", "splitter": "tank"}


def internal(pk):
    return next(s for s in pk["streams"] if s["from"] != "BL" and s["to"] != "BL")


def drop(pk): s = internal(pk); pk["streams"].remove(s); return f"dropped {s['id']}"
def reverse(pk): s = internal(pk); s["from"], s["to"] = s["to"], s["from"]; return f"reversed {s['id']}"


def insert_pump(pk):
    s = internal(pk); pk["units"].append({"tag": "P-199", "type": "pump", "name": "Transfer pump"})
    pk["streams"].append({"id": "S199", "from": "P-199", "to": s["to"], "description": ""}); old = s["to"]; s["to"] = "P-199"
    return f"pump inserted in {s['id']} before {old}"


def wrong_type(pk):
    u = next(u for u in pk["units"] if u["type"] in OTHER_GROUP); old = u["type"]; u["type"] = OTHER_GROUP[old]
    return f"{u['tag']} typed {u['type']} instead of {old}"


def rename(pk):
    new, n = {}, {}
    for i, u in enumerate(pk["units"]):
        p = S.PREFIX[u["type"]]; n[p] = n.get(p, 500) + 1; new[u["tag"]] = f"{p}-{n[p]}"; u["name"] = f"Item {i + 1}"
    for u in pk["units"]: u["tag"] = new[u["tag"]]
    for s in pk["streams"]:
        s["from"] = new.get(s["from"], s["from"]); s["to"] = new.get(s["to"], s["to"])
    return "all names and tags replaced"


for pid in COMPLETE:
    base = S.score_process(pid, load("haiku_r2", pid))
    for f in (drop, reverse, insert_pump, wrong_type, rename):
        pk = copy.deepcopy(load("haiku_r2", pid)); what = f(pk); r = S.score_process(pid, pk)
        out["planted"].append(dict(process=pid, test=f.__name__, change=what, base=short(base), scored=short(r), lowered=not perfect(r)))


# 3. blind spots
def swap(pid, a, b):
    pk = copy.deepcopy(load("haiku_r2", pid)); U = {u["tag"]: u for u in pk["units"]}
    U[a]["name"], U[b]["name"] = U[b]["name"], U[a]["name"]; U[a]["type"], U[b]["type"] = U[b]["type"], U[a]["type"]
    r = S.score_process(pid, pk)
    return dict(process=pid, change=f"names and types of {a} and {b} exchanged ({U[b]['name']} / {U[a]['name']} placed in each other's position)",
                scored=short(r), lowered=not perfect(r))


out["blind_spots"] += [swap("P4", "E-101", "E-102"), swap("P2", "C-102", "C-103"), swap("P3", "C-102", "C-103")]
pk = load("haiku_r2", "P8"); hot = next(s for s in pk["streams"] if s["from"] == "BL" and "air" in s.get("description", "").lower())
pk["streams"].remove(hot); r = S.score_process("P8", pk)
out["blind_spots"].append(dict(process="P8", change=f"hot-air stream {hot['id']} to the dryer deleted", scored=short(r),
                               lowered=short(r)["streams"] != short(S.score_process("P8", load("haiku_r2", "P8")))["streams"]))

# 4. name audit
for run in RUNS:
    for pid in COMPLETE:
        pk = load(run, pid); pu = {u["tag"]: u for u in pk["units"]}; r = S.score_process(pid, pk)
        for p, ref in r["mapping"].items():
            t, nm = S.REF[pid]["units"][ref]
            j = S.namesim(pu[p]["name"], nm)
            if j < 0.3 and pu[p]["type"] != t:
                out["name_audit"].append(dict(run=run, process=pid, agent=f"{p} {pu[p]['type']} '{pu[p]['name']}'", reference=f"{t} '{nm}'", name_overlap=round(j, 2)))
out["name_audit_pairs_checked"] = sum(len(S.score_process(p, load(r, p))["mapping"]) for r in RUNS for p in COMPLETE)

# 5. gap flags
for run in RUNS:
    for pid in ("P7", "P8"):
        kw = S.REF[pid]["gap"]["keywords"]; pk = load(run, pid)
        hits = [q for q in pk.get("open_questions", []) if any(k in q.lower() for k in kw)]
        out["gap_flags"].append(dict(run=run, process=pid, flagged_auto=bool(hits), questions_with_keywords=hits))

json.dump(out, open(os.path.join(HERE, "validation_V1.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("references at 100% on units, streams and loops:", sum(v["unit_stream_loop_100"] for v in out["references"].values()), "of", len(out["references"]))
err = [x for x in out["planted"] if x["test"] != "rename"]; ctl = [x for x in out["planted"] if x["test"] == "rename"]
print("planted errors that lowered a score:", sum(x["lowered"] for x in err), "of", len(err))
print("control (all names and tags replaced) left the score unchanged:", sum(not x["lowered"] for x in ctl), "of", len(ctl))
for x in err:
    if not x["lowered"]: print("  not lowered:", x["process"], x["change"], x["scored"])
for x in out["blind_spots"]: print("blind spot:", x["process"], x["change"], "->", x["scored"], "lowered" if x["lowered"] else "NOT lowered")
print("name audit: pairs checked", out["name_audit_pairs_checked"], "; pairs listed for reading", len(out["name_audit"]))
for x in out["name_audit"]: print("  ", x)
print("gap flags set:", sum(x["flagged_auto"] for x in out["gap_flags"]), "of", len(out["gap_flags"]))
