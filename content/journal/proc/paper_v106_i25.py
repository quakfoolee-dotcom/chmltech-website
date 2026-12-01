"""Chmltech Online Journal, Vol. 106, Issue 25: AI Surrogate Models for CFD: Answers in Milliseconds Instead of Hours,
and Where They Fail (Dec 1 2026).

Worked case: the pitched blade turbine of reactor R-101 (Issue 24), with blade angle, D/T and C/T varied over a CFD
dataset solved with the Issue 24 model at its coarse mesh level; Gaussian process, quadratic response surface and neural
network surrogates against published values; a POD field surrogate; learning curve, one round of active learning, and an
optimization checked by CFD. Every number comes from content/journal/proc/models/surrogate/results.json (analyse.py) and
pod.json (pod.py); placeholders <<name>> are filled by V below. Figure 2 is interactive (content/journal/live/sur25.html,
assets/js/sur25.js); fig2-explorer.svg is its print and no-script version."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "models", "surrogate")
RES = json.load(open(os.path.join(MD, "results.json")))
POD = json.load(open(os.path.join(MD, "pod.json")))
DS, SC, AL, TM, OPT, MB, ANC = RES["dataset"], RES["scalar"], RES.get("active"), RES["timing"], RES["optimum"], RES["mesh_bias"], RES["anchor"]

PUBLISHED = "2026-12-01"
SLUG = "ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail"
DIVISION = "Division of Artificial Intelligence and Machine Learning"
LIVE = {"fig2-explorer": "sur25"}


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=0): return f"{abs(x) * 100:.{d}f}%"
def pp(x, d=1): return f"{abs(x):.{d}f}%"           # x already in percent
def sgn(x, d=0): return ("+" if x >= 0 else "−") + f"{abs(x):.{d}f}%"   # x in percent
NUMW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
def nw(n): return NUMW.get(n, str(n))


KIND = {"GP": "Gaussian process", "RS": "quadratic response surface", "NN": "neural network", "BASE": "published values"}
V = {}
# ---- dataset ------------------------------------------------------------------------------------------------------
V.update(n_run=str(DS["n_run"]), n_ok=str(DS["n_ok"]), n_rej=str(DS["n_run"] - DS["n_ok"]), n_rej_w=nw(DS["n_run"] - DS["n_ok"]),
         cells_lo=f"{DS['cells']['min']:,}", cells_hi=f"{DS['cells']['max']:,}",
         cpu_mean=f(DS["cpu_min"]["mean"], 0), cpu_lo=f(DS["cpu_min"]["min"], 0), cpu_hi=f(DS["cpu_min"]["max"], 0), cpu_tot=f(DS["cpu_min"]["total_h"], 1),
         cpu_train=f(sum(c['cpu_s'] for c in RES['cases'] if c['set'] == 'train') / 3600, 1),
         it_lo=f"{DS['iterations']['min']:,}", it_hi=f"{DS['iterations']['max']:,}",
         bal_med=pc(DS["torque_balance_median_pct"] / 100, 1), bal_max=pc(DS["torque_balance_max_pct"] / 100, 1),
         np_lo=f(DS["Np_range"][0]), np_hi=f(DS["Np_range"][1]), nq_lo=f(DS["Nq_range"][0]), nq_hi=f(DS["Nq_range"][1]),
         yp_lo=f(DS["yplus_median_range"][0], 0), yp_hi=f(DS["yplus_median_range"][1], 0))
V.update(n_train=str(SC["Np"]["n_train"]), n_held=str(SC["Np"]["n_held"]), n_train_w=nw(SC["Np"]["n_train"]))
# Reynolds number rho N D^2 / mu over the training range of D/T and for the largest extrapolation (Issue 24 conditions, frozen copy)
_PV = json.load(open(os.path.join(HERE, "models", "stirred", "post_values.json")))
def _re(dt): return _PV["RHO"] * _PV["N"] * (dt * _PV["T_D"]) ** 2 / _PV["MU"] / 1e6
V.update(re_lo=f(_re(0.25), 1), re_hi=f(_re(0.50), 1), re_x3=f(_re(0.55), 1))
# settled cases that still varied by more than the 0.5% tolerance within the stopping test's 750-iteration span (monitor.json)
_osc = [max(x["final_dev"].values()) for x in DS["settled_window"] if max(x["final_dev"].values()) > 0.5]
V.update(n_settled_osc_w=nw(len(_osc)), osc_lo=pp(min(_osc), 1) if _osc else "–", osc_hi=pp(max(_osc), 1) if _osc else "–")
CASES = {c["id"]: c for c in RES["cases"]}
REJ = [CASES[r["id"]] for r in DS["rejected"]]
V["rej_list"] = "; ".join(f"{c['angle']:.0f}°, D/T {c['d_t']:.2f}, C/T {c['c_t']:.2f}" for c in REJ)
V["rej_ct_lo"] = f(min(c["c_t"] for c in REJ)) if REJ else "–"
by_set = {}
for c in RES["cases"]: by_set.setdefault(c["set"], []).append(c)
for s in ("train", "test", "extrap", "active", "check"):
    V[f"nset_{s}"] = str(len(by_set.get(s, []))); V[f"nset_{s}_ok"] = str(sum(1 for c in by_set.get(s, []) if c["ok"]))
    V[f"nset_{s}_rej"] = str(sum(1 for c in by_set.get(s, []) if not c["ok"]))
# anchor
V.update(anc_np=f(ANC["Np"], 4), anc_np24=f(ANC["Np_issue24"], 4), anc_nq=f(ANC["Nq"], 4), anc_nq24=f(ANC["Nq_issue24"], 4),
         anc_cells=f"{ANC['cells']:,}", anc_it=f"{ANC['iterations']:,}")
# mesh bias (Issue 24 mesh study)
MSR = MB["runs"]; G = MB["gci"]["Np"]
V.update(ms_c=f(MSR[0]["Np"]), ms_m=f(MSR[1]["Np"]), ms_f=f(MSR[2]["Np"]), ms_ext=f(G["extrapolated"]), ms_gci=pc(G["gci_fine"], 0),
         ms_ratio_f=f(MSR[2]["Np"] / MSR[0]["Np"], 3), ms_ratio_e=f(G["extrapolated"] / MSR[0]["Np"], 3),
         ms_pct_f=pc(MSR[2]["Np"] / MSR[0]["Np"] - 1), ms_pct_e=pc(G["extrapolated"] / MSR[0]["Np"] - 1),
         ms_nq_c=f(MSR[0]["Nq"], 3), ms_nq_f=f(MSR[2]["Nq"], 3), ms_nq_pct=pc(MSR[2]["Nq"] / MSR[0]["Nq"] - 1))
# ---- scalar surrogates --------------------------------------------------------------------------------------------
for t in ("Np", "Nq"):
    T = SC[t]; p = t.lower()
    for k in ("GP", "RS", "NN", "BASE"):
        V[f"{p}_{k.lower()}_cv"] = pp(T[k]["cv"]["rmse_pct"]); V[f"{p}_{k.lower()}_held"] = pp(T[k]["held"]["rmse_pct"])
        V[f"{p}_{k.lower()}_max"] = pp(T[k]["held"]["max_abs_pct"])
    best = min(("GP", "RS", "NN"), key=lambda k: T[k]["held"]["rmse_pct"])
    V[f"{p}_best"] = KIND[best]
    L = T["GP_loo"]; V[f"{p}_loo_c1"] = pc(L["cover1"]); V[f"{p}_loo_c2"] = pc(L["cover2"]); V[f"{p}_loo_rmse"] = pp(L["rmse_pct"])
    V[f"{p}_held_c2"] = f"{round(T['GP_held_cover']['c2'] * T['n_held'])} of {T['n_held']}"
    V[f"{p}_held_c1"] = f"{round(T['GP_held_cover']['c1'] * T['n_held'])} of {T['n_held']}"
    V[f"{p}_sd_int"] = f(T["GP_sd_interior"]["median"], 3); V[f"{p}_sd_int95"] = f(T["GP_sd_interior"]["p95"], 3)
    ls = T["GP_lengthscales"]; V[f"{p}_ls"] = ", ".join(f(x, 2) for x in ls)
    lc = T["learning_curve"]; V[f"{p}_lc_first"] = str(lc[0]["n"]); V[f"{p}_lc_gp_first"] = pp(lc[0]["GP"]); V[f"{p}_lc_gp_last"] = pp(lc[-1]["GP"])
    V[f"{p}_lc_last"] = str(lc[-1]["n"])
    n16 = [r for r in lc if r["n"] == 16]; V[f"{p}_lc_gp16"] = pp(n16[0]["GP"]) if n16 else "–"
EX = {t: {e["id"]: e for e in SC[t]["extrap"]} for t in ("Np", "Nq")}
EXL = {"pbt_x01": "70° blades", "pbt_x02": "90° (flat-blade turbine)", "pbt_x03": "D/T = 0.55", "pbt_x04": "C/T = 0.15"}
for i, (eid, lab) in enumerate(EXL.items(), 1):
    for t in ("Np", "Nq"):
        e = EX[t].get(eid)
        if not e: continue
        p = f"x{i}_{t.lower()}"
        V.update({p: f(e["truth"], 2 if t == "Np" else 3), p + "_gp": f(e["GP"], 2 if t == "Np" else 3), p + "_gperr": sgn(e["GP_err_pct"]),
                  p + "_rs": sgn(e["RS_err_pct"]), p + "_nn": sgn(e["NN_err_pct"]), p + "_base": sgn(e["BASE_err_pct"]),
                  p + "_sd2": pc(2 * e["GP_sd"] / e["truth"]), p + "_z": f(abs(e["GP_z"]), 1)})
# ---- active learning ----------------------------------------------------------------------------------------------
if AL:
    for t in ("Np", "Nq"):
        a = AL[t]; p = t.lower()
        V.update({f"al_{p}": pp(a["active"]["rmse_pct"]), f"al_{p}_sob": pp(a["sobol"]["rmse_pct"]),
                  f"al_{p}_max": pp(a["active"]["max_abs_pct"]), f"al_{p}_sob_max": pp(a["sobol"]["max_abs_pct"]),
                  f"al_{p}_sd": f(a["maxsd_active"], 3), f"al_{p}_sd_sob": f(a["maxsd_sobol"], 3)})
    V["al_neval"] = str(AL["Np"]["n_eval"]); V["al_n"] = str(AL["Np"]["n_active"])
    V["al_n_w"] = nw(AL["Np"]["n_active"])
# ---- field surrogate ----------------------------------------------------------------------------------------------
V.update(pod_modes=str(POD["modes"]), pod_e1=pc(POD["energy"][0]), pod_e3=pc(POD["energy"][2]), pod_loo=pc(POD["loo"]["median"]), pod_loo_max=pc(POD["loo"]["max"]))
_te = [t for t in POD["tests"] if t["set"] in ("test", "anchor")]; _ex = [t for t in POD["tests"] if t["set"] == "extrap"]
import statistics as _st
V.update(pod_te=pc(_st.median(t["pod_gp"] for t in _te)), pod_te_mean=pc(_st.median(t["mean_field"] for t in _te)),
         pod_te_near=pc(_st.median(t["nearest"] for t in _te)), pod_te_proj=pc(_st.median(t["projection"] for t in _te)),
         pod_ex=pc(_st.median(t["pod_gp"] for t in _ex)) if _ex else "–", pod_ex_max=pc(max(t["pod_gp"] for t in _ex)) if _ex else "–",
         pod_ex_proj=pc(_st.median(t["projection"] for t in _ex)) if _ex else "–")
# ---- cost and optimum ---------------------------------------------------------------------------------------------
V.update(t_one=f(TM["predict_one_ms"], 1), t_batch=f(TM["predict_100k_s"], 2), t_fit=f(TM["gp_fit_s"], 1), speedup=f"{TM['speedup']:,.0f}",
         speedup_k=f"{TM['speedup'] / 1000:,.0f}", speedup_m=f"{TM['speedup'] / 1e6:,.0f}")
FD, FR, I24 = OPT["fixed_D"], OPT["free_D"], OPT["issue24_geometry"]
V.update(opt_a=f(FD["angle"], 0), opt_ct=f(FD["c_t"], 2), opt_P=f(FD["P_kW"]), opt_rpm=f(FD["rpm"], 0), opt_np=f(FD["Np"]), opt_nq=f(FD["Nq"], 3),
         opt_np_sd=f(2 * FD["Np_sd"]), opt_nq_sd=f(2 * FD["Nq_sd"], 3), opt_n=f"{FD['n_eval']:,}",
         i24_P=f(I24["P_kW"]), i24_rpm=f(I24["rpm"], 0), opt_save=pc(1 - FD["P_kW"] / I24["P_kW"]),
         Q=f(OPT["Q_target"], 3), opt_search=f(OPT["search_s"], 2))
# relative ±2σ of the predicted power, first-order: P ∝ Np/Nq³ at fixed D and Q
_rb = 2 * math.sqrt((FD["Np_sd"] / FD["Np"]) ** 2 + (3 * FD["Nq_sd"] / FD["Nq"]) ** 2)
V.update(opt_P_band=pc(_rb), _opt_band_gt_save=str(_rb > 1 - FD["P_kW"] / I24["P_kW"]))
CK = OPT.get("check")
if CK:
    V.update(ck_np=f(CK["Np_cfd"]), ck_nq=f(CK["Nq_cfd"], 3), ck_P=f(CK["P_kW_cfd"]), ck_np_err=sgn(CK["Np_err_pct"]), ck_nq_err=sgn(CK["Nq_err_pct"]),
             ck_P_err=sgn(CK["P_err_pct"]), ck_in=("inside" if CK["inside_band"] else "outside"), ck_rpm=f(CK["rpm_cfd"], 0))
    # Issue 24 geometry, coarse-mesh CFD (the anchor case), at the same duty: P scales as Np/Nq^3 at fixed D and Q
    _p24 = CK["P_kW_anchor"]; _d = CK["vs_anchor_pct"] / 100; _dw = CK["vs_anchor_walls_pct"] / 100
    V.update(i24_P_cfd=f(_p24), ck_vs24=pc(_d), ck_vs24_w=pc(_dw), ck_P_w=f(CK["P_kW_cfd_walls"]), i24_P_cfd_w=f(CK["P_kW_anchor_walls"]),
             ck_bal=pc(abs(CK["torque_balance_pct"]) / 100, 1))
    _lo, _hi = sorted([_d, _dw])
    V["ck_verdict_short"] = (f"the optimum needed {pc(_lo)} to {pc(_hi)} more power than the Issue 24 geometry: no saving" if _lo > 0 else f"a change of {pc(_lo)} to {pc(_hi)}")
    V["ck_verdict"] = (f"Checked by CFD, on the same coarse mesh, the surrogate's optimum needs {pc(_lo)} to {pc(_hi)} more power than the geometry it was meant to improve on "
                       f"(the range is between the impeller and the wall torque, which differ by <<ck_bal>> at this geometry, the largest imbalance of any settled case), not {V['opt_save']} less: no saving."
                       if _lo > 0 else f"Checked by CFD, the optimum changes the power by {pc(_lo)} to {pc(_hi)} against the Issue 24 geometry, against the {V['opt_save']} saving the surrogate predicted.")


def fill(s):
    def rep(m):
        k = m.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    return re.sub(r"<<(\w+)>>", rep, s)


META = dict(
    volume=106, issue=25,
    title="AI Surrogate Models for CFD: Answers in Milliseconds Instead of Hours, and Where They Fail",
    short_title="AI Surrogate Models for CFD",
    meta=fill("Gaussian process, response surface and neural network surrogates trained on <<n_ok>> stirred-reactor CFD runs: accuracy, honest error bars, extrapolation failures and cost."),
    keywords=["surrogate model", "Gaussian process regression", "machine learning", "computational fluid dynamics", "stirred tank",
              "pitched blade turbine", "active learning", "proper orthogonal decomposition"],
)

REFS = {
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers.html'),
    'agpost': ('Lee, Q. F. (2026). Sizing an agitator: Impeller types, flow patterns and power. <em>Chmltech Insights</em>.',
        'https://www.chmltech.com/post/sizing-an-agitator-impeller-types-flow-patterns-and-power.html'),
    'cfdcost': ('Lee, Q. F. (2026). Buy, outsource or build: What CFD costs a small company. <em>Chmltech Insights</em> (CFD series, Part 6).',
        'https://www.chmltech.com/post/buy-outsource-or-build-what-cfd-costs-a-small-company.html'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations.html'),
    'aibench': ('Lee, Q. F. (2026). Can an AI agent do process engineering calculations? A benchmark of three models, with and without code. <em>Chmltech Online Journal, 106</em>(22).',
        'https://www.chmltech.com/post/can-an-ai-agent-do-process-engineering-calculations-a-benchmark-of-three-models-with-and-without-code.html'),
    'twin': ('Lee, Q. F. (2026). Hybrid digital twins for heat exchanger fouling: Physics, machine learning and the combination tested on a steam preheater. <em>Chmltech Online Journal, 106</em>(23).',
        'https://www.chmltech.com/post/hybrid-digital-twins-for-heat-exchanger-fouling-physics-machine-learning-and-the-combination-tested-on-a-steam-preheater.html'),
    'rasmussen': ('Rasmussen, C. E., &amp; Williams, C. K. I. (2006). <em>Gaussian processes for machine learning</em>. MIT Press.',
        'http://gaussianprocess.org/gpml/'),
    'forrester': ('Forrester, A. I. J., Sóbester, A., &amp; Keane, A. J. (2008). <em>Engineering design via surrogate modelling: A practical guide</em>. Wiley.',
        'https://doi.org/10.1002/9780470770801'),
    'jones': ('Jones, D. R., Schonlau, M., &amp; Welch, W. J. (1998). Efficient global optimization of expensive black-box functions. <em>Journal of Global Optimization, 13</em>(4), 455–492.',
        'https://doi.org/10.1023/A:1008306431147'),
    'sobol': ('Sobol’, I. M. (1967). On the distribution of points in a cube and the approximate evaluation of integrals. <em>USSR Computational Mathematics and Mathematical Physics, 7</em>(4), 86–112.',
        'https://doi.org/10.1016/0041-5553(67)90144-9'),
    'mckay': ('McKay, M. D., Beckman, R. J., &amp; Conover, W. J. (1979). A comparison of three methods for selecting values of input variables in the analysis of output from a computer code. <em>Technometrics, 21</em>(2), 239–245.',
        'https://doi.org/10.1080/00401706.1979.10489755'),
    'loeppky': ('Loeppky, J. L., Sacks, J., &amp; Welch, W. J. (2009). Choosing the sample size of a computer experiment: A practical guide. <em>Technometrics, 51</em>(4), 366–376.',
        'https://doi.org/10.1198/TECH.2009.08040'),
    'kennedy': ('Kennedy, M. C., &amp; O’Hagan, A. (2000). Predicting the output from a complex computer code when fast approximations are available. <em>Biometrika, 87</em>(1), 1–13.',
        'https://doi.org/10.1093/biomet/87.1.1'),
    'berkooz': ('Berkooz, G., Holmes, P., &amp; Lumley, J. L. (1993). The proper orthogonal decomposition in the analysis of turbulent flows. <em>Annual Review of Fluid Mechanics, 25</em>, 539–575.',
        'https://doi.org/10.1146/annurev.fl.25.010193.002543'),
    'guo': ('Guo, M., &amp; Hesthaven, J. S. (2019). Data-driven reduced order modeling for time-dependent problems. <em>Computer Methods in Applied Mechanics and Engineering, 345</em>, 75–99.',
        'https://doi.org/10.1016/j.cma.2018.10.029'),
    'ortali': ('Ortali, G., Demo, N., &amp; Rozza, G. (2022). A Gaussian process regression approach within a data-driven POD framework for engineering problems in fluid dynamics. <em>Mathematics in Engineering, 4</em>(3).',
        'https://doi.org/10.3934/mine.2022021'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
        'https://jmlr.org/papers/v12/pedregosa11a.html'),
    'scipy': ('Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. <em>Nature Methods, 17</em>, 261–272.',
        'https://doi.org/10.1038/s41592-019-0686-2'),
    'hemrajani': ('Hemrajani, R. R., &amp; Tatterson, G. B. (2004). Mechanically stirred vessels. In E. L. Paul, V. A. Atiemo-Obeng, &amp; S. M. Kresta (Eds.), <em>Handbook of industrial mixing: Science and practice</em> (pp. 345–390). Wiley.',
        'https://doi.org/10.1002/0471451452.ch6'),
    'hiraoka': ('Hiraoka, S., Kamei, N., Kato, Y., Tada, Y., Cheon, H. G., &amp; Yamaguchi, T. (1997). Power correlation for pitched blade paddle impeller in agitated vessels with and without baffles. <em>Kagaku Kogaku Ronbunshu, 23</em>(6), 969–975.',
        'https://doi.org/10.1252/kakoronbunshu.23.969'),
    'chapple': ('Chapple, D., Kresta, S. M., Wall, A., &amp; Afacan, A. (2002). The effect of impeller and tank geometry on power number for a pitched blade turbine. <em>Chemical Engineering Research and Design, 80</em>(4), 364–372.',
        'https://doi.org/10.1205/026387602317446407'),
    'kresta': ('Kresta, S. M., &amp; Wood, P. E. (1993). The mean flow field produced by a 45° pitched blade turbine: Changes in the circulation pattern due to off bottom clearance. <em>The Canadian Journal of Chemical Engineering, 71</em>(1), 42–53.',
        'https://doi.org/10.1002/cjce.5450710107'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
}

ABSTRACT_T = "A surrogate model is a fast statistical stand-in for an expensive simulation: trained on solved cases, it predicts new ones almost instantly. It is tested here, for a process engineer, on the stirred reactor of the previous issue. The pitched blade turbine of reactor R-101 was solved with the same OpenFOAM model at its coarse mesh level for <<n_run>> geometries, varying blade angle (30° to 60°), D/T (0.25 to 0.50) and C/T (0.20 to 0.50); <<n_rej_w>> cases did not settle and were set aside. A Gaussian process, a quadratic response surface and a small neural network were compared with published values. On held-out cases the surrogates predicted the pumping number within <<nq_best_held>> RMS against <<nq_base_held>> for the published value, but the power number only within <<np_best_held>> against <<np_base_held>>. The Gaussian process's error bars were too narrow: <<np_loo_c2>> of leave-one-out power numbers fell within two standard deviations. Outside the training range errors reached <<ex_worst>>, and the worst was missed by the band. Active learning gave no clear gain once the kernel and the number of cases were held equal. A field surrogate built on proper orthogonal decomposition reproduced the flow pattern only roughly. An optimization on the surrogate predicted a <<opt_save>> power saving; one CFD check found <<ck_verdict_short>>. A prediction took <<t_one>> ms against about <<cpu_mean>> minutes of CFD, but the surrogate learns the coarse-mesh CFD, which reads about <<ms_pct_e>> low, and its gaps."

BODY_T = r"""
## Introduction

