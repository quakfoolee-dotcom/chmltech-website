"""Chmltech Online Journal, Vol. 106 (issue number set at integration, ISSUE below): How Fast Can You Add Permanganate?
CFD of Hot Spots in Graphene Oxide Oxidation, from Glassware to Pilot Reactor.

Cases: (1) calibration of the heat inputs against the one published temperature trace of a full recipe (Le et al. 2023,
Figure 3A, digitized), with a lumped model and a CFD stand-in for the quench; (2) a Lakhe-like 1.2 L anchor reactor at
100, 150 and 200 rpm and 50 and 200 cP; (3) scale-up to 10, 100 and 1,000 L at constant tip speed: the fastest KMnO4
feed that keeps every cell below 55 C and the shortest pour of the oxidized mixture into chilled water, both as what-ifs. Flow:
OpenFOAM v1912 (SRFSimpleFoam / SRFPimpleFoam, laminar or k-omega SST); temperature: an explicit finite-volume solver on
the frozen flow (models/gocfd/src/energy.c). Every number comes from content/journal/proc/models/gocfd/results.json
(summarise.py); placeholders <<name>> are filled by V below. No batch log data were used. Figure 5 is interactive
(content/journal/live/gox.html, assets/js/gox.js); fig5-explorer.svg is its print and no-script version."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "gocfd")
RES = json.load(open(os.path.join(MOD, "results.json")))

ISSUE = 66
PUBLISHED = "2026-12-24"        # provisional
SLUG = "how-fast-can-you-add-permanganate-cfd-of-hot-spots-in-graphene-oxide-oxidation-from-glassware-to-pilot-reactor"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig5-explorer": "gox"}

NUMW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
def nw(n): return NUMW.get(n, str(n))
def f(x, d=1): return f"{x:,.{d}f}".replace("-", "−")
def g2(x):
    """two significant figures"""
    if x == 0: return "0"
    e = int(math.floor(math.log10(abs(x)))); d = max(0, 1 - e); return f"{round(x, d):,.{d}f}".replace("-", "−")
def pc(x, d=0): return f"{x * 100:.{d}f}%"
def mins(m):
    if m is None: return "any"
    if m < 1: return f"{m * 60:.0f} s"
    if m < 10: return f"{m:.1f} min"
    if m < 120: return f"{m:.0f} min"
    return f"{m / 60:.1f} h"


V = {}
P_ = RES["props"]; VS = RES["vessels"]; CAL = RES["calibration"]; LAB = RES["lab"]; FL = RES["flows"]
VAL = RES["validation"]; SC = RES["scale"]; QU = RES["quench"]; QS = RES["quench_safe"]; CHK = RES["check"]
MS = RES["mesh_study"]; SEN = RES.get("sensitivity", {}); HOLD = RES["hold_bracket"]

# ---- inputs ----
V.update(dh_g=f(P_["dH_sol_graphite"] / 1e3, 0), dh_a=f(P_["dH_sol_acid"] / 1e3, 0), dh_lee=f(P_["dH_sol_lee"] / 1e3, 0),
         dh_r=f(P_["dH_rxn"] / 1e3, 0), dh_feed=f(P_["dH_feed"] / 1e3, 0), cp=f(P_["cp_acid96"] / 1e3, 2), k=f(P_["k_acid"], 2),
         rho=f(P_["rho_acid"], 0), load=f(P_["kmno4_per_L"], 1), tad_pk=f(P_["T_ad_peak"], 0), yad_pk=f(P_["y_ad_peak"], 2),
         tad_le=f(P_["T_ad_le_final"], 0), tad_sc=f(P_["T_ad_scale_final"], 0), yfin=f(P_["y_final"], 3))
# ---- vessels ----
for v in ("lab", "v05", "v10", "v100", "v1000"):
    s0 = VS[v]["speeds"][-1]
    V.update({f"{v}_T": f(VS[v]["T"] * 1000, 0) if v in ("lab", "v05") else f(VS[v]["T"], 2), f"{v}_rpm": f(s0["rpm"], 0),
              f"{v}_re50": f"{s0['Re_50cP']:,.0f}", f"{v}_re200": f"{s0['Re_200cP']:,.0f}", f"{v}_re2": f"{s0['Re_2.5cP']:,.0f}",
              f"{v}_re1e4": f(s0["Re_10000cP"], 1) if s0["Re_10000cP"] < 100 else f"{s0['Re_10000cP']:,.0f}",
              f"{v}_u50": f(s0["U_50cP"], 0), f"{v}_u200": f(s0["U_200cP"], 0), f"{v}_u2": f(s0["U_2.5cP"], 0),
              f"{v}_kg": f(VS[v]["charge_mol"] * P_["M_kmno4"] / 1000, 2)})
for i, rpm in enumerate((100, 150, 200)):
    s0 = VS["lab"]["speeds"][i]
    V.update({f"lab{rpm}_re50": f"{s0['Re_50cP']:,.0f}", f"lab{rpm}_re200": f"{s0['Re_200cP']:,.0f}",
              f"lab{rpm}_u50": f(s0["U_50cP"], 0), f"lab{rpm}_u200": f(s0["U_200cP"], 0)})
V["tip"] = f(VS["v10"]["speeds"][0]["tip"], 2)
# ---- verification ----
V.update(val_cons=g2(VAL["conservation"]["rel_err"] * 100) + "%", val_cool=f(VAL["cooling"]["max_abs_dev_K"] * 1000, 1),
         val_rot=pc(VAL["rotation"]["peak_retained"], 1), val_q=f(VAL["quench_thermo"]["T_mean_end"], 2),
         val_qad=f(VAL["quench_thermo"]["T_adiabatic_props"], 2), val_qmax=f(VAL["quench_thermo"]["T_max_ever"], 0),
         val_div=f"{VAL['flux_divergence_rel']:.0e}".replace("e-0", " × 10⁻"))
# ---- calibration ----
vd = CAL["verdict"]; bc = CAL["back_calculation"]; me = CAL["measured"]; ce = CAL["central"]
for s_ in "ABC":
    V.update({f"c{s_}_m": f(vd[s_]["measured_rise"]), f"c{s_}_p": f(vd[s_]["central_rise"]), f"c{s_}_b": f(vd[s_]["band"]),
              f"c{s_}_lo": f(vd[s_]["envelope_rise"][0]), f"c{s_}_hi": f(vd[s_]["envelope_rise"][1]),
              f"c{s_}_ok": "within the band" if vd[s_]["within"] else "outside the band"})
V.update(cB_x05=f(bc["B_heat_multiple_of_Lakhe_129kJ_at_UA_0.5"]), cB_x1=f(bc["B_heat_multiple_of_Lakhe_129kJ_at_UA_1.0"]),
         cB_x2=f(bc["B_heat_multiple_of_Lakhe_129kJ_at_UA_2.0"]), cC_frac=pc(bc["C_dilution_heat_fraction_matching_rise"]),
         cC_93=f(bc["C_rise_if_acid_0.93_and_water_25C"]), cC_95=f(bc["C_rise_if_acid_0.95_and_water_25C"]),
         cC_pk=f(ce["C_peak"]), cC_mpk=f(me["C_peak"]), cC_over=pc(ce["C_rise"] / me["C_rise"] - 1),
         cB_tpk=f(ce["B_tpeak"], 0), cB_mtpk=f(me["B_tpeak"], 0), cC_360=f(ce["C_at_360"]), cC_m360=f(me["C_at_360"]),
         cA_tpk=f(me["A_tpeak"], 0))
q05 = next((r for r in QU if r["vessel"] == "v05"), None)
if q05:
    V.update(q05_mean=f(q05["T_mean_peak"]), q05_max=f(q05["T_max_peak"]), q05_lump=f(q05["lumped_T_peak"]),
             q05_hot=pc(q05["hot_vol_frac_peak"], 1), q05_ad=f(q05["T_adiabatic_end"]))
# ---- flows ----
def flow(v, rpm, mu, model, lev="medium"):
    return next((x for x in FL.values() if x["vessel"] == v and abs(x["rpm"] - rpm) < 1 and abs(x["mu"] - mu) < 1e-9 and x["model"] == model and x["level"] == lev), None)
lab_unsteady = [x for x in FL.values() if x["vessel"] == "lab" and not x["steady"]]
V.update(n_flows=str(len(FL)), n_unsteady=str(sum(1 for x in FL.values() if not x["steady"])),
         rms_lo=pc(min(x["rms_fluct"] for x in FL.values() if x["rms_fluct"]), 0),
         rms_hi=pc(max(x["rms_fluct"] for x in FL.values() if x["rms_fluct"]), 0),
         cells_lab=f"{flow('lab', 200, 0.2, 'laminar')['cells']:,}", cells_sc=f"{flow('v10', VS['v10']['speeds'][0]['rpm'], 0.2, 'laminar')['cells']:,}",
         cells_c=f"{flow('lab', 200, 0.2, 'laminar', 'coarse')['cells']:,}", cells_f=f"{flow('lab', 200, 0.2, 'laminar', 'fine')['cells']:,}")
# ---- lab ----
def labrun(rpm, mu, tau, lev="medium"):
    return next((r for r in LAB["runs"] if r["rpm"] == rpm and abs(r["mu"] - mu) < 1e-9 and r["tau"] == tau and r.get("level", "medium") == lev), None)
fc = LAB["full_charge"]
V.update(lab_step=f(LAB["mean_rise_per_g"], 2), lab_ad=f(fc["rise_feed_heat"]), lab_ad2=f(fc["rise_sol_plus_rxn"]), lab_adlo=f(fc["rise_low"]),
         lab_lakhe=f(fc["lakhe"], 0), lab_mcp=f(fc["m_cp"], 0))
for rpm in (100, 150, 200):
    for mu in (0.05, 0.2):
        for tau in (10.0, 60.0, 300.0):
            r = labrun(rpm, mu, tau)
            if r: V[f"x{rpm}_{int(mu*1000)}_{int(tau)}"] = f(r["excess_peak"], 2)
r1e4 = labrun(200, 10.0, 10.0); r1e4b = labrun(200, 10.0, 60.0)
if r1e4: V.update(x1e4_10=f(r1e4["excess_peak"], 2), x1e4_60=f(r1e4b["excess_peak"], 2) if r1e4b else "–")
ex_lab_max = max(r["excess_peak"] for r in LAB["runs"] if r.get("level", "medium") == "medium" and r["mu"] < 1)
V.update(lab_exmax=f(ex_lab_max, 2), lab_exmax_pc=pc(ex_lab_max / LAB["mean_rise_per_g"]),
         slow_ratio=f(labrun(100, 0.2, 10.0)["excess_peak"] / labrun(200, 0.2, 10.0)["excess_peak"], 1))
for k_ in ("lab_tau10", "lab_tau60"):
    m_ = MS.get(k_)
    if m_:
        e_ = m_["excess"]; t_ = k_[7:]
        V.update({f"ms{t_}_c": f(e_["f"][2], 3), f"ms{t_}_m": f(e_["f"][1], 3), f"ms{t_}_f": f(e_["f"][0], 3),
                  f"ms{t_}_fm": pc(e_["change_fine_medium"]), f"ms{t_}_mc": pc(e_["change_medium_coarse"]),
                  f"ms{t_}_p": "not defined" if e_["p"] is None else f(e_["p"], 1),
                  f"ms{t_}_tmf": f(m_["Tmax"]["f"][0], 2), f"ms{t_}_tmm": f(m_["Tmax"]["f"][1], 2)})
# hold bracket
for h in HOLD:
    V[f"hold_{int(h['loading'])}_{str(h['multiple']).replace('.', '_')}"] = f(h["T_from_35"], 0)
    V[f"holddT_{int(h['loading'])}_{str(h['multiple']).replace('.', '_')}"] = f(h["dT"], 0)
# ---- scale ----
def sc(v, mu, tau, model=None, lev="medium"):
    return next((r for r in SC if r["vessel"] == v and abs(r["mu"] - mu) < 1e-9 and r["tau"] == tau and (model is None or r["model"] == model) and r.get("level", "medium") == lev), None)
for v in ("v10", "v100", "v1000"):
    for mu in (0.05, 0.2):
        for tau in (10.0, 60.0):
            r = sc(v, mu, tau)
            if not r: continue
            key = f"{v}_{int(mu*1000)}_{int(tau)}"
            V[f"ex_{key}"] = g2(r["excess_per_gpm"])
            V[f"exref_{key}"] = f(r["excess_end"], 2)
            for sk, sv in r["safe_loadings"].items():
                if sv["T0"] in (10.0, 30.0) and sk.endswith("central"):
                    V[f"tb_{key}_{sk[:-8]}"] = mins(sv["t_feed_balance_min"]) if not sv["balance_bound"] else "any"
                    V[f"th_{key}_{sk[:-8]}"] = mins(sv["t_feed_hotspot_min"])
                    V[f"gpm_{key}_{sk[:-8]}"] = f(sv["gpm_hotspot"], 0)
                    V[f"ad_{key}_{sk[:-8]}"] = f(sv["adiabatic_rise"], 0)

# The template below is filled by fill(); text blocks that depend on which runs exist are built in the functions after it.


def fill(s):
    def rep(mm):
        kk = mm.group(1)
        if kk not in V: raise KeyError(f"no value for <<{kk}>>")
        return V[kk]
    for _ in range(4):
        s = re.sub(r"<<(\w+)>>", rep, s)
        if "<<" not in s: break
    return s


META = dict(
    volume=106, issue=ISSUE,
    title="How Fast Can You Add Permanganate? CFD of Hot Spots in Graphene Oxide Oxidation, from Glassware to Pilot Reactor",
    short_title="Permanganate Feed and Hot Spots in Graphene Oxide Oxidation",
    meta=None,
    keywords=["graphene oxide", "Hummers method", "potassium permanganate", "computational fluid dynamics",
              "anchor impeller", "scale-up", "thermal runaway hazard"],
)

REFS = {
    'hummers': ('Hummers, W. S., &amp; Offeman, R. E. (1958). Preparation of graphitic oxide. <em>Journal of the American Chemical Society, 80</em>(6), 1339.',
        'https://doi.org/10.1021/ja01539a017'),
    'dreyer': ('Dreyer, D. R., Park, S., Bielawski, C. W., &amp; Ruoff, R. S. (2010). The chemistry of graphene oxide. <em>Chemical Society Reviews, 39</em>(1), 228–240.',
        'https://doi.org/10.1039/B917103G'),
    'lakhe': ('Lakhe, P., Kulhanek, D. L., Zhao, X., Papadaki, M. I., Majumder, M., &amp; Green, M. J. (2020). Graphene oxide synthesis: Reaction calorimetry and safety. <em>Industrial &amp; Engineering Chemistry Research, 59</em>(19), 9004–9014.',
        'https://doi.org/10.1021/acs.iecr.0c00644'),
    'le': ('Le, H. N., Thai, D., Nguyen, T. T., Dao, T. B. T., Nguyen, T. D., Tieu, D. T., &amp; Ha Thuc, C. N. (2023). Improving safety and efficiency in graphene oxide production technology. <em>Journal of Materials Research and Technology, 24</em>, 4440–4453.',
        'https://doi.org/10.1016/j.jmrt.2023.04.050'),
    'park17': ('Park, W. K., Yoon, Y., Kim, S., Choi, S. Y., Yoo, S., Do, Y., Jung, S., Yoon, D. H., Park, H., &amp; Yang, W. S. (2017). Toward green synthesis of graphene oxide using recycled sulfuric acid via Couette–Taylor flow. <em>ACS Omega, 2</em>(1), 186–192.',
        'https://doi.org/10.1021/acsomega.6b00352'),
    'craig': ('Craig, D. N., &amp; Vinal, G. W. (1940). Thermodynamic properties of sulfuric acid solutions and their relation to the electromotive force and heat of reaction of the lead storage battery. <em>Journal of Research of the National Bureau of Standards, 24</em>, 475–490.',
        'https://nvlpubs.nist.gov/nistpubs/jres/24/jresv24n4p475_A1b.pdf'),
    'vinal': ('Vinal, G. W., &amp; Craig, D. N. (1933). The viscosity of sulphuric acid solutions used for battery electrolytes. <em>Bureau of Standards Journal of Research, 10</em>, 781–793.',
        'https://nvlpubs.nist.gov/nistpubs/jres/10/jresv10n6p781_A2b.pdf'),
    'ocana': ('Ocaña, L., Campillo-Robles, J. M., &amp; Bou-Ali, M. M. (2018). Review and analysis of thermophysical properties of a sulfuric acid–water electrolyte. <em>Journal of Chemical &amp; Engineering Data, 63</em>, 3572–3583.',
        'https://doi.org/10.1021/acs.jced.8b00466'),
    'perry': ('Green, D. W., &amp; Southard, M. Z. (Eds.). (2019). <em>Perry\'s chemical engineers\' handbook</em> (9th ed.). McGraw-Hill.', ''),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'vanleer': ('van Leer, B. (1974). Towards the ultimate conservative difference scheme. II. Monotonicity and conservation combined in a second-order scheme. <em>Journal of Computational Physics, 14</em>(4), 361–370.',
        'https://doi.org/10.1016/0021-9991(74)90019-9'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'stoessel': ('Stoessel, F. (2008). <em>Thermal safety of chemical processes: Risk assessment and process design</em>. Wiley-VCH.',
        'https://doi.org/10.1002/9783527621606'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.', 'https://www.openfoam.com/news/main-news/openfoam-v1912'),
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for'),
    'cfdmesh': ('Lee, Q. F. (2026). The CFD mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers'),
    'cfdturb': ('Lee, Q. F. (2026). Turbulence models in plain language. <em>Chmltech Insights</em> (CFD series, Part 4).',
        'https://www.chmltech.com/post/turbulence-models-in-plain-language'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations'),
    'agitator': ('Lee, Q. F. (2026). Sizing an agitator: Impeller types, flow patterns and power. <em>Chmltech Insights</em> (Equipment sizing series).',
        'https://www.chmltech.com/post/sizing-an-agitator-impeller-types-flow-patterns-and-power'),
    'jpost': ('Lee, Q. F. (2026). Sizing a reactor jacket: Jacket types, heat transfer area and cooling capacity. <em>Chmltech Insights</em> (Equipment sizing series, Part 6).',
        'https://www.chmltech.com/post/sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
    'i26': ('Lee, Q. F. (2026). Heat transfer in plain, dimple and half-pipe jackets: CFD against the correlations. <em>Chmltech Online Journal, 106</em>(26).',
        'https://www.chmltech.com/post/heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations'),
    'i31': ('Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).',
        'https://www.chmltech.com/post/how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases'),
}

BODY_T = None   # assembled below from BODY_PARTS

BODY_T = r"""
## Introduction

