"""Chmltech Online Journal, Vol. 106, Issue 26: Heat Transfer in Plain, Dimple and Half-Pipe Jackets: CFD Against the
Correlations (Dec 2 2026).

Worked case: reactor R-101 of the equipment sizing series and the cooling duty of its jacket post (Part 6), with three
jackets that carry the post's 14 m3/h of cooling water: a plain jacket with a spiral baffle, a dimple jacket and a
3 in. half-pipe coil. Representative sections of each are solved in OpenFOAM v1912 (steady RANS, wall-resolved
k-omega SST, periodic fully developed flow) and a periodic temperature solver; the jacket-side coefficients are compared
with the Gnielinski and Dittus-Boelter correlations and with the values the post assumed, and carried into the post's
overall coefficient and cooling capacity. Every number in the text comes from
content/journal/proc/models/jacket/results.json (summarise.py); placeholders <<name>> are filled by V below."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "jacket")
RES = json.load(open(os.path.join(MOD, "results.json")))
G_, C_, CASES, DUTY, MS, SM, VAL = (RES[k] for k in ("geometry", "correlations", "cases", "duty", "mesh_study", "second_model", "validation"))
POST, W_ = RES["post"], RES["water"]
J_KW = RES["water"]["k"]

PUBLISHED = "2026-12-02"
SLUG = "heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations"
DIVISION = "Division of Clean Energy Technology Innovation"
LIVE = {"fig6-h-comparison": "jkt26"}


def f(x, d=2): return f"{x:,.{d}f}"
def pc(x, d=0): return f"{abs(x) * 100:.{d}f}%"
def sgn(x, d=0):
    if round(abs(x) * 100, d) == 0 and x != 0: d += 1          # never print "−0%"
    return ("+" if x >= 0 else "−") + f"{abs(x) * 100:.{d}f}%"
def sci(x):
    m, e = f"{x:.0e}".split("e"); return f"{m} × 10" + ("⁻" if int(e) < 0 else "") + str(abs(int(e))).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


FAMS = {"pl": "plain", "dm": "dimple", "hp": "halfpipe"}
LEV = {"coarse": "Coarse", "medium": "Medium", "fine": "Fine"}
V = dict(D=f(RES["post"]["A_J"] and 2.335, 2), A=f(POST["A_J"], 1), flow=f(POST["W_FLOW"], 1), tin=f(POST["T_IN"], 0),
         tb=f(POST["T_B"], 0), hi=f(POST["H_I"], 0), rfoul=f(POST["R_FOUL"] * 1e4, 2), qrxn=f(POST["Q_RXN"], 1),
         wt=f(W_["T"], 1), rho=f(W_["rho"], 1), mu=f(W_["mu"] * 1e3, 3), kw=f(W_["k"], 3), cpw=f(W_["cp"], 0), pr=f(W_["Pr"], 2),
         rwall=f(POST["R_WALL"] * 1e4, 2))
V["D"] = f(json.load(open(os.path.join(MOD, "post_values.json")))["D_R"], 2)
g = G_
V.update(pl_gap=f(g["plain"]["gap"] * 1000, 0), pl_pitch=f(g["plain"]["width"] * 1000, 0), pl_baf=f(RES["hardware"]["baffle_t"] * 1000, 0),
         hp_id=f(g["halfpipe"]["ID"] * 1000, 1), hp_pitch=f(g["halfpipe"]["pitch"] * 1000, 1), hp_turns=f(g["halfpipe"]["turns"], 1),
         hp_len=f(g["halfpipe"]["length"], 0), hp_dc=f(g["halfpipe"]["Dc"], 2),
         dm_pitch=f(g["dimple"]["pitch"] * 1000, 0), dm_post=f(g["dimple"]["post_d"] * 1000, 0), dm_gap=f(g["dimple"]["gap"] * 1000, 0),
         dm_zone=f(g["dimple"]["zone_w"], 2))
for p, fam in FAMS.items():
    gg, cc, du = g[fam], C_[fam], DUTY.get(fam, {})
    V.update({f"{p}_v": f(gg["v"]), f"{p}_re": f"{gg['Re']:,.0f}", f"{p}_dh": f(gg["Dh"] * 1000, 1), f"{p}_cov": pc(gg["covered"], 1),
              f"{p}_hdb": f"{cc['h_db']:,.0f}", f"{p}_hgn": f"{cc['h_gnielinski']:,.0f}",
              f"{p}_vpost": f(POST["rows"][{"plain": 0, "dimple": 1, "halfpipe": 2}[fam]]["vel"], 1)})
    if "h_gnielinski_curved" in cc:
        V.update({f"{p}_curv": f(cc["curv"], 3), f"{p}_hgnc": f"{cc['h_gnielinski_curved']:,.0f}", f"{p}_hdbc": f"{cc['h_db_curved']:,.0f}"})
    if not du: continue
    c = CASES[f"{fam}_{du['level']}"]
    V.update({f"{p}_h": f"{du['h_cfd']:,.0f}", f"{p}_nu": f(du["Nu"], 1), f"{p}_hpost": f"{du['h_post']:,.0f}",
              f"{p}_vsgn": sgn(du["h_cfd"] / cc["h_gnielinski"] - 1), f"{p}_vsdb": sgn(du["h_cfd"] / cc["h_db"] - 1),
              f"{p}_vspost": sgn(du["h_vs_post"]), f"{p}_ratio": f(du["h_cfd"] / du["h_post"], 2),
              f"{p}_f": f(du["f_cfd"], 4), f"{p}_fpet": f(du["f_petukhov"], 4), f"{p}_fvs": sgn(du["f_cfd"] / du["f_petukhov"] - 1, 1),
              f"{p}_dp": f(du["dp_per_m"], 0) if du["dp_per_m"] > 20 else f(du["dp_per_m"], 1),
              f"{p}_cells": f"{du['cells']:,}", f"{p}_level": du["level"],
              f"{p}_eta": pc(du["area"]["fin_efficiency"]), f"{p}_eff": pc(du["area"]["effective"], 1),
              f"{p}_u": f(du["u_cfd"], 0), f"{p}_ufull": f(du["u_cfd_full_area"], 0), f"{p}_upost": f(du["u_post"], 0),
              f"{p}_uvs": sgn(du["u_cfd"] / du["u_post"] - 1), f"{p}_q": f(du["q_cfd"], 0), f"{p}_qpost": f(du["q_post"], 0),
              f"{p}_qvs": sgn(du["q_cfd"] / du["q_post"] - 1), f"{p}_t": f(du["t_add_cfd"], 2), f"{p}_tpost": f(du["t_add_post"], 2),
              f"{p}_hmin": pc(c["h_local_min"] / c["h"]), f"{p}_hmax": pc(c["h_local_max"] / c["h"]),
              f"{p}_yp": f(max(c["walls"][w]["yplus_max"] for w in ("vessel",)), 2),
              f"{p}_it": f"{c['iterations']:,}", f"{p}_cpu": f(c["cpu_s"] / 60, 1),
              f"{p}_res": sci(max(c["residuals"].values())),
              f"{p}_drift": pc(c["drift_last_1000"]["Nu"], 2)})
    if du.get("dp_total"): V[f"{p}_dptot"] = f(du["dp_total"] / 1000, 1); V[f"{p}_path"] = f(du["path_length"], 0)
    if fam in MS and MS[fam].get("two_level"):
        L = MS[fam]["levels"]; gc = MS[fam]["gci"]["Nu"]; fl = MS[fam]["failed"]
        V.update({f"{p}_ms_c": "did not settle", f"{p}_ms_m": f(L[0]["Nu"], 1), f"{p}_ms_f": f(L[1]["Nu"], 1),
                  f"{p}_ms_cc": f"{fl['cells']:,}", f"{p}_ms_mc": f"{L[0]['cells']:,}", f"{p}_ms_fc": f"{L[1]['cells']:,}",
                  f"{p}_fm": sgn(gc["change_fine_medium"], 1), f"{p}_p": "—", f"{p}_ext": "—",
                  f"{p}_gci": f"not defined (two meshes, {sgn(gc['change_fine_medium'], 1)} apart)", f"{p}_r21": f(gc["r21"], 2),
                  f"{p}_osc_lo": f(fl["oscillation"]["Nu_min"], 0), f"{p}_osc_hi": f(fl["oscillation"]["Nu_max"], 0),
                  f"{p}_osc_it": f"{int(fl['iterations']):,}"})
    elif fam in MS:
        L = MS[fam]["levels"]; gc = MS[fam]["gci"]["Nu"]
        V.update({f"{p}_ms_c": f(L[0]["Nu"], 1), f"{p}_ms_m": f(L[1]["Nu"], 1), f"{p}_ms_f": f(L[2]["Nu"], 1),
                  f"{p}_ms_cc": f"{L[0]['cells']:,}", f"{p}_ms_mc": f"{L[1]['cells']:,}", f"{p}_ms_fc": f"{L[2]['cells']:,}",
                  f"{p}_ms_fc_": f(L[0]["f"], 4), f"{p}_ms_fm_": f(L[1]["f"], 4), f"{p}_ms_ff_": f(L[2]["f"], 4),
                  f"{p}_mc": sgn(gc["change_medium_coarse"], 1), f"{p}_fm": sgn(gc["change_fine_medium"], 1),
                  f"{p}_p": f(gc["p"], 1) if gc["p"] else "not defined",
                  f"{p}_ext": f(gc["extrapolated"], 1) if gc["extrapolated"] else "not defined",
                  f"{p}_gci": pc(gc["gci_fine"], 1) if gc["gci_fine"] is not None else "not defined",
                  f"{p}_r21": f(gc["r21"], 2)})
if SM:
    V.update(ls_dnu=sgn(SM["dNu"], 1), ls_df=sgn(SM["df"], 1), ls_nu=f(SM["Nu"], 1), ls_it=f"{SM['iterations']:,}")
if VAL.get("Re"):
    V.update(val_re=f"{VAL['Re']:,.0f}", val_nu=f(VAL["Nu_cfd"], 0), val_gn=f(VAL["Nu_gnielinski"], 0), val_db=f(VAL["Nu_db"], 0),
             val_dnu=sgn(VAL["dNu_gn"], 1), val_f=f(VAL["f_cfd"], 4), val_fpet=f(VAL["f_petukhov"], 4), val_df=sgn(VAL["df"], 1),
             val_spread=pc(VAL["h_local_spread"] / 2, 1), val_it=f"{CASES['pipe_medium']['iterations']:,}",
             val_cells=f"{CASES['pipe_medium']['cells']:,}", val_cpu=f(CASES["pipe_medium"]["cpu_s"] / 60, 0))
lam = VAL.get("laminar", {})
if lam:
    V.update(lam_pipe=sgn(lam["pipe"][-1]["error"], 2), lam_one=sgn(lam["plates_one"][-1]["error"], 2), lam_two=sgn(lam["plates_two"][-1]["error"], 2),
             lam_pipe_c=sgn(lam["pipe"][0]["error"], 2), lam_cells=f"{lam['pipe'][-1]['cells']:,}")
UB = RES["unbaffled"]
V.update(lh=f"{UB['h']:,.0f}", lre=f"{UB['Re']:,.0f}", lu=f(UB["u"], 0), lq=f(UB["q"], 0), lt=f(UB["t_add"], 2))


def fill(s):
    def rep(m):
        k = m.group(1)
        if k not in V: raise KeyError(f"no value for <<{k}>>")
        return V[k]
    return re.sub(r"<<(\w+)>>", rep, s)


META = dict(
    volume=106, issue=26,
    title="Heat Transfer in Plain, Dimple and Half-Pipe Jackets: CFD Against the Correlations",
    short_title="Reactor Jackets: CFD Against the Correlations",
    meta=None,
    keywords=["computational fluid dynamics", "jacketed reactor", "half-pipe coil", "dimple jacket", "spiral baffle",
              "heat transfer coefficient", "Gnielinski correlation", "periodic fully developed flow"],
)

REFS = {
    'jpost': ('Lee, Q. F. (2026). Sizing a reactor jacket: Jacket types, heat transfer area and cooling capacity. <em>Chmltech Insights</em> (Equipment sizing series, Part 6).',
        'https://www.chmltech.com/post/sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity.html'),
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for.html'),
    'cfdmesh': ('Lee, Q. F. (2026). The mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers.html'),
    'cfdturb': ('Lee, Q. F. (2026). Turbulence models in plain language. <em>Chmltech Insights</em> (CFD series, Part 4).',
        'https://www.chmltech.com/post/turbulence-models-in-plain-language.html'),
    'i24': ('Lee, Q. F. (2026). CFD of a stirred reactor: Three impellers against textbook power and pumping numbers. <em>Chmltech Online Journal, 106</em>(24).',
        'https://www.chmltech.com/post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers'),
    'kern': ('Kern, D. Q. (1950). <em>Process heat transfer</em>. McGraw-Hill.', ''),
    'gnielinski': ('Gnielinski, V. (1976). New equations for heat and mass transfer in turbulent pipe and channel flow. <em>International Chemical Engineering, 16</em>(2), 359–368.', ''),
    'petukhov': ('Petukhov, B. S. (1970). Heat transfer and friction in turbulent pipe flow with variable physical properties. <em>Advances in Heat Transfer, 6</em>, 503–564.',
        'https://doi.org/10.1016/S0065-2717(08)70153-9'),
    'dittus': ('Dittus, F. W., &amp; Boelter, L. M. K. (1930). Heat transfer in automobile radiators of the tubular type. <em>University of California Publications in Engineering, 2</em>(13), 443–461.', ''),
    'winterton': ('Winterton, R. H. S. (1998). Where did the Dittus and Boelter equation come from? <em>International Journal of Heat and Mass Transfer, 41</em>(4–5), 809–810.',
        'https://doi.org/10.1016/S0017-9310(97)00177-4'),
    'lehrer': ('Lehrer, I. H. (1970). Jacket-side Nusselt number. <em>Industrial &amp; Engineering Chemistry Process Design and Development, 9</em>(4), 553–558.',
        'https://doi.org/10.1021/i260036a010'),
    'stein': ('Stein, W. A., &amp; Schmidt, W. (1993). Wärmeübergang auf der Wärmeträgerseite eines Rührbehälters mit einem einfachen Mantel. <em>Forschung im Ingenieurwesen, 59</em>(5), 73–90.',
        'https://doi.org/10.1007/BF02561203'),
    'garvin': ('Garvin, J. (2001). Estimate heat transfer and friction in dimple jackets. <em>Chemical Engineering Progress, 97</em>(4).',
        'https://www.aiche.org/resources/publications/cep/2001/april/estimate-heat-transfer-and-friction-dimple-jackets'),
    'piper15': ('Piper, M., Zibart, A., Tran, J. M., &amp; Kenig, E. Y. (2016). Numerical investigation of turbulent forced convection heat transfer in pillow plates. <em>International Journal of Heat and Mass Transfer, 94</em>, 516–527.',
        'https://doi.org/10.1016/j.ijheatmasstransfer.2015.11.014'),
    'piper17': ('Piper, M., Zibart, A., &amp; Kenig, E. Y. (2017). New design equations for turbulent forced convection heat transfer and pressure loss in pillow-plate channels. <em>International Journal of Thermal Sciences, 120</em>, 459–468.',
        'https://doi.org/10.1016/j.ijthermalsci.2017.06.012'),
    'li11': ('Li, Y., Wu, J., Zhan, H., &amp; Wang, C. (2011). Fluid flow and heat transfer characteristic of outer and inner half coil jackets. <em>Chinese Journal of Chemical Engineering, 19</em>(2), 253–261.',
        'https://doi.org/10.1016/S1004-9541(11)60162-6'),
    'li22': ('Li, W., Yin, X., Li, H., Qian, C., &amp; Wu, Z. (2022). Optimal design of fluid flow and heat transfer in pipe jackets having bow cross-sections. <em>Applied Sciences, 12</em>(14), 7179.',
        'https://doi.org/10.3390/app12147179'),
    'patankar': ('Patankar, S. V., Liu, C. H., &amp; Sparrow, E. M. (1977). Fully developed flow and heat transfer in ducts having streamwise-periodic variations of cross-sectional area. <em>Journal of Heat Transfer, 99</em>(2), 180–186.',
        'https://doi.org/10.1115/1.3450666'),
    'shah': ('Shah, R. K., &amp; London, A. L. (1978). <em>Laminar flow forced convection in ducts</em>. Academic Press.', ''),
    'menter': ('Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.',
        'https://doi.org/10.2514/3.12149'),
    'launder': ('Launder, B. E., &amp; Sharma, B. I. (1974). Application of the energy-dissipation model of turbulence to the calculation of flow near a spinning disc. <em>Letters in Heat and Mass Transfer, 1</em>(2), 131–137.',
        'https://doi.org/10.1016/0094-4548(74)90150-7'),
    'kays': ('Kays, W. M. (1994). Turbulent Prandtl number: Where are we? <em>Journal of Heat Transfer, 116</em>(2), 284–295.',
        'https://doi.org/10.1115/1.2911398'),
    'iapws': ('Wagner, W., &amp; Pruß, A. (2002). The IAPWS formulation 1995 for the thermodynamic properties of ordinary water substance for general and scientific use. <em>Journal of Physical and Chemical Reference Data, 31</em>(2), 387–535.',
        'https://doi.org/10.1063/1.1461829'),
    'huber09': ('Huber, M. L., Perkins, R. A., Laesecke, A., Friend, D. G., Sengers, J. V., Assael, M. J., Metaxa, I. N., Vogel, E., Mareš, R., &amp; Miyagawa, K. (2009). New international formulation for the viscosity of H<sub>2</sub>O. <em>Journal of Physical and Chemical Reference Data, 38</em>(2), 101–125.',
        'https://doi.org/10.1063/1.3088050'),
    'huber12': ('Huber, M. L., Perkins, R. A., Friend, D. G., Sengers, J. V., Assael, M. J., Metaxa, I. N., Miyagawa, K., Hellmann, R., &amp; Vogel, E. (2012). New international formulation for the thermal conductivity of H<sub>2</sub>O. <em>Journal of Physical and Chemical Reference Data, 41</em>(3), 033102.',
        'https://doi.org/10.1063/1.4738955'),
    'celik': ('Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H., &amp; Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <em>Journal of Fluids Engineering, 130</em>(7), 078001.',
        'https://doi.org/10.1115/1.2960953'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
    'ht': ('Bell, C. (2016–2026). <em>ht: Heat transfer component of chemical engineering design library</em> (Python package), module conv_jacket.',
        'https://ht.readthedocs.io/en/latest/ht.conv_jacket.html'),
}

ABSTRACT_T = "Jacket-side heat transfer coefficients usually come from correlations or rules of thumb. This paper checks them with computational fluid dynamics (CFD) for reactor R-101 of the Chmltech equipment sizing series (<<D>> m across) with the three jackets of its Insights post, each carrying the post's <<flow>> m³/h of cooling water: a plain jacket with a <<pl_gap>> mm gap and a spiral baffle, a dimple jacket with an <<dm_gap>> mm gap, and a 3 in. half-pipe coil. Periodic sections were solved in OpenFOAM with wall-resolved k–ω SST, and temperature with a periodic solver checked against exact laminar results within <<lam_max>>. The solved coefficients were <<pl_h>>, <<dm_h>> and <<hp_h>> W/m²K, against <<pl_hgn>>, <<dm_hgn>> and <<hp_hgn>> W/m²K from the Gnielinski correlation on the hydraulic diameter (<<pl_vsgn>>, <<dm_vsgn>> and <<hp_vsgn>>). Grid convergence indices were <<pl_gci>> and <<hp_gci>> for the two straight channels and a second turbulence model changed the half-pipe's coefficient by <<ls_dnu>>, so their coefficients carry about ±10%; for the dimple cell the two finer meshes differed by <<dm_fm>> and its uncertainty, at least ±20%, is not quantified. The post's assumed <<hj_list>> W/m²K are conservative for the two straight channels; the idealized dimple cell gave <<dm_ratio>> times the post's value, but it is not validated against a dimple correlation or measurement. Because the batch film and fouling dominate, the overall coefficient rises by at most <<u_max>> and the capacity by at most <<q_max>>, so the post's conclusions stand. The solved fields are published."

BODY_T = r"""
## Introduction

