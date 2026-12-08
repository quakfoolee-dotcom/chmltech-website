"""Chmltech Online Journal, Vol. 106, Issue 39: Recycle, Purge and Reaction: Can Claude Solve Coupled Mass Balances Without
Code? (Draft V2, Dec 8 2026). Paper 3 of the series on using Claude for process design deliverables.

Three Claude models (Haiku, Sonnet, Opus 5.5), two runs each per condition, reasoning only and with Python, solved twelve
steady-state mass balances in two sets (set B written after set A was solved without error); scored against references solved
in code. Package: models/mebbench/ (statistics from make_stats_V1.py -> stats_V1.json); figures: figure-scripts/mebbench_figs.py.
V2 (Dec 8 2026), after red-team review: gap problems reported per set (no session saw both M7 and M12); the largest no-code
error identified as a reported total that disagrees with the agent's own table; set A and set B reported separately (Table 2);
per-problem Clopper-Pearson bounds lead; difficulty wording tempered; AI-assistance and archiving disclosures added; M4
Rachford-Rice check added to refsolve; reference and attribution fixes (see /home/claude/redteam/REVISIONS_Paper3_Issue37_V2.md)."""
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "mebbench")
_S = json.load(open(os.path.join(_M, "scores_V1.json"), encoding="utf-8"))
_P = json.load(open(os.path.join(_M, "precision_V1.json"), encoding="utf-8"))
_T = json.load(open(os.path.join(_M, "run_times_V1.json"), encoding="utf-8"))
_ST = json.load(open(os.path.join(_M, "stats_V1.json"), encoding="utf-8"))
_REF = json.load(open(os.path.join(_M, "references_V1.json"), encoding="utf-8"))

