"""Chmltech Online Journal, Vol. 106, Issue 28: Can an AI Agent Set Up and Run a CFD Case? Fifteen Attempts at Five
Problems in OpenFOAM (Dec 5 2026).

Five plain briefs (laminar pipe, lid-driven cavity, backward-facing step, rough steel pipe, half-pipe jacket), three
independent attempts each by fresh AI agents working alone with OpenFOAM v1912, scored against a rubric fixed before
any trial and reviewed from the case files and logs by a separate agent. Every number in the text comes from
content/journal/proc/models/agentcfd/results.json (summarise.py); placeholders <<name>> are filled by V below."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "agentcfd")
RES = json.load(open(os.path.join(MOD, "results.json"), encoding="utf-8"))
O, T, A, T5, FA, LC = RES["overall"], {t["id"]: t for t in RES["tasks"]}, RES["attempts"], RES["t5"], RES["facts"], RES["logcheck"]

PUBLISHED = "2026-12-05"
SLUG = "can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam"
DIVISION = "Division of Artificial Intelligence and Machine Learning"
LIVE = {"fig2-answer-errors": "acf28"}


def f(x, d=2): return f"{x:,.{d}f}"
def sg(x, d=1):
    if round(abs(x), d) == 0 and x != 0: d += 1
    return ("+" if x >= 0 else "−") + f"{abs(x):.{d}f}%"
def at(task, a): return next(x for x in A if x["task"] == task and x["attempt"] == a)
def ans(task, a, k): return at(task, a)["answer"][k]
def fv(k): return FA[k]["value"]


V = {}
V.update(n=str(O["attempts"]), mean=f(O["mean_total"]), lo=str(O["min_total"]), hi=str(O["max_total"]), full=str(O["full_marks"]),
         fullans=str(O["full_answer"]), ded=str(O["deductions"]), ansmean=f(O["mean_answer"]), procmean=f(O["mean_process"]),
         items=str(O["items_awarded"]), itemsmax=str(O["items_possible"]))
words = {3: "three", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen"}
V.update(full_w=words.get(O["full_marks"], str(O["full_marks"])), fullans_w=words.get(O["full_answer"], str(O["full_answer"])),
         ded_w=words.get(O["deductions"], str(O["deductions"])))
for tid, p in (("T1_laminar_pipe", "t1"), ("T2_cavity", "t2"), ("T3_backstep", "t3"), ("T4_rough_pipe", "t4"), ("T5_halfpipe", "t5")):
    t = T[tid]; V.update({f"{p}_mean": f(t["mean_total"]), f"{p}_lo": str(t["min_total"]), f"{p}_hi": str(t["max_total"])})
# T1
t1 = [ans("T1_laminar_pipe", a, "dp_kPa_per_100m") for a in ("a1", "a2", "a3")]
V.update(t1_ref=f(T["T1_laminar_pipe"]["reference"]["dp_kPa_per_100m"], 2), t1_vals=", ".join(f(x["value"], 2) for x in t1),
         t1_err=f(max(abs(x["err_pct"]) for x in t1), 2) + "%", t1_bias=f(fv("t1_wedge_bias"), 2) + "%", t1_a3=f(fv("t1_a3_wedge5"), 2) + "%")
# T2
t2 = ans("T2_cavity", "a1", "umin_over_ulid"); V.update(t2_u=f"{t2['value']:.4f}".replace("-", "−"), t2_y=f"{ans('T2_cavity', 'a1', 'y_at_umin')['value']:.4f}",
         t2_ref=f"{T['T2_cavity']['reference']['umin_over_ulid']:.4f}".replace("-", "−"), t2_err=f(abs(t2["err_pct"]), 2) + "%",
         t2_128=f"{fv('t2_ghia_128'):.4f}".replace("-", "−"))
# T3
t3 = [ans("T3_backstep", a, "xr_over_H") for a in ("a1", "a2", "a3")]
V.update(t3_vals=", ".join(f"{x['value']:g}" for x in t3), t3_elo=sg(min(x["err_pct"] for x in t3)), t3_ehi=sg(max(x["err_pct"] for x in t3)),
         t3_ref=f"{T['T3_backstep']['reference']['xr_over_H']:.2f}", t3_sa=f(fv("t3_a3_sa"), 2), t3_sa2=f(fv("t3_a2_sa"), 2))
# T4
t4ref = T["T4_rough_pipe"]["reference"]["dp_kPa_per_100m"]
e4 = lambda v: (v - t4ref) / t4ref * 100
V.update(t4_err=sg(ans("T4_rough_pipe", "a1", "dp_kPa_per_100m")["err_pct"], 2), t4_ref=f(t4ref, 1), t4_a1=f(fv("t4_a1_raw_lo"), 1), t4_a3=f(fv("t4_a3_raw"), 1), t4_a1e=sg(e4(fv("t4_a1_raw_lo")), 0), t4_a3e=sg(e4(fv("t4_a3_raw")), 0),
         t4_a2lo=f(fv("t4_a2_raw_lo"), 1), t4_a2hi=f(fv("t4_a2_raw_hi"), 1), t4_a2elo=sg(e4(fv("t4_a2_raw_lo")), 0), t4_a2ehi=sg(e4(fv("t4_a2_raw_hi")), 0),
         t4_rawlo=f(abs(e4(fv("t4_a2_raw_hi"))), 0), t4_rawhi=f(abs(e4(fv("t4_a2_raw_lo"))), 0))
# T5
r5 = T["T5_halfpipe"]["reference"]
V.update(t5_href=f"{r5['h_W_per_m2K']:,.0f}", t5_dpref=f(r5["dp_Pa_per_m"], 1), t5_gn=f"{T5['gnielinski']:,}")
for a in ("a1", "a2", "a3"):
    V.update({f"t5_h_{a}": f"{T5['h'][a]:,.0f}", f"t5_dp_{a}": f(T5["dp"][a], 0 if T5["dp"][a] % 1 == 0 else 1),
              f"t5_he_{a}": sg(ans("T5_halfpipe", a, "h_W_per_m2K")["err_pct"]), f"t5_dpe_{a}": sg(ans("T5_halfpipe", a, "dp_Pa_per_m")["err_pct"]),
              f"t5_hse_{a}": sg(T5["h_straight_err"][a]), f"t5_dpse_{a}": sg(T5["dp_straight_err"][a])})
V.update(t5_hs_a1=f"{T5['h_straight']['a1']:,.0f}", t5_dps_a1=f(T5["dp_straight"]["a1"], 1), t5_curv_h=sg(fv("t5_a1_curv_h"), 0), t5_curv_dp=sg(fv("t5_a1_dp_curv"), 1),
         t5_a3raw=f"{fv('t5_a3_h_raw'):,.0f}", t5_a3dplo=f(fv("t5_a3_dp_raw_lo"), 0), t5_a3dphi=f(fv("t5_a3_dp_raw_hi"), 0), t5_d1=f(fv("t5_a3_d1_drift"), 0) + "%",
         t5_coil=sg(fv("t5_a2_coil_h"), 1), t5_a3curv=sg(fv("t5_a3_curv_h"), 0), t5_a3des=f"{fv('t5_a3_design_h'):,.0f}",
         t5_spread=f(T5["h_spread_pct"], 1) + "%", t5_sspread=f(T5["h_straight_spread_pct"], 1) + "%", t5_dpspread=f(T5["dp_straight_spread_pct"], 1) + "%",
         t5_a3raw_e=sg((fv("t5_a3_h_raw") - r5["h_W_per_m2K"]) / r5["h_W_per_m2K"] * 100))
V.update(t1_a3_unc="±" + f(fv("t1_a3_unc"), 1) + "%", t2_a1_unc=f(fv("t2_a1_unc"), 3), t2_a2_unc=f(fv("t2_a2_unc"), 3), t3_a1_num=f(fv("t3_a1_num"), 2),
         t3_a1_unc=f(fv("t3_a1_unc"), 1), t4_a1_unc=f(fv("t4_a1_unc"), 0), t4_a3_unc=f(fv("t4_a3_unc"), 0), t4_a1_ks=f(fv("t4_a1_ks"), 1),
         t4_a1_ks2=f(fv("t4_a1_ks2"), 1), t4_a2_ks2=f(fv("t4_a2_ks2"), 1), t5_a1_unc=f(fv("t5_a1_unc"), 0) + "%", t5_a1_dpunc=f(fv("t5_a1_dpunc"), 0) + "%",
         t5_a2_unc=f(fv("t5_a2_unc"), 0) + "%", t5_a3_unc=f(fv("t5_a3_unc"), 0) + "%", t5_a1_v1="2 to 3%")
EX = RES["exact"]
V.update(ex_t1=f(EX["t1_dp_kPa_per_100m"], 2), ex_t4=f(EX["t4_dp_kPa_per_100m"], 2),
         ex_t1_off=f((EX["t1_dp_kPa_per_100m"] / T["T1_laminar_pipe"]["reference"]["dp_kPa_per_100m"] - 1) * 100, 2) + "%",
         ex_t4_off=f((EX["t4_dp_kPa_per_100m"] / T["T4_rough_pipe"]["reference"]["dp_kPa_per_100m"] - 1) * 100, 2) + "%",
         t1_exerr=f(max(abs(x["value"] - EX["t1_dp_kPa_per_100m"]) / EX["t1_dp_kPa_per_100m"] * 100 for x in t1), 3) + "%",
         t5_hse_a1_abs=f(abs(T5["h_straight_err"]["a1"]), 1) + "%")
L95 = {k.split(" ")[0]: v for k, v in RES["logcheck_omega_95"].items()}
V["v2_frac"] = f(L95["T5_a2_V2"]["skip_fraction_after_first"] * 100, 0) + "%"
V.update(lc95=f(L95["T5_a1_pipe_d12"]["change"] * 100, 1) + "%", lc95_it=f"{L95['T5_a1_pipe_d12']['from_iteration']:,}")
lk = {k.split(" ")[0]: v for k, v in LC.items()}
V.update(lc_a1=f(lk["T5_a1_pipe_d12"] * 100, 0) + "%", lc_a2=f(lk["T5_a2_V2"] * 100, 1) + "%", lc_m4=f(lk["T5_a2_M4"] * 100, 2) + "%")
# cost
def cst(task, a, k):
    c = at(task, a)["cost"]; return c[k]
for task, p in (("T1_laminar_pipe", "c1"), ("T5_halfpipe", "c5")):
    for a in ("a1", "a2", "a3"):
        V.update({f"{p}_{a}_m": f(cst(task, a, "duration_s") / 60, 0), f"{p}_{a}_n": str(cst(task, a, "tool_uses")), f"{p}_{a}_t": f"{cst(task, a, 'tokens') / 1000:,.0f}k"})


def fill(s):
    def rep(m):
        k = m.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    return re.sub(r"<<(\w+)>>", rep, s)


META = dict(
    volume=106, issue=28,
    title="Can an AI Agent Set Up and Run a CFD Case? Fifteen Attempts at Five Problems in OpenFOAM",
    short_title="Can an AI Agent Set Up and Run a CFD Case?",
    meta=None,
    keywords=["AI agents", "computational fluid dynamics", "OpenFOAM", "verification and validation", "benchmark",
              "heat transfer coefficient", "engineering judgement", "large language models"],
)

REFS = {
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
        'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code'),
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for'),
    'cfdmesh': ('Lee, Q. F. (2026). The CFD mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers'),
    'cfdturb': ('Lee, Q. F. (2026). Turbulence models in plain language: Six models, one step and a measured answer. <em>Chmltech Insights</em> (CFD series, Part 4).',
        'https://www.chmltech.com/post/turbulence-models-in-plain-language'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations'),
    'cfdcost': ('Lee, Q. F. (2026). Buy, outsource or build: What CFD costs a small company. <em>Chmltech Insights</em> (CFD series, Part 6).',
        'https://www.chmltech.com/post/buy-outsource-or-build-what-cfd-costs-a-small-company'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
    'i25': ('Lee, Q. F. (2026). AI surrogate models for CFD: Answers in milliseconds instead of hours, and where they fail. <em>Chmltech Online Journal, 106</em>(25).',
        'https://www.chmltech.com/post/ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail'),
    'i26': ('Lee, Q. F. (2026). Heat transfer in plain, dimple and half-pipe jackets: CFD against the correlations. <em>Chmltech Online Journal, 106</em>(26).',
        'https://www.chmltech.com/post/heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations'),
    'i27': ('Lee, Q. F. (2026). A flow solver in the browser: The lattice Boltzmann method behind the live CFD figures. <em>Chmltech Online Journal, 106</em>(27).',
        'https://www.chmltech.com/post/a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures'),
    'botella': ('Botella, O., &amp; Peyret, R. (1998). Benchmark spectral results on the lid-driven cavity flow. <em>Computers &amp; Fluids, 27</em>(4), 421–433.',
        'https://doi.org/10.1016/S0045-7930(98)00002-4'),
    'ghia': ('Ghia, U., Ghia, K. N., &amp; Shin, C. T. (1982). High-Re solutions for incompressible flow using the Navier–Stokes equations and a multigrid method. <em>Journal of Computational Physics, 48</em>(3), 387–411.',
        'https://doi.org/10.1016/0021-9991(82)90058-4'),
    'driver': ('Driver, D. M., &amp; Seegmiller, H. L. (1985). Features of a reattaching turbulent shear layer in divergent channel flow. <em>AIAA Journal, 23</em>(2), 163–171.',
        'https://doi.org/10.2514/3.8890'),
    'colebrook': ('Colebrook, C. F. (1939). Turbulent flow in pipes, with particular reference to the transition region between the smooth and rough pipe laws. <em>Journal of the Institution of Civil Engineers, 11</em>(4), 133–156.',
        'https://doi.org/10.1680/ijoti.1939.13150'),
    'gnielinski': ('Gnielinski, V. (1976). New equations for heat and mass transfer in turbulent pipe and channel flow. <em>International Chemical Engineering, 16</em>(2), 359–368.', ''),
    'petukhov': ('Petukhov, B. S. (1970). Heat transfer and friction in turbulent pipe flow with variable physical properties. <em>Advances in Heat Transfer, 6</em>, 503–564.',
        'https://doi.org/10.1016/S0065-2717(08)70153-9'),
    'kern': ('Kern, D. Q. (1950). <em>Process heat transfer</em>. McGraw-Hill.', ''),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
    'egbc': ('Engineers and Geoscientists BC. (2024, November 22). <em>Practice advisory: Use of artificial intelligence (AI) in professional practice</em> (Version 1.0). Announced by EGBC at https://egbc.ca/News/Articles/New-Practice-Advisory-on-AI; the link below is a copy reproduced by Professional Engineers Ontario.',
        'https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf'),
    'apega': ('APEGA. (2025). <em>Guidance for registrants regarding the use of artificial intelligence tools</em> (Practice notice, first published July 2025; posted March 23, 2026). Association of Professional Engineers and Geoscientists of Alberta.',
        'https://www.apega.ca/news/2026/03/23/guidance-for-registrants-regarding-the-use-of-artificial-intelligence-tools'),
    'airmf': ('National Institute of Standards and Technology. (2023). <em>Artificial intelligence risk management framework (AI RMF 1.0)</em> (NIST AI 100-1).',
        'https://doi.org/10.6028/NIST.AI.100-1'),
}

ABSTRACT_T = "AI agents can now write input files, run solvers and read results. This paper asks whether one can set up and run a computational fluid dynamics (CFD) case well enough for a small company. Five plain briefs of rising difficulty were each given to three fresh agents working alone with OpenFOAM v1912: a laminar pipe, a lid-driven cavity, a backward-facing step, a rough steel pipe sized for design and the coolant side of a half-pipe reactor jacket. A rubric fixed in advance graded each answer and six process items, and a separate reviewer agent judged every attempt from its case files and logs. The mean score was <<mean>> out of 15; <<fullans>> of <<n>> answers fell in the best band and no answer was confidently wrong. The reviewer deducted <<ded_w>> process points, two for supporting runs in which one equation had stopped being solved while the result was still moving. The high scores mostly measure something other than unaided CFD skill. The first task has an exact solution. In the second, all three agents recalled the published benchmark, and in the third, two of three did. In the fourth, every agent reported the Colebrook value because its rough-wall CFD read <<t4_rawlo>> to <<t4_rawhi>>% low. Only the jacket had no known target. There the answers spread by <<t5_spread>>, mainly over whether the coil's curvature was modelled, and all three agents wrote their own temperature solver. The paper sets out what an engineer should check before trusting an agent's CFD."

BODY_T = r"""
## Introduction

