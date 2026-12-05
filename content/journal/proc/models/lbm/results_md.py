"""Write RESULTS.md: every number the browser lattice Boltzmann paper quotes, with its value and where it comes from
(Chmltech Online Journal, Vol. 106, Issue 27). The paper (content/journal/proc/paper_v106_i27.py) fills its text from
results.json through named placeholders <<name>>; this lists each placeholder used in the abstract and body, its value
and the results.json path or formula behind it, then every run. Usage: python3 results_md.py"""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, "..", "..", "paper_v106_i27.py"))
SRC = [  # (regex on the placeholder name, source)
    (r"^p(m14|m316|bgk)_e(\d+)$", r"poiseuille.\1.runs[H=\2].l2 (RMS profile error over RMS exact speed)"),
    (r"^p(m14|m316|bgk)_o$", r"poiseuille.\1.order_l2 (log2 of successive error ratios)"),
    (r"^p(m14|m316|bgk)_off$", r"mean of poiseuille.\1.offset_times_H (fitted parabola width minus H, halved, times H)"),
    (r"^p(m14|m316|bgk)_rho$", r"max poiseuille.\1.runs.rho_dev_max"),
    (r"^p_ratio816$", "poiseuille.m14.runs[H=8].l2 / poiseuille.m316.runs[H=8].l2"),
    (r"^p_ratio3232$", "poiseuille.m14.runs[H=32].l2 / poiseuille.m316.runs[H=32].l2"),
    (r"^p16_off$", "mean poiseuille.m14.offset_times_H / 16"), (r"^p16_w$", "2 x mean offset_times_H / 16 / 16"),
    (r"^ts14_|^tsbg_|^ts_taus$", "poiseuille.tau_sweep (H = 16, tau 0.55 to 1.5)"),
    (r"^fit_", "poiseuille.offset_fit (least-squares line of offset x H against the magic parameter)"),
    (r"^app", "poiseuille.appendix (node lbm_appendix.js H magic; app_o = log4 of the H = 8 / H = 32 error ratio)"),
    (r"^c1_(u|e|t|cpu)(\d+)$", r"cavity.100.runs[N=\2] (u = umin.value, e = err.umin vs Ghia, t = lidTimes, cpu s)"),
    (r"^c2_(u|eu|evx|evn|vx|vn|t|cpu|tau)(\d+)$", r"cavity.1000.runs[N=\2] (errors vs Botella & Peyret; cpu in min)"),
    (r"^c[12]_ord$", "cavity.<Re>.orders[].umin"), (r"^c[12]_r", "cavity.<Re>.richardson_umin (Celik et al. 2008)"),
    (r"^c[12]_gci$", "cavity.<Re>.richardson_umin.gci_fine"), (r"^c2_rho$", "max cavity.1000.runs.rho_dev_max"),
    (r"^c1N$|^c2N0?$", "grid sizes of the cavity runs"), (r"^ghia_umin$", "reference.ghia100_umin"), (r"^bp_", "reference.botella1000"),
    (r"^of_", "cavity.openfoam_part3 (content/cfd/part3/results.json meshes)"),
    (r"^m_", "mach (fit u_min = a + b U^2 on four lid speeds; m_k = b / 3 / |a|; m_d* = dev_from_limit)"),
    (r"^y(40|100)_(cd|lw|st|sts|tau|cpu)_(.+)$", r"cylinder.\1.runs[cyl_Re\1_\3] (cpu in min)"),
    (r"^y(40|100)_z", r"cylinder.\1.zero_blockage (2 v(B=1/16) - v(B=1/8))"), (r"^y(40|100)_g", r"cylinder.\1.grid_change_D12_to_D16"),
    (r"^y100_cdsd$|^y100_cl$", "cylinder.100.runs[cyl_Re100_D12_H8].Cd_sd / ClAmp"),
    (r"^dc_", "reference.dc40 (Dennis & Chang 1970)"), (r"^w_st$", "reference.w88_St100 (Williamson 1988 fit)"),
    (r"^pg_cd$", "reference.pg07_Cd100 (Posdziech & Grundmann 2007)"),
    (r"^st_", "stability (400 passes, unstable if |u| > 0.6 or not finite)"), (r"^live_tau150$", "3 x 0.1 x 10 / 150 + 0.5"), (r"^l160_pass$", "live_long (Re 160, 1,000-pass run)"),
    (r"^tn\d", "throughput_node.runs (node cases.js throughput)"), (r"^tb\d", "throughput_browser.runs (browser_perf.py; flow = 60 x steps/frame x 0.1 / d)"),
    (r"^cpu_total$|^runs_total$", "cpu_total_s / 3600, runs_total"), (r"^pois_ma$", "max poiseuille.m14.runs.Ma"),
]


def main():
    sp = importlib.util.spec_from_file_location("p27", PAPER); p = importlib.util.module_from_spec(sp); sp.loader.exec_module(p)
    used = sorted(set(re.findall(r"<<(\w+)>>", p.ABSTRACT_T + p.BODY_T + "".join(v for v in p.V["live_notes"].values()))))
    R = json.load(open(os.path.join(HERE, "results.json")))
    L = ["# RESULTS: Chmltech Online Journal, Vol. 106, Issue 27", "",
         "Every number in the paper comes from `results.json`, written by `summarise.py` from the run outputs in `out/`.",
         "The paper source fills its text through named placeholders; this table lists each one used, its value and its source.", "",
         "| Placeholder | Value | Source |", "|---|---|---|"]
    for k in used:
        src = next((re.sub(rx, s, k) for rx, s in SRC if re.search(rx, k)), "derived in paper_v106_i27.py")
        L.append(f"| `{k}` | {p.V[k]} | {src} |")
    L += ["", "## Runs", "", "| Case | CPU s | Key result |", "|---|---|---|"]
    out = os.path.join(HERE, "out")
    for fn in sorted(os.listdir(out)):
        if not fn.endswith(".json"): continue
        d = json.load(open(os.path.join(out, fn)))
        if fn.startswith("pois_"): key = f"H {d['H']}, magic {d['magic']:.4f}, tau {d['tau']}: L2 {d['l2']:.3e}, wall offset {d['wallOffset']:.5f}"
        elif fn.startswith(("cav_", "mach_")): key = f"N {d['N']}, U {d['U']}: u min {d['umin']['value']:.5f}, {d['lidTimes']:.0f} lid passes"
        elif fn.startswith("cyl_"): key = f"Cd {d['Cd']:.4f}" + (f", St {d['St']:.4f}" if d.get("St") else f", Lw/D {d.get('Lw_D')}")
        elif fn.startswith("stab_"): key = f"tau {d['tau']:.4f}: {'stable' if d['stable'] else 'diverged at step ' + str(d['steps'])}"
        elif fn == "browser_perf.json": key = "; ".join(f"{r['nx']}x{r['ny']}: {r['mnups']:.1f} Mnups" for r in d["runs"]); d = {"cpu": 0}
        else: key = "; ".join(f"{r['nx']}x{r['ny']}: {r['mnups']:.1f} Mnups" for r in d.get("runs", []))
        L.append(f"| {fn[:-5]} | {d.get('cpu', 0):.0f} | {key} |")
    L += ["", f"Total: {R['runs_total']} runs, {R['cpu_total_s'] / 3600:.2f} CPU-hours (Node, one core each, shared two-core server)."]
    open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("RESULTS.md:", len(used), "placeholders")


if __name__ == "__main__":
    main()
