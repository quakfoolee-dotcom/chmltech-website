"""Write and check Vol. 106, Issues 19-23 (process and operations papers under uncertainty, Nov 27 2026), Issue 24 (Nov 30 2026),
Issue 25 (Dec 1 2026), Issue 26 (Dec 2 2026), Issue 27 (Dec 5 2026), Issue 28 (Dec 5 2026), Issue 31 and Issue 34 (Dec 7 2026).

Usage: python3 -I content/journal/proc/build.py [paper_v106_i19 ...]
Reuses the operations builder (content/journal/ops/build.py: TEX equations, CODE listings, DOWNLOADS) and the agentic checks.
  i19 Critical spare parts            i20 Cost contingency by Monte Carlo     i21 Feed preheater under fouling
  i22 AI agent calculation benchmark  i23 Hybrid digital twins for fouling
  i24 CFD of a stirred reactor (V5.91; sets PUBLISHED = "2026-11-30", which overrides DATE)
  i25 AI surrogate models for CFD (V5.92; PUBLISHED = "2026-12-01"; LIVE = {fig id: live markup name} marks interactive figures)
  i26 Heat transfer in plain, dimple and half-pipe jackets: CFD against the correlations (PUBLISHED = "2026-12-02";
      LIVE figure jkt26; model in models/jacket/)
  i27 A flow solver in the browser: the lattice Boltzmann method behind the live CFD figures (PUBLISHED = "2026-12-05";
      LIVE figure lbm27; test harness in models/lbm/, figures from figure-scripts/lbm_figs.py)
  i28 Can an AI agent set up and run a CFD case? (PUBLISHED = "2026-12-05"; LIVE figure acf28; trial package in models/agentcfd/)
  i31 How fine does the mesh need to be? Accuracy against computing time (LIVE figure msh31; model in models/meshcost/,
      figures from figure-scripts/meshcost_figs.py)
  i34 Cavitation in a globe valve: CFD against the recovery-factor method (PUBLISHED = "2026-12-07"; LIVE figure vlv34;
      model in models/valve/, figures from figure-scripts/valve_figs.py)
  i35 Where AI fits in process design: capability map and assurance gate (PUBLISHED = "2026-12-07"; Draft V2, Dec 8 2026;
      model and gate in models/assurance/, figures from figure-scripts/assurance_figs.py)
  i38 Energy balances and property data (PUBLISHED = "2026-12-08"; Draft V2, Dec 8 2026; package in models/enbench/,
      figures from figure-scripts/enbench_figs.py)
  i37 Coupled mass balances with and without code (PUBLISHED = "2026-12-08"; Draft V2, Dec 8 2026; package in models/mebbench/,
      figures from figure-scripts/mebbench_figs.py)
  i36 From process description to PFD (PUBLISHED = "2026-12-07"; Draft V5, Dec 8 2026; package in models/pfdbench/,
      figures from figure-scripts/pfdbench_figs.py)
Models and downloadable code in content/journal/proc/models/<name>/.
"""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "agentic"))
import jmark, build
spec = importlib.util.spec_from_file_location("opsbuild", os.path.join(HERE, "..", "ops", "build.py"))
ops = importlib.util.module_from_spec(spec); spec.loader.exec_module(ops)

PAPERS = ["paper_v106_i19", "paper_v106_i20", "paper_v106_i21", "paper_v106_i22", "paper_v106_i23", "paper_v106_i24", "paper_v106_i25", "paper_v106_i26", "paper_v106_i27", "paper_v106_i28", "paper_v106_i31", "paper_v106_i34", "paper_v106_i35", "paper_v106_i36", "paper_v106_i37", "paper_v106_i38"]
DATE = "2026-11-27"
AUTHOR = dict(build.AUTHOR, division="Division of Clean Energy Technology Innovation")
ASSETS = os.path.join(HERE, "..", "..", "..", "assets", "journal", "code")


def main(names):
    ok = True
    for name in names:
        sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
        mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
        sections = ops.parse(mod.BODY, getattr(mod, "CODE", {}))
        live = getattr(mod, "LIVE", {})   # i25: interactive figures, markup content/journal/live/<name>.html
        for s in sections:
            for b in s["blocks"]:
                if "fig" in b and b["fig"]["id"] in live: b["fig"]["live"] = live[b["fig"]["id"]]
        refs = jmark.number_refs(sections, {k: {"text": t, "url": u} for k, (t, u) in mod.REFS.items()})
        pub = getattr(mod, "PUBLISHED", DATE)   # i24: per-paper date; i19-i23 keep DATE
        d = dict(slug=mod.SLUG, **mod.META, published=pub, revised=getattr(mod, "REVISED", pub),
                 author=dict(AUTHOR, division=getattr(mod, "DIVISION", AUTHOR["division"])), abstract=mod.ABSTRACT,
                 sections=sections, references=refs, corrections=getattr(mod, "CORRECTIONS", []), downloads=getattr(mod, "DOWNLOADS", []),
                 downloads_box=getattr(mod, "DOWNLOADS_BOX", {}))   # optional title / note / button wording for the download box
        d = {k: d[k] for k in ["slug", "volume", "issue", "published", "revised", "title", "short_title", "meta", "author",
                               "abstract", "keywords", "sections", "references", "corrections", "downloads", "downloads_box"]}
        for f in d["downloads"]:
            if not os.path.exists(os.path.join(ASSETS, f["file"])): raise SystemExit(f"missing download {f['file']}")
        json.dump(d, open(os.path.join(HERE, "..", mod.SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        w, errs = ops.check(d)
        cnt = lambda k: sum(1 for s in sections for b in s["blocks"] if k in b)
        print(f"{d['volume']}({d['issue']}) {mod.SLUG}: {w} words, {len(refs)} refs, {cnt('fig')} figs, {cnt('table')} tables, "
              f"{cnt('tex') + cnt('eq')} eqs, {cnt('code')} listings -> {'OK' if not errs else errs}")
        ok &= not errs
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1:] or PAPERS)