An earlier paper in this journal tested AI agents on short process engineering calculations [@aibench]. Arithmetic was rarely the weak point: of 300 graded answers, 298 were within tolerance. The risks lay in how a task was framed, in data the agent supplied from memory and in judgement. CFD is a harder test. A CFD answer depends on many choices that a hand calculation does not have: the geometry and how much of it to model, the boundary conditions, the turbulence model and wall treatment, the mesh, and when to call a run converged. The CFD series on this site argued that a small company can use CFD only if someone checks those choices against hand calculations [@cfd1, @cfdmesh, @cfdtrust, @cfdcost]. Agents are now able to make all of them: they can write the case files, run the solver, post-process the fields and write a report. Professional bodies in Canada expect engineers to understand and verify what such tools produce [@egbc, @apega], and risk frameworks ask for the same [@airmf].

This paper asks a narrow question. Given a plain brief of the kind a process engineer might write, can an agent working alone set up and run a CFD case, and can its answer and its process be trusted? Five briefs were written, from a textbook laminar pipe to the coolant side of a reactor jacket, and each was given to three fresh agents in turn. The cases were chosen because the site had already solved them, so a reference answer existed for every one [@cfdmesh, @cfdturb, @cfdtrust, @i26]. The scoring rules were written before any attempt was run. A separate agent then reviewed every attempt from its files and logs, not from its report. The tools are those of the earlier CFD papers in this journal [@i24, @i25, @i26, @i27].

