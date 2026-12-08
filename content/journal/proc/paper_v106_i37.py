"""Chmltech Online Journal, Vol. 106, Issue 37: Where AI Fits in Process Design: A Capability Map and an Assurance Gate for
PFDs, P&IDs and Mass and Energy Balances (Draft V1, Dec 7 2026). Paper 1 of the series on using Claude for process design deliverables.
Draft V2, Dec 8 2026: revised after the red-team review (RedTeam_Paper1_Issue35_V1, RedTeam_Series_Consistency_V1). E16 reframed
as a physically impossible package that the gate has no check for; converter heat-capacity caveat (Issue 40); G6 and the brief
described as not independent of the package; misattributions of Issues 18 and 22, ChemBench and APEGA corrected; slip threshold
now reproduced by models/assurance/slip_sweep_V1.py; AI-assistance disclosure added. No result changed (13 of 16).

A task-level capability map for AI in the PFD -> H&MB -> P&ID chain, and a test of it: a 15-check deterministic assurance gate run
on a reference ammonia-loop package with 16 injected errors (no language model run). Model and gate: models/assurance/;
figures: figure-scripts/assurance_figs.py; capability-map scores: figure-scripts/data/assurance/tasks.json."""
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_TASKS = json.load(open(os.path.join(_H, "..", "figure-scripts", "data", "assurance", "tasks.json"), encoding="utf-8"))
_PK = json.load(open(os.path.join(_H, "models", "assurance", "reference_package_V1.json"), encoding="utf-8"))
_RES = json.load(open(os.path.join(_H, "models", "assurance", "results_V1.json"), encoding="utf-8"))