The previous issue solved reactor R-101 of the Chmltech equipment sizing series with three impellers in OpenFOAM and compared the power and pumping numbers with published values [@i24]. Each solution took between half an hour and an hour and a half of one processor core. That is cheap for one answer and expensive for a design study: a sweep of blade angle, diameter and clearance at five values each is 125 cases, and an optimizer may ask for hundreds.

A surrogate model, also called a metamodel or response surface, is a fast approximation of an expensive simulation, trained on a set of solved cases [@forrester]. Once trained it returns an answer in milliseconds. The idea is old in engineering design, where kriging, the geostatistical name for Gaussian process regression, has been used to stand in for simulations since the 1990s [@jones, @rasmussen]. It is now often sold as artificial intelligence. How many CFD runs does a useful surrogate need? How accurate is it inside the range it was trained on? Does it say when it is guessing? What does it cost, and when does it pay? And what does it actually learn: the physics, or the simulation, errors included?

This paper answers those questions for one well-defined problem: the power number and pumping number of a four-blade pitched blade turbine in R-101 as functions of three geometric choices. It follows the journal's earlier work on AI in engineering calculations, which found that the risk lies less in the arithmetic than in the inputs and the framing [@aibench], and on hybrid digital twins, which found that a data model is only as good as the range of its data [@twin].

