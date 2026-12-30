"""Parse downloaded benchmark boards into content/llm/raw/{index,agentic,arena}.scores.json (schema: SPEC.md).

Usage: python3 content/llm/collect.py <download folder> <YYYY-MM-DD retrieved>
Download folder layout (plain page requests; the AA, Terminal-Bench and ARC pages with the header `RSC: 1`):
  aa/lb.rsc            artificialanalysis.ai/leaderboards/models      aa/coding.rsc  .../agents/coding-agents
  aam/<slug>.rsc       artificialanalysis.ai/models/<slug>   (output tokens, and scores of deprecated models). Needed only for models
                       that are new, changed or deprecated: token rows of a model whose Index score and cost are unchanged are
                       carried over with their own retrieved_date.
  epoch/eci.csv, epoch/z/*.csv   epoch.ai/data/eci_scores.csv and benchmark_data.zip (unzipped)
  vals/v.html          vals.ai/benchmarks/vals_index
  lb/{table,cost}.csv, lb/m.js   livebench.ai/data/<release>/ and the site's main script (model names, effort)
  vec/r.md             Vectara hallucination leaderboard README
  tb/t.rsc             tbench.ai          vend/vb3.js  the Vending-Bench 3 page script
  arc/a.rsc            arcprize.org/leaderboard
  arena/<config>.latest.parquet  Hugging Face lmarena-ai/leaderboard-dataset (plus arena_full.py for three boards)
Ask slowly: Artificial Analysis and Vals show a browser check after bursts of requests. Do not work around it.
Boards this script does not refresh (SWE-bench, OSWorld, tau-bench, ...) are carried over with their own retrieved_date.
"""
import csv, glob, html, json, os, re, statistics, sys

DL, TODAY = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw")
AA_VERSION = "v5.1.1"; LB_RELEASE = "20261216"; LB_FILES = "2026-12-30"  # LB_FILES: Last-Modified date of table.csv
P = lambda *a: os.path.join(DL, *a)
read = lambda *a: open(P(*a), encoding="utf-8", errors="ignore").read()
D = json.JSONDecoder()


def after(s, key, start=0):
    return D.raw_decode(s[s.index(key, start) + len(key):])[0]


def row(bench, model, score, unit, url, **k):
    r = dict(benchmark=bench, model_as_listed=model, developer=None, scaffold=None, setting=None, score=score, unit=unit, score_ci=None, rank=None,
             votes_or_n=None, cost_per_task_usd=None, cost_total_usd=None, result_date=None, self_reported=False, source_url=url,
             source_type="primary", retrieved_date=TODAY, notes=None)
    r.update(k); return r