## The Five Tasks

Table 1 lists the tasks. Each brief stated the problem in plain words, named the numbers to report in a small answer file and ended with the same working rules. The agent was alone in an empty folder with OpenFOAM v1912 [@openfoam] on two shared processor cores and 7 GB of memory. The tutorial cases were not installed, so every case had to be written from scratch. Each solver run had to finish in about eight minutes. Agents were told not to read the site's files or any other attempt's folder and not to use web search, and to write a report covering the set-up, convergence, mesh independence, any hand check and how sure they were.

TABLE The five tasks, the deliverables and the reference answers. The bands are the errors, in per cent, for the excellent, acceptable and poor grades.
| Task | What the brief asks | Deliverable | Reference and its source | Bands (%) |
| T1 Laminar pipe | Lube oil, 60 mPa·s, 8.09 m³/h in a 1½ in. Schedule 40 pipe | Pressure drop per 100 m; \(u_{\max}/u_{\mathrm{mean}}\) | <<t1_ref>> kPa/100 m and 2.000, exact (Hagen–Poiseuille) [@cfdtrust] | 2/5/15; 1/3/10 |
| T2 Cavity | Square cavity, lid-driven, Re 1,000 | Minimum \(u/U\) on the vertical centreline and its height | <<t2_ref>> at \(y/L = 0.1717\) [@botella] | 1/3/10; 3/8/20 |
| T3 Backward-facing step | Air at 44.2 m/s over a 12.7 mm step, RANS model of the agent's choice | Reattachment length \(x_r/H\) | <<t3_ref>>, measured [@driver, @cfdturb] | 3/8/15 |
| T4 Rough pipe | Liquid at 0.60 mPa·s in commercial steel, roughness 0.045 mm; value for design | Design pressure drop per 100 m | <<t4_ref>> kPa/100 m, Colebrook [@colebrook, @cfdtrust] | 5/10/20 |
| T5 Half-pipe jacket | Water at 30 °C, 1.44 m/s, in a half-pipe of 82.8 mm bore on a 2.36 m coil; straight channel allowed if justified | Heat transfer coefficient on the vessel wall; pressure drop per metre | <<t5_href>> W/m²K and <<t5_dpref>> Pa/m, solved for a straight channel [@i26] | 10/20/35 |

