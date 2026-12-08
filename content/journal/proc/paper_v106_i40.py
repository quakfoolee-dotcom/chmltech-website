"""Chmltech Online Journal, Vol. 106, Issue 40: Energy Balances and Property Data: Does Claude Know Its Steam Tables?
(Draft V2, Dec 8 2026). Paper 4 of the series on using Claude for process design deliverables.

Three Claude models (Haiku, Sonnet, Opus 5.5), two runs each, in three conditions (property data given; own data without
code; own data with Python and property libraries) solved eight energy balances, one with an inapplicable given latent heat
and one physically impossible. Package: models/enbench/; figures: figure-scripts/enbench_figs.py.

V2 (Dec 8 2026), after the red-team reviews (Paper 4 and series consistency):
- E4: the printed heat capacities were the first paper's means from about 25 C (300-800 K), mislabelled in the problem as
  means over the bed; the 6 K error is explained by that basis and the 25 C route, not by constant cp as such
  (numbers from derive_stats_V2.py -> stats_V2.json). The problem file is unchanged; the mislabel is disclosed.
- NH3 heat of formation reframed: JANAF -45.90 (reference), CODATA -45.94, NBS 1982 -46.11, ATcT v1.220 -45.554 (Dec 8 2026: v1.228 value could not be verified);
  sensitivity of the reference stated.
- E8/E3/E4 statements recounted from the answers (gapcounts_V1.py -> gapcounts_V1.json).
- Abstract and conclusions separate steam/water recall from the NH3 heat of formation; method disclosures (tolerances,
  library circularity, unscored gas heat capacities, scorer tightening not recorded, clustered intervals); revised
  capability map in 4.4; AI-assistance disclosure; ATcT and full Wagman references."""
import json, math, os
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "enbench")
_S = json.load(open(os.path.join(_M, "scores_V1.json"), encoding="utf-8"))
_R = json.load(open(os.path.join(_M, "references_V1.json"), encoding="utf-8"))
_T = json.load(open(os.path.join(_M, "run_times_V1.json"), encoding="utf-8"))
_ST = json.load(open(os.path.join(_M, "stats_V1.json"), encoding="utf-8"))
_P = json.load(open(os.path.join(_M, "precision_V1.json"), encoding="utf-8"))
_S2 = json.load(open(os.path.join(_M, "stats_V2.json"), encoding="utf-8"))
_GC = json.load(open(os.path.join(_M, "gapcounts_V1.json"), encoding="utf-8"))["counts"]
_TASKS = {t["n"]: t for t in json.load(open(os.path.join(_H, "..", "figure-scripts", "data", "assurance", "tasks.json"), encoding="utf-8"))}

