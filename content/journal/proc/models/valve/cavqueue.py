"""Run cavitating valve cases one after another (resumable).
Usage: python3 cavqueue.py <orifice|trim> <c|m|f> <p1_kPa> <p2_kPa,p2_kPa,...> [lift] [cav|cavll]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
kind, level, p1 = sys.argv[1], sys.argv[2], float(sys.argv[3])
lift = sys.argv[5] if len(sys.argv) > 5 else "full"
mode = sys.argv[6] if len(sys.argv) > 6 else "cav"          # cav (first sweep) or cavll (matched schemes)
for p2 in (float(v) for v in sys.argv[4].split(",")):
    base = f"{kind}_{lift}_{level}" if kind == "trim" else f"{kind}_{level}"
    name = f"{mode}_{base}_{p1:g}_{p2:g}"
    case = os.path.join(HERE, "cases", name)
    st = os.path.join(case, "status.json")
    if os.path.exists(st) and json.load(open(st)).get("finished"): continue
    if not os.path.exists(os.path.join(case, "case.json")):
        subprocess.run([sys.executable, os.path.join(HERE, "case.py"), mode, kind, level, f"{p1:g}", f"{p2:g}", lift], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, "run_cav.py"), case, "1e9"], check=True)