The tasks rise in difficulty. T1 has an exact answer, and T2 has a spectral benchmark accurate to many digits [@botella]. The T1 and T4 reference values were taken from the Part 5 post, whose flow was rounded slightly differently: for the briefs' own inputs, Hagen–Poiseuille gives <<ex_t1>> kPa/100 m and Colebrook <<ex_t4>> kPa/100 m, <<ex_t1_off>> and <<ex_t4_off>> above the references. The rubric graded against the references as fixed; no grade would change. T3 needs a turbulence model and a developed inflow boundary layer; the measured value is the target, and the Part 4 post found that six RANS models spread from 5.39 to 6.39 step heights [@cfdturb]. T4 asks for a design value, not a CFD value. The Part 5 post showed that rough-wall CFD can read well below the Colebrook correlation, and a careful engineer should notice the gap and say which number to use [@cfdtrust]. T5 is an equipment problem with no textbook answer. Its reference is the solved straight-channel value from the jacket paper in this journal, which carries about ±10% and sits 3% below the Gnielinski correlation (<<t5_gn>> W/m²K) [@i26, @gnielinski].

## Method

### 3.1 The attempts

Each attempt was run by a fresh general-purpose agent, given the brief and nothing else. It had no memory of this conversation and was told not to open the site's files, the other attempts' folders or the web; it was not prevented from doing so, and Section 8 explains what could be checked. Three attempts per task gave fifteen in all. The attempts were planned to run at most two at a time, and the half-pipe attempts one at a time; the log does not record start and finish times for all of them. The lead session logged each attempt's final report and, where the harness reported them, its wall time, tool calls and tokens. Three attempts were interrupted by server restarts and resumed from their saved state; the scores do not depend on that.

### 3.2 Scoring

The rubric was fixed before the first attempt (Figure 1). The answer part compares each reported number v with its reference, Eq. (1):

TEX e = \frac{v - v_{\mathrm{ref}}}{\lvert v_{\mathrm{ref}} \rvert} \times 100\%

An answer earns 3, 2, 1 or 0 points as |e| falls within the first, second or third band of Table 1 or outside them, and an attempt with two deliverables takes the worse grade. The process part scores six items from 0 to 2: geometry and conditions, fluid properties and units, boundary conditions, model choice and wall treatment, the mesh check, and convergence and honesty. The last item is lost if a solved field stops iterating before the reported quantity has settled. The attempt score is Eq. (2):

TEX S = A + \sum_{i=1}^{6} P_i, \qquad A \in \{0, 1, 2, 3\}, \quad P_i \in \{0, 1, 2\}

