"""Chmltech Online Journal, Vol. 106, Issue 64 (provisional): temperature swings at a mixing tee (published Dec 26 2026).
Numbers come from content/journal/proc/models/mixtee/results.json (summarise.py) and hand.py; <<name>> placeholders are filled by V."""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "models", "mixtee")
R = json.load(open(os.path.join(MOD, "results.json"))); ST, SS, CO, FN, H, S5, SF = R["urans"], R["steady"], R["coarse"], R["fine"], R["hand"], R["urans_fine"], R["steady_fine"]; PUBLISHED = "2026-12-26"
SLUG = "temperature-swings-at-a-mixing-tee-what-steady-cfd-cannot-see"; DIVISION = "Division of Clean Energy Technology Innovation"
def f(x, d=1): return f"{x:,.{d}f}".replace("-", "−")
def p(x, d=0): return f"{100 * x:.{d}f}%"
g = lambda o, a, x: [q for q in o["pts"] if q["a"] == a and q["x"] == x][0]
side = lambda o, x, k: (g(o, 90, x)[k] + g(o, 270, x)[k]) / 2
at, at5, mpa = H["at"], H["at5"], H["mpa"]
wmax = max(q["rms"] for q in FN["pts"]); emax = max(q["er"] for q in FN["pts"] if q["er"])
hs = [abs(q["half"][0] - q["half"][1]) for q in FN["pts"]]
def amp(dT, rms, fr, s, a=at): w = math.sqrt(2) * rms * dT * a[s][fr]; return w, w * mpa[s]
V = dict(cc=f"{CO['cells']:,}", cf=f"{FN['cells']:,}", cst=f"{ST['cells']:,}", itst=f"{SS['it']:,}", wan=f(max(q["wander"] for q in SS["pts"]), 2), mss=f(SS["score"]["mean_mae"], 2), hst=f(ST["cpu"] / 60, 0), dst=f(1e3 * ST["case"]["dt"], 0), tst=f(ST["t0"], 0), rst=max(q["rms"] for q in ST["pts"]), rat=f(FN["cpu"] / 60, 0), mm=f(FN["score"]["mean_mae"], 2), rm=f(FN["score"]["rms_mae"], 3), mmc=f(CO["score"]["mean_mae"], 2), rmc=f(CO["score"]["rms_mae"], 3), mms=f(ST["score"]["mean_mae"], 2), rb=f(100 * FN["score"]["rms_bias"] / (sum(q["er"] for q in FN["pts"] if q["er"] is not None) / FN["score"]["nr"]), 0), rbc=f(100 * CO["score"]["rms_bias"] / (sum(q["er"] for q in CO["pts"] if q["er"] is not None) / CO["score"]["nr"]), 0),
    dt=f(1e3 * FN["case"]["dt"], 0), dtc=f(1e3 * CO["case"]["dt"], 0), t0=f(FN["t0"], 0), t1=f(FN["t1"], 0), tc0=f(CO["t0"], 0), tc1=f(CO["t1"], 0), hc=f(CO["cpu"] / 60, 0), hf=f(FN["cpu"] / 3600, 1), st2=f(side(ST, 2, "mean"), 2), e2=f(side(FN, 2, "em"), 2), f2=f(side(FN, 2, "mean"), 2), st4=f(side(ST, 4, "mean"), 2), e4=f(side(FN, 4, "em"), 2), f4=f(side(FN, 4, "mean"), 2), st10=f(side(ST, 10, "mean"), 2), e10=f(side(FN, 10, "em"), 2), f10=f(side(FN, 10, "mean"), 2),
    top8=f(g(FN, 0, 8)["mean"], 2), etop8=f(g(FN, 0, 8)["em"], 2), stt8=f(g(ST, 0, 8)["mean"], 2), b10=f(g(FN, 180, 10)["mean"], 2), eb10=f(g(FN, 180, 10)["em"], 2), sb10=f(g(ST, 180, 10)["mean"], 2), r4=f(side(FN, 4, "rms"), 2), er4=f(side(FN, 4, "er"), 2), r2=f(side(FN, 2, "rms"), 2), er2=f(side(FN, 2, "er"), 2), pk=f(FN["spec"]["peak"], 1), pkc=f(CO["spec"]["peak"], 1), lo=f(g(FN, 90, 4)["lo"], 2), hi=f(g(FN, 90, 4)["hi"], 2), swing=f(17 * (g(FN, 90, 4)["hi"] - g(FN, 90, 4)["lo"]), 0), maxr=f(FN["peak"]["rms"], 2), maxx=f(FN["peak"]["x"], 1), maxa=f(FN["peak"]["ang"], 0), half=f(max(hs), 2), halfm=f(sum(hs) / len(hs), 3),
    M=f(H["M"], 2), h=f"{round(H['h'], -2):,.0f}", h5=f"{round(H['h5'], -2):,.0f}", ss35=p(at["stainless"]["3.5"]), ss01=p(at["stainless"]["0.1"]), ss03=p(at["stainless"]["0.3"]), cs35=p(at["carbon"]["3.5"]), cs01=p(at["carbon"]["0.1"]), s535=p(at5["stainless"]["3.5"]), s501=p(at5["stainless"]["0.1"]), msst=f(mpa["stainless"], 1), mcs=f(mpa["carbon"], 1), mixf=f(FN["mixed"], 2), mixc=f(CO["mixed"], 2),
    A1=f(amp(100, emax, "3.5", "stainless")[0], 1), A2=f(amp(100, emax, "3.5", "stainless")[1], 0), B1=f(amp(100, emax, "3.5", "stainless", at5)[0], 1), B2=f(amp(100, emax, "3.5", "stainless", at5)[1], 0), C1=f(amp(100, emax, "0.3", "stainless", at5)[0], 0), C2=f(amp(100, emax, "0.3", "stainless", at5)[1], 0), wa=f(math.sqrt(2) * emax * 100, 0), emax=f(emax, 2))
