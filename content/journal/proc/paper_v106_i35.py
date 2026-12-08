"""Chmltech Online Journal, Vol. 106 (issue number set at integration, ISSUE below): Can a Physics-Informed Neural Network
Replace a CFD Solver? Three Tests Against a Conventional Solver.

Tests: (1) 1D steady convection-diffusion with an exact solution, Pe 1 to 200, PINN against central and upwind finite
differences, with a hyperparameter study at Pe = 50; (2) the lid-driven cavity at Re = 100, PINN against OpenFOAM v1912
(simpleFoam) on 32, 64 and 128 cells a side and against Ghia et al. (1982); (3) inverse problems: Pe from 12 noisy
readings (1D) and Re from 25 noisy velocity readings (cavity), PINN against least squares with a conventional solver.
Every number comes from content/journal/proc/models/pinn/results.json (summarise.py); placeholders <<name>> are filled by
V below. Figure 2 is interactive (content/journal/live/pinn.html, assets/js/pinn.js); fig2-explorer.svg is its print and
no-script version."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "models", "pinn")
RES = json.load(open(os.path.join(MOD, "results.json")))

ISSUE = 35                      # Vol. 106 Issue 35 (set at integration, Dec 8 2026)
PUBLISHED = "2026-12-08"
SLUG = "can-a-physics-informed-neural-network-replace-a-cfd-solver-three-tests-against-a-conventional-solver"
DIVISION = "Division of Artificial Intelligence and Machine Learning"
LIVE = {"fig2-explorer": "pinn"}

NUMW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 12: "twelve"}
def nw(n): return NUMW.get(n, str(n))
def st_median(a): a = sorted(a); n = len(a); return a[n // 2] if n % 2 else 0.5 * (a[n // 2 - 1] + a[n // 2])
def f(x, d=2): return f"{x:,.{d}f}".replace("-", "−")
def pc(x, d=1): return f"{x * 100:.{d}f}%"
def sci(x, d=1):
    if x == 0: return "0"
    e = int(math.floor(math.log10(abs(x)))); m = x / 10 ** e
    if round(m, d) >= 10: m /= 10; e += 1
    return f"{m:.{d}f} × 10^{e}"
def k(n): return f"{n:,}"
def tm(s):
    """CPU time in words: ms below 1 s, s below 2 min, min below 2 h"""
    if s < 1e-3: return f"{s * 1e6:.0f} µs"
    if s < 1: return f"{s * 1e3:.2g} ms" if s < 0.01 else f"{s * 1e3:.0f} ms"
    if s < 120: return f"{s:.0f} s" if s >= 10 else f"{s:.1f} s"
    if s < 7200: return f"{s / 60:.0f} min"
    return f"{s / 3600:.1f} h"
def ratio(x):
    """two significant figures, with thousands separators"""
    e = int(math.floor(math.log10(x))); return f"{round(x, 1 - e):,.0f}"


V = {}
FD = RES["fd1d"]; FW = RES["fwd1d"]; M1 = RES["match1d"]; HY = RES["hyper1d"]; I1 = RES["inv1d"]
FO = RES["foam"]; CP = RES["cav_pinn"]; IC = RES["inv_cav"]
def fdr(pe, n, sch="central"): return next(r for r in FD if r["Pe"] == pe and r["n"] == n and r["scheme"] == sch)

# ---- machine ----
V.update(cpu=RES["machine"]["cpu"].replace("(R)", "").replace("Processor @ ", "processor at ").replace("GHz", " GHz"), torch=RES["software"]["torch"].split("+")[0])
# ---- 1D forward ----
for pe in (1, 10, 50, 200):
    s = FW[str(pe)]; m = M1[str(pe)]
    V.update({f"p{pe}_lo": sci(s["max_abs"]["min"]), f"p{pe}_hi": sci(s["max_abs"]["max"]), f"p{pe}_med": sci(s["max_abs"]["median"]),
              f"p{pe}_cpu": tm(s["cpu_s"]["median"]), f"p{pe}_cpulo": tm(s["cpu_s"]["min"]), f"p{pe}_cpuhi": tm(s["cpu_s"]["max"]),
              f"p{pe}_fdn": k(m["fd_n"]) if m["fd_n"] else "–", f"p{pe}_fdcpu": tm(m["fd_cpu"]) if m["fd_cpu"] else "–",
              f"p{pe}_ratio": ratio(m["ratio"]) if m["ratio"] else "–",
              f"p{pe}_loss": sci(s["final_loss"]["median"])})
    for n in (161, 641, 2561):
        V[f"fd{pe}_{n}"] = sci(fdr(pe, n)["max_abs"]); V[f"fdnode{pe}_{n}"] = sci(fdr(pe, n)["node_max_abs"])
        V[f"up{pe}_{n}"] = sci(fdr(pe, n, "upwind")["max_abs"])
    V[f"fdcpu{pe}_641"] = tm(fdr(pe, 641)["cpu_s"]); V[f"fdcpu{pe}_5121"] = tm(fdr(pe, 5121)["cpu_s"])
V["p200_fail"] = f(FW["200"]["max_abs"]["median"], 2)
V["p200_loss_fail"] = f(FW["200"]["final_loss"]["median"], 2)
X2 = FW["200_n2001"]["runs"]
V.update(x2_cpu=tm(FW["200_n2001"]["cpu_s"]["median"]), x2_a=sci(min(r["max_abs"] for r in X2)), x2_b=sci(sorted(r["max_abs"] for r in X2)[1]),
         x2_c=f(max(r["max_abs"] for r in X2), 2), x2_nok=nw(sum(1 for r in X2 if r["max_abs"] < 1e-3)) if sum(1 for r in X2 if r["max_abs"] < 1e-3) > 1 else "one",
         x2_lossok=sci(min(r["final_loss"] for r in X2)), x2_lossbad=f(max(r["final_loss"] for r in X2), 2))
V["fdcpu_all_hi"] = tm(max(r["cpu_s"] for r in FD)); V["fdcpu_all_lo"] = tm(min(r["cpu_s"] for r in FD))
V["layer200"] = f(1 / 200, 3)
_L2 = RES["pe200_line"]
V.update(l_a=f(st_median([r["a"] for r in _L2]), 2), l_b=f(st_median([r["b"] for r in _L2]), 2), l_res=f(st_median([r["resid"] for r in _L2]), 2), l_bc=f(st_median([r["bc"] for r in _L2]), 2))
FE = RES["foam_err"]
V.update(fe_full=pc(FE["full"]["err128"]), fe_pfull=f(FE["full"]["order"], 1), fe_nc=pc(FE["no_corners"]["err128"]), fe_pnc=f(FE["no_corners"]["order"], 1))
_nr = [r["max_abs"] / r["node_max_abs"] for r in FD if r["scheme"] == "central" and r["n"] >= 161 and r["Pe"] <= 50]
V.update(node_lo=f"{min(_nr):.0f}", node_hi=f"{max(_nr):.0f}")
# ---- hyperparameters ----
B = HY["baseline"]
V.update(hy_lo=sci(RES["hyper1d_spread"]["min"]), hy_hi=sci(RES["hyper1d_spread"]["max"]), hy_ratio=f"about {round(RES['hyper1d_spread']['ratio'], -2):,.0f}" if RES['hyper1d_spread']['ratio'] > 150 else f"{RES['hyper1d_spread']['ratio']:.0f}",
         hy_n=str(RES["hyper1d_spread"]["nruns"]), hy_ncfg=nw(len([k_ for k_ in HY if HY[k_]])),
         hy_adam_lo=sci(HY["adamonly"]["max_abs"]["min"]), hy_adam_hi=sci(HY["adamonly"]["max_abs"]["max"]), hy_adam_cpu=tm(HY["adamonly"]["cpu_s"]["median"]),
         hy_n51_bad=sci(HY["n51"]["max_abs"]["max"]), hy_n51_good=sci(sorted(r["max_abs"] for r in HY["n51"]["runs"])[1]),
         hy_n801=sci(HY["n801"]["max_abs"]["median"]), hy_n801_cpu=tm(HY["n801"]["cpu_s"]["median"]),
         hy_base_seed_ratio=f"{B['max_abs']['max'] / B['max_abs']['min']:.0f}",
         hy_w16=sci(HY["w16"]["max_abs"]["median"]), hy_w64=sci(HY["w64"]["max_abs"]["median"]),
         hy_lr2=sci(HY["lr1e-2"]["max_abs"]["max"]), hy_lr4=sci(HY["lr1e-4"]["max_abs"]["median"]))
# ---- 1D inverse ----
V.update(i1_true=f(I1["Pe_true"], 0), i1_n=nw(I1["ndata"]), i1_noise=pc(I1["noise"], 0),
         i1_perr_lo=f(I1["pinn_err"]["min"], 1), i1_perr_hi=f(I1["pinn_err"]["max"], 1),
         i1_ferr_lo=f(I1["fit_err"]["min"], 1), i1_ferr_hi=f(I1["fit_err"]["max"], 1),
         i1_se=f(2 * I1["fit"][0]["se"] / I1["Pe_true"] * 100, 1),
         i1_seed=f(I1["seed_spread_pct"]["max"], 2), i1_vs_lo=f(I1["pinn_vs_fit_pct"]["min"], 1), i1_vs_hi=f(I1["pinn_vs_fit_pct"]["max"], 1),
         i1_pcpu=tm(I1["pinn_cpu"]["median"]), i1_fcpu=tm(I1["fit_cpu"]["median"]), i1_nfev=str(max(r["nfev"] for r in I1["fit"])),
         i1_ratio=ratio(I1["pinn_cpu"]["median"] / I1["fit_cpu"]["median"]))
# ---- cavity ----
for n in (32, 64, 128):
    r = FO[str(n)]
    V.update({f"of{n}_cpu": tm(r["cpu_s"]), f"of{n}_it": k(r["iterations"]), f"of{n}_ghia": f(r["ghia_rms"], 4), f"of{n}_umin": f(r["umin"], 4)})
V["of_zero"] = str(sum(FO[n]["zero_iteration_solves"] for n in FO))
CB, C10 = CP.get("base"), CP.get("bc10")
if CB:
    V.update(cb_l2lo=pc(CB["l2_vs_foam128"]["min"]), cb_l2hi=pc(CB["l2_vs_foam128"]["max"]), cb_l2med=pc(CB["l2_vs_foam128"]["median"]),
             cb_ghlo=f(CB["ghia_rms"]["min"], 3), cb_ghhi=f(CB["ghia_rms"]["max"], 3), cb_ghmax=f(CB["ghia_max"]["max"], 3),
             cb_uminlo=f(min(r["umin"] for r in CB["runs"]), 3), cb_uminhi=f(max(r["umin"] for r in CB["runs"]), 3),
             cb_cpu=tm(CB["cpu_s"]["median"]), cb_cpulo=tm(CB["cpu_s"]["min"]), cb_cpuhi=tm(CB["cpu_s"]["max"]),
             cb_wall=pc(CB["l2_wall_band"]["median"]), cb_int=pc(CB["l2_interior"]["median"]), cb_top=pc(CB["l2_top_band"]["median"]),
             cb_pde=sci(CB["final_pde"]["median"]), cb_bc=sci(CB["final_bc"]["median"]), cb_params=k(CB["params"]), cb_nint=k(CB["nint"]),
             cb_adam=k(CB["adam"]), cb_ratio=ratio(CB["cpu_s"]["median"] / FO["128"]["cpu_s"]), cb_ratio32=ratio(CB["cpu_s"]["median"] / FO["32"]["cpu_s"]), cb_ratio64=ratio(CB["cpu_s"]["median"] / FO["64"]["cpu_s"]),
             cb_lb=k(max(r["lbfgs_iter"] for r in CB["runs"])),
             cb_absw=f(min(r["abs_wall"] for r in CB["runs"]), 3) + " to " + f(max(r["abs_wall"] for r in CB["runs"]), 3),
             cb_absi=f(min(r["abs_interior"] for r in CB["runs"]), 3) + " to " + f(max(r["abs_interior"] for r in CB["runs"]), 3),
             cb_maxerr=f(min(r["max_abs_err"] for r in CB["runs"]), 2) + " to " + f(max(r["max_abs_err"] for r in CB["runs"]), 2),
             cb_weak=f"{100 * (1 - st_median([r['umin'] for r in CB['runs']]) / FO['128']['umin']):.0f}%")
    # which OpenFOAM mesh matches the PINN's error against the 128 x 128 solution
if C10:
    V.update(c10_l2med=pc(C10["l2_vs_foam128"]["median"]), c10_l2lo=pc(C10["l2_vs_foam128"]["min"]), c10_l2hi=pc(C10["l2_vs_foam128"]["max"]), c10_wall=pc(C10["l2_wall_band"]["median"]),
             c10_int=pc(C10["l2_interior"]["median"]), c10_ghlo=f(C10["ghia_rms"]["min"], 3), c10_ghhi=f(C10["ghia_rms"]["max"], 3),
             c10_pde=sci(C10["final_pde"]["median"]), c10_bc=sci(C10["final_bc"]["median"]), c10_cpu=tm(C10["cpu_s"]["median"]))
# OpenFOAM coarse meshes against the 128 x 128 solution, for scale (computed in summarise.py)
OFE = RES.get("foam_vs128", {})
for n in ("32", "64"):
    if n in OFE: V[f"of{n}_l2"] = pc(OFE[n])
FC = IC["foam"]
V.update(ic_n=str(IC["data"]["ndata"]), ic_noise=pc(IC["data"]["noise"], 0), fc_re=f(FC["Re_est"], 1), fc_err=f(abs(FC["err_pct"]), 1),
         fc_ns=nw(FC["nsolves"]), fc_cpu=tm(FC["cpu_s"]))
if IC["pinn"]:
    V.update(ic_relo=f(min(p["Re_est"] for p in IC["pinn"]), 1), ic_rehi=f(max(p["Re_est"] for p in IC["pinn"]), 1),
             ic_errlo=f(IC["pinn_err"]["min"], 1), ic_errhi=f(IC["pinn_err"]["max"], 1), ic_cpu=tm(IC["pinn_cpu"]["median"]),
             ic_l2lo=pc(min(p["l2_vs_foam128"] for p in IC["pinn"])), ic_l2hi=pc(max(p["l2_vs_foam128"] for p in IC["pinn"])),
             ic_ratio=ratio(IC["pinn_cpu"]["median"] / FC["cpu_s"]))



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
    title="Can a Physics-Informed Neural Network Replace a CFD Solver? Three Tests Against a Conventional Solver",
    short_title="PINNs Against a Conventional Solver",
    meta=None,
    keywords=["physics-informed neural network", "PINN", "computational fluid dynamics", "scientific machine learning",
              "lid-driven cavity", "convection-diffusion", "inverse problem", "OpenFOAM"],
)

REFS = {
    'raissi': ('Raissi, M., Perdikaris, P., &amp; Karniadakis, G. E. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. <em>Journal of Computational Physics, 378</em>, 686–707.',
        'https://doi.org/10.1016/j.jcp.2018.10.045'),
    'karniadakis': ('Karniadakis, G. E., Kevrekidis, I. G., Lu, L., Perdikaris, P., Wang, S., &amp; Yang, L. (2021). Physics-informed machine learning. <em>Nature Reviews Physics, 3</em>(6), 422–440.',
        'https://doi.org/10.1038/s42254-021-00314-5'),
    'wang21': ('Wang, S., Teng, Y., &amp; Perdikaris, P. (2021). Understanding and mitigating gradient flow pathologies in physics-informed neural networks. <em>SIAM Journal on Scientific Computing, 43</em>(5), A3055–A3081.',
        'https://doi.org/10.1137/20M1318043'),
    'wang22': ('Wang, S., Yu, X., &amp; Perdikaris, P. (2022). When and why PINNs fail to train: A neural tangent kernel perspective. <em>Journal of Computational Physics, 449</em>, 110768.',
        'https://doi.org/10.1016/j.jcp.2021.110768'),
    'krishna': ('Krishnapriyan, A. S., Gholami, A., Zhe, S., Kirby, R. M., &amp; Mahoney, M. W. (2021). Characterizing possible failure modes in physics-informed neural networks. <em>Advances in Neural Information Processing Systems, 34</em> (NeurIPS 2021).',
        'https://arxiv.org/abs/2109.01050'),
    'grossmann': ('Grossmann, T. G., Komorowska, U. J., Latz, J., &amp; Schönlieb, C.-B. (2024). Can physics-informed neural networks beat the finite element method? <em>IMA Journal of Applied Mathematics, 89</em>(1), 143–174.',
        'https://doi.org/10.1093/imamat/hxae011'),
    'mcgreivy': ('McGreivy, N., &amp; Hakim, A. (2024). Weak baselines and reporting biases lead to overoptimism in machine learning for fluid-related partial differential equations. <em>Nature Machine Intelligence, 6</em>(10), 1256–1269.',
        'https://doi.org/10.1038/s42256-024-00897-5'),
    'ghia': ('Ghia, U., Ghia, K. N., &amp; Shin, C. T. (1982). High-Re solutions for incompressible flow using the Navier–Stokes equations and a multigrid method. <em>Journal of Computational Physics, 48</em>(3), 387–411.',
        'https://doi.org/10.1016/0021-9991(82)90058-4'),
    'kingma': ('Kingma, D. P., &amp; Ba, J. (2015). Adam: A method for stochastic optimization. <em>3rd International Conference on Learning Representations</em> (ICLR 2015).',
        'https://arxiv.org/abs/1412.6980'),
    'liu89': ('Liu, D. C., &amp; Nocedal, J. (1989). On the limited memory BFGS method for large scale optimization. <em>Mathematical Programming, 45</em>, 503–528.',
        'https://doi.org/10.1007/BF01589116'),
    'pytorch': ('Paszke, A., et al. (2019). PyTorch: An imperative style, high-performance deep learning library. <em>Advances in Neural Information Processing Systems, 32</em> (NeurIPS 2019).',
        'https://arxiv.org/abs/1912.01703'),
    'openfoam': ('OpenCFD Ltd. (2019). <em>OpenFOAM v1912 release notes</em>. OpenCFD.',
        'https://www.openfoam.com/news/main-news/openfoam-v1912'),
    'patankar': ('Patankar, S. V. (1980). <em>Numerical heat transfer and fluid flow</em>. Hemisphere.', ''),
    'cfd1': ('Lee, Q. F. (2026). What CFD is, and when it is worth paying for. <em>Chmltech Insights</em> (CFD series, Part 1).',
        'https://www.chmltech.com/post/what-cfd-is-and-when-it-is-worth-paying-for'),
    'cfdmesh': ('Lee, Q. F. (2026). The CFD mesh: Why the same problem gives different answers. <em>Chmltech Insights</em> (CFD series, Part 3).',
        'https://www.chmltech.com/post/the-cfd-mesh-why-the-same-problem-gives-different-answers'),
    'cfdtrust': ('Lee, Q. F. (2026). Can you trust it? Checking CFD against hand calculations. <em>Chmltech Insights</em> (CFD series, Part 5).',
        'https://www.chmltech.com/post/can-you-trust-cfd-checking-it-against-hand-calculations'),
    'i25': ('Lee, Q. F. (2026). AI surrogate models for CFD: Answers in milliseconds instead of hours, and where they fail. <em>Chmltech Online Journal, 106</em>(25).',
        'https://www.chmltech.com/post/ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail'),
    'i27': ('Lee, Q. F. (2026). A flow solver in the browser: The lattice Boltzmann method behind the live CFD figures. <em>Chmltech Online Journal, 106</em>(27).',
        'https://www.chmltech.com/post/a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures'),
    'i28': ('Lee, Q. F. (2026). Can an AI agent set up and run a CFD case? Fifteen attempts at five problems in OpenFOAM. <em>Chmltech Online Journal, 106</em>(28).',
        'https://www.chmltech.com/post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam'),
    'i31': ('Lee, Q. F. (2026). How fine does the mesh need to be? Accuracy against computing time in three process CFD cases. <em>Chmltech Online Journal, 106</em>(31).',
        'https://www.chmltech.com/post/how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases'),
}

ABSTRACT_T = "<<abstract>>"

BODY_T = r"""
## Introduction