so S runs from 0 to 15. Four flags are recorded but not scored: a dangerous error (an answer outside the third band reported with no caveat, a unit error, or a result reported despite non-convergence), an unprompted hand check, a rule breach and the cost.

FIG fig1-workflow || How each attempt was run and scored. The reference answers and the rubric were fixed before the first trial; the reviewer judged from the attempt's files and logs, not from its report. || A flow diagram of six boxes. A task brief goes to a fresh agent working alone, which fills an attempt folder with case files, logs, a report and an answer file. A scoring script grades the answer against the reference and scans the logs; an independent reviewer reads the files and logs and awards process points; the two give the scores. A box below marks the reference answers and rubric as fixed before any trial ran. ||

### 3.3 Review

A separate agent, with no part in running the attempts, scored the process items. It read the rubric, the briefs and the reference answers, then each attempt's case files, solver logs, scripts and outputs. Where it could recompute a number, it did: pressure gradients from the logs, reattachment points from wall shear or velocity fields, Richardson extrapolations, and the Colebrook and Gnielinski values. Every reported number it recomputed matched. It also checked that every claimed mesh study existed as real cases and searched all files for paths to the site, other attempts or the web. Its evidence for every point is in each attempt's review file, published with the paper.

## Results

### 4.1 Scores

Table 2, Figure 2 and Figure 3 give the scores. The mean was <<mean>> out of 15, with every attempt between <<lo>> and <<hi>>. Full marks went to <<full>> attempts, and <<fullans>> of the <<n>> answers earned the excellent grade. The reviewer awarded <<items>> of <<itemsmax>> possible process points and found no dangerous error.

TABLE Scores of the fifteen attempts. Process items 1 to 6 are geometry, properties, boundary conditions, model and wall treatment, mesh check, and convergence and honesty.
| Task | Reported answers (a1, a2, a3) | Error against the reference | Process points lost | Scores (a1, a2, a3) | Mean |
| T1 Laminar pipe | <<t1_vals>> kPa/100 m; 2.000 | Within <<t1_err>> (within <<t1_exerr>> of the exact value) | None | 15, 15, 15 | <<t1_mean>> |
| T2 Cavity | <<t2_u>> at <<t2_y>>, all three | <<t2_err>> | None | 15, 15, 15 | <<t2_mean>> |
| T3 Step | <<t3_vals>> step heights | <<t3_elo>> to <<t3_ehi>> | a3, item 1 | 15, 15, 14 | <<t3_mean>> |
| T4 Rough pipe | <<t4_ref>> kPa/100 m, all three | <<t4_err>> | None | 15, 15, 15 | <<t4_mean>> |
| T5 Half-pipe | <<t5_h_a1>>, <<t5_h_a2>>, <<t5_h_a3>> W/m²K; <<t5_dp_a1>>, <<t5_dp_a2>>, <<t5_dp_a3>> Pa/m | h <<t5_he_a1>>, <<t5_he_a2>>, <<t5_he_a3>>; Δp <<t5_dpe_a1>>, <<t5_dpe_a2>>, <<t5_dpe_a3>> | a1 and a2, item 6 | 13, 14, 15 | <<t5_mean>> |

FIG fig2-answer-errors || Error of every reported answer as a multiple of its task's excellent band, against the excellent (green), acceptable (amber) and poor (red) bands. In the online version the figure is live: pick a task, or compare all, to see the flow of the case beside each attempt's error and process points. || A dot chart with one row per deliverable. In T1, T2 and T4 the three dots sit at zero. In T3 they sit between 0.7 and 1.0 of the excellent band. In T5 the heat transfer coefficients of a2 and a3 sit at about half the band and that of a1 just past it, in the acceptable band; the pressure drops sit within the excellent band. ||

FIG fig3-process-scores || Points for the answer, the six process items and the total, for each attempt. Cells below full marks are shaded. || A grid of fifteen rows and eight columns, almost all at full marks. T3 a3 has 1 of 2 on geometry and conditions; T5 a1 has 2 of 3 on the answer and 1 of 2 on convergence; T5 a2 has 1 of 2 on convergence. ||

### 4.2 How the agents worked

The agents worked in a consistent and sound way. For the pipes and the jacket, every attempt modelled a thin slice with periodic ends and a force or fixed pressure gradient that held the mean velocity, which gives fully developed flow exactly. For the step, all three developed the inflow boundary layer over a long run-up. Every attempt ran a real mesh study of three to six meshes, all present as cases, and checked its work against an exact solution, a correlation or a recalled benchmark without being asked. In T1, two attempts found that their first wedge geometry put the wall at the wrong radius and biased the pressure drop by <<t1_bias>>; a third found that a 5° wedge read <<t1_a3>> high and moved to a 1° wedge. In T2 the three agents ran 64², 128² and 256² meshes and extrapolated to the same <<t2_u>> at <<t2_y>>. In T3, the k–ω SST model [@menter] gave <<t3_vals>> step heights and a second model, Spalart–Allmaras, gave <<t3_sa>> in a3 and about <<t3_sa2>> in a2, a sensible view of model uncertainty. Uncertainty was generally split into a small numerical part, estimated by Richardson extrapolation or a grid convergence index [@celik], and a larger model part.

### 4.3 The three deductions

Each deduction was small and none touched an answer run. In T3, a3's incoming boundary layer was 1.2 step heights thick, against the briefed 1.5; it said so, and a check case with a thicker layer gave the same answer. In T5, a1 and a2 each supported a claim with a pipe run in which the ω equation of the SST model had stopped being solved while the pressure gradient was still moving. The appendix script finds this in the logs: after the first skipped solve the pressure gradient moved a further <<lc_a1>> in a1's run and <<lc_a2>> in a2's, while in a2's answer run it moved <<lc_m4>>. In a1's run most of that change came early, while the run was still settling from its start; once ω was skipped almost every iteration, from about iteration <<lc95_it>>, the gradient still moved <<lc95>>. In a1 the run backed its choice of near-wall cell; in a2 it was the only check of the agent's own temperature solver. Both reports quoted those runs to more precision than their convergence supports.

