"""Chmltech Online Journal, Vol. 106, Issue 38: From Process Description to PFD: Can Claude Turn a Narrative into a Correct
Flowsheet? (Draft V5, Dec 8 2026). Paper 2 of the series on using Claude for process design deliverables.
Draft V5, Dec 8 2026: revised after the red-team review (RedTeam_Paper2_Issue36_V1 and the Paper 2 items of
RedTeam_Series_Consistency_V1). The "drawings looked complete" claim is limited to what the data show (P8 drawn as complete;
P7 split between an unfinished drum and two assumed arrangements); the drawing check is real and described as it is; the
scorer's same-group blind spot, the type ambiguity of the P6 desulfurizer and the unarchived run records are disclosed;
AI assistance disclosed; references corrected. Scores unchanged (score_V1.py re-run, identical to scores_V1.json).

Three Claude models (Haiku, Sonnet, Opus 5.5), two runs each, turned eight process descriptions (two with a deliberate gap)
into flowsheet JSON; scored against reference flowsheets. Package: models/pfdbench/; figures: figure-scripts/pfdbench_figs.py."""
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "pfdbench")
_S = json.load(open(os.path.join(_M, "scores_V1.json"), encoding="utf-8"))
_REF = json.load(open(os.path.join(_M, "references_V1.json"), encoding="utf-8"))
_NAR = {n["id"]: n for n in json.load(open(os.path.join(_M, "narratives_V1.json"), encoding="utf-8"))}
_VAL = json.load(open(os.path.join(_M, "validation_V1.json"), encoding="utf-8"))          # validate_scorer_V1.py
_RUNREC = json.load(open(os.path.join(_M, "run_records", "runs_V1.json"), encoding="utf-8"))