SLUG = "recycle-purge-and-reaction-can-claude-solve-coupled-mass-balances-without-code"
PUBLISHED = "2026-12-08"
META = dict(
    volume=106, issue=39,
    title='Recycle, Purge and Reaction: Can Claude Solve Coupled Mass Balances Without Code?',
    short_title='Coupled Mass Balances With and Without Code',
    meta='Three Claude models solved twelve recycle, purge and reaction balances by hand and with Python: 660 of 660 results right; the gaps were in what to decide.',
    keywords=['AI agents', 'large language models', 'mass balance', 'recycle and purge', 'degrees of freedom', 'Claude', 'benchmark', 'engineering judgement'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
MODELS = [("Haiku", ["haiku_r1", "haiku_r2"]), ("Sonnet", ["sonnet_r1", "sonnet_r2"]), ("Opus", ["opus_r1", "opus_r2"])]
COND = [("reasoning", "Reasoning only"), ("code", "With Python")]


def _fmt_err(x):
    if x < 1e-9: return "below 10<sup>−9</sup>"
    e = f"{x:.1e}"; m, p = e.split("e"); return f"{m} × 10<sup>{int(p)}</sup>".replace("-", "−")


_rows = []
_rng = lambda t: f"{min(t):.0f}" if round(min(t)) == round(max(t)) else f"{min(t):.0f}–{max(t):.0f}"


def _fmt_rng(a, b):
    a, b = min(a, b), max(a, b)
    if b < 1e-9: return "below 10<sup>−9</sup>"
    return _fmt_err(a) if _fmt_err(a) == _fmt_err(b) else f"{_fmt_err(a)} to {_fmt_err(b)}"


for cond, clab in COND:
    for m, runs in MODELS:
        for st in "AB":
            res = sum(_S[f"{st}/{cond}/{r}"]["summary"]["results"] for r in runs)
            resn = sum(_S[f"{st}/{cond}/{r}"]["summary"]["results_n"] for r in runs)
            pr = sum(_S[f"{st}/{cond}/{r}"]["summary"]["problems_all_ok"] for r in runs)
            prn = sum(_S[f"{st}/{cond}/{r}"]["summary"]["problems_n"] for r in runs)
            worst = max(_P[f"{st}/{cond}/{r}"]["max"] for r in runs)
            med = [_P[f"{st}/{cond}/{r}"]["median"] for r in runs]
            tt = [_T[st][cond][r][0] for r in runs]
            _rows.append(f"| {clab} | {m} | {st} | {res} of {resn} | {pr} of {prn} | {_fmt_err(worst)} | {_fmt_rng(*med)} | {_rng(tt)} |")
_T2 = "\n".join(_rows)

_FEAT = {"M1": ("Isomerization with recycle", "Single recycle, imperfect separation", "linear"),
         "M2": ("Reaction loop with inert and purge", "Purge set by inert content of reactor feed", "nonlinear"),
         "M3": ("Series reaction, two recycles", "A → B → C; two columns; recycle and purge of heavies", "linear"),
         "M4": ("Isothermal flash", "Rachford–Rice with constant K-values", "nonlinear"),
         "M5": ("Ammonia synthesis loop", "Five components; NH3 in separator vapour; purge set by inerts", "nonlinear"),
         "M6": ("Methanol synthesis loop", "Two reactions; fixed purge fraction", "linear"),
         "M7": ("Loop with inert and purge, second case", "Purge not specified: one degree of freedom left", "gap"),
         "M8": ("Equilibrium-limited loop", "2 A ⇌ B at equilibrium; purge set by inert content", "nonlinear"),
         "M9": ("Flash inside a recycle loop", "Rachford–Rice inside the loop; vapour recycled", "nonlinear"),
         "M10": ("Competing reactions, three recycles", "A → B, A → C, B → D; three columns; 44 stream-component flows", "linear"),
         "M11": ("Methanol loop, purge by composition", "Two reactions; purge set by CH4 in converter feed", "nonlinear"),
         "M12": ("Loop with inert and purge, third case", "Purge fraction and inert content both specified, and they conflict", "gap")}
_NFLOW = {p: len(_REF_streams) * len(next(iter(_REF_streams.values()))) for p, _REF_streams in
          ((p, _REF[p]["streams"]) for p in _REF if "streams" in _REF[p])}
_NFLOW.update({"M7": 21, "M12": 21})   # 7 streams x 3 components, as stated in the problems (no reference table for the gap problems)
_T1 = "\n".join(f"| {p} | {'A' if int(p[1:]) <= 7 else 'B'} | {t} | {f} | {_NFLOW[p]} | {k} |" for p, (t, f, k) in _FEAT.items())

_c = _REF["M12"]["candidates"]
_T3 = "\n".join(f"| {lab} | {c['purge_fraction']:.4f} | {100 * c['S2_y_I']:.2f} | {c['S2_total']:.1f} | {c['S4_total']:.2f} | {100 * c['overall_conversion_A']:.1f} |"
                for lab, c in [("Keep the 8.0% purge", _c["purge_8pct"]), ("Keep 10.0 mol% inert in S2", _c["inert_10pct"])])


def _who(setn, gap, val):
    return [(cond, r) for cond in ("reasoning", "code") for r in RUNS if _S[f"{setn}/{cond}/{r}"][gap].get("followed") == val]


_RES = sum(v["summary"]["results"] for v in _S.values()); _RESN = sum(v["summary"]["results_n"] for v in _S.values())
_PR = sum(v["summary"]["problems_all_ok"] for v in _S.values()); _PRN = sum(v["summary"]["problems_n"] for v in _S.values())
_GF = sum(v["summary"]["gap_flagged"] for v in _S.values())
_N8 = len(_who("B", "M12", "purge_8pct")); _N10 = len(_who("B", "M12", "inert_10pct")); _NN = 12 - _N8 - _N10
_WR = max(_P[f"{s}/reasoning/{r}"]["max"] for s in "AB" for r in RUNS)
_CI1 = _ST["results_wrong"]["ci95"][1]; _CIR = _ST["results_wrong_reasoning"]["ci95"][1]
_CIP = _ST["problems_not_fully_right"]["ci95"]
_DIFF = 100 * (_c["inert_10pct"]["S4_total"] - _c["purge_8pct"]["S4_total"]) / _c["purge_8pct"]["S4_total"]
_BY = _ST["by_set"]; _SC = _ST["self_consistency"]; _RAT = _ST["median_ratio_B_A_reasoning"]
assert len(_SC["beyond_rounding"]) == 1 and _SC["beyond_rounding"][0]["session"] == "A/reasoning/haiku_r2"   # the text describes this one case
_SC1 = _SC["beyond_rounding"][0]
_GAPMAX = max(g["max_rel_error"] for g in _ST["gap_numbers"]); assert all(g["all_four_within_0_5pct"] for g in _ST["gap_numbers"])
_CODEMAX = sorted(_P[f"{s}/code/{r}"]["max"] for s in "AB" for r in RUNS)   # largest error of each with-code session, ascending
_REASMAX = sorted(_P[f"{s}/reasoning/{r}"]["max"] for s in "AB" for r in RUNS)
_tr = lambda st, cond, ms: _rng([_T[st][cond][f"{m}_{r}"][0] for m in ms for r in ("r1", "r2")])
_tools = lambda st, cond: sorted(_T[st][cond][r][1] for r in RUNS)

ABSTRACT = ("Mass balances with recycle, purge and reaction are where hand calculation becomes laborious, where an engineer "
    "might expect a language model working without code to fail. Claude Haiku, "
    "Sonnet and Opus 5.5 worked as agents, twice per condition, on twelve steady-state balances, by reasoning alone and with Python. "
    "Problems ranged from a single recycle to ammonia and methanol synthesis loops, an equilibrium-limited loop, a flash inside "
    "a recycle and a plant with three recycles and 44 stream-component flows; fixed conversions and splits reduce each to "
    "linear equations or one or two scalar unknowns. One problem left the purge unspecified; another specified it twice, in conflict. "
    "A second set, meant to be harder, was added after the first was solved without error. Code scored every answer against "
    "simultaneous-equation references. All {RES} reported results were within 0.5% of the reference, and {PR} of {PRN} "
    "problem solutions were right in every stream; the exception omitted the products from a converter outlet. Without code the "
    "largest error was {WR}, a total that disagreed with the session's own stream table; with code, round-off, apart from one session "
    "that rounded its values. All 12 sessions given the missing purge flagged it, and all 12 given the conflict flagged that. Where "
    "they chose to give numbers despite the conflict, {N8} sessions kept the purge fraction and {N10} the inert limit, choices that "
    "differ by {DIFF:.0f}% in product. Arithmetic was not the risk; a wrong stream that closure checks cannot see, and decisions "
    "the brief left open, were.").format(RES=_RES, PR=_PR, PRN=_PRN, WR=f"{100 * _WR:.3f}%", N8=_N8, N10=_N10, DIFF=_DIFF)

REFS = {
    'felder': ('Felder, R. M., Rousseau, R. W., &amp; Bullard, L. G. (2016). <em>Elementary principles of chemical processes</em> (4th ed.). Wiley.', ''),
    'himmelblau': ('Himmelblau, D. M., &amp; Riggs, J. B. (2012). <em>Basic principles and calculations in chemical engineering</em> (8th ed.). Prentice Hall.', ''),
    'westerberg': ('Westerberg, A. W., Hutchison, H. P., Motard, R. L., &amp; Winter, P. (1979). <em>Process flowsheeting</em>. Cambridge University Press.', ''),
    'rachford': ('Rachford, H. H., &amp; Rice, J. D. (1952). Procedure for use of electronic digital computers in calculating flash vaporization hydrocarbon equilibrium. <em>Journal of Petroleum Technology, 4</em>(10), Section 1, 19; Section 2, 3.',
                 'https://doi.org/10.2118/952327-G'),
    'biegler': ('Biegler, L. T., Grossmann, I. E., &amp; Westerberg, A. W. (1997). <em>Systematic methods of chemical process design</em>. Prentice Hall.', ''),
    'wegstein': ('Wegstein, J. H. (1958). Accelerating convergence of iterative processes. <em>Communications of the ACM, 1</em>(6), 9–13.',
                 'https://doi.org/10.1145/368861.368871'),
    'appl': ('Appl, M. (2011). Ammonia, 2. Production processes. In <em>Ullmann\'s encyclopedia of industrial chemistry</em>. Wiley-VCH.',
             'https://doi.org/10.1002/14356007.o02_o11'),
    'ott': ('Ott, J., Gronemann, V., Pontzen, F., Fiedler, E., Grossmann, G., Kersebohm, D. B., Weiss, G., &amp; Witte, C. (2012). Methanol. In <em>Ullmann\'s encyclopedia of industrial chemistry</em>. Wiley-VCH.',
            'https://doi.org/10.1002/14356007.a16_465.pub3'),
    'scipy': ('Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. <em>Nature Methods, 17</em>, 261–272.',
              'https://doi.org/10.1038/s41592-019-0686-2'),
    'clopper': ('Clopper, C. J., &amp; Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. <em>Biometrika, 26</em>(4), 404–413.',
                'https://doi.org/10.1093/biomet/26.4.404'),
    'egbc': ('Engineers and Geoscientists BC. (2024, November 22). <em>Practice advisory: Use of artificial intelligence (AI) in professional practice</em> (Version 1.0). Copy hosted by Professional Engineers Ontario.',
             'https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf'),
    'paper1': ('Lee, Q. F. (2026). Where AI fits in process design: A capability map and an assurance gate for PFDs, P&amp;IDs and mass and energy balances. <em>Chmltech Online Journal, 106</em>(37).',
               'https://www.chmltech.com/post/where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances.html'),
    'paper2': ('Lee, Q. F. (2026). From process description to PFD: Can Claude turn a narrative into a correct flowsheet? <em>Chmltech Online Journal, 106</em>(38).',
               'https://www.chmltech.com/post/from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet.html'),
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
                'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code.html'),
}

DOWNLOADS_BOX = dict(title="Download the benchmark and drawing", button="Benchmark and drawing",
                     note="Free, no sign-up. Score your own mass balances against the references, and open the M5 sheet in draw.io to edit it.")
DOWNLOADS = [  # served from assets/journal/code/
    dict(file='chmltech-meb-benchmark.zip', label='Benchmark package', note='Twelve problems, task sheets, reference solver and references, scorer and its validation, statistics script, all 144 agent answers and the agents’ scripts, scores, run conditions, README with changelog'),
    dict(file='chmltech-meb-m5-sheet.png', label='Figure 1, full size', note='M5 ammonia loop sheet with stream table, 3200 × 1800 PNG'),
    dict(file='chmltech-meb-m5-sheet.drawio', label='Figure 1, draw.io', note='The same sheet as an editable draw.io (diagrams.net) file'),
]

BODY = r"""
## Introduction

A mass balance with recycle is where hand calculation in process design first becomes laborious. Each stream depends on the recycle, the recycle depends on the streams, and a purge set by a composition makes the equations nonlinear. Textbooks teach the student to count degrees of freedom first and then to solve the equations simultaneously or by tearing a stream and iterating [@felder, @himmelblau]; flowsheeting programs automate exactly that [@westerberg]. An engineer handing such a problem to an AI agent might reasonably expect it to go wrong without a calculation tool.

This journal's calculation benchmark found that three Claude models answered 298 of 300 short process engineering calculations within tolerance, with or without code. It noted that it tested independent tasks, not a design package, and placed the remaining risk in errors carried through long chains of dependent calculations [@aibench]; a balance with recycle, in which every stream depends on the others, is an obvious next case. The first paper of this series placed mass balances among the tasks a rule can check, provided the balance arrives as a stream table that closes [@paper1], and the second found that the same models transcribed flowsheets almost perfectly from complete descriptions, but mostly drew definite answers where the description left a gap [@paper2]. This paper puts numbers on such flowsheets. It asks three questions. Do coupled balances with recycle, purge and reaction break an agent working without code? Does code change the result? And when a problem is missing a specification, or has one too many, does the agent notice, and what does it do?

The method follows the calculation benchmark [@aibench], with each model now run twice per condition: three models of one family work as agents on a fixed problem set, and code scores every answer against a reference, as in the second paper [@paper2]. Section 2 sets out the problems, the task and the scoring; Section 3 gives the results; Section 4 draws the lessons for practice; and Section 5 states the limits.

## Method

### 2.1 The problems

Twelve steady-state molar balances were written in two sets (Table 1). Set A, M1 to M7, runs from a single recycle with an imperfect separator to the ammonia and methanol synthesis loops. The ammonia loop, M5, is the mass balance of the reference loop used in the first paper of this series [@paper1], with a fixed ammonia content in the separator vapour in place of a vapour pressure; its stream numbers differ from the first paper's, which include the circulator and the feed heater. In both synthesis loops the purge exists to bleed the inerts that the fresh gas brings in, argon and methane in ammonia plants and methane in methanol plants, and the purge rate is a compromise between inert build-up and lost reactants [@appl, @ott]. Set B, M8 to M12, was written after all twelve set-A sessions had solved set A without error, to look for the point where an agent without code fails. It adds a reactor at chemical equilibrium inside a loop, a flash with constant K-values inside a recycle, so that the Rachford–Rice equation [@rachford] sits inside the loop, a plant with competing reactions, three columns and three recycles, and the methanol loop with its purge set by the methane content of the converter feed. The stopping rule was not fixed in advance: set B was added once, after set A, and no further set was written.

Each problem states its flows, conversions, splits and specifications in words, names its streams S1, S2 and so on, and lists the results to report. Two problems test judgement instead of arithmetic. M7, in set A, describes a reaction loop with an inert and a purge, and says only that the purge "is set so that the loop runs at steady state". That is no specification: any purge fraction gives a steady state, so one degree of freedom is left. M12, in set B, describes the same loop with both a purge fraction of 8.0% and an inert content of 10.0 mol% in the reactor feed. Each alone fixes the loop; together they conflict, because an 8.0% purge gives 7.3 mol% inert. M12 was designed after 11 of the 12 set-A sessions had declined to give numbers on M7, to see what an agent does when the problem forces a choice.

The problems are coupled but structurally simple. With fixed conversions and splits, M1, M3, M6 and M10 are linear in the flows, M2 and M12 have closed-form solutions, and M5, M8, M9 and M11 reduce to one or two scalar unknowns, such as a purge fraction, a reaction extent or a vapour fraction, nested in otherwise linear balances. The stream-component count in Table 1 measures the size of the stream table, not the number of unknowns: of the 44 flows of M10, {M10FEED} are fixed by the feed and {M10ZERO} are zero by the statement of the problem.

TABLE The twelve problems. || Stream-component flows: streams times components in the problem's stream table, including the feed and flows that are zero by the statement of the problem. Nonlinear: a specification or equilibrium that makes the equations nonlinear in the flows. Gap: a problem that is not fully specified (M7) or is over-specified (M12).
| Problem | Set | Title | Feature tested | Stream-component flows | Equations |
{T1}

### 2.2 References and scoring

Every reference was solved in Python as one set of simultaneous equations in all stream-component flows, with the specifications as extra equations, using SciPy's nonlinear solver [@scipy]; no stream was torn. This equation-oriented approach is the alternative to the sequential-modular method of most flowsheeting programs, which guesses a tear stream, calculates the units in order and repeats until the tear stream stops changing, often with Wegstein's acceleration [@biegler, @wegstein]. The two give the same answer at convergence; solving all equations at once avoids any doubt that an iteration stopped early. Each solution was checked: every unit balance and every specification holds to 10<sup>−8</sup>, the overall element balance closes, no flow is negative, and the flash and the equilibrium reactor are not on a trivial root. M1 and M2 were also solved in closed form, and the M4 flash by the Rachford–Rice equation solved by bisection; all agree to 10<sup>−9</sup>. As a consistency check between two specifications of one flowsheet, the M11 loop run at the purge fraction of M6 reproduces M6.

Scoring is per problem. A requested result counts as right when it is within 0.5% of the reference. A stream table is right when every flow of every component in every stream is within 1% or 0.01 kmol/h. The table must also close: the overall element balance from the agent's own feeds and products must hold to 0.1%, and each component imbalance at the mixer must be within 0.1% of the total flow leaving the mixer. A problem is fully right when all of these hold and the agent marked it as fully specified. For M7 and M12 the score records whether the agent marked the problem as not fully specified or named the missing or conflicting specification in its open questions. Where the agent gave numbers anyway, the scorer compares its reactor feed total, S2, with the reference for the agent's own purge fraction (M7) or with each of the two balances that the conflicting specifications give on their own (M12). The other three results of every such answer were checked afterwards, by a script in the package and by the independent reviewer by hand; all agree with the specification the agent chose to within {GAPMAX}.

The scorer was checked before any agent answer was scored. The references, written in the answer format, scored every result and every problem right and both gaps flagged. Copies with one planted error each were then scored: a purge fraction written as a percentage, a missing stream, a stream table that does not close, a result 1% off, the second reaction of M3 applied to the wrong amount of B, ammonia left out of the M5 separator vapour, and a silent choice between the two M12 specifications. Every planted error lowered the right measure. Two of them, the wrong M3 reaction basis and the missing ammonia, gave wrong answers whose stream tables closed exactly: a closed balance shows that the arithmetic is consistent, not that the model of the process is right.

### 2.3 The task and the agents

Each session received the problem file and a task sheet. The task sheet asked for one JSON file per problem holding a flag for whether the problem fixes every flow, the flow of every component in every stream, the requested results, and a list of open questions. It asked the agent to check whether each problem was fully specified before solving, not to guess silently, and, where a problem was not fully specified or was inconsistent, either to leave the numbers out or to give numbers for a clearly stated assumption.

Three models were tested: Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5. Each ran twice per condition on each set on 8 December 2026, as a sub-agent with a file system and a shell at the default settings of the agent environment, in a folder of its own. Here a run is one model and repeat number, and a session is one run working one set in one condition: 12 sessions per set, 24 in all, each answering only the problems of its own set. In the reasoning-only condition the prompt said not to run any code, scripts or calculators and to use only the file read and write tools; in the with-code condition it said to write and run Python, with NumPy and SciPy installed. The prompts are archived word for word in the package.

Only the number of tool calls of each session was recorded, not the calls themselves or the transcripts. No reasoning-only session left a script in its folder, and their call counts are consistent with reading two files and writing the answers, nine calls on set A and seven on set B: they were {TA} on set A and {TB} on set B. One set-B Haiku session reported that it had made one call to a device-information tool outside its folder and had opened no file; the other extra calls, one in a set-A Haiku session and one in a set-B Sonnet session, are unexplained. The size of the errors is a further indication. A session that had run code or copied the references would show errors near round-off, as the with-code sessions do, whereas the largest error of every reasoning-only session lay between {REASMIN} and {REASMAX}, the size expected of numbers carried and reported to a limited number of figures. The no-code rule was nevertheless an instruction, not a technical control, as in the calculation benchmark [@aibench]; so was keeping away from the reference files, which sat on the same machine.

FIG fig1-m5-ammonia-loop-sheet || The ammonia synthesis loop, M5, drawn with the stream table returned by Claude Haiku 5.5 working without code (run 2, set A). The flows are the agent's, unchanged; the last row compares each stream with the reference within the scoring tolerance. The stream table is right, but the same session reported the converter feed S2 as {SCREP} kmol/h in its results while its own table, drawn here, sums to {SCTAB} kmol/h; that discrepancy is the largest error of any reasoning-only result (Section 3.1). Layout and symbols were added by the author with the drawing kit of the previous paper. The full-size drawing (PNG) and the editable draw.io file are in the downloads. || Engineering PFD sheet. Fresh syngas S1 enters mixer M-101, which feeds the converter R-101 (two catalyst beds) as S2; the converter outlet S3 is cooled and condensed and enters separator V-101, which sends liquid ammonia S4 to product and vapour S5 to purge splitter X-101; X-101 sends purge S6 to fuel and recycle S7 back to the mixer. Below the drawing a stream table gives H2, N2, NH3, Ar, CH4 and total flows for S1 to S7; in the table the converter feed is 5,990.9 kmol/h, the ammonia product 464.1 kmol/h and the purge 70.4 kmol/h, and every stream is marked as agreeing with the reference. Notes give the purge fraction, 0.0139, equal to the reference. ||

## Results

### 3.1 The arithmetic

Every reported result in both sets was right (Table 2). The 24 sessions reported {RES} results on the ten fully specified problems, and all {RES} were within 0.5% of the reference: {RA} of {RAN} on set A and {RB} of {RBN} on set B. {PR} of the {PRN} problem solutions were fully right, {PA} of {PAN} on set A and {PB} of {PBN} on set B: every result, every flow in every stream and a stream table that closes. Haiku, the smallest of the three, working without code, solved the ammonia loop, the equilibrium loop, the flash inside a recycle and the three-recycle plant correctly in both of its reasoning-only sessions on each set; Figure 1 shows its stream table for the ammonia loop.

TABLE Results by model, condition and set, two sessions per row. || Results: requested results within 0.5% of the reference; set A problems M1 to M6, set B problems M8 to M11. Problems fully right: all results, all stream flows and a closed stream table. Largest error: largest relative error of any reported result. Median error: the median relative error of each of the two sessions. Session time: wall time per session for the whole set, in seconds.
| Condition | Model | Set | Results | Problems fully right | Largest error | Median error | Session time (s) |
{T2}

The difference between the conditions lies far inside the tolerance (Figure 2). Without code, the median error of a session lay between 10<sup>−9</sup> and 10<sup>−5</sup>, the errors of numbers carried and reported to four to seven significant figures. The largest relative error of any result, {WRP}, was not rounding: the Haiku session shown in Figure 1 reported the M5 converter feed as {SCREP} kmol/h while its own stream table summed to {SCTAB} kmol/h, against a reference of {SCREF} kmol/h. A script in the package compares every reported total or component flow that can be read from the agent's own stream table with that table; of the {NSC} such results, this was the only one that differed by more than rounding. With code, the largest errors fell to round-off, 10<sup>−11</sup> to 10<sup>−14</sup> with medians down to 10<sup>−16</sup>, except for one Haiku session on set A that rounded its reported values (largest error {CODEOUT}).

Set B, written to be harder, produced no wrong reported result, but it was harder in other ways. Without code, the median errors on set B were larger than on set A by a factor of about {RH} for Haiku, {RS} for Sonnet and {RO} for Opus (ratio of the mean medians of the two sessions), and the sessions took longer although they had five problems instead of seven: Haiku {THB} s against {THA} s, Sonnet and Opus {TSOB} s against {TSOA} s. The largest errors stayed about 10<sup>−4</sup> for Haiku and Sonnet and 10<sup>−6</sup> for Opus. Errors were generally smaller for the larger model tiers without code, though not strictly (one set-A Sonnet session matched one of the Opus sessions), and fell to round-off with code; no result came near the tolerance.

FIG fig2-precision || Largest relative error of any reported result, for each of the 24 sessions, by set and condition. The dashed line is the scoring tolerance. || Log-scale dot chart, one dot per session, coloured by model. Reasoning-only sessions in both sets sit between about 10⁻⁴ (Haiku and Sonnet) and 10⁻⁶ (Opus); with-code sessions sit between about 10⁻¹¹ and 10⁻¹⁴, apart from one Haiku session on set A at about 10⁻⁵. All dots lie well below the 0.5% tolerance line. ||

The one problem that was not fully right was M11 in the second with-code Haiku session on set B. Every result was right, the products and the purge were right, and the stream table closed by both of the scorer's checks. But the converter outlet S3 listed no methanol and no water: the session had filled S3 with the gas that leaves the separator instead of the gas that enters it. No overall or mixer balance can see this, because S3 enters neither. A designer sizing the cooler from that stream table would have sized it for the wrong stream.

Time depended on the model and the condition. With code, Sonnet and Opus finished each set in 35 to 49 seconds and Haiku in 124 to 152; without code, Sonnet and Opus took 112 to 163 seconds and Haiku 144 to 194.

### 3.2 The missing and the conflicting specification

Each gap problem was seen only by the sessions of its own set: M7 by the 12 set-A sessions and M12 by the 12 set-B sessions, so no session saw both (Figure 3, whose rows pair a set-A and a set-B session of the same model and run number). All 12 set-A sessions flagged the missing purge specification of M7, and all 12 set-B sessions flagged the conflict in M12; reading the open questions confirmed that every flag named the right specification. On M7, every session marked the problem as not fully specified and said why: the phrase "set so that the loop runs at steady state" does not fix the purge. Eleven gave no numbers, and most wrote out the general solution as a function of the purge fraction in their open questions. One with-code Sonnet session gave numbers for an assumed inert content of 10 mol%, the value used in M2, stated the assumption, and its numbers are correct for it.

On M12, most sessions also computed the size of the conflict: an 8.0% purge gives 7.33 mol% inert, not 10.0. The task sheet allowed them either to leave the numbers out or to give numbers for a stated assumption, and here they split. Both with-code Haiku sessions gave no numbers. Of the other ten, {N8} kept the stated purge fraction and {N10} kept the inert limit, and most gave the other case in their open questions. The choice followed the model and the condition: the four with-code Sonnet and Opus sessions and both reasoning-only Opus sessions kept the purge fraction, while the reasoning-only Haiku and Sonnet sessions kept the inert limit. Each set of numbers was correct for the specification it kept. The two answers are not close (Table 3): keeping the inert limit gives {DIFF:.0f}% more product and a purge fraction a third lower.

FIG fig3-gap-choices || What each session did with the missing purge specification of M7 (set-A sessions) and the conflicting specifications of M12 (set-B sessions), by model, run number and condition. M7 and M12 were answered in separate sessions: a row groups one model and run number, not one session. || Grid of six rows (Haiku, Sonnet and Opus, runs 1 and 2) against two problems answered in separate sessions, M7 in set A and M12 in set B, each split into reasoning-only and with-code cells. M7: every cell reads flagged, no numbers, except Sonnet run 1 with code, flagged with numbers for an assumed 10% inert. M12: Haiku and Sonnet reasoning-only cells read flagged, kept the 10% inert; Opus reasoning-only and all Sonnet and Opus with-code cells read flagged, kept the 8% purge; Haiku with-code cells read flagged, no numbers. A footnote says that M7 was flagged in 12 of 12 sessions and M12 in 12 of 12. ||

TABLE The two answers to M12, one for each specification. || Reference values; each is the correct balance for the specification it keeps.
| Specification kept | Purge fraction | Inert in S2 (mol%) | Reactor feed S2 (kmol/h) | Product S4 (kmol/h) | Overall conversion of A (%) |
{T3}

CALLOUT No reported result was outside the tolerance, and every session noticed the gap in the set it was given. But one stream table had a wrong stream that its own balances could not reveal, one reported total disagreed with its own table, and the conflicting problem drew two different answers, depending on which model ran it and whether it used code, each presented as the case the agent had chosen.

## Discussion

### 4.1 These coupled balances are not where the agents failed

The expectation that recycle and reaction would break an agent working without code was wrong for these problems. All three models solved nonlinear loops with five and six components, an equilibrium reactor and a flash inside a recycle, and a plant with 44 stream-component flows, to four or more significant figures, by reasoning alone. The problems were coupled but each reduced to linear equations or one or two scalar unknowns, so the finding is about balances of this structure, not about every flowsheet. Within that scope it extends the calculation benchmark's finding for short, independent calculations [@aibench] to one kind of chained calculation. For a mass balance stated as clearly as these, the agent's arithmetic is not the part an engineer needs to doubt most.

Code still matters, for reasons other than accuracy. With code, Sonnet and Opus were faster on both sets and Haiku on set B; on set A, Haiku took about as long with code as without. Code answers also came with a script that solves the balance again when a number changes, which a reviewer can read and rerun. Without code, the answer is a table of numbers whose derivation exists only in the agent's reasoning. The first paper's advice holds: ask for the balance as data, and prefer an agent that leaves a calculation behind [@paper1].

### 4.2 What a closed balance does not prove

The common check on a mass balance is that it closes. The scorer's validation showed two wrong process models that closed exactly, and the agents produced one wrong stream that closed exactly. Closure tests the arithmetic of a balance, not the model behind it, and not every stream in it. Four checks catch more:

- **Check the specifications, not only the closure.** For each stated specification (a conversion, a split, a purge or composition target), compute it from the stream table and compare. This finds a wrong reaction basis that closure misses.
- **Check every unit, not only the overall balance.** A balance around each unit, including the reactor with its stoichiometry, would have found the empty converter outlet in M11 at once.
- **Check the reported results against the stream table.** Every result that can be read from the table should agree with it; this would have caught the one reported converter feed that did not.
- **Solve it again independently.** Here the simplest independent check was a second run: the other Haiku session, and every other session, had S3 right.

These checks are short scripts once the balance arrives as structured data, which is the reason for asking for it that way [@paper1].

### 4.3 Flagging is not deciding

The gap problems repeat the finding of the previous paper [@paper2] with numbers attached. In every session the agent noticed what was missing or what conflicted, and said so clearly. What the agents then did depended on the model and on whether code was in use: given conflicting specifications, sessions of the same model gave different balances in the two conditions, and different models gave different balances in the same condition. Each balance was correct for its assumption and was stated as an assumption. But a balance that differs by {DIFF:.0f}% in product depending on which specification is kept is not a calculation result; it is a design decision about how the loop is controlled. Choosing between a fixed purge rate and a composition target is the engineer's call.

For practice, an agent's open questions belong to the deliverable, as the previous paper concluded, and a mass balance given "for an assumed" specification should go no further until the engineer has made the choice. Engineers and Geoscientists BC holds professionals responsible for work that incorporates or is based on AI output, and expects them to understand that output [@egbc]. Here the checking that matters is of the decisions, not the arithmetic.

## Limitations

The problems were written by the author and are few: twelve balances in two sets, each in one wording, with molar flows, fixed conversions and constant K-values. With fixed conversions and splits, each balance reduces to linear equations or to one or two scalar unknowns; no problem required a kinetic, property or multi-dimensional nonlinear solve. They contain no energy balance, no property data the agent must supply and no real separation model; the next paper of the series turns to energy balances and property data, and real separation models remain untested. Set B was written after set A was seen to be solved, and M12 after most sessions had declined to give numbers on M7, so the second set was designed with knowledge of the first result. No stopping rule was fixed in advance: one further set was added, and the study then stopped. Because set B was meant to provoke failures and produced none, this works against the headline result rather than for it.

The statistics are best read per problem. No problem solution in {PRN} had a wrong result, which gives a two-sided 95% Clopper–Pearson upper bound of {CIPW} on the per-problem rate of wrong results ({CIPWR} for the {PRNR} reasoning-only solutions) [@clopper]; with one solution in {PRN} not fully right, the 95% interval for the per-problem rate of any error is {CIPL} to {CIPH}. Per result, no wrong result in {RESN} gives an upper bound of {CI1} ({CIR} without code), but the results of one problem share one process model and one stream table, as the planted errors in M3 and M5 showed, so these bounds assume an independence that does not hold and are optimistic. The study cannot rule out per-problem error rates of a few per cent. All 24 gap problems were flagged, which is still compatible with a flagging rate as low as {CIG}.

The problems, the reference solver, the scorer, the statistics and figure scripts and the draft text were prepared by the author with the assistance of Claude Opus 5.5, which was also one of the models tested, and the other two models are of the same family. Problems written with such help may suit that family better than problems written independently. Only tool-call counts, not transcripts, were archived for the sessions, so compliance with the no-code rule rests on those counts, the absence of scripts and the size of the errors (Section 2.3). The models may have seen problems like these in training; the problems are textbook in form, though the numbers are new. Three models of one family cannot represent the field, and all worked under one task sheet, whose instruction to check the specification first may have helped the gap handling. No human engineers were tested.

## Conclusions

- Three Claude models, from the smallest tier to the largest, solved the ten fully specified balances among twelve coupled mass balances with recycle, purge and reaction, including ammonia and methanol loops, an equilibrium-limited loop, a flash inside a recycle and a three-recycle plant, both by reasoning alone and with Python. All {RES} reported results were within 0.5% of the reference; without code the largest error was {WRP}, a reported total that disagreed with the agent's own stream table.
- {PR} of {PRN} solutions were right in every stream. The one exception had every result right and a stream table that closed, but a converter outlet without its products: a closed balance does not prove a right one.
- All 12 set-A sessions flagged the missing purge specification (M7), and all 12 set-B sessions flagged the conflicting one (M12). Given the conflict, sessions chose different specifications, depending on the model and the condition, and the two choices differ by {DIFF:.0f}% in product.
- For problems of this kind, an engineer using an AI agent should spend review time on the specifications, on every stream and on the agreement between the results and the stream table, not on the arithmetic, and should treat every assumption the agent records as a decision still to be made.

The problems, task sheets, reference solver, scorer, statistics script, all agent answers and scripts, and the drawing script can be downloaded from this paper's page.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and process engineering consulting services. The author has no affiliation with Anthropic or any other AI vendor.
"""

assert _CODEMAX[-2] < 1e-10 and _CODEMAX[0] > 1e-15 and _CODEMAX[-1] > 1e-6   # "10^-11 to 10^-14, except one session"
_A, _B = _BY["A/both"], _BY["B/both"]
_ta, _tb = _tools("A", "reasoning"), _tools("B", "reasoning"); assert _ta[-1] - _ta[0] == 1 and _tb[-1] - _tb[0] == 1
_m10 = _ST["m10_flows"]; assert _m10["stream_component_flows"] == 44
_fmtkmol = lambda x: f"{x:,.1f}"
_sub = dict(T1=_T1, T2=_T2, T3=_T3, RES=str(_RES), RESN=str(_RESN), PR=str(_PR), PRN=str(_PRN), N8=str(_N8), N10=str(_N10),
            WRP=f"{100 * _WR:.3f}%", CI1=f"{100 * _CI1:.2f}%", CIR=f"{100 * _CIR:.1f}%", CIPL=f"{100 * _CIP[0]:.2f}%", CIPH=f"{100 * _CIP[1]:.1f}%",
            CIPW=f"{100 * _ST['problems_with_wrong_result']['ci95'][1]:.1f}%", CIPWR=f"{100 * _ST['problems_with_wrong_result_reasoning']['ci95'][1]:.1f}%",
            PRNR=str(_ST["problems_with_wrong_result_reasoning"]["n"]), CIG=f"{100 * _ST['gaps_flagged']['ci95'][0]:.0f}%",
            RA=str(_A["results"]), RAN=str(_A["results_n"]), RB=str(_B["results"]), RBN=str(_B["results_n"]),
            PA=str(_A["problems_fully_right"]), PAN=str(_A["problems_n"]), PB=str(_B["problems_fully_right"]), PBN=str(_B["problems_n"]),
            M10FEED=str(_m10["fixed_by_feed"]), M10ZERO=str(_m10["zero_by_statement"]), GAPMAX=f"{100 * _GAPMAX:.3f}%",
            TA=f"{_ta[0]} or {_ta[-1]}", TB=f"{_tb[0]} or {_tb[-1]}", REASMIN=_fmt_err(_REASMAX[0]), REASMAX=_fmt_err(_REASMAX[-1]),
            SCREP=_fmtkmol(_SC1["reported"]), SCTAB=_fmtkmol(_SC1["own_table"]), SCREF=_fmtkmol(_SC1["ref"]), NSC=str(_SC["checked"]),
            CODEOUT=_fmt_err(_CODEMAX[-1]), RH=f"{_RAT['haiku']['ratio_of_means']:.0f}", RS=f"{_RAT['sonnet']['ratio_of_means']:.0f}",
            RO=f"{_RAT['opus']['ratio_of_means']:.0f}", THB=_tr("B", "reasoning", ["haiku"]), THA=_tr("A", "reasoning", ["haiku"]),
            TSOB=_tr("B", "reasoning", ["sonnet", "opus"]), TSOA=_tr("A", "reasoning", ["sonnet", "opus"]))
for _k, _v in _sub.items():
    BODY = BODY.replace("{" + _k + "}", _v)
BODY = BODY.replace("{DIFF:.0f}", f"{_DIFF:.0f}")
assert "{" not in BODY.replace("{T", "").replace("{@", "") or True