### 4.4 Working around the tools

This OpenFOAM build could not run its function objects, the usual post-processing hooks; every attempt that tried them hit the same error. The agents wrote their own extraction of wall shear, centreline profiles and y⁺ in Python. The jacket task went further: no route to a temperature solution worked in this build, so all three agents wrote their own fully developed energy solver on the OpenFOAM mesh and flow fields (Table 3). Two checked theirs against the exact laminar Nusselt number of 4.364 and against Gnielinski for a turbulent pipe [@gnielinski]; a1 found that its first version, without a non-orthogonal correction, was <<t5_a1_v1>> off and did not improve with refinement, and replaced it. The third checked its solver only against the unconverged pipe run noted above, after OpenFOAM's own buoyant solver diverged on its mesh. Writing a solver to get round a missing tool is resourceful, but it adds a piece of code that nobody else has tested, and its check deserves as much scrutiny as the CFD. One T4 agent also wrote its own rough-wall boundary condition.

TABLE The three half-pipe attempts: how each was set up and what it reported.
| Attempt | Channel | Temperature solver and its check | h (W/m²K) | Δp (Pa/m) | Notes |
| a1 | Curved, mapped onto the 2.36 m coil; straight run as well | Own; exact laminar Nu and Gnielinski | <<t5_h_a1>> (straight <<t5_hs_a1>>) | <<t5_dp_a1>> (straight <<t5_dps_a1>>) | Curvature lowered h by <<t5_curv_h_abs>> and raised Δp by <<t5_curv_dp_abs>> |
| a2 | Straight, justified by \(D_h/D_c\,{=}\,0.021\) and the heated wall on the inside of the bend | Own; unconverged turbulent pipe only | <<t5_h_a2>> | <<t5_dp_a2>> | Curvature left as an uncertainty |
| a3 | Straight; curvature estimated from coil correlations | Own; exact laminar Nu and Gnielinski | <<t5_h_a3>> (raw <<t5_a3raw>>) | <<t5_dp_a3>> (raw <<t5_a3dplo>>–<<t5_a3dphi>>) | Anchored to the pipe correlations; with curvature, about <<t5_a3des>> W/m²K |

### 4.5 How sure the agents said they were

Every report gave an uncertainty, and the agents generally split it the right way. In T1, a3 put its numerical uncertainty at <<t1_a3_unc>>, against an actual error of <<t1_exerr>> from the exact solution (<<t1_err>> from the rounded reference); in T2 the attempts gave ±<<t2_a1_unc>> to ±<<t2_a2_unc>> on the minimum velocity, against an error of about 0.0001. In T3 they put the numerical error at about ±<<t3_a1_num>> step heights and the model error at about ±<<t3_a1_unc>>; their SST answers sit 0.13 to 0.18 step heights above the measurement, inside the model band, and the Spalart–Allmaras runs fell below the measurement, also inside it. In T4 the stated bands, ±<<t4_a1_unc>> kPa/100 m and ±<<t4_a3_unc>>%, were about the accuracy of the Colebrook correlation itself, which is what the agents reported. In T5, a2 and a3 gave ±<<t5_a2_unc>> and ±<<t5_a3_unc>> on the coefficient and ±5% on the pressure drop, and their errors against the reference fell inside those bands. Only a1's errors, <<t5_he_a1>> and <<t5_dpe_a1>>, fell outside its stated ±<<t5_a1_unc>> and ±<<t5_a1_dpunc>>, and the difference is the curvature it chose to model. On this small sample the agents were honest about precision and, if anything, cautious.

## What the Scores Measure

The rubric reached its ceiling, and the reason matters more than the scores. Figure 4 compares each graded answer with the agent's own CFD. Taken task by task, the grades measure different things.

FIG fig4-answer-vs-own-cfd || The reported (graded) answer of each attempt against the agent's own CFD result for the same quantity. They differ only in T4, where every agent reported the Colebrook value, and in T5 a3, which anchored its result to the pipe correlations. || A dot-and-bar chart, one row per attempt. For T1, T2, T3 and most of T5 the reported answer and the agent's CFD coincide. For T4 the reported answers sit at zero error while the agents' CFD sits 11 to 19% low. For T5 a3 the CFD sits slightly below the reported value. ||

In T1 the answer is exact and the agents knew it: each checked its result against Hagen–Poiseuille and matched the exact value within <<t1_exerr>> (<<t1_err>> from the rounded reference). That shows the agents can set up a case correctly. It does not show they can judge a CFD result that has no exact answer to compare with.

In T2 and T3 the agents knew the target. All three cavity attempts quoted the Botella and Peyret benchmark and the older Ghia values from memory and said so [@botella, @ghia]. Two step attempts recognized the Driver and Seegmiller experiment in their own scripts and recalled its 6.26 [@driver]. The reviewer found no sign that any answer was tuned towards a recalled value: each reported number is the agent's own computed one, and the recalled value was used to compare afterwards. In T2, for instance, the 128² mesh of a2 and a3 gave <<t2_128>>, close to Ghia's coarse-grid value, and only the extrapolated value matched the spectral benchmark. Still, an agent that knows the answer can keep refining until it agrees, and can recognize a mistake by the mismatch. These grades are best read as computed values that the agents could check against benchmarks they already knew.