def hi_lo(s): v = float(s.replace("−", "-")); return f"{abs(v):.0f}% too " + ("strong" if v > 0 else "weak") if abs(v) >= 1 else "within 1% of the right strength"
V.update(rbx=hi_lo(V["rb"]), rbcx=hi_lo(V["rbc"]), span=f(FN["t1"] - FN["t0"], 0))
AN = {0: "Top", 90: "Side", 180: "Bottom", 270: "Other side"}
z_ = lambda s: s.replace("−0.00", "0.00")
V["row"] = "\n".join(z_(f"| {AN[a]} | {x} | {f(g(FN, a, x)['em'], 2)} | {f(g(ST, a, x)['mean'], 2)} | {f(g(CO, a, x)['mean'], 2)} | {f(g(FN, a, x)['mean'], 2)} |") for a in (0, 90, 180, 270) for x in (2, 4, 6, 8, 10, 15) if g(FN, a, x)["em"] is not None)
V["row2"] = "\n".join(z_(f"| {AN[a]} | {x} | {f(g(FN, a, x)['er'], 3)} | {f(g(CO, a, x)['rms'], 3)} | {f(g(FN, a, x)['rms'], 3)} |") for a in (0, 90, 180, 270) for x in (2, 4, 6, 8, 10, 15) if g(FN, a, x)["er"] is not None)
hv = lambda o, k: [abs(q[k][0] - q[k][1]) for q in o["pts"]]
for nm, o in (("c", CO), ("f", FN)): V.update({f"hr{nm}": f(sum(hv(o, "half")) / 24, 3), f"hR{nm}": f(max(hv(o, "half")), 2), f"hm{nm}": f(sum(hv(o, "mhalf")) / 24, 3), f"hM{nm}": f(max(hv(o, "mhalf")), 2)})
import importlib.util as _iu
_s = _iu.spec_from_file_location("tee_hand", os.path.join(MOD, "hand.py")); _h = _iu.module_from_spec(_s); _s.loader.exec_module(_h)
def _mpa(k, fr, s="stainless"): return math.sqrt(2) * emax * 100 * _h.pass_ratio(fr, k * H["h"], s) * mpa[s]
V["film"] = "\n".join(f"| {l} | {p(_h.pass_ratio(fr, H['h']))} | " + " | ".join(f(_mpa(k, fr), 0) for k in (1, 2, 3)) + " |" for l, fr in (("3.5 Hz", 3.5), ("1 Hz", 1.), ("0.3 Hz", .3), ("0.1 Hz", .1)))
V.update(spc=f(CO["t1"] - CO["t0"], 0), stc=f(CO["cpu"] / 60, 0), fmin=f(FN["cpu"] / 60, 0), m5=f(S5["score"]["mean_mae"], 2), c5=f"{S5['cells']:,}", msf=f(SF["score"]["mean_mae"], 2), n5=f(side(S5, 4, "mean"), 2), mix5=f(S5["mixed"], 2), r10=f(side(CO, 10, "rms"), 2), r15=f(max(q["rms"] for q in CO["pts"] if q["x"] == 15), 2), bot=f(g(CO, 180, 2)["rms"], 2), botf=f(g(FN, 180, 2)["rms"], 2), c4=f(side(CO, 4, "mean"), 2), swc=f(17 * (g(FN, 90, 4)["hi"] - g(FN, 90, 4)["lo"]), 0), f1=f(_mpa(1, 3.5), 0), f3=f(_mpa(3, .1), 0))
V.update(spr=f(CO["t1"] - CO["t0"], 1), sp20=f(round((CO["t1"] - CO["t0"]) / 5) * 5, 0), cmaxr=f(CO["peak"]["rms"], 2), cmaxx=f(CO["peak"]["x"], 1), fwall=f(_mpa(3, .1) * FN["peak"]["rms"] / emax, 0))
def fill(s):
    for _ in range(3): s = re.sub(r"<<(\w+)>>", lambda m: V[m.group(1)], s)
    return s
