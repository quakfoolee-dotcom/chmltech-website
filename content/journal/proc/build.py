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
  i35 Can a physics-informed neural network replace a CFD solver? (Issue 35;
      LIVE figure pinn; runs in models/pinn/, figures from figure-scripts/pinn_figs.py)
  i37 Where AI fits in process design: capability map and assurance gate (Draft V2.1, Dec 8 2026; renumbered from 35 at integration;
      model and gate in models/assurance/, figures from figure-scripts/assurance_figs.py)
  i38 From process description to PFD (Draft V5.1; renumbered from 36; package in models/pfdbench/, figures from figure-scripts/pfdbench_figs.py)
  i39 Coupled mass balances with and without code (Draft V2.1; renumbered from 37; package in models/mebbench/,
      figures from figure-scripts/mebbench_figs.py)
  i40 Energy balances and property data (Draft V2.3; renumbered from 38; package in models/enbench/,
      figures from figure-scripts/enbench_figs.py)
  i41 The smart manufacturing AI stack for SMEs: reference architecture and value map (Draft V1, Dec 13 2026; model in models/valuemap/, figures from figure-scripts/valuemap_figs.py). Paper 1 of the AI for smart manufacturing series.
  i42 Predictive maintenance when failures are rare (Draft V1, Dec 14 2026; model in models/pdm/,
      figures from figure-scripts/pdm_figs.py, data NASA C-MAPSS). Paper A2 of the AI for smart manufacturing series.
  i43 Visual inspection with few defects (Draft V1, Dec 14 2026; model in models/visinspect/,
      figures in figure-scripts/visinspect_figs.py)
  i44 Soft sensors when lab samples are few (Draft V3; model in models/softsensor/,
      figures from figure-scripts/softsensor_figs.py). Paper A4 of the AI for smart manufacturing series.
  i46 Bayesian optimization or designed experiments (Draft V3.1, renumbered from 45 because Issue 45
      is the model-families review in content/journal/modelfam/; model in models/recipeopt/, figures from
      figure-scripts/recipeopt_figs.py). Paper A5 of the AI for smart manufacturing series.
  i47 Cutting the demand charge at a small plant (Draft V2, Dec 22 2026; model and data (UCI 851,
      CC BY 4.0) in models/peakshave/, figures from figure-scripts/peakshave_figs.py). Paper A7 of the series (A6 is Issue 23).
  i48 Keeping plant AI alive (Draft V3, Dec 22 2026; model in models/lifecycle/, reads the A3 and A4
      result files; figures from figure-scripts/lifecycle_figs.py). Paper A8 of the series.
  i49 The forward deployed engineer: becoming and hiring one (published Dec 22 2026; data and script in
      models/fde/, figures from figure-scripts/fde_figs.py).
  i50 Do machine learning and pretrained models beat simple forecasts? (published Dec 22 2026; models/forecast/, forecast_figs.py). Paper B1.
  i51 What is a better forecast worth? (published Dec 22 2026; models/invforecast/, invforecast_figs.py). Paper B2.
  i52 Vehicle routing for a small delivery fleet (published Dec 22 2026; models/routing/, routing_figs.py). Paper B3.
  i53 How many options should a small manufacturer offer? (published Dec 22 2026; models/variety/, variety_figs.py). Paper B6.
  i54 Designing a lighter bracket with few simulations (published Dec 22 2026; models/bracket/, bracket_figs.py). Paper B5.
  i57 Packed bed pressure drop and inlet maldistribution (published Dec 23 2026; models/packedbed/, packedbed_figs.py)
  i58 Hydrogen leak in a vented enclosure (published Dec 23 2026; models/h2vent/, h2vent_figs.py)
  i63 Manifold flow distribution (published Dec 26 2026; models/manifold/, manifold_figs.py)
  i64 Mixing tee temperature swings (published Dec 26 2026; models/mixtee/, mixtee_figs.py)
  i65 Cyclone separator (published Dec 26 2026; models/cyclone/, cyclone_figs.py)
  i59 Bubble column gas holdup (published Dec 23 2026; models/bubblecol/, bubblecol_figs.py)
  i60 How strong is the evidence for physical AI? 41 published deployments (published Dec 23 2026; models/evidence/, evidence_figs.py)
  i61 Trained in simulation, tested elsewhere: a picking robot (published Dec 23 2026; models/simreal/, simreal_figs.py)
  i62 Fixed robot, mobile robot or leased humanoid? (published Dec 23 2026; models/robotpay/, robotpay_figs.py)
  i66 How fast can you add permanganate? CFD of hot spots in graphene oxide oxidation (published Dec 24 2026; models/gocfd/,
      gocfd_figs.py; LIVE figure gox)
  i67 From CFD to a digital twin: can one thermocouple find the hidden hot spot? (published Dec 24 2026; models/gocfdtwin/,
      gocfdtwin_figs.py; LIVE figure gtw)
Models and downloadable code in content/journal/proc/models/<name>/.
"""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "agentic"))
import jmark, build
spec = importlib.util.spec_from_file_location("opsbuild", os.path.join(HERE, "..", "ops", "build.py"))
ops = importlib.util.module_from_spec(spec); spec.loader.exec_module(ops)

PAPERS = ["paper_v106_i19", "paper_v106_i20", "paper_v106_i21", "paper_v106_i22", "paper_v106_i23", "paper_v106_i24", "paper_v106_i25", "paper_v106_i26", "paper_v106_i27", "paper_v106_i28", "paper_v106_i31", "paper_v106_i34", "paper_v106_i35", "paper_v106_i37", "paper_v106_i38", "paper_v106_i39", "paper_v106_i40", "paper_v106_i41", "paper_v106_i42", "paper_v106_i43", "paper_v106_i44", "paper_v106_i46", "paper_v106_i47", "paper_v106_i48", "paper_v106_i49", "paper_v106_i50", "paper_v106_i51", "paper_v106_i52", "paper_v106_i53", "paper_v106_i54", "paper_v106_i57", "paper_v106_i58", "paper_v106_i59", "paper_v106_i60", "paper_v106_i61", "paper_v106_i62", "paper_v106_i63", "paper_v106_i64", "paper_v106_i65", "paper_v106_i66", "paper_v106_i67"]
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
                 sections=sections, references=refs, corrections=getattr(mod, "CORRECTIONS", []), downloads=getattr(mod, "DOWNLOADS", []))
        d = {k: d[k] for k in ["slug", "volume", "issue", "published", "revised", "title", "short_title", "meta", "author",
                               "abstract", "keywords", "sections", "references", "corrections", "downloads"]}
        if mod.META.get("revision_note"): d["revision_note"] = mod.META["revision_note"]     # what a revised edition changed (V5.168)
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
