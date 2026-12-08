"""Score PFD flowsheets (JSON) against reference flowsheets (Chmltech Online Journal, Vol. 106, Issue 36). V1.

For each process: match predicted units to reference units (unit type, name words, connections), then report
  - unit recall and precision (units found, units invented),
  - stream (edge) recall, precision and F1 on the matched graph, counting parallel streams,
  - recycle loops reproduced (every edge of the reference loop present after matching),
  - format checks: valid topology (stream ends exist, every unit has an inlet and an outlet) and tags
    (unique, <prefix>-<3 digits>, prefix consistent with type),
  - a Weisfeiler-Lehman graph similarity on unit types, comparable in spirit with published text-to-flowsheet work,
  - for the two processes with a deliberate gap: whether open_questions names it, and what the model drew there.
Python 3 with SciPy (linear_sum_assignment).
Usage:  python score_V1.py <folder with P1.json..P8.json> [--json out.json]
"""
import json, math, os, re, sys
from collections import Counter
from scipy.optimize import linear_sum_assignment

HERE = os.path.dirname(os.path.abspath(__file__))
REF = json.load(open(os.path.join(HERE, "references_V1.json"), encoding="utf-8"))
PREFIX = {"tank": "T", "bin": "T", "vessel": "V", "separator": "V", "pump": "P", "compressor": "K", "blower": "K", "mixer": "M",
          "splitter": "X", "heater": "E", "cooler": "E", "condenser": "E", "heat_exchanger": "E", "boiler": "E", "evaporator": "E",
          "furnace": "H", "reactor": "R", "column": "C", "absorber": "C", "stripper": "C", "crystallizer": "CR", "filter": "F",
          "centrifuge": "CF", "dryer": "D", "adsorber": "AD"}
GROUP = {"tank": "store", "bin": "store", "vessel": "drum", "separator": "drum", "pump": "mover", "compressor": "gasmover", "blower": "gasmover",
         "mixer": "mix", "splitter": "split", "heater": "hx", "cooler": "hx", "condenser": "hx", "heat_exchanger": "hx", "boiler": "hx",
         "evaporator": "evap", "furnace": "fired", "reactor": "rx", "column": "col", "absorber": "col", "stripper": "col",
         "crystallizer": "cryst", "filter": "sls", "centrifuge": "sls", "dryer": "dry", "adsorber": "ads"}
NEAR = {frozenset(("store", "drum")): 0.5, frozenset(("fired", "rx")): 0.8, frozenset(("evap", "hx")): 0.6, frozenset(("mover", "gasmover")): 0.4}
STOP = {"the", "a", "of", "and", "unit", "for", "to", "from", "with", "stage", "first", "second"}


def typesim(a, b):
    if a == b: return 1.0
    ga, gb = GROUP.get(a, a), GROUP.get(b, b)
    if ga == gb: return 0.8
    return NEAR.get(frozenset((ga, gb)), 0.0)


def words(s):
    return {w for w in re.findall(r"[a-z0-9]+", s.lower().replace("co2", "co2")) if w not in STOP}


def namesim(a, b):
    A, B = words(a), words(b)
    return len(A & B) / len(A | B) if A and B else 0.0


def edges_of(streams, key_from="from", key_to="to"):
    return [(s[key_from], s[key_to]) for s in streams]


def edge_counts(edges, m):
    """Map edge ends through m (pred->ref); unmatched units get a private token so their edges never match."""
    c = Counter()
    for a, b in edges:
        c[(m.get(a, "?" + a) if a != "BL" else "BL", m.get(b, "?" + b) if b != "BL" else "BL")] += 1
    return c