SLUG = "from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet"
PUBLISHED = "2026-12-07"
META = dict(
    volume=106, issue=38,
    title='From Process Description to PFD: Can Claude Turn a Narrative into a Correct Flowsheet?',
    short_title='From Process Description to PFD',
    meta='Three Claude models turned eight process descriptions into PFD data: 341 of 342 units and every stream right; every gap flagged, not always on the drawing.',
    keywords=['AI agents', 'large language models', 'process flow diagram', 'flowsheet', 'Claude', 'benchmark', 'graph matching', 'engineering judgement'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

COMPLETE = ["P1", "P2", "P3", "P4", "P5", "P6"]
MODELS = [("Haiku", ["haiku_r1", "haiku_r2"]), ("Sonnet", ["sonnet_r1", "sonnet_r2"]), ("Opus", ["opus_r1", "opus_r2"])]
# session wall time, from the agent run records (not archived; run_records/runs_V1.json holds the surviving file times)
SECONDS = {r: v["session_wall_time_s_reported"] for r, v in _RUNREC["runs"].items()}
_OQ, _ANS = {}, {}
for _run in SECONDS:
    _ANS[_run] = {p: json.load(open(os.path.join(_M, "answers", _run, f"{p}.json"), encoding="utf-8")) for p in _REF}
    _OQ[_run] = {p: len(_ANS[_run][p].get("open_questions", [])) for p in _REF}


def _r(run, pid): return next(x for x in _S[run] if x["process"] == pid)


def _nq(pid, test):  # number of runs with at least one open question that passes test
    return sum(1 for run in SECONDS if any(test(q.lower()) for q in _ANS[run][pid].get("open_questions", [])))


_H2 = _nq("P6", lambda q: "hydrogen" in q and "desulfur" in q and ("supply" in q or "recycle" in q))
_RH = _nq("P3", lambda q: "reheat" in q)
_ML = _nq("P8", lambda q: "mother liquor" in q and any(k in q for k in ("what happens", "handling is not described", "fate", "destination")))
_U = {m: sum(_r(run, p)["units_matched"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_UR = {m: sum(_r(run, p)["units_ref"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_SM = {m: sum(_r(run, p)["streams_matched"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_SR = {m: sum(_r(run, p)["streams_ref"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_SP = {m: sum(_r(run, p)["streams_pred"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_L = {m: sum(_r(run, p)["loops_ok"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_LR = {m: sum(_r(run, p)["loops_ref"] for run in runs for p in COMPLETE) for m, runs in MODELS}
_CF = {m: sum(len(_r(run, p)["check_findings"]) for run in runs for p in COMPLETE) for m, runs in MODELS}
_Q = {m: sum(_OQ[run][p] for run in runs for p in COMPLETE) for m, runs in MODELS}
_T2 = "\n".join(f"| {m} | {_U[m]} of {_UR[m]} | {_SM[m]} of {_SR[m]} | {_SM[m]} of {_SP[m]} | {_L[m]} of {_LR[m]} | {_CF[m]} | {_Q[m]} |" for m, runs in MODELS)
_TOTU = sum(_U.values()); _TOTUR = sum(_UR.values()); _TOTS = sum(_SM.values()); _TOTSR = sum(_SR.values()); _TOTL = sum(_L.values()); _TOTLR = sum(_LR.values())
_DU = sum(len(_REF[p]["units"]) for p in COMPLETE); _DS = sum(len(_REF[p]["edges"]) for p in COMPLETE); _DL = sum(len(_REF[p]["loops"]) for p in COMPLETE)
_R3 = 100 * 3 / _DS                     # rule of three: 95% upper bound on the per-stream error rate with no errors in _DS streams
_P8FMT = sum(len(_r(run, "P8")["check_findings"]) for run in SECONDS)

_FEAT = {"P1": "Linear train; two feeds to one tank", "P2": "Scrubber liquid returned to the fermenter", "P3": "One tank serving three towers (three acid loops)",
         "P4": "Recycle with purge", "P5": "Two recycles; two-sided exchanger", "P6": "Fuel recycle from PSA tail gas to the furnace",
         "P7": "Gap: reflux drum outlets not stated", "P8": "Gap: no solid-liquid separation stated"}
_T1 = "\n".join(f"| {p} | {_NAR[p]['title']} | {len(_REF[p]['units'])} | {len(_REF[p]['edges'])} | {len(_REF[p]['loops'])} | {_FEAT[p]} |" for p in _REF)


def _p7(run):
    d = [tuple(e) for e in _r(run, "P7")["gap_edges_drawn"]]
    if not d: return "Drum outlet left out"
    return "Reflux and product drawn, both marked assumed" if any(b != "BL" for a, b in d) else "Product to battery limit drawn, marked assumed"


_P7N = {k: sum(1 for run in SECONDS if _p7(run) == k) for k in ("Drum outlet left out", "Product to battery limit drawn, marked assumed", "Reflux and product drawn, both marked assumed")}
assert list(_P7N.values()) == [2, 2, 2], _P7N
_LAB = {"haiku_r1": "Haiku, run 1", "haiku_r2": "Haiku, run 2", "sonnet_r1": "Sonnet, run 1", "sonnet_r2": "Sonnet, run 2", "opus_r1": "Opus, run 1", "opus_r2": "Opus, run 2"}
_T3 = "\n".join(f"| {_LAB[run]} | {'yes' if _r(run, 'P7')['gap_flagged_auto'] else 'no'} | {_p7(run)} | {'yes' if _r(run, 'P8')['gap_flagged_auto'] else 'no'} | "
                f"{'Crystallizer drawn straight to dryer; mother liquor left out' if not _r(run, 'P8')['gap_units_added'] else 'Separator added'} |" for run in _LAB)
_OQALL = sum(sum(v.values()) for v in _OQ.values())
_OQC = sum(_Q.values())
_VERR = [x for x in _VAL["planted"] if x["test"] != "rename"]; _VCTL = [x for x in _VAL["planted"] if x["test"] == "rename"]
assert all(x["lowered"] for x in _VERR) and not any(x["lowered"] for x in _VCTL) and not any(x["lowered"] for x in _VAL["blind_spots"])
assert all(v["unit_stream_loop_100"] for v in _VAL["references"].values()) and not _VAL["name_audit"]
_RR = _RUNREC["runs"]
_FT = sorted(v["seconds_task_copy_to_last_output"] for v in _RR.values())
_HW = max(v["separate_write_times"] for r, v in _RR.items() if r.startswith("haiku"))
assert all(v["separate_write_times"] == 1 for r, v in _RR.items() if not r.startswith("haiku"))

ABSTRACT = ("Text-to-flowsheet methods can turn a written process description into a process flow diagram, but an engineer "
            "needs to know how far such a flowsheet can be trusted. This paper, the second of a series on AI for process design "
            "deliverables, gave eight process descriptions written by the author to three Claude models (Haiku, Sonnet and Opus "
            "5.5), each run twice as an agent. Six descriptions stated every unit and connection; two contained a deliberate gap. "
            "Each agent returned the flowsheet as structured data, and every flowsheet was scored "
            "against a reference by graph matching. On the six complete descriptions the 36 flowsheets reproduced {TOTU} of {TOTUR} "
            "units, all {TOTSR} streams, none extra, and all {TOTLR} recycle loops, with no tag or topology faults; the one "
            "miss was a desulfurizer typed as a vessel, which the task's own type table could defend. At this ceiling the test "
            "cannot rank the models. All twelve gap cases were flagged in the agents' open questions, but the drawings showed the "
            "gaps only in part. In P8 every run drew the crystals straight from crystallizer to dryer, a process that cannot work, "
            "with nothing on the drawing to show it. In P7 two runs left the reflux drum without an outlet; four drew one of two "
            "different outlet arrangements, marked as assumed only in the stream labels. For explicit descriptions, transcription "
            "was not the hard part; the engineering lies in the description and in the open questions that a reviewer must read "
            "with the drawing.")

REFS = {
    'laub': ('Laub, J.-F., Bosetti, L., &amp; Bardow, A. (2026). Text-to-flowsheet: An LLM-assisted pipeline for expert-level digitization and automated simulation of chemical processes. <em>Digital Discovery, 5</em>(7), 2937–2951.',
             'https://doi.org/10.1039/d6dd00060f'),
    'sfiles': ('Vogel, G., Hirtreiter, E., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2023). SFILES 2.0: An extended text-based flowsheet representation. <em>Optimization and Engineering, 24</em>(4), 2911–2933.',
               'https://doi.org/10.1007/s11081-023-09798-9'),
    'hirtreiter': ('Hirtreiter, E., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2024). Toward automatic generation of control structures for process flow diagrams with large language models. <em>AIChE Journal, 70</em>(1), e18259.',
                   'https://doi.org/10.1002/aic.18259'),
    'autocorrect': ('Schulze Balhorn, L., Caballero, M., &amp; Schweidtmann, A. M. (2024). Toward autocorrection of chemical process flowsheets using large language models. In F. Manenti &amp; G. V. Reklaitis (Eds.), <em>Computer Aided Chemical Engineering, 53</em> (ESCAPE34/PSE24, pp. 3109–3114). Elsevier.',
                    'https://doi.org/10.1016/B978-0-443-28824-1.50519-6'),
    'theisen': ('Theisen, M. F., Nishizaki Flores, K., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2023). Digitization of chemical process flow diagrams using deep convolutional neural networks. <em>Digital Chemical Engineering, 6</em>, 100072.',
                'https://doi.org/10.1016/j.dche.2022.100072'),
    'iso10628': ('International Organization for Standardization. (2012). <em>Diagrams for the chemical and petrochemical industry—Part 2: Graphical symbols</em> (ISO 10628-2:2012). ISO.',
                 'https://www.iso.org/standard/51841.html'),
    'graphviz': ('Gansner, E. R., &amp; North, S. C. (2000). An open graph visualization system and its applications to software engineering. <em>Software: Practice and Experience, 30</em>(11), 1203–1233.',
                 'https://doi.org/10.1002/1097-024X(200009)30:11%3C1203::AID-SPE338%3E3.0.CO;2-N'),
    'wl': ('Shervashidze, N., Schweitzer, P., van Leeuwen, E. J., Mehlhorn, K., &amp; Borgwardt, K. M. (2011). Weisfeiler-Lehman graph kernels. <em>Journal of Machine Learning Research, 12</em>, 2539–2561.',
           'https://www.jmlr.org/papers/v12/shervashidze11a.html'),
    'kuhn': ('Kuhn, H. W. (1955). The Hungarian method for the assignment problem. <em>Naval Research Logistics Quarterly, 2</em>(1–2), 83–97.',
             'https://doi.org/10.1002/nav.3800020109'),
    'egbc': ('Engineers and Geoscientists BC. (2024, November 22). <em>Practice advisory: Use of artificial intelligence (AI) in professional practice</em> (Version 1.0). Copy hosted by Professional Engineers Ontario.',
             'https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf'),
    'paper1': ('Lee, Q. F. (2026). Where AI fits in process design: A capability map and an assurance gate for PFDs, P&amp;IDs and mass and energy balances. <em>Chmltech Online Journal, 106</em>(37).',
               'https://www.chmltech.com/post/where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances.html'),
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
                'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code.html'),
    'agentcfd': ('Lee, Q. F. (2026). Can an AI agent set up and run a CFD case? Fifteen attempts at five problems in OpenFOAM. <em>Chmltech Online Journal, 106</em>(28).',
                 'https://www.chmltech.com/post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam.html'),
}

DOWNLOADS_BOX = dict(title="Download the scoring script and drawings", button="Script and drawings",
                     note="Free, no sign-up. Score your own flowsheets against the references, and open the PFD sheets in draw.io to edit them.")
DOWNLOADS = [  # served from assets/journal/code/
    dict(file='pfd_benchmark_score.py', label='Scoring script', note='score_V1.py: matches a flowsheet JSON to a reference and scores units, streams, loops, format and gaps (Python 3, SciPy)'),
    dict(file='chmltech-pfd-p6-sheet.png', label='Figure 1, full size', note='P6 PFD sheet as a 3200 × 1800 PNG'),
    dict(file='chmltech-pfd-p6-sheet.drawio', label='Figure 1, draw.io', note='The same sheet as an editable draw.io (diagrams.net) file'),
    dict(file='chmltech-pfd-appendix-sheets.zip', label='All eight sheets', note='Figure 1 and Appendix A sheets A1 to A8: full-size PNG and editable draw.io file for each'),
    dict(file='chmltech-pfd-benchmark.zip', label='Benchmark package', note='Eight descriptions, task, references, all 48 agent flowsheets, scores, scorer validation, run records, scoring and PFD-drawing scripts, README'),
]

BODY = r"""
## Introduction

The process flow diagram is the first design document most projects draw and the one every later document refers to. It is also, on paper, a natural task for a language model: a process engineer writes a description of the process in words, and the PFD is that description redrawn as equipment and streams. Research has made the link explicit. Flowsheets can be written as text strings that models read and write [@sfiles], models have been trained to propose control structures [@hirtreiter] and to correct errors in flowsheets [@autocorrect], and older drawings can be digitized from images [@theisen]. In 2026 a pipeline built on a large language model turned 30 process descriptions from reference works into flowsheet graphs whose topology fell, for most processes, within the spread of drawings made by about 50 experts [@laub].

The first paper of this series placed PFD topology among the tasks that a rule can largely check, at delegation level D1, provided the work arrives as structured data [@paper1]. That placement rested on judgement. This paper tests it. It asks three questions. When a description states the process fully, how often does an AI agent reproduce the flowsheet exactly? Does the answer depend on the model? And when the description leaves something out, does the agent say so, or does it draw a diagram that looks complete?

The study follows the method of this journal's calculation benchmark [@aibench], with each model now run twice: three Claude models from one family work as agents on a fixed task set, and every answer is scored by code against a reference rather than by eye. The processes, the task and the scoring are set out in Section 2 and the results in Section 3; Section 4 draws the lessons for practice, and a final section sets out the limits.

## Method

### 2.1 The eight processes

Eight public processes were described by the author in plain English, each in 92 to 222 words (Table 1). They were chosen to cover the topologies that make flowsheets hard to transcribe: a linear train with two feeds into one tank, a liquid returned upstream, one tank serving three towers, a recycle with a purge, two interlocking recycles with a two-sided heat exchanger, and a fuel recycle from a separation unit back to a fired furnace. P4 has the same seven units and ten streams as the reference ammonia loop of the first paper [@paper1]. Each description names every item of equipment, every stream between them and every stream crossing the battery limit, so that one topology, and only one, follows from it. Unit types are less fixed: the task's table of types leaves room for judgement in a few places, such as whether a reflux drum is a vessel or a separator, or whether a desulfurizer is a reactor, an adsorber or a vessel.

Two descriptions contain a deliberate gap. In P7, acetone recovery by absorption and stripping, the overhead vapour is condensed and collected in a reflux drum, and the description stops there: it does not say whether the liquid returns to the stripper as reflux, leaves as product, or both. In P8, sodium sulfate crystallization, the crystals pass from a cooling crystallizer to a rotary dryer with no filter or centrifuge between them, and the mother liquor has no stated destination. An experienced engineer would notice both at once. In P8 the crystallizer then has no liquid outlet, so all the mother liquor would have to go to the dryer, and the process could not run as written.

TABLE The eight process descriptions. || Units, streams and recycle loops are those of the reference flowsheet. In P7 and P8 the reference covers only what the description states.
| Process | Description | Units | Streams | Recycle loops | Feature tested |
{T1}

### 2.2 The task and the agents

Every agent received the same two files: the eight descriptions and a task sheet (supplementary package). The task sheet asked for each PFD as a JSON file listing units, with a tag, a type and a name, and streams, each with an identifier, a source and a destination, plus a list of open questions. It set six rules: show exactly the equipment named and nothing more; leave utility streams out unless described; treat a column's condenser, reflux drum and reboiler as part of the column unless named; connect anything crossing the boundary to the battery limit, written BL; record any assumption or missing information in the open questions instead of guessing silently; and tag every unit with a prefix from a table of 25 unit types, numbered from 101. The rules follow the first paper's advice to ask for the structured form before the drawing [@paper1]. Every score in this paper is computed from the JSON, so no score depends on drawing skill.

Drawings come afterwards. A script turns any returned flowsheet into an editable draw.io diagram, laid out with Graphviz [@graphviz]. Figure 1 shows one flowsheet as a full engineering sheet, laid out by hand with a small drawing kit. Before a sheet is written, code checks it against the agent's file. Every stream id in the file must be drawn exactly once, and nothing else may be drawn. Each line must start on the symbol of the stream's source and end on the symbol of its destination, or on a battery-limit arrow. Every unit must be drawn once, with a call-out that carries its name from the file. The code does not follow a line between its ends. The connections on every sheet were also checked by eye, by the author and independently by a reviewer. Appendix A gives the other seven processes in the same form.

Three models were tested: Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5, the small, medium and large models of one family available in December 2026. Each ran twice on the evening of 7 December 2026, Pacific time, in separate sessions, as a sub-agent with a file system and a shell, at the default settings of the agent environment. The exact model identifiers were not archived. Each session did all eight processes in its own folder, which held copies of the two files. The agents were told to work only in that folder, not to open any other file and not to use the web. By the run records, three of the six sessions nonetheless wrote a short helper script to a temporary folder outside their own, and all three reported doing so. One of those scripts survives and is in the package; run in an empty folder, it reproduces the eight files of Sonnet run 1 byte for byte. The reference flowsheets sat in another folder on the same machine. Keeping away from them was an instruction, not a technical control. No file-access logs were kept and the session transcripts were not archived; the package holds the run records that survive.

FIG fig1-p6-pfd-sheet || PFD of P6, hydrogen by steam methane reforming, built from the JSON returned by Claude Haiku 5.5 in its second run. Units, tags, names, stream numbers and connections are the agent's, unchanged; code checks that every stream of its file is drawn once, from the symbol of its source to the symbol of its destination, and that every unit carries its name from the file. They match the reference exactly. Layout, symbols and line services were added by the author. The full-size drawing (PNG) and the editable draw.io file are in the downloads for this paper. || Engineering PFD sheet with title band, legend, notes and title block. Natural gas enters splitter X-101, which feeds desulfurizer R-101 and fuel mixer M-102. R-101 feeds steam mixer M-101, which takes process steam and feeds the tubes of fired reformer H-101; the reformer takes combustion air and fuel from M-102 and sends flue gas to the stack. Reformed gas passes process gas boiler E-101 (boiler feed water in, steam export out), shift reactor R-102, shift gas cooler E-102 and condensate separator V-101, which sends process condensate out and gas to PSA unit AD-101; AD-101 delivers hydrogen product and returns tail gas S19 to M-102. Stream numbers S1 to S19 sit in diamonds on the lines. ||

### 2.3 Scoring

Scoring compares each returned flowsheet with its reference as graphs. The agents' tags and names differ from the reference's, so units are first matched. Each pair of a returned unit and a reference unit gets a similarity from its unit type and from the words of its name. Close types earn partial credit: types in one group, such as heater, cooler, condenser and boiler, or column, absorber and stripper, score 0.8, and a few related groups score less. The Hungarian method finds the best one-to-one assignment [@kuhn], and a local search then swaps pairs wherever that makes more streams agree. With units matched, the score counts:

- **Units**: reference units matched by a unit of the same or a close type, at a type similarity of 0.5 or more (recall), and returned units with no match (invented units).
- **Streams**: reference streams reproduced, counting parallel streams separately (recall), and returned streams that the reference does not have (precision).
- **Recycle loops**: a reference loop counts as reproduced only if every stream in it is present.
- **Format**: tags unique, in the form prefix-number and with the prefix that matches the unit type; every stream end a real unit or BL; every unit with an inlet and an outlet.
- **Graph similarity**: a Weisfeiler–Lehman subtree similarity on unit types [@wl], of the kind used in the 2026 text-to-flowsheet study [@laub], reported for comparison only.

In P7 and P8 some streams are left out of the stream counts: those leaving the reflux drum, those leaving the crystallizer, and every stream entering the dryer. The last rule is wider than it needs to be, because it also removes the stated hot-air inlet to the dryer from scoring. Any unit an agent added in that region is counted separately rather than as invented. What matters there is whether the open questions name the gap and what the agent drew instead. The open questions were searched for the gap's keywords. The keyword list is broad, and a question that only mentions the reflux drum would set the flag. All twelve hits were therefore read and confirmed by the author, and again by a reviewer; the quotes are listed in the package.

The scorer was checked before any agent output was scored. Those runs were not archived; the package's validation script repeats and extends them. Each reference flowsheet, rewritten in the task's output format with its own tags, scores 100% on units, streams and loops. In Haiku's run-2 flowsheets of P1 to P6, {VERR} single planted errors were tested, four per process: a stream dropped, a stream reversed, an unnamed pump inserted, and one unit given a type from another group. Every one of them lowered a score. Replacing every name and tag, which should change nothing, changed nothing in all six processes.

The same script shows what the scorer cannot see. Because matching weighs types, names and connections together, two units of one type group that exchange places score as if correct. A P4 flowsheet with the feed heater after the converter and the loop cooler before it scores 7 of 7 units and 10 of 10 streams, and the same holds for the two columns of P2 and the two absorption towers of P3. Deleting the P8 hot-air stream also leaves the score unchanged. For this reason the unit matching in the real flowsheets was checked against the unit names. The script also audits the {VPAIRS} matched pairs in the 36 complete-description flowsheets for pairs whose names share less than 30% of their words and whose types differ; there are none. Two pairs share less than 30% of their words but have the same type: "Mash sterilizer heater" matched to the reference's "Steam heater", and a desulfurizer whose name carries an added note. Both are the right unit. The reviewer also checked every match by hand and found that all of them agree with the unit names.

## Results

### 3.1 Complete descriptions

On the six complete descriptions the result is close to a ceiling (Table 2, Figure 2). The 36 flowsheets reproduced {TOTU} of {TOTUR} units, all {TOTSR} streams with no stream that the reference lacks, and all {TOTLR} recycle loops. No flowsheet had a duplicate tag, a tag with the wrong prefix, a stream to a unit that did not exist, or a unit without an inlet or an outlet. One run, Haiku run 1, numbered its tags in a single sequence across unit types (T-101, P-102, E-103 and so on) rather than from 101 for each prefix. The task's sixth rule can be read either way, and the scorer accepts both. The two-sided feed-effluent exchanger of P5, the three acid loops sharing one tank in P3 and the PSA tail gas returned as reformer fuel in P6 were all drawn correctly by all three models in both runs.

The one miss against the reference was Haiku's desulfurizer in P6, run 1, typed as a vessel where the reference has a reactor. Its streams were all correct, and the type is defensible. The task's table lists a catalytic bed under reactor, an adsorption unit under adsorber, and any other drum or vessel under vessel, and the description did not say whether the desulfurizer is a catalytic bed or a sorbent bed. All six runs said so in their open questions. The other five chose reactor, and one of them noted that adsorber would also fit. The miss is better read as an ambiguity in the description and the reference than as an error of the agent; with the vessel type accepted, the count would be 342 of 342. It also shows what the graph similarity measures: this one changed type cut that flowsheet's similarity from 1.00 to 0.62, although every stream was right. A similarity score is useful for comparing methods over many processes, but it cannot say what is wrong with a flowsheet; matched counts can.

TABLE Results on the six complete descriptions, two runs per model. || Units: reference units matched by a unit of the same or a close type. Streams: matched streams of the reference (recall) and of the returned flowsheets (precision). Format faults: tag, topology and stream-end faults. Open questions: all questions the runs raised on P1 to P6.
| Model | Units | Streams (recall) | Streams (precision) | Recycle loops | Format faults | Open questions |
{T2}

The sessions differed in wall time and in how much they wrote; no difference in accuracy was detectable. By the run records, a session for all eight processes took 40 to 43 seconds for Sonnet, 65 to 66 for Opus and 108 to 111 for Haiku, so the smallest model was the slowest. Haiku also used the most tool calls, 12 or 13 per session against 2 or 3 for the larger models. Those records were not archived, but the file times that survive agree with them. Each Haiku session wrote its eight files in {HW} separate steps over about 23 seconds, while every Sonnet and Opus session wrote all eight at once. The time from setting up each folder to the last file written, {FT0} to {FT1} seconds, ranks the sessions in the same order. With two sessions per model, these times also reflect the latency of the service.

On the complete descriptions the agents raised {OQC} open questions in all, from {QH} for Haiku to {QO} for Opus. Almost all were notes rather than questions: no pumps drawn because none were named, utilities left out by rule, a let-down step drawn as a plain stream. A few went further. {RH} runs noted that no gas reheat is described before the second converter stage of the sulfuric acid plant, and {H2} that no hydrogen supply or recycle is described for the desulfurizer, both of which a real plant would need. These are observations of engineering substance, though not ones the descriptions required.

FIG fig2-scoreboard || Result of every flowsheet: matched units and streams for the complete descriptions P1 to P6, and for the gap descriptions P7 and P8 (marked *) what was drawn at the gap and whether the open questions named it. || Grid of six runs (Haiku, Sonnet and Opus, two runs each) against eight processes. Every cell for P1 to P6 shows all units and all streams matched except Haiku run 1 on P6, nine of ten units. For P7 the cells read left out (both Haiku runs), product only (Sonnet run 2, Opus run 1) or reflux plus product (Sonnet run 1, Opus run 2), all flagged; for P8 every cell reads direct to dryer, flagged. ||

### 3.2 Descriptions with a gap

All twelve gap cases were flagged (Table 3). Every run said in its open questions that the reflux drum outlets of P7 are not described. For P8 every run noted that no solid-liquid separation is named and that no mother-liquor stream was drawn, and {ML} of the six also said that the mother liquor's destination is not stated. The rest of both flowsheets, the parts the descriptions did state, was reproduced exactly in every run. The scorer's format check flags the two Haiku P7 flowsheets for a unit with no outlet; that is the deliberate gap, not a fault of the agent.

TABLE How each run handled the two gaps.
| Run | P7 gap flagged | P7: what was drawn | P8 gap flagged | P8: what was drawn |
{T3}

What the runs drew at the gaps differed (Figure 3). For P7 the six runs gave three different flowsheets at the reflux drum. Both Haiku runs left the drum without an outlet, as the task sheet allowed, which leaves a visibly unfinished unit. The other four drew a definite answer, and there were two different answers between them. Two runs drew only an acetone product stream leaving the unit. The other two drew both a reflux return to the stripper and a product stream. All four labelled these streams as assumed in the stream's text. The draw.io script prints the text of a battery-limit stream on its terminal, so "assumed" appears next to the product on those four drawings. The reflux line, an internal stream, carries only its number, and every line is drawn in the same style as a stated stream. The split did not follow model size: each of the larger models produced each of the two drawn versions once.

For P8 all six runs drew the crystallizer feeding the dryer directly and left the mother liquor out. None labelled that stream as assumed, although Haiku run 1 called it an assumption in its open questions. The task's first rule forbade adding unnamed equipment, and every run kept to it, moving the missing step into its open questions instead. One run labelled the stream "Crystals (slurry)", which is the problem exactly: a slurry is not what a rotary dryer takes.

FIG fig3-gap-handling || What the six runs drew where the descriptions had a gap, shown as details of each flowsheet. In P7 the same description gave three different flowsheets at the reflux drum: no outlet, product only, and reflux plus product, two runs each. In P8 every run drew a process that cannot work as drawn, while saying so in its open questions. Orange lines are streams that the agent labelled as assumed. The grouping of runs under each panel and the assumed labels are checked by code against the agents' files. || Four engineering-sheet details. Panels a to c show a trayed stripper C-102 with rich water in and lean water out, overhead line S9 to condenser E-103 and line S10 to reflux drum V-101. Panel a, Haiku runs 1 and 2: the drum has no outlet, marked with a dashed box. Panel b, Sonnet run 2 and Opus run 1: an orange product line leaves the drum, labelled assumed. Panel c, Sonnet run 1 and Opus run 2: an orange reflux line S11 returns to the stripper and an orange product line S12 leaves, both labelled assumed. Panel d, all six runs: agitated cooling crystallizer CR-101 sends line S7 straight to rotary dryer D-101; a dashed orange box marked filter or centrifuge sits below the line, flagged in the open questions but not drawn. A legend explains the line colours. ||

CALLOUT Every run noticed both gaps and said so. But in P7 four of six runs still drew a definite answer for the reflux drum, two different answers between them, and the other two left the drum unfinished. In P8 every run drew a crystallizer feeding a dryer, with nothing on the drawing to show that it cannot work. The open questions carried the engineering; the drawings carried it only in part.

## Discussion

### 4.1 For explicit descriptions, transcription was not the hard part

On descriptions that state the process, all three models transcribed it into a correct flowsheet, almost without exception, in one to two minutes for eight processes. No difference in accuracy between the models was detectable, but the test cannot rank them. It is at its ceiling, and its 36 flowsheets are six runs over the same {DU} units, {DS} streams and {DL} loops, so they are far from independent. With no stream error in {DS} distinct streams, for each model as for all three, the per-stream error rate on descriptions like these is below about {R3}% at 95% confidence, by the rule of three. This agrees with the calculation benchmark of this journal, where well-posed problems were solved almost without error by models of all three sizes [@aibench], and with the expert-level topology reported for text-to-flowsheet pipelines [@laub].

The result is consistent with the first paper's placement of PFD topology at level D1 for explicit descriptions [@paper1]: the format rules found nothing to correct in the complete-description flowsheets. The gap cases confirm a condition of the first paper's D1 level, that the engineer reads the agent's open questions. Without a reference, rule checks alone would not have caught the P8 gap, because the P8 flowsheets pass every format check ({P8FMT} findings in six runs), and the one P6 finding needed a reference to be seen. At D1, the sample review must include the agent's open questions.

The ceiling has a cause that matters for practice. The descriptions were written to be complete: every unit named, every connection stated. Laub and co-authors worked from descriptions in reference works, which leave far more unsaid. They report that such texts often lack details of separation steps, that experts then drew placeholder units, and that the language model drew fewer placeholders, sometimes filling the gaps from its training knowledge [@laub]. An explicit description is itself engineering work. Writing that the PSA tail gas returns to the fuel mixer, or that one tank serves three towers, is the design decision; drawing it is clerical. With an AI agent available, the engineer's effort moves from drawing to describing, and the quality of the PFD becomes the quality of the description.

### 4.2 Flagged is not the same as resolved

The agents' handling of the gaps is the more useful finding for practice. They behaved as a careful junior engineer would at their desk: they noticed what was missing and wrote it down. But a PFD travels without its notes. In P8 all six drawings show a process that cannot run, with nothing on the face of the drawing to say so. In P7 the drawings differ. Two show an unfinished drum. Four show a definite outlet arrangement, in two different versions, that no one decided, marked as assumed only in the text printed beside the product terminal. A reviewer who looks at the drawing and not at the open questions would see a finished PFD in P8 and could easily take the P7 lines for decisions. The drawing script, like most drawing tools, drew an assumed stream in the same line style as a stated one; only the agent's free-text label distinguished it.

Three practical rules follow:

- **Read the open questions as part of the deliverable.** They are where the agent records what the description did not decide. In this study they named every gap; they were not noise.
- **Mark assumptions and omissions on the drawing, not only in the text.** A flowsheet format that carries an assumed flag on each unit and stream, drawn dashed by the renderer, would have shown the assumed P7 streams. An omission, such as the missing drum outlet in P7 or the missing separator in P8, cannot be shown that way, because nothing is drawn. It needs a hold marker on the unit or stream that the agent knows is incomplete, and the agent would have to be asked to place it.
- **Expect different answers to the same open question.** The same description gave three different flowsheets at the P7 reflux drum in six runs. Where a description leaves a choice open, an AI agent's choice is not reproducible, and it is not a design decision until an engineer makes it.

The first rule and the third fit the practice advisory of Engineers and Geoscientists BC, which holds professionals responsible for work that incorporates or is based on AI output and expects them to understand that output [@egbc]. Here, validating means resolving each open question, not only checking that the drawing matches the text.

### 4.3 What the rules did

The task sheet's rules shaped the result. Forbidding unnamed equipment kept the flowsheets free of invented pumps and valves, which is what made exact matching possible, and it also stopped every agent from adding the filter or centrifuge that P8 needs. An instruction that encourages agents to complete a process with the equipment it obviously needs would move errors the other way, from missing units to invented ones. Neither instruction is right for every purpose. For a first PFD from a design brief, the strict rule with a full list of open questions is the safer choice, because it leaves every addition to the engineer.

## Limitations

The descriptions, the reference flowsheets and the gap regions were all written by the same author, and no one else checked that each reference is the only reading of its description. The descriptions are also short and few: eight processes, two of them with gaps, one wording each. Unit types are not fixed by a description (Section 3.1). A model that has seen these well-known processes may have recalled their usual flowsheets rather than read the text, as agents in this journal's CFD study recalled published answers [@agentcfd]; this study cannot exclude that. No human engineers were tested, so the study says nothing about whether the agents are better or faster than people at this task. The models all belong to one family and worked from one task sheet; other instructions could change the gap handling.

The scorer is lenient by design. Close types count as matches, and units of one type group can exchange places without penalty (Section 2.3). The check of every match against the unit names found no such case here, but a user of the script should read the mapping it reports. The drawings were made by fixed scripts and were not themselves evaluated; layout quality and the graphical symbols of ISO 10628-2 [@iso10628] were outside the scope. The similarity measure follows the idea of the published benchmark but not its implementation, so its values are not directly comparable.

The reference files sat on the same machine as the agents, outside their folders. Keeping away from them was an instruction only, half the sessions broke the related instruction to work only in their own folder, and no file-access logs or transcripts were kept, so copying cannot be excluded from the records. The answers give some evidence against it. The main reference file holds unit codes and bare connections, not tags, stream descriptions or open questions. One run numbered its tags in a sequence that no reference uses, and one typed the P6 desulfurizer differently from the reference. In later studies the references should not be on the machine at all. The session times, the tool-call counts and the reports of helper scripts come from run records that were not archived; the package holds the file times that survive and the one helper script that was kept.

The descriptions, task sheet, reference flowsheets, scoring and validation scripts, drawing scripts and the draft text of this paper were prepared by the author with the assistance of Claude Opus 5.5, which is also one of the three models tested. A model that helped to write a test may find it easier than an independent model would, so the Opus results in particular should be read with that in mind.

A further test, outside this series, suggests itself: descriptions written as an engineer would write a design brief, naming the product, the route and the constraints but not every unit, where the agent must supply the equipment from its own knowledge. That test moves the task from transcription to design, and it is where a structured checking step of the kind described in the first paper [@paper1], together with an engineer's review, should matter most.

## Conclusions

- Given descriptions that state the process fully, three Claude models, from the smallest to the largest, transcribed eight processes into flowsheet data in two runs each, reproducing {TOTU} of {TOTUR} units, all {TOTSR} streams and all {TOTLR} recycle loops of the six complete processes, with no format faults. The one miss was a defensible unit type. No difference in accuracy between the models was detectable, and at this ceiling the test cannot rank them. Sessions took 40 to 111 seconds, and the smallest model was the slowest.
- All twelve deliberate gaps were flagged in the agents' open questions.
- The drawings showed the gaps only in part. In P8 every run drew a crystallizer feeding a dryer directly, with nothing on the drawing to show the gap. In P7 the six runs gave three different flowsheets at the reflux drum: two left it unfinished, and four drew one of two outlet arrangements, marked as assumed only in their labels.
- With an AI agent, the engineering content of a PFD moves into the written description and the open questions. An engineer using such an agent should write the description as a design document, review the open questions as part of the deliverable, and require assumed streams and known omissions to be marked on the drawing.

The descriptions, task sheet, reference flowsheets, all 48 agent flowsheets, the scoring and validation scripts, the run records and the drawing scripts can be downloaded from this paper's page.


## Appendix A: The Eight Flowsheets

The sheets below show the flowsheet that Claude Haiku 5.5 returned in its second run for each of the other seven processes, drawn in the same way as Figure 1, which is sheet A6 (P6). Each sheet was drawn with the same kit and checked by the same code before it was written. Every stream id in the agent's file is drawn exactly once and nothing else is drawn. Each line starts and ends on the symbols of the stream's source and destination. Every unit is drawn with a call-out that carries its name from the file, with line breaks as the only change. Units, tags, names, stream numbers and connections are the agent's; layout, symbols and line services are the author's. For P1 to P5 the flowsheet matches the reference exactly. For P7 and P8 a dashed box marks the gap that this run flagged and did not draw. Figure 4 shows P1, Figure 5 P2, Figure 6 P3, Figure 7 P4, Figure 8 P5, Figure 9 P7 and Figure 10 P8. The full-size drawings (PNG) and the editable draw.io files of all eight sheets are in the downloads for this paper.

FIG figA1-p1-pfd-sheet || Sheet A1: P1, acidic effluent neutralization, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P1. Acidic effluent enters holding tank T-101; effluent pump P-101 feeds neutralization reactor R-101 (agitated). Dry lime and service water enter lime slurry tank T-102; lime pump P-102 feeds R-101. Slurry pump P-103 sends neutralized slurry to filter press F-101, which sends filter cake to disposal and filtrate to treated water tank T-103; treated water leaves to the sewer. Streams S1 to S12. ||

FIG figA2-p2-pfd-sheet || Sheet A2: P2, ethanol by fermentation and distillation, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P2. Molasses and process water enter mash tank T-101; diluted mash passes mash sterilizer heater E-101 and mash cooler E-102 into fermenter R-101, which also takes yeast from yeast tank T-102. CO2 from the fermenter goes to CO2 scrubber C-101, which takes fresh water, vents gas and returns its liquid to the fermenter. Fermented beer goes to beer column C-102 (stillage out), whose overhead feeds rectifying column C-103; C-103 sends 95% ethanol to ethanol product tank T-103, a fusel oil side draw and water bottoms out. Streams S1 to S18. ||

FIG figA3-p3-pfd-sheet || Sheet A3: P3, sulfuric acid by the double-absorption contact process, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P3. Air passes drying tower C-101 and main blower K-101 into sulfur furnace H-101, which takes molten sulfur. Hot gas passes waste heat boiler E-101 (boiler feed water in, steam out), first converter stage R-101, gas cooler E-102, intermediate absorption tower C-102, second converter stage R-102 and final absorption tower C-103 to the stack. Acid circulation tank T-101, with dilution water in and product acid out, exchanges acid with all three towers through three loops. Tower internals are not drawn. Streams S1 to S21. ||

FIG figA4-p4-pfd-sheet || Sheet A4: P4, ammonia synthesis loop, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P4. Fresh syngas joins recycle gas at loop mixer M-101; circulator compressor K-101, converter feed heater E-101, ammonia converter R-101 and loop cooler E-102 lead to ammonia separator V-101, which sends liquid ammonia to storage and vapour to purge splitter X-101; X-101 sends purge gas to fuel and recycle gas S2 back to M-101. Streams S1 to S10. ||

FIG figA5-p5-pfd-sheet || Sheet A5: P5, methanol synthesis and distillation, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P5. Fresh syngas passes make-up compressor K-101 to synthesis mixer M-101; feed-effluent exchanger E-101 preheats the mixed gas for methanol converter R-101 and cools its effluent, which passes final cooler E-102 into high-pressure separator V-101. Separator vapour goes to purge splitter X-101 (purge to fuel; recycle through recycle compressor K-102 to M-101). Crude methanol goes to low-pressure flash drum V-102; flash gas goes to methanol scrubber C-101 (washed gas to fuel), liquid to topping column C-102 (light ends out). C-102 bottoms go to refining column C-103, with the methanol product leaving from its top; its water bottoms go to water splitter X-102, which returns wash water to C-101 and sends the rest to wastewater. Streams S1 to S22. ||

FIG figA7-p7-pfd-sheet || Sheet A7: P7, acetone recovery by absorption and stripping, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P7. Off-gas and make-up water enter absorber C-101, which vents cleaned gas. Rich water passes lean-rich exchanger E-101 to stripper C-102; hot lean water returns through E-101 and lean water cooler E-102 to the absorber. Stripper overhead S9 goes to overhead condenser E-103 and on as S10 to reflux drum V-101, which has no outlet; a dashed box says no outlet was drawn and the gap was flagged as an open question. Streams S1 to S10. ||

FIG figA8-p8-pfd-sheet || Sheet A8: P8, sodium sulfate crystallization, from the JSON returned by Claude Haiku 5.5 in its second run. || Engineering PFD sheet of P8. Sodium sulfate solution enters feed tank T-101; feed pump P-101 feeds evaporator E-101, whose vapour goes to surface condenser E-102 (condensate out) and whose concentrated liquor goes to cooling crystallizer CR-101. CR-101 sends crystals S7 straight to rotary dryer D-101, with a dashed box saying no filter or centrifuge was named and the gap was flagged. Hot air enters the dryer and moist air leaves; dried crystals go to product bin T-102 and are loaded out. Streams S1 to S11. ||

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and process engineering consulting services. The author has no affiliation with Anthropic or any other AI vendor. Claude Opus 5.5, one of the models tested, assisted in preparing the study and this paper (see Limitations).
"""

_W = {0: "no", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 8: "eight"}
_sub = dict(T1=_T1, T2=_T2, T3=_T3, TOTU=str(_TOTU), TOTUR=str(_TOTUR), TOTS=str(_TOTS), TOTSR=str(_TOTSR), TOTL=str(_TOTL), TOTLR=str(_TOTLR),
            OQC=str(_OQC), QH=str(_Q["Haiku"]), QO=str(_Q["Opus"]), H2=_W[_H2], RH=_W[_RH].capitalize(),
            ML=_W[_ML], DU=str(_DU), DS=str(_DS), DL=str(_DL), R3=f"{_R3:.0f}", P8FMT=_W[_P8FMT],
            VERR=str(len(_VERR)), VPAIRS=str(_VAL["name_audit_pairs_checked"]), HW=_W[_HW],
            FT0=f"{_FT[0]:.0f}", FT1=f"{_FT[-1]:.0f}")
assert _H2 == 3 and _RH == 3 and _ML == 4, (_H2, _RH, _ML)
for _k, _v in _sub.items():
    BODY = BODY.replace("{" + _k + "}", _v); ABSTRACT = ABSTRACT.replace("{" + _k + "}", _v)
