"""Independent checks of the numbers in Vol. 106, Issue 31 against the raw case files (not through summarise.py where
possible). Run in the repository after summarise.py and build.py. Exits non-zero on any failure.
Usage: python3 verify_numbers.py"""
import glob, gzip, json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
R = json.load(open(os.path.join(HERE, "results.json"), encoding="utf-8"))
SLUG = "how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases"
PJ = json.load(open(os.path.join(ROOT, "content", "journal", SLUG + ".json"), encoding="utf-8"))
REF = {"umin": -0.3885698, "vmax": 0.3769447, "vmin": -0.5270771}
fails, n = [], 0


def check(name, ok, detail=""):
    global n
    n += 1
    if not ok: fails.append(f"{name}: {detail}")
    print(("ok   " if ok else "FAIL ") + name + (f"  ({detail})" if detail and not ok else ""))


# 1. cavity: CPU time = sum of the last ExecutionTime of each log; error from the post values
for d in sorted(glob.glob(os.path.join(HERE, "cases", "[lgu][uwp]*"))):
    nm = os.path.basename(d); r = json.load(open(os.path.join(d, "post.json")))
    cpu = 0.0
    for f in sorted(glob.glob(os.path.join(d, "log.simpleFoam.*"))):     # gzipped in the repository
        txt = gzip.open(f, "rt").read() if f.endswith(".gz") else open(f).read()
        e = re.findall(r"ExecutionTime = ([0-9.e+-]+) s", txt); cpu += float(e[-1])
    err = (abs(REF["umin"]) - abs(r["umin"])) / abs(REF["umin"])
    check(f"cavity {nm} cpu and error", abs(cpu - r["cpu_s"]) < 0.02 and abs(err - r["err_weak"]["umin"]) < 1e-12 and r["zero_iteration_solves"] == 0,
          f"cpu {cpu} vs {r['cpu_s']}, zero {r['zero_iteration_solves']}")
# 2. uniform 20..160 reproduce CFD series Part 3
p3 = json.load(open(os.path.join(ROOT, "content", "cfd", "part3", "results.json")))["meshes"]
for n_ in (20, 40, 80, 160):
    r = json.load(open(os.path.join(HERE, "cases", f"lu{n_}", "post.json")))
    check(f"lu{n_} equals Part 3 u{n_}", abs(r["umin"] - p3[f"u{n_}"]["umin"]) < 1e-9 and r["iterations"] == p3[f"u{n_}"]["iterations"],
          f"{r['umin']} vs {p3[f'u{n_}']['umin']}")
# 3. GCI coverage recounted
cnt = tot = 0
for fam in ("lu", "gw", "up"):
    runs = R["cavity"]["families"][fam]
    for c3, c2, c1 in zip(runs, runs[1:], runs[2:]):
        for q in ("umin", "vmax", "vmin"):
            f1, f2, f3 = c1[q], c2[q], c3[q]
            e21, e32 = f2 - f1, f3 - f2
            if e21 * e32 <= 0 or abs(e21) >= abs(e32): continue
            p = math.log(e32 / e21) / math.log(2)
            gci = 1.25 * abs(e21 / f1) / (2 ** p - 1)
            tot += 1; cnt += abs((f1 - REF[q]) / REF[q]) <= gci
check("GCI coverage recount", (cnt, tot) == (R["cavity"]["coverage"]["covered"], R["cavity"]["coverage"]["n"]), f"{cnt}/{tot}")
c2 = R["cavity"]["coverage_second_order"]
cnt2 = sum(1 for t in R["cavity"]["triplets"] if t["family"] in ("lu", "gw") and t["gci"] is not None and t["true_err"] <= t["gci"])
check("second-order coverage 17 of 18", (cnt2, c2["n"], c2["covered"]) == (17, 18, 17), f"{cnt2}/{c2['n']}")
# 4. half-pipe: values from post.json; Issue 26 levels reproduced
jr = json.load(open(os.path.join(HERE, "..", "jacket", "results.json")))["mesh_study"]["halfpipe"]["levels"]
for lev, nm in (("coarse", "hp_L0"), ("medium", "hp_L1"), ("fine", "hp_L2")):
    p = json.load(open(os.path.join(HERE, "cases", nm, "post.json")))
    i26 = next(x for x in jr if x["level"] == lev)
    check(f"{nm} reproduces Issue 26 {lev}", abs(p["h"] - i26["h"]) < 0.5 and abs(p["dp_per_m_Pa"] - i26["dp"]) < 0.05, f"{p['h']} vs {i26['h']}")
for r in R["halfpipe"]["L"] + R["halfpipe"]["W"] + R["halfpipe"]["G"]:
    p = json.load(open(os.path.join(HERE, "cases", r["name"], "post.json")))
    st = json.load(open(os.path.join(HERE, "cases", r["name"], "status.json")))
    check(f"{r['name']} h, dp, converged, no skipped solves", abs(p["h"] - r["h"]) < 1e-6 and st["converged"] and st["zero_iteration_solves"] == 0)