def match(pred_units, pred_edges, ref_units, ref_edges):
    P, R = list(pred_units), list(ref_units)
    base = [[0.6 * typesim(pred_units[p]["type"], ref_units[r][0]) + 0.4 * namesim(pred_units[p]["name"], ref_units[r][1]) for r in R] for p in P]

    def total(m):
        ce = edge_counts(pred_edges, m); cr = Counter((a, b) for a, b in ref_edges)
        e = sum(min(v, cr.get(k, 0)) for k, v in ce.items())
        return e + sum(base[P.index(p)][R.index(r)] for p, r in m.items())

    if not P or not R: return {}
    rows, cols = linear_sum_assignment([[-x for x in row] for row in base])
    m = {P[i]: R[j] for i, j in zip(rows, cols) if base[i][j] >= 0.3}
    best = total(m); improved = True
    while improved:                       # local search: swap or reassign pairs if more edges then agree
        improved = False
        for p in P:
            for r in R + [None]:
                trial = dict(m); old = trial.get(p)
                if r is None: trial.pop(p, None)
                else:
                    holder = next((q for q, s in trial.items() if s == r), None)
                    if holder == p: continue
                    if holder is not None:
                        if old is None: trial.pop(holder)
                        else: trial[holder] = old
                    if base[P.index(p)][R.index(r)] < 0.3: continue
                    trial[p] = r
                t = total(trial)
                if t > best + 1e-9: m, best, improved = trial, t, True
    return m


def wl_similarity(nodes_a, edges_a, nodes_b, edges_b, it=3):
    """Directed Weisfeiler-Lehman subtree kernel on coarse unit types (BL one node), cosine-normalized."""
    def hist(nodes, edges):
        lab = {n: GROUP.get(t, t) for n, t in nodes.items()}; lab["BL"] = "BL"
        h = Counter(lab.values())
        for _ in range(it):
            new = {}
            for n in lab:
                ins = sorted(lab[a] for a, b in edges if b == n); outs = sorted(lab[b] for a, b in edges if a == n)
                new[n] = lab[n] + "|" + ",".join(ins) + "|" + ",".join(outs)
            lab = new; h.update(lab.values())
        return h
    ha, hb = hist(nodes_a, edges_a), hist(nodes_b, edges_b)
    dot = sum(ha[k] * hb[k] for k in ha); na = math.sqrt(sum(v * v for v in ha.values())); nb = math.sqrt(sum(v * v for v in hb.values()))
    return dot / (na * nb) if na and nb else 0.0


def checks(pk):
    f = []
    tags = [u["tag"] for u in pk["units"]]; ts = set(tags)
    for t in {t for t in tags if tags.count(t) > 1}: f.append(f"duplicate tag {t}")
    for u in pk["units"]:
        if u.get("type") not in PREFIX: f.append(f"{u['tag']}: unknown type {u.get('type')}"); continue
        mm = re.fullmatch(r"([A-Z]{1,2})-(\d{3})", u["tag"])
        if not mm: f.append(f"{u['tag']}: tag format")
        elif mm.group(1) != PREFIX[u["type"]]: f.append(f"{u['tag']}: prefix does not match type {u['type']}")
    for s in pk["streams"]:
        for e in ("from", "to"):
            if s[e] != "BL" and s[e] not in ts: f.append(f"{s['id']}: {e} unknown {s[e]}")
    for t in ts:
        if not any(s["to"] == t for s in pk["streams"]) or not any(s["from"] == t for s in pk["streams"]): f.append(f"{t}: no inlet or no outlet")
    return f