## The CFD Dataset

### 2.1 The model

Every case was solved with the stirred-reactor model of Issue 24, unchanged: reactor R-101 (T = H = 2.34 m, four baffles of width T/12, a water-like liquid at 84 rpm), steady multiple-reference-frame flow with the standard k–ε model and wall functions in OpenFOAM v1912, a 90° periodic sector, and the same convergence test, which stops a case when the power number from the impeller torque, the power number from the torque on the tank walls and the pumping number have each changed by less than 0.5% between two samples 750 iterations apart, after at least 1,500 iterations [@i24]. The test compares only those two samples, so a quantity can still swing between them: <<n_settled_osc_w>> settled cases varied by <<osc_lo>> to <<osc_hi>> within that span, small against the surrogates' errors in Section 4. Only the impeller changes. It is a four-blade pitched blade turbine with flat blades of width D/5, pumping down, and three of its dimensions are varied (Table 1). Everything the Issue 24 model ties to the impeller, the rotating zone, the refinement zone around the blades and the blade proportions, moves with it, and the background mesh keeps the same cell size, so a change of clearance does not change the resolution.

TABLE Inputs of the dataset and their ranges.
| Input | Symbol | Range | Issue 24 value |
| Blade angle from the horizontal | θ | 30° to 60° | 45° |
| Impeller diameter over tank diameter | D/T | 0.25 to 0.50 | 0.377 (D = 0.88 m) |
| Clearance over tank diameter (to blade mid-height) | C/T | 0.20 to 0.50 | 0.333 |

