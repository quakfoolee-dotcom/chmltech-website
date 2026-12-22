"""Chmltech Online Journal, Vol. 106, Issue 41: The Smart Manufacturing AI Stack for SMEs: A Reference
Architecture and Value Map (V2.2, Dec 22 2026). Paper A1 of the series "AI for smart manufacturing" (Track A, plant floor;
Track B, planning, supply chain and product).

A five-layer reference architecture, a value map of 14 use cases scored on value at stake and on five readiness criteria, three
synthetic SME profiles and a sensitivity analysis (random weights, judged scores moved by +/-1, one-weight sweeps).
Model: models/valuemap/ (valuemap_V2.py, valuemap_inputs_V2.json, results_V2.json); figures: figure-scripts/valuemap_figs.py.

Changelog
  V1 (Dec 13 2026): first draft.
  V2 (Dec 14 2026): after the red team and reference check. Model V2 (skills re-scored against the anchors; U11 K 5->4;
      U13 K 2->3; F1 configurator value 4->3; the F3 tie for first reported as a tie; requirement and firm-score noise tested
      separately; zone "Quick win" renamed "Ready, lower value"). Weight insensitivity stated as structural for these inputs;
      false cross-profile pattern removed; circularity stated; Figure 2 keeps exact readiness and puts blocked use cases in their
      own strip; colour keys; reference fixes (Roth pages, ISA pages, Paleyes article number, Lawrence preprint form) and
      claims narrowed to what the sources state; plain-language glosses.
  V2.1 (Dec 21 2026): 'later papers' corrected to 'other papers' (A6 is the published Issue 23); PDF layout fixes.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
  V2.2 (Dec 22 2026): Tables 2-5 made easier to read (criterion codes in their own column, full names in Table 3); no scores changed.
"""
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "valuemap")
_IN = json.load(open(os.path.join(_M, "valuemap_inputs_V2.json"), encoding="utf-8"))
_RES = json.load(open(os.path.join(_M, "results_V2.json"), encoding="utf-8"))
_UC = {u["id"]: u for u in _IN["use_cases"]}
_P = {p["id"]: p for p in _RES["profiles"]}
_PI = {p["id"]: p for p in _IN["profiles"]}