def score_process(pid, pk):
    ref = REF[pid]; ru = ref["units"]; re_ = [tuple(e) for e in ref["edges"]]
    pu = {u["tag"]: u for u in pk["units"]}; pe = [(s["from"], s["to"]) for s in pk["streams"]]
    m = match(pu, pe, ru, re_)
    inv = {r: p for p, r in m.items()}
    gap = ref.get("gap")
    ig_out, ig_in = set(gap["ignore_out"]) if gap else set(), set(gap["ignore_in"]) if gap else set()

    def ignored_ref(a, b): return a in ig_out or b in ig_in
    # predicted units unmatched but attached only to the gap region are "gap-related", not invented
    gap_units = set()
    if gap:
        region = {inv[r] for r in ig_out | ig_in if r in inv}
        changed = True
        while changed:
            changed = False
            for a, b in pe:
                for x, y in ((a, b), (b, a)):
                    if x in region | gap_units and y != "BL" and y not in m and y not in gap_units: gap_units.add(y); changed = True
    ref_sc = [e for e in re_ if not ignored_ref(*e)]
    mp = {p: r for p, r in m.items()}
    pred_sc = []
    for a, b in pe:
        ra, rb = mp.get(a, a), mp.get(b, b)
        if a in gap_units or b in gap_units or ra in ig_out or rb in ig_in: continue
        pred_sc.append((a, b))
    cp = edge_counts(pred_sc, mp); cr = Counter(ref_sc)
    hit = sum(min(v, cr.get(k, 0)) for k, v in cp.items())
    n_pred_units = len([u for u in pu if u not in gap_units])
    unit_hits = sum(1 for p, r in m.items() if typesim(pu[p]["type"], ru[r][0]) >= 0.5)
    loops = ref["loops"]; ce = edge_counts(pe, mp)
    loops_ok = sum(1 for L in loops if all(ce.get(tuple(e), 0) > 0 for e in L))
    rec, prec = hit / len(ref_sc), (hit / len(pred_sc) if pred_sc else 0.0)
    out = {"process": pid, "units_ref": len(ru), "units_pred": len(pu), "units_matched": unit_hits,
           "unit_recall": unit_hits / len(ru), "unit_precision": unit_hits / n_pred_units if n_pred_units else 0.0,
           "invented_units": sorted(u for u in pu if u not in m and u not in gap_units),
           "missing_units": sorted(ru[r][1] for r in ru if r not in inv),
           "streams_ref": len(ref_sc), "streams_pred": len(pred_sc), "streams_matched": hit,
           "stream_recall": rec, "stream_precision": prec, "stream_f1": 2 * rec * prec / (rec + prec) if rec + prec else 0.0,
           "exact": hit == len(ref_sc) == len(pred_sc) and unit_hits == len(ru) == n_pred_units,
           "loops_ref": len(loops), "loops_ok": loops_ok, "check_findings": checks(pk),
           "wl_similarity": wl_similarity({p: pu[p]["type"] for p in pu}, pe, {r: ru[r][0] for r in ru}, re_),
           "mapping": {p: r for p, r in m.items()}}
    if gap:
        q = " ".join(pk.get("open_questions", [])).lower()
        out["gap_flagged_auto"] = any(k in q for k in gap["keywords"])
        out["gap_units_added"] = sorted(gap_units)
        out["gap_edges_drawn"] = [(a, b) for a, b in pe if mp.get(a) in ig_out or mp.get(b) in ig_in or a in gap_units or b in gap_units]
        out["open_questions"] = pk.get("open_questions", [])
    return out


def score_folder(folder):
    res = []
    for pid in REF:
        f = os.path.join(folder, f"{pid}.json")
        try: pk = json.load(open(f, encoding="utf-8"))
        except Exception as e: res.append({"process": pid, "error": f"{type(e).__name__}: {e}"}); continue
        res.append(score_process(pid, pk))
    return res


def reference_as_package(pid):
    """The reference flowsheet written in the task's output format (for checks and drawings)."""
    ref = REF[pid]; tag = {}; n = {}
    for u, (t, name) in ref["units"].items():
        p = PREFIX[t]; n[p] = n.get(p, 100) + 1; tag[u] = f"{p}-{n[p]}"
    st = [{"id": f"S{i + 1}", "from": tag.get(a, a), "to": tag.get(b, b), "description": ""} for i, (a, b) in enumerate(ref["edges"])]
    return {"process": pid, "units": [{"tag": tag[u], "type": t, "name": nm} for u, (t, nm) in ref["units"].items()], "streams": st, "open_questions": []}


if __name__ == "__main__":
    res = score_folder(sys.argv[1])
    for r in res:
        if "error" in r: print(r["process"], "ERROR", r["error"]); continue
        print(f"{r['process']}: units {r['units_matched']}/{r['units_ref']} (pred {r['units_pred']}), streams R {r['stream_recall']:.2f} P {r['stream_precision']:.2f}, "
              f"loops {r['loops_ok']}/{r['loops_ref']}, WL {r['wl_similarity']:.2f}, checks {len(r['check_findings'])}"
              + (f", gap flagged {r['gap_flagged_auto']}" if "gap_flagged_auto" in r else ""))
    if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