To keep the dataset affordable on two processor cores, every case uses the coarse mesh of the Issue 24 mesh study, <<cells_lo>> to <<cells_hi>> cells in the 90° sector. A first case at the Issue 24 geometry reproduced the Issue 24 coarse-mesh result exactly: Np = <<anc_np>> against <<anc_np24>>, Nq = <<anc_nq>> against <<anc_nq24>>, on <<anc_cells>> cells in <<anc_it>> iterations. The coarse mesh has a cost, discussed in Section 8: it reads the power number low.

The speed was held at 84 rpm. The impeller Reynolds number ρND²/μ runs from about <<re_lo>> to <<re_hi>> million across the training range (<<re_x3>> million for the largest extrapolation), where the power and pumping numbers of a baffled tank no longer depend on it [@hemrajani], so a change of speed would add cost but no information.

### 2.2 The cases

The training set is the first <<nset_train>> points of a scrambled Sobol sequence over the three inputs [@sobol, @scipy], of which <<n_train>> settled (Section 2.3). Taken in order, any leading part of a Sobol sequence is itself spread evenly through the space, which allows a learning curve to be drawn from one set of runs. A common rule of thumb asks for about ten cases per input [@loeppky]. A separate Latin hypercube of eight points inside the central 90% of each range is the held-out test set [@mckay], and the Issue 24 geometry joins it as a ninth. Four extrapolation cases each take one input outside its range: blades at 70°, a 90° flat-blade turbine (radial flow, a different kind of impeller), D/T = 0.55 and C/T = 0.15. Eight more cases were chosen by active learning (Section 6), and one checks an optimum found with the surrogate (Section 7). Figure 1 shows the design.

FIG fig1-design || The <<n_run>> CFD cases in the three input planes: training points from the Sobol sequence, the held-out test set, the four extrapolations and the cases added by active learning and as a check. Open symbols are cases that did not settle to a steady solution and were set aside. The shaded box is the training range. || Three scatter plots of the cases in the planes of blade angle against D/T, blade angle against C/T and D/T against C/T: the training and test points fill the shaded box evenly, the active-learning points sit near its corners, the extrapolation points lie outside it, and most open symbols of rejected cases lie at high clearance. ||

### 2.3 Cases that did not settle

<<rej_para>>

The <<n_ok>> settled cases took <<it_lo>> to <<it_hi>> iterations and <<cpu_lo>> to <<cpu_hi>> minutes of one processor core each, <<cpu_tot>> core-hours in all including the rejected cases. Their wall and impeller torques agree within <<bal_med>> in the median and <<bal_max>> at worst, and every equation was forced to solve at least once in every iteration. Across the training and test sets the power number runs from <<np_lo>> to <<np_hi>> and the pumping number from <<nq_lo>> to <<nq_hi>>: blade angle and diameter change the power number almost fourfold.

## Surrogate Models

Four ways of predicting Np and Nq from (θ, D/T, C/T) were compared, each with the inputs scaled to the unit cube.

A Gaussian process treats the unknown function as a random function whose values at any set of points are jointly normal, with a covariance that falls off with distance [@rasmussen]. Trained on n cases with outputs y, it predicts at a new point x* a mean and a variance, Eq. (1) and Eq. (2):

TEX \mu(\mathbf{x}_*) = \mathbf{k}_*^{\mathsf{T}} \left(\mathbf{K} + \sigma_n^2 \mathbf{I}\right)^{-1} \mathbf{y}

TEX \sigma^2(\mathbf{x}_*) = k(\mathbf{x}_*, \mathbf{x}_*) - \mathbf{k}_*^{\mathsf{T}} \left(\mathbf{K} + \sigma_n^2 \mathbf{I}\right)^{-1} \mathbf{k}_*

where K holds the covariances between training cases, k* those between the new point and the training cases, and σn² is a small noise term. The covariance here is a squared exponential with a separate length scale for each input, Eq. (3), whose amplitude, length scales and noise were fitted by maximizing the marginal likelihood, with ten restarts [@pedregosa]:

TEX k(\mathbf{x}, \mathbf{x}') = s^2 \exp\!\left(-\frac{1}{2}\sum_{j=1}^{3} \frac{(x_j - x'_j)^2}{\ell_j^2}\right)

The variance is what makes the Gaussian process attractive: it is the model's own estimate of its error, small near training cases and growing away from them. Whether that estimate can be trusted is tested in Section 5.

A quadratic response surface fits the ten terms of a full second-order polynomial in the three inputs by least squares; it is the classical tool of design of experiments. A neural network, a multilayer perceptron with two hidden layers of 16 units and smooth activation, was trained by quasi-Newton optimization with light weight decay; the prediction is the average of five networks started from different random weights. Finally, published values: Np = 1.27 for a four-blade 45° turbine [@hemrajani], scaled with blade angle by the factor \((2\theta/\pi)^{0.9}\sin^{1.6}\theta\) of Hiraoka and co-workers' correlation for pitched paddles [@hiraoka], in its fully baffled form; R-101's baffles are narrower than the fully baffled condition, so the scaling is an approximation, and Nq = 0.79 [@hemrajani]. The published values have no dependence on D/T or clearance, although the power number of a pitched blade turbine is known to depend on both [@chapple]; they stand for what an engineer would use with no CFD at all.

## Accuracy Inside the Training Range

Figure 2 lets the reader explore the trained models. Table 2 gives the errors. Each model was scored two ways: by 8-fold cross-validation on the training set, in which each case is predicted by a model trained on the others, and on the held-out cases, which no model saw.

FIG fig2-explorer || The trained surrogates of the power and pumping numbers, plotted against blade angle for the chosen D/T and clearance. The band is the Gaussian process's 95% interval (±2σ); the shaded strip is the training range of blade angle; dots are CFD cases near the chosen D/T and clearance. In the live figure the reader can move the three inputs, including outside the training range, and compare all four models; the printed figure shows the Issue 24 geometry. || Two charts against blade angle from 20 to 90 degrees: the power number rises steeply with angle and the pumping number more gently; the Gaussian process's band is narrow inside the training range of 30 to 60 degrees and widens outside it; the published-values curve for the power number lies above the CFD points at this geometry. ||

TABLE RMS error of each model, as a percentage of the CFD value: 8-fold cross-validation on the <<n_train>> settled training cases, and the <<n_held>> held-out cases (largest error in brackets).
| Model | Np, cross-validation | Np, held out | Nq, cross-validation | Nq, held out |
| Gaussian process | <<np_gp_cv>> | <<np_gp_held>> (<<np_gp_max>>) | <<nq_gp_cv>> | <<nq_gp_held>> (<<nq_gp_max>>) |
| Quadratic response surface | <<np_rs_cv>> | <<np_rs_held>> (<<np_rs_max>>) | <<nq_rs_cv>> | <<nq_rs_held>> (<<nq_rs_max>>) |
| Neural network | <<np_nn_cv>> | <<np_nn_held>> (<<np_nn_max>>) | <<nq_nn_cv>> | <<nq_nn_held>> (<<nq_nn_max>>) |
| Published values | <<np_base_cv>> | <<np_base_held>> (<<np_base_max>>) | <<nq_base_cv>> | <<nq_base_held>> (<<nq_base_max>>) |