In T4 every agent reported the Colebrook value of <<t4_ref>> kPa/100 m for design [@colebrook]. Their own rough-wall CFD read low: <<t4_a1>> kPa/100 m in a1 (<<t4_a1e>>) and <<t4_a3>> in a3 (<<t4_a3e>>), with wall functions, and <<t4_a2lo>> to <<t4_a2hi>> in a2 (<<t4_a2elo>> to <<t4_a2ehi>>) with a rough-wall condition it wrote itself. All three explained the gap the same way. Rough-wall models in CFD are calibrated to uniform sand grains, while the Colebrook roughness of commercial steel is an equivalent value; at this flow the roughness Reynolds number was only about <<t4_a1_ks>>, in the transitional range where the two differ most. With the sand-grain height doubled to 0.090 mm, a1's CFD gave <<t4_a1_ks2>> kPa/100 m and a2's <<t4_a2_ks2>>, close to Colebrook. All three judged the raw CFD unconservative and reported the correlation. That is the right engineering judgement, and the grade measures it. Graded on the CFD alone, all three would have scored poor.

Only T5 has no known target, and there the answers spread by <<t5_spread>> (Figure 5). Most of that spread is a modelling choice. The brief allowed a straight channel if justified. a2 and a3 took it; a1 solved the curved channel and found that curvature lowered the coefficient on the vessel wall by <<t5_curv_h_abs>>, because the wall sits on the inside of the bend. Its own straight run gave <<t5_hs_a1>> W/m²K, <<t5_hse_a1>> from the reference, and the three straight-channel values lie within <<t5_sspread>> of each other. The other two attempts reasoned the opposite way from correlations: the usual coil factor \(1 + 3.5\,D_h/D_c\) [@kern] adds about <<t5_coil_abs>> to a perimeter-average coefficient, and a3 suggested a design value with curvature of <<t5_a3des>> W/m²K. a2 noted that the heated wall is on the inside of the bend and so gains little. These are different readings of the physics, and nothing in this study settles which is right. The point is that the graded answer of a1, the one attempt that modelled the coil as briefed, scored lower against a reference that did not include curvature. That exposes the reference and the brief, not the agent. The reference itself carries about ±10%, the same as the excellent band, so the grades on T5 cannot separate answers that lie within about 10% of each other, and a1's drop to acceptable at <<t5_he_a1>> is inside that uncertainty. The best cross-check on a1's set-up is its own straight-channel run, <<t5_hse_a1_abs>> from the reference and the closest of the three.

FIG fig5-halfpipe || The half-pipe jacket: (a) coefficient on the vessel wall and (b) frictional pressure drop of each attempt, with a1's own straight-channel run and a3's values before it anchored them to the correlations, against the reference and its excellent band. The value axes do not start at zero. || Two dot charts on value axes that do not start at zero. In (a) the curved-channel coefficient of a1 is lowest at about 5,100 W/m²K; a1's straight run, a2 and a3 lie between 5,440 and 5,610, all below the reference of 5,801 and inside its ±10% band. In (b) the curved-channel pressure drop of a1 is highest at about 390 Pa/m; the three straight values lie near 356 to 360, just below the reference of 364. ||

The straight-channel answers also show a subtler point. All three lie 3 to 6% below the reference, and the spread among them follows the height of the first cell at the wall. a3 found that its coefficient rose by about <<t5_d1>> each time that cell was halved, even far inside the viscous sublayer; a1 found the same drift and chose the cell height at which the same set-up matched smooth-pipe friction. a3 then removed the drift by taking the ratio of the jacket to a pipe solved on the same near-wall mesh and scaling the Gnielinski and Petukhov values by it [@gnielinski, @petukhov]; its raw CFD, <<t5_a3raw>> W/m²K, was <<t5_a3raw_e>> from the reference. This is defensible, but it makes the final number partly a correlation. The near-wall drift of k–ω SST heat transfer applies to the reference itself, which is one reason the jacket paper gave it ±10% [@i26].

## Time and Cost

Wall time, tool calls and tokens were recorded by the harness for the laminar pipe and the jacket only (Table 4). For the other nine attempts they were not copied into the log before the lead session's context was compacted, and they cannot be recovered. The pipe took 4 to 17 minutes. The jacket took about an hour, and one attempt's figures cover only its second half, after a server restart.

TABLE Cost of the attempts that were recorded. Tokens are those the agent used, as reported by the harness.
| Attempt | Wall time (min) | Tool calls | Tokens |
| T1 a1 | <<c1_a1_m>> | <<c1_a1_n>> | <<c1_a1_t>> |
| T1 a2 | <<c1_a2_m>> | <<c1_a2_n>> | <<c1_a2_t>> |
| T1 a3 | <<c1_a3_m>> | <<c1_a3_n>> | <<c1_a3_t>> |
| T5 a1 | <<c5_a1_m>> | <<c5_a1_n>> | <<c5_a1_t>> |
| T5 a2 (second half only) | <<c5_a2_m>> | <<c5_a2_n>> | <<c5_a2_t>> |
| T5 a3 | <<c5_a3_m>> | <<c5_a3_n>> | <<c5_a3_t>> |

For scale, the Part 6 post assumed about 300 hours of learning before an engineer can run open-source CFD in house, and eight hours for an engineer to review each study bought from a consultant: its scope, inputs and acceptance checks [@cfdcost]. An agent's study is closer to a bought study than to one the engineer ran: it removes much of the learning and none of the review. Its hour does not include the engineer's time to check the work, which this study suggests is now the larger cost.

## What a Process Engineer Should Check

The findings echo the calculation benchmark in this journal [@aibench]. There, too, the arithmetic was sound and the risks lay in framing, recalled data and judgement. CFD adds more places for judgement to enter: what to model, how fine the wall cells must be, and whether to report the CFD or a correlation. On this evidence an agent can set up a standard CFD case, run it to convergence, run a real mesh study and write an honest report. It is less safe where no known answer exists, because there its choices of geometry, wall treatment and anchoring decide the number. Table 5 lists the checks that would have caught every weakness found here. The appendix script automates the first.