The jacket of reactor R-101 was sized in an earlier Insights post [@jpost]. The post compared a plain jacket, a dimple jacket and a half-pipe coil on the same vessel and the same cooling water, with jacket-side heat transfer coefficients of <<hj_list>> W/m²K taken as typical values, and concluded that the batch-side film and fouling, not the jacket, limit the cooling. The coefficients were not computed from the hardware, because the post gave jacket types and water velocities rather than dimensions. This paper fills that gap. It fixes dimensions for each jacket that carry the post's water at about the velocity the post assumed, solves the flow and heat transfer in a representative section of each with CFD, and asks three questions. How close are the published correlations to the solved coefficients for these channel shapes? Are the post's assumed coefficients reasonable? And does any difference change the overall coefficient and the cooling capacity the post reported?

Design practice for jackets rests on a few correlations. For half-pipe coils and spirally baffled jackets, which are channels of fixed cross-section, the usual approach is a pipe correlation on the hydraulic diameter, often Dittus–Boelter [@dittus, @winterton] or the more accurate Gnielinski equation [@gnielinski], times a curvature factor for the coil, 1 + 3.5 D/Dc [@kern]. For unbaffled plain jackets, where the water swirls from a tangential inlet, Lehrer's correlation is widely used [@lehrer], and Stein and Schmidt gave a more general treatment [@stein]; both are implemented in the open-source ht library [@ht]. Dimple jackets have fewer published methods; a short design article by Garvin is often cited [@garvin], and the closely related pillow-plate channels have been studied in detail by CFD and experiment [@piper15, @piper17]. CFD studies of half-pipe jackets have looked at laminar flow in outer and inner half coils [@li11] and at turbulent flow in pipe jackets of bow-shaped section [@li22]. This paper uses the same tools as the stirred-reactor study in this journal [@i24] and the CFD series on the site [@cfd1, @cfdmesh, @cfdturb], and reports the checks a reader would need before trusting the numbers: an exact-solution test of the heat transfer solver, a turbulent pipe against the Gnielinski and Petukhov correlations, three meshes per jacket and a second turbulence model.