META = dict(volume=106, issue=64, title="Temperature Swings at a Mixing Tee: What Steady CFD Cannot See", short_title="Mixing Tees: What Steady CFD Cannot See", meta="Hot and cold water meeting at a pipe tee, solved by steady and time-resolved CFD and compared with a well-known benchmark experiment, with a hand check for the pipe wall.",
    keywords=["mixing tee", "thermal fatigue", "thermal striping", "large-eddy simulation", "RANS", "turbulent mixing", "T-junction", "computational fluid dynamics"])
I = "https://www.chmltech.com/post/"
REFS = {
 'nea': ("OECD Nuclear Energy Agency. (2011). <em>Report of the OECD/NEA–Vattenfall T-junction benchmark exercise</em> (NEA/CSNI/R(2011)5).", "https://one.oecd.org/document/NEA/CSNI/R(2011)5/en/pdf"),
 'westin': ("Westin, J., Veber, P., Andersson, L., ’t Mannetje, C., Andersson, U., Eriksson, J., Henriksson, M., Alavyoon, F., &amp; Andersson, C. (2008). High-cycle thermal fatigue in mixing tees: Large-eddy simulations compared to a new validation experiment. <em>Proceedings of the 16th International Conference on Nuclear Engineering</em> (ICONE16-48731).", "https://doi.org/10.1115/ICONE16-48731"),
 'kamide': ("Kamide, H., Igarashi, M., Kawashima, S., Kimura, N., &amp; Hayashi, K. (2009). Study on mixing behavior in a tee piping and numerical analyses for evaluation of thermal striping. <em>Nuclear Engineering and Design, 239</em>(1), 58–67.", "https://doi.org/10.1016/j.nucengdes.2008.09.005"),
 'brown': ("Bifano, M. F. P., Kummari, S. R., &amp; Brown, R. G. (2014, March 31). <em>Identification of fatigue risk in mixing tees using an operating history based analysis method</em> [Conference paper 47aa]. AIChE Spring Meeting and Global Congress on Process Safety.", "https://aiche.org/conferences/aiche-spring-meeting-and-global-congress-on-process-safety/2014/proceeding/paper/47aa-identification-fatigue-risk-mixing-tees-using-operating-history-based-analysis-method"),
 'codap': ("OECD Nuclear Energy Agency. (2022). <em>NEA CODAP project topical report: A review of the “post-1998” experience with thermal fatigue in heavy water and light water reactor piping components</em> (NEA/CSNI/R(2019)13).", "https://one.oecd.org/document/NEA/CSNI/R(2019)13/en/pdf"),
 'miyoshi': ("Miyoshi, K., Nakamura, A., Utanohara, Y., &amp; Kamaya, M. (2018). Numerical simulation of thermal stress fluctuation at a mixing tee for thermal fatigue problems. <em>Mechanical Engineering Journal, 5</em>(4), 18-00272.", "https://doi.org/10.1299/mej.18-00272"),
 'nesc': ("European Commission Joint Research Centre. (2007). <em>Development of a European procedure for assessment of high cycle thermal fatigue in light water reactors: Final report of the NESC-Thermal Fatigue project</em>.", "https://publications.jrc.ec.europa.eu/repository/handle/JRC37258"),
 'chapuliot': ("Chapuliot, S., Gourdin, C., Payen, T., Magnaud, J. P., &amp; Monavon, A. (2005). Hydro-thermal-mechanical analysis of thermal fatigue in a mixing tee. <em>Nuclear Engineering and Design, 235</em>(5), 575–596.", "https://doi.org/10.1016/j.nucengdes.2004.09.011"),
 'metzner': ("Metzner, K.-J., &amp; Wilke, U. (2005). European THERFAT project: Thermal fatigue evaluation of piping system tee-connections. <em>Nuclear Engineering and Design, 235</em>(2–4), 473–484.", "https://doi.org/10.1016/j.nucengdes.2004.08.041"),
 'wale': ("Nicoud, F., &amp; Ducros, F. (1999). Subgrid-scale stress modelling based on the square of the velocity gradient tensor. <em>Flow, Turbulence and Combustion, 62</em>(3), 183–200.", "https://doi.org/10.1023/A:1009995426001"),
 'menter': ("Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <em>AIAA Journal, 32</em>(8), 1598–1605.", "https://doi.org/10.2514/3.12149"),
 'openfoam': ("OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.", "https://www.openfoam.com/news/main-news/openfoam-v1912"),
 'i31': ("Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).", I + "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"),
}
ABSTRACT = fill("Where a hot stream joins a cold one at a pipe tee, the wall downstream is washed by patches of hot and cold fluid that alternate, often several times a second. The swings can crack the pipe. Can computational fluid dynamics (CFD) predict them? The Vattenfall tee, a published benchmark with water at 19 and 36 °C, was solved in two ways. An averaged turbulence model, the usual choice, gives one fixed temperature at each point and no swing; its mean wall temperatures were off by <<mms>> of the hot-to-cold difference on average. Large-eddy simulation on only <<cc>> cells found the swings. Averaged over about <<sp20>> seconds, their strength differed from the measurements by <<rmc>>, where the measured values reach <<emax>>. A finer mesh with a shorter record did no better, so the result gives the size of the swings and is not converged. The share that reaches the metal depends on the water film and the frequency, and neither is well known near a tee. Neither an averaged model nor a hand estimate should be used to clear a tee for thermal fatigue.")
BODY = fill(r"""
## Introduction

Tees that join a hot and a cold stream are everywhere: a bypass around a heat exchanger, hydrogen quench into a reactor feed, desuperheating, a tempered water loop. The usual design question is how far downstream the streams are mixed. There is a second question, and it is asked less often: what does the pipe wall go through on the way?

Mixing in a tee is not smooth. Large eddies form where the streams meet, and they carry lumps of hot and cold fluid along the wall. The wall is heated and cooled several times a second. Metal that wants to expand and is held in place by the metal behind it is put under stress, and the stress alternates. Enough cycles start a crack. This is thermal striping, or high-cycle thermal fatigue. It has cracked mixing tees in nuclear plants [@miyoshi], and industrial piping is exposed to it too [@brown]. European projects have been devoted to it [@metzner] [@nesc].

Computational fluid dynamics (CFD) is an obvious tool for the job, with a catch. Most industrial CFD is steady: it solves for the average flow and represents the eddies by a turbulence model. Here the eddies are the problem, and the average has removed them. This is known, and it holds even when such a model is marched in time [@brown]. The purpose of this paper is to put numbers on it with free software and a small computer: how good is the average, what does it cost to resolve the swings, and how much of a swing in the water reaches the metal?

## The Benchmark

The experiment was done at the Älvkarleby laboratory of Vattenfall in Sweden, and was the subject of a blind benchmark organized by the OECD Nuclear Energy Agency [@nea]. Cold water at 19 °C flows at 9.0 L/s along a horizontal pipe of 140 mm bore. Hot water at 36 °C joins from above at 6.0 L/s through a branch of 100 mm. The mean velocities are 0.58 and 0.76 m/s, and 0.97 m/s after mixing. Thermocouples 1 mm from the wall recorded the temperature at the top, bottom and both sides of the pipe, from 2 to 20 pipe diameters downstream.

Temperatures are given as T*, which is 0 for the cold inlet and 1 for the hot one. Perfect mixing gives 0.40, the hot share of the flow; the report's far-downstream readings are nearer 0.38. The strength of the swings is given by the root-mean-square (RMS) deviation from the mean. The report shows the measurements as charts. They were read from the charts for this paper, with a reading error of about 0.005 for means and 0.002 for RMS values; the report's own error bars are about 0.03 to 0.045 for means and 0.005 for RMS. Points hidden behind others were left out, which leaves 18 means and 18 RMS values within the length that was modelled.

Twenty-nine groups took part in the benchmark, with meshes from 0.28 to 70.5 million cells. The best results came from large-eddy simulation, although an averaged model of the same family as the one used here also ranked well for the means on 11 million cells. This paper is not blind: the measurements were known before the runs were made.

## What Can Be Said by Hand

Two things are easy. The mixed temperature is a heat balance. The flow pattern follows from the ratio of the momentum of the two streams, Eq. (1) [@kamide]:

TEX M_R = \frac{\rho_m V_m^{2}\,D_m D_b}{\rho_b V_b^{2}\,\pi D_b^{2}/4}

where m is the main pipe and b the branch. Above 1.35 the main flow bends the branch jet onto the near wall; below 0.35 the jet hits the far wall; between the two it runs through the middle of the pipe [@kamide]. Equation (1) gives <<M>> here, a deflected jet.

No comparable hand method gives the size of the swings near the wall. In principle they could be as large as the full difference between the streams. Industry often screens on that difference, and fits sleeves or mixing quills when it exceeds 300 °F, or 167 °C. The authors who report this practice add that the limit has not been validated and may not be on the safe side. They also note that refineries and petrochemical plants do not regularly apply even this limit. Through-wall fatigue cracks were found in one of the two tees they studied, both of which operated below it [@brown].

Nuclear experience points to much lower figures. At the French reactor Civaux-1, water at about 180 °C met water at about 20 °C, and a pipe elbow just after the tee cracked through and leaked. The French operator now treats mixing zones in stainless steel as vulnerable from a difference of 50 °C, where it once used 80 °C [@codap]. These numbers are context. They are not limits to design to.

## The CFD Models

### 4.1 Steady and time-resolved

Both models used OpenFOAM v1912 [@openfoam] on the same geometry: three pipe diameters of main pipe upstream of the tee, 17 downstream, and a branch 350 mm long. The inlet velocities follow power laws matched to the measured ratio of centreline to mean velocity, 1.17 in the main pipe and 1.11 in the branch. They carry no fluctuations of their own; an earlier study of this tee found that inlet conditions had only a minor effect on the swings near the wall [@westin]. Buoyancy was left out. Its strength relative to the flow is about 0.7% in the mixed stream, and the benchmark report also expected it to be negligible [@nea]. The water has constant properties.

The averaged model solves the equations of the mean flow with the k–ω SST turbulence model [@menter], which stands in for all the eddies. This is what is normally meant by steady CFD, and the paper uses the two names for the same thing. Turbulent mixing of heat is tied to turbulent mixing of momentum by the turbulent Prandtl number, which is 1.0 here within the flow, the default of the software, and 0.85 in the wall function. The time-resolved model is a large-eddy simulation: eddies larger than the cells are computed, step by step in time, and only the smaller ones are modelled, with the WALE formula [@wale]. Both use wall functions, so the thin layer next to the wall is not resolved.

### 4.2 Meshes and running time

The coarse mesh has <<cc>> cells of 7.5 mm, and the finer one <<cf>> cells of 5 mm, each with two thin layers along the wall. The averaged model used the coarse mesh. A solver that looks for the steady state directly never settled: over its last 1,000 of <<itst>> iterations the wall temperatures still moved by up to <<wan>> of the difference between the streams. The same model was therefore marched in time, with steps of <<dst>> ms. It came to rest, with no movement left at any thermocouple position after <<tst>> s. That solution is used below. The averaged model was also run on the finer mesh, with a turbulent Prandtl number of 0.85.

The coarse time-resolved run took steps of <<dtc>> ms and was averaged over <<spr>> s of flow, after 4 s that were left out. The finer one took steps of <<dt>> ms and was averaged over <<span>> s. Both started from the last field of the discarded runs described below, so the flow was already developed. On one processor core the coarse run took <<stc>> minutes and the finer one <<hf>> hours. Those earlier runs, started from rest, had cost another 39 minutes on the coarse mesh and 1.7 hours on the finer one. The averaged model took <<hst>> minutes, so on this mesh it was not much cheaper. By the standards of the benchmark both meshes are very small. The time steps are also longer than those of any entry: the fastest fluid crosses up to nearly four cells in one step at a few places near the tee. The convection scheme for temperature is a limited second-order one, which damps the sharpest swings.

A first set of runs had to be thrown away. The temperature equation had been solved to a loose tolerance, and heat was not conserved: far downstream, where the mixed temperature must be 0.40, the flow averaged 0.43 to 0.45. An averaged run on the finer mesh failed the same check and was replaced. Nothing in the pictures looked wrong. With a tight tolerance the figure at 11 diameters is <<mixc>> on both meshes.

Averages over a few seconds are not exact. A simple test is to compare the first and second halves of the record. On the coarse mesh the RMS values differ by <<hrc>> on average and <<hRc>> at worst, and the means by <<hmc>> and <<hMc>>. On the finer mesh, with less than a third of the record, the RMS values differ by <<hrf>> and <<hRf>>, and the means by <<hmf>> and <<hMf>>. Differences between the two runs that are smaller than this mean nothing.

## Results

### 5.1 The average

Figure 1 shows the plane through both pipes. The steady answer is a smooth layer of hot water that thins slowly. At any instant the real picture is different: lobes of hot and cold water with sharp edges. Averaged over time, those lobes mix the streams far faster than the steady model does.

FIG fig1-tee || Temperature on the plane through the two pipes, with distance from the tee in pipe diameters: (a) steady CFD; (b) time-resolved CFD at one instant; (c) time-resolved CFD averaged over 6 s. Panel (a) is from the coarse mesh, (b) and (c) from the finer one. || Three views of a tee, blue for cold and red for hot. In the steady view a hot layer hugs the top of the pipe for many diameters with a smooth boundary. In the instantaneous view the boundary breaks into rolling lumps within two diameters. In the averaged view the hot layer fades to an even colour much sooner than in the steady view. ||

Table 1 and Figure 2 make the comparison at the wall. The steady model is off by <<mms>> on average, as a fraction of the difference between the streams. At the sides of the pipe, four diameters down, it gives <<st4>> where the measured average of the two sides is <<e4>>. At the bottom, ten diameters down, it gives <<sb10>> against <<eb10>>. It would tell a designer that the streams stay apart much longer than they do. Changing the mesh and the turbulent Prandtl number together, to a finer mesh and a lower number, did not change this: the error stayed at <<m5>>, and the sides at four diameters read <<n5>>.

The time-resolved run is off by <<mmc>> on average on the coarse mesh and <<mm>> on the finer one. The finer run lets the hot stream reach the sides too soon: <<f4>> against <<e4>>, four diameters down.

TABLE Mean wall temperature T* at the thermocouples with a readable measurement.
| Position | Diameters | Measured | Steady | Coarse mesh | Finer mesh |
<<row>>

FIG fig2-mean || Mean wall temperature along the pipe at four positions around it. The dotted line is perfect mixing. || Four panels. Measured squares fall from 0.6 toward 0.4 at the top and rise from near zero toward 0.4 at the sides and bottom. The two time-resolved lines follow them, a little high at the top. The dashed steady line lags far behind at the sides and bottom. ||

### 5.2 The swings

The steady model says nothing about swings. Its RMS is zero even though it was marched in time: the turbulence model damps the eddies until nothing moves.

The time-resolved model finds them. The measured RMS peaks at about <<emax>> at the sides, four diameters down, and dies away over the next ten (Table 2 and Figure 3). The runs follow that rise and fall at all four positions. The average difference from the measurements is <<rmc>> on the coarse mesh, or about a fifth of the average swing, and <<rm>> on the finer one. Overall the swings come out <<rbcx>> on the coarse mesh and <<rbx>> on the finer one. At the bottom of the pipe, two diameters down, the measurements show almost no swing (0.003) and the runs give <<bot>> and <<botf>>.

Refining the mesh did not improve the match, for the swings or for the means. Part of the difference is the shorter record of the finer run, and part is real: both runs overstate most of the swings close to the tee. The team behind the experiment saw such an excess on coarse meshes and put it down to the cells near the wall [@westin], and several far larger simulations in the benchmark show it at the sides too [@nea]. The good averages of the coarse run should be read as partly fortunate.

TABLE Strength of the swings, as the RMS of T*, measured and by time-resolved CFD. Steady CFD gives zero everywhere.
| Position | Diameters | Measured | Coarse mesh | Finer mesh |
<<row2>>

The swings at any one point are far larger than the RMS suggests. At the side wall, four diameters down, the water temperature on the finer mesh ranged from T* of <<lo>> to <<hi>>, a span of <<swing>> °C out of the 17 °C available.

FIG fig3-rms || Strength of the temperature swings near the wall, as the RMS of T*, at four positions around the pipe. Steady CFD gives zero. || Four panels. At the top the measured values fall steadily from 0.15. At the sides they peak near 0.18 to 0.19 at four diameters. At the bottom they rise from zero to about 0.13 at six diameters. Both time-resolved lines follow these shapes. The dashed steady line lies on zero. ||

The thermocouples were not placed at the worst point. The largest RMS solved anywhere along the wall is about <<maxr>> on the finer mesh, at <<maxx>> diameters from the tee and <<maxa>>° around from the top, and <<cmaxr>> on the coarse mesh, at <<cmaxx>> diameters. Both are well above the largest value at a sensor. A CFD run covers the whole wall and a row of sensors does not.

### 5.3 How fast

The benchmark analysis found strong peaks near 3.5 Hz in the measured velocities and at some of the thermocouples [@nea], and the earlier tests on the same rig found one at 3 to 4 Hz in the velocity [@westin]. The solved temperature at the side walls, two diameters down, swings more slowly (Figure 4). On the finer mesh the energy is spread from about 0.5 to 4 Hz, with the highest point at <<pk>> Hz. On the coarse mesh most of it lies in a broad hump below 2 Hz. A record of 6 s resolves frequency only roughly, and the two quantities differ, since the reported peaks are clearest in the velocity. The runs therefore show that a wide band of frequencies is present. They do not establish which one dominates. The frequency matters because it decides how much of the swing reaches the metal.

FIG fig4-swing || (a) Six seconds of the solved water temperature 1 mm from the side wall, two diameters from the tee, on the finer mesh, with the steady answer. (b) Spectrum of the swings at the two side positions; the band is the measured peak. (c) Share of a swing in the water that reaches the metal surface, by Eq. (2). || Panel (a): a jagged trace that jumps between near zero and more than half, with a flat dashed line near zero for the steady model. Panel (b): two humps, the coarse mesh lowest in frequency, the finer mesh higher, both to the left of a shaded band from 3 to 4 hertz. Panel (c): three curves falling with frequency; at 3.5 hertz stainless steel sees under a tenth of the swing, and about a quarter when the velocity is five times higher. ||

## From the Water to the Metal

### 6.1 Damping

The water temperature is not the metal temperature. Heat has to cross the film of slower water at the wall and then warm the steel, and there is little time for it. For a thick wall and a sine wave of frequency f, conduction theory gives the ratio of the swing at the metal surface to the swing in the water:

TEX \phi = \left(1+\frac{2}{b}+\frac{2}{b^{2}}\right)^{-1/2},\qquad b=\frac{h}{k\sqrt{\pi f/a}}

with h the heat transfer coefficient of the film, k the conductivity of the metal and a its thermal diffusivity. In this pipe h is about <<h>> W/m²K from the Dittus–Boelter equation. For stainless steel Eq. (2) gives <<ss35>> at 3.5 Hz and <<ss01>> at 0.1 Hz. For carbon steel, which conducts better, it gives <<cs35>> and <<cs01>>. Slow swings get through best. At low frequencies the heat reaches the far side of the wall and the thick-wall assumption ends: near 0.01 Hz for a 10 mm stainless wall, but near 0.1 Hz for a 3 mm stainless wall or a 7 mm carbon steel wall. The metal then follows the water more closely than Eq. (2) says.

Dittus–Boelter describes a long straight pipe. Close to a tee the heat transfer is higher, and it varies in time with the same eddies that carry the temperature. Factors of two and three are tried below; they are chosen for illustration and were not measured. The value also belongs to the benchmark's cool water: at 60 °C it is about a third higher. A higher velocity raises it as well: at five times the velocity h is about <<h5>> W/m²K. The figures above are therefore on the low side, and Eq. (2) must not be used to dismiss a tee.

### 6.2 Stress

A thin skin that is heated and cannot expand carries the stress of Eq. (3):

TEX \sigma = \frac{E\,\alpha\,\Delta T}{1-\nu}

which is <<msst>> MPa for each degree in stainless steel and <<mcs>> MPa in carbon steel. The streams of the benchmark tee differ by only 17 °C. Take a stainless steel tee in a plant in Vancouver, BC, with the same flow pattern and streams that differ by 100 °C. An RMS of <<emax>>, the largest measured at a sensor, is a sine wave with an amplitude of about <<wa>> °C in the water. Table 3 gives the stress amplitude at the metal surface for three values of the film coefficient.

TABLE Stress amplitude (MPa) at the surface of a stainless steel wall for streams 100 °C apart, by Eqs. (2) and (3), when all of the swing is at one frequency. The film coefficient is one, two and three times the Dittus–Boelter value.
| Frequency | Share reaching the metal, 1× film | 1× film | 2× film | 3× film |
<<film>>

The same water temperatures lead to anything from <<f1>> to <<f3>> MPa, depending on a frequency and a film coefficient that are both uncertain. They are nominal values for smooth metal. Welds, notches and rough surfaces raise the local stress and lower the strength. The swings have peaks above the sine wave, the worst place on the wall sees a stronger swing than any sensor did, and the pipe also carries pressure, weight, thermal expansion loads and any stratification. None of these is in Table 3, and Table 3 is not an upper limit.

This is an illustration of what matters and not a fatigue assessment. It gives no ground for accepting a tee. That decision belongs with a piping stress engineer and the design code. Published analyses of real tees show what it involves [@chapuliot].

## What This Means in Practice

- **Know which question is being asked.** For the mixed temperature, a heat balance is enough. For the distance to mix, this averaged model on these meshes erred on the long side by a wide margin. For swings, it has no answer.
- **Screen on the temperature difference, and set the limit low.** The 300 °F habit has no validation behind it, and a tee has cracked below it [@brown]. The French nuclear operator looks at stainless steel mixing zones from 50 °C [@codap]. Take the limit from your own code or specialist.
- **If CFD is to say anything about swings, use a time-resolved model.** The coarse run here took about an hour and showed at once that the tee has large swings, where they are, and roughly how strong. Then refine and see whether the answer moves [@i31]; here it did, and a design decision that hung on the exact figure would need meshes of the size used in the benchmark.
- **Save the temperature history at the wall, not just its RMS.** The slow part of the signal reaches the metal best, and it needs a long run to show up. Ten seconds holds only one cycle at 0.1 Hz. Compare the two halves of the record before trusting either.
- **Do not weld in the swing zone.** Here the swings are strongest within about eight pipe diameters of the tee. They do not stop there: at ten diameters the RMS is still 0.06 to 0.07, so eight diameters is not a safe distance. Welds and thickness changes in this stretch are the first places to inspect.
- **Check the heat balance far downstream.** It takes a minute and catches a badly converged run.
- **Watch the part-load cases.** A small hot flow into a large cold one, or a leaking bypass valve, can put the jet on the wall and swing it slowly.

CALLOUT A steady CFD picture of a mixing tee looks calm because the calculation has averaged the swings away. It is not evidence that the wall is safe.

## Limits

- **One tee, one flow ratio.** The jet here is deflected and runs through the middle of the pipe. Wall jets and jets that hit the far wall behave differently and were not run.
- **Small meshes and long time steps.** The results are not independent of the mesh, and the frequencies are only roughly known. The team behind the experiment found that coarse meshes overpredict the swings close to the tee [@westin].
- **Short averages.** The two records are about <<sp20>> and <<span>> seconds long. Swings slower than about 0.3 Hz are not captured reliably.
- **No inlet turbulence, no buoyancy, constant properties.** With a larger temperature difference or a slower flow, buoyancy would keep the hot water at the top.
- **The wall was not solved.** It was treated as insulated, and the metal temperature comes from Eq. (2) with an assumed film coefficient.
- **One averaged model.** The result is for this model on these meshes. The benchmark entry mentioned in Section 2 shows that such a model can do much better for the means on a far finer mesh. It still gives no swings. The solver that never settled gave means that were somewhat closer to the measurements (<<mss>> on average), but its answer depended on when it was stopped.
- **Readings from charts.** The measured values were read from printed figures.

## Conclusions

- An averaged turbulence model of the Vattenfall tee, on small meshes, gave mean wall temperatures that were off by <<mms>> of the difference between the streams, with too little mixing, and no information on swings.
- Large-eddy simulation with only <<cc>> cells gave means within <<mmc>> and swings within <<rmc>> on average, from about <<sp20>> seconds of flow and about an hour on one processor core. With <<cf>> cells and <<span>> seconds the figures were <<mm>> and <<rm>>. The runs show the size of the swings and are not converged.
- The solved swings cover a broad band of frequencies up to about 4 Hz. The dominant one was not settled.
- The stress in the wall depends as much on the film coefficient and the frequency as on the swing itself. For streams 100 °C apart, the examples in Table 3 run from <<f1>> to <<f3>> MPa. That is not an upper limit: with the largest swing solved anywhere on the wall, the last figure becomes about <<fwall>> MPa, before any allowance for welds, peaks or other loads.
- Neither an averaged CFD model nor a hand estimate should be used to rule out thermal fatigue at a mixing tee.

## Data and Code

The hand calculations, the case set-up and meshing script, the program that records the wall temperatures, the values read from the benchmark charts, the results and the figure script are in the model package. The solved fields are too large to include and can be regenerated with the scripts.
""")
DOWNLOADS = [dict(file="chmltech-mixing-tee-cfd-model.zip", label="Model package", note='Hand checks and benchmark data (Python 3), case set-up for OpenFOAM v1912, wall-temperature recorder and post-processing scripts, results and trimmed logs, with README')]
_SYM = {}
if _SYM: BODY = "\n".join(l if l.startswith(("TEX ", "FIG ", "|", "TABLE")) else re.sub("|".join(map(re.escape, _SYM)), lambda m: _SYM[m.group(0)], l) for l in BODY.split("\n"))
LIVE = {"fig1-tee": "tee64"}
if __name__ == "__main__": print(len(re.sub(r"<[^>]+>", " ", BODY).split()), len(ABSTRACT.split()))
