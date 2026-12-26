"""Start a case from the last field of a case on another mesh (value of the nearest cell). Usage: python3 mapfields.py <from> <to>"""
import os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foamio as F, post
from scipy.spatial import cKDTree
a, b = (f"{HERE}/cases/{n}" for n in sys.argv[1:3]); ma, mb = F.Mesh(a), F.Mesh(b); t = post.times(a)[-1]; i = cKDTree(ma.C).query(mb.C)[1]
for n in ("U", "p", "nut"):
    if not os.path.exists(f"{a}/{t}/{n}"): continue
    v = np.asarray(F.read_field(a, t, n, ma)[0])[i]; s = "\n".join("(%.7g %.7g %.7g)" % tuple(x) for x in v) if v.ndim == 2 else "\n".join("%.7g" % x for x in v)
    q = open(f"{b}/0/{n}").read(); j = q.index("internalField"); k = q.index("boundaryField"); open(f"{b}/0/{n}", "w").write(q[:j] + f"internalField nonuniform List<{'vector' if v.ndim == 2 else 'scalar'}>\n{len(v)}\n(\n{s}\n);\n" + q[k:])