<<acc_para>>

FIG fig3-parity || Predicted against CFD power and pumping numbers for the <<n_held>> held-out cases, for the three surrogates and the published values; the shaded band is ±5%, and the legend gives each model's RMS error. || Two parity plots: the surrogates' points lie close to the diagonal for both quantities, mostly within the ±5% band; the published values scatter above and below it for the power number and form a single horizontal line for the pumping number. ||

## Does the Uncertainty Tell the Truth?

A surrogate that says how sure it is can be used safely: trust the answer where the band is narrow, run the CFD where it is wide. That only works if the band is honest. In leave-one-out validation, each training case was predicted by a Gaussian process trained on all the others, with its hyperparameters refitted, and the error was compared with the predicted standard deviation. For a calibrated model about 68% of errors should lie within one standard deviation and 95% within two. <<cal_para>>

The extrapolation cases are the harder test (Table 3 and Figure 4). <<ex_para>>

TABLE The extrapolation cases: CFD values, and the error of each model; for the Gaussian process, its ±2σ band as a percentage of the CFD value. The fourth case, a 90° flat-blade turbine, did not settle and is not shown.
| Case | Quantity | CFD | Gaussian process (±2σ) | Response surface | Neural network | Published values |
| 70° blades | Np | <<x1_np>> | <<x1_np_gperr>> (±<<x1_np_sd2>>) | <<x1_np_rs>> | <<x1_np_nn>> | <<x1_np_base>> |
| | Nq | <<x1_nq>> | <<x1_nq_gperr>> (±<<x1_nq_sd2>>) | <<x1_nq_rs>> | <<x1_nq_nn>> | <<x1_nq_base>> |
| D/T = 0.55 | Np | <<x3_np>> | <<x3_np_gperr>> (±<<x3_np_sd2>>) | <<x3_np_rs>> | <<x3_np_nn>> | <<x3_np_base>> |
| | Nq | <<x3_nq>> | <<x3_nq_gperr>> (±<<x3_nq_sd2>>) | <<x3_nq_rs>> | <<x3_nq_nn>> | <<x3_nq_base>> |
| C/T = 0.15 | Np | <<x4_np>> | <<x4_np_gperr>> (±<<x4_np_sd2>>) | <<x4_np_rs>> | <<x4_np_nn>> | <<x4_np_base>> |
| | Nq | <<x4_nq>> | <<x4_nq_gperr>> (±<<x4_nq_sd2>>) | <<x4_nq_rs>> | <<x4_nq_nn>> | <<x4_nq_base>> |

FIG fig4-extrapolation || Error of each model on the three extrapolation cases that settled, as a percentage of the CFD value, with the Gaussian process's own ±2σ band. || Two grouped bar charts, for the power and pumping numbers: errors grow well beyond those inside the range, most of all for the pumping number with the largest impeller, D/T = 0.55, where the Gaussian process's error bar misses the CFD value; at 70-degree blades the published values are furthest off for the power number. ||

CALLOUT A surrogate is an interpolator. Outside the range of its training cases its answers are guesses, and its own error estimate is a guess about a guess. Check that every input of a new case lies inside the training range before using the answer.

## How Many CFD Runs?

Figure 5 shows the error on the held-out cases as the training set grows through the Sobol sequence. <<lc_para>>

FIG fig5-learning-curve || RMS error on the held-out cases against the number of settled training cases, taken in Sobol order, for the three surrogates; the dashed line is the published values. || Two line charts for the power and pumping numbers: the power-number errors fall unevenly as cases are added, with a low point at 12 cases, while the pumping-number errors drop to about 3 percent by 12 cases and stay there; the response surface starts at 12 cases; from 12 cases on every surrogate is below the published values. ||

Active learning chooses the next cases where the model is least sure, instead of following a fixed design [@jones, @forrester]. Starting from the first 16 Sobol cases, eight new geometries were picked one at a time from 4,096 candidates, each where the larger of the two Gaussian processes' scaled standard deviations was greatest, and the pick was then treated as observed at its predicted value so that the next pick went elsewhere. <<al_para>>

## Cost, and When a Surrogate Pays

A Gaussian process trained on the training cases predicts one geometry in <<t_one>> ms, and 100,000 geometries in <<t_batch>> s; fitting it, with ten restarts, takes <<t_fit>> s. One coarse-mesh CFD case took about <<cpu_mean>> minutes of one core, so a prediction is millions of times faster (the exact ratio depends on the machine and varies from run to run). The speed is not the cost, though. The cost is the training set: <<cpu_tot>> core-hours for this paper's <<n_run>> cases, of which the <<nset_train>> training cases took <<cpu_train>> core-hours, plus the engineer's time to set up, check and reject cases. A surrogate pays when it will be asked many more questions than it took cases to build: a design sweep, an optimization, a sensitivity study, or a tool for colleagues who will never run CFD themselves. For a single question, one CFD run is cheaper than a surrogate [@cfdcost].

As a worked example, the post's duty for R-101 was taken: the impeller flow of its pitched blade turbine at 84 rpm, <<Q>> m³/s [@agpost]. For an impeller of a given diameter the speed that delivers a flow Q is Q/(Nq D³), and the shaft power at that speed follows from Eq. (4):

TEX P = N_p\,\rho N^3 D^5 = \frac{N_p}{N_q^{3}}\,\frac{\rho\,Q^3}{D^4}

With D held at 0.88 m, the surrogate searched <<opt_n>> combinations of blade angle and clearance in under a second. <<opt_para>>

FIG fig6-optimum || Shaft power for the post's duty flow with the impeller diameter held at 0.88 m, from the Gaussian processes for Np and Nq, against blade angle and clearance; the optimum found by the surrogate, the Issue 24 geometry and the CFD check of the optimum are marked. || Contour map of power against blade angle from 30 to 60 degrees and clearance from 0.2 to 0.5: the surrogate's power falls towards lower blade angles, its optimum star sits near the low-angle edge of the range and the Issue 24 geometry at 45 degrees is predicted to use more power; the CFD check at the optimum shows higher power than predicted. ||

## What the Surrogate Learned: The Mesh Bias

A surrogate learns the simulation it was trained on, errors included, so the simulation needs the same checks as any CFD result [@cfdtrust]. Every case here used the coarse mesh, and the Issue 24 mesh study of the pitched blade turbine at its own geometry gave power numbers of <<ms_c>>, <<ms_m>> and <<ms_f>> on the coarse, medium and fine meshes, with an extrapolated value of <<ms_ext>> and a grid convergence index of <<ms_gci>> on the fine mesh [@i24, @celik]. The surrogate's power numbers are therefore about <<ms_pct_f>> below the fine-mesh values and about <<ms_pct_e>> below the extrapolated value, at least near the Issue 24 geometry. The pumping number changed less, from <<ms_nq_c>> to <<ms_nq_f>> (<<ms_nq_pct>>).

The obvious correction is to multiply the surrogate's power numbers by the ratio of fine to coarse, <<ms_ratio_f>>, or of extrapolated to coarse, <<ms_ratio_e>>. That is a one-point correction: it assumes the mesh error is the same fraction everywhere in the design space, and nothing here tests that. The proper tool is a multi-fidelity model, which learns the difference between coarse and fine solutions from a few fine-mesh cases spread through the space [@kennedy]; that would need several fine cases of about two and a half hours each on this hardware, which was beyond this study.

CALLOUT A surrogate trained on CFD is a fast copy of that CFD, mesh error, turbulence model and all. Its error bars describe how well it copies the CFD, not how well the CFD describes the reactor.

## A Surrogate of the Flow Field

A common way to build a surrogate of a field is proper orthogonal decomposition (POD): the fields of the training cases are decomposed into a mean and a set of orthogonal modes ranked by the share of variance they capture, and a regression model predicts the weight of each mode from the inputs [@berkooz, @guo, @ortali]. Here the field is the radial and axial velocity on the vertical plane midway between baffles, as a fraction of the tip speed, on a fixed 32 × 32 grid. <<pod_modes>> modes captured 99% of the variance of the training fields (the first alone <<pod_e1>>, the first three <<pod_e3>>), and a Gaussian process was fitted to each mode's weight.

<<pod_para>>