## The Reactor and the Three Jackets

R-101 is the 10 m³ batch reactor of the equipment sizing series: <<D>> m inside diameter, liquid depth equal to the diameter, a 12 mm stainless steel wall and <<A>> m² of wetted wall [@jpost]. Its jacket must remove the heat of an exothermic addition at a batch temperature of <<tb>> °C with cooling water entering at <<tin>> °C. The post fixed the water flow at <<flow>> m³/h, the batch-side coefficient at <<hi>> W/m²K and the combined fouling resistance at <<rfoul>> × 10⁻⁴ m²K/W. All of these values, and the post's coefficients and results, are imported into the model from the source of the post, so the paper and the post describe the same reactor.

The post did not give jacket dimensions. They are chosen here so that each jacket carries the post's water at a velocity near the one the post assumed, using standard hardware (Table 1, Figure 1). The plain jacket has a <<pl_gap>> mm annular gap, within the post's range of 50 to 100 mm, and a <<pl_baf>> mm spiral baffle welded to the vessel at a pitch of <<pl_pitch>> mm, which sets the post's <<pl_vpost>> m/s. The half-pipe coil is a 3 in. Schedule 10S pipe split in half (inside diameter <<hp_id>> mm) and wound as a single helix with a <<hp_pitch>> mm pitch, leaving <<hp_pitch_gap>> mm of wall between turns for the welds. All the water passes through one pipe, so its velocity is <<hp_v>> m/s, a little below the post's <<hp_vpost>> m/s, over a path of <<hp_len>> m in <<hp_turns>> turns. The dimple jacket has an outer sheet <<dm_gap>> mm from the vessel, welded to it at <<dm_post>> mm posts on a triangular pitch of <<dm_pitch>> mm, and is divided into serpentine zones about <<dm_zone>> m wide so that the water moves at the post's <<dm_vpost>> m/s.