SLUG = "the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=41,
    title='The Smart Manufacturing AI Stack for SMEs: A Reference Architecture and Value Map',
    short_title='The Smart Manufacturing AI Stack for SMEs',
    meta='Which AI uses pay back for a small manufacturer, and what each needs first: a five-layer architecture, a 14-use-case value map and a free scoring tool.',
    keywords=['smart manufacturing', 'artificial intelligence', 'small and medium-sized enterprises', 'reference architecture',
              'AI readiness', 'use-case prioritization', 'multi-criteria decision analysis', 'sensitivity analysis'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"
ABSTRACT = (
    "Small manufacturers are offered more AI use cases than they can try, with little guidance on which pay back or "
    "what each needs first. This paper, the first of a series on AI for smart manufacturing, proposes a five-layer "
    "reference architecture for plant AI and a value map that scores 14 use cases, from predictive maintenance to product "
    "configurators, on value at stake and on five readiness criteria: data history, data access, process stability, a decision "
    "owner and skills. Readiness comes from the shortfall between what a use case needs and what the firm has, and a shortfall of "
    "three levels on any criterion blocks a use case until a foundation project is done. A scoring tool applies the map to three "
    "synthetic profiles. The first choices were a quote and order intake agent for a high-mix metal fabricator, a soft sensor for a "
    "batch chemical processor, and demand forecasting tied with vehicle routing for a food manufacturer and distributor. No random "
    "weighting changed a first choice, because the leading use cases had few or no shortfalls for the weights to act on. Moving each judged score up or down one level with probability 0.15 kept the first choice in 64% to 91% of "
    "runs, and the first choice came from each profile's short list of high-value, ready use cases in 94% to 100%. For these "
    "profiles, readiness mattered less for ordering the top three than for naming what blocks the rest. The profiles are "
    "illustrative judgements, not survey data.")

_J = lambda v, i, t, s: (f"Lee, Q. F. (2026). {t}. <em>Chmltech Online Journal</em>, {v}({i}).", f"https://www.chmltech.com/post/{s}")
REFS = {
    'statcan': ('Do, V., Sood, S., &amp; Johnston, C. (2026, June 11). Analysis on artificial intelligence use by businesses in Canada, second quarter of 2026 (Catalogue no. 11-621-M). Statistics Canada.',
                'https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm'),
    'masood': ('Masood, T., &amp; Sonntag, P. (2020). Industry 4.0: Adoption challenges and benefits for SMEs. <em>Computers in Industry, 121</em>, 103261.',
               'https://doi.org/10.1016/j.compind.2020.103261'),
    'mittal': ('Mittal, S., Khan, M. A., Romero, D., &amp; Wuest, T. (2018). A critical review of smart manufacturing &amp; Industry 4.0 maturity models: Implications for small and medium-sized enterprises (SMEs). <em>Journal of Manufacturing Systems, 49</em>, 194–214.',
               'https://doi.org/10.1016/j.jmsy.2018.10.005'),
    'siri': ('Singapore Economic Development Board. (2017). <em>The Singapore Smart Industry Readiness Index: Catalysing the transformation of manufacturing</em> [White paper]. EDB.',
             'https://www.edb.gov.sg/content/dam/edb-japan/key-activities/advanced-manufacturing/the-singapore-smart-industry-readiness-index/the-sg-smart-industry-readiness-index-whitepaper.pdf'),
    'j1056': _J(105, 6, 'Agent readiness for small and mid-sized firms: Data foundations, process documentation and staged adoption', 'agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption'),
    'j10616': _J(106, 16, 'Can an LLM assess a factory? Validating AI-scored smart factory maturity against human assessors', 'can-an-llm-assess-a-factory-validating-ai-scored-smart-factory-maturity-against-human-assessors'),
    'paleyes': ('Paleyes, A., Urma, R.-G., &amp; Lawrence, N. D. (2022). Challenges in deploying machine learning: A survey of case studies. <em>ACM Computing Surveys, 55</em>(6), Article 114, 1–29.',
                'https://doi.org/10.1145/3533378'),
    'isa95': ('International Society of Automation. (n.d.). <em>ISA-95 series of standards: Enterprise-control system integration</em> (ANSI/ISA-95; IEC 62264). Retrieved December 14, 2026.',
              'https://www.isa.org/standards/isa-95-series-of-standards'),
    'j1059': _J(105, 9, 'Agentic AI in manufacturing operations: Use cases, architecture and safety boundaries', 'agentic-ai-in-manufacturing-operations-use-cases-architecture-and-safety-boundaries'),
    'iec62443': ('International Society of Automation. (n.d.). <em>ISA/IEC 62443 series of standards</em>. Retrieved December 14, 2026.',
                 'https://www.isa.org/standards/isa-62443-series-of-standards'),
    'airmf': ('National Institute of Standards and Technology. (2023). <em>Artificial intelligence risk management framework (AI RMF 1.0)</em> (NIST AI 100-1). U.S. Department of Commerce.',
              'https://doi.org/10.6028/NIST.AI.100-1'),
    'sculley': ('Sculley, D., Holt, G., Golovin, D., Davydov, E., Phillips, T., Ebner, D., Chaudhary, V., Young, M., Crespo, J.-F., &amp; Dennison, D. (2015). Hidden technical debt in machine learning systems. <em>Advances in Neural Information Processing Systems, 28</em>, 2503–2511.',
                'https://proceedings.neurips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html'),
    'kreuzberger': ('Kreuzberger, D., Kühl, N., &amp; Hirschl, S. (2023). Machine learning operations (MLOps): Overview, definition, and architecture. <em>IEEE Access, 11</em>, 31866–31879.',
                    'https://doi.org/10.1109/ACCESS.2023.3262138'),
    'carvalho': ('Carvalho, T. P., Soares, F. A. A. M. N., Vita, R., Francisco, R. da P., Basto, J. P., &amp; Alcalá, S. G. S. (2019). A systematic literature review of machine learning methods applied to predictive maintenance. <em>Computers &amp; Industrial Engineering, 137</em>, 106024.',
                 'https://doi.org/10.1016/j.cie.2019.106024'),
    'saxena': ('Saxena, A., Goebel, K., Simon, D., &amp; Eklund, N. (2008). Damage propagation modeling for aircraft engine run-to-failure simulation. In <em>2008 International Conference on Prognostics and Health Management</em> (pp. 1–9). IEEE.',
               'https://doi.org/10.1109/PHM.2008.4711414'),
    'bergmann': ('Bergmann, P., Fauser, M., Sattlegger, D., &amp; Steger, C. (2019). MVTec AD — A comprehensive real-world dataset for unsupervised anomaly detection. In <em>2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</em> (pp. 9584–9592).',
                 'https://doi.org/10.1109/CVPR.2019.00982'),
    'roth': ('Roth, K., Pemula, L., Zepeda, J., Schölkopf, B., Brox, T., &amp; Gehler, P. (2022). Towards total recall in industrial anomaly detection. In <em>Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</em> (pp. 14298–14308).',
             'https://doi.org/10.1109/CVPR52688.2022.01392'),
    'kadlec': ('Kadlec, P., Gabrys, B., &amp; Strandt, S. (2009). Data-driven soft sensors in the process industry. <em>Computers &amp; Chemical Engineering, 33</em>(4), 795–814.',
               'https://doi.org/10.1016/j.compchemeng.2008.12.012'),
    'downs': ('Downs, J. J., &amp; Vogel, E. F. (1993). A plant-wide industrial process control problem. <em>Computers &amp; Chemical Engineering, 17</em>(3), 245–255.',
              'https://doi.org/10.1016/0098-1354(93)80018-I'),
    'shields': ('Shields, B. J., Stevens, J., Li, J., Parasram, M., Damani, F., Martinez Alvarado, J. I., Janey, J. M., Adams, R. P., &amp; Doyle, A. G. (2021). Bayesian reaction optimization as a tool for chemical synthesis. <em>Nature, 590</em>(7844), 89–96.',
                'https://doi.org/10.1038/s41586-021-03213-y'),
    'vonstosch': ('von Stosch, M., Oliveira, R., Peres, J., &amp; Feyo de Azevedo, S. (2014). Hybrid semi-parametric modeling in process systems engineering: Past, present and future. <em>Computers &amp; Chemical Engineering, 60</em>, 86–101.',
                  'https://doi.org/10.1016/j.compchemeng.2013.08.008'),
    'j10623': _J(106, 23, 'Hybrid digital twins for heat exchanger fouling: Physics, machine learning and the combination tested on a steam preheater', 'hybrid-digital-twins-for-heat-exchanger-fouling-physics-machine-learning-and-the-combination-tested-on-a-steam-preheater'),
    'makridakis': ('Makridakis, S., Spiliotis, E., &amp; Assimakopoulos, V. (2022). M5 accuracy competition: Results, findings, and conclusions. <em>International Journal of Forecasting, 38</em>(4), 1346–1364.',
                   'https://doi.org/10.1016/j.ijforecast.2021.11.013'),
    'bengio': ('Bengio, Y., Lodi, A., &amp; Prouvost, A. (2021). Machine learning for combinatorial optimization: A methodological tour d\'horizon. <em>European Journal of Operational Research, 290</em>(2), 405–421.',
               'https://doi.org/10.1016/j.ejor.2020.07.063'),
    'salvador': ('Salvador, F., de Holan, P. M., &amp; Piller, F. T. (2009). Cracking the code of mass customization. <em>MIT Sloan Management Review, 50</em>(3), 71–78.',
                 'https://sloanreview.mit.edu/article/cracking-the-code-of-mass-customization/'),
    'j10629': _J(106, 29, 'From SOP to working agent: Building a quote-request agent for a small fabrication shop, step by step', 'from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop'),
    'j1043': _J(104, 3, 'Retrieval-augmented generation: Design, evaluation and failure analysis for enterprise knowledge systems', 'retrieval-augmented-generation-design-evaluation-and-failure-analysis'),
    'lawrence': ('Lawrence, N. D. (2017). <em>Data readiness levels</em> (arXiv:1705.02245) [Preprint]. arXiv.',
                 'https://doi.org/10.48550/arXiv.1705.02245'),
    'triantaphyllou': ('Triantaphyllou, E., &amp; Sánchez, A. (1997). A sensitivity analysis approach for some deterministic multi-criteria decision-making methods. <em>Decision Sciences, 28</em>(1), 151–194.',
                       'https://doi.org/10.1111/j.1540-5915.1997.tb01306.x'),
}

DOWNLOADS = [  # served from assets/journal/code/
    dict(file='smart_manufacturing_ai_value_map.py', label='Scoring tool', note='valuemap_V2.py: readiness, priority, zones and sensitivity (Python 3, standard library). Needs valuemap_inputs_V2.json from the model package'),
    dict(file='chmltech-smart-manufacturing-ai-value-map.zip', label='Model package', note='Scoring tool, the inputs of the three profiles (JSON), results, README'),
]
DOWNLOADS_BOX = dict(title="Download the value map scoring tool", button="Tool and inputs",
                     note="Free, no sign-up. Score the 14 use cases against your own firm and see how stable the first choice is.")

_SERIES = {"A2": "A2", "A3": "A3", "A4": "A4", "A5": "A5", "A6": "A6; Vol. 106, Issue 23 [@j10623]", "A7": "A7", "B1": "B1", "B2": "B2",
           "B3": "B3", "B4": "B4", "B5": "B5", "B6": "B6", "Vol. 106, Issue 29": "Vol. 106, Issue 29 [@j10629]", "Vol. 104, Issue 3": "Vol. 104, Issue 3 [@j1043]"}
_DOM = {"sensor": "Machine condition", "vision": "Images", "process": "Historian and lab", "energy": "Interval meters",
        "transactional": "ERP and MES", "engineering": "Engineering", "documents": "Documents"}
_T1 = "\n".join(f"| {u['id']} | {u['name']} | {u['decision']} | {_DOM[u['domain']]}: {u['min_data'][0].lower() + u['min_data'][1:]} | {u['value_driver']} | {_SERIES[u['paper']]} |"
                for u in _IN["use_cases"])
_T1R = "\n".join(f"| {u['id']} | {u['name']} | {' | '.join(str(u['req'][d]) for d in 'HASOK')} |" for u in _IN["use_cases"])


def _capcell(p, dom):
    c = _PI[p]["cap"][dom]; return f"{c['H']} / {c['A']}"


_T3 = "\n".join(f"| {_DOM[d]} | {_capcell('F1', d)} | {_capcell('F2', d)} | {_capcell('F3', d)} |" for d in _DOM) + "\n" + \
      "\n".join(f"| **{k}** {lab} (firm-wide) | {_PI['F1']['cap'][k]} | {_PI['F2']['cap'][k]} | {_PI['F3']['cap'][k]} |"
                for k, lab in (("S", "Process stability"), ("O", "Decision owner"), ("K", "Skills and support")))


def _top(pid, n=3):
    rows = {r["id"]: r for r in _P[pid]["rows"]}
    return "; ".join(f"{u} {_UC[u]['name'][0].lower() + _UC[u]['name'][1:]} (P {rows[u]['P']:.2f})" for u in _P[pid]["order"][:n])


def _blk(pid):
    return ", ".join(f"{u}" for u in _P[pid]["blocked"]) or "none"


_T4 = "\n".join(f"| {pid} {_P[pid]['name']} | {_top(pid)} | {', '.join(_P[pid]['zones']['Start here'])} | {', '.join(_P[pid]['value_only_picks'])} | {_blk(pid)} |"
                for pid in ("F1", "F2", "F3"))
_SC = [("weights_moderate", "Weights varied moderately"), ("weights_wide", "Any weighting"), ("req_noise", "Requirement scores moved"),
       ("firm_noise", "Firm's own scores moved"), ("scores_noise", "All judged scores moved"), ("combined", "Any weighting and all scores moved")]


def _kept(p, k):
    f = "first_among_base_leaders"   # for a tied first place, either leader counts as kept
    return f"{100 * _P[p]['sensitivity'][k][f]:.0f}%"


_T5 = "\n".join(f"| {lab} | " + " | ".join(f"{_kept(p, k)} | {100 * _P[p]['sensitivity'][k]['first_in_start_zone']:.0f}%" for p in ("F1", "F2", "F3")) + " |"
                for k, lab in _SC)


def _sens(p, k, f): return f"{100 * _P[p]['sensitivity'][k][f]:.0f}"


def _r(p, u): return next(r for r in _P[p]["rows"] if r["id"] == u)


BODY = r"""
## Introduction

Artificial intelligence reaches small and mid-sized manufacturers as a long list of possibilities: machines that warn before they fail, cameras that reject bad parts, forecasts that set stock levels, schedulers that recover from a breakdown, agents that read customer requests and draft quotes. Each is real somewhere. Few firms can try more than one or two at a time, and the firms with the least room to experiment are also the ones least likely to have tried. Statistics Canada found that 19.2% of Canadian businesses used AI to produce goods or deliver services in the twelve months before its spring 2026 survey, 27.8% of those with 100 or more employees against 19.9% of those with one to four, and 40.0% of all businesses said AI was not relevant to them [@statcan]. A survey of 271 small and medium-sized firms in the United Kingdom found financial and knowledge constraints to be key challenges to adopting Industry 4.0 technologies [@masood].

The usual response is a maturity model. Such models score a firm across many dimensions and place it on a staircase from basic to advanced; the Smart Industry Readiness Index is one example [@siri]. A critical review of such models found that only a limited number reflect the particular needs of small and medium-sized firms [@mittal], which need guidance on a next step more than a position on a scale. This journal has examined both sides of that gap: the foundations that AI agents in particular depend on [@j1056], and whether a language model can score a factory's maturity as consistently as human assessors [@j10616]. Neither answers the question a plant manager actually brings: of the uses of AI on offer, which should this firm start with, and what must it fix first?

That question is about use cases, not about the firm as a whole, and the answer depends on both. A firm with five years of historian data and a quality laboratory is close to a soft sensor and far from a product configurator; a job shop with good order history but paper maintenance logs is the reverse. Surveys of machine learning deployments report challenges at every stage of the workflow, from collecting and preparing data to integrating the model and acting on its output, not only in the model itself [@paleyes].

This paper offers a structured way to answer it, as the first paper, A1, of a series on AI for smart manufacturing. Section 2 sets out a reference architecture of five layers and the minimum each must provide for a first project. Section 3 catalogues 14 use cases, 12 of them the subjects of other papers in the series. Section 4 defines a value map that scores each use case for a given firm on value at stake and on readiness, with readiness computed from shortfalls against what the use case needs, and describes three synthetic firm profiles. Section 5 gives the map for each profile, Section 6 tests how far the recommendations depend on the weights and on the judged scores, and Section 7 discusses what the map can and cannot do. A scoring tool and its inputs can be downloaded, so that a firm can replace the profiles with its own.

## A Reference Architecture for Plant AI

Every AI use case in a plant draws on the same stack, whatever the model at its top. Figure 1 shows it as five layers, from the machines that produce signals to the people who act on a result, with governance, security and the upkeep of models running through all of them. The layers follow the functional levels of ISA-95, which separates the control of the process from the manufacturing operations and business planning above it [@isa95]. The architecture adds the model layer between operations data and decisions, and it keeps the boundary set in an earlier paper of this journal: AI reads from the control level through read-only interfaces and does not write to control systems or form part of a safety function [@j1059].

FIG fig1-reference-architecture || The reference architecture: five layers of plant AI, what a typical small firm has at each layer today, and the minimum a first project needs. Governance, security and the upkeep of models apply to every layer. The shop-floor system is an MES; the lab system is a LIMS. || Diagram of five stacked layers, from bottom to top: sensors and machines; edge and connectivity; data; models; decisions and people. Arrows run upwards between the layers. For each layer, one box describes a typical small firm today (for example machines with controller data that nobody collects, islands of systems, an ERP with order history, no models in production, decisions from experience) and one box the minimum for a first AI project (the signals the use case needs, one read-only path to where data is kept, the use case's records in one place with dates and owners, one model with a baseline and a test set kept apart, a named owner and a defined step at which they act on the output). A vertical bar on the left reads governance, security and model upkeep across all layers. ||

**Layer 1, sensors and machines.** Machine controllers, drives, meters, cameras and laboratory instruments produce the raw signals. Many small plants already own more signals than they collect: a laser cutter or a filling line logs alarms and run states on its own controller, and the utility records interval demand for the whole site. The minimum for a first project is narrower than "instrument the plant": it is the particular signals the chosen use case needs, measured often enough and calibrated.

**Layer 2, edge and connectivity.** Gateways, the plant network, standard machine protocols such as OPC UA and the link to wherever data is stored. The typical starting point is a set of islands, each machine or system readable only on its own screen. A first project needs one path, read-only, from its signals to its store. Plant networks reached by new connections fall under industrial cybersecurity practice, which the ISA/IEC 62443 series sets out for automation and control systems [@iec62443].

**Layer 3, data.** The historian (the database that stores process readings over time), the manufacturing execution system or MES (the shop-floor system that tracks jobs), the ERP, the laboratory information system or LIMS, and the documents in which much of a small firm's knowledge sits. The test for this layer is not volume but whether the records a use case needs are in one place with dates, units and an owner who keeps them right. Lawrence's data readiness levels make the same point in general form: data that can be accessed, data whose quality has been checked and data that is fit for the question being asked are three different stages [@lawrence].

**Layer 4, models.** Machine learning, optimization and language models. A model belongs in production only when it beats a baseline that the firm already has, such as the planner's judgement, a moving average or a fixed maintenance interval, on data it was not trained on.

**Layer 5, decisions and people.** The planner, supervisor, estimator or operator who acts on the output. A model whose output reaches no decision produces no value, which is why a named decision owner appears in the readiness criteria below.

**Across the layers.** Models in production need monitoring, retraining and records of what changed, and the technical debt of machine learning systems lies largely in this upkeep [@sculley, @kreuzberger]. The NIST AI Risk Management Framework asks that risks be mapped and managed in the context of each use [@airmf]. The last paper of Track A of the series, A8, deals with this upkeep; here it is a reminder that the cost of a use case does not end when the model first works.

CALLOUT A first AI project does not need a complete stack. It needs one complete path through it: the signals one use case needs, one route to where they are stored, one model that beats a baseline and one person who acts on the result.

## Fourteen Use Cases

Table 1 lists the 14 use cases of the value map. Twelve are the subjects of other papers in the series: six on the plant floor (Track A) and six in planning, supply chain and product (Track B). Two, an intake agent for quotes and orders and a knowledge copilot for procedures and logs, were treated in earlier papers of this journal and are included because they compete for the same first-project slot.

TABLE The 14 use cases of the value map: the decision each improves, the data it draws on, its value drivers and the paper that treats it. || This paper is A1. A2–A7 and B1–B6 treat the use cases; A8 covers model upkeep and governance.
| No. | Use case | Decision it improves | Primary data and minimum needed | Value drivers | Paper |
{T1}

The literature behind each use case shapes what it needs. Predictive maintenance learns from condition signals together with dated failures or repairs [@carvalho]; NASA's public C-MAPSS turbofan data were generated by simulation, and its authors note that run-to-failure data are often not available [@saxena]. Visual inspection has moved towards methods trained on images of good parts alone, benchmarked on public industrial image sets [@bergmann], and one such method stayed competitive when given only a few training images [@roth]; a station then needs defect-free images rather than a library of defects. Soft sensors, models that estimate a laboratory result from plant readings, need historian tags paired with laboratory results, and drift as the process changes is among their open problems [@kadlec]; the Tennessee Eastman process, a simulated chemical plant published as a test problem, is a common public test case for such methods [@downs]. Bayesian optimization has needed fewer experiments than chemists to reach good reaction conditions [@shields], which suits plants that can afford only a handful of trial batches. Hybrid models that add learned terms to first-principles equations have a long record in process systems engineering [@vonstosch], and this journal has tested one on a fouling heat exchanger [@j10623]. Forecasting needs history by item; in the M5 competition on Walmart sales, the top-ranked methods all used machine learning, mostly gradient-boosted trees trained across many series at once [@makridakis]. Routing and rescheduling are combinatorial problems, where the research case is for building learning into optimization algorithms rather than replacing them [@bengio], and product configurators supply the "choice navigation" that mass customization depends on [@salvador]; in practice a configurator needs written rules for which options can be combined. Each use case's requirements in the value map were scored with this evidence in view.

## The Value Map

### 4.1 Criteria and scales

The map scores each use case for a given firm on value at stake, V, and on readiness, R. Value is scored from 1, minor, to 5, among the firm's largest cost or revenue levers; it is a judgement of how much money the decision in Table 1 controls, made by the firm in practice and by the author for the synthetic profiles here. Readiness is not scored directly. Instead, each use case has a requirement and each firm a capability on five criteria (Table 2), all on 1 to 5 scales with written anchors. The two data criteria are judged per data domain, because a firm can have excellent order history and no machine data at all; the other three apply to the whole firm.

TABLE Readiness criteria and the anchors of their 1–5 scales. || Later tables use the codes. H and A are scored per data domain (Table 4); S, O and K for the whole firm. Base weights are those used in Section 5; Section 6 varies them.
| Code | Criterion | Base weight | 1 | 3 | 5 |
| **H** | Data history and labels | 0.25 | Data said to exist; not loaded anywhere | One year of records, partly labelled | Several years, consistently labelled, outcomes recorded |
| **A** | Data access and connectivity | 0.20 | Read only on the machine's or system's own screen | Exported by hand on request | Read automatically, on a schedule or live |
| **S** | Process stability and documentation | 0.15 | Work done differently by each person | Main steps written; exceptions handled ad hoc | Standard work written, followed and audited |
| **O** | Decision owner and action path | 0.20 | Nobody would act on the output | An owner exists; the step to act is informal | A named owner with a defined step and authority to act |
| **K** | Skills and support | 0.20 | No one in-house or contracted | A capable user, or a contractor on call | Analytics skills in-house or an established partner |

Table 3 gives the requirements of each use case. They express what a first, modest version of the use case needs, not a full deployment: a soft sensor needs paired laboratory history (H 4) and automated access to historian tags (A 4); an intake agent for quotes needs a written quoting procedure and access to past requests, but no historian.

TABLE Requirements of each use case on the five criteria (1–5). || Scales are defined in Table 2; a higher score means the use case needs more. Scored by the author from the literature cited in Section 3 for a first, modest version of each use case.
| No. | Use case | H: Data history | A: Data access | S: Process stability | O: Decision owner | K: Skills |
{T1R}

### 4.2 Readiness, blocking and priority

For use case <em>u</em> and firm <em>f</em>, the shortfall on criterion <em>d</em> is the requirement less the capability, where it is positive:

TEX s_{u,f,d} = \max\left(0,\; q_{u,d} - c_{f,d}\right), \qquad d \in \{H, A, S, O, K\}

with the capability for H and A taken in the use case's data domain. Readiness is five less the weighted mean shortfall,

TEX R_{u,f} = 5 - \frac{\sum_d w_d\, s_{u,f,d}}{\sum_d w_d}

so that R = 5 when nothing is missing and R = 1 when every criterion is short by four levels. A weighted mean lets a strength in one criterion hide a large gap in another, which is the known weakness of additive scoring. The map therefore adds a blocking rule: a shortfall of three or more on any criterion blocks the use case, whatever its R, because a gap of that size is a project in its own right, such as installing a historian, writing down the quoting rules or contracting analytics support. Blocked use cases are marked "build foundations first" when their value is high and "not now" otherwise. For the use cases that are not blocked, the priority is the geometric mean of value and readiness, the square root of their product,

TEX P_{u,f} = \sqrt{V_{u,f}\, R_{u,f}}

which favours use cases that score reasonably on both over those strong on one and weak on the other. Four zones follow from thresholds of V ≥ 4 and R ≥ 4 (in the figures the value line is drawn at 3.5, between the integer scores): start here (high value, ready), build foundations first (high value, not ready or blocked), ready but lower value, and not now. Ties in P are broken by value, then readiness, then use-case number, and a tie for first place is reported as a tie. Eq. (1) to Eq. (3) are deliberately simple; the point of the map is that every number in it can be read, questioned and changed by the people who will run the project.

### 4.3 Three profiles

The map was applied to three synthetic firms, each a composite of the kind of small manufacturer common in western Canada, with no single real firm behind any of them. Table 4 gives their capabilities; the value scores and the reasoning behind them are in the downloadable inputs.

- **F1, high-mix metal fabricator.** About 60 staff; laser, press brake and welding cells; jobs quoted from customer drawings; an ERP with job costing; maintenance on paper; no data staff, but one ERP power user who builds reports. {F1V}
- **F2, batch chemical processor.** About 90 staff; jacketed batch reactors and a dryer; a distributed control system with five years of historian data; a laboratory information system; stable recipes; one process engineer who writes scripts. {F2V}
- **F3, food manufacturer and distributor.** About 120 staff; two packing lines, cold storage and its own delivery fleet; four years of sales by item and customer; refrigeration controllers that log temperatures; an IT contractor who looks after systems, not analytics. {F3V}

TABLE Capabilities of the three profiles. Each data domain shows two scores: data history (H) / data access (A). || Author's judgement on the anchors of Table 2. "Engineering" includes simulation cases, test results and quote and configuration history.
| Domain or criterion | F1 Fabricator | F2 Batch chemical | F3 Food |
{T3}

## Results

Table 5 and Figure 2 give the map for each profile with the base weights, and Figure 3 shows every value and readiness score.

TABLE First three use cases by priority, the start-here set, the use cases of highest value alone and the blocked use cases, by profile. || Use-case numbers are listed in Table 1. Priority P from Eq. (3) with base weights. In F3, U7 and U9 tie for first place at P = 5.00; U7 is listed first only because of its lower number.
| Profile | First three by priority | Start here | Highest value alone | Blocked |
{T4}

FIG fig2-value-readiness-maps || Value-readiness maps for the three profiles with the base weights. Each circle sits at its exact readiness; circles that would overlap are offset slightly up or down within their value row. Blocked use cases count as not ready whatever their readiness and are shown in the hatched strip on the left. A ring marks the first choice; in F3 two rings mark the tie between U7 and U9. || Three scatter charts, one per profile, with readiness from 3 to 5 on the horizontal axis and value at stake from 1 to 5 on the vertical axis, divided at readiness 4 and value 3.5 into four shaded zones: build foundations (upper left), start here (upper right), not now (lower left) and ready, lower value (lower right). A hatched strip on the left holds blocked use cases. Numbered circles mark the 14 use cases, coloured by track. In F1 the ringed first choice is 13, the quote and order intake agent, with 10, disruption rescheduling, also in start here; 1, 3 and 5 are in the blocked strip. In F2 the first choice is 3, the soft sensor, with 4 and 6 also in start here and nothing blocked. In F3 the first place is shared by 7, demand forecasting, and 9, vehicle routing, with 8 and 6 also in start here and nothing blocked. ||

**F1, the fabricator,** starts with the quote and order intake agent (P {P13}), followed by disruption rescheduling (P {P10}) and the knowledge copilot. Its three blocked use cases are all on the plant floor. Predictive maintenance lacks condition data and dated repairs; the soft sensor and the digital twin lack process data. Rescheduling is the marginal case. It enters the start-here zone with readiness {R10}, just above the threshold of 4, carrying a skills shortfall of two levels; had the firm's skills been scored 1 rather than 2, the shortfall would have been three and rescheduling would have been blocked. One judged score therefore decides whether the shop's second most valuable use case is a project or a foundation task, which is the strongest argument in this paper for checking scores against evidence.

**F2, the batch chemical processor,** starts with a soft sensor for its laboratory result (P {P3}), followed closely by recipe optimization (P {P4}) and energy management. It is the only profile whose first projects are on the plant floor, and the reason is visible in Table 4: it is the only one with a historian and paired laboratory data. Nothing is blocked.

**F3, the food manufacturer and distributor,** has four use cases in the start-here zone. Demand forecasting and vehicle routing tie for first at P 5.00, with nothing missing for either, followed by inventory optimization and energy management. Nothing is blocked. Its strengths are in sales history and its own fleet, and its first projects follow them. The tie is a real result, not a defect: the map cannot separate two use cases that are equally valuable and equally ready, and the choice between them belongs to the firm, for example on which one its people can absorb first.

Two patterns run across the profiles, and both should be read with the fact that the author chose the firms' strengths and their value scores together. First, the first choice by priority is always among the use cases of highest value; across the nine top-three places, readiness changed none, because no high-value use case in these profiles was blocked or far from ready. Second, blocking occurred only in F1, and only on the plant floor, where the fabricator has never collected machine or process data. Energy management was ready in all three profiles, because utility interval data is one of the few data sources a small firm has without doing anything; it is high in value wherever a plant heats, dries or refrigerates.

FIG fig3-readiness-by-profile || Value (V) and readiness (R) of every use case in each profile, with the base weights. Darker cells are more ready (colour scale below the grid); hatched cells are blocked; orange outlines mark the start-here zone. || Grid with the 14 use cases as rows and the three profiles as columns. Each cell gives the value score and the readiness, for example V 5 R 4.65 for the quote and order intake agent in F1. Hatched cells marked blocked: in F1, predictive maintenance, the soft sensor and the hybrid digital twin; none in F2 or F3. Outlined start-here cells: F1 disruption rescheduling and the quote agent; F2 soft sensor, recipe optimization and energy management; F3 energy management, demand forecasting, inventory optimization and vehicle routing. ||

## How Stable Is the First Choice?

A scoring method that uses weights invites the question of whether the answer is in the weights. Multi-criteria methods can be sensitive to small changes in weights, and a ranking should be tested against them before it is trusted [@triantaphyllou]. The scores themselves are judgements, which raises the same question for them. Six tests were run, each with 4,000 random draws per profile:

- **Weights varied moderately:** the five weights drawn at random around the base weights (from a Dirichlet distribution, a standard way of drawing random weights that add to 1, with concentration 20 times each base weight).
- **Any weighting:** weights drawn evenly over all possible weightings (a Dirichlet distribution with every concentration 1).
- **Requirement scores moved:** every requirement score of every use case moved up one level with probability 0.15 and down one level with probability 0.15, independently and within 1 to 5, with the base weights. These scores are common to all firms.
- **Firm's own scores moved:** the same for the firm's capability and value scores only, which are the scores a firm supplies itself.
- **All judged scores moved:** both together.
- **Any weighting and all scores moved.**

In addition, each weight was swept from 0 to 0.6 in steps of 0.01, with the others rescaled in proportion.

TABLE Stability of the first choice: share of runs in which the base first choice stays first, and share in which the first choice comes from the base start-here set. || 4,000 runs per profile and test; script valuemap_V2.py, seed 20261213. For F3 the base first place is a tie, so a run counts as kept when U7 or U9 comes first. Shares are rounded; 100% may stand for more than 99.5%.
| Test | F1 kept | F1 from start here | F2 kept | F2 from start here | F3 kept | F3 from start here |
{T5}

FIG fig4-first-choice-sensitivity || Which use case comes first in 4,000 runs of four of the sensitivity tests. Colours follow the tracks of Figure 2. In F3, U7 and U9 tie in the base case, so under any weighting U7 comes first only because of its lower number. || Three panels of stacked horizontal bars, one panel per profile and one bar per test: any weighting, requirement scores moved, firm's own scores moved, all judged scores moved. In F1 the quote and order intake agent (U13) is first in 100% of runs under any weighting and when only requirement scores move, 95% when the firm's scores move and 91% when all scores move. In F2 the soft sensor (U3) is first in 100%, 88%, 78% and 64% of runs, with recipe optimization (U4) taking most of the rest. In F3 demand forecasting (U7) and vehicle routing (U9) together are first in 100%, 97%, 84% and 84% of runs, with energy management (U6) and inventory optimization (U8) taking the rest. ||

No weighting changed the first choice. Under any weighting, the base first choice stayed first in every one of the 4,000 runs for all three profiles, and none of the one-weight sweeps changed it between 0 and 0.6 (Table 6, Figure 4). This is not evidence that the method is robust; for these inputs it follows from Eq. (2), because weights only scale shortfalls. The leading use cases had none for the weights to act on (U3 in F2, U7 and U9 in F3) or, in F1, only small ones on a use case that no other could match in value. The weights did reorder the middle of each list, where use cases carry shortfalls, by an average of at most {WMAX} places under any weighting. A firm whose candidates all carry shortfalls would see the weights matter, and should run the tests on its own inputs, which the tool does by default.

The judged scores mattered more. With every score free to move by one level, the first choice held in {S1}% of runs for F1, where the intake agent led clearly, and in {S2}% and {S3}% for F2 and F3, where two or more use cases were close. Moving only the firm's own scores, the ones a firm would supply, changed the first choice more often than moving only the requirement scores. What held almost always was the start-here set: the first choice came from it in {Z1}%, {Z2}% and {Z3}% of runs. For a decision about which project to start, that is the more useful result. In these profiles the map separated a short list of candidates from the rest reliably; which of the short list comes first depended on scores that a firm should check with evidence before it commits, for example by pulling the actual order history before claiming H 5 for forecasting.

CALLOUT In these profiles no weighting changed the first project, because the leaders had little or nothing missing. One-level changes in the judged scores did change it between close candidates, but rarely outside the start-here short list. Check the scores that separate the short list against evidence before debating the weights.

## Discussion

### 7.1 What the map adds

The value map differs from a maturity model in its unit of analysis. A maturity model scores the firm and implies that it should climb; the map scores pairs of firm and use case and names a first project together with the foundation work that would unblock the next. It also differs from a plain list of use cases ranked by value, although in these profiles the two agreed at the top. That agreement is partly built in, since the formula limits readiness for unblocked use cases to between 3 and 5, so it can change priority by a factor of about 1.3 at most, against a factor of about 2.2 for value. The map earns its place elsewhere: it explains why a use case is blocked or marginal and turns a "not yet" into a work list. For F1, predictive maintenance needs a year or more of condition data and dated repairs, which the firm could start collecting now at little cost while it works on quoting; rescheduling needs live job status from the shop floor and scheduling support it does not yet have.

In these profiles the reachable first projects ran on records the firm already keeps, which is the argument made in an earlier paper of this journal for AI agents [@j1056]. That does not mean plant-floor AI is out of reach. F2 shows the opposite case, and its distinguishing asset, a historian with paired laboratory data, is something a firm can build deliberately.

### 7.2 Limitations

The study has clear limits, and they should be read before its numbers are used.

- **The profiles are synthetic and the patterns partly built in.** The profiles are composites chosen to differ, not a sample, and all their scores, requirements, capabilities and values, are the author's judgement. The author chose each firm's strengths and its value scores together, so the agreement between value and readiness, and where blocking falls, follow partly from those choices. The results show how the method behaves; they are not evidence about how Canadian manufacturers should invest.
- **Single scores can decide results.** The F1 skills score shows how one level can move a use case between blocked and second place. The same applies to any score next to the blocking threshold or the zone lines.
- **Value is ordinal and coarse.** A score of 5 against 4 says nothing about the dollar difference. For a decision between close candidates, the value scores should be replaced by estimated annual savings with ranges, which the later papers of the series aim to supply for each use case.
- **The insensitivity to weights is structural.** Because readiness depends on shortfalls, any use case without shortfalls is immune to the weights, and the leaders here had few. It says nothing about inputs with larger gaps.
- **The blocking threshold is a choice.** A threshold of two would block more use cases, for example rescheduling in F1; one of four would block almost none. The threshold of three was chosen because a gap of three levels on the anchors of Table 2 corresponds to work that is a project in its own right.
- **Requirements are for a first version.** A full deployment of each use case needs more than Table 3 states. The map selects a starting point; it does not plan a program.
- **Interactions are ignored.** Use cases share foundations: a historian built for a soft sensor also serves the digital twin. The map scores each use case alone, so after a foundation investment the next project should be re-scored, not read from the first run.

### 7.3 Using the map

The scoring itself can be done in one working session. Score the capability table for the firm's own data domains and the three firm-wide criteria, against the anchors of Table 2, preferably with the people who keep the data; score value for the 14 use cases with whoever owns the money; run the tool; and check the evidence for every score that decides between the candidates in the start-here set or that sits one level from the blocking threshold. The tool prints the zones, the blocked use cases with their shortfalls and the stability of the first choice. A second person scoring separately is the cheapest test of the judged scores; an earlier paper of this journal used a simulation to illustrate how far two scorers can differ on the same evidence [@j10616].

## Conclusions

This paper proposed a reference architecture and a value map for choosing a first AI project in a small manufacturer, as the entry point, A1, to a series of 14 papers.

- The architecture has five layers, sensors and machines, edge and connectivity, data, models, and decisions and people, with governance and model upkeep across them. A first project needs one complete path through the layers, not a complete stack.
- The value map scores 14 use cases on value at stake and on readiness, where readiness comes from the shortfall between each use case's requirements and the firm's capabilities on data history, data access, process stability, a decision owner and skills. A shortfall of three levels on any criterion blocks a use case until a foundation project is done.
- For three synthetic profiles the first choices were the quote and order intake agent (fabricator), a soft sensor (batch chemical processor), and demand forecasting tied with vehicle routing (food manufacturer and distributor). Plant-floor use cases came first only for the firm with a historian and paired laboratory data.
- No weighting changed a first choice, because the leading use cases had few or no shortfalls for the weights to act on. Moving the judged scores by one level changed the first choice in up to {MAXCH}% of runs, but it stayed within the start-here short list in at least {MINZ}% of runs.
- Readiness changed none of the nine top-three places. Its practical value lay in naming what blocks the rest, and in showing that a single judged score, such as a fabricator's skills, can decide whether a valuable use case is a project or a foundation task.

The remaining papers of the series examine each use case in turn, with a model, a baseline and a cost, so that the coarse value scores of this map can be replaced by estimates a firm can test.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms, including use-case selection of the kind described here. Six of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the scoring tool, drawing the figures and drafting the text, and independent AI agents checked the references and reviewed the draft. The author set the method, scored every input and checked the results; the scores are his judgement and are given in full in the downloadable inputs.
"""

_w = _IN["base_weights"]
_sub = dict(
    T1=_T1, T1R=_T1R, T3=_T3, T4=_T4, T5=_T5,
    F1V="Value lies mainly in quoting (V 5) and in keeping promised dates when the shop is disrupted (V 4); because most work is quoted from customer drawings, a configurator would cover only repeat product families (V 3).",
    F2V="Value lies mainly in yield and off-specification batches (V 5) and in steam and drying energy (V 4).",
    F3V="Value lies mainly in perishable stock, forecasting and routing (V 5) and in refrigeration energy (V 4).",
    P13=f"{_r('F1', 'U13')['P']:.2f}", P10=f"{_r('F1', 'U10')['P']:.2f}", R10=f"{_r('F1', 'U10')['R']:.2f}",
    P3=f"{_r('F2', 'U3')['P']:.2f}", P4=f"{_r('F2', 'U4')['P']:.2f}",
    S1=_sens('F1', 'scores_noise', 'first_among_base_leaders'), S2=_sens('F2', 'scores_noise', 'first_among_base_leaders'), S3=_sens('F3', 'scores_noise', 'first_among_base_leaders'),
    Z1=_sens('F1', 'scores_noise', 'first_in_start_zone'), Z2=_sens('F2', 'scores_noise', 'first_in_start_zone'), Z3=_sens('F3', 'scores_noise', 'first_in_start_zone'),
    WMAX=f"{max(sum(_P[p]['sensitivity']['weights_wide']['mean_rank_shift'].values()) / len(_P[p]['sensitivity']['weights_wide']['mean_rank_shift']) for p in _P):.2f}",
    MAXCH=f"{max(100 - 100 * _P[p]['sensitivity'][k]['first_among_base_leaders'] for p in _P for k in ('scores_noise', 'combined')):.0f}",
    MINZ=f"{min(100 * _P[p]['sensitivity'][k]['first_in_start_zone'] for p in _P for k in ('scores_noise', 'combined')):.0f}",
)
for _k, _v in _sub.items(): BODY = BODY.replace("{" + _k + "}", _v)