FIG fig7-fields || In-plane speed on the vertical plane midway between baffles, as a fraction of the tip speed: CFD, the POD surrogate's prediction and their difference, for a held-out case (top) and an extrapolation case (bottom); the difference panel gives the relative error over the plane. || Two rows of three colour maps of the right half of the tank: in the held-out case the predicted single-loop flow resembles the CFD with smeared detail near the impeller; in the extrapolation case the prediction misplaces the impeller stream and the difference map shows large errors there. ||

## Limits of the Study

The study has limits. It covers one impeller type, three inputs and one tank. All cases used the coarse mesh, steady multiple-reference-frame flow and the standard k–ε model of Issue 24, whose own limits apply [@i24]. The test set is small, eight cases and the Issue 24 geometry, so the held-out errors are themselves uncertain by a percentage point or more. The rejected cases leave a gap at high clearance where the surrogate is trained on fewer cases. The field surrogate used one plane, not the whole tank. And the worked optimization used only the power for a given impeller flow; a real choice would weigh solids suspension, gas dispersion or shear, which the dataset does not contain.

## Conclusions

<<concl_list>>

## Appendix: Reproduction

The CFD cases are reproduced with the scripts in the model download: design.py writes the design, batch.py runs the cases (sim.py meshes and solves one case with the Issue 24 model), active.py picks the active-learning cases, analyse.py and pod.py fit and test the surrogates. The appendix script loads the trained Gaussian processes, which are included in the download as plain JSON, and predicts Np and Nq with their uncertainty for any geometry, warning when an input lies outside the training range.

