"""Chmltech Online Journal, Vol. 106 (issue number set at integration, ISSUE below): From CFD to a Digital Twin: Can One
Thermocouple Find the Hidden Hot Spot in a Graphene Oxide Reactor?

A virtual plant (3D temperature on the frozen CFD flow of a 100 L anchor reactor, with a jacket, from the companion
graphene oxide oxidation CFD paper plus one new 20 rpm flow) runs ten permanganate-feed batches with heat, cooling and
mixing faults; a twin built from the same CFD (a lab-frame ring model) and an extended Kalman filter estimate the
hottest-zone temperature from one thermocouple, the jacket temperatures, the feed rate and the stirrer speed. Scored
against the CFD at cells the filter never sees, against a pass rule set beforehand (see PREREGISTRATION.md). Every number comes from
content/journal/proc/models/gocfdtwin/results.json (summarise.py); placeholders <<name>> are filled by V below.
Figure 5 is interactive (content/journal/live/gtw.html, assets/js/gtw.js); fig5-live.svg is its print and no-script
version. ISSUE and GO_ISSUE (the companion paper, Issue 66) were set at integration."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "gocfdtwin")
RES = json.load(open(os.path.join(MOD, "results.json"))) if os.path.exists(os.path.join(MOD, "results.json")) else {}

ISSUE = 67
GO_ISSUE = 66                    # companion GO oxidation CFD paper, Vol. 106, Issue 66
PUBLISHED = "2026-12-24"
SLUG = "from-cfd-to-a-digital-twin-can-one-thermocouple-find-the-hidden-hot-spot-in-a-graphene-oxide-reactor"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig5-live": "gtw"}

MAIN = ["N0", "H1", "H2", "H3", "F1", "F2", "HS", "C1", "M1", "S1"]
BATCH_NAMES = {"N0": "nominal", "H1": "heat × 3.78", "H2": "heat × 6.16", "H3": "heat × 11.11", "F1": "15-min feed, heat × 3.78",
               "F2": "15-min feed, heat × 6.16", "HS": "heat steps from × 1 to × 6.16", "C1": "coolant lost, heat × 3.78",
               "M1": "slurry thickens, heat × 6.16", "S1": "stirrer slows, heat × 6.16",
               "N0_10": "10 L, nominal", "F2_10": "10 L, 15-min feed, heat × 6.16"}
DEV_NAMES = {"D1": "D1: 40 rpm, 50 cP", "D2": "D2: 20 rpm, 200 cP", "D3": "D3: 40 rpm, 200 cP"}
CONS_SHORT = {"zones24_flux_gross": "24 zones, face flows", "zones24_flux_net": "24 zones, net flows", "zones24_tracer_1.5s": "24 zones, tracer 1.5 s",
              "zones24_tracer_4.5s": "24 zones, tracer 4.5 s", "bands32_tracer_1.5s": "32 bands, tracer", "rings560_net": "560 rings, net",
              "rings560_gross": "560 rings, gross", "rings560_phys": "560 rings, excursion", "rings280_phys": "280 rings, excursion",
              "rings280z_phys": "280 rings (axial pairs)", "rings140_phys": "140 rings", "rings70_phys": "70 rings"}
FIG4 = ["H3", "F2", "HS", "C1", "M1", "S1"]
FIG7 = ["N0", "H3", "HS", "C1", "M1", "S1"]
LAYOUT_BATCHES = ["F2", "M1", "S1"]
LIVE_BATCHES = ["F2", "H3", "C1", "M1", "S1", "N0"]
LIVE_NOTE = {
    "F2": "Six times the heat, fed in 15 minutes at 50 cP: the batch is close to well mixed, the twin finds the heat factor and tracks the hottest zone.",
    "H3": "Eleven times the heat over 30 minutes: the twin's heat factor settles near the true 11, and its estimate leads the thermocouple.",
    "C1": "The coolant stops at 10 minutes: the jacket outlet climbs, and the twin has to decide between less cooling and more heat.",
    "M1": "At 10 minutes the slurry thickens from 50 to 200 cP; the twin does not know the viscosity and keeps the 50 cP model, reads the change as a lower jacket coefficient, and underestimates the hottest zone without alarming.",
    "S1": "A 200 cP slurry and the stirrer slows from 40 to 20 rpm at 10 minutes: a hot layer forms under the surface, far from the thermocouple. The twin misses it by several kelvin, its band does not cover the truth, and it reads the change as less heat.",
    "N0": "The nominal batch: little to find, and every method is close. This is the one batch where the twin failed P1: the open-loop model was even closer.",
}

NUMW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
def nw(n): return NUMW.get(n, str(n))
def f(x, d=1):
    if x is None: return "–"
    return f"{x:,.{d}f}".replace("-", "−")
def g2(x):
    if x == 0: return "0"
    e = int(math.floor(math.log10(abs(x)))); d = max(0, 1 - e); return f"{round(x, d):,.{d}f}".replace("-", "−")
def pc(x, d=0): return f"{x * 100:.{d}f}%".replace("-", "−")
def mn(s, d=1): return "never" if s is None else f"{s / 60:.{d}f} min"

V = {}
S = RES.get("setup", {}); M = RES.get("main", {}); PR = RES.get("pass_rule", {}); DEV = RES.get("dev", {})


def fill(s):
    def rep(mm):
        kk = mm.group(1)
        if kk not in V: raise KeyError(f"no value for <<{kk}>>")
        return V[kk]
    for _ in range(4):
        s = re.sub(r"<<(\w+)>>", rep, s)
        if "<<" not in s: break
    return s


GO_REF = ("Lee, Q. F. (2026). How fast can you add permanganate? CFD of hot spots in graphene oxide oxidation, from glassware "
          "to pilot reactor. <em>Chmltech Online Journal, 106</em>" + (f"({GO_ISSUE})." if GO_ISSUE else " (forthcoming)."))
REFS = {
    'gocfd': (GO_REF, 'https://www.chmltech.com/post/how-fast-can-you-add-permanganate-cfd-of-hot-spots-in-graphene-oxide-oxidation-from-glassware-to-pilot-reactor'),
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
    'kramer': ('Krämer, S., &amp; Gesthuisen, R. (2005). Simultaneous estimation of the heat of reaction and the heat transfer coefficient by calorimetry: Estimation problems due to model simplification and high jacket flow rates—theoretical development. <em>Chemical Engineering Science, 60</em>(15), 4233–4248.',
        'https://doi.org/10.1016/j.ces.2005.02.060'),
    'li27': ('Li, D., Ye, S., &amp; Xu, T. (2027). Hybrid ESN–EKF state estimation for dynamic heat-transfer and reaction-heat monitoring in reaction calorimetry. <em>Computers &amp; Chemical Engineering, 217</em>, 109960.',
        'https://doi.org/10.1016/j.compchemeng.2026.109960'),
    'rudniak': ('Rudniak, L., Machniewski, P. M., Milewska, A., &amp; Molga, E. (2004). CFD modelling of stirred tank chemical reactors: Homogeneous and heterogeneous reaction systems. <em>Chemical Engineering Science, 59</em>(22–23), 5233–5239.',
        'https://doi.org/10.1016/j.ces.2004.09.014'),
    'milewska': ('Milewska, A., &amp; Molga, E. J. (2007). CFD simulation of accidents in industrial batch stirred tank reactors. <em>Chemical Engineering Science, 62</em>(18–20), 4920–4925.',
        'https://doi.org/10.1016/j.ces.2006.12.036'),
    'bosch': ('Bosch, J., Strozzi, F., Zbilut, J. P., &amp; Zaldívar, J. M. (2004). On-line runaway detection in isoperibolic batch and semibatch reactors using the divergence criterion. <em>Computers &amp; Chemical Engineering, 28</em>(4), 527–544.',
        'https://doi.org/10.1016/j.compchemeng.2003.08.005'),
    'liu22': ('Liu, G., &amp; Wilhite, B. A. (2022). Development of compartment model for inhibition of thermal runaway in free-radical polymerization. <em>Chemical Engineering Science, 258</em>, 117758.',
        'https://doi.org/10.1016/j.ces.2022.117758'),
    'liu23': ('Liu, G., &amp; Wilhite, B. A. (2023). A generalized zoning framework for development of CFD-based reduced-order compartment models. <em>AIChE Journal, 69</em>(7), e18063.',
        'https://doi.org/10.1002/aic.18063'),
    'klunker': ('Klünker, A., Thai, T. T., Steuwe, E., Weiland, C., Schade, Y., von Kameke, A., &amp; Padberg-Gehle, K. (2026). Dynamical compartments in stirred tank reactors and Markov state modeling for mixing quantification: A transfer operator approach. <em>Industrial &amp; Engineering Chemistry Research, 65</em>(36), 19301–19315.',
        'https://doi.org/10.1021/acs.iecr.6c01170'),
    'yoshida': ('Yoshida, M., Elisante, E., Shono, A., &amp; Nonaka, T. (2025). State estimation of a packed-bed reactor using ensemble Kalman filter. <em>Journal of Chemical Engineering of Japan, 58</em>(1), 2519336.',
        'https://doi.org/10.1080/00219592.2025.2519336'),
    'harris': ('Harris, T. J., MacGregor, J. F., &amp; Wright, J. D. (1980). Optimal sensor location with an application to a packed bed tubular reactor. <em>AIChE Journal, 26</em>(6), 910–916.',
        'https://doi.org/10.1002/aic.690260605'),
    'serpas': ('Serpas, M., Hackebeil, G., Laird, C., &amp; Hahn, J. (2013). Sensor location for nonlinear dynamic systems via observability analysis and MAX-DET optimization. <em>Computers &amp; Chemical Engineering, 48</em>, 105–112.',
        'https://doi.org/10.1016/j.compchemeng.2012.07.014'),
    'chen26': ('Chen, H., Ni, T., Chen, L., Chen, W., &amp; Dong, W. (2026). Temperature gradient evolution and early warning of thermal runaway in styrene thermal polymerization. <em>Journal of Loss Prevention in the Process Industries, 103</em>, 106074.',
        'https://doi.org/10.1016/j.jlp.2026.106074'),
    'klippert': ('Klippert, M., &amp; Pauer, W. (2025). Spatially resolved reaction calorimetry and fouling monitoring in a continuous tubular emulsion polymerization reactor. <em>Industrial &amp; Engineering Chemistry Research, 64</em>(41), 19817–19830.',
        'https://doi.org/10.1021/acs.iecr.5c02548'),
    'kalman': ('Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. <em>Journal of Basic Engineering, 82</em>(1), 35–45.',
        'https://doi.org/10.1115/1.3662552'),
    'moler': ('Moler, C., &amp; Van Loan, C. (2003). Nineteen dubious ways to compute the exponential of a matrix, twenty-five years later. <em>SIAM Review, 45</em>(1), 3–49.',
        'https://doi.org/10.1137/S00361445024180'),
    'ampelli': ('Ampelli, C., &amp; Maschio, G. (2012). Investigation of thermal runaway in semibatch chemical reactors by an early warning detection device. <em>Chemical Engineering Transactions, 26</em>, 57–62.',
        'https://doi.org/10.3303/CET1226010'),
    'rizzotto': ('Rizzotto, M., Florit, F., Rota, R., &amp; Busini, V. (2018). Thermocouples positioning for early-warning detection of thermal runaway. <em>International Journal of Advances in Science Engineering and Technology, 6</em>(1), 45–49.',
        'https://re.public.polimi.it/bitstream/11311/1063752/1/Rizzotto_IntJAdvScENgTech2018.pdf'),
    'craig': ('Craig, D. N., &amp; Vinal, G. W. (1940). Thermodynamic properties of sulfuric acid solutions and their relation to the electromotive force and heat of reaction of the lead storage battery. <em>Journal of Research of the National Bureau of Standards, 24</em>, 475–490.',
        'https://nvlpubs.nist.gov/nistpubs/jres/24/jresv24n4p475_A1b.pdf'),
    'perry': ('Green, D. W., &amp; Southard, M. Z. (Eds.). (2019). <em>Perry\'s chemical engineers\' handbook</em> (9th ed.). McGraw-Hill.', ''),
    'stoessel': ('Stoessel, F. (2008). <em>Thermal safety of chemical processes: Risk assessment and process design</em>. Wiley-VCH.',
        'https://doi.org/10.1002/9783527621606'),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.', 'https://www.openfoam.com/news/main-news/openfoam-v1912'),
    'jpost': ('Lee, Q. F. (2026). Sizing a reactor jacket: Jacket types, heat transfer area and cooling capacity. <em>Chmltech Insights</em> (Equipment sizing series, Part 6).',
        'https://www.chmltech.com/post/sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
}

META = dict(
    volume=106, issue=ISSUE,
    title="From CFD to a Digital Twin: Can One Thermocouple Find the Hidden Hot Spot in a Graphene Oxide Reactor?",
    short_title="A CFD-Derived Digital Twin of a Graphene Oxide Reactor",
    meta=None,
    keywords=["digital twin", "extended Kalman filter", "compartment model", "computational fluid dynamics", "graphene oxide",
              "hot spot", "state estimation", "thermal runaway hazard"],
)

# ---- numbers -------------------------------------------------------------------------------------------------------------
FL = S.get("flows", {})
def flw(k): return FL.get(k, {})
A, B, SL = flw("v100_40rpm_50cP"), flw("v100_40rpm_200cP"), flw("v100_20rpm_200cP")
V.update(T=f(S.get("T", 0), 2), Vl=f(S.get("V", 0) * 1000, 0), mcp=f(S.get("m_cp", 0) / 1000, 0), dh=f(S.get("dH", 0) / 1000, 1),
         ntot=f(S.get("n_total", 0), 1), kg=f(S.get("kmno4_kg", 0), 2), load=f(S.get("kmno4_per_L", 0), 1), Mj=f(S.get("Mj", 0) / 1000, 0),
         mccp=f(S.get("mccp", 0), 0), divS=(lambda x: (lambda m, e: f"{m} × 10" + str(int(e)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")))(*f"{x:.0e}".split("e")))(SL.get("div_rel", 0)), tauj=f(S.get("tau_jacket", 0), 0), Aj=f(S.get("A_jacket", 0), 2),
         rpmA=f(A.get("rpm", 0), 1), rpmS=f(SL.get("rpm", 0), 0), reA=f"{A.get('Re', 0):,.0f}", reB=f"{B.get('Re', 0):,.0f}", reS=f"{SL.get('Re', 0):,.0f}",
         uA=f(A.get("U", 0), 0), uB=f(B.get("U", 0), 0), uS=f(SL.get("U", 0), 0), cells=f"{A.get('cells', 0):,}", dtA=f(A.get("dt", 0) * 1000, 1),
         dtS=f(SL.get("dt", 0) * 1000, 1), taup=f(S.get("tau_probe", 0), 0), noise=f(S.get("noise", 0), 1))


def sc(n, k="ekf", q="rms"): return M[n]["scores"][k][q]
def best_base(n): return min(sc(n, b) for b in ("probe", "bulk", "open_loop"))
def best_base_name(n): return min(("probe", "bulk", "open_loop"), key=lambda b: sc(n, b))
BASE_WORD = {"probe": "the thermocouple", "bulk": "the batch balance", "open_loop": "the uncorrected ring model"}
PR_ = PR or {}
have = bool(M) and all(n in M for n in MAIN)


# ---- development -------------------------------------------------------------------------------------------------------------
def _dev():
    if not DEV: return dict()
    rows = {r["label"]: r for r in DEV["rows"]}
    def m_(l): return rows[l]["mean_rms_hot"] if l in rows else None
    def b_(l, b): return rows[l]["per_batch"].get(b, {}).get("rms_hot") if l in rows else None
    out = dict(dev_z24f=f(m_("zones24_flux_gross")), dev_z24t=f(m_("zones24_tracer_1.5s")), dev_z24t45=f(m_("zones24_tracer_4.5s")),
               dev_band=f(m_("bands32_tracer_1.5s")), dev_r560=f(m_("rings560_phys")), dev_r560n=f(m_("rings560_net")), dev_r560g=f(m_("rings560_gross")),
               dev_r280=f(m_("rings280_phys")), dev_r280z=f(m_("rings280z_phys")), dev_r140=f(m_("rings140_phys")), dev_r70=f(m_("rings70_phys")),
               dev_d2_z24f=f(b_("zones24_flux_gross", "D2")), dev_d2_r280=f(b_("rings280_phys", "D2")),
               dev_chosen=CONS_SHORT.get(DEV.get("chosen"), "–"))
    r2 = rows.get("rings280_phys", {}).get("per_batch", {}).get("D2", {}); z2 = rows.get("zones24_flux_gross", {}).get("per_batch", {}).get("D2", {})
    t2 = rows.get("zones24_tracer_1.5s", {}).get("per_batch", {}).get("D2", {})
    out.update(d2_strat_t=f(r2.get("strat_true", 0), 0), d2_strat_r=f(r2.get("strat_model", 0), 0), d2_strat_z=f(z2.get("strat_model", 0), 1),
               d2_strat_zt=f(t2.get("strat_model", 0), 1), dev_r560_d1=f(b_("rings560_phys", "D1"), 2), dev_r280_d1=f(b_("rings280_phys", "D1"), 2))
    rows_t = []
    for r in DEV["rows"]:
        pb = r["per_batch"]
        rows_t.append(f"| {CONS_SHORT[r['label']]} | {r['n_zones']} | " + " | ".join(f(pb[b]['rms_hot'], 2) if b in pb else "–" for b in ("D1", "D2", "D3")) +
                      f" | {f(r['mean_rms_hot'], 2)} |")
    out["dev_rows"] = "\n".join(rows_t)
    return out
V.update(_dev())


# ---- batches and main scores -----------------------------------------------------------------------------------------------
def _main_rows():
    out = []
    for n in MAIN:
        if n not in M: continue
        s = M[n]["scores"]; bb = best_base(n)
        out.append(f"| {n} | {BATCH_NAMES[n]} | {f(s['ekf']['rms'], 2)} | {f(s['probe']['rms'], 2)} | {f(s['bulk']['rms'], 1)} | "
                   f"{f(s['open_loop']['rms'], 2)} | {f(s['lumped_ekf']['rms'], 2)} | {f(s['ekf']['rms'] / bb, 2)} | "
                   f"{'yes' if s['ekf']['rms'] <= 0.5 * bb else 'no'} | {pc(s['ekf']['coverage'])} |")
    return "\n".join(out)


def _truth_rows():
    out = []
    for n in MAIN:
        if n not in M: continue
        t = M[n]["truth"]
        out.append(f"| {n} | {BATCH_NAMES[n]} | {f(t['T_mean_peak'])} | {f(t['hot_zone_peak'])} | {f(t['T_max_peak'])} | "
                   f"{f(t['cell_minus_zone_mean'])} | {mn(M[n]['t_event'])} | {f(t['Tj_peak'])} |")
    return "\n".join(out)


def _alarm_rows():
    out = []
    for n in MAIN:
        if n not in M or M[n]["t_event"] is None: continue
        a = M[n]["alarms"]; te = M[n]["t_event"]
        def lead(k):
            x = a.get(k); return "never" if x is None else (("+" if te - x >= 0 else "−") + f"{abs(te - x) / 60:.1f}")
        out.append(f"| {n} | {BATCH_NAMES[n]} | {mn(te)} | {lead('ekf')} | {lead('ekf_upper')} | {lead('probe')} | {lead('bulk')} | {lead('lumped_ekf')} |")
    return "\n".join(out)


def _param_rows():
    out = []
    for n in MAIN:
        if n not in M: continue
        p, sd = M[n]["final_params"]["ekf"], M[n]["final_params"]["ekf_sd"]; lp = M[n]["final_params"]["lumped"]
        segs = M[n]["spec"]["segments"]; mt = segs[-1]["mult"]; ct = segs[-1]["coolant"]
        out.append(f"| {n} | {BATCH_NAMES[n]} | {f(mt, 2)} | {f(p[0], 2)} ± {f(1.96 * sd[0], 2)} | {f(p[1], 2)} ± {f(1.96 * sd[1], 2)} | "
                   f"{f(ct, 0)} | {f(p[2], 2)} ± {f(1.96 * sd[2], 2)} | {f(lp[0], 2)} |")
    return "\n".join(out)


if have:
    ev = [n for n in MAIN if M[n]["t_event"] is not None]; nev = [n for n in MAIN if M[n]["t_event"] is None]
    p1 = PR_["P1"]; p2 = PR_["P2"]; p3 = PR_["P3"]; p4 = PR_["P4"]; p5 = PR_["P5"]; ex = PR_["extra"]
    ratio = {n: sc(n) / best_base(n) for n in MAIN}
    ok_mix = [n for n in MAIN if n not in ("S1", "M1", "N0")]
    V.update(main_rows=_main_rows(), truth_rows=_truth_rows(), alarm_rows=_alarm_rows(), param_rows=_param_rows(),
             p1_n=str(p1["n_pass"]), p2_cov=pc(p2["coverage"]), p3_hit=pc(p3["hit"]) if p3["hit"] is not None else "–",
             p5_n=str(p5["n_pass"]), p4_fa=str(p4["false_alarms"]), n_ev=nw(len(ev)), n_nev=nw(len(nev)),
             ev_list=", ".join(ev), p1_fail=", ".join(n for n in MAIN if not p1["per_batch"][n]) or "none",
             verdict_p1="passed" if p1["passed"] else "failed", verdict_p2="passed" if p2["passed"] else "failed",
             verdict_p3="passed" if p3["passed"] else "failed", verdict_p4="passed" if p4["passed"] else "failed",
             verdict_p5="passed" if p5["passed"] else "failed", headline="holds" if PR_["headline_holds"] else "does not hold",
             ekf_lo=f(min(sc(n) for n in ok_mix), 2), ekf_hi=f(max(sc(n) for n in ok_mix), 2),
             pr_lo=f(min(sc(n, "probe") for n in ok_mix), 1), pr_hi=f(max(sc(n, "probe") for n in ok_mix), 1),
             cov_noQ=pc(ex["coverage_noQ"]), ekf_beats_lumped=str(ex["ekf_vs_lumped"]), ekf_beats_probe=str(ex["ekf_vs_probe"]),
             p1_noQ=str(ex["p1_noQ"]), p1_wt_noQ=str(ex["p1_wrongtau_noQ"]))
    for n in MAIN:
        s = M[n]["scores"]; t = M[n]["truth"]; p = M[n]["final_params"]["ekf"]
        V.update({f"{n}_ekf": f(s["ekf"]["rms"], 2), f"{n}_pr": f(s["probe"]["rms"], 1), f"{n}_bk": f(s["bulk"]["rms"], 1), f"{n}_ol": f(s["open_loop"]["rms"], 1),
                  f"{n}_lk": f(s["lumped_ekf"]["rms"], 1), f"{n}_cov": pc(s["ekf"]["coverage"]), f"{n}_band": f(s["ekf"]["band_mean"], 1),
                  f"{n}_wt": f(s["ekf_wrongtau"]["rms"], 2), f"{n}_wt0": f(s["ekf_wrongtau_noQ"]["rms"], 2), f"{n}_q0": f(s["ekf_noQ"]["rms"], 2),
                  f"{n}_under": f(s["ekf"]["worst_under"], 1), f"{n}_cell": f(t["T_max_peak"]), f"{n}_zone": f(t["hot_zone_peak"]), f"{n}_mean": f(t["T_mean_peak"]),
                  f"{n}_gap": f(t["cell_minus_zone_mean"]), f"{n}_gapx": f(t["cell_minus_zone_max"]), f"{n}_m": f(p[0], 2), f"{n}_u": f(p[1], 2), f"{n}_c": f(p[2], 2),
                  f"{n}_ev": mn(M[n]["t_event"]), f"{n}_ratio": f(ratio[n], 2), f"{n}_vcell": f(s.get("vs_cell", {}).get("ekf", 0) if False else M[n]["scores"]["vs_cell"]["ekf"], 1),
                  f"{n}_vcellp": f(M[n]["scores"]["vs_cell"]["probe"], 1), f"{n}_locrz": pc(s["ekf"].get("loc_rz") or 0), f"{n}_spread": f(t.get("sector_spread_mean") or 0, 2)})
        a = M[n]["alarms"]
        for k in ("ekf", "ekf_upper", "probe", "bulk", "lumped_ekf", "chen_local_minus_bulk"): V[f"{n}_a_{k}"] = mn(a.get(k))


BODY_T = r"""
## Introduction