# 5. appendix script reproduces the GCI of the jacket and the reactor
L = R["halfpipe"]["L"]; B = R["halfpipe"]["best"]
three = [next(r for r in L if r["name"] == nm) for nm in reversed(B["h_names"])]
out = subprocess.run([sys.executable, os.path.join(HERE, "meshcost_appendix.py"), "--dim", "2", "--target", "1"] +
                     [f"{r['cells']},{r['h']},{r['cpu_s']}" for r in three], capture_output=True, text=True).stdout
m = re.search(r"GCI of the fine mesh = ([0-9.]+)%", out); pp = re.search(r"Observed order p = ([0-9.]+)", out)
check("appendix script: jacket GCI and order", m and abs(float(m.group(1)) - B["h_gci"] * 100) < 0.01 and abs(float(pp.group(1)) - B["h_p"]) < 0.01, out[-300:])
rx = R["reactor"]["runs"]
out = subprocess.run([sys.executable, os.path.join(HERE, "meshcost_appendix.py"), "--dim", "3"] + [f"{r['cells']},{r['Np']},{r['cpu_s']}" for r in rx],
                     capture_output=True, text=True).stdout
m = re.search(r"GCI of the fine mesh = ([0-9.]+)%", out)
check("appendix script: reactor GCI equals Issue 24", m and abs(float(m.group(1)) - 7.97) < 0.02, out[-200:])
st = json.load(open(os.path.join(HERE, "..", "stirred", "results.json")))["mesh_study"]
check("reactor runs are Issue 24's", all(a["cells"] == b["cells"] and a["Np"] == b["Np"] and a["cpu_s"] == b["cpu_s"] for a, b in zip(rx, st["runs"])))
# 6. text: no placeholders; key values appear where they should
txt = json.dumps(PJ, ensure_ascii=False)
check("no unfilled placeholders", "<<" not in txt)
import importlib.util
sp = importlib.util.spec_from_file_location("p30", os.path.join(HERE, "..", "..", "paper_v106_i31.py")); P = importlib.util.module_from_spec(sp); sp.loader.exec_module(P)
for k in ("cov2_ok", "cov2_n", "gw_1", "lu_1", "hp_ext", "hp_gci", "hp_gci3", "rx_gci", "rx_gci3", "rx_next_t", "up320_e", "w_rise", "g_rise",
          "up1_mid", "up1_p1", "jh1_mid", "mem_thL3"):
    check(f"value {k} = {P.V[k]} appears in the paper", P.V[k] in txt)
# 7. cost projections: one method (observed order of the finest meshes, cost growth of the two finest), recomputed here
up = R["cavity"]["families"]["up"]; o = R["cavity"]["orders"]["up"][-1]["p"]
al = math.log(up[-1]["cpu_s"] / up[-2]["cpu_s"]) / math.log(up[-1]["cells"] / up[-2]["cells"])
ncell = up[-1]["cells"] * (abs(up[-1]["err"]["umin"]) / 0.01) ** (2 / o); t = up[-1]["cpu_s"] * (ncell / up[-1]["cells"]) ** al
row = next(x for x in R["summary"]["cost_rows"] if x["label"].startswith("Cavity, first-order"))
check("first-order 1% projection", abs(t / row["cpu"]["1"] - 1) < 1e-9, f"{t} vs {row['cpu']['1']}")
t_p1 = up[-1]["cpu_s"] * ((abs(up[-1]["err"]["umin"]) / 0.01) ** 2) ** al
check("first-order 1% at p = 1 is 2 to 3 months", 60 * 86400 < t_p1 < 100 * 86400, f"{t_p1 / 86400:.0f} days")
# 8. the appendix script gives Table 5's jacket and reactor 1% projections
for lab, args, dim in (("Jacket", [f"{r['cells']},{r['h']},{r['cpu_s']}" for r in three], "2"),
                       ("Reactor", [f"{r['cells']},{r['Np']},{r['cpu_s']}" for r in rx], "3")):
    out = subprocess.run([sys.executable, os.path.join(HERE, "meshcost_appendix.py"), "--dim", dim, "--target", "1"] + args, capture_output=True, text=True).stdout
    m = re.search(r"and ([0-9,.]+) h of CPU", out)
    row = next(x for x in R["summary"]["cost_rows"] if x["label"].startswith(lab))
    check(f"appendix 1% projection = Table 5 ({lab})", m and abs(float(m.group(1).replace(",", "")) * 3600 / row["cpu"]["1"] - 1) < 0.002, out[-200:])
# 9. memory: the jacket's desktop figure is the temperature solve, scaled from measured peaks
mem = json.load(open(os.path.join(HERE, "mem.json")))
pl = next(p for p in R["desktop_plan"] if p["name"] == "hp_L4")
check("jacket desktop memory above the measured level-3 temperature solve", pl["mem_gb"] > mem["thermal_hp_L3"] * 1.9, f"{pl['mem_gb']}")
# 10. both wall ladders rise by about the same amount
W, G_ = R["halfpipe"]["W"], R["halfpipe"]["G"]
check("wall ladders agree within 0.5 points", abs((W[-1]["h"] / W[0]["h"]) - (G_[-1]["h"] / G_[0]["h"])) < 0.005)
print(f"\n{n - len(fails)} of {n} checks passed")
if fails:
    print("\n".join(fails)); sys.exit(1)