TABLE The three jackets of R-101 as modelled, at the post's cooling water flow of <<flow>> m³/h.
| Item | Plain jacket, spiral baffle | Dimple jacket | Half-pipe coil |
| Channel | Annular gap <<pl_gap>> mm, baffle pitch <<pl_pitch>> mm | Gap <<dm_gap>> mm, posts <<dm_post>> mm on a <<dm_pitch>> mm triangular pitch | Half of a 3 in. Sch 10S pipe, ID <<hp_id>> mm, pitch <<hp_pitch>> mm |
| Velocity (post) | <<pl_v>> m/s (<<pl_vpost>>) | <<dm_v>> m/s (<<dm_vpost>>) | <<hp_v>> m/s (<<hp_vpost>>) |
| Hydraulic diameter | <<pl_dh>> mm | <<dm_dh>> mm (twice the gap) | <<hp_dh>> mm |
| Reynolds number | <<pl_re>> | <<dm_re>> | <<hp_re>> |
| Heated wall in the section | Vessel side only; shell and baffles adiabatic | Vessel side; sheet and posts adiabatic | Flat (vessel) side; arc adiabatic |
| Share of the wetted wall covered | <<pl_cov>> (baffles) | <<dm_cov>> (posts) | <<hp_cov>> (weld gaps) |

Water is taken at the mean of the post's inlet and outlet temperatures, <<wt>> °C, with density and specific heat from the IAPWS-95 formulation [@iapws] and viscosity and conductivity from the IAPWS formulations for those properties [@huber09, @huber12]: density <<rho>> kg/m³, viscosity <<mu>> mPa·s, conductivity <<kw>> W/m·K, specific heat <<cpw>> J/kg·K and Prandtl number <<pr>>. The water warms by under 10 K through the jacket, so properties are held constant and buoyancy is neglected.

## Method

### 3.1 Sections solved

None of the three jackets needs to be solved whole. Away from the inlet and outlet nozzles, the water in a spirally baffled jacket and in a half-pipe coil flows along a channel of fixed cross-section; in a dimple jacket the pattern of posts repeats. Each jacket was therefore represented by a short section with periodic (cyclic) boundaries in the flow direction, so that the solution is that of fully developed flow far from any inlet [@patankar]. The plain jacket section is one baffled channel, <<pl_pitch>> mm by <<pl_gap>> mm, <<pl_L>> mm long; the half-pipe is the half-circle, <<hp_L>> mm long; the dimple jacket is a cell of <<dm_nposts>> posts, <<dm_L>> mm long in the flow direction and <<dm_W>> mm across, with periodic faces in both directions. The plain and half-pipe sections are straight: the curvature of the channels around the vessel (diameter <<hp_dc>> m against a hydraulic diameter of <<hp_dh>> to <<pl_dh>> mm) is left to the correlation's curvature factor and discussed in Section 5. A uniform body force, adjusted every iteration, holds the mean velocity at the design value; its converged value is the axial pressure gradient, and so the pressure drop per metre of channel.

FIG fig1-geometry || The three jackets of R-101 and the sections solved: (a) the plain jacket with a spiral baffle, a section through the wall with the vessel below; (b) the half-pipe coil; (c) the dimple jacket seen from outside the vessel, with the periodic cell solved (dashed). || Three drawings. A strip of vessel wall with a <<pl_gap>> mm gap and an outer shell, divided by thin baffles <<pl_pitch>> mm apart into channels, one of them dashed as the solved channel; three half-pipes <<hp_id>> mm inside diameter on the wall with <<hp_weld>> mm gaps between them; a plan of weld posts on a triangular pattern with a dashed rectangle <<dm_L>> by <<dm_W>> mm marking the solved cell. ||

### 3.2 Flow and heat transfer

