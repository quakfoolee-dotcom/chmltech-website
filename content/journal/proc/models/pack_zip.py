"""Build a model package for the gas-flow CFD papers. Usage: python3 pack_zip.py <packedbed|h2vent|bubblecol|manifold|mixtee|cyclone>
Ships scripts, results.json, README and, per case, the case dictionaries, case.json, post.json and a trimmed solver log."""
import glob, gzip, os, re, sys, zipfile
H = os.path.dirname(os.path.abspath(__file__)); name = sys.argv[1]; OUT = {"packedbed": "chmltech-packed-bed-cfd-model.zip", "h2vent": "chmltech-hydrogen-leak-cfd-model.zip", "bubblecol": "chmltech-bubble-column-cfd-model.zip", "manifold": "chmltech-manifold-cfd-model.zip", "mixtee": "chmltech-mixing-tee-cfd-model.zip", "cyclone": "chmltech-cyclone-cfd-model.zip"}[name]
out = os.path.normpath(os.path.join(H, "..", "..", "..", "..", "assets", "journal", "code", OUT)); os.makedirs(os.path.dirname(out), exist_ok=True); d = f"{H}/{name}"
KEEP = re.compile(rb".*(No Iterations 0|FOAM|rror|bounding)")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(glob.glob(d + "/*")):
        if os.path.isfile(f) and f.endswith((".py", ".c", ".json", ".md", ".txt")): z.write(f, f"{name}/{os.path.basename(f)}")
    FS = os.path.join(H, "..", "..", "figure-scripts"); t = open(f"{FS}/{name}_figs.py").read().replace(f'os.path.join(HERE, "..", "proc", "models", "{name}")', "HERE"); z.writestr(f"{name}/figures.py", t); z.write(f"{FS}/style.py", f"{name}/style.py")
    for c in sorted(glob.glob(d + "/cases/*")):
        n = os.path.basename(c)
        if n in ("anim", "tst", "lt") or not any(os.path.exists(f"{c}/{q}") for q in ("post.json", "final.json", "probes.json")) and n != "lrr75": continue
        for f in glob.glob(c + "/system/*") + glob.glob(c + "/constant/*") + glob.glob(c + "/*.json") + glob.glob(c + "/0/*"):
            if os.path.isfile(f) and os.path.getsize(f) < 400000: z.write(f, f"{name}/cases/{os.path.relpath(f, d + '/cases')}")
        for f in glob.glob(c + "/log*"):
            L = open(f, "rb").read().replace(H.encode(), b".").split(b"\n"); L = L if len(L) < 500 else L[:120] + [b"... trimmed; skipped solves, warnings and errors kept ..."] + [x for x in L[120:-300] if KEEP.match(x)][:2000] + L[-300:]
            z.writestr(f"{name}/cases/{n}/{os.path.basename(f)}.gz", gzip.compress(b"\n".join(L)))
print(out, round(os.path.getsize(out) / 1e6, 2), "MB")