**This paper is not a safety basis.** Its scale-up numbers are what-ifs on published heats that failed part of a calibration. Before any scale-up, measure the heats of the actual recipe by reaction calorimetry (RC1, ARC or ARSST tests), assess the accumulation of unreacted oxidant and the maximum temperature of the synthesis reaction [@stoessel], and hold a formal hazard review.

Most graphene oxide is made by a variant of the Hummers method: graphite is stirred in concentrated sulfuric acid, potassium permanganate is added, and the oxidized mixture is later poured into water [@hummers, @dreyer]. Permanganate in concentrated acid forms Mn(VII) species, among them Mn₂O₇, which is known to detonate when heated above about 55 °C or brought into contact with organic compounds [@dreyer]. Lakhe et al. found no violent decomposition up to 95 °C in adiabatic tests at 75 and 150 mg/mL, the dilution of a normal recipe; solid or concentrated Mn₂O₇ and organics remain hazards [@lakhe]. This paper uses 55 °C as the conventional design limit, not a measured threshold. Recipes say to add the permanganate slowly and keep the mixture cold, but not how slowly, or what changes when the batch is a thousand times larger.

The evidence on this step comes from calorimetry, not flow modelling. Lakhe et al. measured the heats in a 1.2 L reaction calorimeter with an anchor impeller and warned that slow stirring may allow hot spots [@lakhe]. Le et al. published the one temperature–time trace of a full recipe we could find, in small glassware [@le]. A literature check found calorimetry, safety tests and new reactor types, but **we found no published CFD of this step**, of the feed or of the water quench.