**This paper is not a safety basis.** The twin it tests is a research estimator, compared with a simulated plant; no alarm threshold, operating limit or protection function follows from it, and no threshold from another chemistry is carried over. Before any graphene oxide scale-up, the heats of the actual recipe come from reaction calorimetry, with an accumulation and maximum-temperature assessment and a formal hazard review [@stoessel].

In the Hummers method, potassium permanganate is fed into graphite in concentrated sulfuric acid [@hummers, @dreyer]. The companion CFD paper of this journal found that, in an anchor-stirred reactor of 10 L and more, warm liquid from a surface feed lingers near the surface, and that this hot spot, not the jacket balance, set the fastest feed in its what-if runs [@gocfd]; its heats came from Lakhe et al.'s calorimetry [@lakhe] and failed part of a check against the one published trace of a full recipe [@le]. A plant reactor has one thermocouple, usually in a dip pipe away from the feed, and the jacket temperatures. Can those signals, combined with a model built from the same CFD (a digital twin, as the term is used here), tell the operator how hot the hottest part of the batch is?

The pieces exist separately. Extended Kalman filters have estimated the heat of reaction and the jacket coefficient for two decades [@kramer, @li27], but for well-mixed reactors. CFD has located hot spots in stirred reactors before a runaway [@rudniak, @milewska], the divergence criterion detects runaway online [@bosch], and CFD-based compartment models follow a hot spot through a runaway [@liu22, @liu23] or are built from tracer statistics [@klunker], all offline. Kalman filters have estimated an unmeasured hot spot from simulated sensors in a packed bed [@yoshida], and sensor placement for estimation is an old problem [@harris, @serpas]. For runaway warning in stirred reactors, CFD showed that no single thermocouple position suits every fault [@rizzotto], three probes at different heights gave early warning when stirring stopped [@ampelli], local temperature differences have been proposed [@chen26], and dense sensing has mapped moving hot spots in a tubular reactor [@klippert]. We found no test of how reliably a measurement-corrected model derived from CFD recovers the size and place of an unmeasured peak in a stirred graphite oxidation reactor, and when the signals cannot tell a heat fault from a mixing or cooling fault. That question, not the method, is the contribution.