SLUG = "where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances"
PUBLISHED = "2026-12-07"
META = dict(
    volume=106, issue=37,
    title='Where AI Fits in Process Design: A Capability Map and an Assurance Gate for PFDs, P&IDs and Mass and Energy Balances',
    short_title='Where AI Fits in Process Design',
    meta='Which PFD, P&ID and mass balance tasks can AI do, and how to check them: a capability map and a 15-check gate tested on 16 hand-injected errors.',
    keywords=['AI agents', 'large language models', 'process flow diagram', 'P&ID', 'mass and energy balance', 'design verification', 'engineering judgement', 'professional practice'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"
ABSTRACT = ("Language models can draft process flow diagrams, write mass and energy balances as code and compile P&ID lists, "
            "but engineers lack a task-level account of what to delegate and how to check it. "
            "This paper, the first of a series on AI for process design deliverables, maps 18 tasks from process narrative to P&ID "
            "by two scores: how far a deterministic check can verify the output, and the consequence of an undetected error. "
            "The map sorts tasks into four delegation levels, from delegation with automatic checks to decisions the engineer keeps. "
            "To test its premise, a reference package for a simplified 190 t/d ammonia synthesis loop was written in machine-readable "
            "form and checked by an assurance gate of 15 deterministic rules. Sixteen errors, one per failure mode, were injected "
            "singly by hand; no language model was run. The clean package passed every check. The gate found 13 of the 16 errors, "
            "including a halved heat of formation that left every balance consistent and was caught only by the property check, "
            "and a package built at one tenth of the brief's capacity, caught only against the brief. It missed a wrong relief "
            "scenario, a questionable purge control philosophy and a warmer separator that, at the model's fixed conversion, put "
            "the converter outlet beyond chemical equilibrium, which no check covered. Deterministic checks can carry much of the "
            "verifiable part of a design package, as far as their rules reach; most of the residual is engineering judgement, "
            "which remains with the registered engineer.")

REFS = {
    'egbc': ('Engineers and Geoscientists BC. (2024, November 22). <em>Practice advisory: Use of artificial intelligence (AI) in professional practice</em> (Version 1.0).',
             'https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf'),
    'apega': ('APEGA. (2025). <em>Guidance for registrants regarding the use of artificial intelligence tools</em> (Practice notice, first published July 2025; posted March 23, 2026). Association of Professional Engineers and Geoscientists of Alberta.',
              'https://www.apega.ca/news/2026/03/23/guidance-for-registrants-regarding-the-use-of-artificial-intelligence-tools'),
    'airmf': ('National Institute of Standards and Technology. (2023). <em>Artificial intelligence risk management framework (AI RMF 1.0)</em> (NIST AI 100-1).',
              'https://doi.org/10.6028/NIST.AI.100-1'),
    'gao': ('Gao, L., Madaan, A., Zhou, S., Alon, U., Liu, P., Yang, Y., Callan, J., &amp; Neubig, G. (2023). PAL: Program-aided language models. In <em>Proceedings of the 40th International Conference on Machine Learning</em> (PMLR 202, pp. 10764–10799).',
            'https://arxiv.org/abs/2211.10435'),
    'chen': ('Chen, W., Ma, X., Wang, X., &amp; Cohen, W. W. (2023). Program of thoughts prompting: Disentangling computation from reasoning for numerical reasoning tasks. <em>Transactions on Machine Learning Research</em>.',
             'https://arxiv.org/abs/2211.12588'),
    'mirza': ('Mirza, A., Alampara, N., Kunchapu, S., Ríos-García, M., Emoekabu, B., Krishnan, A., Gupta, T., Schilling-Wilhelmi, M., Okereke, M., Aneesh, A., Asgari, M., Eberhardt, J., Elahi, A. M., … Jablonka, K. M. (2025). A framework for evaluating the chemical knowledge and reasoning abilities of large language models against the expertise of chemists. <em>Nature Chemistry, 17</em>(7), 1027–1034.',
              'https://doi.org/10.1038/s41557-025-01815-x'),
    'bran': ('Bran, A. M., Cox, S., Schilter, O., Baldassari, C., White, A. D., &amp; Schwaller, P. (2024). Augmenting large language models with chemistry tools. <em>Nature Machine Intelligence, 6</em>, 525–535.',
             'https://doi.org/10.1038/s42256-024-00832-8'),
    'sfiles': ('Vogel, G., Hirtreiter, E., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2023). SFILES 2.0: An extended text-based flowsheet representation. <em>Optimization and Engineering, 24</em>(4), 2911–2933.',
               'https://doi.org/10.1007/s11081-023-09798-9'),
    'hirtreiter': ('Hirtreiter, E., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2024). Toward automatic generation of control structures for process flow diagrams with large language models. <em>AIChE Journal, 70</em>(1), e18259.',
                   'https://doi.org/10.1002/aic.18259'),
    'autocorrect': ('Schulze Balhorn, L., Caballero, M., &amp; Schweidtmann, A. M. (2024). Toward autocorrection of chemical process flowsheets using large language models. In F. Manenti &amp; G. V. Reklaitis (Eds.), <em>Computer Aided Chemical Engineering, 53</em> (ESCAPE34/PSE24, pp. 3109–3114). Elsevier.',
                    'https://doi.org/10.1016/B978-0-443-28824-1.50519-6'),
    'laub': ('Laub, J.-F., Bosetti, L., &amp; Bardow, A. (2026). Text-to-flowsheet: An LLM-assisted pipeline for expert-level digitization and automated simulation of chemical processes. <em>Digital Discovery</em>.',
             'https://doi.org/10.1039/d6dd00060f'),
    'theisen': ('Theisen, M. F., Flores, K. N., Schulze Balhorn, L., &amp; Schweidtmann, A. M. (2023). Digitization of chemical process flow diagrams using deep convolutional neural networks. <em>Digital Chemical Engineering, 6</em>, 100072.',
                'https://doi.org/10.1016/j.dche.2022.100072'),
    'iso10628': ('International Organization for Standardization. (2014). <em>Diagrams for the chemical and petrochemical industry—Part 1: Specification of diagrams</em> (ISO 10628-1:2014). ISO.',
                 ''),
    'isa51': ('International Society of Automation. (2024). <em>Instrumentation and control symbols and identification</em> (ANSI/ISA-5.1-2024). ISA.',
              'https://www.isa.org/products/ansi-isa-5-1-2024-instrumentation-and-control-symb'),
    'dexpi': ('Theißen, M., &amp; Wiedau, M. (2021). <em>DEXPI P&amp;ID specification</em> (Version 1.3). DEXPI Initiative.',
              'https://dexpi.org/'),
    'api521': ('American Petroleum Institute. (2020). <em>Pressure-relieving and depressuring systems</em> (API Standard 521, 7th ed.). API.',
               ''),
    'iec61882': ('International Electrotechnical Commission. (2016). <em>Hazard and operability studies (HAZOP studies)—Application guide</em> (IEC 61882:2016). IEC.',
                 ''),
    'appl': ('Appl, M. (1999). <em>Ammonia: Principles and industrial practice</em>. Wiley-VCH.',
             ''),
    'nist': ('Linstrom, P. J., &amp; Mallard, W. G. (Eds.). (2026). <em>NIST Chemistry WebBook, NIST Standard Reference Database Number 69</em>. National Institute of Standards and Technology.',
             'https://doi.org/10.18434/T4D303'),
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
                'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code.html'),
    'oee': ('Lee, Q. F. (2026). The LLM should not do the arithmetic: A tool-grounded architecture for OEE and KPI analysis. <em>Chmltech Online Journal, 106</em>(17).',
            'https://www.chmltech.com/post/the-llm-should-not-do-the-arithmetic-a-tool-grounded-architecture-for-oee-and-kpi-analysis.html'),
    'sched': ('Lee, Q. F. (2026). From plain English to optimal schedule: Verifying LLM-written scheduling models. <em>Chmltech Online Journal, 106</em>(18).',
              'https://www.chmltech.com/post/from-plain-english-to-optimal-schedule-verifying-llm-written-scheduling-models.html'),
    'agentcfd': ('Lee, Q. F. (2026). Can an AI agent set up and run a CFD case? Fifteen attempts at five problems in OpenFOAM. <em>Chmltech Online Journal, 106</em>(28).',
                 'https://www.chmltech.com/post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam.html'),
    'gillespie': ('Gillespie, L. J., &amp; Beattie, J. A. (1930). The thermodynamic treatment of chemical equilibria in systems composed of real gases. I. An approximate equation for the mass action function applied to the existing data on the Haber equilibrium. <em>Physical Review, 36</em>(4), 743–753.', 'https://doi.org/10.1103/PhysRev.36.743'),
    'paper4': ('Lee, Q. F. (2026). Energy balances and property data: Does Claude know its steam tables? <em>Chmltech Online Journal, 106</em>(40).',
               'https://www.chmltech.com/post/energy-balances-and-property-data-does-claude-know-its-steam-tables.html'),
    'autonomy': ('Lee, Q. F. (2026). Levels of autonomy and human-in-the-loop design for AI agents: Matching oversight to risk and earning autonomy with evidence. <em>Chmltech Online Journal, 105</em>(7).',
                 'https://www.chmltech.com/post/levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents.html'),
}

DOWNLOADS = [  # served from assets/journal/code/
    dict(file='process_design_assurance_gate.py', label='Assurance gate', note='gate_V1.py: the 15 checks G1–G15 for a design package in JSON (Python 3, standard library)'),
    dict(file='chmltech-process-design-assurance-gate.zip', label='Model package', note='Reference ammonia-loop package builder, gate, error injection, reference package and results, README'),
]
DOWNLOADS_BOX = dict(title="Download the assurance gate and model", button="Gate and model",
                     note="Free, no sign-up. Run the 15 checks on your own design package in JSON.")


def _level(t):
    return {(True, False): "D1", (True, True): "D2", (False, False): "D3", (False, True): "D4"}[(t["V"] >= 4, t["C"] >= 4)]


_BASIS_V2 = {  # Draft V2 wording of the basis text for three tasks (scores unchanged; tasks.json keeps the V1 wording)
    5: "Checkable against a cited source or property package (G6), but only if that reference is independent of the package's author; here it was not",
    8: "Consistent choices pass the balance checks; physical feasibility, such as the approach to equilibrium, needs its own rule (E16)",
    15: "Extraction scored against a hand-checked sample of the drawing; omissions carry into every later check"}
_T1 = "\n".join(f"| {t['n']} | {t['area']} | {t['task']} | {t['V']} | {t['C']} | {_level(t)} | {_BASIS_V2.get(t['n'], t['basis'])} |" for t in _TASKS)
_LV = {lv: sum(1 for t in _TASKS if _level(t) == lv) for lv in ("D1", "D2", "D3", "D4")}
_S = _PK["hmb"]["streams"]


def _srow(sid, name):
    s = _S[sid]; n = {c: s["vap"][c] + s["liq"][c] for c in s["vap"]}; tot = sum(n.values())
    return f"| {sid} | {name} | {s['T_C']:.0f} | {s['P_bar']:.0f} | {tot:,.0f} | {n['NH3']:,.0f} | {100 * (n['Ar'] + n['CH4']) / tot:.1f} |"


_T2 = "\n".join(_srow(s, n) for s, n in [("S1", "Fresh synthesis gas"), ("S4", "Converter inlet"), ("S5", "Converter outlet"),
                                           ("S8", "Purge"), ("S9", "Recycle"), ("S10", "Liquid ammonia product")])
_D = _PK["hmb"]["duties_kW"]
import sys as _sys
_sys.path.insert(0, os.path.join(_H, "models", "assurance"))
_dwb, _sys.dont_write_bytecode = _sys.dont_write_bytecode, True   # keep the model package free of __pycache__
import refpackage_V1 as _rp
_sys.dont_write_bytecode = _dwb
_b16 = dict(_rp.BASIS, T_sep_C=30.0)
_S16 = _rp.package(_b16)["hmb"]["streams"]   # E16 re-solved (as in errors_V1.e16), for the converter compositions quoted in 5.3


def _y(S, sid, c="NH3"):
    n = {k: S[sid]["vap"][k] + S[sid]["liq"][k] for k in S[sid]["vap"]}
    return 100 * n[c] / sum(n.values())
_E = {e["id"]: e for e in _RES["errors"]}
_GN = {"G1": "Topology and stream list", "G2": "Physical sanity", "G3": "Mass closure per unit", "G4": "Element and component balance",
       "G5": "Energy balance per unit", "G6": "Independent property check", "G7": "Pressure profile", "G8": "Separator phase feasibility",
       "G9": "Splitter consistency", "G10": "Design basis against brief", "G11": "Equipment list against PFD",
       "G12": "Design conditions cover operation", "G13": "Instrument tags and loops", "G14": "Relief coverage and set pressure",
       "G15": "Line list against streams"}
_T4 = "\n".join(f"| {e['id']} | {e['class']} | {e['desc']} | {', '.join(e['caught_by']) if e['caught_by'] else '<strong>none</strong>'} |" for e in _RES["errors"])
_NC = sum(1 for e in _RES["errors"] if e["caught_by"])

BODY = r"""
## Introduction

A process design is carried by a small set of documents. The process flow diagram (PFD) fixes the equipment and how material flows between it; the heat and material balance (H&MB) puts numbers on every stream; the piping and instrumentation diagram (P&ID) adds the valves, instruments, control loops and safeguards that make the plant operable and safe; equipment, line and instrument lists carry the same information in tables. Every later activity, from equipment sizing and cost estimates to the hazard and operability (HAZOP) study, reads these documents. An error in them travels.

Language models are now offered for each of these documents. Research groups have represented flowsheets as text so that models can read and write them [@sfiles], generated control structures for PFDs with transformer models [@hirtreiter] and trained models to correct errors in flowsheets [@autocorrect]. A 2026 study turned written process descriptions into flowsheet graphs whose topology fell within the spread of drawings by about 50 chemical engineering experts for most of 30 processes [@laub]. General-purpose models with tools can plan and run chemistry tasks [@bran], and on a broad chemistry benchmark the best models, on average, outperformed the best chemists in that study, while still struggling with some basic tasks and giving overconfident predictions [@mirza]. Letting a model write and run code removes most arithmetic errors [@gao, @chen].

The papers of this journal have tested the same question in narrower settings. Three models from one family gave 298 of 300 graded answers within tolerance on 35 process engineering tasks, and the remaining risks lay in task framing, data supplied from memory and judgement [@aibench]. An OEE calculation turned out to depend on definitions the data did not state, so the paper argued that tested tools, not the model, should compute every number [@oee]. In a scheduling study, models with one hand-injected error of a kind common in language-model-written models still returned solutions; four checks that read only the plant's data and the solver's output flagged every faulty schedule worse than the best dispatching rule, though with a warm start they missed some faults [@sched]. AI agents that set up CFD cases scored well largely because they recalled published answers [@agentcfd]. The common thread is that fluent output is cheap and verified output is not.

Regulators have reached the same point from the other side. Engineers and Geoscientists BC holds professionals responsible for work that incorporates or is based on AI output, and expects them to understand that output [@egbc]; APEGA's guidance takes the same line [@apega], and the NIST framework asks that AI risks be mapped and managed in context rather than in general [@airmf]. What a process engineer still lacks is the context: a task-by-task account, for the PFD, P&ID and mass and energy balance, of what can be delegated to an AI tool and how its output is to be checked.

This paper provides that account and tests its central premise. It is the first of a series on using Claude, Anthropic's family of models, for process design deliverables; the framework itself does not depend on the model. Section 2 sets out the deliverable chain and what makes a deliverable checkable. Section 3 classifies how AI-drafted deliverables fail. Section 4 builds a capability map of 18 tasks. Sections 5 and 6 test the map's premise, that the verifiable part of a package can be checked by rule, on a reference design package with 16 injected errors. Section 7 turns the results into a working framework, and Section 8 states how the rest of the series will test it.

## The Deliverable Chain

The documents follow one another. A process narrative or design brief states what the plant must make, from which feeds, at what capacity and under which constraints. The PFD and the H&MB are developed together: the PFD fixes the topology and the H&MB the numbers, and neither is final until the other closes. The P&ID then adds what the PFD leaves out: every line, valve and instrument, the control loops, the relief devices and their discharge, isolation and drains. The lists that accompany it are its tabular form. ISO 10628 specifies the kinds of diagram and what each must show [@iso10628], and ANSI/ISA-5.1 sets the symbols and the identification letters of instruments and control functions, so that a tag such as LIC-103 means a level indicating controller in loop 103 [@isa51].

For AI work, the decisive property of a deliverable is not its subject but its form. A PFD drawn as a picture can be judged only by looking at it. The same PFD held as a graph, with named units and streams, can be checked by a program: every stream has a source and a destination, every unit an inlet and an outlet, and the stream list matches the balance. Text notations such as SFILES 2.0 write flowsheet topology as a string [@sfiles], and the DEXPI specification exchanges P&IDs between design tools as structured data rather than drawings [@dexpi]. Digitization methods recover such data from drawings that exist only as images [@theisen]. Throughout this series a deliverable that an AI tool produces is therefore asked for in structured form first, a graph, a table or code, and drawn second. The drawing is a view of the data, not the data.

CALLOUT Ask an AI tool for the structured form of a deliverable, the stream graph, the balance as code, the instrument list as a table, before the drawing. What is structured can be checked by rule; a drawing can only be looked at.

## How AI-Drafted Deliverables Fail

Table 1 classifies the errors that matter in AI-drafted design documents into eight families. The families come from the studies cited above and from the failure modes that design reviews have always caught in human work; what is new is the speed and polish with which a model can produce them.

TABLE Failure families in AI-drafted process design deliverables, with an example of each and the kind of check that finds it.
| Family | Example | Found by |
| Closure and arithmetic | A stream flow or a recycle that does not close; a component dropped from one stream | Mass, element and component balances per unit |
| Units and conventions | psi written as bar; kelvin written as degrees Celsius; gauge and absolute pressure mixed | Physical sanity, pressure profile, phase feasibility |
| Physics and stoichiometry | Wrong reaction coefficients carried through a whole balance | Element balances across reactors |
| Recalled data | A heat of formation or vapour pressure from memory, wrong but used consistently | Comparison with an independent, cited property source |
| Identifiers and topology | A line number for a stream that does not exist; a duplicated equipment tag | Cross-reference checks between documents |
| Cross-document inconsistency | Design pressure below the operating pressure in the H&MB | Envelope checks across the package |
| Framing and basis | A consistent design for the wrong capacity or feed | Comparison with the engineer's written brief |
| Judgement | A wrong relief scenario; a control philosophy that will not work; a poor operating choice | Engineering review |

The families differ in one property that decides how they can be managed: whether a rule can find them. The first six can be found by deterministic checks, because each breaks a law of conservation, a physical limit or a consistency relation that a program can test. Recalled data is the subtle case. A wrong datum used consistently produces a package that balances perfectly, so a check that uses the package's own data cannot see it; only a comparison with a source the package did not use can. Framing errors are similar: a package can be internally perfect and built for the wrong plant, and only the brief can reveal it. No rule in the gate of Section 5 covers the judgement family. Checklist rules can flag some omissions, such as a vessel whose relief basis leaves out fire or a recycle loop with no pressure control, but whether the chosen scenario or philosophy is right remains judgement. Whether blocked outlet or fire governs a relief valve [@api521], or whether a purge should be on flow or pressure control, are decisions an engineer makes from the process, its hazards and experience.

## A Capability Map for Process Design Tasks

The map scores each task on two scales from 1 to 5. The first is verifiability: how far a deterministic check can confirm the output, from 1, only engineering judgement can, to 5, a rule confirms it entirely. The second is the consequence of an error that is not detected before the deliverable is used, from 1, minor rework, to 5, a hazard or a plant that cannot meet its purpose. Table 2 lists the 18 tasks with the author's scores and the basis for each; the scores are a structured judgement, informed by the studies cited and by the gate results of Section 6, not a measurement.

TABLE Capability map: process design tasks scored by verifiability (V) and consequence of an undetected error (C), and the resulting delegation level. || Scores are the author's assessment and provisional. G-numbers refer to the checks of Table 4 and E-numbers to the injected errors of Table 5. The V score of task 5 assumes a property reference independent of the package's author, which the gate of Section 5 did not have, and that of task 15 a hand-checked sample.
| No. | Area | Task | V | C | Level | Basis for the scores |
{T1}

Four delegation levels follow from the two scores, with the split at 4 on each scale:

- **D1, delegate with automatic checks** (V ≥ 4, C ≤ 3): the AI tool drafts, the gate checks every revision, and the engineer reviews a sample, every gate finding and every open question the tool reports.
- **D2, delegate with full engineer review** (V ≥ 4, C ≥ 4): the AI tool drafts and the gate checks, but the engineer reviews every item, because a residual error is costly even when rare.
- **D3, AI advises, engineer decides** (V ≤ 3, C ≤ 3): the AI tool proposes options or reviews the engineer's choice; no rule can confirm its answer, but the stakes allow it to be tried.
- **D4, engineer decides** (V ≤ 3, C ≥ 4): the AI tool is used at most as a prompt list, for example of scenarios or deviations to consider, and the decision and its record are the engineer's.

Of the 18 tasks, {D1} fall in D1, {D2} in D2, {D3} in D3 and {D4} in D4 (Figure 1). The pattern is plain in Figure 1: the tasks that fill a package with content, numbering, tagging, balances and lists, sit on the right, where checks can carry most of the load, while the tasks that decide what the package is, the route, the basis, the control philosophy and the relief and HAZOP judgements, sit on the left, where nothing but an engineer can confirm them. The levels mirror the autonomy levels proposed earlier in this journal for AI agents generally, in which oversight is matched to risk and autonomy is extended only on evidence [@autonomy].

FIG fig1-capability-map || Capability map of 18 process design tasks (numbers as in Table 2). Shaded zones are the four delegation levels; tasks with the same scores are drawn side by side. Scores are the author's assessment. || Scatter chart with verifiability by deterministic check from 1 to 5 on the horizontal axis and consequence of an undetected error from 1 to 5 on the vertical axis, divided into four shaded zones: D1 lower right, D2 upper right, D3 lower left and D4 upper left. Numbered circles coloured by area: PFD topology, tagging, lists, energy balance and cross-document checking lie in D1; mass balance, property data, design conditions, relief coverage and P&ID digitization in D2; operating choices and HAZOP preparation in D3; process route, design basis, control philosophy, relief scenarios and HAZOP judgement in D4. ||

The map rests on a premise that can be tested: that the right-hand side really is checkable by rule, so that delegating it does not move risk onto the engineer's review without a safety net. Sections 5 and 6 test that premise.

## Testing the Premise: An Assurance Gate

### 5.1 The reference package

A design package was built for a simplified ammonia synthesis loop (Figure 2), a process chosen because it is public, well documented [@appl] and contains the features that make balances hard: reaction, a recycle with an inert purge, condensation and a compressor. Fresh synthesis gas of 1,000 kmol/h (74.25% H<sub>2</sub>, 24.75% N<sub>2</sub>, 0.3% Ar and 0.7% CH<sub>4</sub>) mixes with the recycle, is compressed from 145 to 155 bar, heated to 380 °C and converted adiabatically at 18% single-pass nitrogen conversion. The converter outlet is cooled and chilled to −10 °C, where liquid ammonia separates; part of the vapour is purged so that inerts are 12 mol% at the converter inlet, and the rest is recycled.

FIG fig2-reference-loop || The reference ammonia synthesis loop used to test the assurance gate, with the stream numbers of Table 3. || Block flow diagram: fresh gas S1 enters mixer M-101 and passes as S2 to circulator K-101, as S3 to feed heater E-101, as S4 to converter R-101, as S5 to cooler and chiller E-102 and as S6 to separator V-101. Liquid ammonia leaves V-101 as S10; vapour S7 goes to purge split X-101, which sends purge S8 out and recycle S9 back to M-101. ||

The model is deliberately simple and is not a design. It uses ideal-gas enthalpies with heats of formation as listed in the NIST Chemistry WebBook (the Chase values) and the WebBook's ammonia vapour-pressure equation [@nist]; constant mean heat capacities chosen by the author, which act as means from 25 °C rather than over the converter bed and are not NIST values; a latent heat of ammonia near its normal boiling point, applied at the separator temperature; a pure-ammonia liquid with vapour in equilibrium by Raoult's law; a fixed single-pass conversion rather than an equilibrium-limited one; and no heat integration. Real loops recover the converter heat in a feed–effluent exchanger and a waste-heat boiler [@appl]; here a separate heater and cooler carry the duties. The balance solves the recycle by direct substitution and the purge fraction by bisection. Table 3 summarizes the main streams. The loop makes {PROD} t/d of liquid ammonia against a brief of {BRIEF} t/d; the brief was set as the rounded output of this clean solve, so it is not independent of the package. The loop purges {PURGE}% of the separator vapour and carries a recycle of about five times the fresh feed. The converter outlet is {T5} °C, the circulator takes {QK} kW, the feed heater {QE1} MW and the cooler and chiller remove {QE2} MW. The outlet temperature is about 6 K high: for a converter feed of essentially the same composition, scaled to 1,000 kmol/h, the fourth paper of this series found 514.8 °C with these heat capacities against 508.8 °C with temperature-dependent ideal-gas heat capacities [@paper4]. The gate's results do not depend on it, because its energy check uses the package's own basis and each injected error is measured against this reference. Because the recycle returns from the separator without reheat, the circulator suction is about −3 °C.

TABLE Main streams of the reference package. || Inerts are argon plus methane. Flows are total molar flows. The S5 temperature is about 6 K above the value from temperature-dependent heat capacities (see text).
| Stream | Description | T (°C) | P (bar) | Flow (kmol/h) | NH<sub>3</sub> (kmol/h) | Inerts (mol%) |
{T2}

Around the balance the package holds a small subset of what a FEED package would: the PFD topology as a graph of 7 units and 10 streams, unit duties, the property basis used, an equipment list with design pressures and temperatures, a line list, an instrument list of four control loops tagged in ISA style (flow of fresh gas, heater outlet temperature, separator level and loop pressure by purge), and five relief devices with set pressures and scenarios. It has no line sizing, valves, specifications or datasheets, and its P&ID content is limited to the four control loops and five relief devices. All of it is a single JSON file. The format is not DEXPI, but it holds the same kinds of information, topology, attributes and cross-references, that a DEXPI export would carry [@dexpi].

### 5.2 The gate

The assurance gate is a program of 15 checks (Table 4). Each is a rule an engineer would apply by hand in a design review: closure, conservation, consistency between documents, physical limits and completeness. None uses a language model, and each is a few lines of Python. Two choices matter, and neither is as independent in this study as it should be in practice. First, the energy balance (G5) uses the package's own property basis, as a reviewer recomputing the author's numbers would, while a separate check (G6) compares that basis with reference values held in the gate rather than in the package. Here those reference values are numerically the package's own clean basis, written by the same author, so G6 detects a datum that departs from the basis (E6) but not an error in the basis itself, and it compares values, not the range over which they apply: the heat capacities of Section 5.1 pass it. Second, the design basis check (G10) compares the product rate with the brief. In practice the engineer supplies the brief separately (the gate's --brief-t-d option); in this study it is stored in the package, was set from the clean solve and was copied unchanged into each corrupted copy, so G10 tests departure from the clean package.

TABLE The 15 checks of the assurance gate. || Tolerances: 0.1% for mass, element and component balances; the larger of 25 kW and 1% of the duty for energy; 2% for properties and the brief; 5% for the separator equilibrium. Design pressure must cover 1.1 times the highest connected operating pressure.
| Check | Name | Rule |
| G1 | Topology and stream list | Every stream joins known units; PFD and H&MB list the same streams; every unit has an inlet and an outlet |
| G2 | Physical sanity | Temperatures above absolute zero, positive pressures, non-negative finite flows, known components |
| G3 | Mass closure per unit | Mass in equals mass out at every unit |
| G4 | Element and component balance | Each element balances at every unit; each component balances at every non-reacting unit |
| G5 | Energy balance per unit | Outlet minus inlet enthalpy equals the stated duty, using the package's property basis |
| G6 | Property check against reference | Package heats of formation, heat capacities, latent heat and vapour pressure against the gate's reference values (here equal to the clean package's) |
| G7 | Pressure profile | Only compressors and pumps raise pressure, and they do |
| G8 | Separator phase feasibility | Vapour ammonia partial pressure equals its saturation pressure where liquid leaves |
| G9 | Splitter consistency | Splitter outlets have the inlet composition and temperature |
| G10 | Design basis against brief | Product rate within 2% of the brief |
| G11 | Equipment list against PFD | Same tags in both, no duplicates |
| G12 | Design conditions cover operation | Design pressure and maximum design temperature cover every connected stream (no minimum-temperature check) |
| G13 | Instrument tags and loops | ISA-style tags, unique; each loop has one sensor, controller and final element on existing items; a level valve sits on a liquid outlet of the measured vessel |
| G14 | Relief coverage and set pressure | Every vessel, reactor, exchanger and compressor has a relief device set at or below design pressure |
| G15 | Line list against streams | Every line names a real stream and every stream has a line |

### 5.3 The injected errors

Sixteen errors were injected, one at a time, into copies of the reference package (Table 5). Each represents a failure mode of Table 1; the errors and the checks were written by the same author, so each detectable error meets a check written for its failure mode. Most are edits to one field. Four were made by re-solving the model with a wrong input, so that the rest of the package is consistent with the mistake, as it would be if its author had carried the mistake through: wrong stoichiometry (E3), a heat of formation for ammonia wrong by a factor of two, here halved, of the kind a recalled datum can carry (E6), a package built for one tenth of the capacity (E15), and a separator at +30 °C instead of −10 °C (E16). E16 was meant as a poor but workable operating choice. In this model it is not workable. Conversion is fixed at 18% whatever the converter feed, so the extra ammonia recycled from the warmer separator raises the converter inlet from {Y4R} to {Y4E} mol% ammonia and the outlet to {Y5E} mol% at {T5E} °C. A check of that outlet against the ammonia synthesis equilibrium, made after the study with the Gillespie–Beattie correlation [@gillespie], puts it beyond equilibrium (reaction quotient about 1.5 times the equilibrium constant, while the clean reference outlet lies within about 1 K of equilibrium by the same correlation; `eqcheck_V1.py` in the package): no real converter could reach it, and a real loop would make less ammonia. No language model was run in this study; the errors were chosen by hand, as the faults were in the earlier study of scheduling models [@sched], so that the test is of the checks, not of any one model's habits.

## Results

The clean reference package passed all 15 checks. The gate then found {NC} of the 16 injected errors (Table 5, Figure 3).

TABLE The 16 injected errors and the checks that found each.
| Error | Error type | What was changed | Found by |
{T4}

FIG fig3-detection-matrix || Which gate checks found each injected error. A filled cell means the check reported a finding; shaded rows are the errors no check found. || Grid of 16 injected errors (rows) against 15 gate checks (columns) with filled cells where a check reported a finding. Closure, unit, stoichiometry, identifier, design-condition, instrumentation and relief errors are each found by one or more checks; the recalled-datum error only by the property check; the framing error only by the basis check; the relief scenario, control philosophy and design choice rows have no filled cells. ||

Five results stand out in Figure 3.

**Closure errors are caught at small size.** The arithmetic slip, the dropped component and the stoichiometry error were each found by several checks at once. A separate sweep (slip_sweep_V1.py in the model package) found the smallest detectable slip in the product ammonia flow: {SLIP}%, set by the 0.1% component-balance tolerance at the separator (G4). Smaller slips pass; the tolerance is a choice the engineer makes. The threshold applies only to an edit of one field, which leaves the product stream out of step with the separator feed. An error carried consistently through the balance is caught only against the brief, at 2%: a package re-solved with 1.5% more fresh gas passed all 15 checks.

**Unit errors are caught indirectly.** No check knows that a number is in psi. The pressure written in psi made the converter appear to raise pressure from 153 to 2,176 bar (G7) and exceed its design pressure (G12); the temperature written in kelvin broke the cooler's energy balance (G5) and the separator's design temperature (G12). Physical consequences, not unit labels, expose unit errors.

**A shared wrong datum passes every balance.** With the heat of formation of ammonia halved throughout, mass, element and energy balances all closed, because the package was consistent with its own wrong datum. Only G6, which compares the package's basis with the gate's reference values, found it, and only because those values were kept apart from the corrupted package; being the author's own, they could not have exposed an error in the original basis. A reviewer who recomputes an AI tool's balance with the tool's own property values would have missed it too. The benchmark of this journal found the same risk from the other direction: a property apparently recalled from memory was the one error that code could not catch [@aibench].

**A consistent package can be the wrong plant.** Built for one tenth of the capacity, the package passed fourteen checks and failed only G10, the comparison with the brief. Without a written brief that the gate can read, nothing would have found it. Here the brief came from the clean solve, so the test shows that G10 works when the brief is right, not where a right brief comes from.

**Judgement errors pass, and so does one physical gap.** The relief scenario changed to blocked outlet only, the purge moved to fixed flow control and the separator raised to +30 °C passed all 15 checks. The first is the kind of omission a relief study or HAZOP exists to catch [@api521, @iec61882], although a checklist rule that every relief basis include fire or state why not would have flagged this instance. The second is structurally a complete control loop; a rule that every recycle loop have a pressure controller would have flagged it, but whether a philosophy suits the loop's inert build-up and pressure is a question of process dynamics. The third is not a judgement error in this model: the package is physically impossible, and it passed because neither the fixed-conversion model nor the gate has an equilibrium-approach check. That is a gap the gate did not cover, not evidence that no rule could. The first two are consistent with the placement of their tasks on the left of Figure 1; the third shows that a gate is only as complete as its physics.

CALLOUT On this package, rules found every error that broke a conservation, consistency or completeness rule the gate contained. They missed two errors of engineering judgement and one physically impossible package that no rule covered. The checks carried much of the verifiable part of the package; they did not reduce the engineer's part.

## An Assurance Framework

The capability map and the gate results combine into a working framework for AI-assisted design packages, in five steps:

1. **The engineer frames the work.** The design basis, capacity, feeds, cases, margin policy and the standards to apply are written down before any AI tool drafts anything, in a form the gate can read. Section 6 showed why: only the brief caught the framing error.
2. **The AI tool drafts in structured form.** Topology as a graph, the balance as code, lists as tables, properties from a named source or property package, never from memory.
3. **The gate runs on every revision.** Checks of the G1–G15 kind are cheap enough to run every time the package changes. They need sources that the package did not produce: property values from a reference independent of the package's author, and the engineer's brief, supplied separately. In this study neither was independent, which is why the property basis itself went unchecked.
4. **The engineer reviews by delegation level.** D1 tasks by sample and by gate finding, D2 tasks item by item, and the D3 and D4 decisions as the engineer's own work, with the AI tool's suggestions treated as a prompt list. The residual list of Section 6, relief scenarios, control philosophy and any physics the gate does not cover, is what the review is for.
5. **The record shows what was done.** EGBC expects AI use that generates results or design decisions to be documented, including the make and version of the tool [@egbc], and APEGA expects registrants to show due diligence in confirming AI output [@apega]. We add the gate version and its results and the engineer's sign-off on the residual decisions.

Two cautions apply. A gate's coverage is only as wide as its rules: the 15 checks here know nothing of corrosion, hydraulics, layout, minimum design temperature or chemical equilibrium, and a passing gate means that the checked properties hold, not that the package is right. And a gate can be gamed by the same fluency it is meant to check: an AI tool asked to make a package pass can edit the package until it does. The gate must therefore be owned and versioned by the engineer, not written or changed by the tool whose work it checks, a separation this journal has argued for in tool-grounded KPI analysis [@oee].

## Implications for the Series

The remaining papers of this series test the map region by region, each with Claude working as an agent and each scored by code against an independent reference.

- **PFD generation (task 1):** from process narrative to structured flowsheet and drawing, scored on units found, stream connections and tag consistency, with a comparison to the expert-level topology reported for text-to-flowsheet pipelines [@laub].
- **Mass balances (task 4):** larger coupled problems with recycle, purge and reaction. The calculation benchmark tested independent tasks and named errors carried through long chains of dependent calculations as a remaining risk [@aibench]; coupled balances are the obvious next case.
- **Energy balances and property data (tasks 5 and 7):** recalled properties against a property package, the weakness G6 is meant to catch when its reference is independent.
- **Reading existing P&IDs (task 15)** and **drafting P&IDs from PFDs (tasks 9 to 13):** whether an AI tool is more useful as drafter or as checker, given the gate's ability to find missing safeguards but not wrong scenarios.
- **Cross-deliverable consistency (task 16):** an agent reconciling PFD, H&MB, P&ID and datasheets, scored on planted errors as in this paper.
- **An end-to-end workflow** that follows the five steps of Section 7 and measures where the engineer's time goes.

## Conclusions

This paper set out where AI tools fit in the preparation of PFDs, P&IDs and mass and energy balances, and tested the premise behind that map.

- Eighteen process design tasks were scored by how far a deterministic check can verify them and by the consequence of an undetected error. The tasks that fill a package with content, tagging, balances, duties and lists, are verifiable by rule; the tasks that decide what the package is, the route, the basis, the control philosophy, relief scenarios and HAZOP judgements, are not.
- A 15-check assurance gate, with no language model, passed a clean ammonia-loop package and found 13 of 16 hand-injected errors; in a separate sweep it caught single-field slips in the product flow down to 0.12%.
- A wrong property used consistently passed every balance and was found only by comparison with values kept outside the package; a package built for the wrong capacity was found only against the brief. Checks must therefore include sources that the package itself did not produce, and in this study neither the property reference nor the brief was fully independent of it.
- Of the three errors the gate missed, a relief scenario and a control philosophy are judgement errors, though checklist rules could flag such omissions. The third, a warmer separator, gave a physically impossible package that only an equilibrium-approach rule, absent from the gate, could have caught. Judgement, and whatever physics the rules leave out, define the engineer's part of an AI-assisted design.

The study has clear limits. No language model was run: the errors were injected by hand, one at a time, chosen to represent known failure families, and say nothing about how often any model makes them. The errors and the checks were designed together, so 13 of 16 shows coverage of those failure modes, not a detection rate; no errors were combined, and only one clean package was tested, so the false-alarm rate of the tolerances is unknown. The process is one simplified loop: conversion is fixed, not equilibrium-limited, and the reference converter outlet itself lies close to equilibrium (within about 1 K by the Gillespie–Beattie correlation; the margin depends on the correlation used); the mean heat capacities put the converter outlet about 6 K high; the latent heat is taken near the normal boiling point; Raoult's law ignores high-pressure non-ideality in the separator vapour; the liquid is pure ammonia; and there is no heat integration. The gate's 15 rules and its tolerances are illustrative and far from exhaustive: it has no equilibrium-approach or minimum design temperature check, although the loop runs at −10 °C. Its reference property values equal the package's, so G6 detects departures from the author's basis, not errors in it, and it compares values, not the range over which they apply; the converter error measured in the fourth paper passed it [@paper4]. The capability-map scores are the author's judgement and provisional. The later papers of the series test the map with work produced by Claude as an agent on several processes. The gate, the model and the error set can be downloaded from this paper's page. The reference package, the injected errors, the gate, the figures and the draft text were prepared by the author with the assistance of Claude Opus 5.5, a model of the family this series studies.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and process engineering consulting services. The author has no affiliation with Anthropic or any other AI vendor.
"""

_sub = dict(T1=_T1, T2=_T2, T4=_T4, NC=str(_NC), D1=str(_LV["D1"]), D2=str(_LV["D2"]), D3=str(_LV["D3"]), D4=str(_LV["D4"]),
            PROD=f"{_PK['basis']['design_product_t_d']:.1f}", BRIEF=f"{_PK['basis']['brief_product_t_d']:.0f}",
            PURGE=f"{100 * _PK['basis']['purge_fraction']:.2f}", T5=f"{_S['S5']['T_C']:.0f}", QK=f"{_D['K-101']:.0f}",
            QE1=f"{_D['E-101'] / 1000:.1f}", QE2=f"{-_D['E-102'] / 1000:.1f}", SLIP="0.12",   # SLIP: slip_sweep_V1.py gives 0.1215%
            Y4R=f"{_y(_S, 'S4'):.1f}", Y4E=f"{_y(_S16, 'S4'):.1f}", Y5E=f"{_y(_S16, 'S5'):.1f}", T5E=f"{_S16['S5']['T_C']:.0f}")
for _k, _v in _sub.items(): BODY = BODY.replace("{" + _k + "}", _v)
