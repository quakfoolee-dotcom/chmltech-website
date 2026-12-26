"""Minimal readers for ASCII OpenFOAM meshes and fields, and the face and cell geometry the post-processing needs.
(OpenFOAM function objects fail in this v1912 build, so forces, fluxes and volumes are computed here.)"""
import os, re
import numpy as np

_NUM = re.compile(r"[-+0-9.eE]+")


def _body(path):
    s = open(path).read()
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r"//[^\n]*", "", s)
    i = s.index("FoamFile"); j = s.index("}", i)
    return s[j + 1:]


def _list_start(s):
    m = re.search(r"(\d+)\s*\(", s)
    return int(m.group(1)), m.end()


def read_vectors(path):
    s = _body(path); n, a = _list_start(s)
    b = s.rindex(")")
    arr = np.array(_NUM.findall(s[a:b].replace("(", " ").replace(")", " ")), float)
    return arr.reshape(-1, 3)[:n]


def read_labels(path):
    s = _body(path); n, a = _list_start(s)
    b = s.index(")", a)
    return np.array(s[a:b].split(), int)[:n]


def read_faces(path):
    """Returns (offsets, flat vertex labels)."""
    s = _body(path); n, a = _list_start(s)
    toks = re.findall(r"\d+", s[a:])
    toks = np.array(toks, np.int64)
    sizes = np.empty(n, np.int64); flat = []
    k = 0
    out = np.empty(len(toks), np.int64); m = 0
    for i in range(n):
        c = toks[k]; sizes[i] = c
        out[m:m + c] = toks[k + 1:k + 1 + c]; m += c; k += 1 + c
    off = np.zeros(n + 1, np.int64); off[1:] = np.cumsum(sizes)
    return off, out[:m]


def read_boundary(path):
    s = _body(path)
    res = {}
    for name, blk in re.findall(r"(\w+)\s*\{([^{}]*)\}", s):
        t = re.search(r"type\s+(\w+)", blk); nf = re.search(r"nFaces\s+(\d+)", blk); sf = re.search(r"startFace\s+(\d+)", blk)
        if nf and sf: res[name] = dict(type=t.group(1), nFaces=int(nf.group(1)), startFace=int(sf.group(1)))
    return res


class Mesh:
    def __init__(self, case, time="constant"):
        pm = os.path.join(case, "constant", "polyMesh")
        self.points = read_vectors(os.path.join(pm, "points"))
        self.off, self.fv = read_faces(os.path.join(pm, "faces"))
        self.owner = read_labels(os.path.join(pm, "owner"))
        self.neigh = read_labels(os.path.join(pm, "neighbour"))
        self.boundary = read_boundary(os.path.join(pm, "boundary"))
        self.nf = len(self.off) - 1; self.nint = len(self.neigh)
        self.ncells = int(max(self.owner.max(), self.neigh.max()) + 1)
        self._geom()

    def _geom(self):
        P = self.points; off, fv = self.off, self.fv
        n = np.diff(off)
        # face centre and area vector by triangle fan about the point average
        fid = np.repeat(np.arange(self.nf), n)
        pav = np.zeros((self.nf, 3)); np.add.at(pav, fid, P[fv]); pav /= n[:, None]
        nxt = fv.copy()
        idx = np.arange(len(fv)); last = off[1:] - 1
        nxt[:-1] = fv[1:]; nxt[last] = fv[off[:-1]]
        a = P[fv] - pav[fid]; b = P[nxt] - pav[fid]
        tri_sa = 0.5 * np.cross(a, b); tri_c = (P[fv] + P[nxt] + pav[fid]) / 3
        tri_a = np.linalg.norm(tri_sa, axis=1)
        Sf = np.zeros((self.nf, 3)); np.add.at(Sf, fid, tri_sa)
        ac = np.zeros((self.nf, 3)); np.add.at(ac, fid, tri_c * tri_a[:, None])
        asum = np.zeros(self.nf); np.add.at(asum, fid, tri_a)
        self.Cf = ac / asum[:, None]; self.Sf = Sf; self.magSf = np.linalg.norm(Sf, axis=1)
        # cell volume and centre by pyramids on each face about an approximate centre
        cen = np.zeros((self.ncells, 3)); cnt = np.zeros(self.ncells)
        np.add.at(cen, self.owner, self.Cf); np.add.at(cnt, self.owner, 1)
        np.add.at(cen, self.neigh, self.Cf[:self.nint]); np.add.at(cnt, self.neigh, 1)
        cen /= cnt[:, None]
        V = np.zeros(self.ncells); C = np.zeros((self.ncells, 3))
        for cells, sign, fs in ((self.owner, 1.0, slice(0, self.nf)), (self.neigh, -1.0, slice(0, self.nint))):
            cf = self.Cf[fs]; sf = self.Sf[fs] * sign
            pv = np.einsum("ij,ij->i", sf, cf - cen[cells]) / 3.0
            pc = 0.75 * cf + 0.25 * cen[cells]
            np.add.at(V, cells, pv); np.add.at(C, cells, pc * pv[:, None])
        self.V = V; self.C = C / V[:, None]

    def patch(self, name):
        b = self.boundary[name]; s = b["startFace"]; return np.arange(s, s + b["nFaces"])


def read_field(case, time, name, mesh):
    """Internal field (n,) or (n,3) and a dict of boundary values (patch -> array) where stored as 'value'."""
    path = os.path.join(case, str(time), name)
    s = _body(path)
    vec = "volVectorField" in open(path).read(3000)
    m = re.search(r"internalField\s+(uniform|nonuniform)", s)
    ncomp = 3 if vec else 1

    def parse_val(txt, n):
        txt = txt.strip()
        if txt.startswith("uniform"):
            v = np.array(_NUM.findall(txt[7:]), float)
            return np.tile(v, (n, 1)) if vec else np.full(n, v[0])
        k, a = _list_start(txt)
        b = txt.rindex(")")
        arr = np.array(_NUM.findall(txt[a:b].replace("(", " ").replace(")", " ")), float)
        return arr.reshape(-1, 3)[:k] if vec else arr[:k]
    i0 = m.start(); bf = s.index("boundaryField", i0)
    internal = parse_val(s[m.start(1):bf].rsplit(";", 1)[0], mesh.ncells)
    bvals = {}
    for name_p, b in mesh.boundary.items():
        j = re.search(r"\n\s*" + re.escape(name_p) + r"\s*\{", s[bf:])
        if not j: continue
        st = bf + j.end(); depth = 1; k = st
        while depth:
            if s[k] == "{": depth += 1
            elif s[k] == "}": depth -= 1
            k += 1
        blk = s[st:k - 1]
        mv = re.search(r"\bvalue\s+(uniform[^;]*|nonuniform[^;]*);", blk, flags=re.S)
        if mv: bvals[name_p] = parse_val(mv.group(1), b["nFaces"])
    return internal, bvals


def read_surface(case, time, name, mesh):
    """Internal-face values of a surface scalar field such as phi."""
    s = _body(os.path.join(case, str(time), name)); i = s.index("internalField"); a = s.index("(", i); b = s.index(")", a)
    return np.array(s[a + 1:b].split(), float)[:mesh.nint]