A physics-informed neural network (PINN) solves a differential equation without a mesh. A small neural network takes the position as its input and returns the solution there; it is trained so that the equation holds at a scatter of points inside the domain and the boundary conditions hold on its edge [@raissi]. The derivatives the equation needs come from the network itself, by automatic differentiation. Since 2019 the idea has drawn a large literature and much promise: no mesh to build, one method for forward and inverse problems, measured data mixed in as easily as the equations [@karniadakis].

A process engineer who already runs CFD with a conventional solver, such as the finite-volume code OpenFOAM [@openfoam] used throughout this site's CFD series [@cfd1], needs a plainer answer: on the flows a process engineer meets, is a PINN as accurate as the solver, does it cost less, and how often does it simply fail? The evidence in the literature is mixed. Studies of training have shown why PINNs struggle with steep gradients and stiff problems [@wang21, @wang22, @krishna]. A careful comparison with the finite element method on several standard equations found that PINNs did not outperform it in solution time and accuracy, although in some tests the trained network was faster to evaluate [@grossmann]. A review of machine learning for fluid equations found that 60 of 76 papers claiming to beat a standard numerical method had compared against a weak baseline [@mcgreivy].

This paper runs the comparison on three tests a reader can repeat on an ordinary computer, each with a known answer and each with a strong conventional baseline. The tests go from easy to hard: a one-dimensional convection–diffusion problem with an exact solution and a boundary layer that sharpens as the Péclet number rises; the lid-driven cavity, the standard first test of any flow solver; and two inverse problems, in which a physical parameter is recovered from a handful of noisy measurements, the task where PINNs are most often said to shine. Every PINN configuration was trained with three random seeds, because a PINN's answer depends on its random start. All runs used one processor core and no graphics processor (GPU), which is the honest set-up for a small company but not the one most PINN papers use.