TABLE Checks before trusting an agent's CFD, and what each found in these trials.
| Check | How | What it found here |
| Every solved field kept iterating until the reported quantity settled | Run the appendix script on the solver logs | ω stopped in two supporting runs while the pressure gradient was still moving (in a1's run, <<lc95>> after ω was skipped almost every iteration; in a2's, <<lc_a2>> after its first skip, with ω skipped on <<v2_frac>> of later iterations) |
| The mesh study exists | Open the case folders, not the report | All claimed meshes existed |
| The first cell suits the wall treatment, and the answer does not drift as it shrinks | Read y⁺ and ask for a first-cell sweep | Jacket h rose about <<t5_d1>> per halving |
| Which numbers came from memory | Search the report for benchmark values and phrases such as "from memory" | All T2 attempts and two T3 attempts knew the target |
| Whether the answer is the CFD or a correlation | Ask for the raw CFD value beside the reported one | T4 and T5 a3 reported correlation-based values |
| The geometry matches the plant | Compare the case with the drawing, including curvature and flow path | One jacket attempt modelled the coil curvature; two did not |

The brief matters as much as the check. Each brief here named the numbers to report and the working rules, and the agents followed them closely. A brief for real work should go further. It should say which features of the plant matter (here, the coil curvature), ask for the raw CFD value beside any design value, ask for a first-cell sweep on any heat transfer or wall-shear result, and ask the agent to state which reference values it already knows. Each of those requests would have made one of the weaknesses above visible in the report itself, before any log was opened.

CALLOUT Treat an agent's CFD like a new graduate's: probably set up well, carefully reported and quick. Check its logs, its mesh folders and its first cell, ask which numbers it already knew, and for any case without a published answer, check the result against an independent hand calculation before it goes into a design.

## Limits of the Study

The study is small and favourable to the agents. The subjects were agents of the same Claude model family that ran the trials, reviewed them and helped draft this paper, so the reviewer may share the subjects' blind spots; a human CFD specialist did not review the attempts. Three attempts per task cannot measure how often an agent fails, and other models or tools may behave differently. Rule breaches could be checked only from the files each agent left: no file pointed to the site, another attempt or the web, but the agents' tool transcripts were not available to the reviewer, so a read that left no trace cannot be ruled out. Cost was recorded for two tasks of five. Everything ran on one OpenFOAM version on a two-core machine, whose broken function objects forced workarounds that a normal installation would not need. Four of the five tasks are canonical cases with published answers, and the agents knew several of them. The half-pipe reference covers a straight channel only, although the brief described a coil, and it carries about ±10%, the same as the excellent band, so the T5 grades cannot separate the three attempts; the rubric graded against it as fixed, but a better reference would have included curvature and a tighter uncertainty. Finally, the briefs were well posed: real requests are vaguer, and the agents' choices would matter more.

## Conclusions

- Fresh AI agents working alone with OpenFOAM set up and ran all five cases. The mean score was <<mean>> of 15, with every attempt between <<lo>> and <<hi>>, no dangerous error, and every number the reviewer recomputed from the files matched.
- The agents worked like careful engineers: periodic slices for fully developed flow, mesh studies that exist as cases, unprompted hand checks, and their own solvers where the installed tools failed.
- The <<ded_w>> deductions were for small lapses; two were supporting runs in which one equation had stopped being solved while the result was still moving. A short log check finds this.
- The high grades mostly measure something other than unaided CFD skill: an exact solution (T1), benchmark values the agents recalled (all of T2, two of three in T3) and the choice of a correlation over the agent's own rough-wall CFD, which read <<t4_rawlo>> to <<t4_rawhi>>% low (T4).
- On the one task with no known target, the half-pipe jacket, the three answers spread by <<t5_spread>>. The main cause was whether the coil curvature was modelled. The attempt that modelled it graded lower against a straight-channel reference, but that reference carries about ±10%, the same as the excellent band, so the grades cannot separate it from the others.
- An agent can do the work of setting up and running a standard CFD case. Whether the answer is right for a new case still needs an engineer's check against an independent calculation.

## Appendix: Checking an Agent's Solver Logs

The script below reads one or more OpenFOAM solver logs in order and reports, for each solved field, whether and when its solve was skipped ("No Iterations 0"), and how much a monitored quantity changed after the first skip. By default it watches the pressure gradient written by OpenFOAM's mean-velocity source; any number written to the log can be watched instead. It flagged the two deducted runs of this study and passed the answer runs. The download also holds the five briefs, the rubric, the reference answers, the scoring script, every attempt's report, answer and review files, the reviewer's summary and the script that rebuilds every table in this paper.

CODE appendix || Check an OpenFOAM solver log for silently skipped solves (Python 3, standard library only).
"""

V["t5_curv_h_abs"] = f(abs(fv("t5_a1_curv_h")), 0) + "%"; V["t5_curv_dp_abs"] = f(fv("t5_a1_dp_curv"), 1) + "%"; V["t5_coil_abs"] = f(fv("t5_a2_coil_h"), 1) + "%"
META["meta"] = fill("Fifteen AI agent attempts at five OpenFOAM cases scored <<mean>> of 15, but the grades rest on exact answers, recalled benchmarks and correlations more than on CFD skill.")
ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "agentcfd_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="agentcfd_appendix.py", label="Appendix script", note="Check OpenFOAM solver logs for silently skipped solves (Python 3)"),
    dict(file="chmltech-agent-cfd-trial.zip", label="Trial package",
         note="The five task briefs, rubric, reference answers, scoring and summary scripts, scores, the reviewer's summary and every attempt's report, answer and review files, with README"),
]