The test is done on a virtual plant (Figure 1): the CFD of the companion paper, run as a batch with a jacket, a thermocouple and faults, plays the real reactor. The twin sees only what a plant would measure and is scored against the CFD at cells the filter never sees. The pass rule was set beforehand (Section 2.6), but the working files cannot prove the order, so it is not an audited pre-registration. The twin's model was not: the 24-zone model planned first failed a structural check, and its replacement was chosen on development runs (Section 3.2).

## Method

### 2.1 The virtual plant

The reactor is the 100 L vessel of the companion paper: an unbaffled, flat-bottomed cylinder with T = H = <<T>> m and a two-arm anchor of 0.9T, turning at <<rpmA>> rpm (anchor tip speed as in the lab reactor of that paper) [@gocfd]. Three frozen flows are used (Table 1): the slurry at 50 cP and at 200 cP at <<rpmA>> rpm, solved there with OpenFOAM v1912 and the k–ω SST model [@openfoam, @menter], and a new flow at 200 cP and <<rpmS>> rpm (Re <<reS>>), solved laminar for this paper [@i24] (run in time and averaged over four revolutions after four, as the steady solver did not settle; the mapped face fluxes balance in every cell to a relative <<divS>>). Temperature and undissolved permanganate are carried on the frozen flow by the companion paper's finite-volume solver on all <<cells>> cells, with a time step of about <<dtA>> ms. Permanganate enters a lab-fixed zone near the surface at r = 0.30T and dissolves first order with an assumed time constant τ = 60 s (not reported in the calorimetry), releasing ΔH = <<dh>> kJ/mol [@lakhe] times a heat multiplier m. Density and heat capacity are those of 96% acid [@craig].