def aa():
    out, url = [], "https://artificialanalysis.ai/leaderboards/models"
    lb = {m["name"]: m for m in after(read("aa", "lb.rsc"), '"initialModels":') if m.get("intelligenceIndex") is not None}
    pages = {}
    for f in sorted(glob.glob(P("aam", "*.rsc"))):
        s = open(f, encoding="utf-8").read()
        for m in re.finditer(r'\{"id":"[0-9a-f-]{36}"', s):
            try: o = D.raw_decode(s[m.start():])[0]
            except ValueError: continue
            if o.get("name") and o.get("intelligenceIndex") is not None and o.get("intelligenceIndexOutputTokensPerTask"):
                pages[o["name"]] = o
    I = f"Artificial Analysis Intelligence Index {AA_VERSION}"
    for n in list(lb) + [x for x in pages if x not in lb]:
        o, dep = lb.get(n), n not in lb
        p = pages.get(n)
        if o and p and abs(o["intelligenceIndex"] - p["intelligenceIndex"]) > 1e-9: raise SystemExit("AA mismatch " + n)
        u = "https://artificialanalysis.ai/models/" + p["release"]["slug"] if dep else url
        dev = p["creator"]["name"] if dep else o["modelCreatorName"]
        cost = p["intelligenceIndexCostPerTask"]["cost"]["total"] if dep else (o.get("intelligenceIndexCostPerTask") or None)
        note = "DEPRECATED ON AA: value from the model page. " if dep else ""
        k = dict(developer=dev, setting=(p or o).get("suffix"), result_date=f"2026-12 (Index {AA_VERSION})")
        out.append(row(I, n, (p if dep else o)["intelligenceIndex"], "index points", u, cost_per_task_usd=cost, notes=note + "Full-precision page data. cost = AA Cost per Task.", **k))
        t = (p if dep else o).get("intelligenceIndexTimePerTask")
        if t: out.append(row(I + " - Time per Task", n, t, "seconds", u, notes=note + "Page data in seconds.", **k))
        if p:
            q = p["intelligenceIndexOutputTokensPerTask"]
            out.append(row("Artificial Analysis output tokens per Index task", n, q["output"], "tokens", "https://artificialanalysis.ai/models/" + p["release"]["slug"],
                           notes=f"{note}Split as published: reasoning = {q.get('reasoning') or 0} tokens, answer = {q.get('answer') or 0} tokens.", **k))
    # Token rows of models whose page was not read this time: kept only while the Index score and cost are identical.
    TOK, prev = "Artificial Analysis output tokens per Index task", json.load(open(os.path.join(RAW, "index.scores.json"), encoding="utf-8"))
    was = {r["model_as_listed"]: (r["score"], r["cost_per_task_usd"]) for r in prev if r["benchmark"] == I}
    now = {r["model_as_listed"]: (r["score"], r["cost_per_task_usd"]) for r in out if r["benchmark"] == I}
    have = {r["model_as_listed"] for r in out if r["benchmark"] == TOK}
    for r in prev:
        n = r["model_as_listed"]
        if r["benchmark"] == TOK and n not in have:
            if n in now and now[n] == was.get(n): out.append(r)
            else: print("  AA token row dropped (page not read, or Index result changed):", n)
    s, seen = read("aa", "coding.rsc"), set()
    for m in re.finditer(r'\{"id":"[0-9a-f]{32}","isDefault"', s):
        o = D.raw_decode(s[m.start():])[0]
        if o["id"] in seen or o.get("indexScore") is None: continue
        seen.add(o["id"])
        eff = re.search(r"\((Max|Xhigh|High|Medium|Low|Minimal|Persistent)\b[^)]*\)", o["display"]["model"]); eff = eff.group(1).lower() if eff else None
        out.append(row("Artificial Analysis Coding Agent Index", o["display"]["model"], o["indexScore"], "fraction (0-1)", "https://artificialanalysis.ai/agents/coding-agents",
                       scaffold=o["display"]["agent"], setting=eff, cost_per_task_usd=o["mean"].get("costUsd") or None, developer=", ".join(x["name"] if isinstance(x, dict) else "?" for x in o["modelCreators"]),
                       notes=f'Listed as "{o["displayLabel"]}".' + (" isRouter: true, not a single model." if o.get("isRouter") else "") + (" Marked unavailable on AA." if o.get("isUnavailable") else "")))
    return out


def epoch():
    out = []
    for r in csv.DictReader(open(P("epoch", "eci.csv"), encoding="utf-8")):
        if r["date"] >= "2025-05-01" and r["eci"]:
            out.append(row("Epoch Capabilities Index (ECI)", r["Display name"], float(r["eci"]), "ECI points", "https://epoch.ai/data/eci_scores.csv", developer=r["Organization"],
                           score_ci=f"{r['eci_ci_low']} to {r['eci_ci_high']}", notes=f"Model release date {r['date']}; accessibility: {r['Model accessibility']}."))
    for f, b in (("frontiermath_tiers_1_3_v2", "FrontierMath Tiers 1-3 v2 (Epoch AI)"), ("frontiermath_tier_4_v2", "FrontierMath Tier 4 v2 (Epoch AI)"), ("gpqa_diamond", "GPQA Diamond (Epoch AI run)")):
        for r in csv.DictReader(open(P("epoch", "z", f + ".csv"), encoding="utf-8")):
            if (r["Release date"] or "9") < "2025-05-01" or not r["mean_score"]: continue
            st, rel, v = r["Started at"][:10], r["Release date"], r["Model version"]
            out.append(row(b, v, float(r["mean_score"]), "fraction (0-1)", "https://epoch.ai/data/benchmark_data.zip", developer=r["Organization"], setting=v.rsplit("_", 1)[1] if "_" in v else None,
                           score_ci=f"stderr {r['stderr']}" if r["stderr"] else None, result_date=st,
                           notes=f"Model release date {rel}. result_date = run start date." + (" Run started before the release date." if rel and st < rel else "")))
    return out