The steady Reynolds-averaged equations were solved with the simpleFoam solver of OpenFOAM v1912 [@openfoam], using the k–ω SST model [@menter] integrated to the wall. The first cell next to every heated and shell wall was placed inside the viscous sublayer (the largest first-cell y⁺ on the heated vessel wall was <<hp_yp>> for the half-pipe, <<pl_yp>> for the plain jacket and <<dm_yp>> for the dimple jacket), so no wall function stands between the solution and the wall heat flux. Only the unheated dimple posts, whose radial cells are coarser, use a wall function that covers every y⁺ (Spalding's law). Convection of momentum used a bounded second-order upwind scheme and that of k and ω a bounded limited-linear scheme, with SIMPLEC pressure–velocity coupling. Each case ran in segments of 250 iterations; after each segment the friction factor, the force balance between wall shear and the driving pressure gradient, and the Nusselt number were recorded. A straight channel was taken as converged when the Nusselt number and the friction factor had both changed by less than 0.1% over the last 1,000 iterations and the force balance closed within 2%; for the dimple cell, where form drag on the posts carries part of the pressure gradient, the test was the Nusselt number and the pressure gradient. Every equation was forced to solve at least once in each iteration, and the logs were checked for any solve of zero iterations; there were none.

The temperature field was found afterwards on the solved flow. OpenFOAM's built-in scalar transport did not run with periodic boundaries in the build used, so a separate solver, part of the downloadable model, was written for it. With the walls at a uniform temperature, the excess temperature θ over the wall in periodic fully developed flow decays along the channel as Eq. (1) [@patankar]:

TEX \theta(x, y, z) = \phi(x, y, z)\, e^{-\lambda z}, \qquad \phi(z + L) = \phi(z)

where φ repeats over the period L. Putting Eq. (1) into the energy equation, Eq. (2), gives a generalized eigenvalue problem for λ and φ on the mesh, which was solved by inverse iteration with a sparse direct solver (ILU-preconditioned GMRES for the finest dimple mesh, whose direct factorization would not fit in memory):

TEX \nabla \cdot (\mathbf{u}\,\theta) - \nabla \cdot \left[ \left( \frac{\nu}{Pr} + \frac{\nu_t}{Pr_t} \right) \nabla \theta \right] = 0

with the turbulent Prandtl number Pr_t = 0.85 [@kays], first-order upwind convection and diffusion with a non-orthogonal correction. The jacket-side coefficient follows from the decay rate, the flow and the heated perimeter P, Eq. (3):

TEX h = \frac{\rho\, c_p\, Q\, \lambda}{P}

which is the mean coefficient over the heated wall with the bulk temperature as reference. The Nusselt number is Nu = h D_h / k. The local coefficient on the wall is the local heat flux divided by the bulk excess temperature at the same section.

### 3.3 Meshes and runs

The meshes are structured and were built with blockMesh: a rectangle graded towards all four walls for the plain jacket; four blocks for the half-pipe, a rectangle in the core and three outer blocks following the arc; and for the dimple cell, an O-grid of four blocks around each post with plain blocks between them, extruded across the gap with grading towards both the vessel and the sheet. Each jacket was meshed at three levels, the cell count in the cross-section doubling from each level to the next (in three dimensions for the dimple cell, so the count rises by a factor of about 2.8). The mesh check passed every mesh except for its warning on aspect ratio, which flags the long, thin cells next to the wall: their length along the flow, where nothing changes in fully developed flow, is up to a few thousand times their thickness. Table 2 lists the runs on the finest meshes.

TABLE Runs on the finest mesh of each jacket (k–ω SST). CPU time is simpleFoam's, on one processor core; the temperature solution after each segment adds seconds to minutes.
| Jacket | Cells | Iterations | CPU time (min) | Largest initial residual, last iteration | Nu change over the last 1,000 iterations |
| Plain jacket | <<pl_cells>> | <<pl_it>> | <<pl_cpu>> | <<pl_res>> | <<pl_drift>> |
| Dimple jacket | <<dm_cells>> | <<dm_it>> | <<dm_cpu>> | <<dm_res>> | <<dm_drift>> |
| Half-pipe coil | <<hp_cells>> | <<hp_it>> | <<hp_cpu>> | <<hp_res>> | <<hp_drift>> |

The residuals in Table 2 need reading with care. In the straight channels the large values belong to the cross-flow velocity components and the pressure, which are near zero in a straight duct; the axial velocity, k and ω residuals are below <<ax_res>>. On the finest dimple mesh the cross-flow residuals stayed flat near <<dmf_cross>> from the first segment to the last, while on the medium mesh they fell to <<dmm_cross>>. The finest mesh's Nusselt number stayed within <<dmf_nuband>> over the last 1,000 iterations, but its pressure gradient wandered between <<dmf_dplo>> and <<dmf_dphi>> Pa/m from segment to segment after the first, a sign of weak unsteadiness around the posts that a steady solver cannot remove: its Nusselt number is a converged mean, and its pressure gradient carries about ±1%. The convergence test compared the first and last of the five monitor points; on that mesh they happened to agree more closely than the points between them.

### 3.4 Checks against exact and published results

The temperature solver was first checked against exact laminar results, using the meshes of the jacket cases with the exact parabolic velocity profile in place of a solved one (Figure 2, panel a). For walls at constant temperature the Nusselt number is 3.657 in a circular pipe, 4.861 between parallel plates with one wall heated and the other insulated, and 7.541 with both walls heated [@shah]. On the finest meshes the solver gave errors of <<lam_pipe>>, <<lam_one>> and <<lam_two>>, falling steadily with refinement; the pipe used the same half-disc block structure as the half-pipe, with a symmetry plane on its flat side.

The turbulent model was then checked on a circular pipe at the half-pipe's water velocity (Re = <<val_re>>), meshed like the half-pipe and with a symmetry plane on the flat side (Figure 2, panel b). The solved Nusselt number was <<val_nu>> against <<val_gn>> from the Gnielinski correlation (<<val_dnu>>) and <<val_db>> from Dittus–Boelter, and the friction factor <<val_f>> against <<val_fpet>> from Petukhov's equation (<<val_df>>) [@gnielinski, @petukhov]. Gnielinski's correlation is usually quoted as fitting pipe data within about 10 to 20% [@gnielinski], so the model and solver reproduce it within its own scatter. The pipe run stopped with its force balance at <<val_bal>>, at the 2% criterion, and it was solved on one mesh only; given the half-pipe's mesh trend, its bias against Gnielinski (<<val_dnu>> on this mesh) is likely somewhat larger after refinement. This case needed <<val_it>> iterations for its force balance to settle, far more than the jacket sections, because the slow core flow of a whole pipe takes a long time to reach equilibrium with the wall.

FIG fig2-validation || Checks of the method: (a) error in the Nusselt number from the temperature solver with the exact laminar velocity profile, against the exact values, on three meshes for each case; (b) a turbulent pipe at the half-pipe's water velocity: Nusselt number from CFD and from two correlations, with the friction factors. || Left, a log–log chart: the error falls steadily with mesh refinement for the pipe and for parallel plates with one or both walls heated, to below 0.3% on the finest meshes. Right, horizontal bars: the CFD Nusselt number of the turbulent pipe is a few percent above the Gnielinski value and further above Dittus–Boelter. ||

## Results: Flow and Heat Transfer in Each Jacket

### 4.1 Plain jacket with a spiral baffle

The baffled channel is a wide, shallow rectangle, about five times as wide as it is deep (Figure 3). The water is fastest in the middle of the gap and slows in the corners where the baffles meet the vessel and the shell. The solved coefficient on the vessel wall is <<pl_h>> W/m²K (Nu = <<pl_nu>> on the hydraulic diameter), uniform over the middle of the channel and lower near the baffles, where it falls to <<pl_hmin>> of the mean in the corners; the peak is <<pl_hmax>> of the mean. The friction factor is <<pl_f>>, <<pl_fvs>> from the smooth-pipe value at the same Reynolds number, and the pressure drop is <<pl_dp>> Pa per metre of channel.

FIG fig3-plain-channel || Solved cross-section of the plain jacket's baffled channel (finest mesh): (a) speed over the mean speed of <<pl_v>> m/s; (b) temperature excess over the wall, over its bulk value; (c) local heat transfer coefficient on the vessel wall across the channel, with its mean. || Two colour maps of the <<pl_pitch>> by <<pl_gap>> mm channel: the speed is nearly uniform across the middle and drops near the four walls; the temperature excess is lowest near the heated vessel wall at the bottom. A line chart below shows the local coefficient flat across the middle of the channel and dropping sharply at the two baffles. ||

### 4.2 Half-pipe coil

In the half-pipe the water is fastest just above the middle of the flat side and slower towards the two corners where the arc meets the vessel (Figure 4). The coefficient on the flat, heated side is <<hp_h>> W/m²K (Nu = <<hp_nu>>), highest in the middle and falling to <<hp_hmin>> of the mean in the corners, where the flow is slow. The friction factor, from the wall shear on both the flat and curved walls, is <<hp_f>>, <<hp_fvs>> from Petukhov's smooth-pipe value; the pressure drop is <<hp_dp>> Pa/m, or <<hp_dptot>> kPa over the <<hp_path>> m path before any allowance for the curvature, the inlet and outlet nozzles and the connections.

FIG fig4-half-pipe || Solved cross-section of the half-pipe (finest mesh): (a) speed over the mean speed of <<hp_v>> m/s; (b) temperature excess over the wall, over its bulk value; (c) local heat transfer coefficient across the flat side on the vessel, with its mean. || Two half-circle colour maps: the speed is highest in the core and falls towards the walls and corners; the temperature excess is lowest along the heated flat side at the bottom. A line chart shows the local coefficient highest in the middle of the flat side and falling towards both corners. ||

### 4.3 Dimple jacket

The dimple cell behaves differently (Figure 5). Each post sheds a wake, and the water accelerates through the lanes between posts to about <<dm_umax>> times the superficial velocity of <<dm_v>> m/s. The coefficient on the vessel wall follows the flow: it is highest in the fast lanes between the rows of posts and lowest in the wakes behind them. The mean is <<dm_h>> W/m²K (Nu = <<dm_nu>> on twice the gap). The body force holds the mean velocity over the fluid volume, which the posts reduce, so the flow the cell actually carries corresponds to <<dm_ubulk>> m/s over the open section, <<dm_ubdiff>> below the design <<dm_v>> m/s; the coefficient uses the solved flow, while the Reynolds number and friction factor are quoted at the design velocity. The pressure gradient, which now includes form drag on the posts as well as wall friction, is <<dm_dp>> Pa per metre of flow path, a friction factor of <<dm_f>> on twice the gap.

FIG fig5-dimple-cell || Solved dimple cell (finest mesh), flow from left to right: (a) speed in the plane midway across the gap, over the superficial velocity of <<dm_v>> m/s, with arrows for the direction; (b) local heat transfer coefficient on the vessel wall. The white circles are the weld posts. || Two maps of the <<dm_L>> by <<dm_W>> mm cell with <<dm_nposts>> posts: the flow accelerates between posts and leaves slow wakes behind them; the coefficient on the wall is high in the accelerated streams and in front of the posts and low in the wakes. ||

## Comparison with the Correlations

Table 3 and Figure 6 set the solved coefficients against the correlations and against the values used in the post.

TABLE Jacket-side heat transfer coefficients (W/m²K): CFD on the finest mesh, correlations on the hydraulic diameter, and the post's values.
| Jacket | CFD | Gnielinski | Dittus–Boelter | Gnielinski with curvature factor | Insights post |
| Plain jacket, spiral baffle | <<pl_h>> | <<pl_hgn>> (<<pl_vsgn>>) | <<pl_hdb>> (<<pl_vsdb>>) | <<pl_hgnc>> | <<pl_hpost>> |
| Dimple jacket | <<dm_h>> | <<dm_hgn>> (<<dm_vsgn>>) | <<dm_hdb>> (<<dm_vsdb>>) | — | <<dm_hpost>> |
| Half-pipe coil | <<hp_h>> | <<hp_hgn>> (<<hp_vsgn>>) | <<hp_hdb>> (<<hp_vsdb>>) | <<hp_hgnc>> | <<hp_hpost>> |
| Plain jacket without baffle, tangential inlet (Lehrer) | — | — | — | — | <<lh>> |

FIG fig6-h-comparison || Jacket-side coefficient of each jacket from CFD, from the Gnielinski and Dittus–Boelter correlations on the hydraulic diameter, from Gnielinski with the coil curvature factor, and as used in the Insights post. In the online version the figure is live: pick a jacket, or compare all three, to see the solved section with tracers moving at the solved velocity, beside the coefficient, overall coefficient and capacity. || Grouped bars for the three jackets: for the plain and half-pipe jackets the CFD bar is close to the Gnielinski bar and above Dittus–Boelter; for the dimple jacket the CFD bar is above both correlations; the post's values are below the CFD in all three. ||

For the two straight channels the agreement is close. The solved coefficient of the baffled plain jacket is <<pl_vsgn>> from the Gnielinski correlation on its hydraulic diameter, and that of the half-pipe <<hp_vsgn>>, differences of the same size as the <<val_dnu>> found for the round pipe in Section 3.4. Applying a pipe correlation on the hydraulic diameter is a known approximation for non-circular ducts heated on one side only: the heated wall of each channel sits where the flow is near its average, so the error happens to be small here. Dittus–Boelter reads <<pl_vsdb_abs>> (plain jacket) and <<hp_vsdb_abs>> (half-pipe) below the CFD; here it reads below both the CFD and Gnielinski (Table 3), and it is the more conservative choice; Winterton traces the origin of its form and exponents [@winterton].

The sections solved are straight. A real half-pipe is wound around the vessel, and secondary flow in a curved channel raises the coefficient; the usual allowance, 1 + 3.5 D/Dc [@kern], adds <<hp_curvpc>> for the half-pipe of R-101 and <<pl_curvpc>> for the spiral channel of the plain jacket. Laminar CFD of half-coil jackets shows the curvature effect growing with the Dean number [@li11]. Curvature was not solved here: the straight-channel CFD leaves it out, which is conservative, and the factor would raise the half-pipe and plain-jacket values by those amounts.

The dimple jacket is where a pipe correlation does least well. The solved coefficient is <<dm_vsgn>> from Gnielinski on twice the gap, because the posts break up the boundary layers and accelerate the water between them. No published correlation could be checked against this cell. The pillow-plate design equations of Piper et al. [@piper17] are fitted to channels whose walls are both inflated between the weld spots, described by the spot pitch and inflation height of that wavy geometry; the cell here has two flat walls and straight posts, outside their range, so evaluating them would compare different channels. Garvin's dimple-jacket method [@garvin] could not be obtained to check. Pillow-plate studies do show an enhancement over smooth channels from the weld pattern [@piper15], so the direction of the result is plausible, but its size belongs to this idealized cell. The price is pressure drop: the dimple cell's friction factor of <<dm_f>> on twice the gap is <<dm_fx>> times the smooth-channel value at the same Reynolds number. The cell solved here idealizes a real dimple jacket, with a uniform gap and straight cylindrical posts in place of the pressed cones of a real sheet, and it should be read as indicating the order of the enhancement rather than as a design value for any particular jacket; a manufacturer's correlation for a specific dimple pattern, such as the method of Garvin [@garvin], should be preferred where available.

The post's assumed coefficients are conservative for all three jackets: the solved values are <<pl_ratio>>, <<dm_ratio>> and <<hp_ratio>> times the post's, the dimple figure with the caveats above. For comparison, the same plain jacket without a baffle, with the water entering through one <<inlet_mm>> mm (2 in.) tangential nozzle, would have about <<lh>> W/m²K by Lehrer's correlation [@lehrer, @ht], below the post's <<pl_hpost>> W/m²K: the baffle is what makes the post's value attainable at this flow.

## Mesh and Model Sensitivity

Table 4 and Figure 7 give the mesh studies. In the two straight channels the Nusselt number rose steadily with refinement. Following Celik et al. [@celik], the observed order of convergence, the extrapolated value and the grid convergence index (GCI) on the finest mesh are as listed; refinement ratios are <<pl_r21>> for the straight channels (the square root of the cell ratio, since only the cross-section matters) and <<dm_r21>> for the dimple cell.

TABLE Mesh studies of the Nusselt number (k–ω SST), with the observed order, the extrapolated value and the grid convergence index on the finest mesh.
| Jacket | Coarse (cells) | Medium (cells) | Fine (cells) | Observed order | Extrapolated | GCI, fine |
| Plain jacket | <<pl_ms_c>> (<<pl_ms_cc>>) | <<pl_ms_m>> (<<pl_ms_mc>>) | <<pl_ms_f>> (<<pl_ms_fc>>) | <<pl_p>> | <<pl_ext>> | <<pl_gci>> |
| Dimple jacket | <<dm_ms_c>> (<<dm_ms_cc>>) | <<dm_ms_m>> (<<dm_ms_mc>>) | <<dm_ms_f>> (<<dm_ms_fc>>) | <<dm_p>> | <<dm_ext>> | <<dm_gci>> |
| Half-pipe coil | <<hp_ms_c>> (<<hp_ms_cc>>) | <<hp_ms_m>> (<<hp_ms_mc>>) | <<hp_ms_f>> (<<hp_ms_fc>>) | <<hp_p>> | <<hp_ext>> | <<hp_gci>> |

FIG fig7-mesh-study || Nusselt number of each jacket on its meshes, with the value extrapolated from three meshes (dashed) where an order of convergence could be defined. The dimple cell's coarsest mesh did not reach a steady state and is not shown. || Three line charts against cells on a log scale: for the plain jacket and the half-pipe the Nusselt number rises from the coarse to the medium to the fine mesh, with smaller steps as the mesh is refined; for the dimple cell the fine mesh is about 5% above the medium. ||

<<ms_text>> An observed order near 1, below the formal second order of the schemes, is typical of k–ω SST on meshes whose first cell shrinks with each refinement, because the wall value of ω depends on the first cell height; it means the meshes are not yet in the range where Richardson extrapolation is exact, and the GCI should be read as an estimate of the uncertainty rather than a bound. Mesh uncertainty of this size does not change any conclusion of the paper; with the extrapolated values, the plain jacket and the half-pipe sit <<pl_extvs>> and <<hp_extvs>> from the Gnielinski correlation.

The half-pipe was also solved on the medium mesh with the low-Reynolds-number k–ε model of Launder and Sharma [@launder], integrated to the wall like the SST model. The two models agree on the friction factor, which changed by <<ls_df>>, but not as closely on heat transfer: the Nusselt number changed by <<ls_dnu>>. Friction is set by the velocity gradient at the wall, which both models resolve; heat transfer at a Prandtl number of <<pr>> depends on the turbulent diffusivity in the thin thermal layer very close to the wall, where low-Reynolds-number models differ most. A model uncertainty of this size is larger than the mesh uncertainty, and together they set the precision of the plain and half-pipe coefficients at about ±10%. For the dimple cell the uncertainty is not quantified: there is no grid convergence index and no second model, the posts use a wall function, the flow is weakly unsteady and the 3D temperature solve uses first-order upwind convection. With the 5% mesh change and a model uncertainty at least as large as the half-pipe's, ±20% should be taken as a minimum.

## What It Means for R-101

The overall coefficient of the post adds the batch-side film, the wall, the fouling and the jacket-side film in series, Eq. (4):

TEX \frac{1}{U} = \frac{1}{h_i} + \frac{t_w}{k_w} + R_f + \frac{1}{h_j}

With h_i = <<hi>> W/m²K, a wall resistance of <<rwall>> × 10⁻⁴ m²K/W and a fouling resistance of <<rfoul>> × 10⁻⁴ m²K/W, the jacket side is the smallest resistance even at the post's values. One correction is needed before the solved coefficients are used: not all of the wetted wall touches the coolant. The baffles, the weld gaps between half-pipe turns and the weld posts of the dimple jacket cover strips of wall that are cooled only by conduction along the 12 mm wall to the cooled area. They were treated as fins fed by the batch side, with an efficiency η = tanh(mL)/(mL), where m² = U_b/(k_w t_w), U_b combines the batch film with half the fouling, and L is the half-width of the strip. The effective share of the wall is the covered share plus η times the rest: <<pl_eff>> for the plain jacket, <<dm_eff>> for the dimple jacket and <<hp_eff>> for the half-pipe, with fin efficiencies of <<pl_eta>>, <<dm_eta>> and <<hp_eta>>. The capacity at the batch temperature then follows from the post's own formula, which lets the water warm along the jacket (Table 5, Figure 8).

TABLE Overall coefficient (on the whole wetted wall) and heat removed at the batch temperature, with the solved jacket coefficients and the effective wall area, against the post. The last column is the time to remove the <<qrxn>> GJ released by one batch.
| Jacket | U (W/m²K), CFD / post | Capacity (kW), CFD / post | Time for one batch's heat (h), CFD / post |
| Plain jacket, spiral baffle | <<pl_u>> / <<pl_upost>> (<<pl_uvs>>) | <<pl_q>> / <<pl_qpost>> | <<pl_t>> / <<pl_tpost>> |
| Dimple jacket | <<dm_u>> / <<dm_upost>> (<<dm_uvs>>) | <<dm_q>> / <<dm_qpost>> | <<dm_t>> / <<dm_tpost>> |
| Half-pipe coil | <<hp_u>> / <<hp_upost>> (<<hp_uvs>>) | <<hp_q>> / <<hp_qpost>> | <<hp_t>> / <<hp_tpost>> |
| Plain jacket without baffle (Lehrer) | <<lu>> | <<lq>> | <<lt>> |

FIG fig8-duty || Overall coefficient and heat removed at the batch temperature for each jacket, with the solved jacket coefficients and the effective wall area, against the post's values. || Two grouped bar charts: for each jacket the CFD-based overall coefficient and capacity are close to the post's, the plain jacket somewhat higher than the post, the dimple and half-pipe jackets nearly the same. ||

The result is the post's conclusion, sharpened. A jacket-side coefficient <<dm_ratio>> times the assumed value raises the dimple jacket's overall coefficient by only <<dm_uvs>>, because the jacket side was already the smallest resistance. The plain jacket gains most, <<pl_uvs>> in U, because its assumed coefficient was the lowest; with the baffle it removes <<pl_q>> kW against the post's <<pl_qpost>> kW. For the half-pipe, the gain in jacket coefficient is almost cancelled by the uncovered strips between the turns, which, acting as fins, cost <<hp_effloss>> of the area. The ranking of the three jackets is unchanged, and so is the post's main point: to cool R-101 faster, the batch side (agitation) and fouling matter more than the choice of jacket.

CALLOUT For a jacket whose channel has a fixed cross-section, the Gnielinski correlation on the hydraulic diameter gave the jacket-side coefficient within about 10% of the solved value here; use it, not Dittus–Boelter, and leave the coil curvature factor out where a conservative value is wanted. Check how much of the wall the jacket actually covers before taking credit for a high coefficient.

## Limits of the Study

The sections solved are idealizations. The spirally baffled jacket is modelled without leakage through the gap between baffle and shell, which in practice can bypass a large share of the water and is often the main reason plain jackets underperform; the coefficient here is an upper bound for a well-fitted baffle. The half-pipe and spiral channels are straight, so the secondary flow of the real helix is represented only by the correlation's curvature factor. The dimple cell has a uniform gap and cylindrical posts in place of pressed dimples, and its flow direction is aligned with the rows of the pattern; real dimple jackets have a varying gap and a serpentine path with turns. Inlet and outlet nozzles, turns and the entrance length are not modelled, and all three add to the pressure drop and, near the inlet, to the coefficient. The k–ω SST model with a constant turbulent Prandtl number is a standard engineering choice; it was checked against a pipe correlation and a second model, not against measurements on these geometries. Water properties are constant at the mean temperature, so the small effect of the viscosity change near the wall is left out. The heated walls are held at a uniform temperature, while the correlations compared are used for either boundary condition; in turbulent flow at a Prandtl number near 5.5 the difference between uniform temperature and uniform flux is under about 2%. The temperature solver uses first-order upwind convection, which adds numerical diffusion where the flow crosses the mesh in the 3D dimple cell and is a likely part of its mesh sensitivity. The half-pipe arc and the dimple sheet are welded to the vessel and would conduct some heat as fins; treating them as adiabatic is conservative.

## Conclusions

- Periodic sections of the three jackets of R-101, solved with wall-resolved k–ω SST and a periodic temperature solver checked against exact laminar results within <<lam_max>>, gave jacket-side coefficients of <<pl_h>> W/m²K for the plain jacket with a spiral baffle, <<dm_h>> W/m²K for the dimple jacket and <<hp_h>> W/m²K for the half-pipe coil at the post's cooling water flow.
- For the baffled plain jacket and the half-pipe, channels of fixed cross-section, the Gnielinski correlation on the hydraulic diameter was within <<gn_max>> of the CFD; Dittus–Boelter read lower. Curvature was not solved; leaving out the factor 1 + 3.5 D/Dc, as the straight-channel CFD does, is conservative.
- The dimple cell's coefficient was <<dm_vsgn>> above the Gnielinski correlation on twice the gap, at <<dm_fx>> times the friction, so a smooth-channel correlation may undervalue dimple jackets; the cell is idealized and unvalidated, and no published dimple or pillow-plate correlation that could be checked applies to its geometry.
- Three-mesh studies gave grid convergence indices of <<pl_gci>> (plain jacket) and <<hp_gci>> (half-pipe); the dimple cell's two finer meshes differed by <<dm_fm>>. The low-Reynolds-number k–ε model changed the half-pipe's Nusselt number by <<ls_dnu>> but its friction factor by only <<ls_df>>, so the plain and half-pipe coefficients carry about ±10%; the dimple coefficient's uncertainty is not quantified and is at least ±20%.
- The post's assumed coefficients are conservative (for the dimple jacket on the evidence of one unvalidated cell), but because the batch film and fouling dominate, the overall coefficient rises by at most <<u_max>> and the capacity by at most <<q_max>> once the uncovered wall is counted. The post's conclusions stand. The solved fields are published (<<fields_file>>).

## Appendix: Estimating a Jacket for Your Own Reactor

Table 6 lists the steps of the method with this paper's choices. The appendix script below computes the jacket-side coefficient of a plain, dimple or half-pipe jacket from the Gnielinski correlation, then the overall coefficient with the uncovered wall counted as fins, and the cooling capacity. The ratios of CFD to correlation found here can be applied by choice, but they hold only for the geometries and Reynolds numbers of this paper, and the dimple ratio is off unless the user opts in, because the dimple cell is not validated. The full model, with the case generator, meshes, run scripts, temperature solver, post-processing, solver logs and results, can be downloaded with the paper.

TABLE Steps of the method, with this paper's choices and the script that does each.
| Step | This paper | Script |
| Reactor and duty | Vessel, water flow, temperatures, resistances and assumed coefficients from the Insights post; water properties from IAPWS-95 | jacket.py |
| Jacket hardware | Dimensions chosen to carry the post's water at the post's velocities | jacket.py |
| Sections and meshes | One periodic channel or cell per jacket; structured blockMesh meshes at three levels | case.py, meshes.py |
| Flow | Steady RANS, k–ω SST to the wall, periodic flow at fixed mean velocity; low-Re k–ε as a check | case.py, run.py, runqueue.py |
| Heat transfer | Periodic fully developed temperature, eigenvalue problem; checked against exact laminar results | thermal.py, validate.py |
| Results | h, Nu, friction factor, pressure gradient, local h, y⁺, force balance | post.py |
| Checks and duty | Correlations, three meshes and GCI, second model, U and capacity with effective area | summarise.py |
| Use | Jacket coefficient, U and capacity for your own vessel | jacket_appendix.py |

CODE appendix || Jacket-side coefficient, overall coefficient and cooling capacity of a jacketed reactor (Python 3, standard library only).
"""

# ---- derived values used in the text --------------------------------------------------------------------------------
V["hp_pitch_gap"] = f(G_["halfpipe"]["pitch"] * 1000 - G_["halfpipe"]["ID"] * 1000 - 2 * RES["hardware"]["hp_wall"] * 1000, 0)
for p in ("pl", "hp", "dm"):
    fam = FAMS[p]
    if fam in DUTY:
        V[f"{p}_vsdb_abs"] = pc(abs(1 - C_[fam]["h_db"] / DUTY[fam]["h_cfd"]))
for p in ("pl", "hp"):
    V[f"{p}_curvpc"] = pc(C_[FAMS[p]]["curv"] - 1)
V["hp_unc"] = pc(1 - G_["halfpipe"]["covered"])
for _p in ("pl", "hp"):
    _g = MS.get(FAMS[_p], {}).get("gci", {}).get("Nu", {})
    if _g.get("extrapolated"):
        V[f"{_p}_extvs"] = sgn(_g["extrapolated"] * J_KW / G_[FAMS[_p]]["Dh"] / C_[FAMS[_p]]["h_gnielinski"] - 1)
_us = {x: DUTY[x]["u_cfd"] / DUTY[x]["u_post"] - 1 for x in DUTY}; _qs = {x: DUTY[x]["q_cfd"] / DUTY[x]["q_post"] - 1 for x in DUTY}
V["u_max"], V["q_max"] = pc(max(_us.values())), pc(max(_qs.values()))
V["lam_max"] = pc(max(abs(lam[k][-1]["error"]) for k in lam), 1)
V["dm_fx"] = f(DUTY["dimple"]["f_cfd"] / DUTY["dimple"]["f_petukhov"], 1)
_dd = json.load(open(os.path.join(HERE, "..", "..", "..", "assets", "data", "cfd", "jacket", "dimple.json")))
V["dm_umax"] = f(max(v for row in _dd["speed"] for v in row if v is not None) / _dd["ub"], 1)
HW = RES["hardware"]
V["hj_list"] = ", ".join(f"{h:,.0f}" for h in HW["post_hj"][:-1]) + " and " + f"{HW['post_hj'][-1]:,.0f}"
_sec = {k: CASES[f"{k}_fine"]["section"] for k in ("plain", "halfpipe", "dimple")}
V.update(pl_L=f(_sec["plain"]["L"] * 1000, 0), hp_L=f(_sec["halfpipe"]["L"] * 1000, 0), dm_L=f(_sec["dimple"]["L"] * 1000, 0),
         dm_W=f(_sec["dimple"]["width"] * 1000, 0), dm_nposts={4: "four"}.get(_sec["dimple"]["posts"], str(_sec["dimple"]["posts"])),
         hp_weld=f(HW["weld_gap"] * 1000, 0), inlet_mm=f(HW["inlet_d"] * 1000, 1))
_dmf, _dmm = CASES["dimple_fine"], CASES["dimple_medium"]
V["ax_res"] = sci(max(CASES[f"{k}_fine"]["residual_detail"]["axial_turb_max"] for k in ("plain", "halfpipe")))
V["dmf_cross"] = f(_dmf["residual_detail"]["cross_range_all_segments"][1], 2)
V["dmm_cross"] = sci(_dmm["residual_detail"]["cross_max"])
_nb = _dmf["bands_last5"]["Nu"]; V["dmf_nuband"] = "±" + pc((_nb[1] - _nb[0]) / 2 / ((_nb[0] + _nb[1]) / 2), 2)
V["dmf_dplo"], V["dmf_dphi"] = (f"{v:,.0f}" for v in _dmf["bands_last5"]["dp_all_after_500"])
V["val_bal"] = sgn(CASES["pipe_medium"]["force_balance"], 1)
V["hp_effloss"] = pc(1 - DUTY["halfpipe"]["area"]["effective"], 1)
V["dm_ubulk"] = f(_dmf["ub_check"], 3); V["dm_ubdiff"] = pc(1 - _dmf["ub_check"] / _dmf["ub"], 1)
V["gn_max"] = pc(max(abs(DUTY[x]["h_cfd"] / C_[x]["h_gnielinski"] - 1) for x in ("plain", "halfpipe") if x in DUTY), 0)
V["fields_file"] = "chmltech-reactor-jacket-solved-fields.zip"
V["dm_r21"] = f(MS["dimple"]["gci"]["Nu"]["r21"], 2) if "dimple" in MS else "not defined"
# mesh study sentence: depends on whether each study converged monotonically
_ms = []
for p, fam in FAMS.items():
    if fam not in MS: continue
    gc = MS[fam]["gci"]["Nu"]
    nm = {"pl": "plain jacket", "dm": "dimple jacket", "hp": "half-pipe"}[p]
    if MS[fam].get("two_level"):
        fl = MS[fam]["failed"]
        _ms.append(f"The dimple cell's coarsest mesh ({fl['cells']:,} cells) never reached a steady state: after {int(fl['iterations']):,} iterations the Nusselt number was still swinging between {fl['oscillation']['Nu_min']:.0f} and {fl['oscillation']['Nu_max']:.0f} from one segment to the next and the driving pressure gradient had turned unphysical, so that run was stopped and left out. On the two finer meshes the Nusselt number changed by {sgn(gc['change_fine_medium'], 1)}; with two meshes no order or GCI can be defined, and the fine-mesh value carries an uncertainty of at least that change.")
    elif gc["converging"]:
        _ms.append(f"In the {nm} the Nusselt number changed by {sgn(gc['change_medium_coarse'], 1)} from the coarse to the medium mesh and by {sgn(gc['change_fine_medium'], 1)} from the medium to the fine, an observed order of {gc['p']:.1f}.")
    else:
        _ms.append(f"In the {nm} the change from medium to fine ({sgn(gc['change_fine_medium'], 1)}) was not smaller than the change from coarse to medium ({sgn(gc['change_medium_coarse'], 1)}), so no order of convergence can be defined and the finest mesh carries an uncertainty of at least that last change.")
V["ms_text"] = " ".join(_ms)

META["meta"] = fill("CFD of plain, dimple and half-pipe reactor jackets: coefficients of <<pl_h>>, <<dm_h>> and <<hp_h>> W/m²K against the Gnielinski correlation and design values.")
ABSTRACT = fill(ABSTRACT_T)
BODY = fill(BODY_T)
CODE = {"appendix": open(os.path.join(MOD, "jacket_appendix.py"), encoding="utf-8").read().rstrip()}
DOWNLOADS = [  # served from assets/journal/code/
    dict(file="jacket_appendix.py", label="Appendix script", note="Jacket-side coefficient, overall coefficient and cooling capacity of a plain, dimple or half-pipe jacket (Python 3)"),
    dict(file="chmltech-reactor-jacket-cfd-model.zip", label="Full model",
         note="OpenFOAM v1912 case generator, meshing, segmented run, periodic temperature solver and Python post-processing scripts, case set-ups, convergence monitors, solver logs, results and README"),
    dict(file="chmltech-reactor-jacket-solved-fields.zip", label="Solved fields",
         note="Speed, temperature and local heat transfer coefficient of the three jacket sections (JSON)"),
]
