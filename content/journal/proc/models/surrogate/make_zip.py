"""Downloads of the surrogate paper (Chmltech Online Journal, Vol. 106, Issue 25), written to assets/journal/code/:
  surrogate_appendix.py                    the appendix script
  chmltech-cfd-surrogate-model.zip         dataset (every case: inputs, Np, Nq, monitors, the midway-plane field),
                                           design, scripts, trained Gaussian processes (gp_models.json), results, README
gp_models.json is written here from the same fits as the paper (training set: the Sobol cases that settled).
Usage: python3 make_zip.py"""
import glob, json, os, shutil, sys, zipfile
import numpy as np
import surrogates as S

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "..", "assets", "journal", "code"))


def gp_models():
    train = S.load(["train"]); models = {}
    for t in S.TARGETS:
        X, y = S.XY(train, t); g = S.GP().fit(X, y); k = g.m.kernel_; Xs = S.scale(X)
        models[t] = dict(c=float(k.k1.k1.constant_value), l=list(map(float, np.atleast_1d(k.k1.k2.length_scale))), w=float(k.k2.noise_level),
                         X=Xs.tolist(), alpha=g.m.alpha_.ravel().tolist(), Kinv=np.linalg.inv(k(Xs)).tolist(),
                         ym=float(g.m._y_train_mean), ys=float(g.m._y_train_std))
        a, b = g.predict(np.array([[45.0, 0.377, 0.333]]), std=True); models[t]["check_45_0377_0333"] = [float(a[0]), float(b[0])]
    d = dict(lo=S.LO.tolist(), hi=S.HI.tolist(), inputs=["blade angle (deg)", "D/T", "C/T"], n_train=len(train),
             note="scikit-learn GaussianProcessRegressor, constant x anisotropic RBF + white kernel, normalized targets, inputs scaled to [0, 1]",
             models=models)
    json.dump(d, open(os.path.join(HERE, "gp_models.json"), "w"))
    return d


def main():
    gp_models()
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(HERE, "surrogate_appendix.py"), os.path.join(OUT, "surrogate_appendix.py"))
    z = os.path.join(OUT, "chmltech-cfd-surrogate-model.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        root = "chmltech-cfd-surrogate-model/"
        for fn in ("README.md", "design.py", "design.json", "sim.py", "batch.py", "active.py", "add_check.py", "surrogates.py",
                   "analyse.py", "pod.py", "make_zip.py", "surrogate_appendix.py", "gp_models.json", "results.json", "pod.json", "RESULTS.md"):
            p = os.path.join(HERE, fn)
            if os.path.exists(p): f.write(p, root + fn)
        rows = []
        for rf in sorted(glob.glob(os.path.join(HERE, "cases", "*", "result.json"))):
            cid = os.path.basename(os.path.dirname(rf)); r = json.load(open(rf))
            f.write(rf, root + f"dataset/{cid}.json")
            f.write(rf, root + f"cases/{cid}/result.json")      # where surrogates.load() reads it, so analyse.py runs from a clean unzip
            rows.append([r["id"], r["set"], r["angle"], r["d_t"], r["c_t"], r["Np"], r["Np_stat"], r["Nq"], r["Nq_5cm"], r["eps_ratio"],
                         r["settled"], r["iterations"], r["cells"], round(r["cpu_s"] / 60, 1)])
            for extra in ("monitor.json", "mesh.json"):
                q = os.path.join(os.path.dirname(rf), extra)
                if os.path.exists(q): f.write(q, root + f"cases/{cid}/{extra}")
            for sub in ("system", "constant"):
                for q in glob.glob(os.path.join(os.path.dirname(rf), sub, "**", "*"), recursive=True):
                    if os.path.isfile(q) and "polyMesh" not in q: f.write(q, root + f"cases/{cid}/" + os.path.relpath(q, os.path.dirname(rf)))
        hdr = "id,set,angle_deg,D_over_T,C_over_T,Np_impeller,Np_walls,Nq,Nq_5cm_lower,dissipation_share,settled,iterations,cells,cpu_min\n"
        f.writestr(root + "dataset/summary.csv", hdr + "\n".join(",".join(str(v) for v in r) for r in rows) + "\n")
        stir = os.path.normpath(os.path.join(HERE, "..", "stirred"))
        for fn in ("reactor.py", "geometry.py", "case.py", "mesh.py", "run.py", "post.py", "export.py", "foamio.py", "post_values.json", "results.json"):
            f.write(os.path.join(stir, fn), root + "stirred/" + fn)
    print(z, round(os.path.getsize(z) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