def vals():
    s = html.unescape(read("vals", "v.html"))
    un = lambda x: ({k: un(v) for k, v in x[1].items()} if isinstance(x[1], dict) else [un(y) for y in x[1]] if x[0] == 1 else x[1]) if isinstance(x, list) and len(x) == 2 and x[0] in (0, 1) else x
    v = un(after(s, '"benchmarkView":')); meta = v["metadata"]
    # The page does not print the effort level beside each score, so none is recorded.
    out = []
    for i, (n, r) in enumerate(sorted(v["tasks"]["overall"].items(), key=lambda t: -t[1]["accuracy"])):
        out.append(row(f"Vals Index v{meta['version']}", n, r["accuracy"], "%", "https://www.vals.ai/benchmarks/vals_index", score_ci=f"stderr {r['stderr']}", rank=i + 1,
                       cost_per_task_usd=r.get("cost_per_test") or None, setting=None, result_date=meta["updated"], notes="Model listed by Vals id. cost = Vals cost_per_test."))
    return out


def livebench():
    js = read("lb", "m.js"); out = []
    tab = list(csv.DictReader(open(P("lb", "table.csv")))); cost = {r["model"]: r for r in csv.DictReader(open(P("lb", "cost.csv")))}
    for r in tab:
        m = re.search('"' + re.escape(r["model"]) + r'":\{([^{}]*)\}', js); info = m.group(1) if m else ""
        g = lambda k: (re.search(k + r':"([^"]*)"', info) or [None, None])[1]
        c = cost.get(r["model"], {})
        for suite in ("long_agentic", "reasoning", "coding", "browser", "data_analysis", "research", "design"):
            if r[suite] == "": continue
            out.append(row("LiveBench 2.0 - " + suite, g("displayName") or r["model"], float(r[suite]), "mean task score (0-100)", f"https://livebench.ai/data/{LB_RELEASE}/table.csv",
                           developer=g("organization"), setting=g("effort"), votes_or_n=int(c["nq_" + suite]) if c.get("nq_" + suite) else None, cost_total_usd=float(c[suite]) if c.get(suite) else None,
                           result_date=f"{LB_FILES} (release {LB_RELEASE}, files Last-Modified {LB_FILES})", notes=f'LiveBench model id "{r["model"]}". cost_total_usd = cost.csv cell for this suite.'))
    return out


def vectara():
    out, s = [], read("vec", "r.md")
    import datetime
    dt = datetime.datetime.strptime(re.search(r"Last updated on (\w+ \d+, \d{4})", s).group(1), "%B %d, %Y").date().isoformat()
    for i, m in enumerate(re.finditer(r"^\|([^|]+)\|([\d.]+) %\|([\d.]+) %\|([\d.]+) %\|", s, re.M)):
        out.append(row("Vectara Hallucination Leaderboard (HHEM)", m[1].strip(), float(m[2]), "% hallucination rate (lower is better)",
                       "https://raw.githubusercontent.com/vectara/hallucination-leaderboard/main/README.md", rank=i + 1, result_date=dt, notes=f"Answer rate {m[4]} %."))
    return out


def tbench():
    s = read("tb", "t.rsc"); out = []
    i = s.index('"rows":[{"id"')
    for r in after(s, '"rows":', i):
        d, x = r["metadata"], r["metrics"]
        out.append(row("Terminal-Bench 4.1", d["model_display"]["label"], x["accuracy"], "% resolution rate", "https://www.tbench.ai/", developer=d["model_org"]["label"], scaffold=d["agent_display"]["label"],
                       setting=d.get("reasoning_effort"), score_ci=f"+/- {x['accuracy_ci95_half_width']} (95% CI)", rank=r["rank"], votes_or_n=x["n_trials"], cost_total_usd=x.get("total_cost_usd") or None,
                       result_date=d["date"], notes=f"Row created {r['created_at'][:10]}." + (" ROUTER, not a single model." if d.get("is_router") else "")))
    return out


