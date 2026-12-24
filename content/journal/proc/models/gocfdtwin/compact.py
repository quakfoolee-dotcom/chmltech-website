"""Compact copies of the virtual-plant batches for the download: 1-s signals (float32), and the 24-zone means and
maxima every 5 s. -> truth_compact/<name>.npz.  Usage: python3 -I compact.py"""
import glob, json, os
import numpy as np
import evaluate as EV

os.makedirs("truth_compact", exist_ok=True)
for p in sorted(glob.glob("truth/*.npz")):
    n = os.path.basename(p)[:-4]; out = f"truth_compact/{n}.npz"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(p): continue
    tr = EV.load_truth(n); tt = EV.truth_targets(tr)
    d = np.load(p)
    np.savez_compressed(out, ts=d["ts"].astype(np.float32), t=d["ts"][:, 0], at=tr["at"], Zm=tt["Zm"].astype(np.float32), Zx=tt["Zx"].astype(np.float32),
                        spec=json.dumps(tr["spec"]), probes=d["probes"])
    print(n, os.path.getsize(out))
