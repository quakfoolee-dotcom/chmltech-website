"""Runs beside the LES: as each time folder is finished, takes the temperature at the thermocouple positions, adds to the running averages,
keeps the mid-plane, and deletes the folder (keeping the last two). Usage: python3 monitor.py <case> [t0 = start of averaging]"""
import json, os, re, shutil, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F
from scipy.spatial import cKDTree
name, t0 = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 3.; c = f"{HERE}/cases/{name}"; m = F.Mesh(c); D = .14; tree = cKDTree(m.C); r = D / 2 - 1e-3
POS = [(a, x) for x in (2, 4, 6, 8, 10, 15) for a in (0, 90, 180, 270)]; dirs = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}
idx = np.array([tree.query((x * D, r * dirs[a][0], r * dirs[a][1]))[1] for a, x in POS]); dist = [float(np.linalg.norm(m.C[i] - np.array((x * D, r * dirs[a][0], r * dirs[a][1])))) for i, (a, x) in zip(idx, POS)]
mid = np.where((abs(m.C[:, 2]) < .0035) & (m.C[:, 0] < 1.6))[0]; np.save(f"{c}/mid_xyz.npy", m.C[mid].astype("f4")); print("largest probe offset, mm", 1e3 * max(dist), len(mid))
S = dict(t=[], T=[]); n = nu = 0; s1 = np.zeros(m.ncells); s2 = s1.copy(); su = np.zeros((m.ncells, 3)); frames = []; seen = set()
def ts(): return sorted((x for x in os.listdir(c) if re.fullmatch(r"[\d.]+", x) and float(x) > 0), key=float)
def dump(): json.dump(dict(pos=POS, dist=dist, **S), open(f"{c}/probes.json", "w")); np.savez_compressed(f"{c}/mean.npz", mean=(s1 / max(n, 1)).astype("f4"), rms=np.sqrt(np.maximum(s2 / max(n, 1) - (s1 / max(n, 1)) ** 2, 0)).astype("f4"), U=(su / max(nu, 1)).astype("f4"), n=n)
while True:
    L = [x for x in ts() if x not in seen]; done = os.path.exists(f"{c}/finished")
    for x in (L if done else L[:-1]):
        T = (F.read_field(c, x, "T", m)[0] - 292.15) / 17; seen.add(x); S["t"].append(float(x)); S["T"].append([round(float(v), 5) for v in T[idx]])
        if float(x) >= t0:
            n += 1; s1 += T; s2 += T * T
            if n % 4 == 1: U, _ = F.read_field(c, x, "U", m); su += U; nu += 1; np.save(f"{c}/mid_{float(x):08.3f}.npy", np.c_[T[mid], U[mid]].astype("f4"))
        for y in ts()[:-3]:
            if y in seen: shutil.rmtree(f"{c}/{y}", ignore_errors=True)
        if len(seen) % 10 == 0: dump()
    if done: dump(); break
    time.sleep(3)
