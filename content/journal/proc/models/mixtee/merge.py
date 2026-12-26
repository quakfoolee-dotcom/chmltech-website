"""Join a time-resolved run and its continuation (both on the same mesh) into one record. Usage: python3 merge.py <first> <t0> <second> <joined name>"""
import json, os, re, shutil, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); a, t0, b, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]; ca, cb, co = (f"{HERE}/cases/{n}" for n in (a, b, out)); os.makedirs(co, exist_ok=True)
A, B = (json.load(open(f"{c}/probes.json")) for c in (ca, cb)); s = [i for i, t in enumerate(A["t"]) if t >= t0]; end = A["t"][-1]
json.dump(dict(pos=A["pos"], dist=A["dist"], t=[A["t"][i] for i in s] + [round(end + t, 5) for t in B["t"]], T=[A["T"][i] for i in s] + B["T"]), open(f"{co}/probes.json", "w"))
x, y = (np.load(f"{c}/mean.npz") for c in (ca, cb)); n, m = int(x["n"]), int(y["n"]); w = n / (n + m); M = w * x["mean"] + (1 - w) * y["mean"]
sq = w * (x["rms"].astype(float) ** 2 + x["mean"].astype(float) ** 2) + (1 - w) * (y["rms"].astype(float) ** 2 + y["mean"].astype(float) ** 2)
np.savez_compressed(f"{co}/mean.npz", mean=M.astype("f4"), rms=np.sqrt(np.maximum(sq - M ** 2, 0)).astype("f4"), U=(w * x["U"] + (1 - w) * y["U"]).astype("f4"), n=n + m)
if not os.path.exists(f"{co}/constant"): os.symlink(f"../{a}/constant", f"{co}/constant")
shutil.copy(f"{ca}/case.json", co); shutil.copy(f"{ca}/mid_xyz.npy", co)
for c, o in ((ca, 0), (cb, end)):
    for f in os.listdir(c):
        if re.fullmatch(r"mid_[0-9.]+\.npy", f): shutil.copy(f"{c}/{f}", f"{co}/mid_{float(f[4:-4]) + o:08.3f}.npy")
cpu = sum(float(open(f"{c}/log").read().rsplit("ExecutionTime = ", 1)[1].split()[0]) for c in (ca, cb)); st = sum(open(f"{c}/log").read().count("\nTime = ") for c in (ca, cb))
open(f"{co}/log", "w").write("\nTime = x" * st + f"\nExecutionTime = {cpu} s\n"); print(n, m, "end", end, "cpu min", cpu / 60, "steps", st)