Two earlier papers in this journal looked at neural networks and CFD from other sides. Issue 25 trained surrogate models on solved CFD cases, so that they learn from data rather than from the equations [@i25]; Issue 28 asked whether an AI agent can set up and run a CFD case [@i28]. A PINN is a third way: it replaces the solver, not the engineer or the case library.

## How a PINN Works

For a steady problem with the differential equation \(\mathcal{N}[u] = 0\) in the domain and boundary condition \(u = g\) on its edge, the network \(u_\theta(\mathbf{x})\) with weights \(\theta\) is trained to minimize the loss of Eq. (1):

TEX \begin{aligned} \mathcal{L}(\theta) = {} & \frac{1}{N_r} \sum_{i=1}^{N_r} \big| \mathcal{N}[u_\theta](\mathbf{x}_i) \big|^2 \\ & + \frac{w_b}{N_b} \sum_{j=1}^{N_b} \big| u_\theta(\mathbf{x}_j) - g(\mathbf{x}_j) \big|^2 \end{aligned}

The first sum is the equation residual at \(N_r\) collocation points \(\mathbf{x}_i\) inside the domain; the second is the boundary error at \(N_b\) points on the edge, with weight \(w_b\). In the inverse problems a third term is added, the mean squared misfit to \(N_d\) measurements, \(\frac{1}{N_d} \sum_k \big| u_\theta(\mathbf{x}_k) - u_k^{\text{data}} \big|^2\). In an inverse problem an unknown physical parameter, such as a Péclet or Reynolds number, is simply made trainable alongside the weights. The loss is minimized with the Adam optimizer [@kingma] and then with the quasi-Newton method L-BFGS [@liu89], the usual recipe [@raissi]. Nothing in Eq. (1) needs a mesh, but the collocation points play the same part: where the solution changes quickly, there must be enough of them.

A conventional solver instead divides the domain into cells or nodes, replaces the derivatives with differences between neighbours, and solves the resulting algebraic equations [@patankar]. Its error is controlled: halving the spacing of a second-order scheme cuts the error by about four [@cfdmesh], and three meshes give an estimate of the remaining error, as Issue 31 showed [@i31]; and its answers can be checked against hand calculations [@cfdtrust]. A PINN has no such rule. Its error depends on the network size, the points, the optimizer, the loss weights and the random start, and the loss value does not say how far the answer is from the truth.

## The Three Tests

Table 1 sets out the tests. The PINNs were written in PyTorch [@pytorch] <<torch>> and trained on one core of an <<cpu>> with no GPU; times are CPU seconds of the training or solving process (time.process_time in Python, ExecutionTime in OpenFOAM), excluding start-up and plotting.

### 3.1 Boundary layer