Four things were added. The jacket is a well-mixed water volume (holdup heat capacity <i>C</i><sub>j</sub> = <<Mj>> kJ/K) with a coolant capacity rate Ẇ = <<mccp>> W/K scaled by a coolant factor κ (1 nominal, 0 when the coolant stops), Eq. (1). A batch runs in segments, each with its own flow, heat multiplier, feed and coolant. Lab-fixed probes are sampled at the angle θ − Ωt in the frame turning with the anchor. And the temperature is averaged in the lab frame every 5 s into twelve 30° sectors of every ring of cells, which is how the truth is scored.

TEX C_j \frac{dT_j}{dt} = \sum_{\text{wall cells}} U A_c \,(T_c - T_j) + \kappa\,\dot W\,(T_{\text{in}} - T_j), \qquad T_{\text{out}} = T_j

The charge is Lakhe's recipe scaled to 100 L, <<load>> g of KMnO₄ per litre (<<ntot>> mol, <<kg>> kg), fed at a steady rate from 10 °C with coolant at 5 °C. Ten batches were run (Table 2): nominal; the feed heat multiplied by 3.78, 6.16 and 11.11; two 15-minute feeds; a heat step, a coolant loss, and the slurry thickening from 50 to 200 cP (an accelerated version of the thickening seen over an hour [@park17]), each at 10 minutes; and the stirrer slowing from <<rpmA>> to <<rpmS>> rpm in a 200 cP slurry. The multipliers are stress-test fault sizes borrowed from the companion paper, where they are the multiples of Lakhe's 129 kJ/mol hold-step heat implied by the published trace [@gocfd]; for the feed heat they have no such support. A planned nominal 10 L batch was dropped for computing time; one 10 L batch was run (Section 3.9).

TABLE The three frozen flows of the 100 L vessel. U is the overall jacket coefficient of the companion paper: the anchor correlation of Uhl and Voznick as given in Perry's handbook [@perry], in series with assumed wall and jacket-side resistances [@jpost].
| Flow | Speed (rpm) | Viscosity (cP) | Re | Model | U (W/m²·K) | Used in |
| A | <<rpmA>> | 50 | <<reA>> | k–ω SST | <<uA>> | all batches until a mixing fault; the twin at <<rpmA>> rpm |
| B | <<rpmA>> | 200 | <<reB>> | k–ω SST | <<uB>> | M1 after 10 min; S1 before 10 min |
| C (new) | <<rpmS>> | 200 | <<reS>> | laminar | <<uS>> | S1 after 10 min; the twin at <<rpmS>> rpm |

FIG fig1-concept || The test. A virtual plant, the CFD of the 100 L anchor reactor run as a batch with a jacket, feeds permanganate and suffers faults. The twin sees what a plant measures: one thermocouple, the jacket inlet and outlet temperatures, the feed rate and the stirrer speed. A ring model built from the same CFD and an extended Kalman filter estimate the hottest zone and three fault factors, which are scored against the CFD. || A diagram. On the left a section of a jacketed vessel with an anchor, a feed arrow near the surface, a thermocouple dipping to mid-depth and a warm layer near the surface marked hidden hot spot. Arrows carry four signals to two boxes, a ring model from the CFD and an extended Kalman filter, which give three outputs: the hottest-zone temperature with a band, where the hot region is, and the heat, UA and coolant factors. ||

### 2.2 What the twin is told

The thermocouple sits at r = 0.25T, half depth, 180° round from the feed; it reads its own position through a first-order lag of <<taup>> s with noise of standard deviation <<noise>> K. The jacket outlet is read with the same noise; the coolant inlet (5 °C), the feed rate and the stirrer speed are known. The twin is not told the heat, the jacket coefficient, the coolant flow or the viscosity: these are the faults it must find. Thirty-six positions, including the main one, were recorded for the layout study.

### 2.3 The twin's model

