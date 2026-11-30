"""Minimal ASCII OpenFOAM reader (mesh, cell centres, fields) for the 2D step cases. No OpenFOAM function objects needed."""
import os, re, numpy as np
H = 0.0127


def _body(path):
    s = open(path).read()
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S); s = re.sub(r"//[^\n]*", "", s)
    return s[s.index("}", s.index("FoamFile")) + 1:]


def _list(s, start=0):
    m = re.compile(r"(\d+)\s*\(").search(s, start)
    n = int(m.group(1)); i = m.end(); depth = 1; j = i
    while depth:
        c = s[j]
        if c == "(": depth += 1
        elif c == ")": depth -= 1
        j += 1
    return n, s[i:j - 1], j


def mesh(case):
    pm = os.path.join(case, "constant", "polyMesh")
    n, b, _ = _list(_body(os.path.join(pm, "points")))
    pts = np.array(re.findall(r"\(([^()]+)\)", b), dtype=object)
    pts = np.array([list(map(float, p.split())) for p in pts])
    n, b, _ = _list(_body(os.path.join(pm, "faces")))
    faces = [list(map(int, f.split())) for f in re.findall(r"\d+\(([^()]+)\)", b)]
    own = np.array(_list(_body(os.path.join(pm, "owner")))[1].split(), dtype=int)
    nei = np.array(_list(_body(os.path.join(pm, "neighbour")))[1].split(), dtype=int)
    bd = _body(os.path.join(pm, "boundary"))
    patches = {}
    for m in re.finditer(r"(\w+)\s*\{([^}]*)\}", bd):
        d = dict(re.findall(r"(\w+)\s+([^;]+);", m.group(2)))
        if "startFace" in d: patches[m.group(1)] = (int(d["startFace"]), int(d["nFaces"]))
    ncell = own.max() + 1
    cp = [set() for _ in range(ncell)]
    for fi, f in enumerate(faces):
        cp[own[fi]].update(f)
        if fi < len(nei): cp[nei[fi]].update(f)
    cc = np.array([pts[list(s)].mean(axis=0) for s in cp])
    fc = np.array([pts[f].mean(axis=0) for f in faces])
    return dict(pts=pts, faces=faces, own=own, nei=nei, patches=patches, cc=cc, fc=fc)


def latest(case):
    t = [d for d in os.listdir(case) if re.fullmatch(r"[0-9.e+-]+", d) and d != "0"]
    return max(t, key=float) if t else "0"


def field(case, name, time=None):
    s = _body(os.path.join(case, time or latest(case), name))
    i = s.index("internalField")
    seg = s[i:s.index(";", i) if "nonuniform" not in s[i:i + 40] else len(s)]
    if "nonuniform" in s[i:i + 60]:
        n, b, j = _list(s, i)
        vals = re.findall(r"\(([^()]+)\)", b)
        arr = np.array([list(map(float, v.split())) for v in vals]) if vals else np.array(b.split(), dtype=float)
    else:
        v = re.search(r"uniform\s+(\([^)]*\)|[-0-9.eE+]+)", seg).group(1)
        arr = np.array(list(map(float, v.strip("()").split())))
    bf = {}
    k = s.index("boundaryField")
    for m in re.finditer(r"(\w+)\s*\{", s[k + 14:]):
        name2 = m.group(1); st = k + 14 + m.end(); depth = 1; j = st
        while depth:
            depth += {"{": 1, "}": -1}.get(s[j], 0); j += 1
        blk = s[st:j - 1]
        if "nonuniform" in blk:
            n, b, _ = _list(blk, blk.index("nonuniform"))
            vals = re.findall(r"\(([^()]+)\)", b)
            bf[name2] = np.array([list(map(float, v.split())) for v in vals]) if vals else np.array(b.split(), dtype=float)
        else:
            mm = re.search(r"value\s+uniform\s+(\([^)]*\)|[-0-9.eE+]+)", blk)
            if mm: bf[name2] = np.array(list(map(float, mm.group(1).strip("()").split())))
    return arr, bf