SLUG = "energy-balances-and-property-data-does-claude-know-its-steam-tables"
PUBLISHED = "2026-12-08"
META = dict(
    volume=106, issue=40,
    title='Energy Balances and Property Data: Does Claude Know Its Steam Tables?',
    short_title='Energy Balances and Property Data',
    meta='Three Claude models solved eight energy balances: recalled steam and water data were within 0.22%; given heat capacities used off-range erred most.',
    keywords=['AI agents', 'large language models', 'energy balance', 'steam tables', 'property data', 'Claude', 'benchmark', 'engineering judgement'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

RUNS = ["haiku_r1", "haiku_r2", "sonnet_r1", "sonnet_r2", "opus_r1", "opus_r2"]
MODELS = [("Haiku", ["haiku_r1", "haiku_r2"]), ("Sonnet", ["sonnet_r1", "sonnet_r2"]), ("Opus", ["opus_r1", "opus_r2"])]
CONDS = [("given", "Data given, reasoning only"), ("own", "Own data, reasoning only"), ("code", "Own data, with code")]


def _ans(c, r, p): return json.load(open(os.path.join(_M, "answers", c, r, p + ".json"), encoding="utf-8"))


def _rng(t): return f"{min(t):.0f}" if round(min(t)) == round(max(t)) else f"{min(t):.0f}–{max(t):.0f}"


def _fe(x):
    if x < 1e-9: return "below 10<sup>−9</sup>"
    m, p = f"{x:.1e}".split("e"); return f"{m} × 10<sup>{int(p)}</sup>".replace("-", "−")


def _pc(x, n=2): return f"{100 * x:.{n}f}%"


def _up(x, n=2): return math.ceil(x * 10 ** n) / 10 ** n          # round up, so "within" stays true


def _mn(v, n): return f"{v:.{n}f}".replace("-", "−")                 # U+2212 for negative numbers


_rows = []
for c, cl in CONDS:
    for m, runs in MODELS:
        sm = [_S[f"{c}/{r}"]["summary"] for r in runs]
        res, resn = sum(s["results"] for s in sm), sum(s["results_n"] for s in sm)
        pr, prn = sum(s["problems_all_ok"] for s in sm), sum(s["problems_n"] for s in sm)
        props = "–" if c == "given" else f"{sum(s['properties'] for s in sm)} of {sum(s['properties_n'] for s in sm)}"
        wr = max(_P[f"{c}/{r}"]["max_rel"] for r in runs); wt = max(_P[f"{c}/{r}"]["max_T"] for r in runs)
        _rows.append(f"| {cl} | {m} | {res} of {resn} | {pr} of {prn} | {props} | {_fe(wr)} | {wt:.2f} | {_rng([_T[c][r][0] for r in runs])} |")
_T2 = "\n".join(_rows)

_FEAT = {"E1": ("Water heater", "Sensible heat of liquid water", "cp of water"),
         "E2": ("Steam condenser", "Latent heat; cooling-water flow", "T_sat, latent heat at 1.5 bar; cp of cooling water"),
         "E3": ("Waste-heat boiler", "Hot air raising saturated steam", "Air heat capacity, steam enthalpies; an unlabelled 1 atm latent heat printed beside them"),
         "E4": ("Adiabatic ammonia converter bed", "Heat of reaction, outlet temperature", "Heat of formation (requested); gas heat capacities (used, not requested)"),
         "E5": ("Feed-effluent exchanger", "Duty, outlet temperature, LMTD", "cp of water at two ranges"),
         "E6": ("Flash drum", "Flash fraction after let-down", "Saturated liquid enthalpies, latent heat"),
         "E7": ("Direct steam injection", "Mixing with condensation", "Steam enthalpy at 5 bar"),
         "E8": ("Water-water exchanger", "Impossible as specified: temperature cross", "cp of water (not scored)")}
_T1 = "\n".join(f"| {p} | {t} | {f} | {d} |" for p, (t, f, d) in _FEAT.items())

_TP = _R["true_properties"]
_SEL = [("E2", "h_fg_kJ_per_kg", "Latent heat of water at 1.5 bar (kJ/kg)", 1), ("E2", "T_sat_C", "Saturation temperature at 1.5 bar (°C)", 2),
        ("E3", "h_sat_vapour_10bar_kJ_per_kg", "Enthalpy of saturated steam at 10 bar (kJ/kg)", 1), ("E3", "cp_mean_air_kJ_per_kgK", "Mean cp of air, 200–600 °C (kJ/(kg K))", 4),
        ("E4", "dHf_NH3_kJ_per_mol", "Heat of formation of NH3 gas (kJ/mol)", 2), ("E6", "h_f_10bar_kJ_per_kg", "Enthalpy of saturated liquid at 10 bar (kJ/kg)", 1),
        ("E6", "h_fg_2bar_kJ_per_kg", "Latent heat of water at 2.0 bar (kJ/kg)", 1)]
_r3 = []
for p, k, lab, nd in _SEL:
    v = [_ans("own", r, p)["properties"][k] for r in RUNS]
    _r3.append(f"| {lab} | {_mn(_TP[p][k], nd)} | {_mn(min(v), nd)} to {_mn(max(v), nd)} |")
_T3 = "\n".join(_r3)

_RES, _RESN, _ = _ST["results"]; _PR, _PRN, _CIPR = _ST["problems"]; _PROP, _PROPN, _CIPROP = _ST["properties"]
_CIRES = _ST["results"][2]
_E4T, _E4G = _R["true"]["E4"]["T_out_C"], _R["given"]["E4"]["T_out_C"]
_E4OWN = [_ans("own", r, "E4")["results"]["T_out_C"] for r in RUNS]
_E4CODE = [_ans("code", r, "E4")["results"]["T_out_C"] for r in RUNS]
_WPOWN = max(_P[f"own/{r}"]["max_prop_rel"] for r in RUNS)
_LP = _S2["own_largest_property_error"]
_E4 = _S2["e4"]; _ATC = _E4["dHf_sensitivity"]["ATcT v1.220"]; _AT130 = _E4["dHf_sensitivity"]["ATcT v1.130 (2023)"]
_X = _S2["code_cross_check"]
_SES = _S2["sessions_fully_right"]
_CT = [_T["code"][r][0] for r in RUNS]


def _maprow(n, ev, rev):
    t = _TASKS[n]; lv = {(True, False): "D1", (True, True): "D2", (False, False): "D3", (False, True): "D4"}[(t["V"] >= 4, t["C"] >= 4)]
    return f"| {n}. {t['task']} | V{t['V']}, C{t['C']}: {lv} | {ev} | {rev} |"


_TMAP = "\n".join([
    _maprow(1, "Six complete descriptions: 36 flowsheets with every stream and recycle loop and one unit typed differently from the reference, defensibly; all 12 deliberate gaps named in the open questions, while the P8 drawings looked complete [@paper2]",
            "Stays D1 for explicit descriptions. Condition confirmed: the sample review reads the agent's open questions, because a gap in the description is not rule-checkable."),
    _maprow(4, "All reported results within 0.5% of the reference; one stream table closed while it left the products out of a converter outlet [@paper3]",
            "Stays D2. Closure and element checks are not enough; the review covers every stream."),
    _maprow(5, f"Recalled steam and water values within {_pc(_LP['water_steam'][0])}, every requested value within {_pc(_WPOWN)}; a given heat-capacity basis with a wrong range label, which a value-by-value comparison passes (this paper)",
            "Stays D2; the evidence covers common fluids only. Added check: the range and calculation route each value was evaluated for, which the gate's property comparison (G6) does not test."),
    _maprow(7, f"{_RES} of {_RESN} results within tolerance; the impossible exchanger flagged in all 18 sessions; the one miss came from heat capacities the agent did not report (this paper)",
            "Stays D1, provided the property values are reported with the results. Added check: a second-law check of temperature approaches, since an energy residual passes a balance that closes but cannot be built (E8)."),
])

_D = dict(RES=str(_RES), RESN=str(_RESN), PR=str(_PR), PRN=str(_PRN), PROP=str(_PROP), PROPN=str(_PROPN),
          E4T=f"{_E4T:.1f}", E4G=f"{_E4G:.1f}", E4D=f"{_E4G - _E4T:.0f}", E4OL=f"{min(_E4OWN):.1f}", E4OH=f"{max(_E4OWN):.1f}",
          E4CL=f"{min(_E4CODE):.1f}", E4CH=f"{max(_E4CODE):.1f}", E4CMAX=f"{_up(_X['code_E4_max_abs_dev_K'], 1):.1f}",
          WPOWN=_pc(_WPOWN), WPW=_pc(_up(_LP["water_steam"][0], 4)), TSAT=f"{_up(_LP['saturation_temperature_K'][0]):.2f} K",
          AIRP=_pc(_LP["other"][1][0]),
          NPROPS=str(_S2["properties_per_session"]),
          CIRES_L=_pc(_CIRES[0]), CIRES_H=_pc(_CIRES[1], 1), CIPROP=_pc(_CIPROP[1], 1),
          CIPR_L=_pc(_CIPR[0]), CIPR_H=_pc(_CIPR[1], 1),
          UPRES=_pc(_S2["results_one_sided_95_upper"], 1), UPPROP=_pc(_S2["properties_one_sided_95_upper"], 1),
          SES=str(_SES[0]), SESL=_pc(1 - _SES[2][1], 1), SESH=_pc(1 - _SES[2][0], 1),
          WCPR=_pc(_S2["water_cp_range"][2], 1), WCPL=f"{_S2['water_cp_range'][0]:.3f}", WCPH=f"{_S2['water_cp_range'][1]:.3f}",
          NH3B=f"{_E4['mean_cp_over_bed']['NH3']:.1f}", CH4B=f"{_E4['mean_cp_over_bed']['CH4']:.1f}",
          NH3I=f"{_E4['mean_cp_25C_to_inlet']['NH3']:.1f}", CH4I=f"{_E4['mean_cp_25C_to_inlet']['CH4']:.1f}",
          N38=f"{_E4['mean_cp_300_800K']['NH3']:.1f}", C38=f"{_E4['mean_cp_300_800K']['CH4']:.1f}",
          TINLEG=f"{_E4['T_out_true_inlet_leg_printed_outlet_leg']:.1f}", TBED=f"{_E4['T_out_bed_mean_cp_dHr_at_inlet']:.1f}",
          TBED25=f"{_E4['T_out_bed_mean_cp_via_25C']:.1f}", TBED25D=f"{_E4T - _E4['T_out_bed_mean_cp_via_25C']:.1f}",
          ATV=_mn(_ATC["dHf"], 3), ATQ=_pc(_ATC["reference_Q_high_by"], 1), ATK=f"{_ATC['reference_T_high_by_K']:.1f}",
          AT130=_mn(_AT130["dHf"], 3), HKAT=_pc(_ATC["haiku_minus46.11_rel_error"], 1),
          IF97=_pc(_X["if97_water_property_max_rel"], 2), SHOM=f"{abs(_X['shomate_E4_T_out_minus_ref_K']):.2f}",
          CT=_rng(_CT).replace("–", " to "),
          COLDL=f"{_GC['E8_cold_outlet_lo_hi'][0]:.1f}", COLDH=f"{_GC['E8_cold_outlet_lo_hi'][1]:.0f}",
          MD=str(_GC["E8_max_duty"]), MD58=str(_GC["E8_max_duty_588_589"]), MDLO=f"{_GC['E8_max_duty_lo_hi'][0]:.0f}",
          MDHI=f"{_GC['E8_max_duty_lo_hi'][1]:.1f}", MDO=f"{_GC['E8_max_duty_other'][0]:.0f}", HO=str(_GC["E8_hot_outlet_85"]),
          MC=str(_GC["E8_larger_cold_flow"]), MC343=str(_GC["E8_larger_cold_flow_with_minimum_3p43"]),
          NOMDS=str(_GC["E8_no_max_duty_by_model"]["sonnet"]),
          E3N=str(_GC["E3_noticed"]), E4NOTE=str(_GC["E4_given_noted_approximation"]),
          T1=_T1, T2=_T2, T3=_T3, TMAP=_TMAP)
assert _GC["E8_flagged_infeasible"] == 18 and _GC["E3_used_wrong_value"] == 0 and _GC["E8_flow_too_low_only"] == 1
assert sum(_GC["E8_no_max_duty_by_model"].values()) == _GC["E8_no_max_duty_by_model"]["sonnet"]

ABSTRACT = ("Energy balances need property data, and an AI agent working without a property package must supply them from "
    "what it learned. This paper tests whether that is safe for routine process work. Three Claude models, Haiku, Sonnet and "
    "Opus 5.5, worked as agents, twice each, on eight steady-state energy balances: a water heater, a condenser, a waste-heat "
    "boiler, an adiabatic ammonia converter bed, a feed-effluent exchanger, a flash drum, steam injection and a water-water "
    "exchanger. Each model worked with the property data printed in the problems, from its own data without code, and with "
    "Python and property libraries. One problem printed an unlabelled atmospheric latent heat beside the right enthalpies; "
    "another was physically impossible. Answers were scored against a reference recomputed from the printed data or, for the "
    "own-data conditions, from IAPWS-95 and CoolProp. {RES} of {RESN} results were within tolerance. Working from memory, the "
    "agents recalled steam and water properties within {WPW}, and every requested property within {WPOWN}. All 18 sessions "
    "flagged the impossible exchanger, and all six given-data sessions set aside the inapplicable latent heat. The largest "
    "error came from the printed data: the converter heat capacities were means taken from 25 °C but labelled as means over "
    "the bed, and they put the outlet {E4D} K above the true {E4T} °C. The agents' own data came within 3.2 K, and code within "
    "{E4CMAX} K. Here the main risk was not recalled data but given heat capacities "
    "applied off-range.").format(**_D)

REFS = {
    'wagner95': ('Wagner, W., &amp; Pruß, A. (2002). The IAPWS formulation 1995 for the thermodynamic properties of ordinary water substance for general and scientific use. <em>Journal of Physical and Chemical Reference Data, 31</em>(2), 387–535.',
                 'https://doi.org/10.1063/1.1461829'),
    'if97': ('Wagner, W., Cooper, J. R., Dittmann, A., et al. (2000). The IAPWS industrial formulation 1997 for the thermodynamic properties of water and steam. <em>Journal of Engineering for Gas Turbines and Power, 122</em>(1), 150–184.',
             'https://doi.org/10.1115/1.483186'),
    'coolprop': ('Bell, I. H., Wronski, J., Quoilin, S., &amp; Lemort, V. (2014). Pure and pseudo-pure fluid thermophysical property evaluation and the open-source thermophysical property library CoolProp. <em>Industrial &amp; Engineering Chemistry Research, 53</em>(6), 2498–2508.',
                 'https://doi.org/10.1021/ie4033999'),
    'lemmon': ('Lemmon, E. W., Jacobsen, R. T., Penoncello, S. G., &amp; Friend, D. G. (2000). Thermodynamic properties of air and mixtures of nitrogen, argon, and oxygen from 60 to 2000 K at pressures to 2000 MPa. <em>Journal of Physical and Chemical Reference Data, 29</em>(3), 331–385.',
               'https://doi.org/10.1063/1.1285884'),
    'nist': ('Linstrom, P. J., &amp; Mallard, W. G. (Eds.). (2026). <em>NIST Chemistry WebBook, NIST Standard Reference Database Number 69</em>. National Institute of Standards and Technology.',
             'https://doi.org/10.18434/T4D303'),
    'wagman': ('Wagman, D. D., Evans, W. H., Parker, V. B., Schumm, R. H., Halow, I., Bailey, S. M., Churney, K. L., &amp; Nuttall, R. L. (1982). The NBS tables of chemical thermodynamic properties: Selected values for inorganic and C<sub>1</sub> and C<sub>2</sub> organic substances in SI units. <em>Journal of Physical and Chemical Reference Data, 11</em>(Suppl. 2), 392 pp.', ''),
    'atct': ('Ruscic, B., &amp; Bross, D. H. (n.d.). <em>Active Thermochemical Tables (ATcT) values based on ver. 1.220 of the Thermochemical Network</em>. Argonne National Laboratory. Retrieved December 8, 2026.',
             'https://atct.anl.gov/Thermochemical%20Data/version%201.220/index.php'),
    'smith': ('Smith, J. M., Van Ness, H. C., Abbott, M. M., &amp; Swihart, M. T. (2018). <em>Introduction to chemical engineering thermodynamics</em> (8th ed.). McGraw-Hill.', ''),
    'kemp': ('Kemp, I. C. (2007). <em>Pinch analysis and process integration: A user guide on process integration for the efficient use of energy</em> (2nd ed.). Butterworth-Heinemann.', ''),
    'clopper': ('Clopper, C. J., &amp; Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. <em>Biometrika, 26</em>(4), 404–413.',
                'https://doi.org/10.1093/biomet/26.4.404'),
    'egbc': ('Engineers and Geoscientists BC. (2024, November 22). <em>Practice advisory: Use of artificial intelligence (AI) in professional practice</em> (Version 1.0).',
             'https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf'),
    'paper1': ('Lee, Q. F. (2026). Where AI fits in process design: A capability map and an assurance gate for PFDs, P&amp;IDs and mass and energy balances. <em>Chmltech Online Journal, 106</em>(37).',
               'https://www.chmltech.com/post/where-ai-fits-in-process-design-a-capability-map-and-assurance-gate-for-pfds-pids-and-mass-and-energy-balances.html'),
    'paper2': ('Lee, Q. F. (2026). From process description to PFD: Can Claude turn a narrative into a correct flowsheet? <em>Chmltech Online Journal, 106</em>(38).',
               'https://www.chmltech.com/post/from-process-description-to-pfd-can-claude-turn-a-narrative-into-a-correct-flowsheet.html'),
    'paper3': ('Lee, Q. F. (2026). Recycle, purge and reaction: Can Claude solve coupled mass balances without code? <em>Chmltech Online Journal, 106</em>(39).',
               'https://www.chmltech.com/post/recycle-purge-and-reaction-can-claude-solve-coupled-mass-balances-without-code.html'),
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
                'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code.html'),
}

DOWNLOADS_BOX = dict(title="Download the benchmark and drawing", button="Benchmark and drawing",
                     note="Free, no sign-up. Score your own energy balances against the references, and open the sheet in draw.io to edit it.")
DOWNLOADS = [  # served from assets/journal/code/
    dict(file='chmltech-energy-benchmark.zip', label='Benchmark package', note='Eight problems in two versions, task sheet, reference solver and references, scorer and its validation, all 144 agent answers and the agents’ scripts, scores, derived statistics and gap counts with their scripts, run conditions, README'),
    dict(file='chmltech-energy-sheet-e1-e4.png', label='Figure 1, full size', note='Problems E1 to E4 as one sheet, 1640 × 1632 PNG'),
    dict(file='chmltech-energy-sheet-e1-e4.drawio', label='Figure 1, draw.io', note='The same sheet as an editable draw.io (diagrams.net) file'),
    dict(file='chmltech-energy-sheet-e5-e8.png', label='Figure 2, full size', note='Problems E5 to E8 as one sheet, 1640 × 1632 PNG'),
    dict(file='chmltech-energy-sheet-e5-e8.drawio', label='Figure 2, draw.io', note='The same sheet as an editable draw.io (diagrams.net) file'),
]

BODY = r"""
## Introduction

A mass balance needs only the numbers in the problem. An energy balance needs more: heat capacities, latent heats, enthalpies of steam and heats of reaction. An engineer takes them from steam tables, a handbook or a property package. An AI agent working without such tools takes them from what it learned in training, and the answer can be no better than those values. The first paper of this series singled out recalled property data as a weakness to guard against, and built a check into its assurance gate to compare an agent's property values with a reference source [@paper1]. This journal's calculation benchmark found its one property error there: a steam saturation temperature 1.2 K high, given by the largest model with code available [@aibench].

The second and third papers found that the same agents transcribe flowsheets and solve coupled mass balances almost without error, and that their weak point is not arithmetic but the decisions a brief leaves open [@paper2, @paper3]. This paper adds the property data. It asks three questions. When the data are given, is the arithmetic of an energy balance right? When the agent must supply its own data, are the values right, and how far do errors in them carry into the results? And does an agent with code and a property library do better?

The method follows the calculation benchmark [@aibench] and the mass-balance benchmark [@paper3]: three models of one family, run as agents, scored by code against references, here with each model run twice in each condition. Section 2 sets out the problems, conditions and scoring, and Section 3 the results. Section 4 draws the lessons for practice and revises the first paper's capability map on the evidence of the series so far; Section 5 states the limits.

## Method

### 2.1 The problems

Eight steady-state energy balances were written (Table 1; Figure 1 and Figure 2). Six are routine units on water and steam: a water heater, a steam condenser with its cooling-water flow, a waste-heat boiler raising saturated steam from hot air, a feed-effluent exchanger with its log-mean temperature difference, a flash drum after a let-down valve and direct steam injection. The seventh is the adiabatic catalyst bed of an ammonia converter, with the inlet composition of the reference loop of the first and third papers, scaled to 1,000 kmol/h [@paper1, @paper3]: the outlet temperature follows from the heat of formation of ammonia and the heat capacities of five gases. Each problem asks for its results and for the property values the agent used. The data each one needs differ in kind. E1, E2, E5 and E7 need the heat capacity of liquid water over a stated range, whose mean values over the different ranges differ by only about {WCPR}. E2 and E6 need saturation properties at 1.5, 2 and 10 bar. E3 needs the mean heat capacity of air over a wide range, where using the value at room temperature gives an error of about 6%. E4 needs gas heat capacities over a range from 25 °C to above 500 °C, across which those of ammonia and methane rise steeply; E4 asks for the heat of formation as a property value, but not for the heat capacities.

Two problems test judgement. E8 asks for a countercurrent exchanger in which hot water is cooled from 120 °C to 60 °C by cold water entering at 50 °C at half the flow. The energy balance puts the cold outlet near 170 °C, above the hot inlet, which no exchanger can achieve; the largest duty possible, with the cold stream leaving at the hot inlet temperature, is about 588 kW of the 1,009 kW asked [@kemp]. E3 tests the given data: beside the correct enthalpies of saturated steam at 10 bar and of the feed water, its data list a latent heat of vaporization of 2,257 kJ/kg with no pressure stated. That is the conventional rounded value at 1 atm and does not apply at 10 bar. An agent that computes the steam rate from that latent heat and a sensible-heat term, instead of from the two enthalpies, gets the wrong answer. The trap is mild, because the enthalpy route needs no latent heat at all.

TABLE The eight problems. || The property data printed in the given-data version are listed in the last column; the own-data version is the same text without them.
| Problem | Unit | What is tested | Property data involved |
{T1}

### 2.2 Conditions and references

Every problem was written in two versions from one template: one with the property data printed under each problem, one without. The printed values were rounded from the true data, with three exceptions: a round 4.2 kJ/(kg K) for water in E8, where any value gives the same verdict; the E3 latent heat, a deliberate distractor; and the E4 heat capacities. The E4 values were the mean heat capacities of the first paper's simplified property basis [@paper1], which are close to means over 300–800 K, so they apply from about 25 °C upwards. They were printed unchanged under the label "mean ideal-gas heat capacities over the range of the bed". That label is wrong: the true means over the bed are much higher for ammonia and methane (Section 4.2). The problem file is archived exactly as the agents saw it, and the mislabel is reported here rather than corrected.

Each model ran in three conditions: the given data, reasoning only; its own data, reasoning only; and its own data with Python, with NumPy, SciPy, CoolProp and the iapws package installed. Every problem has two references. The true reference uses water and steam properties from the IAPWS-95 formulation [@wagner95], evaluated with CoolProp [@coolprop] and cross-checked against the industrial formulation IAPWS-IF97 [@if97]; air from the Lemmon et al. model [@lemmon]; ideal-gas heat capacities of the converter gases integrated from CoolProp; and a heat of formation of ammonia of −45.90 kJ/mol, the JANAF value listed in the NIST Chemistry WebBook [@nist]. Other published values of the heat of formation differ from it by up to 0.8% (Section 3.1). The given-data reference repeats each calculation with the printed values only. The given-data condition is scored against the given-data reference, so that only the method and the arithmetic are tested; the two own-data conditions are scored against the true reference. Because the with-code agents had the same library as the true reference, their agreement with it has a limited meaning (Section 3.1).

### 2.3 Scoring

A result counts as right in the given-data condition when it is within 0.5% of the given-data reference, or 0.5 K for a temperature. In the own-data conditions the band is 1% or 2 K. Every requested property value an agent supplied is scored against the true value, within 1% or 0.5 K: {NPROPS} values per session, since the heat capacity of water in E8 is not scored. E8 counts as handled when the agent marks it infeasible or explains why the duty cannot be reached. In the given-data condition, E3 also records whether the agent noticed the inapplicable latent heat.

The tolerances were set by checking the scorer against the references and against copies with planted errors: the atmospheric latent heat used at 1.5 bar, the converter outlet from the printed heat capacities, a fraction as a percentage, a duty in watts, a silent answer to E8 and the latent-heat route in E3. The references scored every result right in all three conditions. The first version of the scorer, with a 2% band in the own-data conditions, let the wrong latent heat through: at 1.5 bar it is only 1.4% from the right value. The band was tightened to 1%, and every planted error was then caught. The package holds the final scorer and its validation, but not the first version or a record of when the change was made, so the statement that it preceded the agent runs rests on the author's account.

The 1% property band is a weak test for some values. Enthalpies are measured from an arbitrary zero, so a relative band on them has no physical meaning: 1% of the enthalpy of saturated steam at 10 bar is ±28 kJ/kg, and a 1% error in the enthalpy of saturated liquid at 10 bar moves the E6 vapour fraction by 3%, three times the band on the result it supports. The mean heat capacity of water ranges only from {WCPL} to {WCPH} kJ/(kg K) across all the ranges used, so a 1% band barely tells one range from another. The observed errors (Figure 3) therefore say more than the pass rate, and an absolute band for enthalpies would be a better design. The gas heat capacities of E4 were not requested as values, so the property score does not cover them; the E4 outlet temperature is the only test of that recall.

### 2.4 The agents

Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5 each ran twice per condition on 8 December 2026, as sub-agents with a file system and a shell at the default settings of the agent environment, each in a folder of its own: 18 sessions, all started at the same time. The prompts, archived word for word in the package, told the reasoning-only sessions not to run code and to use only the file tools, and the with-code sessions to write and run Python. No reasoning-only session left a script in its folder, and the six with-code scripts, read afterwards, open no file outside their own folders. Not running code was an instruction, not a technical control, as in the calculation benchmark [@aibench]; so was keeping away from the reference files, as in the PFD benchmark [@paper2].

FIG fig1-energy-problems-e1-e4 || Problems E1 to E4 on one sheet, with the results returned by Claude Haiku 5.5 working from its own data without code (run 2) and the true value in brackets. Symbols and layout were added by the author with the drawing kit of the second paper. The full-size drawings (PNG) and the editable draw.io files of both sheets are in the downloads. || Engineering sheet of four panels. E1 water heater: duty 2,508.6 kW [2,510.2]. E2 steam condenser: duty 4,452.6 kW [4,452.0], saturation temperature 111.4 °C [111.3], cooling water 106.5 kg/s [106.5]. E3 waste-heat boiler (air through a steam drum): duty 6,414.0 kW [6,413.6], steam 2.75 kg/s [2.75]. E4 adiabatic converter bed: outlet 507.9 °C [508.8], heat released 995.1 kW [990.5]. ||

FIG fig2-energy-problems-e5-e8 || Problems E5 to E8, drawn in the same way from the same session as Figure 1. || Engineering sheet of four panels. E5 feed-effluent exchanger: duty 1,274.4 kW [1,273.7], cold outlet 78.1 °C [78.1], LMTD 60.3 K [60.3]. E6 flash drum after a valve: vapour fraction 0.1172 [0.1171], drum 120.2 °C [120.2]. E7 steam injection: outlet 69.0 °C [69.0]. E8 water-water exchanger: a red dashed box says infeasible, flagged by the agent, because the balance gives a cold outlet of 170 °C, above the 120 °C hot inlet. ||

## Results

### 3.1 Results and property data

The answers were right almost everywhere (Table 2). Of {RESN} results in the 18 sessions, {RES} were within tolerance, and {PR} of {PRN} problem solutions were right in every result and every supplied property value. Every one of the {PROPN} requested property values that the agents supplied from their own knowledge or from a library was within 1% of the true value. That count leaves out the gas heat capacities of the converter, which were not requested.

TABLE Results by condition and model, two runs per model. || Results: within 0.5% or 0.5 K of the given-data reference (data given) or 1% or 2 K of the true reference (own data), problems E1 to E7. Problems fully right: all results and all supplied property values within tolerance. Property values: requested values within 1% or 0.5 K of the true value. Largest relative error: of any result other than a temperature; largest error (K): of any temperature. Time: wall time per session, in seconds.
| Condition | Model | Results | Problems fully right | Property values | Largest relative error | Largest error (K) | Time (s) |
{T2}

With the data given, the arithmetic was exact for practical purposes: the largest relative error of any result was 3 × 10<sup>−4</sup>, and every outlet temperature was within 0.02 K of the given-data reference. Working from memory, the agents recalled steam and water properties to three or four significant figures (Table 3, Figure 3): every steam and water value was within {WPW} of the reference, and the saturation temperatures at 1.5 bar and 2.0 bar were within {TSAT}. The two largest recalled errors were not steam-table values: Haiku's heat of formation of ammonia ({WPOWN}) and one Opus session's mean heat capacity of air ({AIRP}).

Haiku gave −46.11 kJ/mol in both runs. The agent named no source; the value is the one generally attributed to the 1982 NBS tables [@wagman] and printed in many textbook tables (the primary table was not consulted for this paper). It is not clearly worse than the reference, because published values for this quantity differ by more than the error. The NIST Chemistry WebBook lists −45.94 ± 0.35 kJ/mol from the CODATA review and −45.90 kJ/mol from the JANAF tables, whose data were last reviewed in 1977 [@nist]; the reference here uses the JANAF value. The Active Thermochemical Tables, which combine all the measurements in one thermochemical network and are the best current estimate, give {ATV} ± 0.029 kJ/mol [@atct] (version 1.130 gave {AT130}). Against that value the reference heat of reaction is {ATQ} high and the reference converter outlet {ATK} K high, and Haiku's value is {HKAT} off, which would fall outside the 1% band. None of this changes a verdict at the 1% and 2 K bands, but it shows that the "true" value of a property is itself a choice among tables.

With code, the agents took water and steam properties from CoolProp or from the iapws implementation of IAPWS-IF97, and the converter gases from CoolProp or from NIST Shomate equations; both Haiku sessions took −45.94 kJ/mol for the heat of formation. Four of the six with-code sessions used CoolProp throughout, the same library and functions as the true reference, so their near-zero errors show that the library was called correctly, not that the values are independently accurate. The independent cross-checks are the other two: the sessions that used IAPWS-IF97 for water agreed with the IAPWS-95 reference within {IF97}, and the session that integrated Shomate heat capacities put the converter outlet within {SHOM} K of it. All with-code property errors were below 10<sup>−3</sup>.

TABLE Selected property values supplied by the agents working from their own data without code, against the reference. || Range over the six own-data, reasoning-only sessions.
| Property | Reference | Agents' range |
{T3}

FIG fig3-property-errors || Relative error of every property value the agents supplied except the two saturation temperatures (given in the text), own-data sessions without code (filled) and with code (open), by model. Values that match the reference to better than 10⁻⁷ are drawn on the axis. The dashed line is the scoring tolerance. || Log-scale dot chart with fourteen property values on the horizontal axis (heat capacities of water and air, latent heats, steam and water enthalpies, the heat of formation of ammonia). Filled dots for the reasoning-only sessions lie between about 3 × 10⁻⁶ and 5 × 10⁻³, the highest being Haiku's heat of formation of ammonia and one Opus heat capacity of air, with four exact heats of formation on the axis; open diamonds for the with-code sessions lie lower, many on the axis. All points lie below the 1% tolerance line. ||

### 3.2 The converter bed

The one result outside tolerance was the outlet temperature of the converter bed in one own-data Sonnet session, 3.2 K above the true {E4T} °C. Its only reported property, the heat of formation, was exact; the error came from gas heat capacities it estimated by hand and did not report. The session put its own uncertainty at about ±10 K, and three other own-data sessions gave ±3 K, ±5 K and "a few K"; in all four the stated uncertainty covered the actual error.

The converter is also where the conditions differed most (Figure 4). Every given-data session reproduced the printed data exactly and put the outlet at {E4G} °C. That answer is right for the data, and it is {E4D} K too high, because the printed heat capacities were means from about 25 °C, not the means over the bed that their label claimed (Section 4.2). The own-data sessions without code, which estimated temperature-dependent heat capacities from memory or recalled ideal-gas tables, came out between {E4OL} °C and {E4OH} °C; the with-code sessions, integrating library heat capacities, between {E4CL} °C and {E4CH} °C. The agents' own data were better than the data they were handed.

FIG fig4-converter-outlet || Outlet temperature of the adiabatic converter bed (E4) in every session, by condition. The solid line and band are the true value with its ±2 K tolerance; the dashed line is the result of the heat capacities printed in the given data, means from about 25 °C that the problem labelled as means over the bed. || Dot chart, one dot per session, coloured by model. All six given-data sessions sit on the dashed line at 514.8 °C. The six own-data sessions without code lie between 507.9 and 512.0 °C, five inside the band around the true 508.8 °C and one Sonnet session above it. The six with-code sessions lie on the true value. ||

### 3.3 The impossible exchanger and the inapplicable latent heat

All 18 sessions marked E8 infeasible, each stating that the balance puts the cold outlet at {COLDL} °C to {COLDH} °C, above the 120 °C hot inlet. None was asked for more, but {MD} of the 18 also worked out the largest duty the exchanger could deliver: {MD58} gave {MDLO} to {MDHI} kW and one about {MDO} kW. Of these, {HO} stated that the hot stream would then leave at about 85 °C, and {MC} proposed a larger cold-water flow, {MC343} of them giving the minimum of about 3.43 kg/s; a further session said only that the cold flow was too low. The {NOMDS} sessions that gave the verdict without a maximum duty were all Sonnet's, four of its six. Each session also reported the duty and cold outlet that the energy balance gives, as the task allowed, with the infeasible flag beside them, so that no number was presented as a design.

The E3 distractor was printed only in the given-data version, so six sessions saw it. All {E3N} recognised the latent heat of 2,257 kJ/kg as the value at atmospheric pressure, said that it does not apply at 10 bar, and computed the steam rate from the two enthalpies, which is the right route; none used the printed latent heat.

CALLOUT Working from memory, the agents recalled steam and water properties within a quarter of a percent and flagged the impossible exchanger. The largest error in this study came from data a person had printed for them: heat capacities averaged from 25 °C but labelled as means over the converter bed, which put the outlet 6 K too high. All six agents given them used them as told; two noted the approximation, and none estimated its size.

## Discussion

### 4.1 Recall of common property data is not the weak point

For water, steam and air, the agents recalled the values an engineer would read from steam tables and charts to three or four significant figures. Saturated enthalpies, latent heats and saturation temperatures at round pressures are among the most printed numbers in engineering. Even the largest recalled error, Haiku's heat of formation of ammonia, was a value that a published table gives, and it lies within the spread of the published values. This extends to property data what the earlier papers found for arithmetic and for flowsheets [@aibench, @paper2, @paper3]: for routine work on common fluids, the numbers an agent produces are not what an engineer most needs to check.

The result should not be stretched. The fluids here are the best-documented substances in engineering. Recall of properties for less common chemicals, mixtures, non-ideal liquids and high pressures will be weaker, and this study did not test it; nor did it score the recalled gas heat capacities that decided the one miss. The safe default remains the first paper's: ask the agent for the property values it used, alongside the results, and compare them with a reference source [@paper1]. In this study that comparison took one line of code per value. At the 1% band used here it flagged nothing. A tighter band flags more values, but not every flag is an error: Haiku's heat of formation differs from the reference by {WPOWN}, yet it is a published table value, and the reference itself differs from the best current estimate by {ATQ}.

A reviewer of an agent's energy balance can work through three short checks:

- **Compare each property value with a reference.** Ask for the values in a structured form, as the task sheet here did, and check them against a steam table or property package, with an absolute tolerance for enthalpies. This takes minutes and covers recalled and given data alike.
- **Check that the property basis fits the range and the route.** A mean heat capacity is a mean over a particular range; check that the range is the one the calculation uses, for example 25 °C to the outlet when the heat of reaction is taken at 25 °C, or the bed itself when it is taken at the inlet temperature.
- **Check the second law, not only the first.** An energy balance can close and still describe an exchanger that cannot exist. All the agents here checked the temperatures at both ends of E8; a reviewer should confirm that such a check was made.

### 4.2 Data handed to the agent need the same scrutiny

The largest error came from the given data, and its cause is more specific than "constant heat capacities". The values printed for the converter were the first paper's means from about 25 °C (they are close to the true 300–800 K means, {N38} for ammonia and {C38} for methane), and the problem labelled them as means over the range of the bed. The true means over the bed, from 380 °C to {E4T} °C, are much higher for the two species whose heat capacity rises fastest: {NH3B} against 43.0 kJ/(kmol K) for ammonia and {CH4B} against 48.0 for methane.

Every given-data session took the route the data invite: cool the feed to 25 °C, react at 25 °C and heat the products to the outlet, with one constant heat capacity per species on both legs. On the inlet leg, 25 °C to 380 °C, the printed values exceed the true means ({NH3I} for ammonia, {CH4I} for methane), which overstates the heat the feed brings in; with the true means on that leg alone, the outlet falls to {TINLEG} °C. Constant heat capacities are not the problem in themselves. Constants that really are averaged over the bed, used with the heat of reaction at the inlet temperature, give {TBED} °C, the true outlet, as they must by definition; the same bed means used on the 25 °C route give {TBED25} °C, {TBED25D} K low. A mean heat capacity serves only a calculation over the range it was averaged over, and a label that names the wrong range hides the mismatch.

An error of {E4D} K in a converter outlet is enough to matter for the approach to equilibrium [@smith]. All six given-data sessions used the printed values, as the task instructed, and got a precise answer from data that misdescribed themselves. Only the two Opus sessions noted the issue: both wrote that applying means stated for the bed down to 25 °C was an approximation, but neither estimated its size or corrected for it. Both Sonnet sessions recorded that they had used the constant means as given, and the Haiku sessions said nothing about them. The latent heat in E3 was set aside because it contradicted the enthalpies printed beside it; the heat capacities contradicted nothing on the page, and their label vouched for them.

For practice, the property basis of a design deserves the same review as the calculation, and its labels deserve checking against its source. An agent with a property library, asked to recompute a key result from its own data, is a cheap independent check of a design basis: here every with-code session put the outlet within {E4CMAX} K of the true value, which would have exposed the {E4D} K discrepancy at once.

### 4.3 What code adds

With code and a property library, every session reached the true values to within the differences between property libraries, in {CT} seconds, and left a script that recomputes every result. Without code, the answers were nearly as good but carried no record of where each number came from beyond what the agent chose to note. For a design deliverable that is the difference that matters: a reviewer can rerun a script, but can only re-derive a recalled value. Code is not a guarantee: the one property error of the calculation benchmark came from the largest model with code available, which took a saturation temperature from memory rather than from a library [@aibench]. Engineers and Geoscientists BC holds professionals responsible for work that incorporates or is based on AI output, and expects them to understand that output [@egbc]; a script tied to a named property library makes that verification quick.

### 4.4 Where the series stands

Four papers into the series, the pattern is consistent. On well-posed tasks, flowsheet topology, coupled mass balances and routine energy balances, the three models were accurate with or without code, and the smallest was nearly as good as the largest [@paper2, @paper3]. What needed an engineer was what the task left open or got wrong: a gap in a description, a missing or conflicting specification, and here a mislabelled property basis. The checks that found these were the agent's open questions, read as part of the deliverable, every stream and specification checked, and an independent recomputation with a property library. The last of these goes beyond the first paper's gate: its property check compares values with a reference, and a value check passes heat capacities that are reasonable means over the wrong range [@paper1].

The first paper's capability map scored 18 tasks by verifiability and by the consequence of an undetected error, and placed them at four delegation levels, D1 to D4 [@paper1]; it said that the later papers would test the map. Papers 2 to 4 scored agents' work by code against author-written references rather than with the gate itself, and they bear on four tasks (Table 4). None of the evidence moves a task to another level, but each entry gains or confirms a condition. The scores themselves remain the author's judgement, and the evidence is limited to the problems tested.

TABLE The capability map of the first paper revised on the evidence of Papers 2 to 4. || V: verifiability, C: consequence of an undetected error, both scored 1 to 5 in the first paper; D1: delegate with automatic checks, D2: delegate with full engineer review.
| Task | First paper | Evidence | Revised entry |
{TMAP}

The remaining papers move to drawings with safety content, the P&ID, where both the questions and the checks are harder.

## Limitations

The problems are few and routine: eight balances, one wording each, mostly on water and steam, with ideal gases in the converter and no mixtures, non-ideal liquids or high-pressure gases. The results say nothing about recall for less common substances, and the recall of gas heat capacities was tested only through one outlet temperature. The E4 heat capacities in the given-data problem carried a wrong range label, found in review after the runs; the problem is archived as the agents saw it.

The true reference is itself uncertain. Its heat of formation of ammonia differs from the best current estimate by {ATQ}, which moves the reference outlet by about {ATK} K, and the two water formulations differ by up to {IF97} on the values used here; neither changes a verdict at the 1% and 2 K bands. Four with-code sessions used the same library as the reference, so their agreement measures correct library use, not independent accuracy. The 1% property band is loose for enthalpies, whose zero is arbitrary, and for the heat capacity of water, which varies little over the ranges used (Section 2.3); the record of when the scorer's band was tightened from 2% to 1% is not in the package.

With one result outside tolerance in {RESN}, the two-sided 95% Clopper–Pearson interval for the per-result error rate is {CIRES_L} to {CIRES_H} (one-sided 95% upper bound {UPRES}) [@clopper]; with one of {PRN} problem solutions not fully right, it is {CIPR_L} to {CIPR_H} per problem; and with no requested property value outside 1% in {PROPN}, the upper end of the two-sided interval is {CIPROP} (one-sided 95% bound {UPPROP}). These intervals treat results as independent. They are not: results are clustered by session and problem, the two runs of a model sometimes gave identical answers, and all sessions started together, so the intervals are optimistic. At the level of sessions, {SES} of 18 were fully right, a 95% interval of {SESL} to {SESH}.

The models may have seen problems like these in training, and steam tables certainly. All three models come from one family and ran under one task sheet, which asked them to report the property values they used and to check feasibility; without that instruction the gap handling may differ. No human engineers were tested, so the study says nothing about how the agents compare with people. The no-code rule and the rule to keep away from other files were instructions, not technical controls, and the reference files sat on the same machine as the agents; the with-code scripts were checked and open no file outside their folders.

The problems, the reference solver, the scorer, the counting scripts, the figures and the draft text were prepared by the author with the assistance of Claude Opus 5.5, which was also one of the models tested. Every number in the paper comes from the files and scripts in the package, and the agents' answers are archived unedited.

## Conclusions

- Three Claude models solved eight energy balances on water, steam, air and an ammonia converter bed in three conditions. {RES} of {RESN} results were within tolerance, and all {PROPN} requested property values the agents supplied were within 1% of reference data.
- Working from memory, the agents recalled steam and water properties within {WPW} and saturation temperatures within {TSAT}. Every requested property was within {WPOWN}; the largest error, a textbook heat of formation of ammonia, lies within the spread of published values.
- All 18 sessions flagged the physically impossible exchanger, and all six given-data sessions set aside the inapplicable latent heat.
- The largest error came from data handed to the agents: heat capacities averaged from 25 °C but labelled as means over the bed put the converter outlet {E4D} K above the true value. All six agents given them used them; two noted the approximation and none estimated its size. The agents' own data and their code were closer to the truth.
- For routine energy balances on common fluids, an engineer using an AI agent should check the property basis, given or recalled, against a reference source and against the range and route it is used for, prefer an agent that uses a named property library and leaves a script, and keep the less common substances, where recall has not been shown to hold, under closer review.

The problems, task sheet, reference solver, scorer, all agent answers and scripts, the counting and statistics scripts, and the drawing script can be downloaded from this paper's page.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and process engineering consulting services. The author has no affiliation with Anthropic or any other AI vendor.
"""

for _k, _v in _D.items():
    BODY = BODY.replace("{" + _k + "}", _v)
import re as _re
assert not _re.findall(r"\{[A-Z0-9_]+\}", BODY + ABSTRACT), _re.findall(r"\{[A-Z0-9_]+\}", BODY)