This paper asks three questions. Can the published heats reproduce Le's trace? In a Lakhe-like 1.2 L reactor, how much hotter than the mean is the hottest spot after an addition? And at 10, 100 and 1,000 L, how fast can the permanganate be fed and the mixture poured into water before some cell passes the limit, a question a batch balance cannot answer [@cfd1]? The flow is solved with OpenFOAM v1912 [@openfoam], as in this journal's papers on a stirred reactor [@i24], jackets [@i26] and meshes [@i31]; the temperature on the frozen flow with a solver written for this paper. No plant or batch-log data were used.

## The Step and What Is Known

Table 1 lists the inputs. Permanganate releases <<dh_g>> kJ/mol as it dissolves with graphite present (<<dh_a>> kJ/mol in acid alone; an older value is <<dh_lee>> kJ/mol) [@lakhe]. The oxidation itself releases 129 kJ/mol at 33 °C (Lakhe's Table 5; about <<dh_r>> kJ/mol averaged over their runs), over hours during the hold; the calibration and the hold bracket use 129. During the feed the model releases the heat of solution plus the small reaction heat measured at 10 °C, <<dh_feed>> kJ/mol in all. The slurry viscosity rises from about 50 cP to 85–200 cP after an hour and about 10,000 cP after a day [@park17], at an unstated shear rate, so the slurry is a Newtonian liquid of 50 or 200 cP, with 10,000 cP as a late-stage test. Density and heat capacity are those of 96% acid, <<rho>> kg/m³ and <<cp>> kJ/kg·K [@craig].

The heat of dilution comes from Craig and Vinal's relative apparent molal heat contents (Φh − Φh°) [@craig]. Mixing 96% acid with water near 30 °C can reach <<tad_pk>> °C with no heat lost, at an acid mass fraction of <<yad_pk>> (Figure 8a); at the final proportion of Le's recipe (fraction <<yfin>>), mixing at 25 °C ends at <<tad_le>> °C. The quench mixture is too dilute for Mn₂O₇, so the 55 °C limit does not apply there, but local boiling and spattering do.

TABLE Inputs of the model, their sources and how they were varied.
| Input | Value used | Source | Varied |
| Heat of solution of KMnO₄ during the feed | <<dh_feed>> kJ/mol (solution with graphite plus the reaction heat at 10 °C) | Lakhe et al. [@lakhe] | <<dh_a>> kJ/mol (acid only) |
| Heat of oxidation (hold) | 129 kJ/mol (Table 5, 33 °C; <<dh_r>> kJ/mol average) | Lakhe et al. [@lakhe] | 1 to <<cB_x2>> times, from the calibration |
| Dissolution | first order, time constant τ | assumed (not reported) | τ = 10, 60 and 300 s |
| Recipe | <<load>> g KMnO₄ per litre of slurry (9 g in 255 mL) | Lakhe et al. [@lakhe] | 3 times (near the original Hummers ratio [@hummers]) |
| Viscosity | 50 and 200 cP, Newtonian | Park et al. [@park17] | 10,000 cP; after the quench a single assumed 2.5 cP (dilute acid is about 2.4 cP at 25 °C, more when cold, less when hot [@vinal]) |
| Density, heat capacity | <<rho>> kg/m³, <<cp>> kJ/kg·K (96% H₂SO₄) | Craig and Vinal [@craig] | — |
| Thermal conductivity | <<k>> W/m·K | assumed | ±30% |
| Heat of dilution, heat capacity of mixtures | relative apparent molal heat contents, 0–100% acid | Craig and Vinal [@craig]; density of dilute acid from Ocaña et al. [@ocana] | acid strength 93–96% |
| Temperature limit, feed | 55 °C in every cell: a conventional design limit | Dreyer et al. [@dreyer]; Lakhe et al. found no violent decomposition of dilute Mn₂O₇ up to 95 °C [@lakhe] | — |
| Limits, quench | mean ≤ 90 °C; hottest cell below 100 °C | this paper (Le's operating peak; 100 °C as a marker, see Section 4.6) | — |

## Method

### 3.1 Reactors

All vessels are unbaffled, flat-bottomed cylinders with a two-arm anchor of diameter 0.9T, arms 0.08T wide from 0.37T to 0.45T, joined by a bottom bar 0.05T above the floor (Figure 1). The lab reactor follows Lakhe's 1.2 L calorimeter: T = <<lab_T>> mm, filled with 255 mL, run at 100, 150 and 200 rpm. A 0.5 L vessel at H/T = 1 stands in for Le's glassware in the quench. The scale-up vessels have working volumes of 10, 100 and 1,000 L at H/T = 1 (the shaft takes about 1%) and keep the anchor tip speed of the lab reactor at 200 rpm, <<tip>> m/s, which gives <<v10_rpm>>, <<v100_rpm>> and <<v1000_rpm>> rpm (Table 2). The anchor is the usual choice for viscous slurries and close-clearance heat transfer [@agitator]. The jacket covers the side wall and the bottom. Its inside coefficient comes from the anchor correlation of Uhl and Voznick as given in Perry's handbook [@perry], in series with an assumed wall and jacket-side resistance: 4.5 mm of borosilicate glass and an oil jacket in the lab, and 1.5 mm of glass lining, 10 mm of steel and a water jacket at scale [@jpost].

TABLE The reactors. Re = ρND²/μ; U is the overall coefficient used for the jacket.
| Reactor | T | Speed (rpm) | Re at 50 / 200 cP | U at 50 / 200 cP (W/m²·K) | KMnO₄ charge |
| Lab, 255 mL | <<lab_T>> mm | 100 / 150 / 200 | <<lab100_re50>>–<<lab200_re50>> / <<lab100_re200>>–<<lab200_re200>> | <<lab100_u50>>–<<lab200_u50>> / <<lab100_u200>>–<<lab200_u200>> | 9 g |
| 10 L | <<v10_T>> m | <<v10_rpm>> | <<v10_re50>> / <<v10_re200>> | <<v10_u50>> / <<v10_u200>> | <<v10_kg>> kg |
| 100 L | <<v100_T>> m | <<v100_rpm>> | <<v100_re50>> / <<v100_re200>> | <<v100_u50>> / <<v100_u200>> | <<v100_kg>> kg |
| 1,000 L | <<v1000_T>> m | <<v1000_rpm>> | <<v1000_re50>> / <<v1000_re200>> | <<v1000_u50>> / <<v1000_u200>> | <<v1000_kg>> kg |

FIG fig1-vessels || The reactors modelled. (a) Section through the anchor vessel with the jacket, the free surface and the feed zone near the surface at r = 0.30T. (b) Top view: the flow is solved in the frame turning with the anchor, in which the feed point turns the other way. (c) The lab reactor and the 10, 100 and 1,000 L vessels to scale, with the anchor speed that keeps the tip speed at <<tip>> m/s. || A section of a flat-bottomed vessel with a two-arm anchor and a shaft, a jacket on the wall and bottom, a dashed free surface and an orange feed zone just under the surface between the shaft and the arms. A circular top view with the anchor bar, an orange feed zone and an arrow for the rotation. Four rectangles drawn to scale, from a small flat lab vessel to a 1,000 L vessel more than a metre across, with their speeds of 200, <<v10_rpm>>, <<v100_rpm>> and <<v1000_rpm>> rpm. ||

### 3.2 Flow

The anchor turns in an unbaffled round vessel, so in the frame turning with it the geometry does not move and the flow can be solved without a sliding mesh. OpenFOAM's single-rotating-frame solvers were used: SRFSimpleFoam for a steady solution and, where that did not settle, SRFPimpleFoam run in time and averaged over several revolutions. The vessel wall and bottom move backwards in this frame; the anchor and shaft are still; the free surface is a flat, frictionless lid. The mesh is a structured polar mesh with the anchor faces cut out as walls: <<cells_lab>> cells in the lab reactor and <<cells_sc>> in each scale-up vessel, with a coarse and a fine level for the mesh study. Flows below a Reynolds number of about 1,000 were solved as laminar, including the 10 L vessel at 200 cP (Re <<v10_re200>>); the other scale-up flows (Re <<v100_re200>> to <<v1000_re50>>) with the k–ω SST model [@menter, @cfdturb], and the 10 L vessel at 50 cP both ways. In <<n_unsteady>> of the <<n_flows>> flows the steady solver did not converge, and the flow was run in time and averaged: over 8 revolutions after 8 in the lab vessels and the 10 L vessel at 200 cP, and over 4 after 4 in the other scale-up vessels. In most of these the velocity fluctuated by up to <<rms_hi>> of the tip speed (in one lab case the transient run settled to a steady flow).

### 3.3 Temperature on the frozen flow

The temperature was solved on the frozen, time-averaged flow. That leaves out the mixing done by the fluctuations, which at 6–9% of the tip speed are comparable with the secondary loop that carries warm liquid down; in the laminar cases no eddy diffusivity stands in for them, so the hot spot there is probably overstated, by an unknown amount. It was solved with a finite-volume solver written for this paper, on the same cells, with the face fluxes taken from OpenFOAM. During the feed, permanganate enters a small zone near the surface at a steady molar rate F and dissolves at a rate s/τ, where s is the undissolved amount; dissolving releases ΔH per mole. Temperature is carried by the flow, spread by molecular and turbulent conduction, and lost to the jacket, Eq. (1):

TEX \begin{aligned} \frac{\partial s}{\partial t} + \nabla\cdot(\mathbf{u}s) &= \dot{s}_{\mathrm{feed}} - \frac{s}{\tau} \\ \rho c_p\Big(\frac{\partial T}{\partial t} + \nabla\cdot(\mathbf{u}T)\Big) &= \nabla\cdot\big[(k + \rho c_p\,\nu_t/\mathrm{Pr}_t)\nabla T\big] + \frac{s}{\tau}\,\Delta H \end{aligned}

with a loss U(T − T_j) on the wall and bottom cells. Convection uses the van Leer limiter [@vanleer], so no new maxima are invented by the scheme. In the quench, the acid mixture poured in carries its own enthalpy, and the temperature of each cell follows from its local acid fraction and enthalpy through the Craig and Vinal tables, so that the heat of dilution is released where the acid meets the water. The checks of the solver are in Section 3.6.

### 3.4 The hot spot as a correction to a batch balance

A full feed lasts too long for the explicit solver at scale, so the hottest cell was split, Eq. (2), into the mean temperature from a well-mixed batch balance, which is cheap and exact for the mean, and a hot-spot excess c·F that the CFD supplies:

TEX T_{\max}(t) \approx \bar{T}(t) + c\,F, \qquad m c_p \frac{d\bar{T}}{dt} = \frac{s}{\tau}\Delta H - UA(\bar{T} - T_j), \qquad \frac{ds}{dt} = F - \frac{s}{\tau}

The excess grows in proportion to F because Eq. (1) is linear in the source; c was found from a CFD run at a reference rate until the excess settled. The split was tested by running whole feeds in CFD (Section 4.5). The what-if feed rate is the largest F for which T_max stays below 55 °C in the model.

### 3.5 Calibration against Le et al.

Le's Figure 3A was digitized: <<n_trace>> points, read to about ±1 °C and ±1 min (the figure is not reproduced here). Their recipe has three steps: 10 g of KMnO₄ dissolved in 100 mL of 96% acid over 30 min, a graphite slurry poured in and stirred for four hours, and the mixture poured into 360 mL of water [@le]. A lumped model of the three steps was run with the inputs of Table 1 and estimated heat losses: for a stirred flask in a water bath at 29 °C during both of the first two steps (Le et al. mention "ambient water at room temperature ~29 °C" only for the second), and for a beaker in still air during the quench. The pass band was written down with the model's central inputs (Table 1, a 30 min feed, UA 1.0 W/K in steps A and B and 0.5 W/K in the quench) before the comparisons were run; the working files record this, but their timestamps cannot prove the order, so it is reported as a rule set beforehand, not as an audited pre-registration. The band: each predicted temperature rise must fall within 25% of the measured rise (or 2 K, whichever is larger), with central inputs and no fitting. If a step failed, the scale-up results would be reported only as what-ifs, with the heats bracketed.

### 3.6 Checks of the temperature solver

The mapped face fluxes summed to zero in every cell to a relative <<val_div>>. Heat fed into a closed, insulated vessel raised the mean as expected to within <<val_cons>>; wall cooling matched the exact decay to within <<val_cool>> mK; a blob carried once round by rigid rotation kept <<val_rot>> of its peak; and acid poured into water ended at <<val_q>> °C against <<val_qad>> °C from the tables (the hottest cell reached <<val_qmax>> °C on the way). These checks say the solver does what Eq. (1) says [@cfdtrust], not that Eq. (1) has the right heats.

## Results

### 4.1 Calibration in glassware: one step passes, two fail

Figure 2 and Table 3 compare the lumped model with Le's trace. Dissolving the permanganate passed only with the assumed bath: <<cA_p>> K predicted against <<cA_m>> K measured, of which about half is the flask warming from its measured 26.1 °C to the assumed 29 °C (the heat of solution alone gives <<cA_bath26>> K). With no bath the model gives <<cA_nobath>> K and fails, and Le et al. describe the dissolution as giving no significant heat; step A shows only that the dissolution heat is not inconsistent with the trace. The Mn(VII)–graphite step failed: <<cB_p>> K against <<cB_m>> K, and no inputs within their ranges reached the measured rise (envelope <<cB_lo>> to <<cB_hi>> K). Matching it needs <<cB_x05>> to <<cB_x2>> times Lakhe's 129 kJ/mol, for UA of 0.5 to 2 W/K; the measured cooling after the peak (41.1 to 32.0 °C in 15 min) implies about 0.95 W/K, so a factor of about <<cB_x1>>. Perhaps adding graphite to a preformed Mn(VII) solution releases more heat than the reverse. The quench failed the other way: <<cC_p>> K against <<cC_m>> K (<<cC_over>> high); <<cC_frac>> of the tabulated dilution heat would match, and 93% acid at 25 °C would give <<cC_93>> K. The beaker also cooled faster than modelled (<<cC_m360>> against <<cC_360>> °C at 360 min), perhaps by evaporation.

TABLE Calibration against Le et al. (2023): temperature rise of each step, measured (read from their Figure 3A) and predicted with central inputs. The band was set before the comparison.
| Step | Measured rise (K) | Predicted (K) | Pass band (K) | Range over all inputs (K) | Result |
| Dissolving 10 g KMnO₄ in acid | <<cA_m>> | <<cA_p>> | ±<<cA_b>> | <<cA_lo>>–<<cA_hi>> | <<cA_ok>> |
| Mn(VII) solution with graphite | <<cB_m>> | <<cB_p>> | ±<<cB_b>> | <<cB_lo>>–<<cB_hi>> | <<cB_ok>> |
| Pouring into 360 mL of water | <<cC_m>> | <<cC_p>> | ±<<cC_b>> | <<cC_lo>>–<<cC_hi>> | <<cC_ok>> |

FIG fig2-calibration || The lumped model against the temperature trace of Le et al. (2023), digitized from their Figure 3A. (a) Dissolution and the Mn(VII)–graphite step: the model with central inputs, and with the reaction heat raised to what the measured rise implies. (b) The quench at 300 min, with the CFD stand-in of the pour where it was run. || Two charts of temperature against time. In (a) the measured points rise about 5 degrees during dissolution, which the model follows, then rise to about 45 degrees after the graphite is added; the central model barely moves there and only the curve with six times the reaction heat reaches the points. In (b) the measured points jump from about 31 to 93 degrees and decay to 38 degrees over two hours; the model jumps to about 108 degrees and decays more slowly. ||

<<cal_cfd_para>> By the rule set beforehand, the scale-up results below are therefore what-ifs. The dissolution heat, which sets the hot spot during the feed, is only weakly supported (it passes with an assumed bath); the heat of the hold step is uncertain by a factor of about four to eleven; and the quench heat is overstated by about a quarter, which makes the quench results conservative.

### 4.2 The lab reactor

Figure 3 shows the solved flow. The anchor drives the liquid round at up to about 70% of the tip speed, with a weak secondary loop at a few per cent to a fifth of it: down the wall, in along the bottom and up between shaft and arms. A surface feed is swept round quickly but mixed into the depth slowly. At 50 cP the steady solver did not converge at 100 and 200 rpm (Re <<lab100_re50>> and <<lab200_re50>>); run in time, the flow at 200 rpm stayed unsteady and was averaged, while at 100 rpm it settled to a steady state.

FIG fig3-flow || Solved flow, averaged round the vessel: mean speed as a fraction of the tip speed, with arrows for the flow in the r–z plane. (a, b) The lab reactor at 200 rpm with a 50 cP and a 200 cP slurry; (c, d) the 100 L vessel at 50 cP and the 1,000 L vessel at 200 cP. Dashed: the anchor. || Four half-sections of the vessel with the axis on the left. The speed is highest in a band at the anchor arms near the wall and low near the shaft. Arrows show a weak loop, down along the wall, inward along the bottom and up between the shaft and the arms. ||

Figure 4 shows the hot spot after one 1 g addition over 5 s, which raises the mean by <<lab_step>> K. The hottest cell was never more than <<lab_exmax>> K above the mean (<<lab_exmax_pc>> of the step). The excess was largest with fast dissolution (τ = 10 s), the thicker slurry and slow stirring: <<x100_200_10>> K at 100 rpm and 200 cP against <<x200_200_10>> K at 200 rpm, <<slow_ratio>> times larger; with τ = 60 s, <<x100_200_60>> and <<x200_200_60>> K. A 10,000 cP paste at 200 rpm gave <<x1e4_10>> K. At this scale the batch behaves as well mixed, and slow stirring matters more through the jacket coefficient (<<lab100_u200>> against <<lab200_u200>> W/m²·K at 200 cP) than through the hot spot.

FIG fig4-lab || The lab reactor after one 1 g addition of KMnO₄ over 5 s. (a) Peak excess of the hottest cell over the mean, against anchor speed, for three dissolution time constants and two viscosities (medium mesh). (b) Mean and hottest-cell temperature at 200 cP and τ = 10 s. || Two charts. In (a) all excesses are below a kelvin; they fall with speed and with slower dissolution, and are highest for 200 cP and τ 10 s. In (b) the hottest cell rises ahead of the mean, peaks about a degree above the start while the addition dissolves, and then rejoins the mean, which climbs to about 11 degrees and then falls slowly. ||

<<lakhe_para>>

### 4.3 How far the mesh and the model can be trusted

The hottest cell is a local maximum near a small source, the hardest quantity for a mesh to converge. On the lab reactor at 200 rpm and 200 cP, the peak excess with τ = 10 s was <<ms10_c>>, <<ms10_m>> and <<ms10_f>> K on the coarse (<<cells_c>> cells), medium and fine (<<cells_f>> cells) meshes: each refinement raised it, by <<ms10_mc>> and then <<ms10_fm>>, so no observed order or grid convergence index could be defined [@celik, @i31, @cfdmesh]. With τ = 60 s the values were <<ms60_c>>, <<ms60_m>> and <<ms60_f>> K. The hottest temperatures themselves agree to hundredths of a kelvin (<<ms10_tmm>> and <<ms10_tmf>> °C), because the excess is small beside the mean, but the excess on the medium mesh, which is used throughout, is low by an unknown factor: since each refinement changed it more than the last, a factor of two is a lower bound, not an estimate. Section 4.7 applies factors of two and four as sensitivities. <<model_para>>

### 4.4 Scale-up: how fast can the permanganate go in?

<<scale_para>>

FIG fig5-explorer || The feed and the quench live. Pick a vessel: the anchor turns, tracers move with the solved flow at the feed depth, and the colour shows how much warmer than the mean the liquid is, from the solved temperature field; the slider sets how long the whole charge takes to feed, and the chart beside it gives the mean and hottest-cell temperatures against the 55 °C limit. All values are what-ifs on the published heats, which failed part of the calibration. The quench view pours the acid mixture into chilled water; compare all sets the four vessels side by side. The figure cycles through the views and keeps animating when one is picked; the printed figure shows the 100 L vessel, with the excess in a vertical section. || A live figure. In print: a half-section of the 100 L vessel coloured by the excess over the mean, dark in a layer near the surface and pale below; beside it a chart of peak temperature against feed time in which the hottest-cell curve falls steeply as the feed is slowed and meets the 55 °C line at several minutes, while the mean stays below it. ||

TABLE Scale-up, what-if on the published heats, not an operating limit (calorimetry and a hazard review come first): hot-spot coefficient c (Eq. 2) from the CFD, how far it is extrapolated beyond the solved window, and the shortest whole-charge feed time for which the model keeps every cell below 55 °C, by the batch balance alone and with the hot spot. Lakhe's recipe from 10 °C (in brackets: these fast feeds are outside the range where Eq. (2) was checked; see Section 4.5) and three times the permanganate from 30 °C. Jacket 5 °C; τ = 60 s; heat <<dh_feed>> kJ/mol; "at once" means no feed rate reaches 55 °C in the batch balance.
<<scale_rows>>

FIG fig6-scale || Scale-up of the feed. (a) Hot-spot coefficient c, the excess of the hottest cell over the mean per g/min of KMnO₄ fed, against working volume, for two viscosities and dissolution time constants. (b) What-if shortest feed time of the whole charge, from the batch balance alone and with the hot spot, at three times Lakhe's charge starting at 30 °C; at 10 and 100 L the batch balance alone sets no limit. The 10 L, 50 cP points at τ = 10 s are laminar; the others are k–ω SST. || Two charts on logarithmic axes. In (a) the coefficient falls by about a factor of ten for each tenfold increase in volume, and is higher for fast dissolution and the thicker slurry. In (b) the feed times with the hot spot lie well above those from the balance alone, which sets no limit at all below 1,000 L. ||

<<hold_para>>

TABLE Hold step, what-if: the temperature reached if the oxidation heat of the whole charge were released with no cooling from a 35 °C hold, on Lakhe's heat (129 kJ/mol, 33 °C) and on the multiples that the Le trace implies for UA of 0.5, 1 and 2 W/K. In this model nearly all of this heat comes after the feed.
| Charge | Reaction heat | Rise (K) | Temperature from 35 °C |
<<hold_rows>>


### 4.5 Does the split hold?

<<check_para>>

FIG fig7-check || Whole feeds solved in CFD at the what-if rates of Table 4, against the split of Eq. (2): mean and hottest-cell temperature, the batch balance and the predicted peak. || Charts of temperature against time. For the slow feeds the CFD hottest cell climbs through the feed and peaks close to the dashed predicted line; for the fast feed at 100 L it stays far below the line, because the excess never has time to settle. ||

### 4.6 The quench

<<quench_para>>

TABLE Quench, what-if on the published heats: 96% acid mixture (10 °C) poured at a steady rate into chilled water (5 °C) in the jacketed vessel (jacket 5 °C), final acid-mixture fraction <<yfin>>. 100 °C marks local temperatures, not boiling (Section 4.6).
<<quench_rows>>

FIG fig8-quench || The quench. (a) Adiabatic temperature after mixing 96% acid with water, against the acid fraction, from Craig and Vinal; the dot marks the final mixture. (b) Mean and hottest cell in the 10 L vessel during a two-minute pour, from CFD and from the batch balance. (c) What-if shortest pour for which the model keeps the mean at or below 90 °C and the hottest cell below 100 °C; not an operating limit. || Three charts. (a) A smooth curve rising from about 25 degrees with pure water to a peak near 160 degrees at about two-thirds acid and falling back to about 30 degrees at pure acid. (b) The hottest cell runs some 50 degrees ahead of the mean during the pour, above 100 degrees, while the mean stays near the batch balance. (c) The shortest pour grows with vessel volume, from about 8 minutes at 10 L to about 36 at 1,000 L. ||

### 4.7 What moves the answer most

<<sens_para>>

FIG fig9-sensitivity || Change in the what-if feed rate for three times Lakhe's charge in the 100 L vessel at 50 cP, starting at 30 °C, when one input is changed at a time. || A horizontal bar chart. Doubling the feed heat cuts the rate the most and the acid-only heat raises it the most; quadrupling the hot-spot coefficient, halving the jacket coefficient and doubling the hot-spot coefficient follow; the thermal conductivity moves it least. ||

## What It Means for the Plant

<<practice_para>>

## Limits of the Study

- **Calibration and safety basis.** The heats reproduced one of three steps of the one published trace, and that one only with an assumed bath. The scale-up numbers are what-ifs, not validated predictions or operating limits; reaction calorimetry of the actual recipe, an accumulation and MTSR assessment and a formal hazard review come first. No plant data were used.
- **Chemistry.** Dissolution is first order with an assumed time constant; the oxidation during the feed is only its small heat at 10 °C; Mn₂O₇ kinetics, gas release and solids are not modelled, and the 55 °C limit applies to temperature, not Mn₂O₇ concentration.
- **Slurry.** One Newtonian liquid of fixed viscosity; the real slurry is shear-thinning.
- **Frozen flow.** The flow is time-averaged and fixed: temperature does not change viscosity or density, and the mixing by fluctuations (6–9% of the tip speed; averaged over only four revolutions in the SST scale-up runs) is left out, with no eddy diffusivity in the laminar cases. The quench ignores the acid–water density difference (1,835 against 1,000 kg/m³) and the growing volume.
- **Mesh.** The excess did not converge: each refinement raised it more than the last, so the medium-mesh values are low by an unknown factor of at least two, and since the hot spot set every scale-up feed time, those times are mesh-dependent.
- **Extrapolated coefficients.** Most excesses were still growing at the end of their window; c is 1.0 to 1.8 times the window-end value for the Table 4 runs and up to about 12 times for others (Section 4.4).
- **Turbulence and geometry.** Transitional flows (Re about 500 to 10,000) were solved laminar or with k–ω SST, neither designed for that range. One anchor, one surface feed point, no baffles, constant tip speed.
- **Jacket.** U comes from a correlation with assumed wall resistances; halving it cuts the what-if feed rate by about a third, less than doubling the heat (Section 4.7).

## Conclusions

<<concl_para>>

## Appendix: A What-If Feed-Time Estimator

CODE appendix || What-if feed-time estimator for a jacketed anchor reactor: the batch balance of Eq. (2) with the hot-spot coefficients of Table 4; not an operating limit (Python 3, standard library only).
"""


# ---- text blocks that depend on the runs ------------------------------------------------------------------------------------
V["n_trace"] = str(len(json.load(open(os.path.join(MOD, "le2023_trace.json")))["points_min_C"]))
VOL = {"v10": "10 L", "v100": "100 L", "v1000": "1,000 L"}


def _ext(r): return r["fit"].get("extrapolation") or 1.0


def _cal_cfd():
    if not q05: return "The quench was also solved in CFD in a 0.5 L stand-in vessel; that run is not available."
    return (f"The quench was also solved in CFD in a 0.5 L anchor vessel standing in for Le's beaker, with the same heats: "
            f"the mean peaked at {V['q05_mean']} °C and the hottest cell at {V['q05_max']} °C, against {V['q05_lump']} °C from the "
            f"lumped model without the beaker's heat capacity and {V['cC_mpk']} °C measured. The CFD does not fix the calibration, and was not "
            f"expected to: the mismatch lies in the heats and heat losses that both models share, not in the flow.")


LT = RES["lakhe_table5"]
V.update(lk_mcp10=f(LT["mcp_implied_10C"], 0), lk_mcp33=f(LT["mcp_implied_33C"], 0), lk_m125=f(LT["model_dT_125"]), lk_m246=f(LT["model_dT_246"]),
         lk_ratio_lo=pc(LT["mcp_model"] / LT["mcp_implied_33C"]), lk_ratio_hi=pc(LT["mcp_model"] / LT["mcp_implied_10C"]),
         lk_cp_implied=f(LT["mcp_implied_33C"] / LT["mass_g"], 2), lk_cp_implied_hi=f(LT["mcp_implied_10C"] / LT["mass_g"], 2))
SA = RES.get("calibration_stepA_variants") or {}
V.update(cA_bath26=f(SA.get("A_bath_at_start_26.1", float("nan"))), cA_nobath=f(SA.get("A_no_bath_UA0.2", float("nan"))))


def _lakhe():
    return (f"Lakhe et al. give adiabatic rises for their 9 g charge in Table 5: 7 K for the heat released at 10 °C during the feed "
            f"(125 kJ/mol) and 16 K for the full heat at 33 °C (117 + 129 = 246 kJ/mol) [@lakhe]. For the same heats the model's batch rises "
            f"{V['lk_m125']} and {V['lk_m246']} K, about 30–50% more. The masses agree (460 g of acid in Lakhe's charge, 463 g in the model); "
            f"the heat capacity does not. Lakhe's rises imply {V['lk_mcp33']} to {V['lk_mcp10']} J/K, about {V['lk_cp_implied']} to "
            f"{V['lk_cp_implied_hi']} J/g·K, against {V['lab_mcp']} J/K from Craig and Vinal's {V['cp']} J/g·K for 96% acid [@craig], perhaps "
            f"because their figure includes the calorimeter insert. We kept the tabulated property; if Lakhe's is right, the model's mean rises "
            f"and the hold bracket are high by about 25–35%, which errs towards caution.")


def _model():
    a10 = next((r for r in SC if r["vessel"] == "v10" and r["mu"] == 0.05 and r["model"] == "laminar" and r["tau"] == 10.0), None)
    b10 = next((r for r in SC if r["vessel"] == "v10" and r["mu"] == 0.05 and r["model"] == "sst" and r["tau"] == 10.0 and r.get("level", "medium") == "medium"), None)
    co = next((r for r in SC if r.get("level") == "coarse"), None); me = sc("v100", 0.05, 10.0)
    s = ""
    if a10 and b10:
        s += (f" The choice of flow model matters at least as much as the mesh at scale. In the 10 L vessel at 50 cP (Re {V['v10_re50']}), "
              f"with the same τ = 10 s, the excess at the end of the 40 s window was {f(a10['excess_end'], 2)} K laminar and "
              f"{f(b10['excess_end'], 2)} K with SST; the fitted coefficients, extrapolated {f(_ext(a10))} and {f(_ext(b10))} times beyond the "
              f"window, are {g2(a10['excess_per_gpm'])} and {g2(b10['excess_per_gpm'])} K per g/min. Which model is nearer the truth in "
              f"this transitional range is not known.")
    if co and me:
        s += (f" At 100 L and 50 cP (τ = 10 s), the coarse mesh gave {g2(co['excess_per_gpm'])} against {g2(me['excess_per_gpm'])} K per g/min on the medium mesh, the same direction as in the lab.")
    p = next((r for r in SC if r["vessel"] == "v1000" and r["mu"] > 1), None); q = sc("v1000", 0.2, 10.0)
    if p and q:
        s += (f" A late-stage paste of 10,000 cP in the 1,000 L vessel (laminar, Re {V['v1000_re1e4']}) left an excess {f(p['excess_end'] / q['excess_end'], 1)} "
              f"times that at 200 cP at the end of the 65 s window; its fitted coefficient is a {f(_ext(p), 0)}-fold extrapolation and is "
              f"not used. A feed late in a long hold would need to be slower, by how much is not known.")
    return s


def _scale():
    main = [r for r in SC if r["vessel"] != "lab" and r["tau"] == 60.0 and r.get("level", "medium") == "medium" and r["mu"] < 1]
    unset = [r for r in SC if r["vessel"] != "lab" and not r["fit"].get("settled")]
    nsc = sum(1 for r in SC if r["vessel"] != "lab")
    tms = [r["fit"]["t_mix"] for r in SC if r["vessel"] != "lab" and r["fit"].get("t_mix")]
    exm = [_ext(r) for r in main]
    r1000 = sc("v1000", 0.05, 60.0); k3 = "3x_30C_central"
    s = (f"Fed near the surface, the warm liquid does not mix straight into the bulk. In {len(unset)} of {nsc} scale-up runs the excess "
         f"of the hottest cell over the mean was still growing when the window ended; fitted time constants ran from {f(min(tms), 0)} to "
         f"{f(max(tms), 0)} s, the time the anchor's weak vertical loop takes to carry the warm surface layer down. The coefficient c was "
         f"taken from an exponential fitted to that growth: {f(min(exm))} to {f(max(exm))} times the window-end value for the τ = 60 s runs "
         f"of Table 4, and up to {f(max(_ext(r) for r in SC if r['vessel'] != 'lab' and r['mu'] < 1))} times for the shorter τ = 10 s runs "
         f"(both values are in results.json). Per g/min, c falls from {V['ex_v10_200_60']} K at 10 L and 200 cP to {V['ex_v1000_200_60']} K "
         f"at 1,000 L (Figure 6), as the same feed is spread through more liquid. Figure 5 shows the warm layer live.")
    s += (f"\n\nTable 4 turns c into what-if feed times. Lakhe's recipe from 10 °C cannot pass 55 °C even with no cooling (adiabatic rise "
          f"about {V['ad_v100_50_60_1x_10C']} K), so only the hot spot sets a limit, at feeds of a minute or two; those lie outside the range "
          f"where Eq. (2) was checked (Section 4.5) and are bracketed in Table 4. For that recipe the concern is the unreacted oxidant after "
          f"the feed (Table 5), not the feed hot spot. With three times the permanganate from 30 °C (adiabatic rise "
          f"{V['ad_v100_50_60_3x_30C']} K), the batch balance alone would allow the whole charge at once at 10 and 100 L and over "
          f"{V['tb_v1000_50_60_3x_30C']} at 1,000 L (50 cP); the hot spot stretches the feed to {V['th_v100_50_60_3x_30C']} at 100 L and "
          f"{V['th_v1000_50_60_3x_30C']} at 1,000 L. In every case the hot spot set the limit: the batch balance alone would have fed "
          f"{g2(r1000['safe_loadings'][k3]['t_feed_hotspot_min'] / r1000['safe_loadings'][k3]['t_feed_balance_min'])} times too fast at "
          f"1,000 L. All of this rests on heats that failed part of the calibration and on an excess that is low by an unknown factor of "
          f"at least two (Section 4.3).")
    return s


def _scale_rows():
    out = ["| Vessel | Viscosity, model | c (K per g/min) | Fitted c / window-end value | Lakhe recipe from 10 °C: balance / with hot spot (outside the checked range) | 3× from 30 °C: balance / with hot spot |"]
    for v in ("v10", "v100", "v1000"):
        for mu in (0.05, 0.2):
            r = sc(v, mu, 60.0)
            if not r: continue
            a = r["safe_loadings"]["1x_10C_central"]; b = r["safe_loadings"]["3x_30C_central"]
            bal = lambda x: "at once" if x["t_feed_balance_min"] is None or x["t_feed_balance_min"] < 0.05 else mins(x["t_feed_balance_min"])
            out.append(f"| {VOL[v]} | {mu * 1000:.0f} cP, {'laminar' if r['model'] == 'laminar' else 'k–ω SST'} | {g2(r['excess_per_gpm'])} | "
                       f"{f(_ext(r))} | ({bal(a)} / {mins(a['t_feed_hotspot_min'])}) | {bal(b)} / {mins(b['t_feed_hotspot_min'])} |")
    return "\n".join(out)


HM = [h for h in HOLD if h["loading"] == 1.0]
V.update(hold_x1=f(HM[0]["T_from_35"], 0), hold_dT1=f(HM[0]["dT"], 0), hold_lo=f(HM[1]["T_from_35"], 0), hold_hi=f(HM[-1]["T_from_35"], 0),
         hold3=f([h for h in HOLD if h["loading"] == 3.0][0]["T_from_35"], 0), hold_m_lo=f(HM[1]["multiple"]), hold_m_hi=f(HM[-1]["multiple"]),
         hold_dh=f(RES["hold_dH"] / 1e3, 0))


def _hold():
    return (f"The feed is not the whole hazard. In this model, as in Lakhe's runs at 10 °C, nearly all the oxidation heat comes after the "
            f"feed, so nearly all the permanganate is still unreacted when the feed ends. If the cooling then failed, Lakhe's recipe would "
            f"rise {V['hold_dT1']} K from a 35 °C hold on {V['hold_dh']} kJ/mol, to {V['hold_x1']} °C (Table 5), the maximum temperature of "
            f"the synthesis reaction [@stoessel]; on the {V['hold_m_lo']} to {V['hold_m_hi']} times larger heat that Le's trace implies, to "
            f"{V['hold_lo']} to {V['hold_hi']} °C; and with three times the permanganate, {V['hold3']} °C even on Lakhe's heat. In this model "
            f"these depend on how much permanganate went in, not how fast; with a warmer or slower feed more reacts during the feed, less "
            f"accumulates, and the feed rate matters again. They support the small batches that Le et al. chose without a heat balance [@le]; "
            f"the model's heat capacity (Section 4.2) may make them high by about a quarter.")


def _check():
    if not CHK: return "The whole-feed checks of the split have not run."
    parts = []
    for c in CHK:
        parts.append(f"at {VOL[c['vessel']]} with {'Lakhe’s recipe from 10 °C' if c['loading'] == 1 else 'three times the permanganate from 30 °C'}, "
                     f"fed in {mins(c['t_feed_s'] / 60)}, the hottest cell peaked at {f(c['T_max_peak'])} °C in CFD against {f(c['predicted_T_max'])} °C "
                     f"from Eq. (2) ({'+' if c['error_K'] >= 0 else '−'}{f(abs(c['error_K']))} K)")
    slow = [c for c in CHK if c["loading"] == 3]; fast = [c for c in CHK if c["loading"] == 1]
    s = ("To test Eq. (2), whole feeds at the rates of Table 4, with the coefficients the paper publishes, were solved in CFD (Figure 7): " + "; ".join(parts) + ". ")
    if slow:
        e = max(abs(c["error_K"]) for c in slow)
        s += (f"For the slow feeds with three times the permanganate, the split held to within {f(e)} K"
              + (", on the low side; a margin of a few kelvin belongs below the limit." if any(c["error_K"] > 0.05 for c in slow) else ".") + " ")
    if fast:
        s += ("For the feed of a minute or less the excess never settled and the split overstated the peak by tens of kelvin: Eq. (2) is not "
              "valid for feeds shorter than the time the excess takes to settle, which is why the 10 °C column of Table 4 is set apart.")
    return s


def _quench():
    if not QU: return "The quench runs have not finished."
    q10 = next((r for r in QU if r["vessel"] == "v10" and r["full"]), None)
    s = (f"The quench follows Le's: the oxidized mixture, here at 10 °C, poured steadily into 2.4 volumes of water chilled to 5 °C in the "
         f"jacketed vessel; mixed with no heat loss it would end at {V['tad_sc']} °C. ")
    if q10:
        s += (f"In the 10 L vessel a {q10['pour_min']:g}-minute pour, solved whole, kept the mean at {f(q10['T_mean_peak'])} °C (batch "
              f"balance {f(q10['lumped_T_peak'])} °C), but the hottest cell reached {f(q10['T_max_peak'])} °C, and at the worst moment "
              f"{pc(q10['hot_vol_frac_peak'], 0)} of the liquid was above 100 °C, where acid met cold water in the worst proportion. The model "
              f"has no boiling, and these hottest cells are acid-rich (fraction above 0.6) and boil well above 100 °C, so 100 °C is a marker, "
              f"not boiling. The batch-balance peak plus this pour's own late excess gives {f(q10['T_max_decomposed'])} °C, below the "
              f"{f(q10['T_max_peak'])} °C solved: the split understates a fast pour. ")
    rows = [(v, QS[v]) for v in ("v10", "v100", "v1000") if v in QS and QS[v]["t_pour_min"]]
    if rows:
        s += ("The pour-time estimates therefore use the largest excess per unit pour rate found in any run of that vessel. With it, the "
              "shortest pour that keeps the mean at or below 90 °C and the hottest cell below 100 °C was " +
              ", ".join(f"{mins(q['t_pour_min'])} at {VOL[v]}" for v, q in rows) +
              " (Table 6, Figure 8): what-ifs, not operating limits. The overstated quench heat makes them conservative, but the frozen flow "
              "ignores the density difference that sends acid to the bottom, so the local values are indicative only.")
    return s


def _quench_rows():
    out = ["| Vessel | Pour | Solved | Batch-balance peak (°C) | CFD mean peak (°C) | CFD hottest cell (°C) | Liquid above 100 °C, peak |"]
    for r in sorted(QU, key=lambda x: (["v05", "v10", "v100", "v1000"].index(x["vessel"]), x["pour_min"])):
        if r["vessel"] == "v05": continue
        sol = 'whole pour' if r['full'] else 'first %.0f s' % r['window_s']
        out.append(f"| {VOL[r['vessel']]} | {mins(r['pour_min'])} | {sol} | "
                   f"{f(r['lumped_T_peak'])} | {f(r['T_mean_peak'])} | {f(r['T_max_peak'])} | {pc(r['hot_vol_frac_peak'], 2)} |")
    return "\n".join(out)


def _sens():
    if not SEN: return ""
    b = SEN["base"]; R_ = {r["case"]: r for r in SEN["rows"]}
    return (f"Figure 9 changes one input at a time for three times the permanganate in the 100 L vessel at 50 cP, started at 30 °C, "
            f"where the what-if feed time is {mins(b['t_feed_min'])}. The heat released during the feed moves the answer most: doubling it "
            f"cuts the feed rate to {pc(R_['heat x 2']['ratio'])} of the base, and the acid-only heat raises it to {pc(R_['heat 79 kJ/mol (acid only)']['ratio'])}. "
            f"Doubling the hot-spot coefficient, the least the mesh study suggests, gives {pc(R_['hot-spot excess x 2']['ratio'])}, and "
            f"quadrupling it {pc(R_['hot-spot excess x 4']['ratio'])}; halving the jacket coefficient gives {pc(R_['U x 0.5']['ratio'])}. "
            f"The thermal conductivity, through the jacket correlation, moves it by less than 10%. The heats are the weakest link, as the "
            f"calibration already said.")


def _practice():
    return (f"Three practical points follow, all conditional on the published heats and none a substitute for calorimetry. First, in this "
            f"model the hot spot, not the jacket balance, sets the feed limit at scale, because the warm liquid from a surface feed lingers "
            f"near the surface; a feed point lower in the liquid or nearer the anchor arms, which were not tested, may do better. Second, "
            f"slower stirring in the lab reactor made the hot spot after a 1 g addition {V['slow_ratio']} times larger, but it stayed below a "
            f"kelvin; at bench scale the case for fast stirring is the jacket coefficient, not mixing. Third, in this model the larger hazard "
            f"is the unreacted permanganate after the feed: a cooling failure in the hold releases the oxidation heat of the whole charge, "
            f"and Le's trace suggests that this heat may be several times Lakhe's figure. Reaction calorimetry of the actual recipe, with "
            f"the heat split between feed and hold and the accumulation measured, and a formal hazard review come before any of these "
            f"numbers is used.")


def _concl():
    slow = [c for c in CHK if c["loading"] == 3]
    ck = (f" Solved whole in CFD at those rates, the split held to within {f(max(abs(c['error_K']) for c in slow))} K." if slow else "")
    return (f"- **This paper is not a safety basis.** Against the one published trace, the heats passed the dissolution step only with an "
            f"assumed bath ({V['cA_p']} against {V['cA_m']} K; {V['cA_nobath']} K without it), failed badly for the Mn(VII)–graphite step "
            f"({V['cB_p']} against {V['cB_m']} K; {V['cB_x05']} to {V['cB_x2']} times Lakhe's heat implied) and narrowly for the quench "
            f"({V['cC_over']} high). Every scale-up number is a what-if.\n"
            f"- In the 255 mL lab reactor the hottest cell after a 1 g addition was at most {V['lab_exmax']} K above the mean; slower stirring "
            f"made it {V['slow_ratio']} times larger but mattered more through the jacket.\n"
            f"- At 10 to 1,000 L the warm liquid from a surface feed lingers near the surface, and in this model it, not the jacket, set the "
            f"fastest feed: for three times Lakhe's permanganate from 30 °C, {V['th_v100_50_60_3x_30C']} at 100 L and "
            f"{V['th_v1000_50_60_3x_30C']} at 1,000 L, against at once and {V['tb_v1000_50_60_3x_30C']} from the batch balance.{ck} The hot "
            f"spot did not converge with the mesh ({V['ms10_c']}, {V['ms10_m']}, {V['ms10_f']} K), so these times are optimistic by an "
            f"unknown factor of at least two.\n"
            f"- In this model, where the oxidation heat comes after the feed, a cooling failure in the hold would take Lakhe's recipe from "
            f"35 °C to {V['hold_x1']} °C on Lakhe's heat and {V['hold_lo']}–{V['hold_hi']} °C on the heats Le's trace implies, whatever the "
            f"feed rate: here the amount per batch matters more than the feed rate.\n"
            f"- The quench gives the highest local temperatures: in the 10 L run, cells passed 100 °C while the mean stayed below 90 °C.\n"
            f"- Before any scale-up: calorimetry of the actual recipe, an accumulation and MTSR assessment, and a formal hazard review. The "
            f"model and estimator are for comparing options before that work, not instead of it.")


V["hold_rows"] = "\n".join(f"| {'Lakhe recipe, 9 g in 255 mL' if h['loading'] == 1 else 'Three times the permanganate'} | × {f(h['multiple'], 1 if h['multiple'] != 1 else 0)} | {f(h['dT'], 0)} | {f(h['T_from_35'], 0)} °C |" for h in HOLD if h['loading'] == 1 or h['multiple'] == 1)
V.update(cal_cfd_para=_cal_cfd(), lakhe_para=_lakhe(), model_para=_model(), scale_para=_scale(), scale_rows=_scale_rows(),
         hold_para=_hold(), check_para=_check(), quench_para=_quench(), quench_rows=_quench_rows(), sens_para=_sens(),
         practice_para=_practice(), concl_para=_concl())

ABSTRACT_T = ("Graphene oxide is made by adding potassium permanganate to graphite in concentrated sulfuric acid and later pouring the mixture "
              "into water; both steps release heat, and 55 °C is the conventional limit for the Mn(VII) species formed. We found no published CFD of "
              "this step. The flow in an anchor-stirred reactor is solved with OpenFOAM and the temperature on the frozen flow, from a 255 mL lab "
              "reactor to 1,000 L. Checked against the one published temperature trace of a full recipe, the calorimetric heats matched the "
              "dissolution step only with an assumed water bath, missed the Mn(VII)–graphite step badly (<<cB_p>> K against <<cB_m>> K, implying "
              "<<cB_x05>> to <<cB_x2>> times the published oxidation heat) and overstated the water quench by <<cC_over>>. All scale-up results "
              "are therefore what-ifs on the published heats. In the lab reactor the hottest cell after a 1 g addition was at most <<lab_exmax>> K "
              "above the mean. At scale, warm liquid from a surface feed lingered near the surface, and this hot spot, not the jacket, set the "
              "fastest feed: for three times the usual permanganate from 30 °C, about <<th_v1000_50_60_3x_30C>> at 1,000 L against "
              "<<tb_v1000_50_60_3x_30C>> from a batch balance alone. The hot spot did not converge with the mesh and is probably understated. "
              "A cooling failure during the hold would take the batch well past 55 °C on the heats the trace implies. The paper is not a safety "
              "basis: reaction calorimetry and a hazard review come first.")
ABSTRACT = fill(ABSTRACT_T)
META["meta"] = fill("CFD of permanganate feeding and the water quench in graphene oxide synthesis, from a 255 mL reactor to 1,000 L, checked against the one published temperature trace.")
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "gocfd_appendix.py"), encoding="utf-8").read().rstrip()} if os.path.exists(os.path.join(MOD, "gocfd_appendix.py")) else {}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="gocfd_appendix.py", label="Appendix script", note="What-if feed-time estimator: batch balance plus the CFD hot-spot coefficients (Python 3, standard library); not an operating limit"),
    dict(file="chmltech-graphene-oxide-oxidation-cfd-model.zip", label="Model package",
         note="Case writers, mesher, flow queue, the temperature solver (C), the study and summary scripts, every case's set-up and averaged flow status, the study results, results.json, RESULTS.md, verify_numbers.py and README"),
]