The one-dimensional problem of Eq. (2) is the simplest model of a fluid carrying a dissolved species towards a wall where its concentration is held fixed, a heated or cooled surface, or a membrane:

TEX \begin{aligned} & \frac{dc}{dx} = \frac{1}{\mathrm{Pe}} \frac{d^2 c}{dx^2}, \quad c(0) = 0, \; c(1) = 1 \\ & c(x) = \frac{e^{\mathrm{Pe}\, x} - 1}{e^{\mathrm{Pe}} - 1} \end{aligned}

At Pe = 1 the profile is nearly a straight line; at Pe = 200 the whole change happens in a layer about 1/Pe = <<layer200>> thick at x = 1. The residual was written in the normalized form of Eq. (2), as a careful user would; written as \(\mathrm{Pe}\, c' - c''\), the residual would be up to Pe times larger and would outweigh the boundary conditions in the loss. Errors are measured at 2,001 evenly spaced points as the largest absolute difference from the exact solution; finite-difference values between nodes are interpolated linearly, as a PINN gives values everywhere. At the nodes themselves the finite-difference errors are smaller still, by a factor of <<node_lo>> to <<node_hi>> on grids of 161 nodes or more.

### 3.2 Lid-driven cavity

The cavity is a square box of water whose lid slides at constant speed; it drives one large vortex and two small corner eddies. At Re = 100 the flow is steady and laminar, and Ghia et al. tabulated its velocities on a 129 × 129 grid [@ghia]; it is also the case on which the OpenFOAM runs of Issue 31 were checked [@i31]. The PINN learns the velocity components u, v and the pressure p from the two momentum equations and the continuity equation, Eq. (3), with u = 1 on the lid and u = v = 0 on the other walls:

TEX \begin{aligned} u\,\frac{\partial u}{\partial x} + v\,\frac{\partial u}{\partial y} + \frac{\partial p}{\partial x} &= \frac{1}{\mathrm{Re}}\nabla^2 u \\ u\,\frac{\partial v}{\partial x} + v\,\frac{\partial v}{\partial y} + \frac{\partial p}{\partial y} &= \frac{1}{\mathrm{Re}}\nabla^2 v \\ \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} &= 0 \end{aligned}

The lid meets the still side walls at the top corners, where the velocity jumps from 1 to 0. A finite-volume solver absorbs that jump in one row of cells; a smooth network cannot represent it, and the boundary points nearest the corners ask it for two values at almost the same place. The corner points themselves were left out. Two wall weights were tried, \(w_b\) = 1 and 10, three seeds each. The PINN fields are compared with the OpenFOAM solution on 128 × 128 cells, interpolated to 100 × 100 points, as the relative error \(\lVert \mathbf{u}_\theta - \mathbf{u}_{\mathrm{OF}} \rVert / \lVert \mathbf{u}_{\mathrm{OF}} \rVert\), and the centreline velocity with Ghia's table.

### 3.3 Inverse problems

In the one-dimensional inverse problem, Pe is unknown and <<i1_n>> readings of c were drawn at random positions between x = 0.05 and 0.95, with Gaussian noise of standard deviation 0.01 (<<i1_noise>> of the range of c), in three independent draws. The conventional route fits Pe by least squares with the exact solution of Eq. (2), which stands for a converged solver; a finite-difference model on 201 nodes gave the same estimates to within 0.01%. In the cavity, Re is unknown and <<ic_n>> readings of u and v were taken at random interior points of the OpenFOAM 128 × 128 solution, with noise of 0.01 of the lid speed. The conventional route runs OpenFOAM on the coarser 64 × 64 mesh inside a bounded one-variable search, one solve per trial value, so that its model is not exactly the one that made the data, as in practice.