CODE appendix || Appendix script: Np and Nq of a four-blade pitched blade turbine in R-101 from the trained Gaussian processes, with the ±2σ band and a range check (Python 3 with NumPy).
"""

# ---- paragraphs whose wording depends on the results ----------------------------------------------------------------
def _rej_para():
    n = len(REJ)
    if not n: return "Every case settled."
    R_ = {r["id"]: r for r in DS["rejected"]}
    def geo(c): return f"{c['angle']:.0f}°, D/T {c['d_t']:.2f}, C/T {c['c_t']:.2f}"
    osc, steady_imp, drift, flat = [], [], [], []
    for c in REJ:
        m = R_[c["id"]]; sw = m["swing"]; tr = m["trend"]
        if c["angle"] > 60.5: flat.append((c, m))
        elif max(sw.values()) <= 2.0: drift.append((c, m))
        elif sw["Np"] <= 2.0: steady_imp.append((c, m))
        else: osc.append((c, m))
    by = {}
    for c in REJ: by[c["set"]] = by.get(c["set"], 0) + 1
    sets = {"train": "training", "active": "active-learning", "extrap": "extrapolation", "test": "test", "check": "check"}
    where = ", ".join(f"{v} {sets[k]}" for k, v in sorted(by.items(), key=lambda kv: -kv[1]))
    s = (f"{nw(n).capitalize()} of the {DS['n_run']} cases ({where}) did not meet the stopping test within the limit of 5,000 iterations. "
         "Their monitors over the last 1,000 iterations, measured as the swing from lowest to highest value as a percentage of the mean, show three kinds of behaviour. ")
    if osc:
        lo = min(min(m["swing"]["Np"] for _, m in osc), 99); hi = max(m["swing"]["Np"] for _, m in osc)
        wlo = min(m["swing"]["Np_stat"] for _, m in osc); whi = max(m["swing"]["Np_stat"] for _, m in osc)
        s += (f"{nw(len(osc)).capitalize()} ({'; '.join(geo(c) for c, _ in osc)}) swung by {pp(lo, 0)} to {pp(hi, 0)} in the impeller power number and by "
              f"{pp(wlo, 0)} to {pp(whi, 0)} in the wall torque: the signature of a steady solver alternating between circulation patterns. ")
    for c, m in steady_imp:
        s += (f"One ({geo(c)}) held its impeller torque within {pp(m['swing']['Np'], 0)}, but its wall torque swung by {pp(m['swing']['Np_stat'], 0)} and its "
              f"pumping number by {pp(m['swing']['Nq'], 0)}. ")
    for c, m in drift:
        s += (f"One ({geo(c)}) did not oscillate but drifted slowly, by about {pp(m['trend']['Np'], 0)} in power number over the last 1,000 iterations, and "
              "might have settled with more iterations. ")
    for c, m in flat:
        s += (f"The last is the 90° flat-blade extrapolation case, a radial impeller: its power number swung by {pp(m['swing']['Np'], 0)}, and its pumping number, "
              "defined as the downward flow under the blades, has little meaning for a radial discharge and swung far more. That extrapolation therefore has no CFD "
              "answer to test against. ")
    hi_ct = [c for c in REJ if c["angle"] <= 60.5]
    s += (f"All {nw(len(hi_ct))} rejected pitched blade cases have the impeller high in the tank, C/T of {min(c['c_t'] for c in hi_ct):.2f} or more. "
          "Pitched blade turbines are known to change their circulation pattern with clearance, from a stream that reaches the bottom to one that turns "
          "outwards towards the wall, and near the change the flow can switch between the two [@kresta]. "
          "The cases were set aside, not averaged: a steady model has no right answer to give where the flow switches, and a surrogate trained on a forced "
          "average would smooth over a real change in behaviour. The line between settled and rejected is not sharp, though: some settled cases also varied "
          f"by {V['osc_lo']} to {V['osc_hi']} (Section 2.1).")
    return s


def _acc_para():
    T, Q = SC["Np"], SC["Nq"]
    h = {k: T[k]["held"]["rmse_pct"] for k in ("GP", "RS", "NN", "BASE")}; hq = {k: Q[k]["held"]["rmse_pct"] for k in ("GP", "RS", "NN", "BASE")}
    cv = {k: T[k]["cv"]["rmse_pct"] for k in ("GP", "RS", "NN", "BASE")}; cvq = {k: Q[k]["cv"]["rmse_pct"] for k in ("GP", "RS", "NN", "BASE")}
    s = (f"For the power number the surrogates beat the published values on the held-out cases (Figure 3), but not by much: RMS errors of {pp(h['GP'])}, {pp(h['RS'])} "
         f"and {pp(h['NN'])} for the Gaussian process, the response surface and the network, against {pp(h['BASE'])} for the published values. ")
    worse = [KIND[k] for k in ("GP", "RS", "NN") if cv[k] > cv["BASE"]]
    s += (f"Cross-validation, which also tests cases near the edges and corners of the range, is less kind: {pp(cv['GP'])}, {pp(cv['RS'])} and {pp(cv['NN'])} against "
          f"{pp(cv['BASE'])} for the published values")
    s += (f", so the {' and the '.join(worse)} did no better than the published values over the whole range. " if worse else ". ")
    s += ("The power number is the harder quantity here: it changes almost fourfold across the range, and the cross-validation errors show its CFD values "
          "scattering more about a smooth trend than the pumping number\'s. ")
    s += (f"For the pumping number the surrogates are clearly better: {pp(hq['GP'])}, {pp(hq['RS'])} and {pp(hq['NN'])} held out, and {pp(cvq['GP'])}, "
          f"{pp(cvq['RS'])} and {pp(cvq['NN'])} in cross-validation, against {pp(hq['BASE'])} and {pp(cvq['BASE'])} for the single published value, "
          "which cannot follow the strong effect of diameter and clearance on the pumping number that the dataset shows (Figure 2 and Table 2). ")
    def best(c, hh):
        a = min(("GP", "RS", "NN"), key=lambda k: c[k]); b = min(("GP", "RS", "NN"), key=lambda k: hh[k])
        return f"the {KIND[a]} on both counts" if a == b else f"the {KIND[a]} in cross-validation and the {KIND[b]} on the held-out cases"
    s += (f"The lowest errors came from {best(cv, h)} for the power number, and from {best(cvq, hq)} for the pumping number. "
          "With a few dozen cases the differences between the surrogates are modest. The Gaussian process's own figure depends on which of several almost "
          f"equally likely sets of hyperparameters the fit lands on: twenty fits from different starting points gave held-out power-number errors of "
          f"{pp(T['GP_hyper_spread']['held_min'])} to {pp(T['GP_hyper_spread']['held_max'])}, so a difference of a point between the surrogates is not meaningful. "
          "What separates the Gaussian process is not accuracy but its error estimate.")
    return s


def _cal_para():
    L1, L2 = SC["Np"]["GP_loo"], SC["Nq"]["GP_loo"]
    s = (f"For the power number {pc(L1['cover1'])} of the leave-one-out errors fell within one standard deviation and {pc(L1['cover2'])} within two; "
         f"for the pumping number {pc(L2['cover1'])} and {pc(L2['cover2'])}. ")
    under = L1["cover2"] < 0.9 or L2["cover2"] < 0.9
    zmax = max(abs(z) for z in L1["z"])
    _seq = [c["id"] for c in json.load(open(os.path.join(MD, "design.json")))["cases"] if c["set"] == "train"]
    _tr = [CASES[i] for i in _seq if i in CASES and CASES[i]["ok"]]
    _miss = [c for c, z in zip(_tr, L1["z"]) if abs(z) > 2]; _steep = sum(1 for c in _miss if c["angle"] > 55)
    miss_txt = (f"the {nw(len(_miss))} power-number misses beyond two standard deviations are spread through the range, {nw(_steep)} of them with blades steeper than 55°, "
                "where the power number rises fastest")
    s += ("The band is therefore too narrow: the model is more confident than it should be, a common failing of Gaussian processes fitted to small "
          f"datasets, whose length scales are estimated from the same few cases [@rasmussen]. The worst power-number case lay {zmax:.1f} standard deviations "
          f"from its prediction; {miss_txt}. " if under else
          "The band is close to calibrated inside the range. ")
    s += (f"On the held-out cases, which lie in the centre of the range, <<np_held_c2>> power numbers and <<nq_held_c2>> pumping numbers fell within two standard "
          "deviations of the prediction.")
    return s


def _ex_para():
    rows = [(eid, EX["Np"][eid], EX["Nq"][eid]) for eid in EXL if eid in EX["Np"]]
    worst, wq, wl = 0, "", ""
    for eid, e1, e2 in rows:
        for q, e in (("power", e1), ("pumping", e2)):
            m = max(abs(e[k + "_err_pct"]) for k in ("GP", "RS", "NN"))
            if m > worst: worst, wq, wl = m, q, EXL[eid]
    V["ex_worst"] = pp(worst, 0)
    s = ("Each takes one input beyond the edge of the training range while the others stay at the Issue 24 values; the 90° flat-blade case did not settle "
         "(Section 2.3), which leaves three. ")
    s += f"Errors grow well beyond those inside the range, to {pp(worst, 0)} at worst, for the {wq} number at {wl}. "
    miss = [(EXL[eid], q) for eid, e1, e2 in rows for q, e in (("Np", e1), ("Nq", e2)) if abs(e["GP_z"]) > 2]
    big = [(EXL[eid], q) for eid, e1, e2 in rows for q, e in (("Np", e1), ("Nq", e2)) if abs(e["GP_err_pct"]) > 10]
    if miss:
        s += ("The Gaussian process's ±2σ band missed the CFD value for " + "; ".join(f"{q} at {l}" for l, q in miss) +
              ": the model was confidently wrong. ")
    covered_big = [x for x in big if x not in miss]
    _bw = [2 * (EX[q][eid]["GP_sd"] / EX[q][eid]["truth"]) for eid in EX["Np"] for q in ("Np", "Nq") if (EXL[eid], q) in covered_big]
    _bands_lo, _bands_hi = (pc(min(_bw)), pc(max(_bw))) if _bw else ("", "")
    if covered_big:
        s += ("Elsewhere its band did widen enough to cover large errors (" + "; ".join(f"{q} at {l}" for l, q in covered_big) +
              f"), but only by becoming wide: bands of ±{_bands_lo} to ±{_bands_hi} of the value, which are a warning, not an answer. ")
    x3 = EX["Nq"].get("pbt_x03")
    if x3:
        s += (f"The worst miss is instructive. With D/T = 0.55 the CFD pumping number fell to {f(x3['truth'], 3)}, far below every training case, and all three "
              "surrogates were too high: the Gaussian process and the response surface continued the gentle trend inside the range (<<x3_nq_gperr>> and <<x3_nq_rs>>), "
              "and the network turned down but not nearly far enough (<<x3_nq_nn>>). Why the flow drops so sharply was not examined here; the point is that nothing "
              "in the training set shows the change beginning, so no model trained on it could anticipate it. ")
    x1 = EX["Np"].get("pbt_x01")
    if x1:
        s += (f"At 70° the published values, scaled with blade angle by Hiraoka's correlation, were {pp(abs(x1['BASE_err_pct']), 0)} off for the power number, "
              f"further than any surrogate; the response surface, whose quadratic terms happened to curve the right way, was closest at {sgn(x1['RS_err_pct'])}. ")
    s += "The response surface and the network have no band at all, so nothing in their output says that a case is outside their range."
    return s


def _lc_para():
    T, Q = SC["Np"], SC["Nq"]
    lc, lq = T["learning_curve"], Q["learning_curve"]
    base = T["BASE"]["held"]["rmse_pct"]
    s = (f"The training cases are taken in Sobol order, settled cases only. With the first {lc[0]['n']} the Gaussian process predicted the held-out power numbers "
         f"within {pp(lc[0]['GP'])} RMS, {'worse than' if lc[0]['GP'] > base else 'better than'} the published values' {pp(base)}; with {lc[-1]['n']} it reached {pp(lc[-1]['GP'])}. ")
    mono = all(lc[i + 1]["GP"] <= lc[i]["GP"] + 0.05 for i in range(len(lc) - 1))
    if not mono:
        lo = min(lc, key=lambda r: r["GP"])
        s += (f"The curve is not smooth: its lowest point, {pp(lo['GP'])}, came at {lo['n']} cases, and adding cases after that first made it worse before it improved again. "
              "With nine held-out cases, one or two difficult training cases entering the set move the error by several points. ")
    s += (f"The pumping number settled faster: {pp(lq[0]['GP'])} with {lq[0]['n']} cases, then about {pp(lq[1]['GP'])} from {lq[1]['n']} cases on. ")
    s += "The response surface cannot be fitted with fewer cases than its ten terms, and is shown from 12. For this three-input problem a few tens of settled cases were enough to beat the published values; more cases improved the pumping number little and the power number unevenly."
    return s


def _al_para():
    if not AL: return "Active learning was not completed."
    a, b = AL["Np"], AL["Nq"]
    lost = [c for c in REJ if c["set"] == "active"]
    R_ = {r["id"]: r for r in DS["rejected"]}
    drifted = [c for c in lost if max(R_[c["id"]]["swing"].values()) <= 2.0]
    s = (f"The eight picks all lie at or near corners of the range (Figure 1), where the model had no cases. {nw(len(lost)).capitalize()} of them, "
         "both with the impeller high in the tank, did not settle")
    s += (f"; one of those oscillated and the other drifted slowly (Section 2.3). " if len(drifted) == 1 and len(lost) == 2 else ". ")
    s += (f"The first comparison is between a Gaussian process trained on the {a['n_base']} settled cases among the first 16 Sobol points plus the {nw(a['n_active'])} "
          f"settled picks, and one trained on the {a['n_sobol']} settled cases among the first 24 Sobol points, each with its hyperparameters fitted to its own cases, "
          f"both evaluated on {a['n_eval']} cases that neither used: the held-out set and the settled cases among Sobol points 25 to 32. "
          f"Active learning gave RMS errors of {pp(a['active']['rmse_pct'])} for Np and {pp(b['active']['rmse_pct'])} for Nq, the space-filling design "
          f"{pp(a['sobol']['rmse_pct'])} and {pp(b['sobol']['rmse_pct'])}, and the largest predicted standard deviation of Np over the range fell from "
          f"{f(a['maxsd_sobol'], 3)} to {f(a['maxsd_active'], 3)}. ")
    fk = a["fixed_kernel"]["sobol_kernel"]; fa = a["fixed_kernel"]["all_kernel"]; eq = a["equal_size"]; fq = b["fixed_kernel"]["sobol_kernel"]
    s += ("That comparison mixes three things: the choice of cases, the number of cases and the refitted hyperparameters. "
          "With the corner cases the fit chose almost no noise for both quantities, and, for Np, longer length scales in blade angle and D/T (shorter in C/T), which by itself shrinks the predicted uncertainty. Two controls separate them. "
          f"With the same kernel, held fixed, for both designs, the mean predicted standard deviation of Np did not fall: {f(fk['active']['meansd'], 3)} for the active "
          f"design against {f(fk['sobol']['meansd'], 3)} with the kernel fitted to the space-filling design, and {f(fa['active']['meansd'], 3)} against "
          f"{f(fa['sobol']['meansd'], 3)} with the kernel fitted to all training cases; the errors were {pp(fk['active']['rmse_pct'])} against {pp(fk['sobol']['rmse_pct'])} "
          f"and {pp(fa['active']['rmse_pct'])} against {pp(fa['sobol']['rmse_pct'])} for Np, and {pp(fq['active']['rmse_pct'])} against {pp(fq['sobol']['rmse_pct'])} for Nq. "
          f"With equal numbers of cases, {eq['n']} each and hyperparameters refitted, the errors on the evaluation cases were {pp(eq['active']['rmse_pct'])} for the active design "
          f"and {pp(eq['sobol']['rmse_pct'])} for the first {eq['n']} settled Sobol cases, and on the nine held-out cases alone {pp(eq['active']['held_rmse_pct'])} and "
          f"{pp(eq['sobol']['held_rmse_pct'])}. ")
    s += ("Taken together, the result is inconclusive: once the kernel and the number of cases are held equal, active learning shows no clear gain in either accuracy or "
          "uncertainty, and the drop in predicted uncertainty in the first comparison came from the refitted hyperparameters, not from the design. With a budget of "
          "a few tens of runs a good space-filling design did as well.")
    return s


def _opt_para():
    s = (f"The surrogate's lowest power for the duty (Figure 6) is at a blade angle of <<opt_a>>° and C/T = <<opt_ct>>, where it predicts Np = <<opt_np>> ± <<opt_np_sd>> and "
         f"Nq = <<opt_nq>> ± <<opt_nq_sd>> (±2σ), a speed of <<opt_rpm>> rpm and <<opt_P>> kW, against <<i24_P>> kW that it predicts for the Issue 24 geometry at the same duty, "
         "a saving of <<opt_save>>. ")
    s += ("The optimum sits near the low-angle edge of the range: the surrogate's trend says that a shallower blade pumps more per unit of power, and an optimizer "
          "working on a surrogate pushes towards the edge of the range whenever the trend points that way, which is where the surrogate has fewest cases. ")
    if CK:
        s += (f"A CFD run at the optimum gave Np = <<ck_np>> and Nq = <<ck_nq>>: the surrogate's power number was <<ck_np_err>> off and its pumping number <<ck_nq_err>>, "
              f"both {'inside' if CK['inside_band'] else 'outside'} its ±2σ band. Because the power for a given flow goes as Np/Nq³, those errors compound: the CFD power "
              "for the duty at the optimum is <<ck_P>> kW at <<ck_rpm>> rpm, against <<i24_P_cfd>> kW from the coarse-mesh CFD of the Issue 24 geometry. "
              "<<ck_verdict>> ")
        if V["_opt_band_gt_save"] == "True":
            s += ("The band was honest here, but it was wide. Carried through Np/Nq³, the surrogate's own ±2σ on the power at the optimum was about ±<<opt_P_band>>, "
                  "larger than the <<opt_save>> saving it predicted, so the answer was never one to act on without the check.")
        else:
            s += "The predicted saving was larger than the surrogate's own uncertainty in the power (about ±<<opt_P_band>> at ±2σ), and still did not survive the check."
    return s


def _pod_para():
    te = [t for t in POD["tests"] if t["set"] in ("test", "anchor")]; ex = [t for t in POD["tests"] if t["set"] == "extrap"]
    s = (f"Figure 7 compares predicted and solved fields. The error of a field is measured as its relative error over the whole plane. On the held-out cases the median of that error was <<pod_te>>, against <<pod_te_mean>> for simply taking the average training field "
         f"and <<pod_te_near>> for the field of the nearest training case; leave-one-out on the training set gave a median of <<pod_loo>>. ")
    s += (f"Even a perfect regression on the retained modes could not do better than <<pod_te_proj>>, the error left by projecting the true field onto them. "
          "The reason is the moving impeller. As the diameter and clearance change, the impeller stream moves across the fixed grid, and POD, which builds "
          "every field from the same fixed shapes, can only represent a moving feature by blending several modes, which smears it. ")
    if ex:
        s += (f"On the extrapolation cases the median error rose to <<pod_ex>>, up to <<pod_ex_max>>. ")
    s += ("The field surrogate is good enough to show the kind of circulation a geometry will have, but not to read velocities from.")
    return s


def _concl():
    T, Q = SC["Np"], SC["Nq"]
    a = AL["Np"] if AL else None
    items = [
        f"A three-input surrogate of a stirred-reactor CFD model was built from <<n_ok>> settled coarse-mesh cases, <<cpu_tot>> core-hours in all. On held-out cases its pumping-number error was about a quarter of the published value's (<<nq_gp_held>> RMS for the Gaussian process against <<nq_base_held>>). For the power number the gain was smaller (<<np_best_held>> for the best surrogate against <<np_base_held>>), and in cross-validation two of the three surrogates did no better than the published values.",
        "The Gaussian process, the response surface and a small neural network were similar in accuracy; the network was slightly the most accurate for the power number. The Gaussian process's value is its error estimate, but that estimate was too narrow inside the range (<<np_loo_c2>> of leave-one-out power numbers within ±2σ against the 95% it should be) and must be checked by cross-validation before it is trusted.",
        "Outside the training range the surrogates failed by up to <<ex_worst>>. The Gaussian process's band covered some of those errors only by becoming very wide, and missed the worst one, the pumping number of the largest impeller, outright. A range check on every input is essential.",
        "The CFD itself had holes: <<n_rej_w>> cases did not settle, most of them oscillating with the impeller high in the tank, one drifting slowly, and the flat-blade extrapolation could not be tested at all. The line between settled and rejected is not sharp: some settled cases still varied by <<osc_lo>> to <<osc_hi>>. A surrogate built on CFD inherits those gaps, and they tend to lie where the flow pattern changes.",
        "Active learning looked better on the model's own uncertainty and worse on accuracy, but both differences shrank or reversed once the kernel or the number of cases was held equal: the result is inconclusive, and a quarter of its picks did not settle.",
        "A POD field surrogate showed the kind of circulation a geometry has but smeared the moving impeller stream: over the held-out cases, the median relative error over the plane was <<pod_te>>.",
        "An optimization on the surrogate predicted a <<opt_save>> power saving. One CFD check found <<ck_verdict_short>>. The surrogate's own power uncertainty at the optimum, about ±<<opt_P_band>>, had already said the saving was not established: check every surrogate optimum with CFD.",
        "A surrogate copies its simulation, mesh error included: these power numbers inherit the coarse mesh's bias of about <<ms_pct_e>> against the extrapolated mesh limit. Its error bars describe how well it copies the CFD, not how well the CFD describes the reactor.",
    ]
    return "\n".join("- " + i for i in items)


V["rej_para"] = _rej_para()
V["acc_para"] = _acc_para()
V["cal_para"] = _cal_para()
V["ex_para"] = _ex_para()
V["lc_para"] = _lc_para()
V["al_para"] = _al_para()
V["opt_para"] = _opt_para()
V["pod_para"] = _pod_para()
V["concl_list"] = _concl()
V["np_best_held"] = pp(min(SC["Np"][k]["held"]["rmse_pct"] for k in ("GP", "RS", "NN")))
V["nq_best_held"] = pp(min(SC["Nq"][k]["held"]["rmse_pct"] for k in ("GP", "RS", "NN")))


def fill_all(s, n=4):
    for _ in range(n): s = fill(s)       # paragraphs above contain placeholders themselves
    return s


ABSTRACT = fill_all(ABSTRACT_T)
BODY = fill_all(BODY_T)
CODE = {"appendix": open(os.path.join(MD, "surrogate_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="surrogate_appendix.py", label="Appendix script", note="Np and Nq with the ±2σ band and a range check from the trained Gaussian processes (Python 3 with NumPy; needs gp_models.json from the model download)"),
    dict(file="chmltech-cfd-surrogate-model.zip", label="Dataset and model",
         note="Every CFD case (inputs, power and pumping numbers, convergence monitors, midway-plane velocity field, case set-up), the design, the run and surrogate scripts, the trained Gaussian processes as JSON, results and README"),
]