def vending():
    s = read("vend", "vb3.js"); out = []
    runs = [m for b in re.findall(r"JSON\.parse\(`(.*?)`\)", s, re.S) if '"dailyValues"' in b for x in [json.loads(b)] for m in (x if isinstance(x, list) else [x])]
    eff = dict(re.findall(r'"([^"]+)":`(\w+)`', re.search(r'=\{("Claude Fable 5\.2":`max`.*?)\}', s).group(1)))
    for m in runs:
        # a run's score is its last daily business value; the board shows mean +/- sd/sqrt(n) (standard error)
        f = [r["dailyValues"][-1] for r in m["runs"]]; n = len(f); c = [r["cost"] for r in m["runs"] if r.get("cost")]
        out.append(row("Vending-Bench 3", m["name"], statistics.mean(f), "USD business value after 1 simulated year (mean across runs)", "https://andonlabs.com/evals/vending-bench-3", developer=m["lab"],
                       scaffold="Andon Labs Vending-Bench 3 harness (teams of two agents)", setting=eff.get(m["name"]), score_ci=f"+/- {statistics.stdev(f) / n ** .5} (SEM)", votes_or_n=n,
                       cost_per_task_usd=statistics.mean(c) if c else None, notes=f"Runs that went bankrupt: {sum(bool(r['bankrupt']) for r in m['runs'])} of {n}. Final values: {f}"))
    return out


def arc():
    s = read("arc", "a.rsc"); out = []
    for g in after(s, '"groups":', s.index("$L33") if "$L33" in s else 0):
        for r in g["rows"]:
            m = r["model"]
            if (m.get("modelReleaseDate") or "")[:10] < "2025-06": continue
            for ds, b in (("v1_Semi_Private", "ARC-AGI-1 (Semi-Private)"), ("v2_Semi_Private", "ARC-AGI-2 (Semi-Private)")):
                e = (r.get("evaluations") or {}).get(ds)
                if not isinstance(e, dict) or not e.get("display") or e.get("score") is None: continue
                out.append(row(b, m["displayName"], e["score"], "fraction (0-1)", "https://arcprize.org/leaderboard", developer=g["name"] and m["providerId"], scaffold="ARC-AGI Benchmarking harness", setting=r.get("effort"),
                               cost_per_task_usd=e.get("costPerTask") or None, result_date=m["modelReleaseDate"][:10], notes=(m.get("notes") or "") + (" rankingEligible=false" if m.get("rankingEligible") is False else "")))
    return out


def arena_agent():
    import pandas as pd
    d = pd.read_parquet(P("arena", "agent.latest.parquet")); d = d[d.category == "overall"]; d = d[d.leaderboard_publish_date == d.leaderboard_publish_date.max()]
    return [row("Arena Agent (aggregate)", r.model_name, float(r.score), "IPS score (fraction; net improvement vs baseline)", "https://arena.ai/leaderboard/agent", developer=r.organization,
                scaffold="Arena Agent Mode harness (arena.ai/agent)", score_ci=f"95% CI {r.score_ci_lower:.6f} to {r.score_ci_upper:.6f}", rank=int(r.rank), votes_or_n=int(r.session_count),
                result_date=str(r.leaderboard_publish_date)[:10], notes="From huggingface.co/datasets/lmarena-ai/leaderboard-dataset config 'agent', split 'latest'.") for r in d.itertuples()]


def save(name, new, drop=()):
    p = os.path.join(RAW, name); old = json.load(open(p, encoding="utf-8")); got = {r["benchmark"] for r in new}
    keep = [r for r in old if r["benchmark"] not in got and not any(r["benchmark"].startswith(x) for x in drop)]
    json.dump(new + keep, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(name, dict(Counter(r["benchmark"] for r in new)), "| carried over:", len(keep))


if __name__ == "__main__":
    save("index.scores.json", aa() + epoch() + vals() + livebench() + vectara(), drop=("Artificial Analysis", "Vals Index"))
    save("agentic.scores.json", tbench() + vending() + arc(), drop=("Vending-Bench 2",))
    save("arena.scores.json", arena_agent())