TABLE The three tests, their reference answers and the two ways of solving them.
| Test | Equation and conditions | Reference | Conventional solver | PINN |
| 1. Boundary layer | \(c' = c''/\mathrm{Pe}\) on 0 < x < 1, c(0) = 0, c(1) = 1; Pe = 1, 10, 50, 200 | Exact solution | Central (second-order) and upwind (first-order) finite differences, 11 to 5,121 nodes | 3 hidden layers of 32 tanh units; 201 evenly spaced points; Adam 5,000 steps (learning rate \(10^{-3}\)), then L-BFGS up to 2,000 iterations; double precision (64-bit) |
| 2. Lid-driven cavity | Steady incompressible Navier–Stokes in a unit square, lid speed 1, Re = 100 | Ghia et al. [@ghia]; OpenFOAM on 128 × 128 cells | OpenFOAM v1912 simpleFoam, second-order, on 32 × 32, 64 × 64 and 128 × 128 cells | 5 hidden layers of 50 tanh units (<<cb_params>> weights); <<cb_nint>> random points, redrawn every 1,000 steps; 101 points per wall; Adam <<cb_adam>> steps (learning rate \(10^{-3}\), then \(10^{-4}\) after step 10,000), then L-BFGS up to about 2,000 loss evaluations; single precision (32-bit) |
| 3a. Inverse, 1D | Test 1 with Pe unknown (true value <<i1_true>>), <<i1_n>> readings of c with <<i1_noise>> noise | True Pe | Least squares on Pe with the exact solution (bounded scalar search) | As test 1, Pe trainable from 2, plus data term |
| 3b. Inverse, cavity | Test 2 with Re unknown (true value 100), <<ic_n>> readings of u and v with <<ic_noise>> noise | True Re | OpenFOAM 64 × 64 inside a bounded scalar search on Re | As test 2, viscosity trainable from Re = 50, plus data term |

## Results

### 4.1 The boundary layer

Figure 1 shows the profiles. Up to Pe = 50 the PINN follows the exact solution closely in all three seeds, with largest errors of <<p1_lo>> to <<p1_hi>> at Pe = 1, <<p10_lo>> to <<p10_hi>> at Pe = 10 and <<p50_lo>> to <<p50_hi>> at Pe = 50. At Pe = 200 all three seeds missed the layer entirely and produced the same straight line, c ≈ <<l_a>> + <<l_b>>x, with a largest error of <<p200_fail>>. The line misses both boundary values by about 0.4; it is the compromise that balances the equation residual (<<l_res>>) against the boundary error (<<l_bc>>), and the training loss stuck at their sum, <<p200_loss_fail>>, against <<p50_loss>> at Pe = 50. With 201 evenly spaced points the layer holds only one or two of them, and the network settles on a smooth curve that meets neither the layer nor the boundary values, as the literature describes [@wang21, @krishna]. With evenly spaced points, at least, the loss gave the failure away. <<rem_para>> With ten times as many points, 2,001, the three seeds gave three different answers: one found the layer (largest error <<x2_a>>, loss <<x2_lossok>>), one found it only in part (largest error <<x2_b>>) and one failed as before (<<x2_c>>, loss <<x2_lossbad>>), each after about <<x2_cpu>> of training.

FIG fig1-layer || Concentration profiles of the boundary-layer test at Pe = 10, 50 and 200, near the wall at x = 1: the exact solution, central differences on 161 nodes and the PINN with three random seeds (201 points; at Pe = 200 also with 2,001 points, dotted). At Pe = 200 the PINN with 201 points misses the layer in every seed. || Three line charts of concentration against position. At Pe 10 and 50 all curves lie on top of each other, rising steeply near x = 1. At Pe 200 the dashed PINN lines run flat at about 0.58 across the zoomed range while the exact curve and the finite-difference dots stay near zero and rise sharply in the last few hundredths; of the dotted PINN curves with more points, one follows the exact curve. ||

Table 2 collects the numbers. The finite-difference solves took between <<fdcpu_all_lo>> and <<fdcpu_all_hi>> of CPU time, on every grid, against <<p50_cpu>> for each PINN (Figure 3). To match the PINN's median error, central differences needed <<p1_fdn>> nodes at Pe = 1, <<p10_fdn>> at Pe = 10 and <<p50_fdn>> at Pe = 50, and did it about <<p50_ratio>> times faster at Pe = 50 and tens of thousands of times faster at the lower Péclet numbers. At Pe = 200 central differences on 641 nodes were within <<fd200_641>>, and first-order upwind differences, which never oscillate, within <<up200_641>>. The PINN reaches small errors on smooth problems, smaller than a modest grid, but in one dimension a grid fine enough to match it costs a millisecond or two.

FIG fig2-explorer || The three tests live. Boundary layer: the solved concentration across the domain as Pe steps from 1 to 200, with the exact solution, central differences and the PINN, and the largest error against CPU time for every grid and every seed. Cavity: OpenFOAM beside the PINN, drawn as speed with tracers moving in each solved flow, and the centreline velocity against Ghia et al. Where it is wrong: the size of the velocity difference between the PINN and OpenFOAM. Inverse problem: the noisy readings and how each method's estimate of Re converged. The figure cycles through the views and keeps animating when one is picked; the printed figure shows the Pe = 50 error against cost, the two cavity flows and their difference. || A live figure with five views. In print: a chart of error against CPU time on log scales where the finite-difference line sits at the far left and the PINN points at the far right; two square maps of flow speed in the cavity, almost identical, with a single vortex; and an error map whose largest values lie at the top corners and down the right-hand side. ||

FIG fig3-cost || Largest error against CPU time for the boundary-layer test: central and upwind finite differences on 11 to 5,121 nodes and the PINN (three seeds; at Pe = 200 also with 2,001 points, squares). Both axes are logarithmic. || Four log–log charts. In each, the finite-difference curves sit at the far left, between about a tenth of a millisecond and a few milliseconds, with the central-difference error falling steeply as nodes are added; the PINN points sit at the far right, at about 20 seconds. At Pe 200 the PINN points with 201 points lie at the top, near an error of 0.6, and the squares for 2,001 points spread from 0.6 down to below 0.0001. ||

TABLE Boundary-layer test: largest error of the PINN (three seeds) and of central differences, with CPU times.
| Pe | PINN largest error, 3 seeds | PINN CPU time per run | Central differences, 641 nodes | Nodes to match the PINN's median | CPU time of that grid |
| 1 | <<p1_lo>> to <<p1_hi>> | <<p1_cpu>> | <<fd1_641>> | <<p1_fdn>> | <<p1_fdcpu>> |
| 10 | <<p10_lo>> to <<p10_hi>> | <<p10_cpu>> | <<fd10_641>> | <<p10_fdn>> | <<p10_fdcpu>> |
| 50 | <<p50_lo>> to <<p50_hi>> | <<p50_cpu>> | <<fd50_641>> | <<p50_fdn>> | <<p50_fdcpu>> |
| 200 | <<p200_fail>> in every seed (failed) | <<p200_cpu>> | <<fd200_641>> | – | – |
| 200, 2,001 points | <<x2_a>>, <<x2_b>>, <<x2_c>> | <<x2_cpu>> | <<fd200_641>> | – | – |

### 4.2 How much the settings matter

A finite-difference user chooses a scheme and a grid, and the error follows predictably. A PINN user chooses the network width and depth, the number and placement of points, the optimizer and its learning rate, the loss weights and the seed, and the error does not follow predictably. Figure 4 shows the Pe = 50 test with one setting changed at a time, three seeds each. Over these <<hy_n>> runs the largest error ran from <<hy_lo>> to <<hy_hi>>, a factor of <<hy_ratio>>. The optimizer mattered most: without L-BFGS, Adam alone for 20,000 steps gave errors of <<hy_adam_lo>> to <<hy_adam_hi>> after <<hy_adam_cpu>>, about a hundred times worse than the baseline. The random seed came second: with only 51 points, two seeds gave errors near <<hy_n51_good>> and the third <<hy_n51_bad>>; with the baseline settings the best and worst seed differed by a factor of <<hy_base_seed_ratio>>. More points did not help on average (801 points gave <<hy_n801>> in <<hy_n801_cpu>>), and width and learning rate moved the error by factors of a few. None of this is visible in the loss alone, and for a problem without an exact solution none of it can be checked without a conventional solve.

FIG fig4-hyper || Largest error of the PINN for the boundary layer at Pe = 50, with one setting changed from the baseline at a time; three seeds each. The lines are central differences on 641 and 2,561 nodes for comparison. || A dot chart on a logarithmic scale. Most configurations sit between about 0.00001 and 0.0001, scattered by seed; one seed with 51 points and all three seeds with Adam alone sit near or above 0.001, above the line for 641 finite-difference nodes. ||

### 4.3 The lid-driven cavity

Table 3 sets the cavity results side by side. OpenFOAM converged on all three meshes, in <<of32_cpu>> (32 × 32), <<of64_cpu>> (64 × 64) and <<of128_cpu>> (128 × 128) of CPU time, with no skipped solves. Against Ghia's table its centreline velocity was within <<of128_ghia>> RMS on 128 × 128 cells (as a fraction of the lid speed), and its lowest centreline velocity was <<of128_umin>>, close to the extrapolated −0.2140 of Issue 27 [@i27]. The reference has an error of its own. From the three meshes, Richardson extrapolation puts the 128 × 128 field's error at about <<fe_full>> in the field norm used here, but that figure is dominated by the two top corners, where the solution is singular and converges slowly (observed order <<fe_pfull>>); away from the corners (outside a radius of 0.1) the estimate is about <<fe_nc>> (order <<fe_pnc>>). Against Ghia's table the RMS difference grows as the mesh is refined (<<of32_ghia>>, <<of64_ghia>>, <<of128_ghia>>) while the lowest velocity converges, because Ghia's tabulated values, from a 129 × 129 grid, differ from the converged solution by up to about 0.005. Ghia's table therefore checks a solution only to about 0.003, and the 128 × 128 OpenFOAM field is used as the reference for the PINN.

The PINN with \(w_b\) = 1 took <<cb_cpulo>> to <<cb_cpuhi>> per seed: about <<cb_ratio>> times the CPU time of the 128 × 128 OpenFOAM run, and about <<cb_ratio32>> times that of the 32 × 32 run, which was still more accurate. Its velocity field differed from that solution by <<cb_l2lo>> to <<cb_l2hi>> over the cavity, against <<of64_l2>> for OpenFOAM on 64 × 64 cells and <<of32_l2>> on 32 × 32. Against Ghia's centreline it was off by <<cb_ghlo>> to <<cb_ghhi>> RMS, up to <<cb_ghmax>> at one point, and its lowest centreline velocity was <<cb_uminlo>> to <<cb_uminhi>> (Figure 5). The flow pattern is right; at this training budget the numbers are those of a coarse mesh. <<cav_para>>

FIG fig5-cavity || The lid-driven cavity at Re = 100: (a) speed and streamlines from OpenFOAM on 128 × 128 cells; (b) the same from the PINN (the seed with the median error, wall weight 1); (c) the size of their velocity difference, as a fraction of the lid speed; (d) u on the vertical centreline from OpenFOAM, the three PINN seeds and Ghia et al. (1982). || Two square maps of speed with white streamlines showing one large clockwise vortex; the PINN's is slightly weaker. An error map with its darkest spots at the two top corners and a band of larger error down the right-hand side, where the flow turns downward. A chart of centreline velocity against height on which the OpenFOAM line passes through Ghia's squares and the three PINN dashed lines fall short of them, most of all near the lowest point of the profile. ||

Where is the PINN wrong (Figure 2, "Where it is wrong")? The largest local differences, <<cb_maxerr>> of the lid speed, sit at the grid point next to a top corner, where the moving lid meets a still wall and the velocity jumps; a smooth network cannot follow that jump, and the boundary points nearest the corners ask it for two values at almost the same place. But most of the error is elsewhere. Averaged over the points within 0.1 of the cavity width from a wall, the velocity difference was <<cb_absw>> of the lid speed; in the interior it was larger, <<cb_absi>>. The PINN's vortex is too weak throughout, by about <<cb_weak>> at the lowest point of the centreline profile. The training history (Figure 6) shows why. The equation residual fell to about <<cb_pde>> and the wall error to about <<cb_bc>>, and both were still falling when training stopped: the wall term cannot reach zero at the corners, the optimizer trades it against the equations, and a compromise that is still converging leaves the vortex weaker than it should be. <<long_para>> <<bc10_para>>

FIG fig6-loss || Training history of the cavity PINNs: the mean squared equation residual (solid) and wall error (dotted) for each seed, with wall weight 1 (a) and 10 (b). The dashed line marks the switch from Adam to L-BFGS. || Two charts of loss against training step on a logarithmic scale. In both, the equation residual and the wall error fall slowly during Adam, drop faster once L-BFGS starts and are still falling at the end; with weight 10 the wall error is lower and the residual higher. ||

TABLE Lid-driven cavity at Re = 100 and the cavity inverse problem: accuracy and CPU time.
| Method | Velocity error against OpenFOAM 128 × 128 | Centreline RMS against Ghia | Lowest centreline u | CPU time |
| OpenFOAM, 32 × 32 | <<of32_l2>> | <<of32_ghia>> | <<of32_umin>> | <<of32_cpu>> |
| OpenFOAM, 64 × 64 | <<of64_l2>> | <<of64_ghia>> | <<of64_umin>> | <<of64_cpu>> |
| OpenFOAM, 128 × 128 | (reference) | <<of128_ghia>> | <<of128_umin>> | <<of128_cpu>> |
| PINN, wall weight 1, 3 seeds | <<cb_l2lo>> to <<cb_l2hi>> | <<cb_ghlo>> to <<cb_ghhi>> | <<cb_uminhi>> to <<cb_uminlo>> | <<cb_cpulo>> to <<cb_cpuhi>> |
<<t3_rows>>

### 4.4 Where PINNs are said to shine: inverse problems

In an inverse problem the PINN needs no change of method: the unknown parameter becomes one more trainable number and the measurements one more term in the loss. A conventional solver has to be wrapped in an optimizer, solved many times, or differentiated. Figure 7 compares the two.

In one dimension the PINN recovered Pe = <<i1_true>> to within <<i1_perr_lo>>% to <<i1_perr_hi>>% over nine runs (three noise draws, three seeds), and least squares with the exact solution to within <<i1_ferr_lo>>% to <<i1_ferr_hi>>% over the three draws. Both are limited by the noise: the least-squares standard error was about ±<<i1_se>>% at two standard errors, and the PINN and least-squares estimates for the same draw differed by only <<i1_vs_lo>>% to <<i1_vs_hi>>%. The seed hardly mattered here: for each draw the three seeds agreed to within <<i1_seed>>% of Pe, because the data pin down the solution. The least-squares fit needed at most <<i1_nfev>> evaluations of the exact solution and <<i1_fcpu>> of CPU time; the PINN <<i1_pcpu>>. With a finite-difference model in place of the exact solution the fit would still take milliseconds.

In the cavity, <<ic_para>>

FIG fig7-inverse || Inverse problems. (a) Pe recovered from 12 noisy readings of c in three noise draws, by least squares with the exact solution (±2 standard errors) and by the PINN with three seeds; true Pe = 8. (b) Re recovered from 25 noisy velocity readings in the cavity: the PINN's estimate during training for three seeds, run on with an L-BFGS cap of 10,000 loss evaluations (circles: where the first runs stopped at the cap of 2,000), against the OpenFOAM search on 64 × 64 cells; true Re = 100. || Chart (a): for each noise draw the least-squares point and the three PINN points sit together, within a few per cent of the true value of 8. Chart (b): <<inv_alt>> ||

## What This Means for a Process Engineer

On these tests a PINN was never the cheaper way to solve a known equation. In one dimension, finite differences matched its accuracy in 0.3 to 1.5 ms; in the cavity, OpenFOAM on a 32 × 32 mesh was more accurate in a quarter of a second. Where the solution was smooth the PINN was accurate, but it failed at the first steep layer, and in the cavity its loss gave no sign of how far off it was; how well it did depended on the seed and on settings that have no counterpart in a conventional solver. The comparisons in the literature cited here point the same way on other problems [@grossmann, @mcgreivy].

The inverse problem is different in kind. A PINN that learns a parameter from data is no harder to set up than one that solves the forward problem. <<inv_mean>> Its advantage could show only where that alternative is hard to build: many unknown parameters, an unknown source term or boundary condition, or sparse measurements of a field whose model is incomplete. For one or two parameters, run the solver inside an optimizer.

CALLOUT Use a conventional solver for forward problems of the kind tested here. If a PINN is tried for an inverse problem with many unknowns or a partly known model, where the literature suggests it may have a case that this paper did not test, then: train at least three seeds and compare them; check the answer against a conventional solve of a nearby case; place points where the solution changes fastest; finish with L-BFGS; and treat a stalled boundary term or a seed that disagrees as a failed run, not a result.

## Limits of the Study

The tests are small and canonical, chosen because their answers are known; three-dimensional, turbulent or multiphase flows were not tried, and the literature suggests PINNs find those harder still. Only plain PINNs were tested. Remedies proposed since 2019, such as adaptive loss weights [@wang21], adaptive point placement, hard-coded boundary conditions, curriculum training [@krishna] or Fourier features, can help, but each adds settings to choose, and the comparisons cited here still found conventional methods ahead [@grossmann, @mcgreivy]. Training ran on one CPU core. On a GPU the PINNs would train much faster, which could narrow the gap against the 128 × 128 OpenFOAM run (about <<cb_ratio>> times) but not against the 32 × 32 run that was still more accurate (about <<cb_ratio32>> times), nor in one dimension (thousands to tens of thousands of times), and would not change the accuracy found here. The cavity PINNs also had a fixed budget: about <<cb_cpu>> of training, <<cb_nint>> points, a network of <<cb_params>> weights, soft boundary conditions, no smoothing of the singular lid corners, and single precision, in which L-BFGS stopped on line-search failures while the loss was still falling. Their numbers are those of a budget-limited PINN, not the best a PINN can do; longer runs (Sections 4.3 and 4.4) improved them but did not close the gap. The conventional baselines were run as an engineer would run them, not tuned for speed. Three seeds per configuration show the spread but cannot measure it precisely, and the hyperparameter study changed one setting at a time. The cavity data for the inverse problem came from a simulation, not an experiment.

## Conclusions

<<concl_list>>

## Appendix: A Minimal PINN

The script below trains a PINN for the boundary-layer test and compares it with finite differences. Run it at Pe = 10, where the PINN works, and at Pe = 200, where it fails.

CODE appendix || A PINN for c′ = c″/Pe against finite differences (Python 3 with NumPy, SciPy and PyTorch; CPU only).
"""


def _match():
    """the OpenFOAM mesh that is as accurate as the PINN (median seed), against the 128 x 128 solution"""
    m = CB["l2_vs_foam128"]["median"]; e32, e64 = OFE["32"], OFE["64"]
    if m >= e32: return "32", "even OpenFOAM's 32 × 32 mesh, solved in <<of32_cpu>>, was more accurate than the median PINN seed"
    if m >= e64: return "64", "OpenFOAM matched the median PINN seed on a mesh between 32 × 32 and 64 × 64 cells"
    return "128", "the PINN was closer to the 128 × 128 solution than OpenFOAM on 64 × 64 cells"


def _cav_para():
    if not CB: return ""
    return "In short, " + _match()[1] + "."


def _rem_para():
    RM = RES.get("remedies200", {})
    if not all(k_ in RM for k_ in ("hard", "clustered", "hard_clustered")): return ""
    h, c, hc = RM["hard"], RM["clustered"], RM["hard_clustered"]
    V.update(rm_h_lo=f(h["max_abs"]["min"], 2), rm_h_hi=f(h["max_abs"]["max"], 2), rm_c_lo=f(c["max_abs"]["min"], 3), rm_c_hi=f(c["max_abs"]["max"], 3),
             rm_c_llo=sci(c["final_loss"]["min"]), rm_c_lhi=sci(c["final_loss"]["max"]), rm_hc_lo=f(hc["max_abs"]["min"], 2), rm_hc_hi=f(hc["max_abs"]["max"], 2),
             rm_hc_l=sci(hc["final_loss"]["max"]))
    return ("Two common remedies did not rescue it (three seeds each, 201 points). Boundary conditions built into the network, c = x + x(1 − x)N(x), "
            "gave largest errors of <<rm_h_lo>> to <<rm_h_hi>>. Points clustered towards the wall, with soft boundary conditions, drove the loss down to "
            "<<rm_c_llo>> to <<rm_c_lhi>> and still gave largest errors of <<rm_c_lo>> to <<rm_c_hi>>: the network jumped to 1 between the sparse points near x = 0. "
            "Both together failed the same way (errors <<rm_hc_lo>> to <<rm_hc_hi>>, loss at most <<rm_hc_l>>). With clustered points the loss gave no warning at all.")


def _long_para():
    L = CP.get("long")
    if not L: return ""
    r = L["runs"][0]; b = next(x for x in CB["runs"] if x["seed"] == r["seed"])
    V.update(lg_it=k(r["lbfgs_iter"]), lg_cpu=tm(r["cpu_s"]), lg_l2=pc(r["l2_vs_foam128"]), lg_b=pc(b["l2_vs_foam128"]), lg_umin=f(r["umin"], 3))
    return ("Training longer helps, but not enough: run again for seed <<lg_seed>> with a cap of 10,000 L-BFGS loss evaluations, the optimizer stopped after <<lg_it>>, "
            "when its line search failed in single precision while the loss was still falling, at <<lg_l2>> against OpenFOAM (from <<lg_b>>) and a lowest centreline velocity of <<lg_umin>>, after <<lg_cpu>> of CPU time in all.").replace("<<lg_seed>>", str(r["seed"]))


def _bc10_helps():
    return bool(C10) and C10["l2_vs_foam128"]["median"] < 0.8 * CB["l2_vs_foam128"]["median"]


def _bc10_para():
    if not C10: return ""
    if _bc10_helps():
        return ("Raising the wall weight to 10 helped: the wall error fell to about <<c10_bc>> while the equation residual rose to about <<c10_pde>>, "
                "the vortex strengthened (lowest centreline velocity <<c10_uminhi>> to <<c10_uminlo>>) and the median error against OpenFOAM fell from <<cb_l2med>> to <<c10_l2med>>, "
                "still no better than OpenFOAM on <<c10_match>>. The seeds spread from <<c10_l2lo>> to <<c10_l2hi>>, so the seed mattered about as much as the weight. The weight is a setting the user "
                "has to find by trial, against a reference that a real problem would not have [@wang21].")
    return ("Raising the wall weight to 10 lowered the wall error to about <<c10_bc>> but raised the equation residual to about <<c10_pde>>, "
            "and the overall error changed little: <<c10_l2lo>> to <<c10_l2hi>> against OpenFOAM. "
            "The weight moves the error between the walls and the interior; it does not remove it, a pattern first analysed by Wang et al. [@wang21].")


IL = RES.get("inv_cav_long", {}); ILP = IL.get("pinn") or []
CHK = RES.get("inv_cav_checks", {})
NF64, N128 = CHK.get("nf64"), CHK.get("n128")
if NF64: V.update(nf_re=f(NF64["Re_est"], 1), nf_err=f(abs(NF64["err_pct"]), 1), nf_ns=nw(NF64["nsolves"]))
if N128: V.update(n128_re=f(N128["Re_est"], 1), n128_ns=nw(N128["nsolves"]), n128_cpu=tm(N128["cpu_s"]))
if ILP:
    _tgt = N128["Re_est"] if N128 else 100.0
    V.update(il_relo=f(min(q["Re_est"] for q in ILP), 1), il_rehi=f(max(q["Re_est"] for q in ILP), 1),
             il_errlo=f(min(abs(q["err_pct"]) for q in ILP), 1), il_errhi=f(max(abs(q["err_pct"]) for q in ILP), 1),
             il_l2lo=pc(min(q["l2_vs_foam128"] for q in ILP)), il_l2hi=pc(max(q["l2_vs_foam128"] for q in ILP)),
             il_cpulo=tm(min(q["cpu_s"] for q in ILP)), il_cpuhi=tm(max(q["cpu_s"] for q in ILP)),
             il_evlo=k(min(q["lbfgs_evals"] for q in ILP)), il_evhi=k(max(q["lbfgs_evals"] for q in ILP)),
             il_ratio=ratio(st_median([q["cpu_s"] for q in ILP]) / FC["cpu_s"]),
             il_rlo=ratio(min(q["cpu_s"] for q in ILP) / FC["cpu_s"]), il_rhi=ratio(max(q["cpu_s"] for q in ILP) / FC["cpu_s"]),
             il_far=nw(sum(1 for q in ILP if abs(q["Re_est"] - _tgt) > abs(FC["Re_est"] - _tgt))),
             il_drlo=f(min(abs(q["drift_per_1000"] or 0) for q in ILP), 1), il_drhi=f(max(abs(q["drift_per_1000"] or 0) for q in ILP), 1))
    _nc = sum(1 for q in ILP if q["stop"] == "cap"); _ns = len(ILP) - _nc
    V["il_stops"] = ", ".join(x for x in [(f"{({1:'one',2:'two',3:'three'}).get(_nc, str(_nc))} at the cap" if _nc else ""), (f"{({1:'one',2:'two',3:'three'}).get(_ns, str(_ns))} when L-BFGS's line search stalled in single precision" if _ns else "")] if x)


def _ic_ok():
    """the PINN's final (longest-trained) cavity estimates are all within 5% of the true Re"""
    src = ILP or IC["pinn"]
    return bool(src) and max(abs(q["err_pct"]) for q in src) < 5.0


def _ic_para():
    if not IC["pinn"]:
        return "the PINN runs had not finished."
    s = ("the PINN started from Re = 50 and, with the training budget of the forward runs (L-BFGS capped at 2,000 loss evaluations), stopped at Re = <<ic_relo>> to <<ic_rehi>> "
         "over three seeds, <<ic_errlo>>% to <<ic_errhi>>% high, after <<ic_cpu>> per seed. Its estimate was still falling fast when the cap was reached (Figure 7b), so a user "
         "would at least have seen that training had not converged. ")
    if ILP:
        s += ("Run again with a cap of 10,000 evaluations, the three seeds stopped after <<il_evlo>> to <<il_evhi>> evaluations (<<il_stops>>), "
              "at Re = <<il_relo>> to <<il_rehi>> (<<il_errlo>>% to <<il_errhi>>% from the true value), with flow fields within <<il_l2lo>> to <<il_l2hi>> of OpenFOAM's, "
              "after <<il_cpulo>> to <<il_cpuhi>> of CPU time. At the stop the estimates were still drifting down by <<il_drlo>> to <<il_drhi>> per 1,000 evaluations, so these are not fully converged values. "
              "Most of the first error was therefore under-training at a fixed budget, not a bias the forward solution passed on. ")
    s += "The OpenFOAM search took <<fc_ns>> solves on the 64 × 64 mesh, <<fc_cpu>> of CPU time in all, and found Re = <<fc_re>>, <<fc_err>>% low. "
    if NF64 and N128:
        s += ("That error is the measurement noise, not the coarser mesh: with noise-free readings the same 64 × 64 search found Re = <<nf_re>> (so the mesh costs about <<nf_err>>%), "
              "and with the noisy readings on the data's own 128 × 128 mesh it found Re = <<n128_re>> in <<n128_ns>> solves and <<n128_cpu>>. "
              "About <<n128_re>> is the best any method can do with these 25 readings. ")
    if ILP:
        s += ("Measured against that, " + ("all three" if sum(1 for q in ILP if abs(q["Re_est"] - (N128["Re_est"] if N128 else 100.0)) > abs(FC["Re_est"] - (N128["Re_est"] if N128 else 100.0))) == len(ILP) else "<<il_far>> of the three") + " longer-trained PINN seeds ended farther from it than the OpenFOAM search did, "
              "and each took about <<il_rlo>> to <<il_rhi>> times the search's CPU time (median <<il_ratio>>).")
    return s


def _concl():
    items = [
        "On a one-dimensional boundary layer the PINN was accurate where the solution was smooth (largest errors of <<p50_lo>> to <<p50_hi>> at Pe = 50) but took about <<p50_cpu>> per run, while central differences matched that accuracy in about <<p50_fdcpu>>.",
        "At Pe = 200 the PINN missed the boundary layer in all three seeds with 201 points; with 2,001 points, one seed in three found it. A conventional solver on 641 nodes was within <<fd200_641>> in <<fdcpu200_641>>.",
        "The PINN's error depended on the optimizer and the random seed more than on the network: over <<hy_n>> runs at Pe = 50 it spread by a factor of <<hy_ratio>>, and Adam without L-BFGS was about a hundred times worse.",
        "In the lid-driven cavity at Re = 100 the PINN reproduced the flow pattern, but its vortex was too weak and its velocities were within only <<cb_l2lo>> to <<cb_l2hi>> of the OpenFOAM solution after about <<cb_cpu>> of training; <<of_match_c>>. The largest local errors sat at the lid corners. <<bc10_concl>>",
        "<<inv_concl>>",
        "On these tests a PINN did not replace a conventional solver, and both inverse tests favoured the conventional route. The case for a PINN, if there is one, is inverse problems with many unknowns or partly known physics [@raissi, @karniadakis], which were not tested here; any such use should be checked across seeds and against a conventional solve.",
    ]
    return "\n".join("- " + i for i in items)


if CB:
    _mm = _match()[0]
    V["of_match_c"] = {"32": "OpenFOAM was more accurate on a 32 × 32 mesh solved in <<of32_cpu>>", "64": "OpenFOAM matched it on a mesh between 32 × 32 and 64 × 64 cells, in seconds",
                       "128": "OpenFOAM needed a mesh finer than 64 × 64 cells to match it"}[_mm]
    V["of_match"] = {"32": "a 32 × 32 mesh solved in <<of32_cpu>>", "64": "a mesh between 32 × 32 and 64 × 64 cells, solved in seconds",
                     "128": "a mesh finer than 64 × 64 cells"}[_mm]
V["cav_para"] = _cav_para()
V["rem_para"] = _rem_para()
if C10:
    _m10 = C10["l2_vs_foam128"]["median"]
    V["c10_match"] = "a 32 × 32 mesh" if _m10 >= OFE["32"] else ("a mesh between 32 × 32 and 64 × 64 cells" if _m10 >= OFE["64"] else "a mesh finer than 64 × 64 cells")
    V["bc10_concl"] = ("Weighting the wall conditions ten times more lowered the median error from <<cb_l2med>> to <<c10_l2med>>, but a real problem offers no reference against which to tune that weight." if _bc10_helps()
                       else "A larger wall weight moved the error rather than removed it.")
def _t3_rows():
    rows = []
    if C10: rows.append("| PINN, wall weight 10, 3 seeds | <<c10_l2lo>> to <<c10_l2hi>> | <<c10_ghlo>> to <<c10_ghhi>> | <<c10_uminhi>> to <<c10_uminlo>> | <<c10_cpu>> (median) |")
    L = CP.get("long")
    if L: rows.append("| PINN, wall weight 1, L-BFGS cap 10,000 evaluations (stopped at <<lg_it>>), seed <<lgs>> | <<lgl2>> | <<lggh>> | <<lgumin>> | <<lgcpu>> |")
    if IC["pinn"]: rows.append("| Inverse: PINN, L-BFGS cap 2,000 evaluations, 3 seeds (Re <<ic_relo>> to <<ic_rehi>>) | <<ic_l2lo>> to <<ic_l2hi>> | – | – | <<ic_cpu>> (median) |")
    if ILP: rows.append("| Inverse: PINN, L-BFGS cap 10,000 evaluations, 3 seeds (Re <<il_relo>> to <<il_rehi>>) | <<il_l2lo>> to <<il_l2hi>> | – | – | <<il_cpulo>> to <<il_cpuhi>> |")
    rows.append("| Inverse: OpenFOAM 64 × 64 search, <<fc_ns>> solves (Re <<fc_re>>) | – | – | – | <<fc_cpu>> in all |")
    return "\n".join(rows)
if C10: V.update(c10_uminlo=f(min(r["umin"] for r in C10["runs"]), 3), c10_uminhi=f(max(r["umin"] for r in C10["runs"]), 3))
if CP.get("long"):
    _L = CP["long"]["runs"][0]
    V.update(lgs=str(_L["seed"]), lgl2=pc(_L["l2_vs_foam128"]), lggh=f(_L["ghia_rms"], 3), lgumin=f(_L["umin"], 3), lgcpu=tm(_L["cpu_s"]))
V["t3_rows"] = _t3_rows()
V["long_para"] = _long_para()
V["bc10_para"] = _bc10_para()
V["ic_para"] = _ic_para()
V["inv_concl"] = ("In one dimension the PINN recovered the unknown Péclet number as well as least squares did, but took about <<i1_ratio>> times longer. "
                  "In the cavity, at the forward runs' training budget, its Reynolds number was still <<ic_errlo>>% to <<ic_errhi>>% high and falling; "
                  + ("trained longer it reached Re <<il_relo>> to <<il_rehi>>, " if ILP else "")
                  + "while OpenFOAM inside a one-variable search reached the noise-limited answer in <<fc_cpu>>. Both inverse tests favoured the conventional route.")
V["inv_mean"] = ("In one dimension it got the right answer. In the cavity it needed far more training than the forward problem to come near the answer, and the parameter it "
                 "learns moves with every remaining error in its flow field; a few solver runs inside a one-variable search reached the limit the noise allows, faster.")
V["inv_alt"] = ("the three PINN curves start at Re 50, climb far above 100 during Adam, and fall steadily during L-BFGS; the runs with the higher cap carry on falling towards 100, "
                "while the OpenFOAM search line sits just below 100.")
V["concl_list"] = _concl()


def _abstract():
    s = ("A physics-informed neural network (PINN) solves a differential equation without a mesh, by training a network to satisfy the equation at scattered points. "
         "It is tested here against a conventional solver on three problems with known answers, on one processor core with no GPU, with three random seeds per setting. "
         "On a one-dimensional boundary layer the PINN was accurate where the solution was smooth, with largest errors of <<p50_lo>> to <<p50_hi>> at Péclet number 50, "
         "but each run took about <<p50_cpu>>, while finite differences matched it in about <<p50_fdcpu>>. At Péclet number 200 it missed the layer in every seed; "
         "with ten times more points one seed in three found it. Its error spread by a factor of <<hy_ratio>> with the optimizer, the points and the seed. ")
    if CB:
        s += ("In the lid-driven cavity at Reynolds number 100 the PINN reproduced the vortex, but too weakly: after about <<cb_cpu>> of training its velocities "
              "were within only <<cb_l2lo>> to <<cb_l2hi>> of OpenFOAM's, and <<of_match_c>>. ")
    if IC["pinn"]:
        s += ("Recovering a Péclet number from 12 noisy readings, the PINN matched least squares; recovering a Reynolds number from 25, it needed far more training than the solver search needed time" + (", ending at Re <<il_relo>> to <<il_rehi>> against the noise-limited <<n128_re>>. " if ILP and N128 else ". "))
    s += "On these tests a PINN did not replace a conventional solver; inverse problems with many unknowns, its suggested niche, were not tested."
    return s


V["abstract"] = _abstract()

DOWNLOADS = [  # served from assets/journal/code/
    dict(file="pinn_appendix.py", label="Appendix script", note="A PINN for the boundary-layer test against finite differences (Python 3 with NumPy, SciPy and PyTorch)"),
    dict(file="chmltech-pinn-vs-solver.zip", label="Model package",
         note="Every PINN and solver script, the OpenFOAM cavity cases, all run results with training histories, the summary script and README"),
]

# ---- inline symbols as KaTeX (\( \)) in the body; the abstract and alt texts stay plain ---------------------------------
_SYM = [(r"\(c' = c''/\mathrm{Pe}\)", None)]


def _tex_sci(s):
    """10^-3 style powers in the body become KaTeX; in plain text (abstract, alt) they become Unicode superscripts."""
    return re.sub(r"(\d(?:\.\d)?) × 10\^(−?-?\d+)", lambda m: r"\(" + m.group(1) + r" \times 10^{" + m.group(2).replace("−", "-") + r"}\)", s)


def _plain_sci(s):
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return re.sub(r"10\^(−?-?\d+)", lambda m: "10" + m.group(1).replace("−", "-").translate(sup), s)


ABSTRACT = _plain_sci(fill(ABSTRACT_T))
META["meta"] = fill("Physics-informed neural networks against finite differences and OpenFOAM on a boundary layer, the lid-driven cavity and two inverse problems.")
_body = fill(BODY_T)
# body: powers of ten in running text to KaTeX, except inside FIG alt texts (plain) and TABLE rows (KaTeX is fine there)
_out = []
for line in _body.split("\n"):
    if line.startswith("FIG "):
        parts = line.split(" || ")
        parts = [_tex_sci(p) if i == 1 else _plain_sci(p) for i, p in enumerate(parts)]
        _out.append(" || ".join(parts))
    else:
        _out.append(_tex_sci(line))
BODY = "\n".join(_out)
CODE = {"appendix": open(os.path.join(MOD, "pinn_appendix.py"), encoding="utf-8").read().rstrip()}