The twin needs a model fast enough to run beside the plant: a compartment model of well-mixed zones joined by flows from the CFD [@liu22, @liu23], fixed in the lab while the flow turns with the anchor. Four constructions were tried (Section 3.2): 24 lab-frame zones (two radial, three axial, four 90° sectors) joined by revolution-averaged face flows; the same zones with a tracer transfer matrix read 1.5 or 4.5 s after release, a Markov-state model [@klunker]; 32 zones aligned with where heat collected in a separate run; and rings, every radial and axial cell row averaged round the vessel. For rings, the flow through a ring boundary is the net flow averaged over a revolution plus the swinging part of the flow, scaled by how far a parcel travels in one anchor passage compared with half the distance between ring centres (a choice: a parcel must cross the boundary and reach the next ring's centre to mix there).

The choice between them was made on three development batches that are never scored (Table 3: one on each flow, with the heat known), by the lowest error of the hottest of 24 zones run without correction, among models of at most 300 zones so that the filter stays fast. The chosen model has 280 rings, 7 radial by 40 axial, with the excursion rule above, Eq. (2). Its transport over one step of Δt = 2 s is a matrix exponential, computed once per flow [@moler]; the sources and the jacket follow it.

TEX \begin{aligned} \mathbf{T}^* &= e^{\mathbf{L}\Delta t}\,\mathbf{T}_k, \quad \mathbf{s}^* = e^{\mathbf{L}\Delta t}\,\mathbf{s}_k \\ T_{i,k+1} &= T_i^* + \Delta t\left[\frac{m\,\Delta H}{\rho c_p \tau}\,s_i^* - u\,\frac{U A_i}{\rho c_p V_i}\,(T_i^* - T_j)\right] \\ s_{i,k+1} &= \max\!\left(0,\; s_i^* + \Delta t\left[\frac{F f_i}{V_i} - \frac{s_i^*}{\tau}\right]\right) \\ C_j\,T_{j,k+1} &= C_j T_j + \Delta t\left[\textstyle\sum_i u\,U A_i\,(T_i^* - T_j) + \kappa\,\dot W\,(T_{\text{in}} - T_j)\right] \end{aligned}

<b>L</b> holds the ring-to-ring flows, <i>f</i><sub>i</sub> the share of the feed zone in ring <i>i</i>, <i>V</i><sub>i</sub> and <i>A</i><sub>i</sub> its volume and cooled area, and m, u and κ the unknown multipliers on the heat, the jacket coefficient and the coolant flow (the plant's own fault structure, Section 5). The undissolved permanganate s depends only on the known feed, so it is carried, not estimated. The twin switches between ring models for flow A (<<rpmA>> rpm) and flow C (<<rpmS>> rpm) on the measured speed; it has no model of a thicker slurry, as it cannot see the viscosity.

### 2.4 The filter

An extended Kalman filter [@kalman] estimates the 280 ring temperatures, the jacket temperature, the lagged thermocouple reading and the three multipliers, 285 states, every 2 s, from the thermocouple and the jacket outlet. The multipliers are random walks. The measurement noises (thermocouple <<noise>> K plus 0.5 K for the difference between a point and its ring) and the lag were in the written design; the process noises were set in code before the scored study of the final twin (twin.py had been edited after the first, failed test on S1) but not written down: 0.05 K/√s on each ring, 0.01, 0.002 and 0.01 per √s on m, u and κ, with initial m of 1 ± 3 (chosen knowing the fault sizes) and u and κ of 1 ± 0.3. The estimate is mapped onto the 24 zones by volume; the hottest, with a 95% band from the covariance, is the twin's answer. With two outputs the rings are not observed one by one: in effect the filter observes the three multipliers and the model spreads them over the rings [@harris, @serpas].

### 2.5 What the twin is compared with

Three baselines are named in the rule: the thermocouple, read as the hottest temperature; a batch balance, the companion paper's well-mixed model with the nominal heat and jacket [@gocfd]; and the ring model without correction. A fourth, reported but not in the rule, is a well-mixed filter that estimates the same three multipliers, the calorimetric estimator of the literature [@kramer]. For alarms, each method's estimate is compared with 55 °C, the companion paper's what-if line, used here only as a scoring label; a second thermocouple near the feed, alarming when it reads 2 K above the main one, stands for a local-minus-bulk warning [@chen26].

### 2.6 Scoring and the rule set beforehand

The target is the temperature of the hottest of the 24 lab-frame zones, from the CFD, every 5 s from 2 minutes on; the hottest single cell is reported beside it. An event is the hottest cell passing 55 °C. The rule, set beforehand (Section 1), with nothing fitted to the scored batches:

- **P1, accuracy:** the twin's RMS error is at most half that of the best of the three baselines in at least 8 of the 10 batches.
- **P2, honesty of the band:** the 95% band contains the true value in at least 80% of all scored samples.
- **P3, place:** the twin's hottest zone is in the same 90° sector and the same third of the depth as the true one in at least 70% of the samples in which the hottest zone is more than 1 K above the mean.
- **P4, alarms:** in every event batch the twin's alarm comes no later than the thermocouple's and the batch balance's, and over 20 noise seeds of the non-event batches the twin raises at most one false alarm in all (scored with the rule's code, written before the results: an event batch in which the twin never alarms fails).
- **P5, wrong kinetics:** with the dissolution time constant set to 10 s instead of 60 s, P1 still holds in at least 6 batches.

The claim that one thermocouple can find the hidden hot spot holds only if P1 to P4 all pass.

## Results

### 3.1 What the virtual plant does

Figure 2 and Table 2 show the batches. With the 50 cP slurry at <<rpmA>> rpm the batch stays close to well mixed: in the nominal batch the hottest cell peaks <<N0_gap>> K above the hottest zone on average, and the hottest zone is within a kelvin of the mean. More heat raises everything together: with eleven times the heat the mean peaks at <<H3_mean>> °C and the hottest cell at <<H3_cell>> °C. In the 200 cP slurry at <<rpmS>> rpm the picture changes: a hot layer forms under the surface, the hottest zone peaks at <<S1_zone>> °C against a mean of <<S1_mean>> °C, and the hottest cell is <<S1_gap>> K above the hottest zone on average. The swirl makes the lab-frame field nearly the same in every sector at a given radius and depth. The events (hottest cell above 55 °C) happen in <<n_ev>> batches: <<ev_list>>.

TABLE The ten batches in the virtual plant: peak volume-mean, hottest-zone (of 24) and hottest-cell temperatures, the mean gap between the hottest cell and the hottest zone, and when the hottest cell passed 55 °C.
| Batch | Fault | Mean peak (°C) | Hottest zone peak (°C) | Hottest cell peak (°C) | Cell above zone, mean (K) | Event | Jacket outlet peak (°C) |
<<truth_rows>>

FIG fig2-truth || The ten batches in the virtual plant: the hottest cell, the hottest of the 24 zones, the volume mean and the thermocouple. Dashed: 55 °C, the scoring line; dotted red: the moment the hottest cell passes it. || Ten small charts of temperature against time. In the 50 cP batches all four curves rise together during the feed and fall after it, the thermocouple close to the mean and the hottest cell a little above. With more heat the curves rise higher and cross the dashed line in the eleven-times batch. In the last chart, where the stirrer slows in a thick slurry, the hottest cell and hottest zone pull far above the mean and the thermocouple. ||

### 3.2 Building the model: coarse zones mix too fast

Run without correction and with the heat known, the 24-zone model built from the face flows missed the hottest zone by <<dev_z24f>> K RMS on average over the development batches, and by <<dev_d2_z24f>> K in the thick, slowly stirred one (D2), where the CFD put <<d2_strat_t>> K between the hottest and coldest zone at the end of the feed, the face-flow 24-zone model <<d2_strat_z>> K and the 24-zone model with the 1.5 s tracer matrix (Figure 3b) <<d2_strat_zt>> K (Table 3, Figure 3). The tracer matrix helped (<<dev_z24t>> K at 1.5 s, <<dev_z24t45>> K at 4.5 s), as did zones aligned with the heat (<<dev_band>> K), but every coarse model mixed heat out of the surface layer too fast: liquid that crosses a boundary and comes straight back counts as mixed into the whole zone. Rings at the grid's resolution did much better: 560 rings <<dev_r560>> K, 280 rings (two radial cells each) <<dev_r280>> K. Why the coarser beat the finer (on D1 <<dev_r280_d1>> against <<dev_r560_d1>> K) is unexplained; the merging may offset the excursion rule's error, or it is noise in a choice among twelve variants on three batches. Halving the axial resolution brought the error back to <<dev_r280z>> K. The 280-ring model (<<dev_d2_r280>> K on D2) was chosen by the rule of Section 2.3. Nothing was fitted to the scored batches, but the choice followed a failed first test of the 24-zone filter on scored batch S1; the development batches share the scored batches' three flows; the files cannot show that the rule predates the D2 and D3 results; and scored runs began before D1 was scored (D1 confirmed the choice).

TABLE Model development: RMS error of the hottest of 24 zones (K) for each construction run without correction, with the true heat, on the three development batches (never scored).
| Construction | Zones | D1: 40 rpm, 50 cP | D2: 20 rpm, 200 cP | D3: 40 rpm, 200 cP | Mean |
<<dev_rows>>

FIG fig3-construction || Building the twin's model. (a) Error of the hottest zone for each construction run without correction with the true heat, on the three development batches. (b) Zone means at the end of the feed in the thick, slowly stirred development batch: the CFD, the 24-zone model with the 1.5 s tracer matrix, and the 280-ring model. || A bar chart in which the 24-zone and 32-band models have errors of several kelvin, largest for the slowly stirred batch, while the ring models with full axial resolution are below a few kelvin. Three small maps of the vessel's half-section show the CFD with a hot top third, the 24-zone model almost uniform, and the ring model close to the CFD. ||

### 3.3 The twin against the truth

Table 4 and Figure 4 give the result, and Figure 5 shows it live. In the batches at <<rpmA>> rpm and 50 cP, with any heat, feed time or coolant loss, the twin's hottest-zone error was <<ekf_lo>> to <<ekf_hi>> K RMS, against <<pr_lo>> to <<pr_hi>> K for the thermocouple; the batch balance and the uncorrected model, which do not know the heat, were off by up to tens of kelvin. <<thick_para>> Over all ten batches the twin beat the thermocouple in <<ekf_beats_probe>> and the well-mixed filter in <<ekf_beats_lumped>>.

TABLE The twin against the truth: RMS error of the hottest-zone temperature from 2 minutes on (K), and the share of samples in which the twin's 95% band contained the truth. P1 needs the ratio to the best of the thermocouple, the batch balance and the uncorrected ring model to be at most 0.5.
| Batch | Fault | Twin | Thermocouple | Batch balance | Uncorrected rings | Well-mixed filter | Ratio to best | P1 | Band covers |
<<main_rows>>

FIG fig4-estimates || The twin's estimate of the hottest zone, with its 95% band, against the truth, the thermocouple, the batch balance and the well-mixed filter, for six batches. || Six charts of temperature against time. In the first four the twin's line lies on the true hottest-zone line while the thermocouple runs a few degrees below and the batch balance far below. In the thickening and slowed-stirrer batches the true hottest zone climbs away from the twin, whose narrow band does not reach it, though the twin stays above the thermocouple. ||

FIG fig5-live || The virtual plant and the twin, live. Pick a batch: the section through the 100 L reactor, averaged round the vessel, shows the CFD on the left and the twin's estimate on the right, with tracers moving with the solved flow in the section; beside it, the true hottest cell and hottest zone, the twin's estimate with its band and the thermocouple, against time. Compare all shows the six batches together, with the twin's error. The figure cycles through the batches and keeps animating when one is picked; the printed figure shows the 15-minute feed with six times the heat. || A live figure. In print: three half-sections of the vessel at a third of the feed, the end of the feed and the end of the batch, the CFD on the left half and the twin on the right, nearly the same colour; beside them a chart in which the twin's estimate follows the true hottest zone and the thermocouple runs below it. ||

### 3.4 The rule

Table 5 sets the results against the rule. P1 <<verdict_p1>>: the twin met it in <<p1_n>> of 10 batches (not in <<p1_fail>>). P2 <<verdict_p2>>: the band contained the truth in <<p2_cov>> of the samples. P3 <<verdict_p3>>: the twin's hottest zone was in the right sector and depth third in <<p3_hit>> of the samples. P4 <<verdict_p4>>: <<p4_why>>. P5 <<verdict_p5>> (<<p5_n>> of 10). By the rule set beforehand, the claim that one thermocouple can find the hidden hot spot <<headline>>. <<rule_para>>

TABLE The rule set beforehand, and the result.
| Criterion | Needed | Result | Verdict |
| P1 accuracy | twin RMS ≤ 0.5 × best baseline in ≥ 8 of 10 batches | <<p1_n>> of 10 | <<verdict_p1>> |
| P2 band | 95% band covers the truth in ≥ 80% of samples | <<p2_cov>> | <<verdict_p2>> |
| P3 place | same 90° sector and depth third in ≥ 70% of samples | <<p3_hit>> | <<verdict_p3>> |
| P4 alarms | twin no later than thermocouple and batch balance in every event batch; ≤ 1 false alarm in 20 seeds of the non-event batches | <<p4_result>> | <<verdict_p4>> |
| P5 wrong kinetics | P1 in ≥ 6 of 10 with τ = 10 s | <<p5_n>> of 10 | <<verdict_p5>> |

### 3.5 Alarms

<<alarm_para>>

TABLE Alarm lead times before the hottest cell passed 55 °C (minutes; negative: after it) in the event batches, for each method's estimate crossing 55 °C.
| Batch | Fault | Event at | Twin | Twin upper bound | Thermocouple | Batch balance | Well-mixed filter |
<<alarm_rows>>

FIG fig6-alarms || When each method crosses 55 °C, against the moment the hottest cell in the CFD passes it (red bar), in the event batches. || A timeline for each event batch with a red bar for the true event and coloured dots for the alarms of the twin, its upper bound, the thermocouple, the batch balance, the well-mixed filter and the two-probe difference. ||

### 3.6 Can the twin tell the faults apart?

<<ident_para>>

TABLE What the filter concludes at the end of each batch: the multipliers on the heat, the jacket coefficient (UA) and the coolant flow, with 95% bands, against the true heat and coolant. The true UA multiplier is 1 at 50 cP; a thicker slurry or slower stirring lowers the true jacket coefficient.
| Batch | Fault | True heat | Twin heat m | Twin UA u | True coolant | Twin coolant κ | Well-mixed filter heat |
<<param_rows>>

FIG fig7-faults || What the filter concludes as each batch goes on: the heat, UA and coolant multipliers with their 95% bands, for six batches. || Three charts against time. The heat multiplier climbs within minutes to about 11 in the eleven-times batch and steps up after ten minutes in the heat-step batch; in the coolant-loss batch the coolant multiplier falls towards zero while the heat stays near 3.8; in the thickening batch the UA multiplier falls while the heat stays near 6; in the slowed-stirrer batch the heat settles below the true 6.16 and UA and coolant drop below 1. ||

### 3.7 What the filter needs

<<robust_para>>

FIG fig8-robustness || (a) RMS error of the hottest zone for the twin as set, without model-error noise, with the wrong dissolution time constant with and without model-error noise, and for the thermocouple and the well-mixed filter (log scale). (b) The twin with sensor trouble: as set, with the thermocouple drifting 1 K per hour, with it lost at 15 min, and in S1 with the twin ignoring the speed change. || (a) A bar chart, one group per batch, showing the twin's bars an order of magnitude below the thermocouple's in the 50 cP batches, and the bars of all methods several kelvin high in the thickening and slowed-stirrer batches. (b) A smaller bar chart in which drift and loss change the twin's error by a few tenths of a kelvin in the thin-slurry batches, losing the thermocouple nearly doubles it in M1, and ignoring the speed change in S1 more than doubles it. ||

### 3.8 Where the thermocouple goes

<<layout_para>>

FIG fig9-layout || Twin error (RMS of the hottest zone, K; larger markers, larger error; values printed for the positions 180° from the feed) for each of the 36 candidate thermocouple positions, by radius, depth and angle from the feed, in three batches. Red ring: the main position. || Three scatter charts of probe depth against probe radius, with markers for four angles. Errors are small and similar everywhere in the six-times fast-feed batch; in the thickening and slowed-stirrer batches the probes near the surface have the smallest errors. ||

### 3.9 The 10 L vessel and the cost of running the twin

<<tenl_para>> <<runtime_para>>

## What It Means for the Plant

<<practice_para>>

## Limits of the Study

- **Simulated plant, shared model (an inverse crime).** The twin shares almost everything with its truth: the frozen flows; the fault structure (m multiplies the feed heat exactly as the plant's fault does; κ is the plant's coolant factor); properties and ΔH; the jacket; the feed zone; the dissolution model and τ; the start; and the thermocouple's lag and noise. Where these hold, its accuracy is an upper bound. Every test of a wrong model (thickened slurry, the start of S1, wrong dissolution time, 10 L) gave a biased estimate and an overconfident band. Real faults also change density, foaming, solids and gas.
- **Frozen flow.** Flows are fixed and time-averaged: no temperature effect on viscosity, no buoyancy, as in the companion paper [@gocfd].
- **Heats.** The multipliers are stress-test fault sizes, not values the calibration supports for the feed heat.
- **Mesh.** The hot spot did not converge with the mesh in the companion paper; the hottest cell is a medium-mesh value, probably low.
- **Sensors and vessel.** One thermocouple position, simple sensor faults, no coolant flow meter; all scored batches at 100 L, with one 10 L check.
- **Rule and timing.** The rule and design were kept in working files without a hash or commit; their order cannot be proven, and the process noises were set in code.

## Conclusions

<<concl_para>>

## Appendix: The Twin

CODE appendix || The twin (Python 3 with numpy): reads one thermocouple, the jacket inlet and outlet temperatures, the feed rate and the stirrer speed, and estimates the hottest of 24 zones with a 95% band and the heat, UA and coolant factors, from the 280-ring models in twin_models.npz. Research estimator for the paper's 100 L vessel; not a safety basis.
"""


# ---- paragraphs that depend on the runs -----------------------------------------------------------------------------------
def _thick():
    s = []
    for n in ("M1", "S1"):
        if n not in M: continue
        cv = M[n]["scores"]["ekf"]["coverage"]
        s.append(f"{n} ({BATCH_NAMES[n]}): {V[n + '_ekf']} K against {V[n + '_pr']} K for the thermocouple, but the band " +
                 ("never covered the truth" if cv < 0.005 else f"covered the truth in only {V[n + '_cov']} of the samples"))
    return ("Where the mixing changed the twin did worse. " + "; ".join(s) + ". In both the true hot region is a layer under the surface that the "
            "thermocouple at half depth hardly feels; the twin raises its estimate above the thermocouple's reading, but not far enough, "
            "and its narrow band says it is sure.") if s else ""


def _rule():
    if not have: return ""
    L_ = PR_["location"]; C_ = PR_["coverage"]; lb = L_["per_batch"]
    sp = [M[n]["truth"].get("sector_spread_mean") for n in MAIN if M[n]["truth"].get("sector_spread_mean") is not None]
    thin = [n for n in MAIN if n not in ("N0", "M1", "S1")]
    out = [f"P3's sector part is chance: the rings have no sectors, so ties go to the feed sector, while the CFD's four sectors differ by "
           f"only {f(min(sp), 2)} to {f(max(sp), 2)} K on average. Nor did the twin locate the hot region otherwise. The hottest zone was in "
           f"the top third in every sample, so the depth carries no information; on radius and depth together the twin was right in "
           f"{pc(L_['twin_rz_pooled'])} of samples, a constant guess (outer zone, top third) in {pc(L_['const_pooled'])}. In the thin-slurry "
           f"batches the twin put the hottest zone at the inner, feed radius {pc(min(lb[n]['twin_inner_share'] for n in thin))} to "
           f"{pc(max(lb[n]['twin_inner_share'] for n in thin))} of the time, where the CFD's was mostly by the anchor arms, a fraction of a "
           f"kelvin apart: the ring model keeps the fed heat near the feed radius a little too long. In M1 and S1 it beat the constant guess "
           f"({pc(lb['M1']['twin_rz'])} and {pc(lb['S1']['twin_rz'])} against {pc(lb['M1']['const_outer_top'])} and {pc(lb['S1']['const_outer_top'])})."]
    out.append(f"P2 failed twice over. Where the model is wrong the band is far too narrow (about ±{V.get('S1_band', '–')} K in S1 against "
               f"errors of several kelvin; coverage {pc(C_['per_batch']['M1'])} in M1, {pc(C_['per_batch']['S1'])} in S1), and even where it is "
               f"nearly exact the band missed during fast changes ({pc(C_['per_batch']['H3'])} in H3, {pc(C_['per_batch']['F2'])} in F2, "
               f"{pc(C_['per_batch']['HS'])} in HS). Without M1 and S1 the pooled coverage would have been {pc(C_['pooled_without_M1_S1'])}; with "
               f"the wrong dissolution time it was {pc(min(C_['wrongtau'].values()))}–{pc(max(C_['wrongtau'].values()))}.")
    return " ".join(out)


def _p4_why():
    t = M["M1"]["truth"]
    return (f"in M1 the twin never crossed 55 °C although the hottest cell did, but the true hottest zone peaked at {f(t['hot_zone_peak'])} °C, "
            f"so even a perfect zone estimator would not have alarmed: P4 fails through the rule's mismatch between a zone target and a cell "
            f"event. The baselines never alarmed in M1 either; under the plain reading P4 would turn on the false alarms alone, but the coded "
            f"reading, written before the results, fails a twin that never alarms. S1 passes formally although the twin alarmed "
            f"{f((M['S1']['alarms']['ekf'] - M['S1']['t_event']) / 60)} min late, because neither baseline alarmed; in every event batch the "
            f"twin's alarm came after the event")


def _p4_result():
    if not have: return "–"
    p4 = PR_["P4"]; per = p4["per_event"]
    ok = sum(per.values()); return (f"{ok} of {len(per)} event batches; {p4['false_alarms']} false alarm" + ("s" if p4["false_alarms"] != 1 else "") +
                                    f" in {p4['seeds']} seeds" + ("" if p4["false_alarm_done"] else " (seeds not complete)"))


def _alarm():
    if not have: return ""
    ev = [n for n in MAIN if M[n]["t_event"] is not None]; parts = []
    for n in ev:
        a = M[n]["alarms"]; te = M[n]["t_event"]
        def lead(k):
            x = a.get(k)
            if x is None: return "never crossed"
            d = (te - x) / 60; return f"crossed {abs(d):.1f} min {'before' if d >= 0 else 'after'}"
        parts.append(f"{n} {lead('ekf')} (thermocouple: {lead('probe')})")
    fa = RES.get("alarms") or {}
    nev = [n for n in MAIN if M[n]["t_event"] is None and n in fa]
    fa_s = (f" Over {PR_['P4']['seeds']} noise seeds of the {nw(len(nev))} batches without an event, the twin raised {PR_['P4']['false_alarms']} false "
            f"alarm{'s' if PR_['P4']['false_alarms'] != 1 else ''}, its upper bound {sum(fa[n]['ekf_upper'] for n in nev)}, the thermocouple "
            f"{sum(fa[n]['probe'] for n in nev)}, and the two-probe difference in {sum(fa[n]['chen'] for n in nev)} of {PR_['P4']['seeds'] * len(nev)} runs." if nev else "")
    chen = [n for n in ev if M[n]["alarms"].get("chen_local_minus_bulk") is not None]
    ch = (" The two-probe difference fired within minutes in every batch with more than the nominal heat, because the probe near the feed "
          "sees each addition first, so it carries no information here." if chen and all(M[n]["alarms"]["chen_local_minus_bulk"] < 300 for n in chen) else "")
    hmax = max(M[n]["truth"]["hot_zone_peak"] for n in nev) if nev else None
    pw = (f" That test has no power: those batches' hottest zone peaked at {f(hmax)} °C at most, {f(55 - hmax)} K below the line." if hmax else "")
    return ("Table 6 and Figure 6 time each alarm from the moment the hottest cell passed 55 °C. The twin's estimate: " + "; ".join(parts) +
            "; the batch balance never crossed." + fa_s + pw + ch + " The line is a scoring label, not an alarm setting; because the twin "
            "estimates a zone mean and the event is a single cell, its alarm lags by the gap between them.")


def _true_u(n):
    """the UA multiplier the twin should find at the end of batch n: true U over the U of the twin's model at that speed"""
    sg = M[n]["spec"]["segments"][-1]; Ut = FL[sg["flow"]]["U"]
    tw = "v100_20rpm_200cP" if "20rpm" in sg["flow"] else "v100_40rpm_50cP"
    return Ut / FL[tw]["U"]


def _ident():
    if not have: return ""
    def rel(n): return M[n]["final_params"]["ekf"][0] / M[n]["spec"]["segments"][-1]["mult"] - 1
    s = (f"The multipliers say what the filter thinks happened (Table 7, Figure 7). With the heat wrong from the start it found it: {V['H1_m']}, {V['H2_m']} and "
         f"{V['H3_m']} against 3.78, 6.16 and 11.11, and {V['HS_m']} after the heat step (true 6.16), taking minutes to get there, which is "
         f"where its band missed. When the coolant stopped (C1) it lowered the "
         f"coolant multiplier κ to {V['C1_c']} (κ is not clipped at zero, so this is zero within its band) and kept the heat at {V['C1_m']} (true 3.78): the jacket outlet, which rises when the coolant stops but "
         f"falls when the heat drops, separates the two. ")
    um, us = _true_u("M1"), _true_u("S1")
    s += (f"When the slurry thickened (M1) the true jacket coefficient fell by the factor {f(um, 2)}; the twin found UA {V['M1_u']} and heat "
          f"{V['M1_m']} ({pc(rel('M1'))} from 6.16), reading the jacket change correctly, but its 50 cP ring model still underestimated the "
          f"hottest zone. In S1 it switched to its {V['rpmS']} rpm model, whose jacket coefficient is already right (true multiplier "
          f"{f(us, 2)}), yet ended with heat {V['S1_m']} ({pc(rel('S1'))}), UA {V['S1_u']} and κ {V['S1_c']}: in the first ten minutes, in a 200 cP "
          f"slurry its model could not describe, it had lowered UA to about 0.6 and κ to about 0.8 (true 0.76 and 1), and after the switch the "
          f"heat fell to about 5 and κ to about 0.6. "
          f"From one thermocouple and the jacket, heat and cooling faults were told apart (on the evidence of one coolant-loss batch); a mixing change was seen as a change in the jacket "
          f"coefficient when the twin's flow was still roughly right, and misread as less heat when it was not.")
    return s


def _robust():
    if not have: return ""
    sen = RES.get("sensor") or {}
    s = (f"Figure 8 shows what the filter needs. The model-error noise had almost no effect (P1 in {V['p1_noQ']} batches without it; coverage {V['cov_noQ']} against "
         f"{V['p2_cov']}): it was too small to represent the model-form error seen in M1, S1 and with the wrong kinetics. With the dissolution time "
         f"constant wrong by a factor of six (10 s against 60 s), the error grew to {V['H3_wt']} K in H3 and {V['F1_wt']} K in F1, but stayed below the "
         f"thermocouple's in every batch; P5 nonetheless {V['verdict_p5']} ({V['p5_n']} of 10; without model-error noise, {V['p1_wt_noQ']}). In the two "
         f"mixing-fault batches the wrong, faster dissolution lowered the error ({V['M1_wt']} K in M1, {V['S1_wt']} K in S1): it puts the heat "
         f"nearer the surface, offsetting a model that mixes the surface layer down too fast, two errors cancelling. Its band, though, covered the truth in only "
         f"{pc(min(PR_['coverage']['wrongtau'].values()))} to {pc(max(PR_['coverage']['wrongtau'].values()))} of samples. ")
    ok = {n: d for n, d in sen.items() if isinstance(d, dict) and "ok" in d}
    if ok:
        thin = [n for n in ok if n not in ("M1", "S1")]
        dd = [ok[n][k]["rms"] - ok[n]["ok"]["rms"] for n in thin for k in ("drift", "loss900")]
        s += (f"With sensor trouble (Figure 8b), a thermocouple drifting 1 K per hour or lost at 15 min added {f(min(dd), 2)} to "
              f"{f(max(dd), 2)} K in the thin-slurry batches; losing it raised M1's error from {f(ok['M1']['ok']['rms'], 2)} to "
              f"{f(ok['M1']['loss900']['rms'], 2)} K, and a twin ignoring the speed change in S1 erred by {f(ok['S1']['noswitch']['rms'], 2)} K.")
    return s


def _layout():
    L = RES.get("layout")
    if not L: return "The layout study has not run."
    out = []
    def name(k):
        r, z, th = eval(k); return f"r = {r:g}T at {z:g}H, {th}° from the feed"
    for b in LAYOUT_BATCHES:
        if b not in L: continue
        one = L[b]["one"]; best = min(one, key=lambda k: one[k]["rms"]); worst = max(one, key=lambda k: one[k]["rms"])
        mk = str(tuple(S["main_probe"])); main = one[mk]["rms"] if mk in one else None
        t = (f"in {b} the best position was {name(best)} ({f(one[best]['rms'], 2)} K, band covering "
             f"{pc(one[best]['coverage'])}), the worst {name(worst)} ({f(one[worst]['rms'], 2)} K), the main one {f(main, 2)} K")
        two = L[b].get("two") or {}
        if two:
            b2 = min(two, key=lambda k: two[k]["rms"])
            t += f"; adding a second at {name(b2)} gave {f(two[b2]['rms'], 2)} K"
        out.append(t)
    return ("Holding the filter fixed and moving the thermocouple (Figure 9): " + "; ".join(out) + ". Depth matters more than angle: a thermocouple near the surface, between "
            "the shaft and the anchor arms, sits where the heat collects, and cut the twin's error several-fold in the mixing-fault batches. Rizzotto et al. likewise found no single position best for every "
            "fault [@rizzotto]. The positions were compared on the scored batches, so the best one "
            "is a finding to test, not a tuned result.")


def _tenl():
    T = RES.get("tenl") or []
    if not T: return "The 10 L check has not run."
    s = []
    for t in T:
        sc_ = t["scores"]; s.append(f"{t['name']} ({BATCH_NAMES.get(t['name'], '')}): twin {f(sc_['ekf']['rms'], 2)} K against {f(sc_['probe']['rms'], 2)} K for "
                                     f"the thermocouple, but reading {f(sc_['ekf']['bias'], 2)} K high on average with a band of about ±{f(sc_['ekf']['band_mean'], 2)} K, "
                                     f"so the band covered the truth in only {pc(sc_['ekf']['coverage'])} of samples")
    return "The same twin built for the 10 L vessel of the companion paper (86 rpm, 50 cP): " + "; ".join(s) + "."


def _runtime():
    R = RES.get("runtime")
    if not R: return ""
    return (f"Each 2-s update of the 280-ring filter took {f(R['ring2x1']['ms_per_update'], 1)} ms on one core of the cloud machine used "
            f"({R['ring2x1']['n_states']} states), against {f(R['z24']['ms_per_update'], 2)} ms for 24 zones and {f(R['z1']['ms_per_update'], 2)} ms for the "
            f"well-mixed filter. That is well inside the 2-s step on a PC beside the control system; a PLC cycle is another matter, because the "
            f"filter multiplies dense 285 × 285 matrices, and the model would need to be reduced, or run on an edge PC that writes its estimate back.")


def _practice():
    return ("Three points follow, for the simulated plant only. First, with a thin slurry and the anchor at speed, one thermocouple and the "
            "jacket gave a good estimate of the hottest zone and the heat, and a heat fault was seen minutes before the thermocouple saw it, "
            "though still after the hottest cell passed the line; a well-mixed filter gave the heat but not the hot zone. Second, the twin is "
            "only as good as its picture of the mixing: when the slurry thickened, as it does in this reaction, or the stirrer slowed, it "
            "underestimated the hot layer, its band did not warn of it, and once it blamed the wrong cause. A viscosity or torque signal, a "
            "surface thermocouple or a bank of ring models are the next steps. Third, a coolant flow meter would make the cooling fault "
            "unambiguous. None of this replaces calorimetry of the actual recipe and a hazard review.")


def _concl():
    if not have: return ""
    L_ = PR_["location"]; T10 = (RES.get("tenl") or [{}])[0].get("scores", {}).get("ekf", {})
    return (f"- **The claim does not hold by the rule set beforehand** (P1 {V['verdict_p1']}, P2 {V['verdict_p2']}, P3 {V['verdict_p3']}, P4 "
            f"{V['verdict_p4']}, P5 {V['verdict_p5']}). This is a research estimator tested on a simulated plant, not a safety basis.\n"
            if not PR_["headline_holds"] else f"- **The claim holds by the rule set beforehand.** This is a research estimator tested on a simulated plant, not a safety basis.\n") + (
            f"- Coarse compartment models mixed heat out of the surface layer too fast ({V['dev_z24f']} K with the heat known); 280 rings at the "
            f"grid's resolution gave {V['dev_r280']} K.\n"
            f"- With the 50 cP slurry at {V['rpmA']} rpm the twin estimated the hottest zone to {V['ekf_lo']}–{V['ekf_hi']} K RMS from one thermocouple and the "
            f"jacket, against {V['pr_lo']}–{V['pr_hi']} K for the thermocouple, and found the heat multiplier (eleven times: {V['H3_m']}).\n"
            f"- When the mixing changed it stayed closer than the thermocouple but missed the hot layer by up to {V['S1_under']} K with a band "
            f"that did not cover it, and it read the slower stirrer after a thick start as less heat.\n"
            f"- The twin did not locate the hot region: its depth was trivially right (the hottest zone was always in the top third); on radius "
            f"and depth together it was right in {pc(L_['twin_rz_pooled'])} of samples against {pc(L_['const_pooled'])} for a fixed guess, though "
            f"better than the guess in M1 and S1; round the vessel its rings cannot tell.\n"
            f"- One 10 L batch was run: the twin's error was small ({f(T10.get('rms', float('nan')), 2)} K, against {f((RES.get('tenl') or [{}])[0].get('scores', {}).get('probe', {}).get('rms', float('nan')), 2)} K for the thermocouple) but its band covered the truth in only "
            f"{pc(T10.get('coverage', 0))} of samples, because it read high by a steady few tenths of a kelvin.\n"
            f"- Next: a viscosity or torque signal, a surface thermocouple, a bank of ring models, and a test on a real reactor.")


if have:
    V.update(thick_para=_thick(), rule_para=_rule(), p4_result=_p4_result(), alarm_para=_alarm(), ident_para=_ident(), robust_para=_robust(),
             p4_why=_p4_why(),
             layout_para=_layout(), tenl_para=_tenl(), runtime_para=_runtime(), practice_para=_practice(), concl_para=_concl())

ABSTRACT_T = ("A digital twin of a graphene oxide oxidation reactor was built from CFD and tested on a virtual plant: the CFD of a 100 L "
              "anchor reactor, run as permanganate-feed batches with a jacket, one thermocouple and faults in the heat, the cooling and the "
              "mixing. Coarse compartment models mixed heat out of the surface layer too fast; a model that keeps the CFD grid's resolution in "
              "radius and depth (280 rings) did so much less. With it, an extended Kalman filter estimated the hottest of 24 zones from one thermocouple, "
              "the jacket temperatures, the feed rate and the stirrer speed. With a thin slurry it was accurate to <<ekf_lo>>–<<ekf_hi>> K RMS against <<pr_lo>>–<<pr_hi>> K for the thermocouple, "
              "where the twin's flow, heats and fault structure match the plant exactly, and it recovered the heat multiplier. When the slurry thickened or the stirrer "
              "slowed, a hot layer formed under the surface; the twin stayed closer than the thermocouple but missed the layer by several "
              "kelvin with an overconfident band, and it misread one of the two mixing faults as less heat. Against a rule set beforehand, accuracy "
              "<<verdict_p1>> (<<p1_n>> of 10 batches), the band <<verdict_p2>> (<<p2_cov>> coverage), the location <<verdict_p3>>, the alarm "
              "test <<verdict_p4>> and the wrong-kinetics test <<verdict_p5>>, so the claim "
              "that one thermocouple finds the hidden hot spot <<headline>>. The twin is a research estimator, not a safety basis.")
if have:
    ABSTRACT = fill(ABSTRACT_T)
    META["meta"] = "A CFD-derived digital twin estimated a 100 L graphene oxide reactor's hottest zone well in thin slurry, but missed hot layers when mixing changed."
    BODY = fill(BODY_T)
else:
    ABSTRACT, BODY = "", ""
CODE = {"appendix": open(os.path.join(MOD, "gocfdtwin_appendix.py"), encoding="utf-8").read().rstrip()} if os.path.exists(os.path.join(MOD, "gocfdtwin_appendix.py")) else {}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="gocfdtwin_appendix.py", label="Appendix script", note="The twin: extended Kalman filter on the 280-ring model (Python 3, numpy); needs twin_models.npz from the model package; research estimator, not a safety basis"),
    dict(file="chmltech-graphene-oxide-digital-twin-model.zip", label="Model package",
         note="Virtual plant (C solver and scripts), the twin, the studies, the compact truth of every batch, twin_models.npz, demonstration signals, results.json, RESULTS.md, verify_numbers.py and README"),
]
